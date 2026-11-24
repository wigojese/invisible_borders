import { describe, expect, it } from 'vitest';
import { hashFor, viewFromHash, views } from '../src/domain/routes';
describe('shell routing', () => {
  it('supports the game and atlas views', () => expect(views).toEqual(['home', 'daily', 'atlas', 'about', 'people']));
  it('roundtrips every view', () => views.forEach((view) => expect(viewFromHash(hashFor(view))).toBe(view)));
  it('falls back safely for unknown hash', () => expect(viewFromHash('#/real-map')).toBe('home'));
  it('does not treat arbitrary text as a view', () => expect(viewFromHash('javascript:alert(1)')).toBe('home'));
});
