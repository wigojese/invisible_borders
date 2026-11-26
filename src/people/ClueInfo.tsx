import {useId,useState} from 'react';
import glossary from '../../data/people/glossary.json' with {type:'json'};

function definition(clue:string,category:string){
  if(clue.startsWith('Name starts with'))return 'The first letter of the name used in this game.';
  if(/^Birth year|^Born (in|around) \d/.test(clue))return 'The year of birth. BCE counts years backwards before the Common Era.';
  if(/^Roots in|^Born in (Europe|Asia|Africa|North America|South America|Oceania)$/.test(clue))return 'The continent containing the person’s birthplace.';
  if(/^Birthplace|^Birth country|^Birth city|^Born in /.test(clue))return 'Where the person was born, using present-day geography.';
  if(/^Born in the \d/.test(clue))return 'A decade is a ten-year period containing the person’s birth year.';
  if(/^\d+–\d+/.test(clue))return 'This span of one hundred years contains the person’s birth year.';
  if(clue.includes('recipient ·'))return 'The share of a Nobel Prize awarded to this individual in the named discipline.';
  if(clue.startsWith('Nobel award'))return 'The year attached to this person’s Nobel Prize.';
  return (glossary as Record<string,string>)[clue]??('A biographical detail about this person’s life or work in '+category.toLowerCase()+'.');
}

export function ClueInfo({clue,category}:{clue:string;category:string}){
  const id=useId();
  const [open,setOpen]=useState(false);
  return <span className="clue-info" onMouseEnter={()=>setOpen(true)} onMouseLeave={()=>setOpen(false)}>
    <button type="button" aria-label={'Explain '+clue} aria-expanded={open} aria-describedby={open?id:undefined}
      onFocus={()=>setOpen(true)} onBlur={()=>setOpen(false)} onClick={()=>setOpen(true)}
      onKeyDown={e=>{if(e.key==='Escape')setOpen(false);}}>i</button>
    {open&&<span role="tooltip" id={id}>{definition(clue,category)}</span>}
  </span>;
}
