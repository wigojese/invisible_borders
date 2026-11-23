"""Stage 11 offline UX review; uses the same compiled engine and daily checkpoint module, not React/Vite."""
from pathlib import Path
import re, subprocess
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/'INVISIBLE_BORDERS_STAGE_10_OFFLINE_PLAYABLE.html').read_text()
html=html.replace('</head>',f'<style>{(ROOT/"src/geography/stage11Daily.css").read_text()}</style></head>',1)
html=html.replace('THREE-ROUND RESEARCH PILOT / NOT A LIVE DAILY','FIVE-ROUND PRE-RELEASE PILOT / NOT A PUBLISHED DAILY')
html=html.replace('STAGE 10 · SCORING PREVIEW','STAGE 11 · DAILY-FIVE PILOT').replace('STAGE 10 / SCORING PILOT','STAGE 11 / LOCAL FIVE-ROUND PILOT')
html=html.replace('V1.0 / SCORE PILOT','V1.1 / LOCAL PILOT')
html=html.replace('STAGE 10 · NOT A LIVE DAILY','STAGE 11 · NOT A RELEASED DAILY')
html=html.replace('Three sourced pilot questions completed. This is a repeatable scoring demonstration, not today\'s five-question Daily.', 'Five CLDR-backed pilot rounds completed. This test is saved on this device unless in practice mode; public Daily rotation is not implemented.')
html=html.replace(' / 3000',' / 5000').replace('REPLAY RESEARCH PILOT ↺','PRACTICE AGAIN — UNSAVED ↺')
html=html.replace('FIELD TEST 1 / 3','ROUND 1 / 5').replace('NEXT FIELD TEST →','NEXT ROUND →')
html=html.replace('SCORING PREVIEW · ONE LOCK PER ROUND','FIVE-ROUND LOCAL TEST · ONE LOCK PER ROUND').replace('Source-backed answer reveal and scoring are active; no saved progress, no five-round Daily.','Research-pilot scores are saved locally in this browser; the five test questions repeat on future dates.')
html=html.replace('<button id="reset-pilot"', '<a class="stage11-atlas-link" href="#/atlas">OPEN YOUR PERSONAL ATLAS →</a><button id="reset-pilot"', 1)
html=html.replace('<div class="geo-warning"', '<p class="stage11-save-note mono" id="daily-save-status" aria-live="polite">LOCAL PROGRESS / INITIALISING</p><div class="geo-warning"',1)
html=html.replace('Missing tiny-country polygons use approximate location markers. Geography, disputed borders, overseas representations and source joins are still under audit.', 'Some small places use approximate location markers. Official 1:50m geography, source ingestion, independent review and compiled Vite build remain release blockers. These five test questions repeat on new dates.')
# Re-render atlas as an accessible personal collection, no answer leaks before completion.
start=html.index('<section class="inner-scene inner-scene--atlas"')
end=html.index('<section class="inner-scene inner-scene--about"',start)
atlas='''<section class="inner-scene inner-scene--atlas" data-screen="atlas" hidden aria-labelledby="atlas-title"><div class="kicker mono">03 / YOUR PERSONAL ATLAS <span class="tag">LOCAL DEVICE · PRE-RELEASE</span></div><h1 id="atlas-title" class="display">THE MAPS <span>YOU FOUND.</span></h1><p class="stage11-atlas-intro">Completed five-round tests leave a dated score plate on this device. No account or cross-device sync. Clearing browser storage removes your progress.</p><div id="stage11-atlas-list" style="display:grid;gap:24px" aria-live="polite"></div></section>'''
html=html[:start]+atlas+html[end:]
# Remove script area (original stage10 runtime only). Add same engine plus Stage11 checkpoint compilation.
start=html.rfind("<script>(function(){\n'use strict';")
assert start>0
html=html[:start]
for old,new in [('stage10-geo','stage11-geo'),('stage10-copy','stage11-copy')]:
 pattern=re.compile(f'(<script id="{old}" type="application/json">)(.*?)(</script>)',re.DOTALL)
 replacement=f'<script id="{new}" type="application/json">'+(ROOT/'public/data/geo'/('stage11_five_rounds.json' if 'geo' in old else 'stage11_reveal_copy.json')).read_text()+'</script>'
 html,n=pattern.subn(lambda m:replacement,html,count=1);assert n==1,old
# JS runtime expects original stage10 ids.
html=html.replace("getElementById('stage10-geo')","getElementById('stage11-geo')").replace("getElementById('stage10-copy')","getElementById('stage11-copy')")
# Build the daily module. We already have the engine exposed as the stage10 global in the source HTML.
compiled=subprocess.check_output(['node','-e',"const t=require('typescript'),fs=require('fs');process.stdout.write(t.transpileModule(fs.readFileSync('src/game/daily.ts','utf8'),{compilerOptions:{target:t.ScriptTarget.ES2020,module:t.ModuleKind.CommonJS}}).outputText)"],cwd=ROOT,text=True)
html+='\n<script>(function(){ const exports={};const require=(p)=>{if(p==="./engine")return window.__stage10Engine;throw Error("Unknown module "+p)};'+compiled+' window.__stage11Store=exports; })();</script>\n'
# Replace only runtime's source tags (the engine compiled code preceding them is unchanged)
runtime=(ROOT/'tools/stage11_preview_runtime.js').read_text().replace("getElementById('stage10-geo')","getElementById('stage11-geo')").replace("getElementById('stage10-copy')","getElementById('stage11-copy')")
html+='<script>'+runtime+'</script></body></html>'
out=ROOT/'INVISIBLE_BORDERS_STAGE_11_OFFLINE_PLAYABLE.html';out.write_text(html)
print('Stage 11 preview',out,out.stat().st_size)
