import { useEffect, useState } from 'react';
import {loadAtlas, type AtlasEntry} from '../game/daily';
import '../geography/stage11Daily.css';
import { WorldArtwork } from '../components/WorldArtwork';
import { NamingDaily } from '../game/NamingDaily';
import { namingScores } from '../game/naming';
import { GeoLab } from '../geography/GeoLab';
import {lazy,Suspense} from 'react';
const PeopleGame=lazy(()=>import('../people/PeopleGame').then(module=>({default:module.PeopleGame})));
import { Navigation } from '../components/Navigation';
import { hashFor, viewFromHash, type View } from '../domain/routes';

function useHashView(): View {
  const [view, setView] = useState<View>(() => viewFromHash(window.location.hash));
  useEffect(() => {
    const onHash = () => setView(viewFromHash(window.location.hash));
    window.addEventListener('hashchange', onHash);
    return () => window.removeEventListener('hashchange', onHash);
  }, []);
  return view;
}

function Home() {
  return (
    <section className="home-scene" aria-labelledby="headline">
      <div className="hero-topline mono"><span>THE ATLAS OF THE UNSEEN</span><span>VOL. 001 / EXPERIMENTAL EDITION</span></div>
      <div className="hero-type" role="img" aria-label="Invisible Borders">
        <span className="display hero-word hero-word--first">INVISIBLE</span>
        <span className="display hero-word hero-word--second">BORDERS<span className="title-star" aria-hidden="true">✳</span></span>
      </div>
      <div className="hero-art-window"><WorldArtwork /><span className="art-stamp mono">FIND WHAT MAPS LEAVE OUT ↗</span></div>
      <div className="hero-bottom">
        <div className="hero-copy"><p className="eyebrow mono">FIELD NOTE N° 001 <span aria-hidden="true">—</span> A GAME OF HIDDEN LINES</p>
          <h1 id="headline">The world is divided in ways <em>no atlas shows.</em></h1>
          <p>Find the countries behind the numbers, from electricity to tourism. Name as many matching countries as you can in 30 seconds. Five rounds each day.</p>
          <p className="scope-note">LOCAL DAILY PREVIEW · NOT PUBLISHED</p>
        </div>
        <a className="button button--dark play-button" href={hashFor('daily')}><span>OPEN THE ATLAS</span><span className="button-arrow" aria-hidden="true">↗</span></a>
      </div>
      <div className="fine-rule" aria-hidden="true"><span></span>↓ THE WORLD IS NOT THE WHOLE PICTURE <span></span></div>
    </section>
  );
}

function Daily() {
  const query=new URLSearchParams(location.search);
  return ['map','edition','legacy'].some(key=>query.has(key)) ? <GeoLab/> : <NamingDaily/>;
}

function Atlas() {
  const [entries,setEntries]=useState<AtlasEntry[]>(()=>loadAtlas());
  useEffect(()=>{const refresh=()=>setEntries(loadAtlas());window.addEventListener('storage',refresh);window.addEventListener('focus',refresh);return()=>{window.removeEventListener('storage',refresh);window.removeEventListener('focus',refresh)};},[]);
  const named=namingScores();
  return <section className="inner-scene inner-scene--atlas" aria-labelledby="atlas-title">
    <div className="kicker mono">03 / PERSONAL ATLAS <span className="tag">LOCAL DEVICE / PILOT</span></div>
    <h1 id="atlas-title" className="display">THE MAPS <span>YOU FOUND.</span></h1>
    <p className="stage11-atlas-intro">Every completed five-round test on this device leaves a dated plate. Your scores stay in this browser. Clearing local storage or switching devices removes access; no account synchronisation exists.</p>
    {named.map(entry=><article className="stage11-atlas-entry" key={entry.day+entry.edition}><span className="mono">{entry.day} · {entry.edition==='statistics'?'WORLD STATISTICS':'WORLD NAMING'}</span><h2>{entry.total} countries named in five rounds</h2></article>)}
    {!entries.length && !named.length?<div className="atlas-empty"><div className="atlas-symbol" aria-hidden="true">◎<span>✳</span></div><div><p className="serif-accent">The first page is still blank.</p><p>Complete all five prototype rounds to collect a numbered plate.</p><a className="button button--dark" href={hashFor('daily')}>START THE FIVE-ROUND TEST →</a></div></div>:
    <div className="atlas-plates" style={{display:'grid',gap:'26px'}}>{entries.map((entry,i)=><article className="stage11-atlas-entry" key={`${entry.day}/${entry.edition}`}>
      <span className="mono">ATLAS PLATE N° {String(entries.length-i).padStart(3,'0')} · {entry.day}</span>
      <h2>FIVE HIDDEN BORDERS, ONE EXPEDITION.</h2>
      <strong className="atlas-score">{entry.total}<small> / 5000</small></strong>
      <ol>{entry.plates.map((plate,j)=><li key={plate.id}><span>FIELD {j+1} · {plate.skipped?'SKIPPED':`${plate.hits} HIT · ${plate.extras} EXTRA · ${plate.misses} MISSED`}</span><strong>{plate.score} / 1000</strong></li>)}</ol>
      <p className="mono" style={{fontSize:'11px'}}>PRE-RELEASE DAILY PREVIEW · NOT A VERIFIED PRODUCTION SCORE</p>
    </article>)}</div>}
  </section>;
}

