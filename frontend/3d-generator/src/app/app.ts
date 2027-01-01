import { Component, computed, ElementRef, HostListener, inject, signal, viewChild } from '@angular/core';
import { Font } from 'three/examples/jsm/loaders/FontLoader.js';
import { TTFLoader } from 'three/examples/jsm/loaders/TTFLoader.js';
import { errorText, GeneratorApi, Info, Label } from './generator.api';
import { LabelFields, layoutLabel, nameFromText } from './label-layout';
import { LabelViewer } from './label-viewer';
import { NewVersion } from './new-version';
import { APP_VERSION } from './version';

const widthKey = 'rasterfaster.generator.panelWidth', hiddenKey = 'rasterfaster.generator.panelHidden', draftKey = 'rasterfaster.generator.draft', followKey = 'rasterfaster.generator.nameFollows';
const defaultWidth = 360, minWidth = 260;
const empty: LabelFields = { prefix: '27.1 NB LABELS', name: '', line1: '', value1: '', line2: '', value2: '', capHeight: 0, units: 6 };

function stored<T>(key: string, fallback: T): T {
  try { return (JSON.parse(localStorage.getItem(key) ?? 'null') as T | null) ?? fallback; } catch { return fallback; }
}
function store(key: string, value: unknown) {
  try { localStorage.setItem(key, JSON.stringify(value)); } catch { /* the choice just is not remembered */ }
}

@Component({
  selector: 'app-root',
  imports: [LabelViewer],
  templateUrl: './app.html',
  styleUrl: './app.scss',
  host: { '[style.grid-template-columns]': 'columns()', '[style.--panel-w]': 'panelWidthCss()' },
})
export class App {
  private readonly api = inject(GeneratorApi);
  private readonly viewer = viewChild.required(LabelViewer);
  protected readonly appVersion = APP_VERSION;
  protected readonly newVersion = inject(NewVersion);

  protected readonly fields = signal<LabelFields>({ ...empty, ...stored<Partial<LabelFields>>(draftKey, {}) });
  /** The file name follows Line 1, until one is typed or a saved label is opened. */
  private readonly nameFollows = signal(stored(followKey, !this.fields().name));
  private readonly line1 = viewChild.required<ElementRef<HTMLInputElement>>('line1Input');
  protected readonly info = signal<Info>({ widths: {}, folder: '', missing: [] });
  protected readonly font = signal<Font | null>(null);
  protected readonly labels = signal<Label[]>([]);
  protected readonly ticked = signal<ReadonlySet<string>>(new Set());
  protected readonly filter = signal('');
  protected readonly sortKey = signal<'name' | 'date'>('date');
  protected readonly busy = signal(false);
  protected readonly error = signal('');
  protected readonly notice = signal('');
  protected readonly view = signal<'top' | '3d'>('top');
  protected readonly folded = signal(false);

  protected readonly layout = computed(() => layoutLabel(this.fields(), this.info().widths));
  protected readonly currentId = computed(() => `${this.fields().prefix} ${this.fields().name}`.trim());
  protected readonly exists = computed(() => this.labels().some(l => l.id === this.currentId()));
  protected readonly canSave = computed(() => {
    const f = this.fields();
    return !this.busy() && !!f.name.trim() && !!(f.line1 || f.value1 || f.line2 || f.value2) && !this.layout().unknown.length;
  });
  protected readonly shown = computed(() => {
    const words = this.filter().toLowerCase().split(/\s+/).filter(Boolean);
    const found = this.labels().filter(l => words.every(w => [l.id, l.line1, l.value1, l.line2, l.value2].join(' ').toLowerCase().includes(w)));
    return this.sortKey() === 'date' ? found : [...found].sort((a, b) => a.id.localeCompare(b.id, undefined, { numeric: true }));
  });
  protected readonly projectUrl = computed(() => this.api.projectUrl(this.labels().filter(l => this.ticked().has(l.id)).map(l => l.id)));

  protected readonly panelWidth = signal(stored(widthKey, defaultWidth));
  protected readonly panelHidden = signal(stored(hiddenKey, false));
  protected readonly resizing = signal(false);
  protected readonly panelWidthCss = computed(() => `min(${this.panelWidth()}px, 60vw)`);
  protected readonly columns = computed(() => `${this.panelHidden() ? '0px' : this.panelWidthCss()} 1fr`);
  private dragStart = { x: 0, width: 0 };

