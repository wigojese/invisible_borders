#!/usr/bin/env python3
"""Stage-9 preview geography. NOT approved Natural Earth 1:50m production geometry.

Source: local pyogrio test fixture of the historical Natural Earth lowres dataset;
          the exact upstream release of this fixture is not authenticated.
Projection: WGS84 -> Equal Earth (EPSG:8857); export flattened SVG path segments.
"""
from __future__ import annotations
import hashlib,json,re
from pathlib import Path
import geopandas as gpd
from shapely.ops import transform
from pyproj import Transformer

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'public/data/geo/stage9_lowres_preview.json'
SRC=Path('/opt/pyvenv/lib/python3.13/site-packages/pyogrio/tests/fixtures/naturalearth_lowres/naturalearth_lowres.shp')
PILOT=json.loads((ROOT/'data/pilots/three_pilot_questions.json').read_text())
NAMES={c:n for q in PILOT['pilotQuestions'] for c,n in q['territoryLabels'].items()}
A3={'US':'USA','CA':'CAN','MX':'MEX','BR':'BRA','JP':'JPN','KR':'KOR','IN':'IND','SG':'SGP','GB':'GBR','FR':'FRA','DE':'DEU','GE':'GEO','CN':'CHN','AU':'AUS','NZ':'NZL','AE':'ARE','AF':'AFG','BH':'BHR','DZ':'DZA','EG':'EGY','IL':'ISR','IQ':'IRQ','IR':'IRN','JO':'JOR','KW':'KWT','QA':'QAT','SA':'SAU'}
FALLBACK_ISO_BY_NAME={'France':'FRA'}
PIN_LONLAT={'SG':[103.8198,1.3521],'BH':[50.5577,26.0667],'QA':[51.1839,25.3548]}
WIDTH,HEIGHT=900,452
# Fixed global map scale, no per-country drift.
transformer=Transformer.from_crs('EPSG:4326','EPSG:8857',always_xy=True)
x0,y0=transformer.transform(-180,-85)
x1,y1=transformer.transform(180,85)
# Full projected width and height - use fixed bounds with padding.
spanx=max(abs(x0),abs(x1))*2
spany=max(abs(y0),abs(y1))*2
scale=min((WIDTH-40)/spanx,(HEIGHT-40)/spany)
def project(lon,lat):
 x,y=transformer.transform(float(lon),float(lat));return [round(WIDTH/2+x*scale,2),round(HEIGHT/2-y*scale,2)]
def ringpath(ring):
 pts=[project(x,y) for x,y in ring.coords]
 if len(pts)<4:return ''
 return 'M'+'L'.join(f'{x:g},{y:g}' for x,y in pts)+'Z'
def geopath(g):
 polys=[g] if g.geom_type=='Polygon' else list(g.geoms) if g.geom_type=='MultiPolygon' else []
 out=[]
 for p in polys:
  out.append(ringpath(p.exterior))
  out.extend(ringpath(r) for r in p.interiors)
 return ''.join(out)

gdf=gpd.read_file(SRC)
geometry=[];eligible_set=set(A3)
seen={}
for _,row in gdf.iterrows():
 name=row['name']; iso=row['iso_a3']; iso=iso if iso!='-99' else FALLBACK_ISO_BY_NAME.get(name, 'NE-'+re.sub('[^A-Z0-9]+','-',name.upper()))
 if iso in seen:raise ValueError('Duplicate ISO3: '+iso)
 seen[iso]=name
 geom=row.geometry.simplify(.19,preserve_topology=True)
 if geom.is_empty:continue
 pos=geom.representative_point()
 geometry.append({'id':iso,'name':name,'path':geopath(geom),'point':project(pos.x,pos.y)})
geometry.sort(key=lambda f:f['id'])
roster={}
for code,iso in A3.items():
 if iso in seen:
  matched=next(x for x in geometry if x['id']==iso)
  roster[code]={'iso3':iso,'name':NAMES[code],'kind':'polygon','point':matched['point']}
 elif code in PIN_LONLAT:
  roster[code]={'iso3':iso,'name':NAMES[code],'kind':'point-fallback','point':project(*PIN_LONLAT[code]),'warning':'Approximate reference location only; no polygon or area selectable'}
 else:raise ValueError(f'Unmapped region {code} / {NAMES[code]} / {iso}')
issues=[]
for q in PILOT['pilotQuestions']:
 for c in q['eligibleTerritoryCodes']:
  if c not in roster: issues.append(f'{q["id"]}: {c} unmapped')
 assert set(q['answerTerritoryCodes']).issubset(set(q['eligibleTerritoryCodes']))
if issues:raise RuntimeError('; '.join(issues))
sha=hashlib.sha256(SRC.read_bytes()).hexdigest()
output={'format':'invisible-borders/stage9-geometry-preview/v1','status':'LOW_RESOLUTION_PREVIEW_NOT_50M','viewBox':[0,0,WIDTH,HEIGHT],'projection':'Equal Earth EPSG:8857','source':{'dataset':'Natural Earth lowres shapefile bundled in pyogrio test fixture','scale':'coarser than approved 1:50m','upstreamRelease':'unverified','sha256Shp':sha,'pathAtBuild':str(SRC),'productionBlocked':True},'features':geometry,'roster':roster,'pilots':[{'id':q['id'],'prompt':q['prompt'],'eligible':q['eligibleTerritoryCodes'],'answers':q['answerTerritoryCodes']} for q in PILOT['pilotQuestions']]}
OUT.write_text(json.dumps(output,ensure_ascii=False,separators=(',',':')))
print('source',sha,'features',len(geometry),'roster',len(roster),'points',[k for k,v in roster.items() if v['kind']!='polygon'],'json_bytes',OUT.stat().st_size)
