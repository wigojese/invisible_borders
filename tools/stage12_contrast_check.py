"""Regression check for the reported white-on-cream roster/control issue.
Standalone preview uses chromium + injected CSS; React uses the same geoLab.css.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json
ROOT=Path(__file__).resolve().parents[1]
HTML=ROOT/'INVISIBLE_BORDERS_STAGE_11_OFFLINE_PLAYABLE.html'
CSS=(ROOT/'src/geography/geoLab.css').read_text()
html=HTML.read_text().replace('</head>','<style>'+CSS+'</style></head>',1)
checks=[]
def luminance(rgb):
 def cv(c):
  c=c/255
  return c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4
 return sum(a*b for a,b in zip((.2126,.7152,.0722),map(cv,rgb)))
def ratio(a,b):
 la,lb=luminance(a),luminance(b)
 return (max(la,lb)+.05)/(min(la,lb)+.05)
def rgb(s):
 import re
 return list(map(int,re.findall(r'\d+',s)[:3]))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 for width in (320,390,430,854):
  pg=b.new_page(viewport={'width':width,'height':860},device_scale_factor=1)
  pg.set_content(html,wait_until='domcontentloaded')
  pg.evaluate("location.hash='#/daily'")
  pg.wait_for_timeout(90)
  for selector in ('.geo-roster-item','.geo-roster-item > span:last-child','.geo-actions button'):
   e=pg.locator(selector).first
   props=e.evaluate('el=>{let c=getComputedStyle(el),p=getComputedStyle(el.parentElement);return {color:c.color,bg:c.backgroundColor,parentBg:p.backgroundColor,opacity:c.opacity}}')
   bg=props['bg'] if props['bg']!='rgba(0, 0, 0, 0)' else props['parentBg']
   assert bg!='rgba(0, 0, 0, 0)',(width,selector,props)
   contrast=ratio(rgb(props['color']),rgb(bg))
   checks.append({'width':width,'target':selector,'contrast':round(contrast,2),'pass':contrast>=4.5})
   assert contrast>=4.5,(width,selector,props,contrast)
  assert pg.locator('.geo-roster-item').count()==16
  assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth + 1')
  pg.close()
 b.close()
path=ROOT/'design/stage12';path.mkdir(exist_ok=True,parents=True)
(path/'contrast_results.json').write_text(json.dumps(checks,indent=2)+'\n')
print('All',len(checks),'contrasts passed. Minimum',min(c['contrast'] for c in checks))
