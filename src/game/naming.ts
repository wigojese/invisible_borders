import bank from './worldNaming.json';

export const editions = bank.editions;
export const countries: Record<string, {name:string; aliases:string[]; feature:string; small:boolean}> = bank.countries;
export const PREP_MS = 3000;
export const PLAY_MS = 30000;
export const keyFor = (day:string) => 'invisibleBorders.naming.v1.'+day;
type GuessState = {start:number; found:string[]};
export type NamingRun = {active:number; rounds:GuessState[]};
export const freshRun = (active=0):NamingRun => ({active,rounds:Array.from({length:5},()=>({start:0,found:[]}))});

function normalize(name:string) {
  return name.trim().normalize('NFKD').replace(/\p{M}/gu,'').toLowerCase()
    .replace(/&/g,'and').replace(/[^\p{L}\p{N}]/gu,'');
}
const aliases = new Map<string,Set<string>>();
for (const [code,country] of Object.entries(countries)) {
  for (const name of [country.name,...country.aliases]) {
    const key=normalize(name);
    if (!aliases.has(key)) aliases.set(key,new Set());
    aliases.get(key)!.add(code);
  }
}
export function matchCountry(name:string) {
  return [...(aliases.get(normalize(name)) ?? [])];
}
export function readRun(day:string):NamingRun|null {
  try {
    const run=JSON.parse(localStorage.getItem(keyFor(day)) ?? 'null') as NamingRun|null;
    const edition=editions.find(item=>item.day===day);
    if (!edition || !run || !Number.isInteger(run.active) || run.active<0 || run.active>4 || !Array.isArray(run.rounds) || run.rounds.length!==5) return null;
    if (run.rounds.some((r,i)=>!r || !Number.isFinite(r.start) || r.start<0 || !Array.isArray(r.found) ||
      new Set(r.found).size!==r.found.length || !r.found.every(code=>edition.rounds[i].answers.includes(code)))) return null;
    return run;
  } catch {return null;}
}
export function namingScores() {
  return editions.flatMap(({day})=>{
    const run=readRun(day);
    if (!run || !run.rounds.every(r=>r.start && Date.now()>=r.start+PREP_MS+PLAY_MS)) return [];
    return [{day,total:run.rounds.reduce((sum,r)=>sum+r.found.length,0)}];
  }).reverse();
}
