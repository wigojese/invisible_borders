import { useEffect, useRef, useState } from 'react';
import type { PointerEvent as ReactPointerEvent } from 'react';
import { initialRun, reduceRun, type RunAction, type RunState, type Outcome, validateRound } from '../game/engine';
import { localDay, loadDaily, saveDaily } from '../game/daily';
import './geoLab.css';
import './stage10Reveal.css';
import './stage11Daily.css';

type Territory = { featureId: string; name: string; point: [number, number]; markerOffset?: [number, number] };
type Feature = { id: string; name: string; path: string; point: [number, number] };
type Round = { id: string; prompt: string; eligible: string[]; answers: string[] };
type Bundle = {format:string;status:string; viewBox:[number,number,number,number]; projection:string;source:{dataset:string;scale:string;upstreamRelease:string;productionBlocked:boolean};features:Feature[];disputedLines:{id:number;path:string}[];roster:Record<string,Territory>;pilots:Round[]};
type Editorial = { revealHeadline:string; explanation:string; scopeNotice:string; uncertaintyLabel:string; provenance:{title:string; publisher:string; version:string; url:string; releaseDate:string; documentationUrl?:string} };
type Mode='select'|'move';
const WIDTH=900,HEIGHT=452,INITIAL={x:0,y:0,width:WIDTH,height:HEIGHT};
const labels:Record<Outcome,string>={hit:'HIT',extra:'EXTRA',missed:'MISSED',ignored:'NOT A MATCH'};

