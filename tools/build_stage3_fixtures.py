"""Stage 3 *editorial fixture generator*, not a production content pipeline.

Recorded CLDR source values were MANUALLY transcribed from the pinned 49.0.0
weekData.json (2026-11-23). This script does not download official data or
verify mapping to Natural Earth polygons. Future ingestion must use a pinned
source download and its SHA256, then apply independent editorial review.
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data' / 'pilots'
OUT.mkdir(parents=True, exist_ok=True)
SOURCE='https://raw.githubusercontent.com/unicode-org/cldr-json/49.0.0/cldr-json/cldr-core/supplemental/weekData.json'

# Hand-read against the complete pinned source in browser; not independently downloaded.
first_day = {
    '001':'mon',
    'US':'sun','CA':'sun','MX':'sun','BR':'sun','JP':'sun','KR':'sun','IN':'sun','SG':'sun',
    'GB':'mon','FR':'mon','DE':'mon','GE':'mon','CN':'mon','AU':'mon','NZ':'mon','AE':'mon',
    'AF':'sat','BH':'sat','EG':'sat','DZ':'sat','IR':'sat','JO':'sat','KW':'sat','QA':'sat',
    'SA':'sun', 'IL':'sun','IQ':'sat'
}
weekend_start = {
    '001':'sat','BH':'fri','EG':'fri','IL':'fri','IQ':'fri','IR':'fri','JO':'fri',
    'KW':'fri','QA':'fri','IN':'sun',
}

source_excerpt = {
    'source':SOURCE,
    'release_tag':'49.0.0',
    'cldrVersion':'49',
    'capture_method':'MANUAL transcription, checked against web-rendered pinned full source; NOT a downloaded or hash-verified source snapshot',
    'accessed':'2026-11-23',
    'license':'Unicode-3.0',
    'firstDay':first_day,
    'weekendStartExplicit':weekend_start,
    'weekendStartFallback':'001',
    'notes':['This reduced excerpt contains only the source keys needed for three pilot rosters.',
      'For weekendStart, absence in full original table is verified against its complete list and implies 001=sat.',
      'Country labels are illustrative ISO 3166-1 alpha-2 matching CLDR territory keys; Natural Earth crosswalk NOT verified.',
      'The CLDR value is a locale convention, not an observational claim about every resident.' ]
}
(OUT/'cldr49_curated_source_excerpt.json').write_text(json.dumps(source_excerpt,indent=2,ensure_ascii=False)+'\n')

names={
'US':'United States','CA':'Canada','MX':'Mexico','BR':'Brazil','JP':'Japan',
'KR':'South Korea','IN':'India','SG':'Singapore','GB':'United Kingdom','FR':'France',
'DE':'Germany','GE':'Georgia','CN':'China','AU':'Australia','NZ':'New Zealand',
'AE':'United Arab Emirates','AF':'Afghanistan','BH':'Bahrain','EG':'Egypt',
'DZ':'Algeria','IR':'Iran','JO':'Jordan','KW':'Kuwait','QA':'Qatar',
'SA':'Saudi Arabia','IL':'Israel','IQ':'Iraq'
}
rosters=[
('ib-cldr49-001', 'According to Unicode CLDR 49, which of these places have SUNDAY as the default first day shown on a calendar?',
 ['US','CA','MX','BR','JP','KR','IN','SG','GB','FR','DE','GE','CN','AU','NZ','AE'], 'firstDay','sun',
 'The calendar does not start on the same day everywhere.',
 'Unicode CLDR 49 records Sunday as the default first calendar-display day for some places, and Monday for others. This does not define legal working weeks or individual preferences.'),
('ib-cldr49-002', 'According to Unicode CLDR 49, which of these places have SATURDAY as the default first day shown on a calendar?',
 ['AF','BH','EG','DZ','IR','JO','KW','QA','AE','SA','US','GB','FR','IN','JP','GE'], 'firstDay','sat',
 'Not every calendar begins on Monday or Sunday.',
 'CLDR 49 records a Saturday-first calendar display in some regions. A calendar setting is not necessarily a workplace schedule or a legal requirement.'),
('ib-cldr49-003', 'According to Unicode CLDR 49, which of these places have FRIDAY as their recorded default weekend start?',
 ['BH','EG','IL','IQ','IR','JO','KW','QA','US','IN','DE','FR','GB','JP','AE','GE'], 'weekendStart','fri',
 'The weekend does not always start on Saturday.',
 'CLDR 49 models Friday as the default weekend start in some regions. These are software locale defaults, not a guarantee that everyone has Friday off. The source explicitly has India starting Sunday and a Saturday fallback for unspecified regions.')
]
pilots=[]
for id, prompt, roster, field, positive, insight, note in rosters:
    if field=='firstDay':
        truth={code:first_day[code] for code in roster}
    else:
        truth={code:weekend_start.get(code,weekend_start['001']) for code in roster}
    positives=[c for c in roster if truth[c]==positive]
    negatives=[c for c in roster if truth[c]!=positive]
    pilots.append({
        'id':id, 'status':'A-content-verified / map-join-pending',
        'language':'en', 'category':'Everyday Conventions',
        'prompt':prompt, 'instruction':'Claim the places that fit.',
        'eligibleTerritoryCodes':roster,'answerTerritoryCodes':positives,
        'classificationByCode':truth,
        'criterion':{'sourceKey':f'weekData.{field}', 'equals':positive,
             'inheritance':'For weekendStart, missing territory keys use explicit world default 001=sat; firstDay chosen entries have explicit values.'},
        'unit':{'type':'cldr-territory','codeSystem':'CLDR region code; first-pass ISO 3166-1 alpha-2 labels',
                'mapGeometryJoinStatus':'PENDING: no verified Natural Earth polygon crosswalk'},
        'nEligible':len(roster),'nPositive':len(positives),'nNegative':len(negatives),
        'territoryLabels':{k:names[k] for k in roster},
        'editorial':{'revealHeadline':insight,'explanation':note,
                    'uncertaintyLabel':'Normative/locale data convention, not population-survey measurement',
                    'scopeNotice':'Only the marked 16 places are scored; outside areas are not classified in this round.'},
        'provenance':{'title':'Unicode CLDR 49 — supplemental weekData.json',
                    'publisher':'Unicode, Inc.', 'version':'49.0.0 / CLDR 49',
                    'releaseDate':'2026-10-22','accessedDate':'2026-11-23',
                    'url':SOURCE,
                    'documentationUrl':'https://www.unicode.org/reports/tr35/tr35-dates.html#Week_Data',
                    'license':'Unicode-3.0',
                    'sourceRange':'firstDay lines 58–209; weekendStart lines 211–230 in pinned raw file',
                    'method':'Explicit version-pinned CLDR region value match; weekendStart fallback to 001=sat',
                    'verification':'Manual line-by-line source check for all named values and fallback; NOT automated source fetch or shapefile QA'},
        'publishBlockers':['Verify CLDR region-to-map geometry crosswalk and disputed/overseas representation',
                           'Independently ingest pinned source and record SHA256',
                           'Second-editor review of prompt, source semantics and answer map']
    })
result={
 'format':'invisible-borders/stage3-content-fixture/v1',
 'generatedFor':'Stage 3 editorial review, not a production deploy',
 'sourceLibrary':{'cldr-weekdata-49':{'url':SOURCE,'version':'49.0.0','accessed':'2026-11-23','license':'Unicode-3.0'}},
 'pilotQuestions':pilots
}
(OUT/'three_pilot_questions.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
print('Wrote curated source excerpt and',len(pilots),'pilot questions')
for p in pilots: print(p['id'],p['nPositive'], 'positive',p['nNegative'],'negative',p['answerTerritoryCodes'])