function About() {
  return (
    <section className="inner-scene inner-scene--about" aria-labelledby="about-title">
      <div className="kicker mono">04 / FIELD GUIDE <span className="tag">STAGE 11</span></div>
      <h1 id="about-title" className="display">A MAP OF <span>WHAT WE DON'T</span> SEE.</h1>
      <div className="about-grid"><div><p className="serif-accent">Not every border is political.</p><p><strong>Invisible Borders</strong> is a geography game about the numbers behind everyday life. Type or tap countries in the timed Daily, play Claim &amp; Lock on the map, or guess a person from word clues.</p><p>Its eventual evidence will be versioned and sourced. Visual geography must remain separate from decoration. Each scheduled preview edition contains five rounds. The statistics questions use dated World Development Indicators. Each reveal links to its source. The map uses Natural Earth 1:50m Admin 0 Countries v5.1.1. The map follows Natural Earth’s de facto boundary conventions and marks disputes from the v5.1.1 snapshot. The pilot awaits independent editorial and geographic sign-off. This local-only pilot is not a publicly released rotating Daily.</p></div><div className="spec-plate mono"><span>PROTOTYPE / OPEN</span><strong>01 / Look</strong><strong>02 / Claim</strong><strong>03 / Reveal</strong><strong>04 / Collect</strong><small>ALL FOUR STEPS AVAILABLE IN LOCAL PRE-RELEASE FIVE-ROUND PILOT.</small></div></div>
    </section>
  );
}

function ErrorPreview({ back }: { back: () => void }) {
  return <section className="inner-scene error-scene" role="alert"><div className="kicker mono">ERROR / THE ATLAS IS FOLDED</div><h1 className="display">WRONG TURN.<br/><span>TRY AGAIN.</span></h1><p>This is a controlled demonstration of the application's error fallback. No progress was lost.</p><button className="button button--dark" onClick={back}>RETURN TO THE ATLAS <span aria-hidden="true">↩</span></button></section>;
}

export function App() {
  const view = useHashView();
  const [showError, setShowError] = useState(false);
  useEffect(() => { document.title = `${view === 'home' ? 'Invisible Borders' : `${view.toUpperCase()} — Invisible Borders`}`; window.scrollTo({ top: 0, behavior: 'auto' }); }, [view]);
  const content = showError ? <ErrorPreview back={() => setShowError(false)} /> : view === 'home' ? <Home /> : view === 'daily' ? <Daily /> : view === 'atlas' ? <Atlas /> : view === 'people' ? <Suspense fallback={<p role="status">Loading People…</p>}><PeopleGame/></Suspense> : <About />;
  return (
    <div className="site-shell">
      <a className="skip-link" href="#main" onClick={event=>{
        event.preventDefault();
        const main = document.getElementById('main');
        main?.focus({ preventScroll: true });
        main?.scrollIntoView({ behavior: 'instant' });
      }}>Skip to content</a>
      <header className="site-header"><a href={hashFor('home')} className="brand" aria-label="Invisible Borders home"><span aria-hidden="true" className="brand-mark">◉</span><span>IB<span className="brand-slash">/</span>ATLAS</span></a><Navigation active={view}/><span className="top-version mono">V1.1 / LOCAL PILOT</span></header>
      <main id="main" tabIndex={-1}>{content}</main>
      <footer className="site-footer"><span className="mono">© INVISIBLE BORDERS / EXPERIMENTAL ATLAS</span><span className="mono">STAGE 11 · NOT A RELEASED DAILY</span><button className="debug-error" type="button" onClick={() => setShowError(!showError)}>{showError ? 'Close error preview' : 'Preview error state'}</button></footer>
    </div>
  );
}
