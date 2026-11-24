export type View = 'home' | 'daily' | 'atlas' | 'about' | 'people';
export const views: readonly View[] = ['home', 'daily', 'atlas', 'about', 'people'];
export function viewFromHash(hash: string): View {
  const view = hash.replace(/^#\/?/, '').toLowerCase();
  return views.includes(view as View) ? (view as View) : 'home';
}
export function hashFor(view: View): string { return `#/${view}`; }
