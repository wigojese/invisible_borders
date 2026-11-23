"""Stage 10 browser parity harness. Does NOT execute React or replace a Vite production build."""
from pathlib import Path
import json,re,subprocess
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/'INVISIBLE_BORDERS_STAGE_9_OFFLINE_MAP_PREVIEW.html').read_text()
# Inject style, styles from final React component
css=(ROOT/'src/geography/stage10Reveal.css').read_text()
html=html.replace('</head>',f'<style>{css}</style></head>',1)
html=html[:html.index('<script id="stage9-data"')]
html=html.replace('<section class="geolab" data-screen="daily"', '<section class="geolab stage10" data-screen="daily"')
html=html.replace('STAGE 09 · GEOGRAPHY PREVIEW','STAGE 10 · SCORING PREVIEW').replace('Real, simplified geography for testing the territory picker. <strong>No scores, answers or Daily progress yet.</strong>','Select the countries that match a researched rule. <strong>Lock to see what you found—and what you missed.</strong>')
html=html.replace('PREVIEW DATA / NOT PRODUCTION GEOGRAPHY','THREE-ROUND RESEARCH PILOT / NOT A LIVE DAILY')
html=html.replace('NO LOCK OR RESULTS IN STAGE 9','SCORING PREVIEW · ONE LOCK PER ROUND').replace('Selection behavior only. Scoring and reveal are reserved for Stage 10.','Source-backed answer reveal and scoring are active; no saved progress, no five-round Daily.')
html=html.replace('FIELD TEST 1/3','FIELD TEST 1 / 3').replace('V0.9 / GEO LAB','V1.0 / SCORE PILOT').replace('STAGE 9 · NOT A LIVE GAME','STAGE 10 · NOT A LIVE DAILY')
html=html.replace('STAGE 9 / REAL GEOGRAPHY PREVIEW · NO PLAYABLE DAILY YET','STAGE 10 / SCORING PILOT · NOT A LIVE DAILY').replace('Stage 9 Geography Review','Stage 10 Scoring Review')
# Mode controls and markup remain the Stage9 functional prototype, plus revealed states
html=html.replace('<div class="geo-stage-limit">', '<div class="geo-stage-limit">')
html=html.replace('<div class="geo-round-selector" role="group" aria-label="Preview questions">', '<div class="geo-round-selector" role="group" aria-label="Preview questions" hidden>')
html=html.replace('</div></div></div></section>', '''</div>
<div id="commit-zone" class="commit-zone"><p class="mono">ONE COMMITMENT PER ROUND · NO TIMER</p><button id="lock-map" class="commit-button" disabled>LOCK THE MAP ↗</button><button id="skip-round" class="skip-button">SKIP / REVEAL WITHOUT CLAIMS</button></div>
<section id="reveal-zone" class="reveal-zone" aria-live="polite" aria-label="Answer reveal" hidden><span id="result-mode" class="mono"></span><strong class="reveal-score"><span id="result-points"></span><small> / 1000</small></strong><div class="reveal-counts"><span><b id="result-hits">0</b> HIT</span><span><b id="result-extras">0</b> EXTRA</span><span><b id="result-missed">0</b> MISSED</span></div><p id="result-plain" class="reveal-plain"></p><h3 id="result-headline"></h3><p id="result-explanation"></p><p class="geo-source-note" id="result-scope"></p><details><summary>HOW SCORE & SOURCE WORK</summary><p>Perfect answers earn 1,000; selecting everything earns zero. All eligible places are weighted equally, not by area.</p><p id="result-uncertainty"></p><p id="result-source"></p></details><button id="next-round" class="commit-button next-button">NEXT FIELD TEST →</button></section>
</div></div><section id="pilot-summary" class="pilot-complete" hidden aria-label="Pilot summary"><span class="mono">FIELD TEST / COMPLETE</span><h2 class="display">THE LINES <em>YOU FOUND.</em></h2><strong class="pilot-total"><span id="pilot-total">0</span><small> / 3000</small></strong><p>Three sourced pilot questions completed. This is a repeatable scoring demonstration, not today's five-question Daily.</p><ol id="pilot-round-scores"></ol><button id="reset-pilot">REPLAY RESEARCH PILOT ↺</button></section></section>''',1)
# Remove mistakenly duplicated class? output check uses exact replacement count
geo=(ROOT/'public/data/geo/stage9_lowres_preview.json').read_text()
copy=(ROOT/'public/data/geo/stage10_reveal_copy.json').read_text()
# Reuse JS engine compiled from the same TS source as React uses
compiled=subprocess.check_output(['node','-e',"const t=require('typescript'),fs=require('fs');process.stdout.write(t.transpileModule(fs.readFileSync('src/game/engine.ts','utf8'),{compilerOptions:{target:t.ScriptTarget.ES2020,module:t.ModuleKind.CommonJS}}).outputText)"],cwd=ROOT,text=True)
script=(ROOT/'tools/stage10_preview_runtime.js').read_text()
footer='''<script id="stage10-geo" type="application/json">'''+geo+'''</script><script id="stage10-copy" type="application/json">'''+copy+'''</script><script>
(function(){ const exports={}; '''+compiled+'''window.__stage10Engine=exports; })();
</script><script>'''+script+'''</script></body></html>'''
html+=footer
out=ROOT/'INVISIBLE_BORDERS_STAGE_10_OFFLINE_PLAYABLE.html';out.write_text(html)
print('Stage 10 preview',out,'size',out.stat().st_size)
