"""Generate a synthetic SVG renderer decision probe, NOT app scaffolding or real geography."""
from pathlib import Path
import json
import html
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'design/architecture/synthetic_svg_probe.html'
regions = []
for i in range(16):
    row, col = divmod(i, 4)
    x = 18 + col * 94 + (row % 2)*5
    y = 18 + row * 73
    # Keep identifiable, non-overlapping fake territory shapes
    d = f'M{x} {y+7} L{x+66} {y} L{x+80} {y+26} L{x+69} {y+57} L{x+19} {y+60} L{x} {y+34} Z'
    regions.append({'id':f'R{i+1:02d}', 'path':d})
regions_json = json.dumps(regions)
code = '''<!doctype html>
<html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>Stage 7 | Synthetic SVG Renderer Probe</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#e9ddc3;color:#26241f;font:16px/1.35 system-ui,sans-serif}
main{max-width:980px;margin:auto;padding:16px}h1{font-size:clamp(23px,5vw,44px);font-stretch:condensed;line-height:1;margin:0 0 12px}
small{display:block}.label{font:700 11px/1.4 ui-monospace,monospace;letter-spacing:.1em}
.layout{display:grid;grid-template-columns:minmax(0,1fr) 225px;gap:16px}
.panel{border:2px solid #222;background:#f8f0da;min-width:0;padding:12px}
.viewport{width:100%;aspect-ratio:440/338;overflow:hidden;touch-action:none;position:relative;background:#3054aa;isolation:isolate}
#world{width:100%;height:100%;display:block}
#world .territory{fill:#f4d493;stroke:#302925;stroke-width:2;vector-effect:non-scaling-stroke;cursor:pointer;pointer-events:visiblePainted}
#world .territory[data-chosen="yes"]{fill:#f38b51;stroke:#141414;stroke-width:3}
#world .territory[data-eligible="no"]{fill:#c4bead;pointer-events:none}
#world .territory:focus-visible{stroke:#fff;stroke-width:5}
#art{position:absolute;inset:0;pointer-events:none;background:repeating-linear-gradient(45deg,transparent 0px,transparent 34px,rgba(255,230,190,.12) 35px,transparent 37px);z-index:2}
#art:after{content:'INK RIOT / PURELY DECORATIVE';position:absolute;top:3px;right:4px;font:700 9px ui-monospace,monospace;color:#f9e6c6}
button{border:2px solid #242424;background:#f1d047;color:#242424;padding:10px 12px;min-height:44px;font-weight:700;cursor:pointer}
button[aria-pressed="true"]{background:#ed6347}button:focus-visible{outline:3px solid #0b6acb;outline-offset:2px}
.actions{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}
.roster{display:grid;grid-template-columns:1fr 1fr;gap:5px}.roster button{font-size:12px}
.note{font-size:12px;margin:8px 0}
pre{white-space:pre-wrap;font-size:11px;max-height:165px;overflow:auto}
@media(max-width:650px){.layout{grid-template-columns:1fr}.panel{padding:8px}.roster{grid-template-columns:repeat(4,minmax(0,1fr))}.roster button{padding:6px 2px}}
</style></head><body><main><div class="label">STAGE 7 · DECISION PROBE · 100% FICTIONAL GEOMETRY</div>
<h1>One map. Two layers.</h1><p class="note">Only tests native SVG path interaction and decoration isolation. It does not load D3, MapLibre, Natural Earth, or official country data.</p>
<div class="layout"><section class="panel"><div class="actions"><button id="selectMode" aria-pressed="true">SELECT</button><button id="moveMode" aria-pressed="false">MOVE</button><button id="zin">ZOOM +</button><button id="zout">ZOOM −</button><button id="reset">RESET</button></div>
<div class="viewport" id="viewport"><svg id="world" viewBox="0 0 440 338" role="img" aria-label="Sixteen imaginary map regions; use the roster for keyboard selection"><g id="transform"></g></svg><div id="art" aria-hidden="true"></div></div>
<p class="note" id="status" aria-live="polite">0 of 16 selected · select mode</p>
<small class="note">Display intentionally tests SVG native hit targeting and pan/zoom only; not geographic accuracy, mobile usability or real map performance.</small></section>
<aside class="panel"><div class="label">ACCESSIBLE ID ROSTER</div><div class="roster" id="roster"></div><p class="label">INSTRUMENTATION</p><pre id="metrics"></pre></aside></div></main>
<script>
const DATA = __DATA__;
const selected = new Set(); let mode='select', zoom=1, dx=0, dy=0; let pointer=null;
const svg = document.querySelector('#world'), scene=document.querySelector('#transform');
const mapPath = new Map();
for(const r of DATA){const p=document.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('d',r.path);p.setAttribute('data-id',r.id);p.classList.add('territory');p.setAttribute('tabindex','-1');scene.appendChild(p);mapPath.set(r.id,p)}
const list=document.querySelector('#roster');
for(const r of DATA){const b=document.createElement('button');b.textContent=r.id;b.setAttribute('aria-pressed','false');b.dataset.id=r.id;list.appendChild(b)}
const update=()=>{for(const r of DATA){const v=selected.has(r.id);mapPath.get(r.id).dataset.chosen=v?'yes':'no';list.querySelector('[data-id="'+r.id+'"]').setAttribute('aria-pressed',String(v))}document.querySelector('#status').textContent=`${selected.size} of 16 selected · ${mode} mode`;
scene.setAttribute('transform',`translate(${dx} ${dy}) scale(${zoom})`);document.querySelector('#metrics').textContent=JSON.stringify({selected:[...selected],mode,zoom,dx,dy,svgPathCount:mapPath.size,decorativeLayerPointerEvents:getComputedStyle(document.querySelector('#art')).pointerEvents},null,2)};
function claim(id){if(mode!=='select')return;if(selected.has(id))selected.delete(id);else selected.add(id);update()}
scene.addEventListener('click',e=>{const p=e.target.closest('.territory');if(p)claim(p.dataset.id)});
list.addEventListener('click',e=>{const b=e.target.closest('button[data-id]');if(b)claim(b.dataset.id)});
document.querySelector('#selectMode').addEventListener('click',()=>setMode('select'));
document.querySelector('#moveMode').addEventListener('click',()=>setMode('move'));
function setMode(value){mode=value;document.querySelector('#selectMode').setAttribute('aria-pressed',String(mode==='select'));document.querySelector('#moveMode').setAttribute('aria-pressed',String(mode==='move'));update()}
for(const [id,delta] of [['zin',.3],['zout',-.3]])document.querySelector('#'+id).addEventListener('click',()=>{zoom=Math.min(2.6,Math.max(1,zoom+delta));update()});
document.querySelector('#reset').addEventListener('click',()=>{zoom=1;dx=0;dy=0;update()});
const vp=document.querySelector('#viewport');vp.addEventListener('pointerdown',e=>{if(mode!=='move')return;pointer={id:e.pointerId,x:e.clientX,y:e.clientY,dx,dy};vp.setPointerCapture(e.pointerId)});
vp.addEventListener('pointermove',e=>{if(!pointer||pointer.id!==e.pointerId||mode!=='move')return;const box=vp.getBoundingClientRect();dx=pointer.dx+(e.clientX-pointer.x)*(440/box.width);dy=pointer.dy+(e.clientY-pointer.y)*(338/box.height);update()});
vp.addEventListener('pointerup',()=>pointer=null);vp.addEventListener('pointercancel',()=>pointer=null);
window.__stage7={get:()=>({mode,selected:[...selected],zoom,dx,dy}),setMode,claim,update};update();
</script></body></html>'''
OUT.write_text(code.replace('__DATA__',regions_json),encoding='utf-8')
print(OUT)
