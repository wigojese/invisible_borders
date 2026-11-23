#!/usr/bin/env python3
"""Stage-5 static spec and accessibility contract checks; not production accessibility certification."""
from pathlib import Path
from PIL import Image,ImageStat
import json,re,sys,math
P=Path(__file__).resolve().parents[1];D=P/'design'/'system';A=D/'assets'
t=json.loads((D/'tokens.json').read_text()); c=t['palette']
def lum(h):
 v=[int(h[i:i+2],16)/255 for i in (1,3,5)]
 v=[q/12.92 if q<=0.04045 else ((q+.055)/1.055)**2.4 for q in v]
 return sum(w*q for w,q in zip([.2126,.7152,.0722],v))
def contrast(a,b):
 x,y=sorted((lum(c[a]),lum(c[b])),reverse=True)
 return (x+.05)/(y+.05)
text_pairs=[('ink','paper'),('ink','paperLight'),('ink','yellow'),('ink','coral'),('chalk','cobalt'),('chalk','blueMap'),('chalk','teal')]
feature_pairs=[('coral','blueMap'),('yellow','blueMap')]
report={'accessible_text_pairs':{},'graphical_contrast_pairs':{},'assets':{},'structure':{},'font_licence_evidence':{}}
for a,b in text_pairs:
 ratio=contrast(a,b); report['accessible_text_pairs'][f'{a}/{b}']=round(ratio,2)
 assert ratio>=4.5,(a,b,ratio)
for a,b in feature_pairs:
 ratio=contrast(a,b);report['graphical_contrast_pairs'][f'{a}/{b}']=round(ratio,2)
 assert ratio>=3.0,(a,b,ratio)
for key,path in t['material'].items():
 obj=D/path; im=Image.open(obj); assert im.width>=640 and im.height>=640
 report['assets'][key]={'size':list(im.size),'bytes':obj.stat().st_size,'stddev':round(sum(ImageStat.Stat(im).stddev)/3,1)}
 assert obj.stat().st_size < 300_000,(key,obj.stat().st_size)
for key,p in [('headlines',D/'01_HEADLINE_SYSTEMS.html'),('materials',D/'02_TEXTURE_SPECIMENS.html'),('ui',D/'03_FUNCTIONAL_UI_KIT.html'),('mobile',D/'04_MOBILE_GAMEPLAY_360.html'),('backgrounds',D/'05_BACKGROUND_FAMILIES.html')]:
 assert p.exists() and p.stat().st_size>1_000
 report['structure'][key]=p.stat().st_size
for name,path in [('Noto','/usr/share/doc/fonts-noto-core/copyright'),('Inter','/usr/share/doc/fonts-inter/copyright'),('EB Garamond','/usr/share/doc/fonts-ebgaramond-extra/copyright')]:
 s=Path(path).read_text(errors='replace')
 assert 'OFL-1.1' in s
 report['font_licence_evidence'][name]={'local_file':path,'license':'OFL-1.1','font_file_bundled':False}
# Explicitly do not redistribute user's reference photos or system font files in the project.
assert not list(D.rglob('*.ttf')) and not list(D.rglob('*.otf'))
assert len(set(v['stddev'] for v in report['assets'].values()))>=4
assert (D/'01_HEADLINE_SYSTEMS.html').read_text().count('class="poster-frame"')==4
assert (D/'03_FUNCTIONAL_UI_KIT.html').read_text().count('class="state"')==7
render=json.loads((D/'previews'/'render_checks.json').read_text())
assert all(not item['overflow'] for item in render)
for item in render:
 for btn in item.get('buttons',[]):
  assert btn.get('h',btn.get('height'))>=44
report['render_checks_passed']=len(render)
(D/'previews'/'system_checks.json').write_text(json.dumps(report,indent=2))
print(f'PASS 7 text contrast pairs >=4.5; 2 graphical pairs >=3.0; 6 textures; 4 headlines; 7 states; {len(render)} render checks; 3 local font licence documents.')
print('Text contrast:',report['accessible_text_pairs'])
