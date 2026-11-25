import { useEffect, useRef, useState } from 'react';
import type { PointerEvent as ReactPointerEvent } from 'react';
import { initialRun, reduceRun, type RunAction, type RunState, type Outcome, validateRound } from '../game/engine';
import { localDay, loadDaily, saveDaily } from '../game/daily';
import { hintedCountries, readHint, redeemDailyHint } from '../game/hint';
import './geoLab.css';
import './stage10Reveal.css';
import './stage11Daily.css';

type Territory = { featureId: string; name: string; point: [number, number]; markerOffset?: [number, number] };
type Feature = { id: string; name: string; path: string; point: [number, number] };
type Round = { id: string; prompt: string; eligible: string[]; answers: string[] };
type Bundle = {format:string;status:string; viewBox:[number,number,number,number]; projection:string;source:{dataset:string;scale:string;upstreamRelease:string;productionBlocked:boolean};features:Feature[];disputedLines:{id:number;path:string}[];roster:Record<string,Territory>;pilots:Round[]};
type Editorial = { revealHeadline:string; explanation:string; scopeNotice:string; uncertaintyLabel:string; provenance:{title:string; publisher:string; version:string; url:string; releaseDate:string; documentationUrl?:string} };
type Edition = { day: string; id: string; roundIds: string[] };
type Schedule = { format: string; editions: Edition[]; legacyEditions: Edition[]; rounds: (Round & { editorial: Editorial; topic: string })[] };
type ResolvedEdition = { day: string; id: string; rounds: Round[] };
type Content = { geo: Bundle; copy: Record<string, Editorial>; editions: ResolvedEdition[]; legacy: ResolvedEdition[] };
const query = new URLSearchParams(window.location.search);
const ARCHIVE_DAY = query.get('edition');
// Date-only bookmarks from the original three-day pilot retain their original rounds.
const practiceRound = query.has('field') && ARCHIVE_DAY && /^[1-5]$/.test(query.get('round') ?? '') ? Number(query.get('round')) : 0;
const practiceUrl = (day: string, round?: number) =>
  `?field=1&edition=${day}${round ? '&round='+round : ''}#/daily`;
function startEdition(edition: ResolvedEdition, today: string) {
  const saved = !ARCHIVE_DAY && loadDaily(edition.rounds,today,edition.id);
  return saved || {...initialRun(edition.rounds), active: practiceRound ? practiceRound-1 : 0};
}
const LEGACY = query.has('legacy') || (ARCHIVE_DAY !== null && !query.has('field') &&
  ['2026-11-24','2026-11-25','2026-11-26'].includes(ARCHIVE_DAY));

function resolveSchedule(geo: Bundle, copy: Record<string, Editorial>, schedule: Schedule): Content {
  if (schedule.format !== 'invisible-borders/daily-preview/v1') throw new Error('Unknown Daily schedule format');
  const rounds = new Map(geo.pilots.map(round => [round.id, round]));
  const editorials = { ...copy };
  for (const round of schedule.rounds) {
    if (rounds.has(round.id)) throw new Error('Duplicate question ID');
    rounds.set(round.id, round);
    editorials[round.id] = round.editorial;
  }
  const days = new Set<string>();
  const editionIds = new Set<string>();
  const used = new Set<string>();
  const prompts = new Set<string>();
  const resolve = (entries: Edition[]) => entries.map(({ day, id, roundIds }) => {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(day) || new Date(day).toJSON()?.slice(0,10) !== day || days.has(day) || !id || editionIds.has(id) || roundIds.length !== 5) {
      throw new Error('Invalid Daily edition');
    }
    days.add(day);
    editionIds.add(id);
    return { day, id, rounds: roundIds.map(roundId => {
      const round = rounds.get(roundId);
      if (!round || !editorials[roundId] || used.has(roundId) || prompts.has(round.prompt.trim().toLowerCase())) throw new Error('Unknown or repeated question');
      validateRound(round);
      if (round.eligible.some(code => !geo.roster[code])) throw new Error('Unmapped Daily candidate');
      used.add(roundId);
      prompts.add(round.prompt.trim().toLowerCase());
      return round;
    }) };
  });
  const editions = resolve(schedule.editions);
  days.clear();
  return { geo, copy: editorials, editions, legacy: resolve(schedule.legacyEditions) };
}

