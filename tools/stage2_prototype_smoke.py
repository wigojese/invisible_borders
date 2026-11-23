#!/usr/bin/env python3
"""Offline browser smoke test of the THROWAWAY Stage 2 mechanic comparison.
Runs with page.set_content because this controlled browser blocks file:// and localhost navigation.
No production functionality or real geography is tested.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parents[1]
html=(p/'design/prototypes/stage2_mechanics_comparison.html').read_text()
with sync_playwright() as pl:
    b=pl.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'])
    for width in [320,430,1000]:
        page=b.new_page(viewport={'width':width,'height':850},device_scale_factor=1)
        errors=[]
        page.on('pageerror', lambda exc: errors.append(str(exc)))
        page.set_content(html,wait_until='domcontentloaded',timeout=10000)
        assert page.locator('#count').inner_text()=='0 CLAIMED'
        if width==430:
            page.locator('button.marker').filter(has_text='A').click()
            assert page.locator('#count').inner_text()=='1 CLAIMED'
            page.locator('#undo').click()
            assert page.locator('#count').inner_text()=='0 CLAIMED'
            for k in 'ADGIM':page.locator('#chips button',has_text=k).click()
            assert page.locator('#count').inner_text()=='5 CLAIMED'
            page.locator('#lock').click()
            assert '1000 / 1000' in page.locator('#readout').inner_text()
            page.screenshot(path=str(p/'design/previews/stage2_mobile_result_430.png'),full_page=True)
            page.locator('#tabA').click()
            for btn in page.locator('#chips button').all():btn.click()
            page.locator('#lock').click()
            assert '0 / 1000' in page.locator('#readout').inner_text()
            page.locator('#tabA').click()
            page.locator('#skip').click()
            assert '0 / 1000' in page.locator('#readout').inner_text()
            page.locator('#tabB').click()
            assert page.locator('#radius').count()==1
            page.locator('#radius').fill('45')
            assert page.locator('#count').inner_text().endswith(' CLAIMED')
            page.locator('#tabC').click()
            assert page.locator('#wager').count()==1
            page.locator('#wager').select_option(label='ALL-IN')
            assert page.locator('#count').inner_text()=='0 CLAIMED'
            page.locator('#tabA').click()
            page.locator('button.marker').first.click()
            page.screenshot(path=str(p/'design/previews/stage2_mobile_430.png'),full_page=True)
        if width==1000:
            page.screenshot(path=str(p/'design/previews/stage2_desktop_1000.png'),full_page=True)
        # No horizontal overflow should exist in prototype at test widths.
        overflow=page.evaluate('document.documentElement.scrollWidth > window.innerWidth + 1')
        assert not overflow,f'horizontal overflow at {width}px'
        assert not errors,errors
        print(f'PASS: prototype {width}px, no JS errors or horizontal overflow')
        page.close()
    b.close()
