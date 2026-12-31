"every film's lettering on its page colour: left the original, right what the app shows -> films/lg-0.. .png"
import sys,json,io,base64,os; sys.path.insert(0,'tools'); import films as F
from PIL import Image,ImageDraw
L=[]
for f in F.ALL:
    if f not in F.ID: continue
    j=json.load(open(f'{F.O}/{F.SL[f]}.json')); bg=F.CACHE[f]['L']['bg']; q=f'films/l/{F.ID[f]}'
    a=Image.open(q).convert('RGBA') if os.path.exists(q) else None; b=Image.open(io.BytesIO(base64.b64decode(j['logo'].split(',')[1]))).convert('RGBA') if j['logo'] else None
    if a or b: L.append((f,bg,a,b))
W,H,C=230,96,4
for n in range(0,len(L),40):
    P=L[n:n+40]; O=Image.new('RGB',(C*(2*W+8),(-(-len(P)//C))*(H+18)),'#000'); d=ImageDraw.Draw(O)
    for i,(f,bg,a,b) in enumerate(P):
        x,y=i%C*(2*W+8),i//C*(H+18); d.rectangle((x,y+14,x+2*W,y+14+H),fill=bg); d.text((x+2,y+1),f'{n+i} {f[:46]}',fill='#fff')
        for k,im in enumerate((a,b)):
            if im is None: continue
            im=im.copy(); im.thumbnail((W-16,H-12)); O.paste(im,(x+k*W+(W-im.width)//2,y+14+(H-im.height)//2),im)
    O.save(f'films/lg-{n//40}.png')
print(len(L))
