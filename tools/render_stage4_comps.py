from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
import base64
p=Path(__file__).resolve().parents[1]/'design'/'explorations'
with sync_playwright() as pl:
    browser=pl.chromium.launch(executable_path='/usr/bin/chromium', headless=True, args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},device_scale_factor=1)
    for filename in sorted(p.glob('C[1-3]*.html')):
        html=filename.read_text(encoding='utf-8')
        for tex in (p/'assets').glob('*.png'):
            html=html.replace('assets/'+tex.name,'data:image/png;base64,'+base64.b64encode(tex.read_bytes()).decode())
        page.set_content(html,wait_until='load')
        page.screenshot(path=str(filename.with_suffix('.png')),animations='disabled')
        print('rendered',filename.name, 'scroll', page.evaluate('({sw:document.documentElement.scrollWidth,sh:document.documentElement.scrollHeight})'))
    browser.close()
# compose contact sheets
from PIL import Image
for variant in ('C1_Ink_Riot','C2_Printed_Instrument','C3_Night_Poster'):
    margin=26
    width=3*390+4*margin;height=844+2*margin+48
    sheet=Image.new('RGB',(width,height),'#EEE5D6')
    d=ImageDraw.Draw(sheet)
    for i,s in enumerate(('opening','gameplay','reveal')):
        source=Image.open(p/f'{variant}__{s}.png').convert('RGB')
        x=margin+i*(390+margin); sheet.paste(source,(x,margin+35))
        d.text((x,margin+9),f'{i+1:02d} / {s.upper()}',fill='#171A22')
    sheet.save(p/f'{variant}__triptych.png',optimize=True)
    print('saved sheet',variant)
