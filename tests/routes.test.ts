import { describe, expect, it } from 'vitest';
import { hashFor, viewFromHash, views } from '../src/domain/routes';
describe('shell routing', () => {
  it('supports four documented views', () => expect(views).toEqual(['home', 'daily', 'atlas', 'about']));
  it('roundtrips every view', () => views.forEach((view) => expect(viewFromHash(hashFor(view))).toBe(view)));
  it('falls back safely for unknown hash', () => expect(viewFromHash('#/real-map')).toBe('home'));
  it('does not treat arbitrary text as a view', () => expect(viewFromHash('javascript:alert(1)')).toBe('home'));
});
