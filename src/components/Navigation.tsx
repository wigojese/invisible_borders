import { hashFor, type View } from '../domain/routes';

const nav: { label: string; view: View; number: string }[] = [
  { label: 'Discover', view: 'home', number: '01' },
  { label: 'Daily', view: 'daily', number: '02' },
  { label: 'People', view: 'people', number: '05' },
  { label: 'Atlas', view: 'atlas', number: '03' },
  { label: 'About', view: 'about', number: '04' },
];
export function Navigation({ active }: { active: View }) {
  return (
    <nav className="main-nav" aria-label="Main navigation">
      {nav.map((item) => (
        <a key={item.view} aria-current={item.view === active ? 'page' : undefined} href={hashFor(item.view)}>
          <span aria-hidden="true" className="nav-number">{item.number} /</span> {item.label}
        </a>
      ))}
    </nav>
  );
}
