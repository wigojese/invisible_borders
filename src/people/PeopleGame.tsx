import {useEffect,useRef,useState,type FormEvent} from 'react';
import {comparePeople,findPerson,people,suggestPeople} from './people';
import {Stamp} from './Stamp';
import './people.css';

const categories=[...new Set(people.map(p=>p.category))].sort();
type Game={category?:string;order:string[];index:number;guesses:string[];revealed:boolean};
const key='invisibleBorders.people.v1';
function newDeck(category=''):Game {
  const order=people.filter(p=>!category||p.category===category).map(p=>p.name);
  for(let i=order.length-1;i>0;i--){
    const j=Math.floor(Math.random()*(i+1));
    [order[i],order[j]]=[order[j],order[i]];
  }
  return {category,order,index:0,guesses:[],revealed:false};
}
function load():Game {
  try {
    const g=JSON.parse(localStorage.getItem(key)??'null') as Game|null;
    if(g && Array.isArray(g.order) && g.order.length>0 && new Set(g.order).size===g.order.length &&
      g.order.every(name=>people.some(p=>p.name===name)) && Number.isInteger(g.index) && g.index>=0 && g.index<g.order.length &&
      Array.isArray(g.guesses) && g.guesses.every(name=>people.some(p=>p.name===name)) && typeof g.revealed==='boolean'){
      const extra=newDeck(g.category).order.filter(name=>!g.order.includes(name));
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
    <label className="deck-label">Play category <select value={game.category??''} onChange={e=>{setGame(newDeck(e.target.value));setInput('');setNotice('');setOpen(false);}}><option value="">All categories</option>{categories.map(c=><option key={c}>{c}</option>)}</select></label>
    <article className="person-card">
      <div className="person-meta mono"><strong><Stamp kind={answer.category}/>{answer.category}</strong><span>{count} / 8 clues</span></div>
      <ol className="person-clues">{answer.clues.slice(0,count).map(clue=><li key={clue}>{clue}</li>)}</ol>
      {done?<div className="person-reveal"><h2>{answer.name}</h2><p>Born in {answer.born} · {answer.birthplace} · {answer.region}</p>
        <a href={answer.source.startsWith('https://')?answer.source:'https://www.britannica.com/biography/'+answer.source} target="_blank" rel="noreferrer">Read the biography ↗</a>
        <button onClick={()=>{setGame(game.index+1<game.order.length?{...game,index:game.index+1,guesses:[],revealed:false}:newDeck(game.category));setNotice('');setInput('');}}>Next person →</button></div>:
      <form onSubmit={submit}><label htmlFor="person-guess">Who is it?</label><div><section className="person-search"><input id="person-guess" ref={entry} role="combobox" aria-autocomplete="list" aria-expanded={suggestions.length>0} aria-controls={suggestions.length?'people-options':undefined} aria-activedescendant={active>=0&&suggestions[active]?'person-option-'+active:undefined} autoComplete="off" placeholder="Type a name" value={input}
        onBlur={()=>{setOpen(false);setActive(-1);}}
        onChange={e=>{setInput(e.target.value);setOpen(true);setActive(-1);}}
        onKeyDown={e=>{
          if(e.key==='Escape'){setOpen(false);setActive(-1);}
          if(!suggestions.length)return;
          if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();setActive((active+(e.key==='ArrowDown'?1:-1)+suggestions.length)%suggestions.length);}
          if(e.key==='Enter'&&active>=0){e.preventDefault();setInput(suggestions[active].name);setOpen(false);setActive(-1);}
        }}/>
        {suggestions.length>0&&<ul id="people-options" role="listbox" aria-label="Matching names">{suggestions.map((p,i)=><li key={p.name} id={'person-option-'+i} role="option" aria-selected={i===active}
          onMouseDown={e=>e.preventDefault()} onClick={()=>{setInput(p.name);setOpen(false);setActive(-1);entry.current?.focus();}}>{p.name}</li>)}</ul>}</section><button>Guess</button></div></form>}
      <p role="status">{notice}</p>
      {game.guesses.length>0&&<ul className="person-history">{[...game.guesses].reverse().map(name=>{
        const p=findPerson(name)!;
        const result=comparePeople(answer,p);
        const heat=result.region==='Different region'?'Cold':Math.abs(answer.born-p.born)<=100?'Hot':'Warm';
        return <li key={name}><strong>{name}</strong><span>{p.region} · {p.born}</span><b>{p===answer?'Correct':<><Stamp kind={heat}/>{heat} · {result.region} <Stamp kind="Era"/>{result.time}</>}</b></li>;
      })}</ul>}
      {!done&&count===8&&<button onClick={()=>{setGame({...game,revealed:true});setNotice('Answer revealed.');}}>Reveal answer</button>}
    </article>
    <div className="person-key">{[['Hot','Same region, within 100 years'],['Warm','Same region, over 100 years apart'],['Cold','Different region'],['Era','When the answer was born relative to your guess']].map(([label,text])=><div key={label}><Stamp kind={label}/><strong>{label}</strong><span>{text}</span></div>)}</div>
    <details className="person-rules"><summary>How to play</summary><p>Start with three clues. Each new incorrect guess opens another, up to eight. Your guess can come from any category. Compare continents of birth and birth years. A gap of exactly 100 years counts as the same era.</p></details>
  </section>;
}
