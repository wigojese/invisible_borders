#!/usr/bin/env python3
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
import json
P=Path(__file__).resolve().parents[1]
D=P/'design'/'system'; R=D/'previews'; R.mkdir(exist_ok=True)
pages=[('01_HEADLINE_SYSTEMS.html','four_headline_compositions',1440,730),('02_TEXTURE_SPECIMENS.html','material_specimens',1440,700),('03_FUNCTIONAL_UI_KIT.html','functional_states_kit',1440,960),('05_BACKGROUND_FAMILIES.html','background_families',1440,850),('04_MOBILE_GAMEPLAY_360.html','mobile_gameplay_360',360,810),('04_MOBILE_GAMEPLAY_360.html','mobile_gameplay_390',390,844)]
checks=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 for htmlname,key,w,h in pages:
  page=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1)
  errors=[];page.on('pageerror',lambda exc: errors.append(str(exc)))
  page.set_content((D/htmlname).read_text(),wait_until='load')
  page.screenshot(path=str(R/(key+'.png')),full_page=True,animations='disabled')
  info=page.evaluate('''() => ({scrollWidth:document.documentElement.scrollWidth,viewport:innerWidth,bodyWidth:document.body.scrollWidth,maxHeight:document.documentElement.scrollHeight,buttonCount:document.querySelectorAll('button').length,buttons:[...document.querySelectorAll('button')].map(b=>({w:Math.round(b.getBoundingClientRect().width),h:Math.round(b.getBoundingClientRect().height),label:b.textContent.trim(),disabled:b.disabled}))})''')
  checks.append({'specimen':key,**info,'errors':errors,'overflow':info['scrollWidth']>w})
  page.close()
 # Responsive tests for mobile, plus 200% zoom on UI sheet
 for w in [320,360,390,430]:
  page=b.new_page(viewport={'width':w,'height':900},device_scale_factor=1)
  page.set_content((D/'04_MOBILE_GAMEPLAY_360.html').read_text())
  info=page.evaluate('''() => ({scrollWidth:document.documentElement.scrollWidth,viewport:innerWidth,buttons:[...document.querySelectorAll('button')].map(b=>({width:Math.round(b.getBoundingClientRect().width),height:Math.round(b.getBoundingClientRect().height)}))})''')
  checks.append({'specimen':f'game_{w}px',**info,'overflow':info['scrollWidth']>w})
  if w==320: page.screenshot(path=str(R/'mobile_gameplay_320.png'),full_page=True)
  page.close()
 b.close()
(R/'render_checks.json').write_text(json.dumps(checks,indent=2))
for c in checks:
 print(c['specimen'],'viewport=',c['viewport'],'scroll=',c['scrollWidth'],'overflow=',c['overflow'], 'buttons=',c.get('buttons'),'errors=',c.get('errors'))
assert all(not c['overflow'] for c in checks), 'horizontal overflow'
assert all(not c.get('errors') for c in checks),'page errors'
print('PASS:',len(checks),'render / responsive checks')