const PAN_THRESHOLD = 6; // CSS pixels of movement before a tap becomes a drag.
const WIDTH=900,HEIGHT=452,INITIAL={x:0,y:0,width:WIDTH,height:HEIGHT};
const labels:Record<Outcome,string>={hit:'HIT',extra:'EXTRA',missed:'MISSED',ignored:'NOT A MATCH'};

function focusSection(node: HTMLElement) {
  node.focus({ preventScroll: true });
  node.scrollIntoView({ behavior: 'instant', block: 'start' });
}

export function GeoLab(){
  const [content,setContent]=useState<Content|null>(null);
  const [error,setError]=useState('');
  const [run,setRun]=useState<RunState|null>(null);
  const [viewport,setViewport]=useState(INITIAL);
  const [notice,setNotice]=useState('Select a country on the map.');
  const [practice,setPractice]=useState(false);
  const [saveNotice,setSaveNotice]=useState('');
  const [day,setDay]=useState(()=>localDay());
  const [hintRound,setHintRound]=useState(()=>readHint(localDay()));
  useEffect(()=>{
    const sync=()=>setHintRound(readHint(localDay()));
    window.addEventListener('storage',sync);
    return ()=>window.removeEventListener('storage',sync);
  },[]);
  const drag = useRef<{id:number; x:number; y:number; origin:typeof INITIAL; target:Element} | null>(null);
  const didPan = useRef(false);
  const revealRef = useRef<HTMLElement>(null);
  const nextPromptRef = useRef<HTMLHeadingElement>(null);
  const completeRef = useRef<HTMLElement>(null);
  const pendingFocus = useRef<'reveal'|'next'|null>(null);
  useEffect(()=>{
    const target = pendingFocus.current;
    const node = target === 'reveal' ? revealRef.current :
      target === 'next' ? (nextPromptRef.current ?? completeRef.current) : null;
    if (node) {
      pendingFocus.current = null;
      focusSection(node);
    }
  },[run]);
  const edition = (LEGACY ? content?.legacy : content?.editions)?.find(item => item.day === (ARCHIVE_DAY ?? day));
  useEffect(()=>{
    let alive = true;
    Promise.all([
      fetch('/data/geo/natural_earth_50m_pilot.json').then(r=>{if(!r.ok)throw new Error(`Geography HTTP ${r.status}`);return r.json() as Promise<Bundle>}),
      fetch('/data/geo/stage11_reveal_copy.json').then(r=>{if(!r.ok)throw new Error(`Editorial data HTTP ${r.status}`);return r.json() as Promise<Record<string,Editorial>>}),
      fetch('/data/geo/daily_preview_v1.json').then(r=>{if(!r.ok)throw new Error(`Daily schedule HTTP ${r.status}`);return r.json() as Promise<Schedule>}),
    ]).then(([geo,copy,schedule])=>{
      const loaded = resolveSchedule(geo,copy,schedule);
      if (!alive) return;
      const today = localDay();
      const selected = (LEGACY ? loaded.legacy : loaded.editions).find(item => item.day === (ARCHIVE_DAY ?? today));
      setDay(today);
      setContent(loaded);
      if (selected) setRun(startEdition(selected,today));
    }).catch(e=>{if(alive)setError(e instanceof Error?e.message:'Data load failed')});
    return ()=>{alive=false};
  },[]);
  const dispatch = (action:RunAction) => {
    if (edition) setRun(state => state ? reduceRun(state, action, edition.rounds) : state);
  };
  useEffect(()=>{
    if(!edition||!run||practice||ARCHIVE_DAY)return;
    const saved=saveDaily(run,edition.rounds,day,edition.id);
    // The notice reflects the result of the localStorage write.
    // eslint-disable-next-line react-hooks/set-state-in-effect
    setSaveNotice(saved?'Saved on this device':'Local saving is unavailable; progress may be lost');
  },[run,edition,practice,day]);
  useEffect(()=>{
    const refresh = () => {
      const today = localDay();
      if (today === day || !content) return;
      const selected = (LEGACY ? content.legacy : content.editions).find(item => item.day === (ARCHIVE_DAY ?? today));
      setDay(today);
      if (ARCHIVE_DAY && edition === selected) return;
      setRun(selected ? (startEdition(selected,today)) : null);
      setHintRound(readHint(today));
      setPractice(false);
      setViewport(INITIAL);
      setNotice('A new local date has opened.');
    };
    const timer = window.setInterval(refresh, 15_000);
    document.addEventListener('visibilitychange', refresh);
    window.addEventListener('focus', refresh);
    return () => {
      window.clearInterval(timer);
      document.removeEventListener('visibilitychange', refresh);
      window.removeEventListener('focus', refresh);
    };
  },[content,day,edition]);
  if(error)return <div className="geo-error" role="alert"><h2>THE DATA IS MISSING</h2><p>{error}. We cannot safely score an unverified question.</p><button onClick={()=>window.location.reload()}>RETRY</button></div>;
  if(!content)return <div className="geo-loading" role="status">PREPARING THE MAP INSTRUMENT…</div>;
  const archiveLinks = <details>
    <summary>Play any level · 10 days / 50 puzzles</summary>
    <ol className="practice-days">{content.editions.map(item=><li key={item.id}><a href={practiceUrl(item.day)}>{item.day}</a>
      <ol>{item.rounds.map((r,i)=><li key={r.id}><a href={practiceUrl(item.day,i+1)}>{r.prompt}</a></li>)}</ol>
    </li>)}</ol>
    <ul>{content.legacy.map(item=><li key={item.id}><a href={`?legacy=1&edition=${item.day}#/daily`}>Original pilot · {item.day}</a></li>)}</ul>
    {content.legacy.some(item=>item.day===day) && !LEGACY && <p><a href="?legacy=1#/daily">Open today’s original pilot and resume saved progress</a></p>}
    {(ARCHIVE_DAY||LEGACY)&&<a href={window.location.pathname+'#/daily'}>RETURN TO TODAY</a>}
  </details>;
  if(!edition||!run)return <section className="geolab">
    <h1 className="display geo-heading">NO EDITION FOR THIS DATE</h1>
    <p>Preview editions are scheduled for {content.editions[0].day} through {content.editions.at(-1)?.day}. Choose any edition or individual puzzle below for practice.</p>
    {archiveLinks}
  </section>;
  const {geo:data, copy:editorials} = content;
  const rounds = edition.rounds;
  const round=rounds[run.active],copy=editorials[round.id],result=run.results[run.active];
  const revealed=run.phase!=='choosing';
  const eligible=new Set(round.eligible),claimed=new Set(run.claims);
  const byFeatureId=new Map(Object.entries(data.roster).map(([code,item])=>[item.featureId,code]));
  const ordered=[...round.eligible].sort((a,b)=>data.roster[a].name.localeCompare(data.roster[b].name,'en'));
  const shortlist=!revealed && !practice && !ARCHIVE_DAY && hintRound===round.id ? hintedCountries(round) : null;
  const pins=ordered.flatMap(code=>{
    const {point,markerOffset}=data.roster[code];
    return markerOffset?[{code,point,markerOffset}]:[];
  });
  const outcome=(code:string):Outcome|undefined => revealed&&result ? result.stateByCode[code] : undefined;
  const select=(code:string)=>{
    if(revealed||!eligible.has(code))return;
    dispatch({type:'TOGGLE',code});setNotice(`${data.roster[code].name} ${claimed.has(code)?'removed':'claimed'}.`);
  };
  const zoom=(factor:number)=>setViewport(prev=>{
    const width=Math.min(WIDTH,Math.max(WIDTH/5,prev.width/factor)),height=width*HEIGHT/WIDTH;
    return {width,height,x:Math.min(WIDTH-width,Math.max(0,prev.x+(prev.width-width)/2)),y:Math.min(HEIGHT-height,Math.max(0,prev.y+(prev.height-height)/2))};
  });
  const pointerDown = (event: ReactPointerEvent<SVGSVGElement>) => {
    if (!event.isPrimary || event.button !== 0) return;
    didPan.current = false;
    drag.current = {id:event.pointerId, x:event.clientX, y:event.clientY, origin:viewport, target:event.target as Element};
    // Capture on the original country or marker so a tap retains its native click target.
    (event.target as Element).setPointerCapture(event.pointerId);
  };
  const pointerMove = (event: ReactPointerEvent<SVGSVGElement>) => {
    const gesture = drag.current;
    if (!gesture || event.pointerId !== gesture.id) return;
    const dx = event.clientX - gesture.x;
    const dy = event.clientY - gesture.y;
    if (!didPan.current && Math.hypot(dx,dy) < PAN_THRESHOLD) return;
    didPan.current = true;
    const rect = event.currentTarget.getBoundingClientRect();
    const {origin} = gesture;
    setViewport({...origin,
      x: Math.min(WIDTH-origin.width, Math.max(0,origin.x-dx*origin.width/rect.width)),
      y: Math.min(HEIGHT-origin.height, Math.max(0,origin.y-dy*origin.height/rect.height)),
    });
  };
  const pointerUp = (event: ReactPointerEvent<SVGSVGElement>) => {
    const gesture = drag.current;
    if (!gesture || gesture.id !== event.pointerId) return;
    drag.current = null;
    if (revealed || didPan.current || Math.hypot(event.clientX-gesture.x,event.clientY-gesture.y)>=PAN_THRESHOLD) return;
    const place = gesture.target.closest('[data-marker-code],[data-country]');
    const code = place?.getAttribute('data-marker-code') || place?.getAttribute('data-code');
    if (code && eligible.has(code)) select(code);
    else if (place) setNotice(`${place.getAttribute('data-country')} is outside this puzzle’s playable map.`);
  };
  const endGesture = (event: ReactPointerEvent<SVGSVGElement>) => {
    if (event.pointerId === drag.current?.id) drag.current = null;
  };
  const advance=()=>{pendingFocus.current='next';dispatch({type:'NEXT'});setViewport(INITIAL);setNotice('Next round opened.');};
  const nextPracticeDay = practiceRound===5
    ? content.editions[(content.editions.findIndex(item=>item.id===edition.id)+1)%content.editions.length].day
    : edition.day;
  const total=run.results.reduce((sum,item)=>sum+(item?.score??0),0);
  return <section className="geolab stage10 stage12" data-scene={['ib-cldr49-003','ib-cldr49-005'].includes(round.id)?'weekend':'geography'} data-phase={revealed?'revealed':'choosing'} aria-labelledby="lab-title">
    <header className="daily-mast"><h1 className="display" id="lab-title">Daily expedition</h1>
      <p className="mono" aria-live="polite">{ARCHIVE_DAY?`PRACTICE · ${edition.day} · NO SAVING`:practice?'PRACTICE MODE · NO SAVING':`${day} · ${saveNotice}`}</p>
    </header>
    {archiveLinks}
    {run.phase==='complete'?<section ref={completeRef} tabIndex={-1} className="pilot-complete" aria-label="Pilot complete">
      <span className="mono">{ARCHIVE_DAY||practice?'PRACTICE / COMPLETE':'LOCAL DAILY TEST / COMPLETE'}</span><h2 className="display">THE LINES <em>YOU FOUND.</em></h2><strong className="pilot-total">{total}<small> / 5000</small></strong>
      <p>{ARCHIVE_DAY||practice?'Five rounds complete. Archive and practice scores are not saved.':'Five rounds complete. Your atlas plate is stored locally when browser saving is available.'}</p>
      <ol>{run.results.map((r,i)=><li key={i}>PLATE {String(i+1).padStart(2,'0')} <strong>{r?.score ?? 0} / 1000</strong>{r?.skipped?' · SKIPPED':''}</li>)}</ol>
      <a className="stage11-atlas-link" href="#/atlas">OPEN YOUR PERSONAL ATLAS →</a><button onClick={()=>{pendingFocus.current='next';setPractice(true);setRun(initialRun(rounds));setViewport(INITIAL);setNotice('Unsaved practice restarted.')}}>PRACTICE AGAIN — UNSAVED ↺</button>
    </section>:<div className="geo-main">
      <div className="geo-instrument">
        <div className="stage12-moodstrip" aria-hidden="true"/>
        <div className="geo-question mono"><span>ROUND {run.active+1} / {rounds.length}</span><span>{round.eligible.length} PLAYABLE PLACES</span></div>
        <h2 ref={nextPromptRef} tabIndex={-1}>{round.prompt}</h2>
        {round.prompt.includes('CLDR') && <p className="term-note">CLDR is the Unicode Common Locale Data Repository, a collection of language and regional conventions.{round.prompt.includes('de facto') && ' De facto official means a language serves an official role in practice.'}</p>}
        {round.prompt.includes('km²') && <p className="term-note">Area is shown in square kilometres (km²), then square miles (mi²).</p>}
        <div className="geo-map-frame">
          <svg className={`geo-canvas ${revealed?'geo-canvas--revealed':''}`} viewBox={`${viewport.x} ${viewport.y} ${viewport.width} ${viewport.height}`} xmlns="http://www.w3.org/2000/svg" aria-label="World map. Tab to a country and press Enter or Space to claim it." onPointerDown={pointerDown} onPointerMove={pointerMove} onPointerUp={pointerUp} onPointerCancel={endGesture} onLostPointerCapture={endGesture}
            onClickCapture={event=>{
              // Pointer taps are handled on release. Keep assistive-technology clicks available.
              if (event.detail > 0) event.stopPropagation();
            }}>
            <rect width={WIDTH} height={HEIGHT} fill="#173E85"/>
            {data.features.map(f=>{const code=byFeatureId.get(f.id),ok=Boolean(code&&eligible.has(code)),status=code?outcome(code):undefined;return <path key={f.id} data-code={code??''} data-country={f.name} data-feature-id={f.id} d={f.path} fillRule="evenodd" className={`geo-country ${ok?'geo-country--eligible':'geo-country--context'} ${shortlist && code && !shortlist.has(code)?'hint-excluded':''} ${code&&claimed.has(code)?'geo-country--selected':''} ${status?'geo-country--'+status:''}`} onClick={!revealed?()=>{if(ok&&code)select(code);else setNotice(`${f.name} is outside this puzzle’s playable map.`);}:undefined} role={ok?'button':undefined} tabIndex={ok?0:undefined} aria-hidden={!ok || undefined}
              aria-label={ok&&code?data.roster[code].name:undefined} aria-pressed={ok&&code?claimed.has(code):undefined}
              aria-disabled={ok?revealed:undefined}
              aria-description={status?labels[status]:shortlist && code && !shortlist.has(code)?'Ruled out by hint':undefined}
              onKeyDown={ok&&code?event=>{if(event.key==='Enter'||event.key===' '){event.preventDefault();select(code);}}:undefined}><title>{ok&&code?`${data.roster[code].name} — ${revealed&&status?labels[status]:claimed.has(code)?'claimed':'not claimed'}`:f.name}</title></path>})}
            {ordered.map(code=>{
              const status=outcome(code);
              const symbol=status && status!=='ignored'?{hit:'✓',extra:'×',missed:'○'}[status]:claimed.has(code)?'✓':null;
              if(!symbol||data.roster[code].markerOffset)return null;
              const [x,y]=data.roster[code].point;
              return <text key={code} className="result-symbol" x={x} y={y} aria-hidden="true">{symbol}</text>;
            })}
            <g className="geo-disputed" aria-hidden="true" pointerEvents="none">
              {data.disputedLines.map(line=><path key={line.id} d={line.path} fill="none" stroke="#753D51" strokeWidth="1.25" strokeDasharray="3 2" vectorEffect="non-scaling-stroke"/>)}
            </g>
            {pins.map(({code,point,markerOffset},index)=>{
              const [dx,dy]=markerOffset,status=outcome(code);
              return <g key={code} transform={`translate(${point[0]} ${point[1]})`} aria-hidden="true">
                {(dx!==0||dy!==0)&&<line x2={dx} y2={dy} stroke="#F4C64D" strokeWidth="1.5" pointerEvents="none"/>}
                <g data-marker-code={code} transform={`translate(${dx} ${dy})`} onClick={!revealed?()=>select(code):undefined} className={`geo-pin ${shortlist && !shortlist.has(code)?'hint-excluded':''} ${claimed.has(code)?'geo-pin--selected':''} ${status?'geo-pin--'+status:''}`}>
                  <circle r="10"/><text textAnchor="middle" y="3.5">{status && status!=='ignored'?{hit:'✓',extra:'×',missed:'○'}[status]:claimed.has(code)?'✓':index+1}</text>
                  <title>{data.roster[code].name}: selection marker. {status?labels[status]:''}</title>
                </g>
              </g>;
            })}
            <g className="geo-decoration" aria-hidden="true" pointerEvents="none"><path d="M40 36l30 0 M55 21l0 30" stroke="#F4C64D" strokeWidth="1.5"/><text x="80" y="33" fontSize="12" fill="#F4C64D" fontFamily="monospace">IB / GEOGRAPHICAL INSTRUMENT</text></g>
          </svg>
          <div className="geo-legend mono">{revealed?'✓ HIT · × EXTRA · ○ MISSED':'✓ CLAIMED'}<span><i className="geo-key geo-key--disputed"/>DISPUTED BOUNDARY</span></div>
        </div>
        <div className="geo-toolbar"><div className="geo-zoom" role="group" aria-label="Map zoom"><button onClick={()=>zoom(1.8)} aria-label="Zoom in">+</button><button onClick={()=>zoom(1/1.8)} aria-label="Zoom out">−</button><button onClick={()=>setViewport(INITIAL)} aria-label="Reset map">⟲</button></div></div>
        <p className="geo-hint mono">{revealed?'LOCKED / EXPLORE THE RESULT':'TAP TO CLAIM · ZOOM IN AND DRAG TO EXPLORE · ENTER TO CLAIM WITH THE KEYBOARD'}</p>
      </div>
      <div className="geo-roster-panel">
        <div className="geo-count"><strong>{run.claims.length}<span>/{round.eligible.length}</span></strong><span className="mono">{revealed?'CLAIMS LOCKED':'PLACES CLAIMED'}</span></div>
        {!revealed&&<div className="geo-actions"><button onClick={()=>dispatch({type:'UNDO'})} disabled={!run.claims.length}>UNDO</button><button onClick={()=>dispatch({type:'CLEAR'})} disabled={!run.claims.length}>CLEAR</button></div>}
        {!revealed && !ARCHIVE_DAY && !practice && <button className="geo-roster-toggle" disabled={Boolean(hintRound)} onClick={async()=>{
          const saved=await redeemDailyHint(day,round.id);
          if(localDay()!==day)return;
          setHintRound(saved);
          setNotice(saved===round.id?'Hint applied. Dashed country outlines mark places ruled out.':saved?'Daily hint already used.':'Saving is unavailable. The hint could not be redeemed.');
        }}>{shortlist?'Hint active · dashed outlines ruled out':hintRound?'Daily hint used':'Narrow this map · 1 daily hint'}</button>}
        <div className="geo-a11y-status" aria-live="polite">{notice}</div>
        {!revealed?<div className="commit-zone"><p className="mono">ONE COMMITMENT PER ROUND · NO TIMER</p><button className="commit-button" disabled={!run.claims.length} onClick={()=>{pendingFocus.current='reveal';dispatch({type:'LOCK'});setNotice('Answer locked. Inspect the results.')}}>LOCK THE MAP ↗</button><button className="skip-button" onClick={()=>{pendingFocus.current='reveal';dispatch({type:'SKIP'});setNotice('Round skipped. Score is zero.')}}>SKIP / REVEAL WITHOUT CLAIMS</button></div>:result&&<section ref={revealRef} tabIndex={-1} className="reveal-zone" aria-label="Answer reveal"><span className="mono">FIELD RESULT / {result.skipped?'SKIPPED':'COMMITTED'}</span><strong className="reveal-score">{result.score}<small> / 1000</small></strong><div className="reveal-counts"><span><b>{result.tp}</b> HIT</span><span><b>{result.fp}</b> EXTRA</span><span><b>{result.fn}</b> MISSED</span></div><p className="reveal-plain">You found {result.tp} of {result.totalAnswers} matching places and added {result.fp} extras. Selecting all places earns zero.</p><h3>{copy.revealHeadline}</h3><p>{copy.explanation}</p><p className="geo-source-note">{copy.scopeNotice}</p><details><summary>HOW SCORE & SOURCE WORK</summary><p>Your exact set earns 1,000. The score balances finding true places with avoiding extras, after removing the points for selecting every candidate. Each country counts once, regardless of land area.</p><p>{copy.uncertaintyLabel}</p><p><a href={copy.provenance.url} target="_blank" rel="noreferrer">{copy.provenance.title} ({copy.provenance.version})</a> — {copy.provenance.publisher}; {round.id.startsWith('field-stats-')?'observation year':'published'} {copy.provenance.releaseDate}. The score uses the named source rule for this round.</p></details>{practiceRound ? <a className="commit-button next-button" href={practiceUrl(nextPracticeDay,practiceRound%5+1)}>NEXT PRACTICE PUZZLE →</a> : <button className="commit-button next-button" onClick={advance}>{run.active<rounds.length-1?'NEXT ROUND →':'SEE YOUR ATLAS →'}</button>}</section>}
      </div>
    </div>}
  <details className="daily-notes"><summary>Map and sources</summary><p role="note">Local five-round pre-release pilot. Natural Earth 1:50m v5.1.1 supplies the map. Dashes mark disputed boundaries. Statistical rounds use dated <a href="https://databank.worldbank.org/source/world-development-indicators">World Development Indicators</a>. Country records come from the <a href="https://github.com/mledoze/countries">Countries database</a> (<a href="https://opendatacommons.org/licenses/odbl/1-0/">Open Database License (ODbL) 1.0</a>). Language status and original pilot questions use the Unicode Common Locale Data Repository (CLDR), a collection of language and regional conventions. Independent review is pending.</p></details>
  </section>;
}
