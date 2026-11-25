import {useEffect,useRef,useState, type FormEvent} from 'react';
import {localDay} from './daily';
import {countries,editions,freshRun,keyFor,matchCountry,PLAY_MS,PREP_MS,readRun,type NamingRun} from './naming';
import {readHint,redeemDailyHint} from './hint';
import {GuessMap} from './GuessMap';
import {DailyBar} from './DailyBar';
import './naming.css';

const params=new URLSearchParams(window.location.search);
function chooser() {
  return <details className="naming-chooser"><summary>Play any level · 10 days / 50 puzzles</summary>
    <ol className="practice-days">{editions.map(e=><li key={e.day}><strong>{e.day}</strong><ol>{e.rounds.map((r,i)=>
      <li key={r.prompt}><a href={`?naming=${e.day}&round=${i+1}#/daily`}>{r.prompt}</a></li>)}</ol></li>)}</ol></details>;
}
export function NamingDaily() {
  const [day,setDay]=useState(()=>localDay());
  useEffect(()=>{
    const id=window.setInterval(()=>setDay(localDay()),1000);
    return ()=>clearInterval(id);
  },[]);
  const practice=params.has('naming');
  const edition=editions.find(e=>e.day===(params.get('naming') ?? day));
  if (!edition) return <section className="geolab"><h1>World naming practice</h1><p>Choose any of the 50 puzzles below.</p>{chooser()}<a href="?map=1#/daily">Play the map edition</a></section>;
  return <Challenge key={edition.day} edition={edition} practice={practice} today={day}/>;
}
function Challenge({edition,practice,today}:{edition:typeof editions[number];practice:boolean;today:string}) {
  const [run,setRun]=useState(()=>practice ? freshRun(/^[1-5]$/.test(params.get('round')??'')?Number(params.get('round'))-1:0) : readRun(edition.day) ?? freshRun());
  const [now,setNow]=useState(Date.now);
  const [guess,setGuess]=useState('');
  const [notice,setNotice]=useState('');
  const [saveError,setSaveError]=useState(false);
  const [hint,setHint]=useState(()=>readHint(today));
  const input=useRef<HTMLInputElement>(null);
  const puzzle=edition.rounds[run.active], current=run.rounds[run.active];
  const opens=current.start+PREP_MS, ends=opens+PLAY_MS;
  const phase=!current.start?'ready':now<opens?'prepare':now<ends?'play':'result';
  const hintId=`naming-${edition.day}-${run.active}`;
  const clueCode=puzzle.answers[0];
  const seconds=Math.max(0,Math.ceil(((phase==='prepare'?opens:ends)-now)/1000));
  useEffect(()=>{
    if (phase!=='prepare' && phase!=='play') return;
    const update=()=>setNow(Date.now());
    const timer=window.setInterval(update,100);
    window.addEventListener('focus',update);
    return ()=>{clearInterval(timer);window.removeEventListener('focus',update);};
  },[phase]);
  useEffect(()=>{if (phase==='play' && matchMedia('(pointer: fine)').matches) input.current?.focus({preventScroll:true});},[phase]);
  function save(next:NamingRun) {
    setRun(next);
    if (!practice) {
      try {localStorage.setItem(keyFor(edition.day),JSON.stringify(next));setSaveError(false);}
      catch {setSaveError(true);}
    }
  }
  function changeRound(update:typeof current) {
    save({...run,rounds:run.rounds.map((r,i)=>i===run.active?update:r)});
  }
  function start() {
    const stamp=Date.now();
    setNow(stamp);setGuess('');setNotice('');
    changeRound({start:stamp,found:[]});
  }
  function acceptCountry(code:string) {
    const stamp=Date.now();
    setNow(stamp);
    if (!current.start || stamp<opens || stamp>=ends) return;
    const name=countries[code].name;
    if(current.found.includes(code)) setNotice(`${name} already counted.`);
    else if(!(code in puzzle.values))setNotice(`No reported value for ${name} in this dataset.`);
    else if(!puzzle.answers.includes(code)) setNotice(`${name} does not match this rule.`);
    else {changeRound({...current,found:[...current.found,code]});setNotice(`${name} · +1`);}
  }
  function submit(event:FormEvent) {
    event.preventDefault();
    const codes=matchCountry(guess);
    if(codes.length!==1){setNotice(codes.length?'Use the full country name.':'Country name unrecognized. Try another spelling.');input.current?.select();return;}
    acceptCountry(codes[0]);
    setGuess('');input.current?.focus();
  }
  function next() {save({...run,active:run.active+1});setGuess('');setNotice('');setNow(Date.now());}
  return <section className="geolab naming">
    <header className="daily-mast"><h1 className="display">World naming challenge</h1><span className="mono">{practice?'Practice':'Daily'} · {edition.day}</span></header>
    {chooser()}
    <DailyBar day={edition.day} run={run} practice={practice}/>
    <article className="naming-card">
      <div className="geo-question mono"><span>Round {run.active+1} / 5</span><span>{current.found.length} named</span></div>
      {phase==='ready'?<><h2>How many countries can you name?</h2><p>Start to reveal the rule. You get 3 seconds to prepare, then 30 seconds to type a country or tap it on the map. Each different correct country earns one point.</p><button className="commit-button" onClick={start}>Start round</button></>:<>
        <h2>{puzzle.prompt}</h2>
        {puzzle.prompt.includes('GDP') && <p>GDP means gross domestic product, the value produced in an economy.</p>}
        {phase==='prepare' && <p role="status">Get ready · {seconds}</p>}
        {phase==='play' && <>
          <p className="naming-clock" role="timer">{seconds}s</p>
          <form onSubmit={submit}><label htmlFor="country-name">Country name</label><div><input id="country-name" ref={input} autoComplete="off" enterKeyHint="go" value={guess} onChange={e=>setGuess(e.target.value)}/><button type="submit">Add country</button></div></form>
          <p role="status">{notice}</p>
          {!practice && <button disabled={Boolean(hint)} onClick={async()=>setHint(await redeemDailyHint(today,hintId))}>{hint===hintId?`One match begins with ${countries[clueCode].name[0]}.`:hint?'Daily hint used':'Use daily hint'}</button>}
        </>}
        {phase==='result' && <>
          <p>{Object.keys(puzzle.values).length} countries reported data. <a href={puzzle.source}>World Bank · {puzzle.title} ({puzzle.year})</a></p>
          <h3>Time’s up · {current.found.length} of {puzzle.answers.length} named</h3>
          <details><summary>See matching countries</summary><p>{puzzle.answers.map(code=>countries[code].name+' · '+puzzle.values[code]!.toLocaleString('en',{maximumFractionDigits:2})+' '+puzzle.unit).sort().join('; ')}</p></details>
          {practice?<><button onClick={start}>Try again</button> <a href={`?naming=${editions[(editions.indexOf(edition)+(run.active===4?1:0))%editions.length].day}&round=${(run.active+1)%5+1}#/daily`}>Next practice puzzle →</a></>:
            run.active<4?<button className="commit-button" onClick={next}>Next round</button>:<p><strong>{run.rounds.reduce((n,r)=>n+r.found.length,0)} countries named across five rounds.</strong> <a href="#/atlas">Open your personal Atlas</a></p>}
        </>}
        {current.found.length>0 && <p><strong>Your answers</strong> · {current.found.map(code=>countries[code].name).join(', ')}</p>}
      </>}
      <GuessMap enabled={phase==='play'} found={current.found} onGuess={acceptCountry}/>
    </article>
    {saveError && <p role="status">Local saving is unavailable on this device.</p>}
    <details className="daily-notes"><summary>Countries and sources</summary><p>All 197 countries in this edition can be entered: the 193 United Nations members, Palestine, Vatican City, Kosovo and Taiwan. Each statistics round uses a dated World Development Indicators series. Missing observations are excluded. Country names follow the <a href="https://github.com/mledoze/countries/tree/5d15c0ff8c87ef2f1f8e944093522d4b2de2dd5b">Countries database (ODbL 1.0)</a>.</p></details>
    <a href="?map=1#/daily">Play the map edition</a>
  </section>;
}