export function GeoLab(){
  const [data,setData]=useState<Bundle|null>(null);
  const [editorials,setEditorials]=useState<Record<string,Editorial>|null>(null);
  const [error,setError]=useState('');
  const [run,setRun]=useState<RunState|null>(null);
  const [mode,setMode]=useState<Mode>('select');
  const [viewport,setViewport]=useState(INITIAL);
  const [listOpen,setListOpen]=useState(true);
  const [notice,setNotice]=useState('Select a place on the map or in the list.');
  const [practice,setPractice]=useState(false);
  const [saveNotice,setSaveNotice]=useState('');
  const [day,setDay]=useState(()=>localDay());
  const drag=useRef<null|{x:number;y:number;origin:typeof INITIAL}>(null);
  useEffect(()=>{
    let alive=true;
    Promise.all([
      fetch('/data/geo/natural_earth_50m_pilot.json').then(r=>{if(!r.ok)throw new Error(`Geography HTTP ${r.status}`);return r.json() as Promise<Bundle>}),
      fetch('/data/geo/stage11_reveal_copy.json').then(r=>{if(!r.ok)throw new Error(`Editorial data HTTP ${r.status}`);return r.json() as Promise<Record<string,Editorial>>}),
    ]).then(([geo,copy])=>{
      geo.pilots.forEach(validateRound);
      if(geo.pilots.some(r=>!copy[r.id]))throw new Error('Missing verified editorial copy');
      if(alive){
        const today=localDay();
        setDay(today);
        setData(geo);
        setEditorials(copy);
        setRun(loadDaily(geo.pilots,today)??initialRun(geo.pilots));
        setError('');
      }
    }).catch(e=>{if(alive)setError(e instanceof Error?e.message:'Data load failed')});
    return ()=>{alive=false};
  },[]);
  const dispatch=(a:RunAction)=>{if(!data)return;setRun(s=>s?reduceRun(s,a,data.pilots):s)};
  useEffect(()=>{
    if(!data||!run||practice)return;
    const saved=saveDaily(run,data.pilots,day);
    // The notice reflects the result of the localStorage write.
    // eslint-disable-next-line react-hooks/set-state-in-effect
    setSaveNotice(saved?'Saved on this device':'Local saving is unavailable; progress may be lost');
  },[run,data,practice,day]);
  useEffect(()=>{const handle=()=>{const today=localDay();if(today!==day&&data){setDay(today);setRun(loadDaily(data.pilots,today)??initialRun(data.pilots));setPractice(false);}};document.addEventListener('visibilitychange',handle);return()=>document.removeEventListener('visibilitychange',handle)},[data,day]);
  if(error)return <div className="geo-error" role="alert"><h2>THE DATA IS MISSING</h2><p>{error}. We cannot safely score an unverified question.</p><button onClick={()=>window.location.reload()}>RETRY</button></div>;
  if(!data||!run||!editorials)return <div className="geo-loading" role="status">PREPARING THE MAP INSTRUMENT…</div>;
  const round=data.pilots[run.active],copy=editorials[round.id],result=run.results[run.active];
  const revealed=run.phase!=='choosing';
  const eligible=new Set(round.eligible),claimed=new Set(run.claims);
  const byFeatureId=new Map(Object.entries(data.roster).map(([code,item])=>[item.featureId,code]));
  const pins=round.eligible.flatMap(code=>{
    const {point,markerOffset}=data.roster[code];
    return markerOffset?[{code,point,markerOffset}]:[];
  });
  const outcome=(code:string):Outcome|undefined => revealed&&result ? result.stateByCode[code] : undefined;
  const select=(code:string)=>{
    if(mode!=='select'||revealed||!eligible.has(code))return;
    dispatch({type:'TOGGLE',code});setNotice(`${data.roster[code].name} ${claimed.has(code)?'removed':'claimed'}.`);
  };
  const zoom=(factor:number)=>setViewport(prev=>{
    const width=Math.min(WIDTH,Math.max(WIDTH/5,prev.width/factor)),height=width*HEIGHT/WIDTH;
    return {width,height,x:Math.min(WIDTH-width,Math.max(0,prev.x+(prev.width-width)/2)),y:Math.min(HEIGHT-height,Math.max(0,prev.y+(prev.height-height)/2))};
  });
  const pointerDown=(e:ReactPointerEvent<SVGSVGElement>)=>{if(mode!=='move')return;drag.current={x:e.clientX,y:e.clientY,origin:viewport};e.currentTarget.setPointerCapture(e.pointerId);e.preventDefault()};
  const pointerMove=(e:ReactPointerEvent<SVGSVGElement>)=>{const d=drag.current;if(mode!=='move'||!d)return;const rect=e.currentTarget.getBoundingClientRect();const dx=(e.clientX-d.x)*d.origin.width/rect.width,dy=(e.clientY-d.y)*d.origin.height/rect.height;setViewport({...d.origin,x:Math.min(WIDTH-d.origin.width,Math.max(0,d.origin.x-dx)),y:Math.min(HEIGHT-d.origin.height,Math.max(0,d.origin.y-dy))})};
  const advance=()=>{dispatch({type:'NEXT'});setViewport(INITIAL);setMode('select');setNotice('Next round opened.');};
  const total=run.results.reduce((sum,item)=>sum+(item?.score??0),0);
  return <section className="geolab stage10 stage12" data-scene={['ib-cldr49-003','ib-cldr49-005'].includes(round.id)?'weekend':'calendar'} data-phase={revealed?'revealed':'choosing'} aria-labelledby="lab-title">
    <div className="geo-topline mono"><span>02 / THE DAILY EXPEDITION</span><span className="geo-status">STAGE 11 · DAILY-FIVE PILOT</span></div>
    <h1 className="display geo-heading" id="lab-title">THE MAP <span>HAS EDGES.</span><br/>THE RULES DON'T.</h1>
    <p className="geo-subtitle">Select the countries that match a researched rule. <strong>Lock to see what you found—and what you missed.</strong></p>
    <p className="stage11-save-note mono" aria-live="polite">{practice?'PRACTICE MODE · NO SAVING':`LOCAL TEST DATE ${day} · ${saveNotice}`}</p>
    <div className="geo-warning" role="note"><strong>FIVE-ROUND PRE-RELEASE PILOT / NOT A PUBLISHED DAILY.</strong> Pilot answers were checked against pinned CLDR 49 source files. Independent editorial review is pending. Map: Natural Earth 1:50m Admin 0 Countries v5.1.1, shown as a v5.1.1 historical snapshot with de facto boundaries. Dashed lines indicate disputed boundaries in that source. Markers help select Singapore, Bahrain and Qatar. Independent geographic review is pending. Same test questions repeat on new dates.</div>
    {run.phase==='complete'?<section className="pilot-complete" aria-label="Pilot complete">
      <span className="mono">{practice?'PRACTICE / COMPLETE':'LOCAL DAILY TEST / COMPLETE'}</span><h2 className="display">THE LINES <em>YOU FOUND.</em></h2><strong className="pilot-total">{total}<small> / 5000</small></strong>
      <p>Five CLDR-based test rounds completed. The score and atlas are saved locally for this date, unless you're in unsaved practice mode. This is not a released rotating Daily or a public leaderboard.</p>
      <ol>{run.results.map((r,i)=><li key={i}>PLATE {String(i+1).padStart(2,'0')} <strong>{r?.score ?? 0} / 1000</strong>{r?.skipped?' · SKIPPED':''}</li>)}</ol>
      <a className="stage11-atlas-link" href="#/atlas">OPEN YOUR PERSONAL ATLAS →</a><button onClick={()=>{setPractice(true);setRun(initialRun(data.pilots));setViewport(INITIAL);setMode('select');setNotice('Unsaved practice restarted.')}}>PRACTICE AGAIN — UNSAVED ↺</button>
    </section>:<div className="geo-main">
      <div className="geo-instrument">
        <div className="stage12-moodstrip" aria-hidden="true"/>
        <div className="geo-question mono"><span>ROUND {run.active+1} / {data.pilots.length}</span><span>{round.eligible.length} ELIGIBLE PLACES</span></div>
        <h2>{round.prompt}</h2>
        <div className="geo-map-frame">
          <svg className={`geo-canvas geo-canvas--${mode} ${revealed?'geo-canvas--revealed':''}`} viewBox={`${viewport.x} ${viewport.y} ${viewport.width} ${viewport.height}`} xmlns="http://www.w3.org/2000/svg" aria-label="World map. The territory list below is the accessible alternative." onPointerDown={pointerDown} onPointerMove={pointerMove} onPointerUp={()=>drag.current=null} onPointerCancel={()=>drag.current=null}>
            <defs><pattern id="ib-extra" width="7" height="7" patternUnits="userSpaceOnUse"><rect width="7" height="7" fill="#EA6249"/><path d="M-2 7L7 -2 M3 9L9 3" stroke="#161927" strokeWidth="2"/></pattern><pattern id="ib-missed" width="7" height="7" patternUnits="userSpaceOnUse"><rect width="7" height="7" fill="#F8CD52"/><circle cx="3.5" cy="3.5" r="1.8" fill="#172A47"/></pattern></defs>
            <rect width={WIDTH} height={HEIGHT} fill="#173E85"/>
            {data.features.map(f=>{const code=byFeatureId.get(f.id),ok=Boolean(code&&eligible.has(code)),status=code?outcome(code):undefined;return <path key={f.id} data-code={code??''} data-country={f.name} data-feature-id={f.id} d={f.path} fillRule="evenodd" className={`geo-country ${ok?'geo-country--eligible':'geo-country--context'} ${code&&claimed.has(code)?'geo-country--selected':''} ${status?'geo-country--'+status:''}`} onClick={ok&&code&&!revealed?()=>select(code):undefined} aria-hidden="true"><title>{ok&&code?`${data.roster[code].name} — ${revealed&&status?labels[status]:claimed.has(code)?'claimed':'not claimed'}`:f.name}</title></path>})}
            <g className="geo-disputed" aria-hidden="true" pointerEvents="none">
              {data.disputedLines.map(line=><path key={line.id} d={line.path} fill="none" stroke="#753D51" strokeWidth="1.25" strokeDasharray="3 2" vectorEffect="non-scaling-stroke"/>)}
            </g>
            {pins.map(({code,point,markerOffset},index)=>{
              const [dx,dy]=markerOffset,status=outcome(code);
              return <g key={code} transform={`translate(${point[0]} ${point[1]})`} aria-hidden="true">
                {(dx!==0||dy!==0)&&<line x2={dx} y2={dy} stroke="#F4C64D" strokeWidth="1.5" pointerEvents="none"/>}
                <g data-marker-code={code} transform={`translate(${dx} ${dy})`} onClick={!revealed?()=>select(code):undefined} className={`geo-pin ${claimed.has(code)?'geo-pin--selected':''} ${status?'geo-pin--'+status:''}`}>
                  <circle r="10"/><text textAnchor="middle" y="3.5">{index+1}</text>
                  <title>{data.roster[code].name}: selection marker. {status?labels[status]:''}</title>
                </g>
              </g>;
            })}
            <g className="geo-decoration" aria-hidden="true" pointerEvents="none"><path d="M40 36l30 0 M55 21l0 30" stroke="#F4C64D" strokeWidth="1.5"/><text x="80" y="33" fontSize="12" fill="#F4C64D" fontFamily="monospace">IB / GEOGRAPHICAL INSTRUMENT</text></g>
          </svg>
          <div className="geo-legend mono">{revealed?<><span><i className="geo-key key-hit"/>HIT ✓</span><span><i className="geo-key key-extra"/>EXTRA ×</span><span><i className="geo-key key-missed"/>MISSED ○</span></>:<><span><i className="geo-key geo-key--eligible"/>CANDIDATE</span><span><i className="geo-key geo-key--claimed"/>CLAIMED</span><span><i className="geo-key geo-key--dot"/>LOCATION MARKER</span></>}<span><i className="geo-key geo-key--disputed"/>DISPUTED BOUNDARY</span></div>
        </div>
        <div className="geo-toolbar"><div className="geo-mode" role="group" aria-label="Map interaction mode"><button className={mode==='select'?'active':''} onClick={()=>setMode('select')} aria-pressed={mode==='select'}>SELECT</button><button className={mode==='move'?'active':''} onClick={()=>setMode('move')} aria-pressed={mode==='move'}>MOVE</button></div><div className="geo-zoom" role="group" aria-label="Map zoom"><button onClick={()=>zoom(1.8)} aria-label="Zoom in">+</button><button onClick={()=>zoom(1/1.8)} aria-label="Zoom out">−</button><button onClick={()=>setViewport(INITIAL)} aria-label="Reset map">⟲</button></div></div>
        <p className="geo-hint mono">{revealed?'LOCKED / EXPLORE THE RESULT':'TAP A MARKED COUNTRY OR USE THE LIST / SWITCH TO MOVE TO PAN'}</p>
      </div>
      <div className="geo-roster-panel">
        <div className="geo-count"><strong>{run.claims.length}<span>/{round.eligible.length}</span></strong><span className="mono">{revealed?'CLAIMS LOCKED':'PLACES CLAIMED'}</span></div>
        {!revealed&&<div className="geo-actions"><button onClick={()=>dispatch({type:'UNDO'})} disabled={!run.claims.length}>UNDO</button><button onClick={()=>dispatch({type:'CLEAR'})} disabled={!run.claims.length}>CLEAR</button></div>}
        <button className="geo-roster-toggle" aria-expanded={listOpen} onClick={()=>setListOpen(!listOpen)}>CANDIDATE TERRITORIES <span>{listOpen?'−':'+'}</span></button>
        {listOpen&&<div className="geo-roster" role="group" aria-label="Eligible territory list">{round.eligible.map(code=>{const t=data.roster[code],held=claimed.has(code),status=outcome(code);return <button key={code} data-code={code} className={`geo-roster-item ${held?'selected':''} ${status?'result-'+status:''}`} disabled={revealed} aria-pressed={held} onClick={()=>{if(mode==='move')setMode('select');dispatch({type:'TOGGLE',code});setNotice(`${t.name} ${held?'removed':'claimed'}.`)}}><span className="geo-check" aria-hidden="true">{status?({hit:'✓',extra:'×',missed:'○',ignored:'–'}[status]):held?'✓':'+'}</span><span>{t.name}{t.markerOffset&&<small>LOCATION MARKER</small>}{status&&<small>{labels[status]}</small>}</span></button>})}</div>}
        <div className="geo-a11y-status" aria-live="polite">{notice}</div>
        {!revealed?<div className="commit-zone"><p className="mono">ONE COMMITMENT PER ROUND · NO TIMER</p><button className="commit-button" disabled={!run.claims.length} onClick={()=>{dispatch({type:'LOCK'});setNotice('Answer locked. Inspect the results.')}}>LOCK THE MAP ↗</button><button className="skip-button" onClick={()=>{dispatch({type:'SKIP'});setNotice('Round skipped. Score is zero.')}}>SKIP / REVEAL WITHOUT CLAIMS</button></div>:result&&<section className="reveal-zone" aria-label="Answer reveal" aria-live="polite"><span className="mono">FIELD RESULT / {result.skipped?'SKIPPED':'COMMITTED'}</span><strong className="reveal-score">{result.score}<small> / 1000</small></strong><div className="reveal-counts"><span><b>{result.tp}</b> HIT</span><span><b>{result.fp}</b> EXTRA</span><span><b>{result.fn}</b> MISSED</span></div><p className="reveal-plain">You found {result.tp} of {result.totalAnswers} matching places and added {result.fp} extras. Selecting all places earns zero.</p><h3>{copy.revealHeadline}</h3><p>{copy.explanation}</p><p className="geo-source-note">{copy.scopeNotice}</p><details><summary>HOW SCORE & SOURCE WORK</summary><p>Your exact set earns 1,000. The score balances finding true places with avoiding extras, after removing the points for blindly selecting all 16. Each country counts once, regardless of land area.</p><p>{copy.uncertaintyLabel}</p><p><a href={copy.provenance.url} target="_blank" rel="noreferrer">{copy.provenance.title} ({copy.provenance.version})</a> — {copy.provenance.publisher}; published {copy.provenance.releaseDate}. The source is about recorded calendar defaults, not everyone's habits.</p></details><button className="commit-button next-button" onClick={advance}>{run.active<data.pilots.length-1?'NEXT ROUND →':'SEE YOUR ATLAS →'}</button></section>}
      </div>
    </div>}
  </section>;
}
