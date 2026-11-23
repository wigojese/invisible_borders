"""Original reproducible editorial illustrations for Stage 12.
No external reference imagery or fonts distributed; rasterize vector compositions with baked grain.
"""
from pathlib import Path
from PIL import Image
import cairosvg, numpy as np, io, math, random
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'public/art';OUT.mkdir(parents=True,exist_ok=True)
W,H=1280,680
rng=random.Random(72)

def city():
    a=['''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="680" viewBox="0 0 1280 680"><defs>
      <linearGradient id="sky" x2=".1" y2="1"><stop stop-color="#19264E"/><stop offset=".65" stop-color="#253C63"/><stop offset="1" stop-color="#754947"/></linearGradient>
      <linearGradient id="paint" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ED6D4F"/><stop offset="1" stop-color="#B34D3D"/></linearGradient>
      <pattern id="hatch" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(21)"><path d="M2 0V12" stroke="#242035" stroke-opacity=".27" stroke-width="3"/></pattern>
      <pattern id="windows" width="44" height="65" patternUnits="userSpaceOnUse"><rect x="8" y="11" width="17" height="28" fill="#EDA958" stroke="#312E39" stroke-width="3"/><path d="M16 11V39 M8 24H25" stroke="#564B46" stroke-width="2"/></pattern>
      </defs><rect width="1280" height="680" fill="url(#sky)"/>
      <circle cx="928" cy="130" r="83" fill="#F5CD78"/><path d="M892 61Q971 110 904 200" fill="none" stroke="#F7E8C7" stroke-width="5" opacity=".5"/>
      <g stroke="#DCA8A2" stroke-width="3" stroke-opacity=".38" fill="none"><path d="M0 110Q280 30 540 119T1280 90"/><path d="M0 140Q300 60 550 150T1280 132"/></g>''']
    for j in range(55):
        x=rng.randrange(8,W);y=rng.randrange(20,320);r=rng.choice([1,2,3]);
        a.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{rng.choice(["#F7E9CA","#F0B564","#DF7E78"])}" opacity=".{rng.randrange(35,90)}"/>')
    # silhouetted high architecture behind main strip
    for i,(x,w,h,c) in enumerate([(0,105,280,'#263046'),(80,115,370,'#4E394A'),(186,132,320,'#503E4D'),(294,130,435,'#62444C'),(403,170,350,'#344455'),(575,130,460,'#794B44'),(692,134,380,'#405364'),(813,118,430,'#69494B'),(928,161,330,'#4F4950'),(1074,122,395,'#64484B'),(1175,110,300,'#3F4250')]):
        top=610-h
        roof=f'M{x},{top}L{x+w*.25},{top-22}L{x+w*.6},{top-10}L{x+w},{top}L{x+w},620H{x}Z'
        a.append(f'<path d="{roof}" fill="{c}" stroke="#242733" stroke-width="5"/>')
        if i%3==0:a.append(f'<path d="M{x+w*.4},{top-14}V{top-75}" stroke="#242733" stroke-width="11"/>')
        for rr in range(int(h//68)):
            for cc in range(int(w//37)):
                xx=x+16+cc*36;yy=top+28+rr*61
                if rng.random()>.25:
                    a.append(f'<rect x="{xx}" y="{yy}" width="15" height="27" fill="{rng.choice(["#F7BE66","#DA7551","#2B3341"])}" stroke="#2C2B34" stroke-width="2"/>')
    a.append('''<path d="M0 562Q320 531 560 574T1280 551V680H0Z" fill="#242B49"/><path d="M-20 579Q323 530 623 604T1300 555" fill="none" stroke="#C18A6D" stroke-width="7"/>
     <g fill="none" stroke="#EEE0CA" stroke-width="3"><path d="M0 239Q451 175 1280 230"/><path d="M0 250Q502 191 1280 242"/><path d="M365 234V370M760 226V374M1090 228V353"/></g>
     <!-- tram body intentionally stylized, not a depiction of an actual place -->
     <g transform="translate(420 375)">
        <path d="M-25 70Q-15 9 68 5L446 9Q486 13 506 63L506 181Q482 207 444 205H4Q-22 195-25 162Z" fill="url(#paint)" stroke="#22283B" stroke-width="13"/>
        <path d="M4 25H446Q480 36 482 74L484 112H-4Z" fill="#D59D58" stroke="#232839" stroke-width="7"/>
        <g fill="#172E4F" stroke="#E5BC73" stroke-width="7"><path d="M20 37H96V112H20Z"/><path d="M109 37H184V112H109Z"/><path d="M197 37H275V112H197Z"/><path d="M289 37H359V112H289Z"/><path d="M372 37H447V112H372Z"/></g>
        <path d="M274 113V196M360 113V196" stroke="#EFBC74" stroke-width="8"/><path d="M-4 142H480" stroke="#E6BC78" stroke-width="7"/>
        <circle cx="84" cy="207" r="26" fill="#253044" stroke="#EBCB91" stroke-width="10"/><circle cx="402" cy="207" r="26" fill="#253044" stroke="#EBCB91" stroke-width="10"/>
        <circle cx="479" cy="152" r="17" fill="#F7EAB6"/><path d="M-12 164L-36 187" stroke="#F6D78B" stroke-width="5"/>
        <path d="M235 4L255 -50L341 -49" fill="none" stroke="#D9C3B5" stroke-width="7"/><text x="34" y="167" fill="#F7ECD6" font-size="33" font-family="DejaVu Sans" font-weight="bold">THE UNSEEN LINE</text>
     </g>
     <g fill="none" stroke="#F2CD79" stroke-width="5" stroke-dasharray="8 15"><path d="M42 508Q270 356 540 316T1201 437"/></g>
     <g transform="translate(72 406)"><circle cx="40" cy="42" r="25" fill="#E5BEB1" stroke="#282B42" stroke-width="7"/><path d="M25 75Q-4 90 8 176L88 176Q107 77 54 72" fill="#4C7B7B" stroke="#292D42" stroke-width="7"/><path d="M40 15Q4 29 13 46Q49 5 68 42L64 13" fill="#252B44"/><path d="M20 175L4 230M70 175L90 230" stroke="#252B44" stroke-width="12"/><path d="M70 100L127 85" stroke="#E5BEB1" stroke-width="13"/></g>
     <g><rect x="996" y="353" width="210" height="90" transform="rotate(-7 1098 400)" fill="#EBC87F" stroke="#292637" stroke-width="6"/><text x="1015" y="396" transform="rotate(-7 1098 400)" fill="#2B303D" font-family="DejaVu Sans" font-weight="bold" font-size="24">RECORD 017</text><path d="M1032 412h148" stroke="#C65344" stroke-width="5"/></g>
     <g stroke="#F4CE84" fill="none"><circle cx="1140" cy="151" r="82" stroke-width="4" stroke-dasharray="7 9"/><circle cx="1140" cy="151" r="24" stroke-width="3"/><path d="M1040 151h200 M1140 51v200" stroke-width="2"/></g>
     <path d="M0 666Q350 612 697 654T1280 615" stroke="#E58A5C" stroke-width="23" opacity=".58" fill="none"/></svg>''')
    return ''.join(a)

def terrain():
    a=['''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="680" viewBox="0 0 1280 680"><defs>
      <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#93C0C7"/><stop offset="1" stop-color="#EAD79A"/></linearGradient>
      <pattern id="h" width="13" height="13" patternUnits="userSpaceOnUse" patternTransform="rotate(24)"><path d="M0 2H13" stroke="#7B4947" stroke-width="2" opacity=".25"/></pattern>
      </defs><rect width="1280" height="680" fill="url(#sky)"/>
      <circle cx="965" cy="149" r="119" fill="#FAE19B" opacity=".9"/>
      <path d="M0 105Q117 15 287 109T620 116Q788 22 940 104T1280 80" fill="none" stroke="#E1AA81" stroke-width="17" opacity=".45"/>
      <path d="M0 245Q260 96 486 228Q675 85 921 225Q1110 126 1280 210V680H0Z" fill="#CF8363"/>
      <path d="M0 306Q260 182 500 306T915 286Q1103 206 1280 298V680H0Z" fill="#8E9D86"/>
      <path d="M0 406Q280 258 555 432T1280 358V680H0Z" fill="#E2B050"/>
      <path d="M0 485Q182 420 410 496T867 462Q1101 390 1280 493V680H0Z" fill="#B96855"/>
      <path d="M0 575Q310 480 605 572T1280 535V680H0Z" fill="#D99658"/>
      <path d="M0 465Q225 405 417 462T890 452Q1060 389 1280 447" fill="none" stroke="#EFD08B" stroke-width="15"/>
      <path d="M0 566Q284 480 603 562T1280 536" fill="none" stroke="#763E47" stroke-width="5" stroke-dasharray="14 11"/>
      <path d="M105 370Q300 295 488 351Q655 408 854 320Q1020 273 1177 355" fill="none" stroke="#F4E4B6" stroke-width="7" stroke-dasharray="6 24"/>
      <path d="M170 195C250 158 355 166 400 206M520 188Q647 118 785 200" fill="none" stroke="#F4E4B6" stroke-width="7"/>
      <g stroke="#634846" stroke-width="5" fill="#45736B"><path d="M84 430L65 335 42 352 65 314 85 339 104 305 125 352 105 331Z"/><path d="M1100 470L1077 337 1045 359 1079 309 1102 334 1131 309 1164 363 1132 341Z"/><path d="M1210 508L1197 403 1171 414 1194 378 1216 392 1242 366 1260 424 1239 407Z"/></g>
      <g stroke="#6D4B46" stroke-width="2" fill="none">''']
    for _ in range(85):
        x=rng.randrange(5,1250);y=rng.randrange(320,657)
        width=rng.randrange(14,40)
        a.append(f'<path d="M{x} {y}q{width//2} {-rng.randrange(2,10)} {width} -1" opacity=".{rng.randrange(18,70)}"/>')
    a.append('''</g><g transform="translate(530 350) rotate(-9)"><rect x="0" y="0" width="235" height="152" fill="#F0E6C6" stroke="#6B4742" stroke-width="8"/><path d="M14 30H215M18 55H209M17 80H206M17 105H211" stroke="#CE9D68" stroke-width="3"/><circle cx="75" cy="65" r="36" stroke="#B45244" stroke-width="6" fill="none"/><path d="M75 30V100M41 65H110" stroke="#B45244" stroke-width="3"/><text x="133" y="50" font-family="DejaVu Sans" font-size="18" font-weight="bold" fill="#68413A">ATLAS</text><text x="133" y="73" font-family="DejaVu Sans" font-size="16" fill="#68413A">PLATE 05</text></g>
      <path d="M80 305L89 258 113 251 131 288 162 281 190 313" fill="none" stroke="#F3E4BC" stroke-width="6"/>
      <path d="M945 295Q1080 240 1210 307" fill="none" stroke="#EDDFBB" stroke-width="10"/>
      <path d="M630 265Q745 210 855 270" fill="none" stroke="#B05248" stroke-width="10" stroke-dasharray="5 16"/>
      <g fill="#2E5358"><circle cx="295" cy="452" r="7"/><circle cx="367" cy="475" r="6"/><circle cx="440" cy="455" r="5"/></g>
      <g stroke="#F3E9CB" stroke-width="4" fill="none"><circle cx="994" cy="165" r="151" stroke-dasharray="7 10"/><path d="M844 165H1144M994 15V315" stroke-dasharray="5 14"/></g></svg>''')
    return ''.join(a)

def paint(source,filename,seed):
    svg=source().encode('utf-8')
    (OUT/(filename+'.svg')).write_bytes(svg)
    png=cairosvg.svg2png(bytestring=svg,output_width=W,output_height=H)
    im=Image.open(io.BytesIO(png)).convert('RGB');arr=np.asarray(im,dtype=np.float32)
    np_rng=np.random.default_rng(seed)
    # Printed surface: spatially correlated pigment and tiny dry-brush pits.
    fine=np_rng.normal(0,4.3,size=(H,W,1)).astype('float32')
    low=Image.fromarray(np_rng.integers(0,256,size=(70,130),dtype=np.uint8),'L').resize((W,H),Image.Resampling.BICUBIC)
    coarse=((np.asarray(low,dtype='float32')[:,:,None]-128)/128)*4.5
    arr=np.clip(arr+fine+coarse,0,255).astype('uint8')
    final=Image.fromarray(arr,'RGB')
    path=OUT/(filename+'.webp');final.save(path,'WEBP',quality=80,method=6)
    return path
for f,n,s in [(city,'stage12_city_tram',12),(terrain,'stage12_landscape',17)]:
 p=paint(f,n,s);print(p,p.stat().st_size)
