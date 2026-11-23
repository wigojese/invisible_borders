"""Compose a self-contained browser preview from approved Stage 11 plus Stage 12 refinements.
No React compilation is claimed; CSS and authored artwork mirror source files.
"""
from pathlib import Path
import base64,re
ROOT=Path(__file__).resolve().parents[1]
base_path=ROOT/'INVISIBLE_BORDERS_STAGE_11_OFFLINE_PLAYABLE.html'
s=base_path.read_text()
s=s.replace('Saturday-first here is the CLDR calendar-display default, not a national law.', 'Saturday is the CLDR default weekend-start day for these places. This is not a statement about the first calendar day, a legal requirement, or everyone’s work schedule.')
base_css=(ROOT/'src/geography/geoLab.css').read_text()
# Ensure Stage 11's browsable legacy preview also carries the user-requested fix.
fix=base_css[base_css.index('.geolab .geo-roster-panel, .geolab .geo-count'):]
style='<style id="stage11-contrast-hotfix">'+fix+'</style>'
if 'id="stage11-contrast-hotfix"' in s:
 s=re.sub(r'<style id="stage11-contrast-hotfix">.*?</style>',lambda m:style,s,count=1,flags=re.S)
else:
 s=s.replace('</head>',style+'</head>',1)
base_path.write_text(s)
# Stage 12 keyboard-focus preservation: the legacy preview re-renders roster buttons
# on each toggle. Reapply focus to the corresponding new button after replacement.
old_toggle="function toggle(code){if(mode!=='select'||revealed()||!eligible().has(code))return;const held=run.claims.includes(code);act({type:'TOGGLE',code});notify(`${d.roster[code].name} ${held?'removed':'claimed'}.`)}"
new_toggle="function toggle(code){if(mode!=='select'||revealed()||!eligible().has(code))return;const focused=roster.contains(document.activeElement)?document.activeElement.dataset.code:null;const held=run.claims.includes(code);act({type:'TOGGLE',code});notify(`${d.roster[code].name} ${held?'removed':'claimed'}.`);if(focused){const replacement=Array.from(roster.children).find(el=>el.dataset.code===focused);replacement?.focus({preventScroll:true})}}"
s=s.replace(old_toggle,new_toggle,1)

# Build separate stage12 review output; source code keeps two assets as local static files.
assets={key:'data:image/webp;base64,'+base64.b64encode((ROOT/'public/art'/key).read_bytes()).decode('ascii') for key in ('stage12_city_tram.webp','stage12_landscape.webp')}
css=(ROOT/'src/styles/stage12.css').read_text()
for key,data in assets.items():css=css.replace("/art/"+key,data)
css=css.replace('.stage12-world-art{','.stage12-world-art{')
s=s.replace('</head>','<style id="stage12-art-and-motion">'+css+'</style></head>',1)
# Replace the old geometric hero SVG with the original authored painting. Narrow exact replacement.
pattern=r'(<div class="hero-art-window">)<svg class="world-art world-art--hero".*?</svg>'
img='<img class="world-art world-art--hero stage12-world-art" src="'+assets['stage12_city_tram.webp']+'" alt="" aria-hidden="true" decoding="async" width="1280" height="680">'
s,n=re.subn(pattern,lambda m:m.group(1)+img,s,count=1,flags=re.S)
assert n==1, 'Old hero image not found'
s=s.replace('class="geolab stage10" data-screen="daily"','class="geolab stage10 stage12" data-scene="calendar" data-phase="choosing" data-screen="daily"',1)
s=s.replace('<div class="geo-instrument"><div class="geo-question','<div class="geo-instrument"><div class="stage12-moodstrip" aria-hidden="true"></div><div class="geo-question',1)
s=s.replace('STAGE 11 · DAILY-FIVE PILOT','STAGE 12 · ART & MOTION PILOT').replace('STAGE 11 · NOT A RELEASED DAILY','STAGE 12 · NOT A RELEASED DAILY')
s=s.replace('V1.1 / LOCAL PILOT','V1.2 / ART STUDY')
# State change watcher affects decoration only, never game logic.
js='''<script id="stage12-scene-controller">(function(){
 const host=document.querySelector('.geolab.stage12');const idx=document.getElementById('round-index');const result=document.getElementById('reveal-zone');
 if(!host||!idx||!result)return;
 function sync(){const number=Number((idx.textContent.match(/\\d+/)||[])[0]||1); const scene=(number===3||number===5)?'weekend':'calendar';
 if(host.dataset.scene!==scene)host.dataset.scene=scene;
 const phase=!result.hidden?'revealed':'choosing';if(host.dataset.phase!==phase)host.dataset.phase=phase;}
 const obs=new MutationObserver(sync);obs.observe(idx,{childList:true,characterData:true,subtree:true});obs.observe(result,{attributes:true,attributeFilter:['hidden']});
 sync();
})();</script>'''
s=s.replace('</body>',js+'</body>',1)
out=ROOT/'INVISIBLE_BORDERS_STAGE_12_OFFLINE_PLAYABLE.html';out.write_text(s)
print(out,out.stat().st_size,'bytes; static artworks inline')
