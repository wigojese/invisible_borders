"""Validate Stage-3 editorial content invariants, NOT independent source/geometry QA."""
from pathlib import Path
import json
import re

ROOT=Path(__file__).resolve().parents[1]
folder=ROOT/'data'/'pilots'
pilots=json.loads((folder/'three_pilot_questions.json').read_text())['pilotQuestions']
excerpt=json.loads((folder/'cldr49_curated_source_excerpt.json').read_text())
checks=0

def check(condition, description):
    global checks
    checks+=1
    if not condition:
        raise AssertionError(description)

check(len(pilots)==3,'Expect exactly three source-checked pilot records')
check(excerpt['cldrVersion']=='49','Pinned version is CLDR 49')
ids=set()
for row in pilots:
    rid=row['id']
    check(rid not in ids,'Duplicate round id')
    ids.add(rid)
    roster=row['eligibleTerritoryCodes']
    keys=set(roster)
    positives=row['answerTerritoryCodes']
    pset=set(positives)
    check(len(roster)==16,'Stage 3 pilot roster must have 16 positions')
    check(len(keys)==len(roster),'Duplicate territory in roster')
    check(all(re.fullmatch(r'[A-Z]{2}',x) for x in roster),'Only geographic 2-letter codes allowed')
    check(pset.issubset(keys),'Answer must be subset of roster')
    check(3<=len(positives)<=9,'Eligible positive range 3–9')
    check(len(roster)-len(positives)>=3,'Eligible negative minimum 3')
    check(row['nPositive']==len(positives),'Positive count mismatch')
    check(row['nNegative']==len(roster)-len(positives),'Negative count mismatch')
    check(row['nEligible']==len(roster),'Eligible count mismatch')
    check(set(row['classificationByCode'])==keys,'Every roster location must have source classification')
    check(set(row['territoryLabels'])==keys,'Every roster location must have a name')
    check('49' in row['prompt'],'Prompt must show version context')
    check(row['status'].startswith('A-content-verified'),'Not a verified pilot')
    check(len(row['publishBlockers'])>=3,'Must show blockers')
    check(row['provenance']['version'].startswith('49.0.0'),'Version must match authoritative source')
    check(row['provenance']['license']=='Unicode-3.0','License token should be correct')
    check(row['provenance']['url']==excerpt['source'],'Source URL must match')
    field=row['criterion']['sourceKey'].split('.')[-1]
    target=row['criterion']['equals']
    for code in roster:
        if field=='firstDay':
            check(code in excerpt['firstDay'],f'Missing manually recorded explicit first day for {code}')
            val=excerpt['firstDay'][code]
        elif field=='weekendStart':
            val=excerpt['weekendStartExplicit'].get(code,excerpt['weekendStartExplicit']['001'])
        else: raise AssertionError('Unsupported pilot field')
        check(val==row['classificationByCode'][code],f'Mismatch {rid}:{code}')
        check((code in pset)==(val==target),f'Mismatch truth {rid}:{code}')
    check(len(pset)>0,'No positives')

# Extra specific sanity checks grounded in pinned CLDR data:
check('US' in pilots[0]['answerTerritoryCodes'],'US Sunday-first')
check('GB' not in pilots[0]['answerTerritoryCodes'],'GB default Monday-first, not GB-alt variant')
check('AF' in pilots[1]['answerTerritoryCodes'],'Afghanistan Saturday-first')
check('AE' not in pilots[2]['answerTerritoryCodes'],'AE Saturday weekend start by source fallback')
check('IN' not in pilots[2]['answerTerritoryCodes'],'India Sunday weekend start, not Friday')
print(f'PASS: {checks} local fixture consistency checks, 3 x 16 mappings, all Stage-2 selection size constraints.\n')
print('NOT TESTED: official upstream file SHA256/download, Natural Earth geometry joins, editorial second reviewer, user browser/app play.')
