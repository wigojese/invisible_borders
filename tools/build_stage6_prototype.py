#!/usr/bin/env python3
"""Build Stage 6 standalone HTML by inlining approved texture assets, UX CSS/JS, and pilot source data."""
from pathlib import Path
import json,base64,html
base=Path(__file__).resolve().parents[1]
p=base/'design/prototype'
src=p/'src'
fixtures=json.loads((base/'data/pilots/three_pilot_questions.json').read_text())
rounds=[]
headlines=[
 'Where does the calendar week begin on <em>Sunday?</em>',
 'Where does the calendar week begin on <em>Saturday?</em>',
 'Where does the recorded weekend begin on <em>Friday?</em>'
]
for i,q in enumerate(fixtures['pilotQuestions']):
    rounds.append(dict(id=q['id'],headline=headlines[i],eligible=q['eligibleTerritoryCodes'],answers=q['answerTerritoryCodes'],names=q['territoryLabels'],instruction='Claim the places whose default locale setting matches this question.',source=q['provenance']['title']+' / version '+q['provenance']['version'],sourceURL=q['provenance']['url'],revealHeadline=q['editorial']['revealHeadline'],explanation=q['editorial']['explanation'],scope=q['editorial']['scopeNotice']+' Not a legal or universal social rule.',fictional=False))
fictional_names=['Inkfall','Copper Bay','Bellwater','Northfold','Mossport','Ash Hill','Wren Isle','Saffron Point','Deep Harbor','Paperwick','Cedar Reach','Flintown','Old Lantern','Cobalt Vale','Red Marsh','Sandglass']
fictional_codes=['A'+chr(65+i) for i in range(16)]
for i in range(2):
    positives=[0,2,5,7,9,11,13,15] if i==0 else [1,3,4,6,8,10,12,14]
    rounds.append(dict(id=f'fictional-ux-{i+4}',headline=['Which imagined towns use the <em>blue seal?</em>','Where does the <em>third bell</em> ring?'][i],eligible=fictional_codes,answers=[fictional_codes[j] for j in positives],names=dict(zip(fictional_codes,fictional_names)),instruction='Explore an invented local convention in a fictional archipelago.',source='Invented for Stage 6 UX mechanics validation; no real research source or geographic claim.',sourceURL='',revealHeadline=['Two colours, one imaginary tradition.','The third bell divides an imaginary world.'][i],explanation=['The blue-seal tradition is invented so the prototype can test a full daily loop without implying that unsupported facts are sourced.','The third-bell tradition is fictional. This reveal is a user-experience exercise, not a statement about real people or regions.'][i],scope='Only the 16 imaginary towns are eligible; there is no real-world geography here.',fictional=True))
css=(src/'ux.css').read_text()
for var,file in [('paper-tex','paper_fibre.webp'),('coral-tex','coral_ink.webp'),('blue-tex','cobalt_gouache.webp')]:
    path=base/'design/system/assets'/file
    encoded=base64.b64encode(path.read_bytes()).decode('ascii')
    css=css.replace(f'var(--{var})',f'url("data:image/webp;base64,{encoded}")')
js=(src/'ux.js').read_text().replace('__ROUND_DATA__',json.dumps(rounds,ensure_ascii=False,separators=(',',':')))
htmltext='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="theme-color" content="#20232A"><title>Invisible Borders — Stage 6 UX Prototype</title><style>'+css+'</style></head><body><main id="app"><aside class="desktop-margin" aria-label="Stage 6 desktop review notes"><span class="mono">FIELD GUIDE 001 / DESIGN STUDY</span><h2>THE MAP<br>IS NOT<br><span>THE WORLD.</span></h2><p>Five borders. One very strange atlas. Claim what you know and leave the rest unmarked.</p><div class="paperband"><p><strong>STAGE 06 PROTOTYPE</strong><br>Focus on the mobile screen. This desktop edition keeps the same accessible actions and scoring logic rather than inventing a separate game.</p></div><div class="mono">C1 INK RIOT · GRAIN / PRINT / PRECISION</div><div class="arch" aria-hidden="true"></div></aside><div id="frame"></div><div id="live-status" role="status" aria-live="polite" aria-atomic="true"></div></main><script>'+js+'</script></body></html>'
(p/'index.html').write_text(htmltext)
(p/'ROUND_DATA_PREVIEW.json').write_text(json.dumps(rounds,indent=2,ensure_ascii=False))
print('Generated',p/'index.html',len(htmltext),'characters,',len(rounds),'rounds')
