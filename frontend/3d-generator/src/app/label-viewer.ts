import { afterNextRender, Component, DestroyRef, effect, ElementRef, inject, input, signal, untracked, viewChild } from '@angular/core';
import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { Font } from 'three/examples/jsm/loaders/FontLoader.js';
import { fontSize, holes, Layout, placeCharacters, plate, Widths } from './label-layout';

const background = 0x1b1d22, gridColor = 0x4a4e58;

/** The live 3D preview of a label: black plate with its two holes, white letters in the top face. Same studio look as the 3d-tool's view. */
@Component({
  selector: 'app-label-viewer',
  template: '<canvas #canvas aria-label="Preview of the label"></canvas>',
  styles: ':host { position: absolute; inset: 0; } canvas { display: block; width: 100%; height: 100%; }',
})
export class LabelViewer {
  readonly layout = input.required<Layout>();
  readonly widths = input.required<Widths>();
  readonly font = input<Font | null>(null);

  private readonly canvas = viewChild.required<ElementRef<HTMLCanvasElement>>('canvas');
  private readonly ready = signal(false);
  private readonly scene = new THREE.Scene();
  private readonly camera = new THREE.OrthographicCamera(-1, 1, 1, -1, -2000, 2000);
  private readonly letters = new THREE.Group();
  private readonly base = new THREE.Group();
  /** Width of the plate that is drawn now (mm). */
  private plateWidth = 0;
  private view: 'top' | '3d' = 'top';
  private readonly white = new THREE.MeshStandardMaterial({ color: 0xf4f4f4, roughness: 0.7 });
  private readonly black = new THREE.MeshStandardMaterial({ color: 0x17181a, roughness: 0.6 });
  private renderer?: THREE.WebGLRenderer;
  private controls?: OrbitControls;

  constructor() {
    this.camera.up.set(0, 0, 1);
    this.scene.background = new THREE.Color(background);
    this.scene.add(new THREE.HemisphereLight(0xffffff, 0x444455, 1.4));
    const sun = new THREE.DirectionalLight(0xffffff, 1.4);
    sun.position.set(-40, -60, 120);
    const grid = new THREE.GridHelper(300, 30, gridColor, gridColor);
    grid.rotation.x = Math.PI / 2;
    grid.position.set(60, plate.y / 2, -0.05);
    this.scene.add(sun, grid, this.base, this.letters);

    effect(() => {
      const layout = this.layout(), widths = this.widths(), font = this.font();
      if (!this.ready()) return;
      this.rebuildLetters(layout, widths, font);
      if (layout.width !== this.plateWidth) {
        this.rebuildPlate(layout.width);
        untracked(() => this.show(this.view));
      }
      this.draw();
    });

    const destroy = inject(DestroyRef);
    afterNextRender(() => {
      const canvas = this.canvas().nativeElement;
      this.renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
      this.renderer.setPixelRatio(window.devicePixelRatio);
      this.controls = new OrbitControls(this.camera, canvas);
      this.controls.addEventListener('change', () => this.draw());
      const resize = new ResizeObserver(() => this.resize());
      resize.observe(canvas);
      destroy.onDestroy(() => { resize.disconnect(); this.controls?.dispose(); this.renderer?.dispose(); });
      this.ready.set(true);
    });
  }

  /** Puts the camera straight above the label, or looking at it from the front at an angle. */
  show(view: 'top' | '3d') {
    this.view = view;
    const centre = new THREE.Vector3(this.plateWidth / 2, plate.y / 2, plate.z);
    const offset = view === 'top' ? new THREE.Vector3(0, -0.001, 500) : new THREE.Vector3(-150, -320, 320);
    this.camera.position.copy(centre).add(offset);
    this.camera.zoom = 1;
    this.controls?.target.copy(centre);
    this.controls?.update();
    this.resize();
  }

  private resize() {
    const canvas = this.canvas().nativeElement;
    const w = canvas.clientWidth, h = canvas.clientHeight;
    if (!this.renderer || !w || !h) return;
    this.renderer.setSize(w, h, false);
    // the plate is framed in the space left of the form panel (when there is room for both)
    const covered = w > 600 ? 300 : 0;
    const pxPerMm = Math.min((w - covered) / (120 * 1.15), h / (plate.y * 2));
    const halfW = w / pxPerMm / 2, halfH = h / pxPerMm / 2;
    Object.assign(this.camera, { left: -halfW, right: halfW, top: halfH, bottom: -halfH });
    this.camera.setViewOffset(w, h, covered / 2, 0, w, h);
    this.camera.updateProjectionMatrix();
    this.draw();
  }

  private draw() {
    this.renderer?.render(this.scene, this.camera);
  }

  private rebuildPlate(width: number) {
    for (const mesh of this.base.children as THREE.Mesh[]) mesh.geometry.dispose();
    this.base.clear();
    this.plateWidth = width;
    const slab = (bottom: number, height: number, diameter: number) => {
      const outline = new THREE.Shape().moveTo(0, 0).lineTo(width, 0).lineTo(width, plate.y).lineTo(0, plate.y).closePath();
      for (const x of [10, width - 10]) outline.holes.push(new THREE.Path().absarc(x, plate.y / 2, diameter / 2, 0, Math.PI * 2, true));
      const mesh = new THREE.Mesh(new THREE.ExtrudeGeometry(outline, { depth: height, bevelEnabled: false, curveSegments: 48 }), this.black);
      mesh.position.z = bottom;
      return mesh;
    };
    const under = plate.z - holes.sinkDepth;
    this.base.add(slab(0, under, holes.through), slab(under, holes.sinkDepth, holes.sink));
  }

  private rebuildLetters(layout: Layout, widths: Widths, font: Font | null) {
    for (const child of this.letters.children as THREE.Mesh[]) child.geometry.dispose();
    this.letters.clear();
    if (!font) return;
    for (const run of layout.runs) {
      for (const { char, x } of placeCharacters(run, layout.cap, widths)) {
        if (char === ' ' || !(char in widths)) continue;
        const shapes = font.generateShapes(char, fontSize(layout.cap));
        const mesh = new THREE.Mesh(new THREE.ExtrudeGeometry(shapes, { depth: 0.05, bevelEnabled: false, curveSegments: 8 }), this.white);
        mesh.position.set(x, run.y, plate.z);
        this.letters.add(mesh);
      }
    }
  }
}
