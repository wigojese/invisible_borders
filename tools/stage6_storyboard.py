from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'design/prototype/previews'
files=['00_intro_390.png','02_gameplay_390.png','04_round1_result_390.png','05_atlas_390.png']
labels=['01 / OPEN','02 / CLAIM','03 / REVEAL','04 / COLLECT']
W,H=1520,1090
out=Image.new('RGB',(W,H),'#EDE1C7')
d=ImageDraw.Draw(out)
try:
 f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf',24)
 title=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf',43)
except Exception:
 f=ImageFont.load_default();title=f
d.text((36,20),'INVISIBLE BORDERS / STAGE 06',font=title,fill='#20232A')
d.text((36,76),'C1 INK RIOT  ·  END-TO-END MOBILE UX  ·  REAL INTERACTION SCREENSHOTS',font=f,fill='#5C504A')
for i,(file,label) in enumerate(zip(files,labels)):
 img=Image.open(p/file).convert('RGB')
 iw=335
 ih=int(img.height*iw/img.width)
 if ih>860:
  scale=860/ih;iw=int(iw*scale);ih=860
 img=img.resize((iw,ih),Image.Resampling.LANCZOS)
 x=35+i*375+(335-iw)//2;y=157
 d.rectangle((35+i*375,145,35+i*375+346,1052),fill='#D5C6AA',outline='#20232A',width=2)
 out.paste(img,(x,y))
 d.text((43+i*375,1060),label,font=f,fill='#20232A')
out.save(p/'STAGE6_MOBILE_STORYBOARD.png',optimize=True)
print('Storyboard',p/'STAGE6_MOBILE_STORYBOARD.png')
