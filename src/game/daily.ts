/** Stage 11: local-only daily checkpoint and private personal atlas. Not an anti-cheat system. */
import { initialRun, reduceRun, validateRound, type PlayRound, type RunState } from './engine';

export const EDITION = 'cldr49-stage11-editorial-pilot-001';
export const PROGRESS_KEY = 'invisibleBorders.stage11.progress.v1';
export const ATLAS_KEY = 'invisibleBorders.stage11.atlas.v1';
export type Commit = Readonly<{ id: string; selected: readonly string[]; skipped: boolean }>;
export type Checkpoint = Readonly<{ edition: string; day: string; completed: readonly Commit[]; claims: readonly string[]; active: number; phase: RunState['phase']; done: boolean }>;
export type AtlasPlate = Readonly<{id:string; score:number; hits:number; extras:number; misses:number; skipped:boolean}>;
export type AtlasEntry = Readonly<{edition:string; day:string; total:number; plates:readonly AtlasPlate[]}>;

/** Date depends on device local time. It is not synchronised with a server clock. */
export function localDay(now = new Date()): string {
  const pad=(n:number)=>String(n).padStart(2,'0');
  return `${now.getFullYear()}-${pad(now.getMonth()+1)}-${pad(now.getDate())}`;
}
function storage(): Storage | null {try {return typeof window==='undefined'?null:window.localStorage;}catch{return null;}}
export function checkpointFromRun(state: RunState, rounds: readonly PlayRound[], day: string, edition = EDITION): Checkpoint {
  return {
    edition, day, active: state.active, phase:state.phase,
    completed: state.results.map((r,i)=>r?{id:rounds[i].id,selected:[...r.selected],skipped:r.skipped}:null).filter(r => r !== null),
    claims: state.phase==='choosing'?[...state.claims]:[],
    done: state.phase==='complete'
  };
}
/** Reconstruct results with the approved reducer: never trust scores saved in localStorage. */
export function rehydrateCheckpoint(raw: unknown, rounds: readonly PlayRound[], day: string, edition = EDITION): RunState|null {
  if(!raw||typeof raw!=='object'||!Array.isArray(rounds)||rounds.length!==5)return null;
  try {
    rounds.forEach(validateRound);
    const c=raw as Checkpoint;
    if(c.edition!==edition||c.day!==day||!Array.isArray(c.completed)||!Array.isArray(c.claims)||typeof c.done!=='boolean'||c.completed.length>rounds.length||!Number.isInteger(c.active)||c.active<0||c.active>4||!['choosing','revealed','complete'].includes(c.phase))return null;
    let state=initialRun(rounds);
    for(let i=0;i<c.completed.length;i++){
      const item=c.completed[i];
      if(!item||item.id!==rounds[i].id||!Array.isArray(item.selected)||typeof item.skipped!=='boolean'||item.selected.some((code: unknown)=>typeof code!=='string'))return null;
      if(item.skipped){if(item.selected.length)return null;state=reduceRun(state,{type:'SKIP'},rounds)}
      else {if(!item.selected.length)return null;for(const code of item.selected)state=reduceRun(state,{type:'TOGGLE',code},rounds);state=reduceRun(state,{type:'LOCK'},rounds)}
      if(state.phase!=='revealed')return null;
      if(i<c.completed.length-1||c.active>i||c.done)state=reduceRun(state,{type:'NEXT'},rounds);
    }
    if(state.phase!==c.phase||state.active!==c.active||c.done!==(state.phase==='complete'))return null;
    if(state.phase!=='choosing')return c.claims.length===0?state:null;
    if(c.claims.some(code=>typeof code!=='string'))return null;
    for(const code of c.claims)state=reduceRun(state,{type:'TOGGLE',code},rounds);
    return new Set(state.claims).size===c.claims.length&&state.claims.length===c.claims.length?state:null;
  } catch {return null;}
}
function progressKey(day: string, edition: string | undefined): string {
  return edition ? `${PROGRESS_KEY}.${day}.${edition}` : PROGRESS_KEY;
}
export function loadDaily(rounds: readonly PlayRound[], day: string, edition?: string): RunState | null {
  const s = storage();
  if (!s) return null;
  try {
    const saved = s.getItem(progressKey(day, edition)) ??
      (edition === EDITION ? s.getItem(PROGRESS_KEY) : null);
    return rehydrateCheckpoint(JSON.parse(saved ?? 'null'), rounds, day, edition);
  } catch { return null; }
}
export function saveDaily(state: RunState, rounds: readonly PlayRound[], day: string, edition?: string): boolean {
  const s = storage();
  if (!s) return false;
  try {
    s.setItem(progressKey(day, edition), JSON.stringify(checkpointFromRun(state, rounds, day, edition)));
    if (state.phase === 'complete') recordAtlas(state, rounds, day, edition);
    return true;
  } catch { return false; }
}
export function loadAtlas():AtlasEntry[]{
 const s=storage();if(!s)return [];
 try{const parsed:unknown=JSON.parse(s.getItem(ATLAS_KEY)||'[]');if(!Array.isArray(parsed))return [];
  return parsed.filter((r):r is AtlasEntry=>Boolean(r&&typeof r==='object'&&typeof r.edition==='string'&&r.edition.length>0&&/^\d{4}-\d{2}-\d{2}$/.test(r.day)&&Number.isInteger(r.total)&&Array.isArray(r.plates)&&r.plates.length===5&&r.plates.every((p:AtlasPlate)=>p&&typeof p.id==='string'&&Number.isInteger(p.score)&&p.score>=0&&p.score<=1000))).slice(-45).reverse();
 }catch{return []}
}
export function recordAtlas(state:RunState,rounds:readonly PlayRound[],day:string,edition = EDITION):void{
 if(state.phase!=='complete'||state.results.length!==5||state.results.some(r=>!r))return;
 const s=storage();if(!s)return;
 const entry:AtlasEntry={edition,day,total:state.results.reduce((n,r)=>n+(r?.score??0),0),plates:state.results.map((r,i)=>({id:rounds[i].id,score:r!.score,hits:r!.tp,extras:r!.fp,misses:r!.fn,skipped:r!.skipped}))};
 try{
  const current=loadAtlas().filter(x=>x.day!==day||x.edition!==edition).reverse();
  s.setItem(ATLAS_KEY,JSON.stringify([...current,entry].slice(-45)));
 }catch{/* storage blocked/full: local progress is best effort */}
}
