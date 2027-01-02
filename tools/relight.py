"""More light for a finished picture, without making it new: the tape gets its own light (mask from tools/tape_mask.py), the rest a little.
light(im, scene, slug of the poster, x0, y0, W, H): im may be a piece of the picture that starts at x0,y0"""
import numpy as np,functools
from PIL import Image,ImageFilter
lin=lambda v: np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4); srgb=lambda v: np.where(v<=.0031308,v*12.92,1.055*np.clip(v,0,None)**(1/2.4)-.055); Lw=np.array([.2126,.7152,.0722])
@functools.lru_cache(None)
def mask(n):
    m=Image.open(f's3/mask/{n}.png').convert('RGB').split(); t=m[0].filter(ImageFilter.MedianFilter(3)).resize((1080,1920),3).filter(ImageFilter.GaussianBlur(3)); k=m[1].filter(ImageFilter.MedianFilter(3)).resize((1080,1920),3).filter(ImageFilter.GaussianBlur(3)); return np.asarray(t).astype(np.float32)/255,np.asarray(k).astype(np.float32)/255
@functools.lru_cache(None)
def gain(n,f,sl,want=1.02,most=2.3):
    "how much light the cover lacks beside the real poster"
    a=np.asarray(Image.open(f).convert('RGB').resize((1080,1920))).astype(np.float32)/255; t,_=mask(n); ys,xs=np.where(t>.5); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max(); box=(slice(int(y0+(y1-y0)*.08),int(y0+(y1-y0)*.80)),slice(int(x0+(x1-x0)*.34),int(x0+(x1-x0)*.86))) if n!='o1' else (slice(int(y0+(y1-y0)*.08),int(y0+(y1-y0)*.80)),slice(int(x0+(x1-x0)*.14),int(x0+(x1-x0)*.66)))
    p=Image.open(f's3/t/{sl}-f.png').convert('RGB'); w,h=p.size; p=np.asarray(p.crop((int(w*.10),int(h*.08),int(w*.90),int(h*.80))).resize((400,560))).astype(np.float32)/255; st=lambda v: np.mean([np.percentile(v,q) for q in(50,75,92)]); P=st(p@Lw); B=a[box][t[box]>.5]; g=1.
    while g<most and st(np.clip(srgb(curve(lin(B),g)),0,1)@Lw)<P*want: g+=.02
    return round(g,2),round(float(st(B@Lw)/P),2)
def curve(v,g): # brighter, and the brightest parts do not burn
    return v*g/(1+np.maximum(0,v@Lw)[...,None]*(g-1)*.50)
REST=dict(o3=1.0,o2=1.05,w2=1.30,o4=1.45,o1=1.28,o5=1.45,p2=1.22,p3=1.40); WANT=dict(o2=.90)
def light(im,n,f,sl,x0=0,y0=0):
    rest=REST.get(n,1.15); g,_=gain(n,f,sl,WANT.get(n,1.02)); g=max(g,rest); t,k=mask(n); w,h=im.size; t,k=(q[y0:y0+h,x0:x0+w] for q in(t,k)); G=(rest+(g-rest)*t)*(1-k)+k*min(1.14,max(1,rest)); v=lin(np.asarray(im.convert('RGB')).astype(np.float32)/255); L=np.maximum(0,v@Lw); out=v*(G/(1+L*(G-1)*.50))[...,None]; return Image.fromarray((np.clip(srgb(out),0,1)*255+.5).astype('uint8'))
if __name__=='__main__':
    import sys; S=[a.split('=') for a in sys.argv[1:]]; o=Image.new('RGB',(len(S)*300,1070),'#222')
    for i,(n,sl) in enumerate(S): a=Image.open(f's3/F-{n}.png').convert('RGB'); b=light(a,n,f's3/F-{n}.png',sl); print(n,sl,'gain',gain(n,f's3/F-{n}.png',sl)); o.paste(a.resize((296,526),3),(i*300,2)); o.paste(b.resize((296,526),3),(i*300,538))
    o.save('tr/relight.jpg',quality=92)
