import {useEffect,useRef,useState,type FormEvent} from 'react';
import {comparePeople,findPerson,people,suggestPeople} from './people';
import {ClueInfo} from './ClueInfo';
import {Stamp} from './Stamp';
import './people.css';

const birthYear=(year:number)=>year<0?Math.abs(year)+' BCE':String(year);
const categories=[...new Set(people.map(p=>p.category))].sort();
type Game={extraClues?:number;category?:string;order:string[];index:number;guesses:string[];revealed:boolean};
const key='invisibleBorders.people.v1';
function newDeck():Game {
  const pools=categories.map(category=>people.filter(p=>p.category===category));
  const order:string[]=[];
  while(pools.length){
    const categoryIndex=Math.floor(Math.random()*pools.length);
    const pool=pools[categoryIndex];
    const [person]=pool.splice(Math.floor(Math.random()*pool.length),1);
    order.push(person.name);
    if(!pool.length)pools.splice(categoryIndex,1);
  }
  return {order,index:0,guesses:[],revealed:false};
}
function load():Game {
  try {
    const g=JSON.parse(localStorage.getItem(key)??'null') as Game|null;
    if(g && !g.category && Array.isArray(g.order) && g.order.length>0 && new Set(g.order).size===g.order.length &&
      g.order.every(name=>people.some(p=>p.name===name)) && Number.isInteger(g.index) && g.index>=0 && g.index<g.order.length &&
      Array.isArray(g.guesses) && g.guesses.every(name=>people.some(p=>p.name===name)) && typeof g.revealed==='boolean'){
      const extra=newDeck().order.filter(name=>!g.order.includes(name));
      return {...g,order:[...g.order,...extra]};
    }
  }catch{ /* Storage is optional. */ }
  return newDeck();
}
export function PeopleGame(){
  const [game,setGame]=useState(load);
  const [input,setInput]=useState('');
  const [notice,setNotice]=useState('');
  const [open,setOpen]=useState(false);
  const [active,setActive]=useState(-1);
  const suggestions=open?suggestPeople(input):[];
  useEffect(()=>{
    if(open && active>=0)document.getElementById('person-option-'+active)?.scrollIntoView({block:'nearest'});
  },[active,open]);
  const entry=useRef<HTMLInputElement>(null);
  const answer=findPerson(game.order[game.index])!;
  const solved=game.guesses.includes(answer.name);
  const done=solved||game.revealed;
  const count=Math.min(8,3+(game.extraClues??0)+game.guesses.filter(n=>n!==answer.name).length);
  useEffect(()=>{
    try{localStorage.setItem(key,JSON.stringify(game));}catch{ /* Play can continue in memory. */ }
  },[game]);
  function submit(e:FormEvent){
    e.preventDefault();
    setOpen(false);setActive(-1);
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
      <div className="person-meta mono"><strong><Stamp kind={answer.category}/>Category · {answer.category}</strong><span>{count} / 8 clues</span></div>
      <ol className="person-clues">{answer.clues.slice(0,count).map(clue=><li key={clue}><span className="clue-text">{clue}</span><ClueInfo clue={clue} category={answer.category}/></li>)}</ol>
      {!done&&count<8&&<button onClick={()=>{setGame({...game,extraClues:(game.extraClues??0)+1});setNotice("Another clue is open.");}}>Next clue</button>}
      {!done&&<button onClick={()=>{setGame({...game,revealed:true});setNotice('Answer revealed.');}}>Give up</button>}
      {done?<div className="person-reveal"><h2>{answer.name}</h2><p>Born in {birthYear(answer.born)} · {answer.birthplace} · {answer.region}</p>
        <a href={answer.source.startsWith('https://')?answer.source:'https://www.britannica.com/biography/'+answer.source} target="_blank" rel="noreferrer">Read the biography ↗</a>
        <button onClick={()=>{setGame(game.index+1<game.order.length?{...game,index:game.index+1,extraClues:0,guesses:[],revealed:false}:newDeck());setNotice('');setInput('');}}>Next person →</button></div>:
      <form onSubmit={submit}><label htmlFor="person-guess">Who is it?</label><div><section className="person-search"><input id="person-guess" ref={entry} role="combobox" aria-autocomplete="list" aria-expanded={suggestions.length>0} aria-controls={suggestions.length?'people-options':undefined} aria-activedescendant={active>=0&&suggestions[active]?'person-option-'+active:undefined} autoComplete="off" placeholder="Type a name" value={input}
        onBlur={()=>{setOpen(false);setActive(-1);}}
        onChange={e=>{setInput(e.target.value);setOpen(true);setActive(-1);}}
        onKeyDown={e=>{
          if(e.key==='Escape'){setOpen(false);setActive(-1);}
          if(!suggestions.length)return;
          if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();setActive(active<0?(e.key==='ArrowDown'?0:suggestions.length-1):(active+(e.key==='ArrowDown'?1:-1)+suggestions.length)%suggestions.length);}
          if(e.key==='Enter'&&active>=0){e.preventDefault();setInput(suggestions[active].name);setOpen(false);setActive(-1);}
        }}/>
        {suggestions.length>0&&<ul onMouseDown={e=>e.preventDefault()} id="people-options" role="listbox" aria-label="Matching names">{suggestions.map((p,i)=><li key={p.name} id={'person-option-'+i} role="option" aria-selected={i===active}
          onMouseDown={e=>e.preventDefault()} onClick={()=>{setInput(p.name);setOpen(false);setActive(-1);entry.current?.focus();}}>{p.name}</li>)}</ul>}</section><button>Guess</button></div></form>}
      <p role="status">{notice}</p>
      {game.guesses.length>0&&<ul className="person-history">{[...game.guesses].reverse().map(name=>{
        const p=findPerson(name)!;
        const result=comparePeople(answer,p);
        const heat=result.region==='Different region'?'Cold':Math.abs(answer.born-p.born)<=100?'Hot':'Warm';
        return <li key={name}><strong>{name}</strong><span>{p.region} · {birthYear(p.born)}</span><b>{p===answer?'Correct':<><Stamp kind={heat}/>{heat} · {result.region} <Stamp kind="Era"/>{result.time}</>}</b></li>;
      })}</ul>}

    </article>
    <div className="person-key">{[['Hot','Same region, within 100 years'],['Warm','Same region, over 100 years apart'],['Cold','Different region'],['Era','When the answer was born relative to your guess']].map(([label,text])=><div key={label}><Stamp kind={label}/><strong>{label}</strong><span>{text}</span></div>)}</div>
    <details className="person-rules"><summary>How to play</summary><p>Start with three clues. Choose Next clue or make a new incorrect guess to open another, up to eight. Your guess can come from any category. Compare continents of birth and birth years. A gap of exactly 100 years counts as the same era.</p></details>
  </section>;
}
