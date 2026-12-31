import sys,json,colorsys; sys.path.insert(0,'tools'); import films as F,pal
from PIL import Image,ImageDraw,ImageFont
L=[f for f in F.ALL if f in F.ID]; ft=ImageFont.load_default(13); W,H=196,330
def sw(im):
    im=im.convert('RGB').resize((80,120)).quantize(40,kmeans=3); p=im.getpalette(); cs=[]
    for n,i in im.getcolors():
        c=tuple(p[i*3:i*3+3]); h,l,s=colorsys.rgb_to_hls(*[x/255 for x in c]); cs.append((n**.45*((max(c)-min(c))/255+.08),c))
    out=[]
    for w,c in sorted(cs,reverse=True):
        if all(sum((a-b)**2 for a,b in zip(c,d))>1700 for d in out): out.append(c)
        if len(out)==8: break
    return out
for k in range(3):
    S=L[k*28:(k+1)*28]; O=Image.new('RGB',(W*10,H*3),'#111'); d=ImageDraw.Draw(O)
    for j,f in enumerate(S):
        x,y=j%10*W,j//10*H; m,*_=F.art(f); O.paste(m.resize((120,180)),(x,y)); d.text((x,y+184),f[:27],font=ft,fill='white')
        g=f'films/l/{F.ID[f]}'
        import os
        if os.path.exists(g): q=Image.open(g).convert('RGBA'); q.thumbnail((120,56)); O.paste('#777',(x,y+202,x+124,y+262)); O.paste(q,(x+2,y+204),q)
        for i,c in enumerate(sw(m)): d.rectangle((x+124,y+i*32,x+190,y+i*32+31),fill=c); d.text((x+126,y+i*32+9),'%02x%02x%02x'%c,font=ft,fill='white' if sum(c)<380 else 'black')
    O.save(f'films/see{k}.png')
