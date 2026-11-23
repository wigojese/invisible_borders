"""Independent-from-game-fixture *manual reference transcription* check.

The country-value sets below were transcribed for this audit from Unicode CLDR
release-49/common/supplemental/supplementalData.xml, <weekData> (around
lines 4501-4579). This is not a raw-source checksum or independent human sign-off.

Usage: python tools/stage13_content_qa.py
"""
from __future__ import annotations
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]
geo=json.loads((ROOT/'public/data/geo/stage11_five_rounds.json').read_text())
copy=json.loads((ROOT/'public/data/geo/stage11_reveal_copy.json').read_text())
roster=geo['roster']
features={x['id'] for x in geo['features']}

# Manually read from CLDR release-49 official XML, not copied from the game answers.
FIRST_SUN=set('US CA MX BR JP KR IN SG IL SA'.split())
FIRST_SAT=set('AF BH DZ EG IQ IR JO KW QA'.split())
MIN4=set('DE FR GB IT ES SE CH PL'.split())
WEEKEND_FRI=set('BH DZ EG IL IQ IR JO KW QA SA'.split())
WEEKEND_THU={'AF'}
WEEKEND_SUN={'IN'}

def reference_value(code:str,idx:int)->bool:
    if idx==0: return code in FIRST_SUN
    if idx==1: return code in FIRST_SAT
    if idx==2: return code in WEEKEND_FRI
    if idx==3: return code in MIN4
    if idx==4: return code not in WEEKEND_FRI|WEEKEND_THU|WEEKEND_SUN
    raise ValueError(idx)

assert len(geo['pilots'])==5
assert len(roster)==32
checks=[]
for idx,q in enumerate(geo['pilots']):
    assert len(q['eligible'])==16 and len(q['answers'])==8, q['id']
    assert len(set(q['eligible']))==16 and set(q['answers']).issubset(q['eligible'])
    assert q['id'] in copy and copy[q['id']]['provenance']['url'].startswith('https://raw.githubusercontent.com/unicode-org/cldr-json/49.0.0/')
    for code in q['eligible']:
        assert code in roster, f'missing roster code {code}'
        match=reference_value(code,idx)
        claimed=code in q['answers']
        assert match==claimed, f"CONTENT MISMATCH {q['id']} {code}: expected {match}, fixture {claimed}"
        row=roster[code]
        assert row['kind'] in ('polygon','point-fallback')
        if row['kind']=='polygon': assert row['iso3'] in features,(q['id'],code,'missing polygon')
        else: assert code in ('SG','BH') and 'warning' in row and len(row['point'])==2
        checks.append(dict(question=q['id'],code=code,source_expected=match,game_answer=claimed,geometry=row['kind'],passed=True))

result={'audit_date':'2026-11-23','status':'manual official CLDR release-49 XML crosscheck; not checksum/second-editor certification',
'upstream_url':'https://raw.githubusercontent.com/unicode-org/cldr/release-49/common/supplemental/supplementalData.xml',
'static_reference':'weekData, <minDays>/<firstDay>/<weekendStart>, including 001 fallback',
'questions':5,'total_classification_checks':len(checks),'passed':len(checks),
'candidate_iso2_total':len(roster),'distinct_eligible_iso2':len({r['code'] for r in checks}),
'point_fallbacks':[k for k,v in roster.items() if v['kind']=='point-fallback'],
'rows':checks,'remaining':['raw upstream source checksum','second independent editorial reviewer','official 1:50m polygon and disputed-area audit']}
out=ROOT/'design/stage13/content_crosscheck.json';out.write_text(json.dumps(result,indent=2)+'\n')
print('PASSED',len(checks),'/',len(checks),'CLDR-based classifications across five questions')
print('POINT FALLBACKS',result['point_fallbacks'])
print('UNRESOLVED',result['remaining'])
