import sys; sys.path.insert(0,'tools')
import numpy as np
from PIL import Image,ImageDraw,ImageFont
SH=['#a8c3b4','#17110f','#f3e7cf','#6d0f2c','#14223a','#17110f','#f8b93d','#0f5d57','#e23b1e','#cfc4b2']; r=np.random.default_rng(2); FT='s3/t/bold.ttf'
def fit(f,w,h): a=Image.open(f); b=a.getchannel('A').point(lambda v:255 if v>150 else 0).getbbox(); m=40; b=(max(0,b[0]-m),max(0,b[1]-m),min(a.width,b[2]+m),min(a.height,b[3]+m)); a=a.crop(b); k=min(w/a.width,h/a.height); return a.resize((round(a.width*k),round(a.height*k)),Image.LANCZOS)
for part,ids in(('a',range(1,6)),('b',range(6,11))):
    o=Image.new('RGB',(1290,5*452)); d=ImageDraw.Draw(o)
    for q,i in enumerate(ids):
        y=q*452; d.rectangle((0,y,1290,y+452),fill=SH[i-1]); c=SH[i-1]; dark=sum(int(c[j:j+2],16) for j in(1,3,5))<330; d.text((36,y+26),str(i),font=ImageFont.truetype(FT,84),fill='#fff1d6' if dark else '#17110f')
        for j,k in enumerate(('cry','sleep','wreck')): a=fit(f'react10/{i:02d}-{k}.png',388,404); o.paste(a,(int(112+j*388+194-a.width/2),int(y+226-a.height/2)),a)
    n=np.asarray(o,np.float32); n*=1+r.standard_normal(n.shape[:2])[...,None]*.012; Image.fromarray(n.clip(0,255).astype('uint8')).save(f'react10/folha-{part}.jpg',quality=93)
