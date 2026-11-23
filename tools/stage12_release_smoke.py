"""Stage 12 release-like *offline prototype* smoke: keyboard, accessibility states, atlas and before/after.
This is NOT React compiled E2E or real origin storage testing.
"""
from pathlib import Path
import json
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'design/stage12/previews';OUT.mkdir(exist_ok=True,parents=True)
POLY=r'''<script>(function(){const memory={};Object.defineProperty(window,'localStorage',{configurable:true,value:{setItem(k,v){memory[k]=String(v)},getItem(k){return memory[k]??null},removeItem(k){delete memory[k]},clear(){for(const k of Object.keys(memory))delete memory[k]}}})})();</script>'''
stage11=(ROOT/'INVISIBLE_BORDERS_STAGE_11_OFFLINE_PLAYABLE.html').read_text()
stage12=(ROOT/'INVISIBLE_BORDERS_STAGE_12_OFFLINE_PLAYABLE.html').read_text()
result=[]
def check(v,label):
 result.append((bool(v),label)); print(('PASS' if v else 'FAIL'),label)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 # Visually compare actual original layout against revised artwork.
 for w in (360,1000):
  for stage,html in [('before',stage11),('after',stage12)]:
   pg=b.new_page(viewport={'width':w,'height':844})
   pg.set_content(html,wait_until='load');pg.wait_for_timeout(90)
   pg.locator('.hero-art-window').screenshot(path=str(OUT/f'{stage}_hero_{w}.png'))
   pg.close()
  before=Image.open(OUT/f'before_hero_{w}.png').convert('RGB')
  after=Image.open(OUT/f'after_hero_{w}.png').convert('RGB')
  target_width=max(before.width,after.width); target_h=max(before.height,after.height)
  canvas=Image.new('RGB',(2*target_width+24,target_h+42),'#F5E8CD');d=ImageDraw.Draw(canvas)
  canvas.paste(before,(0,42));canvas.paste(after,(target_width+24,42))
  d.text((8,11),'BEFORE / STAGE 11',fill='#20232A');d.text((target_width+32,11),'AFTER / STAGE 12',fill='#20232A')
  canvas.save(OUT/f'before_after_hero_{w}.png')
 # Gameplay and keyboard state
 page=b.new_page(viewport={'width':390,'height':844})
 page.set_content(stage12.replace('<head>','<head>'+POLY,1),wait_until='load')
 page.evaluate("location.hash='#/daily'");page.wait_for_timeout(100)
 btn=page.locator('#lock-map')
 info=btn.evaluate('(e)=>({color:getComputedStyle(e).color,bg:getComputedStyle(e).backgroundColor,opacity:getComputedStyle(e).opacity})')
 check(info['opacity']=='1' and info['color']=='rgb(255, 244, 224)','Disabled commitment text visible, no opacity fade')
 item=page.locator('.geo-roster-item[data-code="US"]')
 item.focus();page.keyboard.press('Space');page.wait_for_timeout(70)
 check(item.get_attribute('aria-pressed')=='true','Space selects focused country')
 page.keyboard.press('Space');page.wait_for_timeout(70)
 check(item.get_attribute('aria-pressed')=='false','Space deselects focused country')
 page.locator('.geo-roster-item[data-code="US"]').click();page.locator('#lock-map').click();page.wait_for_timeout(80)
 check(page.locator('.reveal-zone').is_visible(),'Result panel appears after Lock')
 page.locator('#next-round').click()
 for i in range(1,5):
  page.locator('.geo-roster-item').first.click()
  page.locator('#lock-map').click()
  page.locator('#next-round').click()
 check(page.locator('#pilot-summary').is_visible(),'All five rounds complete')
 page.evaluate("location.hash='#/atlas'");page.wait_for_timeout(100)
 check(page.locator('.stage11-atlas-entry').count()==1,'Collected Atlas contains saved plate')
 check(page.locator('.stage11-atlas-entry').first.evaluate("e=>getComputedStyle(e,'::before').height")!='auto','Atlas scene renders as physical print')
 page.locator('.stage11-atlas-entry').screenshot(path=str(OUT/'atlas_390.png'))
 page.close()
 # Browser High Contrast mode smoke (not a full screen-reader audit)
 hc=b.new_page(viewport={'width':390,'height':844},forced_colors='active')
 hc.set_content(stage12,wait_until='load');hc.evaluate("location.hash='#/daily'");hc.wait_for_timeout(100)
 check(hc.locator('.geo-roster-item').count()==16,'Forced colors: choices still in DOM')
 hc.locator('.geo-roster-item').first.click();check(hc.locator('.geo-roster-item').first.get_attribute('aria-pressed')=='true','Forced colors: selected state still exposed via ARIA')
 hc.close();b.close()
path=ROOT/'design/stage12/secondary_checks.json';path.write_text(json.dumps([{'pass':v,'name':n} for v,n in result],indent=2)+'\n')
print('RESULT',sum(v for v,n in result),'/',len(result))
if not all(v for v,n in result):raise SystemExit(1)
