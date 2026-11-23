"""Stage 12 standalone preview visual/regression smoke. Not a compiled React build."""
import json,time
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
HTML=(ROOT/'INVISIBLE_BORDERS_STAGE_12_OFFLINE_PLAYABLE.html').read_text()
OUT=ROOT/'design/stage12/previews';OUT.mkdir(parents=True,exist_ok=True)
checks=[]
def ok(v,label):
 checks.append({'pass':bool(v),'label':label});print('PASS' if v else 'FAIL',label)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 for w in (320,360,390,430,854,1000,1440):
  page=b.new_page(viewport={'width':w,'height':844});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  t=time.perf_counter();page.set_content(HTML,wait_until='domcontentloaded');page.wait_for_timeout(90)
  ok(page.locator('.stage12-world-art').count()==1 and page.locator('.stage12-world-art').is_visible(),f'{w}px: authored city scene appears')
  ok(page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),f'{w}px: home no horizontal overflow')
  if w in (360,1000):page.locator('.hero-art-window').screenshot(path=str(OUT/f'hero_{w}.png'))
  page.evaluate("location.hash='#/daily'");page.wait_for_timeout(130)
  ok(page.locator('.geo-roster-item').count()==16,f'{w}px: roster remains complete')
  ok(page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),f'{w}px: Daily no horizontal overflow')
  ok(page.locator('.stage12-moodstrip').is_visible(),f'{w}px: illustrated category band')
  color=page.locator('.geo-roster-item').first.evaluate('(e)=>getComputedStyle(e).color')
  ok(color=='rgb(32, 35, 42)',f'{w}px: country names explicitly dark')
  if w in (360,1000):
   page.locator('.geo-instrument').screenshot(path=str(OUT/f'daily_{w}.png'))
   page.locator('.geo-roster-panel').screenshot(path=str(OUT/f'roster_{w}.png'))
  page.locator('.geo-roster-item[data-code="US"]').click()
  ok(page.locator('.geo-roster-item[data-code="US"]').get_attribute('aria-pressed')=='true',f'{w}px: map/list selection remains interactive')
  page.locator('#lock-map').click();page.wait_for_timeout(120)
  ok(page.locator('#reveal-zone').is_visible(),f'{w}px: source result reveals')
  ok(page.locator('.geolab').get_attribute('data-phase')=='revealed',f'{w}px: reveal scene state synced')
  if w in (360,1000):page.locator('.geo-roster-panel').screenshot(path=str(OUT/f'reveal_{w}.png'))
  ok(len(errors)==0,f'{w}px: no JS exceptions')
  page.close()
 # state-specific category change and reduced motion
 p2=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce')
 p2.set_content(HTML);p2.evaluate("location.hash='#/daily'");p2.wait_for_timeout(60)
 p2.locator('#skip-round').click();p2.locator('#next-round').click();p2.locator('#skip-round').click();p2.locator('#next-round').click();p2.wait_for_timeout(60)
 ok(p2.locator('.geolab').get_attribute('data-scene')=='weekend','Round 3 changes illustration family to night scene')
 p2.locator('#skip-round').click();p2.wait_for_timeout(70)
 anim=p2.locator('.reveal-zone').evaluate("e=>getComputedStyle(e,'::before').animationName")
 ok(anim=='none','Reduced motion disables stamp animation')
 p2.close()
 b.close()
path=ROOT/'design/stage12/browser_check_results.json';path.write_text(json.dumps(checks,indent=2)+'\n')
print('RESULT',sum(c['pass'] for c in checks),'/',len(checks))
if not all(c['pass'] for c in checks):raise SystemExit(1)