  constructor() { void this.load(); }

  protected async load() {
    this.error.set('');
    try {
      this.info.set(await this.api.info());
      if (this.info().missing.length) this.error.set(`Missing: ${this.info().missing.join(', ')}`);
      if (!this.font()) this.font.set(new Font(new TTFLoader().parse(await this.api.font())));
      this.labels.set(await this.api.labels());
    } catch (error) {
      this.error.set(errorText(error));
    }
  }

  protected set(key: keyof LabelFields, value: string | number) {
    if (key === 'name') this.follow(!value); // emptied: it follows again
    this.fields.update(f => ({ ...f, [key]: value, ...(key === 'line1' && this.nameFollows() ? { name: nameFromText(String(value)) } : {}) }));
    store(draftKey, this.fields());
    this.notice.set('');
  }

  protected edit(label: Label) {
    const { prefix, name, line1, value1, line2, value2, capHeight, units } = label;
    this.follow(false);
    this.fields.set({ prefix, name, line1, value1, line2, value2, capHeight, units });
    store(draftKey, this.fields());
    this.notice.set('');
  }

  /** An empty form, with the same width and prefix. */
  protected newLabel() {
    this.fields.update(({ prefix, units }) => ({ ...empty, prefix, units }));
    this.follow(true);
    store(draftKey, this.fields());
    this.notice.set('');
    this.error.set('');
    this.folded.set(false);
    setTimeout(() => this.line1().nativeElement.focus());
  }

  private follow(on: boolean) {
    this.nameFollows.set(on);
    store(followKey, on);
  }

  protected async save() {
    if (!this.canSave()) return;
    if (this.exists() && !confirm(`Replace "${this.currentId()}"? Documents that use it show the new text.`)) return;
    this.busy.set(true);
    this.error.set('');
    this.notice.set('');
    try {
      const saved = await this.api.save(this.fields(), this.exists());
      this.labels.set(await this.api.labels());
      this.notice.set(`Saved ${saved.id} in ${this.info().folder}`);
    } catch (error) {
      this.error.set(errorText(error));
    } finally {
      this.busy.set(false);
    }
  }

  protected async remove(label: Label) {
    if (!confirm(`Remove "${label.id}" from the library?`)) return;
    this.error.set('');
    try {
      try {
        await this.api.remove(label.id, false);
      } catch (error) {
        const reason = errorText(error);
        if (!reason.startsWith('used in') || !confirm(`"${label.id}" is ${reason}. Remove it anyway?`)) throw error;
        await this.api.remove(label.id, true);
      }
      this.labels.set(await this.api.labels());
      this.tick(label.id, false);
    } catch (error) {
      this.error.set(errorText(error));
    }
  }

  protected tick(id: string, on: boolean) {
    this.ticked.update(set => {
      const next = new Set(set);
      if (on) next.add(id); else next.delete(id);
      return next;
    });
  }

  protected show(view: 'top' | '3d') {
    this.view.set(view);
    this.viewer().show(view);
  }

  protected togglePanel() {
    this.panelHidden.update(hidden => !hidden);
    store(hiddenKey, this.panelHidden());
  }

  protected resizeStart(event: PointerEvent) {
    if (event.button !== 0) return;
    (event.currentTarget as HTMLElement).setPointerCapture(event.pointerId);
    this.dragStart = { x: event.clientX, width: this.panelWidth() };
    this.resizing.set(true);
  }
  protected resizeMove(event: PointerEvent) {
    if (this.resizing()) this.setWidth(this.dragStart.width + event.clientX - this.dragStart.x);
  }
  protected resizeEnd() { this.resizing.set(false); }
  protected resizeKey(event: KeyboardEvent) {
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();
    this.setWidth(this.panelWidth() + (event.key === 'ArrowLeft' ? -20 : 20));
  }
  protected setWidth(px: number) {
    this.panelWidth.set(Math.round(Math.max(minWidth, Math.min(px, window.innerWidth * 0.6))));
    store(widthKey, this.panelWidth());
  }
  protected readonly defaultWidth = defaultWidth;

  @HostListener('document:keydown', ['$event'])
  protected onKey(event: KeyboardEvent) {
    if (event.code === 'KeyB' && event.metaKey) { event.preventDefault(); this.togglePanel(); }
    if (event.code === 'KeyS' && (event.metaKey || event.ctrlKey)) { event.preventDefault(); void this.save(); }
  }
}
