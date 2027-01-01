/** Where everything on a label goes, for the live preview. The same rules and numbers as GENERATOR/label.scad, which makes the real STL. */

export interface LabelFields {
  prefix: string;
  name: string;
  line1: string;
  value1: string;
  line2: string;
  value2: string;
  /** Height of the capitals in mm; 0 = automatic. */
  capHeight: number;
}

/** Letter widths of DIN Condensed Bold in units of 1000 per em, as listed in label.scad. */
export type Widths = Record<string, number>;

export const plate = { x: 120, y: 20, z: 4 } as const;
export const holes = { x: [10, 110], through: 8.5, sink: 15.5, sinkDepth: 2.2 } as const;
const textX = 25, columnX = 48, textRight = 100, capUnits = 712;

export interface Run { text: string; x: number; y: number }

export interface Layout {
  runs: Run[];
  cap: number;
  /** Characters the label font table does not have; they are left out of the preview and refused on saving. */
  unknown: string[];
  warnings: string[];
}

const width = (text: string, cap: number, widths: Widths) => [...text].reduce((sum, c) => sum + (widths[c] ?? 0), 0) * cap / capUnits;

export function layoutLabel(f: LabelFields, widths: Widths): Layout {
  const two = f.line2.length > 0 || f.value2.length > 0;
  const rows = two ? [[f.line1, f.value1], [f.line2, f.value2]] : [[f.line1, f.value1]];
  const wanted = f.capHeight > 0 ? f.capHeight : two ? 6 : 8;
  // text too wide for the white area is made smaller
  const cap = Math.min(wanted, ...rows.map(([text, value]) => {
    const start = value ? columnX : textX;
    const used = width(value || text, wanted, widths);
    return used <= textRight - start ? wanted : wanted * (textRight - start) / used;
  }));
  const ys = two ? [11.05, 3.05] : [plate.y / 2 - cap / 2];
  const runs: Run[] = [];
  const warnings: string[] = [];
  if (cap < wanted) warnings.push(`Too long: letters reduced to ${cap.toFixed(1)} mm`);
  rows.forEach(([text, value], i) => {
    if (text) runs.push({ text, x: textX, y: ys[i] });
    if (value) runs.push({ text: value, x: columnX, y: ys[i] });
    if (value && textX + width(text, cap, widths) > columnX) warnings.push(`Line ${i + 1} runs into the value column`);
  });
  const known = Object.keys(widths).length > 0;
  const unknown = known ? [...new Set([...rows.flat().join('')].filter(c => !(c in widths)))] : [];
  return { runs, cap, unknown, warnings };
}

/** The x of every character of a run, placed by its width alone (no kerning), as label.scad and Fusion do. */
export function placeCharacters(run: Run, cap: number, widths: Widths): { char: string; x: number }[] {
  let units = 0;
  return [...run.text].map(char => {
    const x = run.x + units * cap / capUnits;
    units += widths[char] ?? 0;
    return { char, x };
  });
}

/** OpenSCAD's and three.js' font size for a wanted capital height. */
export const fontSize = (cap: number) => cap / (capUnits / 1000 * 100 / 72);
