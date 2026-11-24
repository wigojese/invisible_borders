import {useEffect,useRef,useState,type FormEvent} from 'react';
import {comparePeople,findPerson,people} from './people';
import './people.css';

type Game={order:string[];index:number;guesses:string[];revealed:boolean};
const key='invisibleBorders.people.v1';
function newDeck():Game {
  const order=people.map(p=>p.name);
  for(let i=order.length-1;i>0;i--){
    const j=Math.floor(Math.random()*(i+1));
    [order[i],order[j]]=[order[j],order[i]];
  }
  return {order,index:0,guesses:[],revealed:false};
}
function load():Game {
  try {
    const g=JSON.parse(localStorage.getItem(key)??'null') as Game|null;
    if(g && Array.isArray(g.order) && g.order.length===people.length && new Set(g.order).size===people.length &&
      g.order.every(name=>people.some(p=>p.name===name)) && Number.isInteger(g.index) && g.index>=0 && g.index<people.length &&
      Array.isArray(g.guesses) && g.guesses.every(name=>people.some(p=>p.name===name)) && typeof g.revealed==='boolean')return g;
  }catch{ /* Storage is optional. */ }
  return newDeck();
}
export function PeopleGame(){
  const [game,setGame]=useState(load);
  const [input,setInput]=useState('');
  const [notice,setNotice]=useState('');
  const entry=useRef<HTMLInputElement>(null);
  const answer=findPerson(game.order[game.index])!;
  const solved=game.guesses.includes(answer.name);
  const done=solved||game.revealed;
  const count=Math.min(8,3+game.guesses.filter(n=>n!==answer.name).length);
  useEffect(()=>{
    try{localStorage.setItem(key,JSON.stringify(game));}catch{ /* Play can continue in memory. */ }
  },[game]);
  function submit(e:FormEvent){
    e.preventDefault();
    const person=findPerson(input);
    if(done)return;
    if(!person){setNotice('Choose a name from this game’s suggestions.');return;}
    if(game.guesses.includes(person.name)){setNotice('Already guessed. Try someone else.');return;}
    setGame({...game,guesses:[...game.guesses,person.name]});
    setInput('');
    setNotice(person===answer?'Correct!':count<8?'Another clue is open.':'All eight clues are open.');
    entry.current?.focus();
  }
  return <section className="geolab people-game">
    <header className="daily-mast"><h1 className="display">Guess the person</h1></header>
    <article className="person-card">
      <div className="person-meta mono"><strong>{answer.category}</strong><span>{count} / 8 clues</span></div>
      <ol className="person-clues">{answer.clues.slice(0,count).map(clue=><li key={clue}>{clue}</li>)}</ol>
      {done?<div className="person-reveal"><h2>{answer.name}</h2><p>Born in {answer.born} · {answer.birthplace} · {answer.region}</p>
        <a href={'https://www.britannica.com/biography/'+answer.source} target="_blank" rel="noreferrer">Read the biography ↗</a>
        <button onClick={()=>{setGame(game.index+1<game.order.length?{...game,index:game.index+1,guesses:[],revealed:false}:newDeck());setNotice('');setInput('');}}>Next person →</button></div>:
      <form onSubmit={submit}><label htmlFor="person-guess">Who is it?</label><div><input id="person-guess" ref={entry} list="people-names" autoComplete="off" value={input} onChange={e=>setInput(e.target.value)}/><datalist id="people-names">{[...people].sort((a,b)=>a.name.localeCompare(b.name)).map(p=><option key={p.name} value={p.name}/>)}</datalist><button>Guess</button></div></form>}
      <p role="status">{notice}</p>
      {game.guesses.length>0&&<ul className="person-history">{[...game.guesses].reverse().map(name=>{
        const p=findPerson(name)!;
        const result=comparePeople(answer,p);
        return <li key={name}><strong>{name}</strong><span>{p.region} · {p.born}</span><b>{p===answer?'Correct':result.region+' · '+result.time}</b></li>;
      })}</ul>}
      {!done&&count===8&&<button onClick={()=>{setGame({...game,revealed:true});setNotice('Answer revealed.');}}>Reveal answer</button>}
    </article>
    <details className="person-rules"><summary>How to play</summary><p>Start with three clues. Each new incorrect guess opens another, up to eight. Your guess can come from any category. Compare continents of birth and birth years. A gap of exactly 100 years counts as the same era.</p></details>
  </section>;
}
