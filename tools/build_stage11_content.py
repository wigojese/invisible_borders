"""Create Stage 11 five-round pre-release content, without claiming independent source signoff.

CLDR 49 values were manually checked against the pinned public source at:
https://raw.githubusercontent.com/unicode-org/cldr-json/49.0.0/cldr-json/cldr-core/supplemental/weekData.json
No local source mirror or upstream SHA256 is available; do not claim official raw ingestion.
"""
from pathlib import Path
import json, copy
ROOT=Path(__file__).resolve().parents[1]
geo=json.loads((ROOT/'public/data/geo/stage9_lowres_preview.json').read_text())
copybook=json.loads((ROOT/'public/data/geo/stage10_reveal_copy.json').read_text())
features={feature['id']:feature for feature in geo['features']}
new_countries={'ES':('Spain','ESP'),'IT':('Italy','ITA'),'CH':('Switzerland','CHE'),'PL':('Poland','POL'),'SE':('Sweden','SWE')}
for code,(name,iso3) in new_countries.items():
    assert iso3 in features, f'Missing polygon: {iso3}'
    f=features[iso3]
    geo['roster'][code]={'iso3':iso3,'name':name,'kind':'polygon','point':f['point']}
source='https://raw.githubusercontent.com/unicode-org/cldr-json/49.0.0/cldr-json/cldr-core/supplemental/weekData.json'
# A 16-place, balanced set with direct CLDR minDays=4 positives vs 001=1 fallbacks / US=1.
a=['DE','FR','GB','IT','ES','SE','CH','PL','US','CA','AU','NZ','BR','IN','JP','GE']
b=['US','CA','FR','DE','JP','GE','AE','AU','BH','EG','IL','IQ','IR','JO','IN','AF']
truth_a=['DE','FR','GB','IT','ES','SE','CH','PL']
truth_b=['US','CA','FR','DE','JP','GE','AE','AU']
for id,prompt,eligible,answers in [
('ib-cldr49-004','According to Unicode CLDR 49, where must the first calendar week contain at least FOUR days of the new year?',a,truth_a),
('ib-cldr49-005','According to Unicode CLDR 49, which places have SATURDAY as their default weekend start?',b,truth_b)]:
    geo['pilots'].append({'id':id,'prompt':prompt,'eligible':eligible,'answers':answers})
# Distinguish explicitly sourced keys vs CLDR 001 fallback.
copybook['ib-cldr49-004']={
  'revealHeadline':'A new year does not always start with Week 1.',
  'explanation':'CLDR 49 uses a minimum-days rule for the first calendar week. The eight highlighted European regions use four days; the other eight use the world default of one day, except the US which also explicitly specifies one. This is a software week-numbering convention, not a universal celebration or legal requirement.',
  'scopeNotice':'Only the 16 marked places are eligible. This measures a locale week-numbering parameter, not people’s individual calendar settings.',
  'uncertaintyLabel':'Normative CLDR weekData.minDays values; world-default 001=1 applied where no region override exists.',
  'provenance':{'title':'Unicode CLDR 49 — supplemental weekData.minDays','publisher':'Unicode, Inc.','version':'CLDR 49 / 49.0.0','releaseDate':'2026-10-22','url':source,'documentationUrl':'https://www.unicode.org/reports/tr35/tr35-dates.html#Week_Data'}}
copybook['ib-cldr49-005']={
  'revealHeadline':'Even the start of a weekend is a map of conventions.',
  'explanation':'CLDR 49 defines Saturday as the default weekend start (001=sat), with regional exceptions. The eight scored Saturday places inherit that setting; the others have explicit Friday, Sunday or Thursday starts. This does not establish when all people actually stop working.',
  'scopeNotice':'Only the 16 marked places are eligible. Saturday-first here is the CLDR calendar-display default, not a national law.',
  'uncertaintyLabel':'Normative CLDR weekendStart convention; explicit overrides and 001=sat inheritance verified in the published tagged source.',
  'provenance':{'title':'Unicode CLDR 49 — supplemental weekData.weekendStart','publisher':'Unicode, Inc.','version':'CLDR 49 / 49.0.0','releaseDate':'2026-10-22','url':source,'documentationUrl':'https://www.unicode.org/reports/tr35/tr35-dates.html#Week_Data'}}
# Exact values checked against the pinned online source; do not misrepresent method.
classifications={
 'ib-cldr49-004':{x:('4' if x in truth_a else '1') for x in a},
 'ib-cldr49-005':{x:('sat' if x in truth_b else {'BH':'fri','EG':'fri','IL':'fri','IQ':'fri','IR':'fri','JO':'fri','IN':'sun','AF':'thu'}[x]) for x in b}
}
for round in geo['pilots']:
    assert len(round['eligible'])==16 and len(round['answers'])==8
    assert len(set(round['eligible']))==16 and set(round['answers'])<=set(round['eligible'])
    assert all(k in geo['roster'] for k in round['eligible'])
    assert all(any(f['id']==geo['roster'][k]['iso3'] for f in geo['features']) or geo['roster'][k]['kind']=='point-fallback' for k in round['eligible'])
    assert round['id'] in copybook
geo['format']='ib-pre-release-five-v1'
geo['status']='PRE_RELEASE_RESEARCH_PREVIEW_NOT_PUBLICATION_READY'
geo['source']['productionBlocked']=True
public=ROOT/'public/data/geo'
(public/'stage11_five_rounds.json').write_text(json.dumps(geo,indent=2,ensure_ascii=False)+'\n')
(public/'stage11_reveal_copy.json').write_text(json.dumps(copybook,indent=2,ensure_ascii=False)+'\n')
editorial={'edition':'ib-stage11-cldr49-pilot-001','verification':'Manual verification of pinned public CLDR 49 values. Original source not ingested in workspace; second editor not signed off. NOT PUBLISHABLE.',
 'sourceUrl':source,'positiveAnswerCounts':{r['id']:len(r['answers']) for r in geo['pilots']},'newClassifications':classifications,
 'sourceChecks':{'weekData.minDays':{'001':'1','US':'1','explicitFour':truth_a},'weekData.weekendStart':{'001':'sat','explicitExceptions':{x:classifications['ib-cldr49-005'][x] for x in b if x not in truth_b}}},
 'mandatoryBlockers':['Natural Earth official 1:50m v5.1.1 source with verified checksum','CLDR-to-Natural Earth crosswalk including disputed regions and small islands','npm production build and compiled React E2E','independent pinned Unicode source ingestion SHA256 and editorial second review','physical device and screen reader QA','new diverse verified question editions before public daily rotation']}
(ROOT/'data/pilots/stage11_five_round_editorial_manifest.json').write_text(json.dumps(editorial,indent=2,ensure_ascii=False)+'\n')
print('Stage 11 pilot: 5 rounds; 32 mapped country codes; five extra polygons; all geometry joins resolvable at legacy preview scale.')
