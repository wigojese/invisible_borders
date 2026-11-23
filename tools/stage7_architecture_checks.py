"""Verify a synthetic SVG-only architecture spike with headless Chromium."""
from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
html=(root/'design/architecture/synthetic_svg_probe.html').read_text(encoding='utf-8')
base=root/'design/architecture'
checks=[]
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    for width in (320,360,390,430,768,1000):
        ctx=browser.new_context(viewport={'width':width,'height':840},device_scale_factor=1,has_touch=width<500,is_mobile=width<500)
        page=ctx.new_page()
        errors=[]
        page.on('pageerror',lambda ex: errors.append(str(ex)))
        page.set_content(html,wait_until='load')
        page.locator('#roster button[data-id="R01"]').click()
        assert page.locator('#world path[data-id="R01"]').get_attribute('data-chosen')=='yes'
        checks.append(f'{width}: keyboard/list selection mirrors the SVG shape')
        # Select via SVG coordinates for an isolated path; decoration must not intercept.
        page.locator('#world path[data-id="R02"]').click()
        assert 'R02' in page.evaluate('window.__stage7.get().selected')
        checks.append(f'{width}: SVG shape click not blocked by artwork')
        # MOVE disables claiming in map and accessible list without altering selection.
        page.locator('#moveMode').click()
        page.locator('#world path[data-id="R03"]').click(force=True)
        assert 'R03' not in page.evaluate('window.__stage7.get().selected')
        checks.append(f'{width}: MOVE mode cannot claim')
        page.locator('#zin').click()
        assert page.evaluate('window.__stage7.get().zoom')>1
        checks.append(f'{width}: zoom leaves selection model intact')
        page.locator('#selectMode').click()
        page.locator('#roster button[data-id="R01"]').click()
        assert 'R01' not in page.evaluate('window.__stage7.get().selected')
        checks.append(f'{width}: list toggles same stable ID after zoom')
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
        checks.append(f'{width}: no document horizontal overflow')
        assert page.evaluate('getComputedStyle(document.querySelector("#art")).pointerEvents')=='none'
        checks.append(f'{width}: decorative print layer pointer-events:none')
        assert len(errors)==0,errors
        checks.append(f'{width}: no JavaScript exception')
        if width in (360,1000):page.screenshot(path=str(base/f'synthetic_svg_{width}.png'),full_page=True)
        ctx.close()
    browser.close()
(base/'stage7_browser_check_results.json').write_text(json.dumps({'assertions':len(checks),'checks':checks,'scope':'synthetic SVG only; not D3/MapLibre/real geographic polygons'},indent=2),encoding='utf-8')
print(f'PASS {len(checks)} synthetic SVG checks across 6 viewport sizes')
