"""Stage 11 structural and internal editorial-fixture checks; NOT independent source verification."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
g=json.loads((ROOT/'public/data/geo/stage11_five_rounds.json').read_text())
e=json.loads((ROOT/'public/data/geo/stage11_reveal_copy.json').read_text())
old=json.loads((ROOT/'public/data/geo/stage9_lowres_preview.json').read_text())
manifest=json.loads((ROOT/'data/pilots/stage11_five_round_editorial_manifest.json').read_text())
checks=0
def test(t,what):
 global checks
 checks+=1
 if not t:raise AssertionError(what)
test(len(g['pilots'])==5,'five questions')
for i in range(3):test(g['pilots'][i]==old['pilots'][i],f'old pilot {i} unchanged')
features={f['id'] for f in g['features']}
for r in g['pilots']:
 test(len(r['eligible'])==16,f'16 candidates {r["id"]}')
 test(len(r['answers'])==8,f'8 positive {r["id"]}')
 test(len(set(r['eligible']))==16,f'unique candidates {r["id"]}')
 test(set(r['answers']).issubset(r['eligible']),f'answers subset {r["id"]}')
 test(r['id'] in e,f'editorial copy {r["id"]}')
 for c in r['eligible']:
  test(c in g['roster'],f'roster {c}')
  if c in g['roster']:
   t=g['roster'][c];test(t['iso3'] in features or t['kind']=='point-fallback',f'map {c}')
for r in g['pilots'][3:]:
 recorded=manifest['newClassifications'][r['id']]
 for code in r['eligible']:
  expected='4' if r['id'].endswith('004') else 'sat'
  test((recorded[code]==expected)==(code in r['answers']),f'classification for {code} in {r["id"]}')
test(g['source']['productionBlocked']==True,'production blocked')
test(len(manifest['mandatoryBlockers'])>=5,'release blockers retained')
print('STAGE 11:',checks,'structural/internal source-fixture checks PASS; original upstream data digest and independent reviewer remain unverified.')
