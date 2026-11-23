(function(){
'use strict';
const {initialRun,reduceRun}=window.__stage10Engine;
const store=window.__stage11Store;
const d=JSON.parse(document.getElementById('stage10-geo').textContent),copy=JSON.parse(document.getElementById('stage10-copy').textContent);
const svg=document.getElementById('geo-map'),paths=document.getElementById('world-paths'),pins=document.getElementById('pin-group'),roster=document.getElementById('roster');
const SR='http://www.w3.org/2000/svg';
const byA3=new Map(Object.entries(d.roster).map(([key,v])=>[v.iso3,key]));
let day=store.localDay(),practice=false,run=store.loadDaily(d.pilots,day)||initialRun(d.pilots), mode='select',windowBox={x:0,y:0,width:900,height:452},drag=null;
const round=()=>d.pilots[run.active], revealed=()=>run.phase!=='choosing';
const eligible=()=>new Set(round().eligible);
const mk=(name,attrs={})=>{const e=document.createElementNS(SR,name);for(const [k,v] of Object.entries(attrs))e.setAttribute(k,String(v));return e};
const el=id=>document.getElementById(id);
const notify=s=>el('geo-live').textContent=s;
function act(a){run=reduceRun(run,a,d.pilots);if(!practice)store.saveDaily(run,d.pilots,day);render();renderAtlas()}
function toggle(code){if(mode!=='select'||revealed()||!eligible().has(code))return;const focused=roster.contains(document.activeElement)?document.activeElement.dataset.code:null;const held=run.claims.includes(code);act({type:'TOGGLE',code});notify(`${d.roster[code].name} ${held?'removed':'claimed'}.`);if(focused){const replacement=Array.from(roster.children).find(el=>el.dataset.code===focused);replacement?.focus({preventScroll:true})}}
function render(){
  const q=round(),codes=eligible(),isReveal=revealed(),res=run.results[run.active];
  el('question').textContent=q.prompt;el('round-index').textContent=`ROUND ${run.active+1} / ${d.pilots.length}`;
  el('claimed-count').textContent=run.claims.length;el('lock-map').disabled=!run.claims.length;
  el('commit-zone').hidden=isReveal;el('reveal-zone').hidden=!isReveal;
  el('pilot-summary').hidden=run.phase!=='complete';el('next-round').textContent=run.active===d.pilots.length-1?'SEE YOUR ATLAS →':'NEXT ROUND →';
  el('daily-save-status').textContent=practice?'UNSAVED PRACTICE':`DATE ${day} · ${storageEnabled?'SAVED LOCALLY':'STORAGE UNAVAILABLE'}`;
  el('undo').disabled=isReveal||!run.claims.length;el('clear').disabled=isReveal||!run.claims.length;
  document.querySelector('.geo-actions').hidden=isReveal;
  paths.replaceChildren();pins.replaceChildren();roster.replaceChildren();
  for(const f of d.features){const code=byA3.get(f.id),has=Boolean(code&&codes.has(code)),held=Boolean(code&&run.claims.includes(code)),state=has&&isReveal&&res?res.stateByCode[code]:null;
    const p=mk('path',{d:f.path,'data-code':code||'','data-country':f.name,'fill-rule':'evenodd','aria-hidden':'true',class:`geo-country ${has?'geo-country--eligible':'geo-country--context'} ${held?'geo-country--selected':''} ${state?'geo-country--'+state:''}`});
    const title=mk('title');title.textContent=has?`${d.roster[code].name} — ${state|| (held?'claimed':'not claimed')}`:f.name;p.append(title);if(has&&!isReveal)p.addEventListener('click',()=>toggle(code));paths.append(p);
  }
  const fallbacks=q.eligible.filter(code=>d.roster[code].kind==='point-fallback');fallbacks.forEach((code,i)=>{const t=d.roster[code],state=isReveal&&res?res.stateByCode[code]:null;const g=mk('g',{transform:`translate(${t.point[0]} ${t.point[1]})`,class:`geo-pin ${run.claims.includes(code)?'geo-pin--selected':''} ${state?'geo-pin--'+state:''}`,'data-pin-code':code});g.append(mk('circle',{r:10}));const text=mk('text',{'text-anchor':'middle',y:3.5});text.textContent=i+1;g.append(text);if(!isReveal)g.addEventListener('click',()=>toggle(code));pins.append(g)});
  q.eligible.forEach(code=>{const t=d.roster[code],held=run.claims.includes(code),state=isReveal&&res?res.stateByCode[code]:null;const btn=document.createElement('button');btn.className='geo-roster-item'+(held?' selected':'')+(state?' result-'+state:'');btn.dataset.code=code;btn.setAttribute('aria-pressed',String(held));btn.disabled=isReveal;const tick=document.createElement('span');tick.className='geo-check';tick.textContent=state?({hit:'✓',extra:'×',missed:'○',ignored:'–'}[state]):held?'✓':'+';tick.setAttribute('aria-hidden','true');const name=document.createElement('span');name.textContent=t.name;if(t.kind==='point-fallback'){const small=document.createElement('small');small.textContent='LOCATION MARKER';name.append(small)}if(state){const small=document.createElement('small');small.textContent=state.toUpperCase();name.append(small)}btn.append(tick,name);btn.addEventListener('click',()=>{if(mode==='move')setMode('select');toggle(code)});roster.append(btn)});
  const legend=document.querySelector('.geo-legend');legend.replaceChildren();const items=isReveal?[['key-hit','HIT ✓'],['key-extra','EXTRA ×'],['key-missed','MISSED ○']]:[['geo-key--eligible','CANDIDATE'],['geo-key--claimed','CLAIMED'],['geo-key--dot','LOCATION MARKER']];items.forEach(([cls,text])=>{const sp=document.createElement('span'),i=document.createElement('i');i.className='geo-key '+cls;sp.append(i,document.createTextNode(text));legend.append(sp)});
  if(isReveal&&res){
   el('result-mode').textContent=res.skipped?'FIELD RESULT / SKIPPED':'FIELD RESULT / COMMITTED';el('result-points').textContent=res.score;el('result-hits').textContent=res.tp;el('result-extras').textContent=res.fp;el('result-missed').textContent=res.fn;
   el('result-plain').textContent=`You found ${res.tp} of ${res.totalAnswers} matching places and added ${res.fp} extras. Selecting all places earns zero.`;
   const editorial=copy[q.id];el('result-headline').textContent=editorial.revealHeadline;el('result-explanation').textContent=editorial.explanation;el('result-scope').textContent=editorial.scopeNotice;el('result-uncertainty').textContent=editorial.uncertaintyLabel;
   const source=el('result-source');source.replaceChildren();const link=document.createElement('a');link.href=editorial.provenance.url;link.target='_blank';link.rel='noreferrer';link.textContent=editorial.provenance.title+' ('+editorial.provenance.version+')';source.append(link,document.createTextNode(' — '+editorial.provenance.publisher+'; published '+editorial.provenance.releaseDate+'.'));
  }
  if(run.phase==='complete'){
    const total=run.results.reduce((s,r)=>s+(r?.score??0),0);el('pilot-total').textContent=total;el('pilot-round-scores').replaceChildren();run.results.forEach((r,i)=>{const item=document.createElement('li'),name=document.createElement('span'),value=document.createElement('strong');name.textContent=`PLATE 0${i+1}${r.skipped?' · SKIPPED':''}`;value.textContent=`${r.score} / 1000`;item.append(name,value);el('pilot-round-scores').append(item)});
    document.querySelector('.geo-main').hidden=true;
  }else document.querySelector('.geo-main').hidden=false;
}
function setMode(m){mode=m;svg.classList.toggle('geo-canvas--move',m==='move');svg.classList.toggle('geo-canvas--select',m==='select');for(const [id,val] of [['select-mode',m==='select'],['move-mode',m==='move']]){el(id).classList.toggle('active',val);el(id).setAttribute('aria-pressed',String(val))}el('geo-hint').textContent=m==='move'?'DRAG MAP TO PAN':'SELECT THE ELIGIBLE PLACES / USE LIST FOR SMALL COUNTRIES'}
function applyBox(){svg.setAttribute('viewBox',`${windowBox.x} ${windowBox.y} ${windowBox.width} ${windowBox.height}`)}
function zoom(f){const width=Math.min(900,Math.max(180,windowBox.width/f)),height=width*452/900;windowBox={width,height,x:Math.max(0,Math.min(900-width,windowBox.x+(windowBox.width-width)/2)),y:Math.max(0,Math.min(452-height,windowBox.y+(windowBox.height-height)/2))};applyBox()}
svg.addEventListener('pointerdown',e=>{if(mode!=='move')return;drag={x:e.clientX,y:e.clientY,box:{...windowBox}};svg.setPointerCapture(e.pointerId);e.preventDefault()});svg.addEventListener('pointermove',e=>{if(!drag||mode!=='move')return;const rect=svg.getBoundingClientRect(),w=drag.box.width,h=drag.box.height;windowBox={...drag.box,x:Math.max(0,Math.min(900-w,drag.box.x-(e.clientX-drag.x)*w/rect.width)),y:Math.max(0,Math.min(452-h,drag.box.y-(e.clientY-drag.y)*h/rect.height))};applyBox()});svg.addEventListener('pointerup',()=>drag=null);svg.addEventListener('pointercancel',()=>drag=null);
el('lock-map').onclick=()=>{act({type:'LOCK'});notify('Answer locked. Revealing source-backed results.')};el('skip-round').onclick=()=>{act({type:'SKIP'});notify('Round skipped. Zero points.')};el('next-round').onclick=()=>{act({type:'NEXT'});windowBox={x:0,y:0,width:900,height:452};applyBox();setMode('select');notify('Next round opened.')};el('reset-pilot').onclick=()=>{practice=true;run=initialRun(d.pilots);windowBox={x:0,y:0,width:900,height:452};applyBox();setMode('select');render();notify('Practice mode restarted. Daily record is unchanged.')};
el('undo').onclick=()=>{act({type:'UNDO'});notify('Last claim removed.')};el('clear').onclick=()=>{act({type:'CLEAR'});notify('All claims removed.')};
el('toggle-list').onclick=()=>{const hidden=roster.hidden;roster.hidden=!hidden;el('toggle-list').setAttribute('aria-expanded',String(hidden));el('toggle-indicator').textContent=hidden?'−':'+'};
el('select-mode').onclick=()=>setMode('select');el('move-mode').onclick=()=>setMode('move');el('zoom-in').onclick=()=>zoom(1.8);el('zoom-out').onclick=()=>zoom(1/1.8);el('zoom-reset').onclick=()=>{windowBox={x:0,y:0,width:900,height:452};applyBox()};
const storageEnabled=(()=>{try{const k='ib-storage-test';localStorage.setItem(k,'ok');localStorage.removeItem(k);return true;}catch{return false}})();
function renderAtlas(){const entries=store.loadAtlas();const host=el('stage11-atlas-list');host.replaceChildren();
 if(!entries.length){const p=document.createElement('p');p.textContent='No collected pages yet. Complete five rounds to create your first atlas plate.';host.append(p);return;}
 entries.forEach((entry,i)=>{const article=document.createElement('article');article.className='stage11-atlas-entry';
 const meta=document.createElement('span');meta.className='mono';meta.textContent=`PLATE ${String(entries.length-i).padStart(3,'0')} · ${entry.day}`;
 const title=document.createElement('h2');title.textContent='FIVE HIDDEN BORDERS, ONE EXPEDITION.';
 const score=document.createElement('strong');score.className='atlas-score';score.textContent=entry.total+' / 5000';
 const list=document.createElement('ol');entry.plates.forEach((pl,j)=>{const li=document.createElement('li');const info=document.createElement('span');info.textContent=`FIELD ${j+1} · ${pl.skipped?'SKIPPED':pl.hits+' HIT · '+pl.extras+' EXTRA · '+pl.misses+' MISSED'}`;const pts=document.createElement('strong');pts.textContent=pl.score+' / 1000';li.append(info,pts);list.append(li)});
 const note=document.createElement('p');note.className='mono';note.textContent='LOCAL PRE-RELEASE SCORE · NOT PUBLICLY VERIFIED';article.append(meta,title,score,list,note);host.append(article)})}
window.__stage11={getState:()=>({active:run.active,claims:[...run.claims],phase:run.phase,scores:run.results.map(x=>x?.score??null),result:run.results[run.active],practice,day,windowBox:{...windowBox}}),geo:d,storageKeys:[store.PROGRESS_KEY,store.ATLAS_KEY]};
if(!practice)store.saveDaily(run,d.pilots,day);render();renderAtlas();
window.addEventListener('hashchange',renderAtlas);window.addEventListener('focus',()=>{const today=store.localDay();if(today!==day){day=today;practice=false;run=store.loadDaily(d.pilots,day)||initialRun(d.pilots);store.saveDaily(run,d.pilots,day);render();renderAtlas()}});
})();
