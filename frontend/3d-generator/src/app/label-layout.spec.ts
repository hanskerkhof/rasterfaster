import { LabelFields, layoutLabel, placeCharacters, Widths } from './label-layout';

const widths: Widths = { N: 444, B: 426, _: 500, W: 700 };
const fields = (changes: Partial<LabelFields>): LabelFields =>
  ({ prefix: '', name: 'x', line1: 'NB', value1: '', line2: '', value2: '', capHeight: 0, ...changes });

describe('label layout', () => {
  it('centres one line of 8 mm capitals', () => {
    const layout = layoutLabel(fields({}), widths);
    expect(layout.cap).toBe(8);
    expect(layout.runs).toEqual([{ text: 'NB', x: 25, y: 6 }]);
  });

  it('uses 6 mm and a value column for two lines', () => {
    const layout = layoutLabel(fields({ value1: 'N', line2: 'B' }), widths);
    expect(layout.cap).toBe(6);
    expect(layout.runs.map(r => [r.x, r.y])).toEqual([[25, 11.05], [48, 11.05], [25, 3.05]]);
  });

  it('shrinks text that is too wide and reports unknown characters', () => {
    const layout = layoutLabel(fields({ line1: 'W'.repeat(20) + '?' }), widths);
    expect(layout.cap).toBeLessThan(8);
    expect(layout.unknown).toEqual(['?']);
    expect(layout.warnings.length).toBe(1);
  });

  it('places letters by their widths', () => {
    const [first, second] = placeCharacters({ text: 'NB', x: 25, y: 6 }, 8, widths);
    expect(first.x).toBe(25);
    expect(second.x).toBeCloseTo(25 + 444 * 8 / 712);
  });
});
