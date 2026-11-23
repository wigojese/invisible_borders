"""Browser evidence for standalone Stage 8 review build (not Vite production)."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json
import re
import base64
root=Path(__file__).resolve().parents[1]
preview=root/'stage8_preview'
html=(preview/'index.html').read_text()
css=(preview/'styles/tokens.css').read_text()+'\n'+(preview/'styles/main.css').read_text().replace("@import './tokens.css';",'')
def to_data(match):
  name=match.group(1)
  img=(preview/'art'/name).read_bytes()
  return 'url("data:image/webp;base64,'+base64.b64encode(img).decode()+'")'
css=re.sub(r"url\(['\"]?\.\./art/([\w.]+)['\"]?\)",to_data,css)
html=html.replace('<link rel="stylesheet" href="styles/main.css">','<style>'+css+'</style>')
out=root/'design/stage8/previews'
out.mkdir(parents=True,exist_ok=True)
checks=[]; errors=[]
def verify(name, condition):
    checks.append({'test':name,'passed':bool(condition)})
    if not condition: print('FAILED',name)
with sync_playwright() as p:
  browser=p.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox'])
  for w in [320,360,390,430,768,1000,1440]:
    page=browser.new_page(viewport={'width':w,'height':844 if w<800 else 900},device_scale_factor=1)
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.set_content(html, wait_until='load')
    page.screenshot(path=str(out/f'home_{w}.png'),full_page=True)
    verify(f'{w}px no horizontal document overflow',page.evaluate('document.documentElement.scrollWidth <= window.innerWidth+1'))
    verify(f'{w}px opening heading visible',page.locator('#headline').is_visible())
    verify(f'{w}px decorative artwork labelled',page.locator('[aria-label="Decorative imaginary world map printed over a cobalt sea"]').first.is_visible())
    verify(f'{w}px visually distinct CTA',page.locator('a.play-button').is_visible())
    verify(f'{w}px CTA minimum touch height',page.locator('a.play-button').evaluate('(e)=>e.getBoundingClientRect().height>=48'))
    page.get_by_role('link',name='OPEN THE ATLAS').click()
    page.wait_for_function("document.querySelector('[data-screen=\"daily\"]').hidden === false")
    verify(f'{w}px navigation goes to mock Daily',page.locator('[data-screen="daily"]').is_visible())
    verify(f'{w}px Daily explicitly mock',page.get_by_text('MOCK CONTENT').is_visible())
    verify(f'{w}px Daily acknowledges no geometry',page.get_by_text('ARTWORK ONLY / NOT GEOGRAPHIC DATA').is_visible())
    if w in (360,390,1000): page.screenshot(path=str(out/f'daily_{w}.png'),full_page=True)
    page.locator('.main-nav a[data-view="atlas"]').click()
    page.wait_for_function("document.querySelector('[data-screen=\"atlas\"]').hidden === false")
    verify(f'{w}px atlas empty state',page.locator('[data-screen="atlas"]').is_visible())
    if w==390:page.screenshot(path=str(out/'atlas_390.png'),full_page=True)
    page.locator('.main-nav a[data-view="about"]').click()
    page.wait_for_function("document.querySelector('[data-screen=\"about\"]').hidden === false")
    verify(f'{w}px field guide screen',page.locator('[data-screen="about"]').is_visible())
    page.get_by_role('button',name='Preview error state').click()
    verify(f'{w}px error fallback appears',page.locator('[data-screen="error"]').is_visible())
    page.get_by_role('button',name='RETURN TO THE ATLAS').click()
    verify(f'{w}px fallback recovers home',page.locator('[data-screen="home"]').is_visible())
    if w==390:page.screenshot(path=str(out/'error_390.png'),full_page=True)
    verify(f'{w}px no page errors',len(errors)==0)
    page.close()
  browser.close()
result={'preview':'standalone HTML shell derived from C1 design; not React/Vite build','checks':len(checks),'passed':sum(x['passed'] for x in checks),'failed':[x['test'] for x in checks if not x['passed']],'page_errors':errors}
(out/'browser_checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
