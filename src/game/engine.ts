/** Invisible Borders: deterministic Stage 10 preview logic. No saved Daily or live data. */
export type PlayRound = Readonly<{ id: string; eligible: readonly string[]; answers: readonly string[] }>;
export type Outcome = 'hit' | 'extra' | 'missed' | 'ignored';
export type RoundResult = Readonly<{
  score: number; tp: number; fp: number; fn: number; tn: number;
  totalEligible: number; totalAnswers: number; selected: readonly string[];
  stateByCode: Readonly<Record<string,Outcome>>; skipped: boolean;
}>;

export function validateRound(round: PlayRound): void {
  if (!round || typeof round.id !== 'string' || !round.id.trim()) throw new Error('Missing round identity');
  const u = round.eligible, t = round.answers;
  const fullMap = round.id.startsWith('field-');
  if (!Array.isArray(u) || (fullMap ? u.length !== 32 : u.length < 12 || u.length > 16)) throw new Error('Invalid playable map size');
  if (!Array.isArray(t) || (fullMap ? t.length < 1 : t.length < 3 || t.length > 9)) throw new Error('Invalid answer count');
  if (new Set(u).size !== u.length || new Set(t).size !== t.length) throw new Error('Duplicate territory code');
  if (u.some(code => !/^[A-Z]{2}$/.test(code)) || t.some(code => !u.includes(code))) throw new Error('Invalid territory answer crosswalk');
  if (u.length-t.length < 3) throw new Error('At least three negatives required');
}

/** Exact rational half-up rounding; avoids machine float drift on 0.5 ties. */
export function scoreFromCounts(n: number, k: number, tp: number, fp: number): number {
  if (![n,k,tp,fp].every(Number.isInteger) || n <= 1 || k <= 0 || k >= n || tp < 0 || tp > k || fp < 0 || fp > n-k) {
    throw new RangeError('Invalid scoring counts');
  }
  const fn = k-tp;
  const fDen = 149*tp + 49*fn + 100*fp;
  if (tp === 0 || fDen === 0) return 0;
  const allDen = 49*k+100*n;
  const gain = 149*(tp*allDen - k*fDen);
  if (gain <= 0) return 0;
  const den = fDen*100*(n-k);
  // roundHalfUp(1000*gain/den) using integer arithmetic
  return Math.max(0,Math.min(1000,Math.floor((2000*gain+den)/(2*den))));
}

export function evaluateRound(round: PlayRound, selected: readonly string[], skipped = false): RoundResult {
  validateRound(round);
  const eligible = new Set(round.eligible), truth = new Set(round.answers);
  if (new Set(selected).size !== selected.length || selected.some(code=>!eligible.has(code))) throw new Error('Selection contains repeated or ineligible territory');
  if (skipped && selected.length) throw new Error('Skip must not contain committed selections');
  const chosen = new Set(selected);
  const stateByCode: Record<string,Outcome> = {};
  let tp=0,fp=0,fn=0,tn=0;
  for (const code of round.eligible) {
    const good=truth.has(code), marked=chosen.has(code);
    const state:Outcome = good ? (marked?'hit':'missed') : (marked?'extra':'ignored');
    stateByCode[code]=state;
    if(state==='hit')tp++;else if(state==='extra')fp++;else if(state==='missed')fn++;else tn++;
  }
  return Object.freeze({ score: skipped?0:scoreFromCounts(round.eligible.length,truth.size,tp,fp), tp,fp,fn,tn,
    totalEligible:round.eligible.length, totalAnswers:truth.size, selected:Object.freeze([...selected]), stateByCode:Object.freeze(stateByCode),skipped });
}

export type RunState = Readonly<{ active:number; claims:readonly string[]; phase:'choosing'|'revealed'|'complete'; results:readonly (RoundResult|null)[]; }>;
export type RunAction = {type:'TOGGLE';code:string}|{type:'UNDO'}|{type:'CLEAR'}|{type:'LOCK'}|{type:'SKIP'}|{type:'NEXT'}|{type:'RESET_PREVIEW'};
export function initialRun(rounds: readonly PlayRound[]): RunState {
  if (!rounds.length) throw new Error('At least one preview round required');
  rounds.forEach(validateRound);
  return {active:0,claims:[],phase:'choosing',results:rounds.map(()=>null)};
}
export function reduceRun(state: RunState, action: RunAction, rounds: readonly PlayRound[]): RunState {
  if (action.type==='RESET_PREVIEW') return initialRun(rounds);
  const round=rounds[state.active]; if (!round) return state;
  if (action.type==='NEXT') {
    if(state.phase!=='revealed')return state;
    return state.active===rounds.length-1 ? {...state,phase:'complete'} : {...state,phase:'choosing',active:state.active+1,claims:[]};
  }
  if (state.phase!=='choosing') return state; // irrevocable lock / no modifications after reveal
  if (action.type==='TOGGLE') {
    if(!round.eligible.includes(action.code))return state;
    const held=state.claims.includes(action.code);
    return {...state,claims:held?state.claims.filter(x=>x!==action.code):[...state.claims,action.code]};
  }
  if (action.type==='UNDO')return state.claims.length?{...state,claims:state.claims.slice(0,-1)}:state;
  if (action.type==='CLEAR')return state.claims.length?{...state,claims:[]}:state;
  if (action.type==='LOCK' || action.type==='SKIP') {
    if(action.type==='LOCK'&&!state.claims.length)return state;
    const selected=action.type==='SKIP'?[]:state.claims;
    const result=evaluateRound(round,selected,action.type==='SKIP');
    return {...state,phase:'revealed',claims:selected,results:state.results.map((r,i)=>i===state.active?result:r)};
  }
  return state;
}
