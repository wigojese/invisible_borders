from pathlib import Path
import json
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
preview=(ROOT/'INVISIBLE_BORDERS_STAGE_9_OFFLINE_MAP_PREVIEW.html').read_text()
output=ROOT/'design/stage9/previews'
output.mkdir(exist_ok=True,parents=True)
results=[]
def check(ok,txt):
 results.append({'check':txt,'passed':bool(ok)})
 if not ok:print('FAIL',txt)
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width in (320,360,390,430,768,1000,1440):
  page=browser.new_page(viewport={'width':width,'height':844},device_scale_factor=1)
  errors=[];page.on('pageerror',lambda err:errors.append(str(err)))
  page.set_content(preview,wait_until='load');page.evaluate("location.hash='#/daily'");page.wait_for_timeout(350)
  check(page.locator('#question').is_visible(),f'{width} question visible')
  check(page.locator('#world-paths path').count()==177,f'{width} 177 SVG world paths')
  check(page.locator('.geo-country--eligible').count()==15,f'{width} 15 eligible polygons (one point fallback)')
  check(page.locator('#pin-group .geo-pin').count()==1,f'{width} Singapore fallback pin')
  check(page.locator('.geo-roster-item').count()==16,f'{width} 16 list candidates')
  check(page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),f'{width} no horizontal scroll overflow')
  check(not errors,f'{width} zero JS errors: {errors[:2]}')
  try:
   page.locator('.geo-roster-item[data-code="US"]').click();check('US' in page.evaluate('window.__stage9.getState().claims'),f'{width} roster selects US')
   page.locator('.geo-country--eligible[data-code="CA"]').click(force=True);check('CA' in page.evaluate('window.__stage9.getState().claims'),f'{width} map selects CA')
   page.locator('#undo').click();check('CA' not in page.evaluate('window.__stage9.getState().claims'),f'{width} undo last claim')
   page.locator('.geo-roster-item[data-code="SG"]').click();check('SG' in page.evaluate('window.__stage9.getState().claims'),f'{width} fallback roster selects SG')
   page.locator('#move-mode').click();check(page.locator('#move-mode').get_attribute('aria-pressed')=='true',f'{width} move mode toggle')
   before=page.evaluate('window.__stage9.getState().claims.length');page.locator('.geo-country--eligible[data-code="CA"]').click(force=True);check(page.evaluate('window.__stage9.getState().claims.length')==before,f'{width} move disables click-selection')
   page.locator('#zoom-in').click();check(page.evaluate('window.__stage9.getState().windowBox.width')<900,f'{width} zoom in')
   page.locator('#zoom-reset').click();check(page.evaluate('window.__stage9.getState().windowBox.width')==900,f'{width} reset zoom')
   page.locator('[data-round="1"]').click();check(page.locator('#question').inner_text().lower().find('saturday')>=0,f'{width} round changes')
   check(page.evaluate('window.__stage9.getState().claims.length')==0,f'{width} round clears selected places')
   page.locator('#select-mode').click()
   page.locator('#roster .geo-roster-item').first.focus();page.keyboard.press('Enter');check(page.evaluate('window.__stage9.getState().claims.length')==1,f'{width} keyboard select roster')
  except Exception as e: check(False,f'{width} interaction exception {str(e)[:100]}')
  if width in (320,390,1000):
   page.locator('[data-round="0"]').click();page.screenshot(path=str(output/f'stage9_map_{width}.png'),full_page=True)
  page.close()
 browser.close()
report={'count':len(results),'passed':sum(r['passed'] for r in results),'failed':[r for r in results if not r['passed']],'checks':results}
(output/'stage9_browser_checks.json').write_text(json.dumps(report,indent=2))
print('SUMMARY',report['passed'],'/',report['count'])
