"""Create nine noninteractive Stage 4 HTML comps and three tactile texture assets.
Visual art study only. No factual map/production app code.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
import random, html
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'design'/'explorations'
ASSETS=OUT/'assets'
ASSETS.mkdir(parents=True,exist_ok=True)

def make_texture(seed, color, name):
    r=random.Random(seed)
    im=Image.new('RGBA',(620,620),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i in range(29000):
        x=r.randrange(620); y=r.randrange(620)
        a=r.randrange(5,33); rr=r.choice([0,0,0,1,1,2])
        d.ellipse((x,y,x+rr,y+rr),fill=(*color,a))
    for i in range(900):
        x=r.randrange(620); y=r.randrange(620)
        length=r.randrange(1,12)
        d.line((x,y,x+length,y+r.choice([-1,0,1])),fill=(*color,r.randrange(10,60)),width=1)
    for i in range(65):
        y=r.randrange(620)
        d.line((0,y,620,y+r.randrange(-3,3)),fill=(*color,r.randrange(5,16)),width=1)
    im.save(ASSETS/name)
make_texture(1804,(37,18,22),'c1_ink.png')
make_texture(4205,(12,32,27),'c2_paper.png')
make_texture(3008,(226,177,145),'c3_gouache.png')

MAP_PATHS=[
'M31 86 L46 50 L91 36 L112 46 L132 71 L113 96 L122 128 L100 144 L90 183 L65 177 L51 133 L24 116 Z',
'M111 176 L143 163 L161 185 L156 237 L139 265 L129 229 L111 205 Z',
'M184 67 L222 46 L245 60 L263 47 L305 58 L340 83 L329 112 L304 130 L309 161 L280 177 L249 152 L228 153 L215 132 L189 118 L177 93 Z',
'M221 154 L249 150 L263 178 L252 221 L237 243 L217 223 L207 194 Z',
'M292 224 L326 219 L350 241 L340 260 L306 259 Z']

def map_svg(theme='c1', reveal=False):
    colors={'c1':('#14388F','#F2E5C9','#F0653F','#F7C24A'), 'c2':('#263A31','#ADC4A6','#FFCC2E','#E56C34'), 'c3':('#151E38','#D7B6A3','#E76E61','#E5AD54')}
    sea,land,sel,accent=colors[theme]
    stroke = '#E8D1BB' if theme=='c3' else sea
    shapes=''.join(f'<path d="{p}" fill="{land}" stroke="{stroke}" stroke-width="1.6" />' for p in MAP_PATHS)
    lines=''.join(f'<path d="M{x} 11 Q{x-18} 128 {x+4} 278" stroke="{accent}" stroke-opacity=".23" fill="none" stroke-width=".7"/>' for x in (45,110,175,240,305))
    lines+=''.join(f'<path d="M12 {y} Q185 {y+7} 355 {y-4}" stroke="{accent}" stroke-opacity=".20" fill="none" stroke-width=".7"/>' for y in (57,112,167,222))
    targets=[(58,101),(89,84),(107,137),(130,192),(151,216),(208,96),(241,89),(258,117),(282,111),(308,104),(233,181),(251,204),(292,245),(325,244),(84,155),(115,197)]
    labels=''
    for i,(x,y) in enumerate(targets):
        rr=9 if theme=='c2' else 8
        fill=sel if i in (0,4,8,11) else sea
        outline=land if theme!='c1' else '#F5E5C9'
        fontfill='#fff' if i in (0,4,8,11) else accent
        code=str(i+1) if i<9 else chr(56+i)
        labels+=f'<g><circle cx="{x}" cy="{y}" r="{rr}" fill="{fill}" stroke="{outline}" stroke-width="1.5"/><text x="{x}" y="{y+3.8}" text-anchor="middle" fill="{fontfill}" font-size="9" font-family="DejaVu Sans, sans-serif" font-weight="bold">{code}</text></g>'
    revealed=''
    if reveal:
        # Purely illustrative markings; NOT geographic data or real correctness.
        overlays=[(MAP_PATHS[0],sel),(MAP_PATHS[1],accent),(MAP_PATHS[3],sel)]
        revealed=''.join(f'<path d="{p}" fill="{c}" opacity=".5" stroke="{c}" stroke-width="2"/>' for p,c in overlays)
        revealed+='<path d="M25 81 Q90 46 139 125 T273 138" fill="none" stroke="#EFCB52" stroke-width="4" stroke-dasharray="8 6" opacity=".85"/>'
    return f'<svg class="world" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 365 275" aria-label="Stylised schematic world illustration, not a source-verified answer map"><rect width="365" height="275" fill="{sea}"/>{lines}{shapes}{revealed}{labels}<text x="10" y="267" font-size="8" letter-spacing="1.2" fill="{accent}">SCHEMATIC VISUAL STUDY · NOT VERIFIED GEOMETRY</text></svg>'

# Custom cartographic decorative visual for opening.
def land_collage():
    return '''<svg class="intro-art" viewBox="0 0 390 310" aria-hidden="true">
    <path d="M-30 152 Q70 43 161 111 Q222 153 285 91 L410 50 L412 320 L-30 320Z" fill="#243D9B"/>
    <path d="M-20 230 Q91 150 182 212 Q273 270 406 154 L422 320 L-10 320Z" fill="#E9B84D"/>
    <path d="M-8 279 Q105 213 213 264 L384 225 L395 320 L0 320Z" fill="#E85A38"/>
    <g stroke="#FFF0D7" fill="none" opacity=".7" stroke-width="1.4"><path d="M-20 80 Q150 280 407 74"/><path d="M-30 105 Q150 302 410 98"/><path d="M-10 127 Q164 314 407 124"/></g>
    <path d="M238 86 L255 45 L275 92 L325 99 L287 121 L303 171 L260 140 L218 167 L229 123 L191 96Z" fill="#F5E8CB" stroke="#213066" stroke-width="3"/>
    <circle cx="89" cy="207" r="51" fill="#121E38" stroke="#F5E8CB" stroke-width="6"/>
    <circle cx="89" cy="207" r="29" fill="none" stroke="#F5E8CB" stroke-width="2"/>
    <path d="M38 207H140 M89 156V257 M54 169 Q122 209 54 244 M120 168 Q54 209 122 243" stroke="#F5E8CB" stroke-width="1.8" fill="none"/>
    </svg>'''

def knobs():
    return '''<svg viewBox="0 0 350 91" width="100%" aria-hidden="true"><g stroke="#132A26" stroke-width="2" fill="none"><path d="M5 30H343M5 74H343"/></g>
    <circle cx="52" cy="51" r="28" fill="#1C302B" stroke="#EFBC4A" stroke-width="4"/><circle cx="52" cy="51" r="18" fill="#4C6B5A" stroke="#A6C6AC" stroke-width="1"/><path d="M52 51L68 36" stroke="#F8D254" stroke-width="5"/>
    <circle cx="140" cy="51" r="28" fill="#1C302B" stroke="#EFBC4A" stroke-width="4"/><circle cx="140" cy="51" r="18" fill="#4C6B5A" stroke="#A6C6AC" stroke-width="1"/><path d="M140 51L130 32" stroke="#F8D254" stroke-width="5"/>
    <rect x="210" y="27" width="106" height="49" rx="4" fill="#122722" stroke="#B4C9AA" stroke-width="2"/><text x="263" y="58" text-anchor="middle" fill="#F4D058" font-size="23" font-family="monospace">05/16</text></svg>'''

BASE='''<!doctype html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"/><title>Invisible Borders | {variant} | {screen} — visual comp</title><style>
*{{box-sizing:border-box}}html,body{{margin:0;padding:0}}body{{width:390px;height:844px;overflow:hidden}} .phone{{position:relative;width:390px;height:844px;overflow:hidden;isolation:isolate}} .phone::after{{content:"";background:url("assets/{texture}") repeat;background-size:390px 390px;pointer-events:none;position:absolute;inset:0;opacity:{grain};mix-blend-mode:{blend};z-index:9}}.phone *{{position:relative;z-index:1}} svg{{display:block}} .world{{width:100%;height:auto;display:block}} .line{{height:1px;background:currentColor;opacity:.45}} button{{font:inherit;cursor:default}} .micro{{font-family:monospace;font-weight:700;letter-spacing:1.2px;font-size:11px}}.crisp{{text-shadow:none}}{css}</style></head><body><main class="phone {key} {screenClass}" aria-label="Non-interactive art direction comp, {variant} {screen}">{content}</main></body></html>'''

CSS_C1='''
.c1{background:#F1E3C7;color:#211E24;font-family:Inter,Arial,sans-serif} .c1 .mast{display:flex;justify-content:space-between;align-items:center;font:700 11px monospace;letter-spacing:1px}.c1 .big{font-family:"Noto Sans Display",Impact,sans-serif;font-stretch:condensed;font-weight:1000;letter-spacing:-5px;line-height:.77;transform-origin:left top;transform:scaleX(.90)}.c1 .panel{background:#F5E7CA;border:3px solid #271F27;box-shadow:6px 6px 0 #E75838}.c1 .button{background:#211F25;color:#F7CD47;text-transform:uppercase;font:900 26px "Noto Sans Display",Impact,sans-serif;letter-spacing:1px;padding:13px 20px;transform:skew(-5deg);text-align:center}.c1 .stamp{background:#E95C39;display:inline-block;color:#171D31;padding:4px 9px;font:800 12px monospace;transform:rotate(-2deg)} .c1 .stripe{background:repeating-linear-gradient(130deg,#1C3091 0 7px,#F2E6CB 7px 12px);height:20px}
.c1.open{background:#ED5639}.c1.open .mast{margin:24px 22px 0}.c1.open .title-main{font-size:90px;color:#171E2B;margin:73px 0 0 16px}.c1.open .title-secondary{font-size:96px;color:#F9EDCE;margin:11px 0 0 9px}.c1.open .title-wrap{transform:rotate(-4deg)}.c1.open .intro-art{position:absolute;bottom:78px;width:390px;height:312px}.c1.open .tagline{position:absolute;top:420px;left:224px;transform:rotate(6deg);width:145px;padding:10px;background:#F5E7CB;color:#171E28;font:800 italic 18px Georgia,serif}.c1.open .button{position:absolute;bottom:27px;left:32px;width:326px;font-size:26px;white-space:nowrap}.c1.open .corner-star{position:absolute;top:50px;right:18px;color:#F9DF69;font-size:74px}
.c1.game .mast{padding:20px 20px 12px;color:#1F2E7F}.c1.game .question{padding:21px 18px 21px;background:#F9EED9;border-top:12px solid #E95838}.c1.game .question h1{font:950 44px/0.93 "Noto Sans Display",Impact,sans-serif;letter-spacing:-1.7px;margin:3px 0 10px;max-width:345px;text-transform:uppercase}.c1.game .question em{font:italic 44px Georgia,serif;color:#E55C3A}.c1.game .question .micro{font-size:10px}.c1.game .mapbox{height:324px;border-top:7px solid #E9B845;border-bottom:7px solid #E9573A;overflow:hidden}.c1.game .mapbox .world{height:312px;object-fit:cover}.c1.game .toolbar{display:flex;justify-content:space-between;align-items:center;padding:14px 18px;font:800 13px monospace}.c1.game .toolbar strong{font:900 30px Impact,sans-serif;color:#D95138}.c1.game .button{margin:10px 20px 0}.c1.game .caption{padding:12px 20px;color:#555053;font:12px/1.4 Inter,Arial,sans-serif}
.c1.reveal{background:#1F2985;color:#FAE7BF}.c1.reveal .mast{padding:20px}.c1.reveal .headline{font:950 68px/.85 "Noto Sans Display",Impact,sans-serif;letter-spacing:-3px;text-transform:uppercase;padding:18px 16px 13px;transform:rotate(-3deg);text-shadow:4px 4px 0 #EC603C}.c1.reveal .mapbox{margin:10px 17px 0;border:6px solid #F0D14C;height:284px;overflow:hidden}.c1.reveal .mapbox svg{height:275px}.c1.reveal .legend{display:flex;gap:10px;margin:13px 18px 0;font-size:11px;font-weight:700;line-height:1.3}.c1.reveal .score{margin:15px 15px 0;background:#F2BA42;color:#1B2532;transform:rotate(-2deg);font:950 65px/1 "Noto Sans Display",Impact,sans-serif;padding:9px 13px}.c1.reveal .note{margin:14px 18px 0;font:15px/1.5 Inter,Arial,sans-serif}.c1.reveal .micro{margin:9px 18px 0;font-size:10px}
'''
CSS_C2='''
.c2{background:#264036;color:#E6F0CC;font-family:"IBM Plex Mono",monospace} .c2 .topbar{background:#172D27;padding:15px 18px;border-bottom:4px solid #EFB642;display:flex;justify-content:space-between;align-items:center;font-size:12px}.c2 .screw{width:13px;height:13px;border:2px solid #8FA18A;border-radius:50%;display:inline-block;background:linear-gradient(130deg,transparent 45%,#B6B99E 46% 54%,transparent 55%)}.c2 .face{margin:15px;border:3px solid #A2B298;background:#172F28;box-shadow:0 0 0 5px #23362D,0 0 0 6px #667663;padding:17px}.c2 .lcd{background:#C6C7A4;color:#182B26;border:5px inset #7D9984;padding:12px 10px;font-family:"IBM Plex Mono",monospace;box-shadow:inset 0 0 16px #5B7862}.c2 .hdr{font:850 54px/.94 "Noto Sans Display",Impact,sans-serif;letter-spacing:-1px}.c2 .button{background:#F2BA45;color:#202D25;border:4px solid #182E28;box-shadow:4px 4px 0 #D36538;text-align:center;padding:14px 15px;font:900 27px "Noto Sans Display",Impact,sans-serif;text-transform:uppercase;letter-spacing:1.4px}.c2 .micro{color:#F3C962;font-size:10px}.c2 .slots{display:flex;gap:9px}.c2 .slot{width:100%;height:12px;background:#111F1B;border:1px solid #829E87}.c2.open .masthead{padding:27px 18px 7px;color:#E7B655}.c2.open .label-top{font-size:12px;letter-spacing:3px;border-bottom:2px solid #829E87;padding-bottom:11px}.c2.open .sign{margin:34px 17px 0;background:#1B3129;border:2px solid #AEC09F;padding:27px 13px 23px;text-align:center}.c2.open .sign h1{font:900 63px/.9 "Noto Sans Display",Impact,sans-serif;letter-spacing:-1px;margin:0;color:#E6E1B8;transform:skew(-8deg)}.c2.open .screen-art{margin:25px 17px 0;padding:15px;background:#112C26;border:5px solid #5F7D63}.c2.open .screen-art .world{filter:sepia(.55);height:260px}.c2.open .button{margin:27px 32px 0}.c2.open .footer{margin:18px 21px;font-size:10px;letter-spacing:1px}
.c2.game .face{margin:12px 15px 8px;padding:13px}.c2.game .top-question{font:700 19px/1.2 "Noto Sans Display",sans-serif;letter-spacing:-.5px}.c2.game .lcd{margin:10px 0 0}.c2.game .mapbox{height:322px;background:#B9C3A4;overflow:hidden}.c2.game .mapbox .world{height:314px}.c2.game .readout{margin:4px 16px 0;background:#142C25;border:2px solid #7D997A;padding:12px}.c2.game .button{margin:11px 22px 0}.c2.game .micro{margin:12px 22px 0}
.c2.reveal .face{margin:18px 13px 0}.c2.reveal h1{font:850 47px/.95 "Noto Sans Display",Impact,sans-serif;margin:8px 0 14px;color:#F1C65A}.c2.reveal .mapbox{height:282px;overflow:hidden;border:4px solid #A9BBA5}.c2.reveal .mapbox .world{height:274px}.c2.reveal .score{font:900 60px/.95 "Noto Sans Display",Impact,sans-serif;color:#F6CB54;margin:16px 0 10px}.c2.reveal .legend{font:12px/1.7 "IBM Plex Mono",monospace;color:#DDE8CE}.c2.reveal .note{font:13px/1.55 "IBM Plex Mono",monospace;background:#172F28;padding:13px;margin-top:12px}.c2.reveal .micro{font-size:9px;margin-top:11px}
'''
CSS_C3='''
.c3{background:#1E2535;color:#F3DFBD;font-family:Georgia,serif} .c3 .top{display:flex;justify-content:space-between;padding:20px 22px;font:11px monospace;letter-spacing:1px;color:#ECC3A5}.c3 .sky{position:absolute;inset:0;background:radial-gradient(circle at 78% 18%,#8D4B51 0,transparent 23%),linear-gradient(145deg,#121D34,#3C293A 55%,#171D31)}.c3 .big{font-family:"Noto Sans Display",Impact,sans-serif;font-weight:900;font-stretch:condensed;letter-spacing:-2px;line-height:.82}.c3 .story-art{position:absolute;bottom:128px;width:390px;height:395px;overflow:hidden}.c3 .button{background:#E5A953;color:#241B2C;font:900 26px "Noto Sans Display",Impact,sans-serif;letter-spacing:1.5px;text-align:center;padding:16px}.c3.open h1{font-size:74px;margin:75px 0 0 19px;transform:rotate(-4deg)}.c3.open em{font:italic 28px Georgia,serif;display:block;margin:27px 0 0 31px;color:#E8BFA7}.c3.open .button{position:absolute;bottom:30px;left:20px;right:20px}.c3.open .stars{position:absolute;inset:0;background-image:radial-gradient(#EAB78E 1px,transparent 1.3px);background-size:51px 47px;opacity:.23}
.c3.game .paper{margin:12px 16px 0;background:#EAD5B7;color:#25283C;padding:18px 17px 16px;clip-path:polygon(0 0,100% 2%,98.5% 100%,2% 97%)}.c3.game .paper h1{font:900 37px/.97 "Noto Sans Display",Impact,sans-serif;margin:6px 0 10px}.c3.game .paper em{font-family:Georgia,serif;color:#A54B40}.c3.game .mapframe{margin:16px 16px 0;border:7px solid #CD8763;background:#241F34;box-shadow:0 0 0 2px #D5A875;overflow:hidden;height:314px}.c3.game .mapframe .world{height:300px}.c3.game .controls{display:flex;justify-content:space-between;margin:18px 24px 0;font:11px monospace;letter-spacing:1px}.c3.game .button{margin:14px 17px 0}.c3.game .micro{margin:15px 19px 0;font-size:10px;color:#EBC6A7}
.c3.reveal .statement{font:900 53px/.84 "Noto Sans Display",Impact,sans-serif;margin:33px 17px 14px;text-transform:uppercase;color:#E7B481;text-shadow:3px 3px 0 #923B45}.c3.reveal .mapframe{margin:17px 17px 0;border:6px solid #7E4F54;box-shadow:0 0 0 2px #B8876A;height:284px;overflow:hidden}.c3.reveal .mapframe .world{height:274px}.c3.reveal .score{font:900 66px "Noto Sans Display",Impact,sans-serif;letter-spacing:-1px;color:#F0C16E;padding:5px 23px}.c3.reveal .legend{font:11px monospace;color:#EEDCC6;margin:3px 20px}.c3.reveal .note{padding:12px 20px;font:15px/1.45 Georgia,serif}.c3.reveal .micro{margin:5px 20px;color:#DDAA90}
'''

def c1_content(screen):
    if screen=='opening':
        return '''<div class="mast"><span>THE COUNTER-ATLAS / 001</span><span>⊕ 2026</span></div><div class="corner-star">✳</div><div class="title-wrap"><h1 class="big title-main">INVISIBLE</h1><h1 class="big title-secondary">BORDERS</h1></div>'''+land_collage()+'''<div class="tagline">The maps we know are not the only ones.</div><div class="button">START EXPLORING ›</div>'''
    if screen=='gameplay':
        return f'''<div class="mast"><span>INVISIBLE BORDERS</span><span>01 / 05</span></div><section class="question"><span class="stamp">CALENDAR / FIELD NOTE 001</span><h1>Where does the week begin on <em>Sunday?</em></h1><div class="micro">SOURCE RULE · UNICODE CLDR 49 · DEFAULT CALENDAR DISPLAY</div></section><div class="mapbox">{map_svg('c1')}</div><div class="toolbar"><span><strong>04</strong> / 16 CLAIMED</span><span>↶ UNDO &nbsp; ◉ INSPECT</span></div><div class="button">LOCK THE MAP ↗</div><div class="caption">Tap marked places to claim or remove. Only the 16 eligible locations count.</div>'''
    return f'''<div class="mast"><span>INV/BOR · REVEAL</span><span>01 / 05</span></div><div class="headline">THE WORLD<br>DOESN'T<br>AGREE.</div><div class="mapbox">{map_svg('c1',True)}</div><div class="legend"><span>▧ Correct claim</span><span>▨ Missed place</span><span>✕ Extra claim</span></div><div class="score">802 <small style="font-size:23px">/ 1000</small></div><div class="note">A calendar setting is not a legal working-week rule. <b>Source: Unicode CLDR 49.</b></div><div class="micro">SIMULATED SCORE + SCHEMATIC ANSWER SHAPES FOR ART REVIEW ONLY</div>'''

def c2_content(screen):
    if screen=='opening':
        return f'''<div class="masthead"><div class="label-top">FIELD ENGINE / NO.01 &nbsp; ◉ &nbsp; 2026</div></div><div class="sign"><h1>INVISIBLE<br>BORDERS</h1><p class="micro">THE CARTOGRAPHIC DETECTOR</p></div><section class="screen-art">{map_svg('c2',False)}</section><div class="face" style="margin-top:9px;padding:12px"><div class="micro">DETECTION CHANNELS</div><div class="slots"><div class="slot"></div><div class="slot"></div><div class="slot"></div><div class="slot"></div></div><p style="font:12px/1.5 monospace;margin:8px 0 0">CULTURE / LANGUAGE / EVERYDAY LIFE</p></div><div class="button">ACTIVATE ATLAS ↗</div><div class="footer">MEASURE THE BORDERS THAT MAPS LEAVE OUT.</div>'''
    if screen=='gameplay':
        return f'''<div class="topbar"><span>IB–49 / FIELD SCANNER</span><span class="screw"></span><span>ROUND 01/05</span></div><div class="face"><div class="micro">◉ ACTIVE QUERY / WEEK DATA</div><div class="lcd"><div class="top-question">WHERE DOES THE CALENDAR WEEK BEGIN ON SUNDAY?</div><div style="font:11px monospace;margin-top:7px">Unicode CLDR 49 · default calendar display</div></div><div class="mapbox">{map_svg('c2')}</div></div><div class="readout"><div class="micro">SELECTION COUNTER / CALIBRATION</div>{knobs()}<div style="font:10px/1.2 monospace;margin-top:6px">TAP TO CLAIM · TAP AGAIN TO REMOVE · ↶ UNDO</div></div><div class="button">LOCK MAP &nbsp; ▸</div><div class="micro" style="text-align:center">16 MARKED LOCATIONS · NO TIMER</div>'''
    return f'''<div class="topbar"><span>IB–49 / ANALYSIS</span><span class="screw"></span><span>RESULT 01/05</span></div><div class="face"><div class="micro">DATA PLAYBACK / CLDR 49</div><h1>YOUR MAP,<br>MEASURED.</h1><div class="mapbox">{map_svg('c2',True)}</div><div class="score">802 <span style="font-size:23px">/1000</span></div><div class="legend">▣ CORRECT&nbsp;&nbsp; ▧ MISSED&nbsp;&nbsp; × EXTRA<br>↑ SELECTED LOCATIONS / EXACT STATUS</div><div class="note">Default calendar week start ≠ national labour law or individual habit. The 16 eligible places are scored.</div><div class="micro">SIMULATED SCORE / ILLUSTRATIVE MAP — NOT A FACTUAL REVEAL</div></div>'''

def city_svg():
    return '''<svg viewBox="0 0 390 400" width="390" height="400" aria-hidden="true"><defs><linearGradient id="skynight" x1="0" x2="0" y1="0" y2="1"><stop stop-color="#4A344A"/><stop offset="1" stop-color="#162038"/></linearGradient></defs><rect width="390" height="400" fill="url(#skynight)"/>
    <circle cx="310" cy="90" r="33" fill="#EDBE79" opacity=".9"/><path d="M0 160L31 133L50 151L50 91L102 91L110 141L154 124L154 87L207 87L220 137L253 110L299 110L299 74L340 74L360 133L390 115V400H0Z" fill="#4C3C48" stroke="#C08467" stroke-width="2"/>
    <path d="M0 226L30 190L70 195L73 144L129 144L139 203L198 183L222 144L260 160L278 214L330 179L390 178V400H0Z" fill="#403344" stroke="#B67B65" stroke-width="2"/>
    <g fill="#D79C6B">'''+''.join(f'<rect x="{x}" y="{y}" width="11" height="19" rx="1"/>' for x,y in [(25,226),(53,242),(100,177),(115,177),(162,223),(191,216),(233,204),(288,216),(317,219),(355,203),(37,275),(82,257),(180,270),(261,270),(343,262)])+'''</g>
    <path d="M-20 296 Q160 264 410 292" stroke="#AE6B59" stroke-width="13" fill="none"/><path d="M-20 355Q190 337 410 363" stroke="#9D6556" stroke-width="6" fill="none"/>
    <path d="M-10 294L10 264L209 249L238 279L234 336L-10 335Z" fill="#C75A47" stroke="#E6AF78" stroke-width="5"/>
    <path d="M12 267H201M14 304H230" stroke="#F2C190" stroke-width="3"/><g fill="#172A41" stroke="#E4B484" stroke-width="3"><rect x="24" y="276" width="46" height="42"/><rect x="75" y="276" width="44" height="42"/><rect x="126" y="274" width="44" height="43"/><rect x="178" y="272" width="37" height="45"/></g>
    <g fill="#241E2D" stroke="#E7BA86" stroke-width="3"><circle cx="46" cy="341" r="16"/><circle cx="198" cy="341" r="16"/></g><path d="M0 382H390" stroke="#D7A07B" stroke-width="2"/>
    </svg>'''

def c3_content(screen):
    if screen=='opening':
        return f'''<div class="sky"></div><div class="stars"></div><div class="top"><span>THE UNSEEN ATLAS</span><span>PLATE 001</span></div><h1 class="big">INVISIBLE<br>BORDERS</h1><em>Look beyond the familiar lines.</em><div class="story-art">{city_svg()}</div><div class="button">BEGIN THE JOURNEY →</div>'''
    if screen=='gameplay':
        return f'''<div class="sky"></div><div class="top"><span>INVISIBLE BORDERS</span><span>01 / 05</span></div><div class="paper"><div class="micro">FIELD NOTE / THE UNSEEN WEEK</div><h1>Where does the week begin on <em>Sunday?</em></h1><div style="font:12px/1.4 Georgia,serif;margin-top:8px">According to Unicode CLDR 49 calendar-display defaults.</div></div><div class="mapframe">{map_svg('c3')}</div><div class="controls"><span>04 / 16 CLAIMED</span><span>↶ UNDO &nbsp; ⊕ ZOOM</span></div><div class="button">LOCK THIS MAP →</div><div class="micro">TAP MARKED PLACES TO SELECT · SCHEMATIC MAP STUDY</div>'''
    return f'''<div class="sky"></div><div class="top"><span>FIELD NOTE / REVEAL</span><span>01 / 05</span></div><h1 class="statement">A DIFFERENT<br>WEEK,<br>A DIFFERENT<br>WORLD.</h1><div class="mapframe">{map_svg('c3',True)}</div><div class="score">802 <span style="font-size:22px">/ 1000</span></div><div class="legend">▧ CORRECT &nbsp;&nbsp; ▨ MISSED &nbsp;&nbsp; × EXTRA</div><div class="note">The start of the displayed calendar week depends on locale conventions—not necessarily the working week.</div><div class="micro">CLDR 49 · ILLUSTRATIVE RESULT MAP + SCORE</div>'''

configs={'C1_Ink_Riot':('c1',CSS_C1,c1_content,'c1_ink.png','.25','multiply'), 'C2_Printed_Instrument':('c2',CSS_C2,c2_content,'c2_paper.png','.34','soft-light'), 'C3_Night_Poster':('c3',CSS_C3,c3_content,'c3_gouache.png','.34','screen')}
for variant,(key,css,content_fn,texture,grain,blend) in configs.items():
    for screen in ('opening','gameplay','reveal'):
        p=OUT/f'{variant}__{screen}.html'
        p.write_text(BASE.format(variant=variant,screen=screen,key=key,screenClass={'opening':'open','gameplay':'game','reveal':'reveal'}[screen],css=css,content=content_fn(screen),texture=texture,grain=grain,blend=blend),encoding='utf-8')

# Gallery is a design review aid, not an app.
items=[]
for variant in configs:
    items.append(f'<section><header><h2>{variant.replace("_"," ")}</h2><p>OPENING / GAMEPLAY / REVEAL — 390 × 844 static HTML compositions</p></header><div class="row">'+''.join(f'<div class="frame"><iframe src="{variant}__{screen}.html" title="{variant} {screen}" scrolling="no"></iframe><div class="label">{screen.upper()}</div></div>' for screen in ('opening','gameplay','reveal'))+'</div></section>')
gallery='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Invisible Borders — Stage 4 Art Direction</title><style>*{box-sizing:border-box}body{font:16px/1.45 Inter,Arial,sans-serif;margin:0;background:#151921;color:#f5eadb}main{max-width:1340px;padding:40px 22px;margin:auto}h1{font:900 clamp(42px,7vw,92px)/.92 Impact,sans-serif;margin:0 0 12px}p{color:#c5bfba}.row{display:flex;gap:18px;overflow-x:auto;padding:10px 4px 30px}.frame{flex:none;width:390px}.frame iframe{width:390px;height:844px;border:0;background:white;display:block}.label{padding:12px;color:#a6acb7;font:12px monospace;letter-spacing:2px}section{margin:52px 0 70px}section header{border-top:1px solid #656a73;padding-top:25px}h2{font-size:28px;margin:0}.warning{max-width:800px;border-left:3px solid #E8AC52;padding:8px 20px;background:#222A30;margin-top:20px;color:#e5e1d8}</style></head><body><main><h1>INVISIBLE BORDERS<br>STAGE 4 / DESIGN LAB</h1><p>Three divergent subdirections within approved Direction C. Nine screen compositions, not an implemented game.</p><div class="warning">All maps and plotted answers are schematic, not geographic answer data. Scores are illustrative. The documented source-backed question concerns the default first day displayed on a calendar in Unicode CLDR 49, not actual workweek practice.</div>'''+''.join(items)+'''</main></body></html>'''
(OUT/'STAGE4_COMPARE.html').write_text(gallery,encoding='utf-8')
print('Created',len(list(OUT.glob('*.html'))),'HTML files and',len(list(ASSETS.glob('*.png'))),'texture assets')
