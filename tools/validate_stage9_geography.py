"""Structural and pilot-code QA only; NOT official 50m cartographic QA."""
from pathlib import Path
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]
file=ROOT/'public/data/geo/stage9_lowres_preview.json'
d=json.loads(file.read_text());fixtures=json.loads((ROOT/'data/pilots/three_pilot_questions.json').read_text())
checks=[]
def check(cond,why):
 checks.append((why,bool(cond)))
 if not cond:print('FAIL',why)
check(d['status']=='LOW_RESOLUTION_PREVIEW_NOT_50M','Source clearly labelled nonproduction')
check(d['source']['productionBlocked'] is True,'Production gate closed')
check(d['source']['upstreamRelease']=='unverified','Fixture version not invented')
check(d['projection']=='Equal Earth EPSG:8857','Explicit equal-area projection')
check(len(d['features'])==177,'177 independently sourced shapes available')
check(len({f['id'] for f in d['features']})==len(d['features']),'Feature IDs unique')
check(len(d['roster'])==27,'27 region crosswalk entries')
check(sum(v['kind']=='polygon' for v in d['roster'].values())==25,'25 mapped polygon choices')
check({k for k,v in d['roster'].items() if v['kind']=='point-fallback'}=={'SG','BH'},'Only missing Singapore/Bahrain are approximate pins')
check(d['roster']['FR']['iso3']=='FRA','France alias uniquely assigned despite legacy -99 ISO A3')
check(len(d['pilots'])==3,'Only three content-backed pilot questions')
for f in d['features']:
 check(f['path'].startswith('M') and f['path'].endswith('Z'),f'Feature {f["id"]} is closed SVG path')
 check(bool(re.fullmatch(r'[MLZ.0-9,\-]+',f['path'])),f'Feature {f["id"]} uses sanitized SVG commands')
 check(all(-2<=x<=902 for x in f['point'][:1]) and -2<=f['point'][1]<=454, f'Feature {f["id"]} representative point in SVG view')
for q in d['pilots']:
 actual=next(x for x in fixtures['pilotQuestions'] if x['id']==q['id'])
 check(q['eligible']==actual['eligibleTerritoryCodes'],q['id']+' preserves original eligible list')
 check(q['answers']==actual['answerTerritoryCodes'],q['id']+' preserves source-verified answer code list')
 check(len(q['eligible'])==16 and len(q['answers'])==8,q['id']+' 16 eligible and eight positive')
 check(len(set(q['eligible']))==16 and set(q['answers']).issubset(set(q['eligible'])),q['id']+' eligibility unique/answers contained')
 check(all(c in d['roster'] for c in q['eligible']),q['id']+' every region mapped or marked approximate')
for k,v in d['roster'].items():
 check(v['iso3'] in {f['id'] for f in d['features']} or v['kind']=='point-fallback',k+' crosswalk target exists or has point fallback')
summary={'passed':sum(b for _,b in checks),'total':len(checks),'failed':[k for k,b in checks if not b], 'productionPass':False,'dataFileSha256':hashlib.sha256(file.read_bytes()).hexdigest()}
(ROOT/'design/stage9/previews/data_checks.json').write_text(json.dumps(summary,indent=2))
print(summary['passed'],'/',summary['total'],'checks; production gate CLOSED')
if summary['failed']:raise SystemExit(1)
