import { isNewer } from './new-version';

describe('isNewer', () => {
  it('compares versions by their numbers', () => {
    expect(isNewer('0.10.0', '0.9.3')).toBe(true);
    expect(isNewer('0.4.0', '0.4.0')).toBe(false);
    expect(isNewer('0.3.9', '0.4.0')).toBe(false);
  });
});
