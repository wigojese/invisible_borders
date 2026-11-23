"""Generate illustrative screenshot of a deliberate practice run, no altered game results."""
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
ns={'__file__':str(ROOT/'tools/stage11_browser_checks.py')};exec((ROOT/'tools/stage11_browser_checks.py').read_text().split('results=[]')[0],ns)
HTML=ns['HTML'];OUT=ROOT/'design/stage11/previews';OUT.mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=browser.new_page(viewport={'width':390,'height':844})
 page.set_content(HTML);page.evaluate("location.hash='#/daily'");page.wait_for_timeout(100)
 for i in range(5):
  r=page.evaluate('(i)=>window.__stage11.geo.pilots[i]',i)
  if i==4:
   page.screenshot(path=str(OUT/'stage11_round5_example_390.png'),full_page=True)
   page.locator('#skip-round').click()
  else:
   chosen=r['answers'][:8 if i in (0,2) else 7 if i==1 else 4]
   for c in chosen:page.locator('.geo-roster-item[data-code="'+c+'"]').click()
   page.locator('#lock-map').click()
  page.locator('#next-round').click()
 page.wait_for_timeout(60)
 page.screenshot(path=str(OUT/'stage11_summary_example_390.png'),full_page=True)
 print('Illustrative total score:',page.evaluate('window.__stage11.getState().scores'))
 page.evaluate("location.hash='#/atlas'");page.wait_for_timeout(80)
 page.screenshot(path=str(OUT/'stage11_atlas_example_390.png'),full_page=True)
 browser.close()
