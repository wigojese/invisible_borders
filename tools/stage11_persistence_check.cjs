const fs=require('fs'),ts=require('typescript'),path=require('path');
const ROOT=path.resolve(__dirname,'..');
function make(name,req){const src=fs.readFileSync(path.join(ROOT,'src/game',name+'.ts'),'utf8');const js=ts.transpileModule(src,{compilerOptions:{target:ts.ScriptTarget.ES2020,module:ts.ModuleKind.CommonJS}}).outputText;const exports={};new Function('exports','require','window',js)(exports,req,global.window);return exports}
let mem={};const store={getItem(k){return Object.hasOwn(mem,k)?mem[k]:null},setItem(k,v){mem[k]=String(v)},removeItem(k){delete mem[k]},clear(){mem={}}};global.window={localStorage:store};
const engine=make('engine',()=>{throw Error('bad engine dep')});const daily=make('daily',(p)=>p==='./engine'?engine:null);
const rounds=JSON.parse(fs.readFileSync(path.join(ROOT,'public/data/geo/stage11_five_rounds.json'),'utf8')).pilots;
let checkCount=0;function chk(cond,msg){checkCount++;if(!cond)throw Error('FAIL '+msg)}
let state=engine.initialRun(rounds);const date='2026-11-23';
chk(daily.saveDaily(state,rounds,date),'initial save');chk(daily.loadDaily(rounds,date).phase==='choosing','initial load');
state=engine.reduceRun(state,{type:'TOGGLE',code:'US'},rounds);daily.saveDaily(state,rounds,date);
chk(daily.loadDaily(rounds,date).claims.join()==='US','resume active claim');
state=engine.reduceRun(state,{type:'LOCK'},rounds);daily.saveDaily(state,rounds,date);
chk(daily.loadDaily(rounds,date).phase==='revealed','resume locked result');
chk(daily.loadDaily(rounds,date).results[0].score===state.results[0].score,'score recomputed from input');
state=engine.reduceRun(state,{type:'NEXT'},rounds);daily.saveDaily(state,rounds,date);
chk(daily.loadDaily(rounds,date).active===1&&daily.loadDaily(rounds,date).phase==='choosing','resume after NEXT');
for(let i=1;i<5;i++){
 state=engine.reduceRun(state,{type:'SKIP'},rounds);daily.saveDaily(state,rounds,date);
 chk(daily.loadDaily(rounds,date).active===i&&daily.loadDaily(rounds,date).phase==='revealed',`resume revealed ${i}`);
 state=engine.reduceRun(state,{type:'NEXT'},rounds);daily.saveDaily(state,rounds,date);
}
chk(state.phase==='complete','complete');chk(daily.loadDaily(rounds,date).phase==='complete','restore complete');chk(daily.loadAtlas().length===1,'atlas created');chk(daily.loadAtlas()[0].plates.length===5,'five plates');
chk(!daily.loadDaily(rounds,'2026-11-24'),'different day does not resurrect old run');
chk(daily.loadDaily(rounds,date,daily.EDITION)?.phase==='complete','legacy checkpoint migrates on matching date and edition');
const revised='preview-correction-v2';
chk(daily.loadDaily(rounds,date,revised)===null,'a new edition cannot inherit the old checkpoint');
chk(daily.saveDaily(engine.initialRun(rounds),rounds,date,revised),'scoped edition save');
chk(daily.loadDaily(rounds,date,revised)?.phase==='choosing','scoped edition can reload');
chk(daily.loadDaily(rounds,date,daily.EDITION)?.phase==='complete','scoped edition leaves legacy checkpoint intact');
let invalid=JSON.parse(mem[daily.PROGRESS_KEY]);invalid.completed[0].selected=['XX'];mem[daily.PROGRESS_KEY]=JSON.stringify(invalid);chk(daily.loadDaily(rounds,date)===null,'invalid saved code rejected');
invalid=JSON.parse(mem[daily.PROGRESS_KEY]);invalid.completed[0].selected=['US','US'];mem[daily.PROGRESS_KEY]=JSON.stringify(invalid);chk(daily.loadDaily(rounds,date)===null,'duplicate selected codes rejected');
invalid=JSON.parse(mem[daily.PROGRESS_KEY]);invalid.edition='wrong edition';mem[daily.PROGRESS_KEY]=JSON.stringify(invalid);chk(daily.loadDaily(rounds,date)===null,'wrong edition rejected');
mem[daily.PROGRESS_KEY]='{bad';chk(daily.loadDaily(rounds,date)===null,'malformed JSON rejected');chk(daily.loadAtlas().length===1,'atlas survives malformed checkpoint');
console.log('Stage11 persistence model:',checkCount,'checks PASS (simulated localStorage, NOT actual browser-origin storage)');
