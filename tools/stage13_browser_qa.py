"""Stage 13 browser QA against the self-contained Stage 12 review prototype.
NOT a compiled React/Vite E2E or physical assistive technology test.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json, time
ROOT=Path(__file__).resolve().parents[1]
HTML=(ROOT/'INVISIBLE_BORDERS_STAGE_12_OFFLINE_PLAYABLE.html').read_text()
DEST=ROOT/'design/stage13'
(DEST/'previews').mkdir(parents=True,exist_ok=True)
(DEST/'logs').mkdir(parents=True,exist_ok=True)
STORAGE='''<script>(function(){let v={};Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem(k){return v[k]??null},setItem(k,x){v[k]=String(x)},removeItem(k){delete v[k]},clear(){v={}}}})})();</script>'''
results=[]
def ck(value,name):
    results.append({'check':name,'pass':bool(value)})
    if not value: print('FAIL',name)

def setup(b, width=390, **kwargs):
    page=b.new_page(viewport={'width':width,'height':844},**kwargs)
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content(HTML.replace('<head>','<head>'+STORAGE,1),wait_until='load')
    page.wait_for_timeout(100)
    return page,errors

with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width in [320,360,390,430,854,1000,1440]:
    page,errors=setup(b,width)
    ck(page.locator('h1').count()>0,f'{width}px home has heading')
    ck(page.evaluate('document.documentElement.scrollWidth <= window.innerWidth + 1'),f'{width}px home no horizontal overflow')
    page.evaluate("location.hash='#/daily'");page.wait_for_timeout(80)
    ck(page.locator('.geo-roster-item').count()==16,f'{width}px round1 has 16 candidate buttons')
    ck(page.evaluate('document.documentElement.scrollWidth <= window.innerWidth + 1'),f'{width}px Daily no horizontal overflow')
    ck(page.locator('#lock-map').is_disabled(),f'{width}px empty Lock disabled')
    ck(page.locator('.geo-roster-item').first.evaluate("e=>getComputedStyle(e).color")=='rgb(32, 35, 42)',f'{width}px country names dark')
    ck(page.locator('#undo').is_disabled(),f'{width}px Undo initially disabled')
    ck(page.locator('#clear').is_disabled(),f'{width}px Clear initially disabled')
    ck(page.locator('.geo-roster-item').first.get_attribute('aria-pressed')=='false',f'{width}px unselected buttons expose state')
    if width==360:
     page.evaluate("location.hash='#/home'");page.wait_for_timeout(50);page.locator('.hero-art-window').screenshot(path=str(DEST/'previews/home_art_360.png'))
     page.evaluate("location.hash='#/daily'");page.wait_for_timeout(90)
     page.locator('.geo-roster-panel').screenshot(path=str(DEST/'previews/roster_360.png'))
    ck(not errors,f'{width}px no uncaught browser exceptions')
    page.close()

 # Controlled complete run: 1000 perfect, skipped, zero all, partial, skipped.
 page,errors=setup(b,390)
 page.evaluate("location.hash='#/daily'");page.wait_for_timeout(80)
 q=page.evaluate('window.__stage11.geo.pilots[0]')
 for code in q['answers']:
  page.locator(f'.geo-roster-item[data-code="{code}"]').click()
 ck(page.locator('#claimed-count').inner_text()=='8','Perfect round contains eight claims')
 page.locator('#lock-map').click();page.wait_for_timeout(80)
 ck(page.locator('#result-points').inner_text()=='1000','Perfect round scores exactly 1000')
 ck(page.locator('.geo-roster-item.result-hit').count()==8,'Eight hit markers after perfect round')
 ck(page.locator('#undo').is_hidden(),'Undo hidden after lock')
 ck(page.locator('#next-round').is_visible(),'Next only after committed result')
 page.locator('.geo-roster-panel').screenshot(path=str(DEST/'previews/reveal_390.png'))
 page.locator('#next-round').click()
 page.locator('#skip-round').click()
 ck(page.locator('#result-points').inner_text()=='0','Skip scores zero')
 ck('SKIPPED' in page.locator('#result-mode').inner_text(),'Skip labelled clearly')
 page.locator('#next-round').click()
 for code in page.evaluate('window.__stage11.geo.pilots[2].eligible'):
  page.locator(f'.geo-roster-item[data-code="{code}"]').click()
 page.locator('#lock-map').click()
 ck(page.locator('#result-points').inner_text()=='0','Claiming every country scores zero')
 ck(page.locator('.geo-roster-item.result-extra').count()==8,'Claim-all shows eight extras')
 page.locator('#next-round').click()
 code=page.evaluate('window.__stage11.geo.pilots[3].answers[0]')
 item=page.locator(f'.geo-roster-item[data-code="{code}"]')
 item.focus();page.keyboard.press('Space');page.wait_for_timeout(60)
 ck(page.locator(f'.geo-roster-item[data-code="{code}"]').get_attribute('aria-pressed')=='true','Keyboard Space claims eligible country')
 page.keyboard.press('Space');page.wait_for_timeout(60)
 ck(page.locator(f'.geo-roster-item[data-code="{code}"]').get_attribute('aria-pressed')=='false','Keyboard Space twice returns to unselected')
 page.locator(f'.geo-roster-item[data-code="{code}"]').click();page.locator('#lock-map').click()
 ck(page.locator('.geo-roster-item.result-missed').count()==7,'One-hit round shows seven misses')
 ck(page.locator('#result-points').inner_text()=='0','Small single hit may legitimately score zero under approved baseline rule')
 page.locator('#next-round').click()
 page.locator('#skip-round').click();page.locator('#next-round').click()
 ck(page.locator('#pilot-summary').is_visible(),'Complete five-round summary visible')
 ck(page.locator('#pilot-total').inner_text()=='1000','Summary totals locked scores, 1000 example')
 page.evaluate("location.hash='#/atlas'");page.wait_for_timeout(70)
 ck(page.locator('.stage11-atlas-entry').count()==1,'Completed test creates one atlas entry')
 ck('1000' in page.locator('.stage11-atlas-entry').first.inner_text(),'Atlas retains score')
 page.locator('.stage11-atlas-entry').screenshot(path=str(DEST/'previews/atlas_390.png'))
 page.evaluate("location.hash='#/daily'");page.wait_for_timeout(60)
 page.locator('#reset-pilot').click();page.wait_for_timeout(50)
 ck(page.evaluate('window.__stage11.getState().practice') is True,'Replay clearly enters unsaved practice')
 page.evaluate("location.hash='#/atlas'");page.wait_for_timeout(60)
 ck(page.locator('.stage11-atlas-entry').count()==1,'Unsaved replay does not erase atlas')
 ck(not errors,'Full five-round run generated no exceptions')
 page.close()

 # Screen-reader relevant DOM checks, reduced motion, forced-color contrast state.
 for label,opts in [('reduced',{'reduced_motion':'reduce'}),('forced',{'forced_colors':'active'})]:
  page,err=setup(b,390,**opts)
  page.evaluate("location.hash='#/daily'");page.wait_for_timeout(60)
  ck(page.locator('.geo-roster').get_attribute('aria-label') is not None,f'{label}: roster has accessible label')
  ck(page.locator('.geo-roster-item').first.get_attribute('aria-pressed')=='false',f'{label}: toggle state accessible')
  page.locator('.geo-roster-item').first.click();page.locator('#lock-map').click();page.wait_for_timeout(100)
  ck(page.locator('#reveal-zone').get_attribute('aria-live') is not None,f'{label}: result announces state via ARIA')
  if label=='reduced':
   animation=page.locator('.reveal-zone').evaluate("e=>getComputedStyle(e,'::before').animationName")
   ck(animation=='none','prefers-reduced-motion disables reveal stamp')
  ck(not err,f'{label}: no exceptions')
  page.close()
 b.close()

(DEST/'browser_qa_results.json').write_text(json.dumps({'test_kind':'standalone browser and synthetic storage; not compiled build', 'passed':sum(x['pass'] for x in results),'total':len(results),'results':results},indent=2)+'\n')
print('BROWSER_QA',sum(x['pass'] for x in results),'/',len(results))
if not all(x['pass'] for x in results):raise SystemExit(1)
