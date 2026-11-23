const fs=require('node:fs'), ts=require('typescript'), vm=require('node:vm'),assert=require('node:assert/strict');
const source=fs.readFileSync('src/game/engine.ts','utf8');
const {outputText}=ts.transpileModule(source,{compilerOptions:{target:ts.ScriptTarget.ES2020,module:ts.ModuleKind.CommonJS,strict:true},reportDiagnostics:true});
const context={exports:{},Object,Set,Math,Error,RangeError,Number};vm.runInNewContext(outputText,context);const {scoreFromCounts,evaluateRound,initialRun,reduceRun,validateRound}=context.exports;
const geo=JSON.parse(fs.readFileSync('public/data/geo/stage9_lowres_preview.json','utf8'));
let checks=0;function check(actual,expected,msg){assert.equal(actual,expected,msg);checks++;}
const s=(n,k,tp,fp)=>scoreFromCounts(n,k,tp,fp);
const examples=[[0,0,0],[5,0,1000],[5,1,802],[4,0,873],[4,1,665],[3,0,698],[2,2,98],[3,5,40],[1,0,47],[5,10,39],[0,3,0],[5,11,0]];
for(const [tp,fp,expected] of examples)check(s(16,5,tp,fp),expected,`reference ${tp},${fp}`);
// All possible 65536 submissions with 5 correct targets: score range and weak monotonicity
const cache=new Map();let min=1000,max=0;
for(let mask=0;mask<65536;mask++){
 const tp=Array.from({length:5},(_,i)=>Boolean(mask & (1<<i))).filter(Boolean).length;
 const fp=Array.from({length:11},(_,i)=>Boolean(mask & (1<<(i+5)))).filter(Boolean).length;
 const pts=s(16,5,tp,fp);cache.set(mask,pts);min=Math.min(min,pts);max=Math.max(max,pts);
 if(tp<5){for(let i=0;i<5;i++){if(!(mask & 1<<i)){assert.ok(s(16,5,tp+1,fp)>=pts);checks++;}}}
 if(fp<11){for(let i=5;i<16;i++){if(!(mask & 1<<i)){assert.ok(s(16,5,tp,fp+1)<=pts);checks++;}}}
 checks++;
}
check(min,0,'minimum');check(max,1000,'maximum');
const rounds=geo.pilots.map(r=>({id:r.id,eligible:r.eligible,answers:r.answers}));
rounds.forEach(r=>{validateRound(r);checks++});
let run=initialRun(rounds);check(run.phase,'choosing','start choosing');
run=reduceRun(run,{type:'LOCK'},rounds);check(run.phase,'choosing','no empty lock');
run=reduceRun(run,{type:'TOGGLE',code:'US'},rounds);check(run.claims.length,1,'claim');
run=reduceRun(run,{type:'TOGGLE',code:'ZZ'},rounds);check(run.claims.length,1,'ineligible');
run=reduceRun(run,{type:'LOCK'},rounds);check(run.phase,'revealed','lock');
const frozen=run;run=reduceRun(run,{type:'TOGGLE',code:'CA'},rounds);check(run,frozen,'cannot alter locked round');
run=reduceRun(run,{type:'SKIP'},rounds);check(run,frozen,'cannot skip locked round');
run=reduceRun(run,{type:'NEXT'},rounds);check(run.active,1,'next');
run=reduceRun(run,{type:'SKIP'},rounds);check(run.results[1].score,0,'skip points');
run=reduceRun(run,{type:'NEXT'},rounds);run=reduceRun(run,{type:'TOGGLE',code:rounds[2].eligible[0]},rounds);run=reduceRun(run,{type:'LOCK'},rounds);run=reduceRun(run,{type:'NEXT'},rounds);check(run.phase,'complete','end of 3-round preview');
run=reduceRun(run,{type:'RESET_PREVIEW'},rounds);check(run.results.every(r=>r===null),true,'preview reset');
for(const round of rounds){const res=evaluateRound(round,round.answers);check(res.score,1000,'real fixture all true');check(res.fn,0,'no missed');check(evaluateRound(round,round.eligible).score,0,'all selection zero');}
console.log(JSON.stringify({checks,pass:true,fixtureCount:rounds.length,min,max},null,2));
