#!/usr/bin/env python3
"""Stage 5: deterministic original procedural material textures and static visual-system specimen pages.
No third-party artwork or redistributable font files are bundled.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, random, json, base64, textwrap, html
from io import BytesIO
P=Path(__file__).resolve().parents[1]
D=P/'design'/'system'; A=D/'assets'; A.mkdir(parents=True,exist_ok=True)
rng=np.random.default_rng(20261123); random.seed(20261123)
W=H=640

def film(base,small=14,large=16,mode='paper'):
    a=np.full((H,W,3),base,dtype=np.float32)
    n=rng.normal(0,small,(H,W,1)); a+=n
    low=Image.fromarray(rng.integers(0,256,(28,28),dtype=np.uint8)).resize((W,H),Image.Resampling.BICUBIC).filter(ImageFilter.GaussianBlur(20))
    n2=(np.asarray(low,dtype=np.float32)-128)[:,:,None]/48*large
    a+=n2
    if mode=='gouache':
        # Liquid pigment settling and opaque paint clouds, built from low frequency variation.
        layer=Image.fromarray(rng.integers(0,256,(60,60),dtype=np.uint8)).resize((W,H),Image.Resampling.BICUBIC).filter(ImageFilter.GaussianBlur(5))
        a+=((np.asarray(layer,dtype=np.float32)-128)/40*30)[:,:,None]
    return Image.fromarray(np.uint8(np.clip(a,0,255)),'RGB')

paper=film((245,229,198),small=7,large=16)
d=ImageDraw.Draw(paper,'RGBA')
for _ in range(4300):
    x=random.randrange(W); y=random.randrange(H)
    l=random.randrange(2,18)
    d.line((x,y,x+l*.55,y-l*.3),fill=(83,58,42,random.randrange(8,40)),width=1)
for _ in range(90):
    x=random.randrange(W);y=random.randrange(H);r=random.randrange(8,45)
    d.ellipse((x-r,y-r,x+r,y+r),outline=(115,75,47,random.randrange(2,12)),width=1)
paper.save(A/'paper_fibre.webp',quality=90)

ink=film((226,72,47),small=9,large=11,mode='paper')
d=ImageDraw.Draw(ink,'RGBA')
for _ in range(5600):
    x=random.randrange(W);y=random.randrange(H)
    r=random.choices([1,2,3,4],[10,8,3,1])[0]
    d.ellipse((x,y,x+r,y+r),fill=random.choice([(249,215,148,35),(71,37,33,20),(247,212,161,48)]))
for _ in range(45):
    x=random.randrange(W);y=random.randrange(H);l=random.randrange(15,85)
    d.line((x,y,x+l,y-2),fill=(246,182,130,random.randrange(12,60)),width=1)
ink.save(A/'coral_ink.webp',quality=90)

gouache=film((23,48,131),small=7,large=10,mode='paper')
d=ImageDraw.Draw(gouache,'RGBA')
for _ in range(400):
    x=random.randrange(W);y=random.randrange(H);ww=random.randrange(15,95)
    d.line((x,y,x+ww,y-ww*.12),fill=random.choice([(80,112,168,33),(10,23,60,38),(128,142,165,18)]),width=random.randrange(1,6))
for _ in range(900):
    x=random.randrange(W);y=random.randrange(H)
    d.point((x,y),fill=(249,221,168,random.randrange(25,90)))
gouache.save(A/'cobalt_gouache.webp',quality=90)

halftone=film((240,192,56),small=6,large=11)
d=ImageDraw.Draw(halftone,'RGBA')
for y in range(5,H,13):
    for x in range(5,W,13):
        offset=5 if (y//13)%2 else 0
        xx=x+offset; yy=y
        r=2.9 + 1.3*np.sin(xx/35)*np.sin(yy/42)+random.uniform(-.4,.4)
        d.ellipse((xx-r,yy-r,xx+r,yy+r),fill=(26,43,99,random.randrange(85,145)))
halftone.save(A/'yellow_halftone.webp',quality=92)

pencil=film((241,230,203),small=6,large=8)
d=ImageDraw.Draw(pencil,'RGBA')
for y in range(-250,900,9):
    for shift in [0,2]:
        d.line((-10,y+shift,650,y-340+shift),fill=(35,53,68,random.randrange(55,120)),width=1)
for y in range(-150,900,17):
    d.line((-10,y,650,y+250),fill=(36,56,74,35),width=1)
pencil.save(A/'pencil_hatch.webp',quality=90)

# Hard-edged rule sample: no anti-data registration, no applied grain.
crisp=Image.new('RGB',(W,H),(242,231,203));d=ImageDraw.Draw(crisp)
for i in range(0,W,40):
    d.line((i,0,i,H),fill=(209,203,184),width=1)
for i in range(0,H,40):
    d.line((0,i,W,i),fill=(209,203,184),width=1)
d.polygon([(60,95),(198,74),(250,166),(338,126),(465,214),(420,363),(510,460),(350,531),(215,458),(105,475),(43,311)],fill=(241,196,68),outline=(33,39,48),width=6)
d.line((60,95,198,74,250,166,338,126,465,214),fill=(33,39,48),width=4)
crisp.save(A/'crisp_geometry.webp',quality=94)

# CSS variables: only format-neutral CSS and JSON tokens; no production framework selected.
tokens={
 'meta': {'stage':5,'direction':'C1 Ink Riot','status':'proposal pending owner approval','geometry':'illustrative only'},
 'palette': {'paper':'#F5E8CD','paperLight':'#FFF4E0','ink':'#20232A','coral':'#EF624A','cobalt':'#202F92','blueMap':'#173E85','yellow':'#F4C64D','teal':'#12675B','warmGray':'#9B9281','uncertain':'#6D6B76','chalk':'#FFFAEE'},
 'type':{'display':'Noto Sans Display (ExtraCondensed Black when installed), Impact, Arial Narrow','editorial':'EB Garamond or Georgia','reading':'Inter, Arial, sans-serif','instrument':'DejaVu Sans Mono, monospace','bodyMinPx':16,'functionalLabelMinPx':14,'decorativeMicroPx':11},
 'radius':{'uiPx':2,'controlsPx':0}, 'touch':{'minimumTargetPx':44,'preferredTargetPx':48},
 'motion':{'stampMs':160,'inkUnmaskMs':550,'posterPeelMs':620,'reducedMotion':True},
 'material':{'paper':'assets/paper_fibre.webp','ink':'assets/coral_ink.webp','gouache':'assets/cobalt_gouache.webp','halftone':'assets/yellow_halftone.webp','pencil':'assets/pencil_hatch.webp','crisp':'assets/crisp_geometry.webp'},
 'states':{'inactive':'gray hatch, no action','eligible':'cream fill + navy precise outline','selected':'coral fill + double navy outline + central diamond','correct':'teal fill + checkmark','missed':'yellow dots + plus','extra':'coral diagonal hatch + cross','uncertain':'slate dotted dashed border + question mark'}
}
(D/'tokens.json').write_text(json.dumps(tokens,indent=2)+'\n')
css='''/* Stage 5 design-system specimen; not a production app scaffold. */
:root{--paper:#F5E8CD;--paper-light:#FFF4E0;--ink:#20232A;--coral:#EF624A;--cobalt:#202F92;--blue-map:#173E85;--yellow:#F4C64D;--teal:#12675B;--chalk:#FFFAEE;--muted:#9B9281;--focus:#F5D542;--space-1:4px;--space-2:8px;--space-3:12px;--space-4:16px;--space-5:24px;--touch-min:44px}
*{box-sizing:border-box}html{background:#e2d8c3}body{font:400 16px/1.48 Inter,Arial,sans-serif;color:var(--ink);margin:0}h1,h2,p{margin-top:0}button{font:inherit;cursor:pointer;touch-action:manipulation}button:focus-visible,.control:focus-visible{outline:3px solid var(--focus);outline-offset:4px}button:disabled{opacity:.52;cursor:not-allowed}
.display{font-family:'Noto Sans Display',Impact,'Arial Narrow',sans-serif;font-weight:1000;font-stretch:ultra-condensed;text-transform:uppercase;letter-spacing:-.055em;line-height:.77}.editorial{font-family:'EB Garamond',Georgia,serif;font-style:italic;font-weight:600}.mono{font-family:'DejaVu Sans Mono',monospace;font-variant-numeric:tabular-nums;letter-spacing:.015em}.body{font:400 16px/1.52 Inter,Arial,sans-serif}.functional{font:700 14px/1.32 Inter,Arial,sans-serif}.micro{font:700 11px/1.35 'DejaVu Sans Mono',monospace;letter-spacing:.055em;text-transform:uppercase}
.paper{background:var(--paper)}.paper-material{background-image:linear-gradient(rgba(245,232,205,.38),rgba(245,232,205,.38)),url('assets/paper_fibre.webp');background-size:cover,260px 260px}.ink-material{background-image:linear-gradient(rgba(233,85,57,.18),rgba(233,85,57,.18)),url('assets/coral_ink.webp');background-size:cover,280px 280px}.gouache-material{background-image:url('assets/cobalt_gouache.webp');background-size:320px 320px}.halftone-material{background-image:url('assets/yellow_halftone.webp');background-size:260px 260px}.pencil-material{background-image:url('assets/pencil_hatch.webp');background-size:280px 280px}
.btn{border:2px solid var(--ink);min-height:48px;padding:10px 19px;line-height:1.2;font-weight:850;display:inline-flex;align-items:center;justify-content:center;gap:9px;letter-spacing:.01em;border-radius:0}.btn-lock{background:var(--ink);color:var(--yellow);box-shadow:4px 4px 0 var(--coral);text-transform:uppercase}.btn-lock:hover{background:#353C49}.btn-lock:active{transform:translate(2px,2px);box-shadow:2px 2px 0 var(--coral)}.btn-secondary{background:var(--paper-light);color:var(--ink)}.btn-secondary:active{background:var(--yellow)}.btn-danger{background:var(--coral);color:var(--ink)}.btn:focus-visible{outline-color:#12675B;outline-offset:3px}.tag{display:inline-flex;padding:6px 9px;min-height:32px;align-items:center;background:var(--yellow);color:var(--ink);font:700 13px 'DejaVu Sans Mono',monospace;border:1px solid var(--ink)}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
'''
(D/'tokens.css').write_text(css)

# Relative texture URLs inside generated HTML are embedded as data URLs to keep screenshots and review pages completely portable.
encoded={stem: 'data:image/webp;base64,'+base64.b64encode((A/(stem+'.webp')).read_bytes()).decode() for stem in ['paper_fibre','coral_ink','cobalt_gouache','yellow_halftone','pencil_hatch','crisp_geometry']}
css_inline=css
for stem,v in encoded.items(): css_inline=css_inline.replace('assets/'+stem+'.webp',v)

# illustrated abstract invented landforms, not an accurate or falsifiable map.
world_svg='''<svg viewBox="0 0 360 300" aria-label="Abstract fictional regions, not verified world geography" role="img" xmlns="http://www.w3.org/2000/svg">
<defs><pattern id="grid" width="38" height="38" patternUnits="userSpaceOnUse"><path d="M38 0H0V38" fill="none" stroke="#e6bc53" stroke-opacity=".23" stroke-width=".8"/></pattern><pattern id="dots" width="8" height="8" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.8" fill="#222730"/></pattern><pattern id="hatch" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><path d="M1 0V9" stroke="#222730" stroke-width="3"/></pattern></defs>
<rect width="360" height="300" fill="#173E85"/><rect width="360" height="300" fill="url(#grid)"/>
<path d="M16 65L43 41L82 44L102 76L89 111L104 128L75 158L56 145L39 167L14 143Z" fill="#F5E8CD" stroke="#20232A" stroke-width="1.8"/>
<path d="M104 165L132 158L159 187L151 222L131 268L110 244L102 208Z" fill="#F5E8CD" stroke="#20232A" stroke-width="1.8"/>
<path d="M173 56L209 33L228 55L269 34L305 54L341 83L333 115L298 132L293 155L262 167L239 144L206 146L192 124L175 114Z" fill="#F5E8CD" stroke="#20232A" stroke-width="1.8"/>
<path d="M218 165L254 164L270 190L252 242L235 260L210 221Z" fill="#F5E8CD" stroke="#20232A" stroke-width="1.8"/>
<path d="M290 239L323 234L345 257L337 278L302 275Z" fill="#F5E8CD" stroke="#20232A" stroke-width="1.8"/>
<path d="M21 73L41 56L63 65L72 98L54 118L30 112Z" fill="#EF624A" stroke="#FFF4E0" stroke-width="4"/><path d="M21 73L41 56L63 65L72 98L54 118L30 112Z" fill="none" stroke="#F4C64D" stroke-width="1" stroke-dasharray="3 4"/>
<path d="M226 51L251 51L260 84L239 109L212 88Z" fill="#EF624A" stroke="#FFF4E0" stroke-width="4"/><path d="M129 176L150 188L145 218L130 231L116 212Z" fill="#EF624A" stroke="#FFF4E0" stroke-width="4"/>
<g fill="#20232A" stroke="#FFF4E0" stroke-width="1.5">'''+''.join(f'<circle cx="{x}" cy="{y}" r="10"/>' for x,y in [(45,85),(76,114),(114,187),(136,205),(192,86),(222,76),(256,81),(289,111),(307,96),(221,180),(237,208),(251,232),(308,254),(327,265),(68,141),(112,233)])+'''</g>
<g text-anchor="middle" fill="#FFF4E0" font-family="DejaVu Sans Mono,monospace" font-size="9" font-weight="700">'''+''.join(f'<text x="{x}" y="{y+3.5}">{i+1:02}</text>' for i,(x,y) in enumerate([(45,85),(76,114),(114,187),(136,205),(192,86),(222,76),(256,81),(289,111),(307,96),(221,180),(237,208),(251,232),(308,254),(327,265),(68,141),(112,233)]))+'''</g>
<rect x="7" y="281" width="345" height="15" fill="#20232A"/><text x="13" y="291" font-size="7.8" font-family="DejaVu Sans Mono" fill="#FFF4E0">SCHEMATIC COMPOSITION · NOT VERIFIED GEOGRAPHY</text>
</svg>'''

# Four intentionally different typographic compositions, all within C1.
poster_defs=[
('01', 'THE MONOLITH','RUPTURED SCALE','Large compressed wordmark collides with a vertical band; display letters are architecture.',f'''<div class="poster paper-material p1"><div class="poster-code">IB / PRINT PLATE 001</div><div class="vertical-rule"></div><div class="p1-star">✳</div><div class="p1-name display">INVISI<br>BLE</div><div class="p1-cross display">BORDERS</div><div class="p1-caption editorial">a world between the lines.</div><div class="p1-map">◉ &nbsp; 37° / 08°</div><div class="poster-footer">UNSEEN GEOGRAPHIES &nbsp; ↗</div></div>'''),
('02','THE RIP','TYPE AS PAPER','Slanted torn fields create an interruption without tilting the reading copy.',f'''<div class="poster ink-material p2"><div class="poster-code">FIELD ISSUE / 002</div><div class="p2-blue"></div><div class="p2-cream"></div><div class="p2-label display">WHO<br>DIVIDED<br>THE MAP?</div><div class="p2-serif editorial">Look closer.</div><div class="p2-mark">✕  ✕  ✕</div><div class="poster-footer">INVISIBLE BORDERS / DAILY</div></div>'''),
('03','THE NEGATIVE','SHORELINE CUTOUT','Map silhouettes punch into the lettering; the title stays readable while retaining tension.',f'''<div class="poster gouache-material p3"><div class="poster-code">COLLECTION / 003</div><div class="p3-orbit"></div><div class="p3-title display">THE<br>WORLD<br>IS NOT<br>FLAT.</div><div class="p3-slab editorial">Neither are its borders.</div><div class="p3-land"></div><div class="poster-footer">A DIFFERENT WAY TO SEE / 03</div></div>'''),
('04','THE LEDGER','REPETITION & DISRUPTION','Measured grid, mismatched ink bars and a sudden rotated word force visual rhythm.',f'''<div class="poster paper-material p4"><div class="poster-code">INDEX / IV</div><div class="p4-grid"></div><div class="p4-yellow"></div><div class="p4-label display">UN<br>SEEN</div><div class="p4-ribbon display">BORDERS</div><div class="p4-note editorial">Every place has another story.</div><div class="poster-footer">CLAIM / LOCK / REVEAL</div></div>''')]

root_extra='''
html,body{overflow-x:hidden}.sheet{max-width:1440px;margin:0 auto;padding:25px 25px 80px}.sheet-head{display:flex;justify-content:space-between;gap:24px;align-items:flex-start;border-bottom:4px solid var(--ink);margin-bottom:24px;padding-bottom:16px}.sheet-head h1{font-size:clamp(43px,6.3vw,98px);margin:0}.sheet-head .sub{max-width:350px;font:italic 25px/1.1 'EB Garamond',Georgia,serif}.section-kicker{font:700 13px 'DejaVu Sans Mono',monospace;letter-spacing:.07em;border-bottom:2px solid var(--ink);padding-bottom:10px;margin:28px 0 15px}.poster-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:15px}.poster-frame h2{font:900 19px 'Noto Sans Display',Impact,sans-serif;letter-spacing:-.03em;margin:12px 0 5px}.poster-frame p{font-size:13px;line-height:1.4;margin:0;color:#47434A}.poster{height:440px;position:relative;overflow:hidden;isolation:isolate;border:2px solid var(--ink)}.poster-code,.poster-footer{font:700 10px/1.2 'DejaVu Sans Mono',monospace;letter-spacing:.04em;position:absolute;z-index:5}.poster-code{top:13px;left:12px}.poster-footer{bottom:12px;left:12px}.p1{background-color:#F5E8CD}.p1 .vertical-rule{position:absolute;left:12%;top:0;width:35%;height:100%;background:#E95539;transform:rotate(10deg)}.p1 .p1-name{font-size:88px;color:#20232A;position:absolute;top:73px;left:12px;letter-spacing:-.08em;transform:scaleX(.75);transform-origin:left top}.p1 .p1-cross{position:absolute;top:243px;left:-5px;font-size:66px;color:#F5E8CD;background:#202F92;transform:rotate(-6deg);padding:11px 11px;white-space:nowrap}.p1 .p1-caption{font-size:24px;position:absolute;bottom:45px;left:25px;max-width:230px;background:#F5E8CD;padding:0 3px}.p1 .p1-star{font-size:70px;position:absolute;right:11px;top:23px;color:#202F92}.p1 .p1-map{position:absolute;right:10px;bottom:19px;font:700 10px monospace}.p2{color:#FFF4E0}.p2-blue{background:#202F92;position:absolute;left:-40px;top:105px;width:400px;height:225px;transform:rotate(-12deg)}.p2-cream{background:#F4C64D;position:absolute;left:-30px;top:320px;width:400px;height:62px;transform:rotate(9deg)}.p2-label{font-size:74px;position:absolute;top:90px;left:13px;color:#FFF4E0;letter-spacing:-.05em;text-shadow:3px 3px #E95539}.p2-serif{position:absolute;bottom:68px;right:13px;font-size:33px;transform:rotate(-5deg);color:#20232A}.p2-mark{position:absolute;right:12px;top:30px;color:#202F92;font-size:24px;letter-spacing:8px}.p3{color:#FFF4E0}.p3 .p3-orbit{position:absolute;width:320px;height:290px;border:8px solid #F4C64D;border-radius:50%;left:70px;top:-90px;opacity:.88}.p3 .p3-title{font-size:64px;position:absolute;top:74px;left:12px;line-height:.91;transform:scaleX(.92);transform-origin:left top}.p3 .p3-land{position:absolute;width:390px;height:170px;background:#E95539;clip-path:polygon(3% 20%,17% 0,35% 19%,52% 12%,68% 25%,88% 6%,100% 38%,83% 68%,53% 61%,22% 100%,0 76%);bottom:0;left:-15px;mix-blend-mode:screen;opacity:.73}.p3 .p3-slab{font-size:24px;background:#F4C64D;color:#20232A;position:absolute;bottom:65px;left:12px;transform:rotate(-5deg);padding:5px 10px}.p4{background-color:#F5E8CD}.p4-grid{position:absolute;inset:0;background:repeating-linear-gradient(0deg,transparent 0 31px,rgba(32,35,42,.15) 32px 33px),repeating-linear-gradient(90deg,transparent 0 31px,rgba(32,35,42,.13) 32px 33px)}.p4-yellow{position:absolute;left:40%;width:30%;height:100%;background:#F4C64D;transform:skew(-16deg)}.p4-label{position:absolute;top:52px;left:15px;font-size:110px;color:#20232A}.p4-ribbon{position:absolute;top:250px;left:-3px;font-size:72px;color:#FFF4E0;background:#E95539;padding:8px 5px;transform:rotate(8deg)}.p4-note{font-size:28px;position:absolute;bottom:38px;left:12px;right:10px}
.material-grid{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:14px}.material{border:1px solid #292B32;overflow:hidden;background:#faf0dc}.material .tile{height:175px;background-size:cover!important}.material b{display:block;padding:8px 8px 1px;font-size:14px}.material span{display:block;padding:0 8px 10px;font-size:11px;color:#5A5450}
.states-grid{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:10px}.state{background:var(--paper-light);border:1px solid #292B32;padding:8px;min-height:156px}.state svg{width:100%;max-height:80px;display:block}.state b{display:block;font-size:13px}.state small{font-size:11px;line-height:1.3;display:block;margin-top:4px}
.ui-grid{display:grid;grid-template-columns:1fr 1fr;gap:22px}.ui-demo{padding:20px;background:var(--paper-light);border:2px solid var(--ink);min-height:230px}.ui-demo h3{font-size:24px;margin:0 0 15px}.ui-stack{display:flex;flex-wrap:wrap;gap:12px}.scoreticket{background:var(--yellow);color:var(--ink);border:3px solid var(--ink);padding:10px 20px;transform:rotate(-2deg);display:inline-block}.scoreticket strong{display:block;font:950 64px/.9 'Noto Sans Display',Impact,sans-serif}.scoreticket .mono{font-size:12px}.state-swatch{width:32px;height:26px;display:inline-block;border:2px solid #20232A;vertical-align:middle}.fineprint{font-size:13px;color:#5A5450;margin:10px 0 0}.contrast{font-size:13px;padding:7px 9px;border:1px solid currentColor}
@media(max-width:1000px){.poster-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.material-grid{grid-template-columns:repeat(3,minmax(0,1fr))}.states-grid{grid-template-columns:repeat(4,minmax(0,1fr))}}@media(max-width:650px){.sheet{padding:18px 12px 50px}.sheet-head{display:block}.poster-grid{grid-template-columns:1fr}.poster{max-width:360px;margin:auto}.material-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.states-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.ui-grid{grid-template-columns:1fr}}
'''

state_colors=[('INACTIVE','#C9C3B4','repeating-linear-gradient(45deg,#aaa398 0px 2px,#d5d0c6 2px 9px)','—'),('ELIGIBLE','#F5E8CD','none','○'),('SELECTED','#EF624A','none','◆'),('CORRECT','#12675B','none','✓'),('MISSED','#F4C64D','radial-gradient(#20232A 1.6px, transparent 2px)','+'),('EXTRA','#EF624A','repeating-linear-gradient(40deg,#E95539 0px 5px,#20232A 5px 7px)','×'),('UNCERTAIN','#888693','repeating-linear-gradient(120deg,#888693 0px 5px,#c3c1c9 5px 7px)','?')]

def sample_state(name,fill,texture,symbol):
 # inline css gradients are not used as evidence layers, only legend prototypes.
 return f'''<div class="state"><svg viewBox="0 0 110 80"><path d="M12 22L34 10L52 21L78 12L98 32L90 60L68 69L48 54L23 66L9 49Z" fill="{fill}" stroke="#20232A" stroke-width="{3 if name=='SELECTED' else 2}" stroke-dasharray="{'6 3' if name=='UNCERTAIN' else 'none'}"/><text x="54" y="46" fill="{'#FFF4E0' if name=='CORRECT' else '#20232A'}" font-size="23" font-weight="bold" text-anchor="middle">{symbol}</text></svg><b>{name}</b><small>{'No input' if name=='INACTIVE' else 'Selectable' if name=='ELIGIBLE' else 'Your claim' if name=='SELECTED' else 'Source confirms' if name=='CORRECT' else 'Correct, unclaimed' if name=='MISSED' else 'Claimed incorrectly' if name=='EXTRA' else 'Source unresolved'}</small><div style="margin-top:5px;height:12px;background:{texture};background-color:{fill};background-size:8px 8px;border:1px solid #20232A"></div></div>'''

def wrap(content,title,more_css=''):
 return f'<!doctype html><html lang="en"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/><title>{html.escape(title)}</title><style>{css_inline}\n{root_extra}\n{more_css}</style></head><body>{content}</body></html>'

headlines=wrap('''<main class="sheet"><header class="sheet-head"><div><div class="mono">STAGE 05 / C1 INK RIOT / SPECIMENS</div><h1 class="display">TYPE IS TERRITORY.</h1></div><div class="sub">Four different compositional logics. One irreverent atlas.</div></header><div class="poster-grid">'''+''.join(f'<article class="poster-frame">{markup}<h2>{code} / {name}</h2><p>{desc}</p></article>' for code,name,sub,desc,markup in poster_defs)+'''</div><p class="fineprint">Original CSS/shape compositions. Fonts are local preview fonts and are not bundled for redistribution. No designs from supplied reference images are reused.</p></main>''','C1 — Four display compositions')
(D/'01_HEADLINE_SYSTEMS.html').write_text(headlines)

mats=[('01 / PAPER','Fibre + staining','paper_fibre'),('02 / CORAL','Chipped screen ink','coral_ink'),('03 / COBALT','Gouache pigment','cobalt_gouache'),('04 / YELLOW','Halftone plate','yellow_halftone'),('05 / PENCIL','Directional hatch','pencil_hatch'),('06 / GEOMETRY','Crisp evidence plane','crisp_geometry')]
materials=wrap('''<main class="sheet"><header class="sheet-head"><div><div class="mono">STAGE 05 / MATERIAL LIBRARY</div><h1 class="display">SIX SURFACES.<br>NO UNIVERSAL NOISE.</h1></div><div class="sub">Every material has a job. Nothing distorts data.</div></header><div class="material-grid">'''+''.join(f'<div class="material"><div class="tile" style="background-image:url({encoded[file]})"></div><b>{label}</b><span>{note}</span></div>' for label,note,file in mats)+'''</div><div class="section-kicker">TEXTURE POLICY / HIGH TO LOW INTENSITY</div><div class="ui-grid"><div class="ui-demo ink-material"><h3>Editorial pigmentation</h3><p>Material variation, pigment wear and fragments of dry print may surround the hero but never interfere with instructions.</p></div><div class="ui-demo paper-material"><h3>Gameplay stock</h3><p>Quieter fibre and a restrained warm ground. Maps, borders, labels and touch controls are independent crisp layers.</p></div></div><p class="fineprint">These are original deterministic procedural studies, not scans of handmade painted artwork. Rich illustrator-authored scene assets remain a later art-production task.</p></main>''','C1 — Materials')
(D/'02_TEXTURE_SPECIMENS.html').write_text(materials)

ui=wrap('''<main class="sheet"><header class="sheet-head"><div><div class="mono">STAGE 05 / USABILITY FLOOR</div><h1 class="display">THE INK MUST<br>NOT LIE.</h1></div><div class="sub">Colour and shape agree. Meaning survives without colour.</div></header><div class="section-kicker">MAP STATES / CORRECTNESS VS PLAYER CLAIM</div><div class="states-grid">'''+''.join(sample_state(*state) for state in state_colors)+'''</div><div class="section-kicker">CONTROLS / TACTILE, REAL AND FOCUSABLE</div><div class="ui-grid"><div class="ui-demo paper-material"><h3>Control set</h3><div class="ui-stack"><button class="btn btn-lock" type="button">LOCK THE MAP ↗</button><button class="btn btn-secondary" type="button">↶ Undo</button><button class="btn btn-secondary" type="button">Inspect</button><button class="btn btn-danger" type="button">Clear</button><button class="btn btn-lock" type="button" disabled>LOCK (DISABLED)</button></div><p class="fineprint">All interactive targets 44px minimum, 48px preferred. Buttons are visual-system specimens, not yet wired to game state.</p></div><div class="ui-demo"><h3>Technical readout</h3><div class="ui-stack"><span class="tag">03 / 16 CLAIMED</span><span class="tag">ROUND 01 / 05</span><span class="tag">SOURCE: CLDR 49</span></div><div style="margin-top:20px" class="scoreticket"><span class="mono">SAMPLE RESULT · NOT COMPUTED</span><strong>802/1000</strong></div></div></div><div class="section-kicker">FEEDBACK LEGEND / COLOUR + GLYPH + PATTERN</div><div class="ui-demo"><div class="ui-stack">'''+''.join(f'<span class="functional" style="display:inline-flex;align-items:center;gap:7px"><span class="state-swatch" style="background:{fill}"></span>{name} {symbol}</span>' for name,fill,pat,symbol in state_colors[2:])+'''</div><p class="fineprint">Legend examples express intended redundancy; final actual geometry and zoom behaviour must be validated in Stages 6/9.</p></div></main>''','C1 — UI states')
(D/'03_FUNCTIONAL_UI_KIT.html').write_text(ui)

mobile_css='''
body{background:#DFD1B8} .gamephone{width:min(100%,390px);min-height:780px;margin:0 auto;position:relative;overflow:hidden;background:#F5E8CD;color:#20232A;isolation:isolate;border:0}.header{padding:13px 14px 11px;display:flex;justify-content:space-between;align-items:center;background:#20232A;color:#FFF4E0;min-height:46px}.header .mono{font-size:12px;font-weight:700}.question{padding:16px 16px 14px;background:#FFF4E0;border-bottom:9px solid #E95539;position:relative}.stamp{font:800 12px/1.2 'DejaVu Sans Mono',monospace;padding:6px 9px;border:1px solid #20232A;display:inline-block;background:#F4C64D}.question h1{font:1000 36px/.95 'Noto Sans Display',Impact,Arial,sans-serif;text-transform:uppercase;letter-spacing:-.04em;margin:10px 0 10px;max-width:340px}.question h1 em{font:italic 38px/.9 'EB Garamond',Georgia,serif;color:#B83E26}.question .source{font:600 13px/1.45 'DejaVu Sans Mono',monospace}.mapframe{position:relative;background:#173E85;border-top:7px solid #F4C64D;border-bottom:7px solid #F4C64D;overflow:hidden}.mapframe svg{display:block;width:100%;height:auto;max-height:324px}.map-tab{position:absolute;right:8px;top:8px;font:700 11px/1.2 'DejaVu Sans Mono',monospace;color:#20232A;background:#F4C64D;padding:5px 7px}.footer-instrument{padding:11px 16px 8px;background:#F5E8CD}.counter{display:flex;align-items:center;justify-content:space-between;gap:6px}.counter strong{font:1000 37px/.93 'Noto Sans Display',Impact,sans-serif;color:#B83E26}.counter .side{font:700 13px/1.3 'DejaVu Sans Mono',monospace;white-space:nowrap}.actions{display:flex;gap:8px;margin:10px 0}.actions .btn-secondary{width:92px;min-height:44px;padding:8px}.actions .btn-lock{flex:1;min-height:52px;padding:8px 7px;font-size:17px}.help{font:400 15px/1.35 Inter,Arial,sans-serif;margin:9px 0 0;max-width:340px}.caption{font:700 12px 'DejaVu Sans Mono',monospace;color:#5D5454;margin-top:10px;border-top:1px solid #aaa395;padding-top:8px}.display-only{background:#20232A;color:#FFF4E0;text-align:center;font:700 10px 'DejaVu Sans Mono',monospace;min-height:22px;padding:5px}
@media(max-width:350px){.question h1{font-size:31px}.question h1 em{font-size:34px}.footer-instrument{padding:9px 10px}.question{padding:13px 12px}.actions .btn-lock{font-size:15px}.counter .side{display:none}}'''
phone=wrap('''<main class="gamephone"><header class="header"><span class="mono">INVISIBLE / BORDERS</span><span class="mono">01 / 05</span></header><section class="question paper-material"><div class="stamp">EVERYDAY CONVENTIONS · 001</div><h1>Where does the<br>week begin on <em>Sunday?</em></h1><div class="source">ACCORDING TO CLDR 49 · CALENDAR DISPLAY SETTING</div></section><div class="mapframe">'''+world_svg+'''<div class="map-tab">16 ELIGIBLE PLACES</div></div><section class="footer-instrument"><div class="counter"><span><strong>03</strong> <span class="mono">/ 16 CLAIMED</span></span><span class="side">◂ CLAIM / REMOVE</span></div><div class="actions"><button type="button" class="btn btn-secondary">↶ Undo</button><button type="button" class="btn btn-lock">LOCK THE MAP ↗</button></div><p class="help">Tap marked places to claim or remove. Only eligible locations count.</p><p class="caption">ILLUSTRATIVE MAP · NOT VERIFIED COUNTRY GEOMETRY</p></section><div class="display-only">STAGE 05 · STATIC DESIGN SYSTEM SPECIMEN</div></main>''','C1 — Mobile gameplay composition',mobile_css)
(D/'04_MOBILE_GAMEPLAY_360.html').write_text(phone)

# Combined overview: includes links to separate sample files; intended for download as ZIP, not online service.
index=wrap('''<main class="sheet"><header class="sheet-head"><div><div class="mono">INVISIBLE BORDERS / DESIGN SYSTEM / STAGE 05</div><h1 class="display">INK RIOT,<br>WITH RULES.</h1></div><p class="sub">One authored poster language. Four type compositions. Six material surfaces. Seven truth states.</p></header><div class="section-kicker">PREVIEW INDEX — OPEN INDIVIDUAL PAGES</div><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px">'''+''.join(f'<a style="display:block;padding:24px;background:{bg};color:{fg};font-weight:900;font-size:21px;text-decoration:none;border:2px solid #20232A" href="{file}">{label} ↗<span style="display:block;font-size:13px;font-weight:400;margin-top:8px">{desc}</span></a>' for label,file,desc,bg,fg in [
('01. Headline systems','01_HEADLINE_SYSTEMS.html','Four distinct typographic structures','#E95539','#20232A'),('02. Material library','02_TEXTURE_SPECIMENS.html','Original procedural specimens','#202F92','#FFF4E0'),('03. UI state kit','03_FUNCTIONAL_UI_KIT.html','Seven redundant map states','#F4C64D','#20232A'),('04. Mobile composition','04_MOBILE_GAMEPLAY_360.html','360px target game screen','#12675B','#FFF4E0')])+'''</div><div class="section-kicker">DESIGN RULE / EXECUTION GATE</div><p style="max-width:800px;font-size:21px">Maps must tell the truth; posters are allowed to misbehave. Texture never alters evidence geometry. This is a proposed visual system, not a production application or an approved Stage 5 decision.</p></main>''','C1 — Stage 5 index')
(D/'INDEX.html').write_text(index)
print('Stage5 assets and pages generated:',len(list(D.rglob('*'))))
