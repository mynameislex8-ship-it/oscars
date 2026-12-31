"""the five trophies in one drawing: the real shapes, cut into a few flat paper tones with one ink outline -> home/dr-*.webp"""
import numpy as np,sys
from PIL import Image
from scipy.ndimage import gaussian_filter as GF,median_filter as MF,zoom,binary_dilation,binary_erosion,label,binary_fill_holes as BF
H=1400
def load(p):
    i=Image.open(p).convert('RGBA'); a=np.array(i).astype(float)
    if p.endswith('real.webp'):  # white paper behind it
        m=a[...,:3].min(2); w=m>236; L,n=label(w); keep=np.zeros_like(w)
        ed=set(np.unique(np.r_[L[0],L[-1],L[:,0],L[:,-1]]))-{0}; sz=np.bincount(L.ravel()); hh,ww=w.shape
        for k in range(1,n+1):
            if k in ed: keep|=L==k; continue
            if sz[k]>900:
                yy,xx=np.where(L==k)
                if .24*hh<yy.mean()<.31*hh and .41*ww<xx.mean()<.48*ww: keep|=L==k   # the one open eye
        a[...,3]=np.where(keep,0,255)
    s=Image.fromarray(a.astype(np.uint8)); s=s.crop(s.getchannel('A').point(lambda v:255*(v>90)).getbbox()); s=s.resize((round(s.width*H/s.height),H),Image.LANCZOS); a=np.array(s).astype(float); P=40
    return np.pad(a,((P,P),(P,P),(0,0)))
rgb=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],float)
GOLD=['#7a4a12','#c08a2c','#e6bd55','#f9e6a6']; INK='#1d1420'
STONE=['#15121c','#2a2433','#4a4256','#8d8398']
PAL={'os':(GOLD,.885-.11),'gg':(GOLD,None),'ba':(GOLD,.69),'ac':(['#17352f','#33655a','#5f9685','#b9d9c4'],.755),'cc':(['#4a7594','#86b0c9','#bfdbe8','#f4fbfd'],.79)}
SRC={'os':'home/oscar.webp','gg':'home/globe.webp','ba':'tr/bafta-real.webp','ac':'home/actor.webp','cc':'home/critics.webp'}
def draw(k,det):
    a=load(SRC[k]); al=GF(a[...,3]/255,3)>.5; al=al if k=='ba' else (BF(al) if k=='gg' else al); L=a[...,:3]@[.3,.59,.11]; pal,cut=PAL[k]; h=L.shape[0]; y=np.arange(h)[:,None]*np.ones_like(L)
    m=al.astype(float); q=lambda s:GF(L*m,s)/np.maximum(GF(m,s),1e-3)
    body=np.ones_like(al) if cut is None else y<40+cut*H
    g=MF(q(det)[::2,::2],7); g=zoom(g,2,order=1)[:h,:L.shape[1]]; g=GF(np.pad(g,((0,h-g.shape[0]),(0,L.shape[1]-g.shape[1])),mode='edge'),det*.8)
    o=np.zeros((*al.shape,3)); gs=GF(g,3 if k in('os','cc') else 12)
    for part,pl,qs in((body&al,pal,(.22,.52,.84)),(~body&al,STONE,(.35,.78,.95))):
        if not part.any(): continue
        v=gs if pl is STONE else g; t=np.quantile(v[part],qs); i=(v[...,None]>t).sum(2)
        for n in range(4):  # little crumbs of paper are swept away
            Z,c=label(i==n); sz=np.bincount(Z.ravel()); small=sz[Z]<(260 if k!='ba' else 420); small&=i==n; i=np.where(small,np.clip(np.round(GF(i.astype(float),9)),0,3).astype(int),i)
        cl=np.stack([GF((i==n).astype(float),2.2) for n in range(4)]).argmax(0); C=np.array([rgb(x) for x in pl]); o=np.where(part[...,None],C[cl],o)
        # a thin ink line where the darkest paper meets the rest
    if k=='ac':
        xs=np.where(al[int(40+.9*H)])[0]; x0,x1=xs[0],xs[-1]; X=np.arange(L.shape[1])[None]*np.ones_like(L); pt=(X>x0+.09*(x1-x0))&(X<x1-.09*(x1-x0))&(y>40+.82*H)&(y<40+.945*H); o[pt]=rgb(GOLD[2]); o[pt&(X>x0+.62*(x1-x0))]=rgb(GOLD[1]); 
        for e in(.862,.885,.908): o[pt&(np.abs(y-40-e*H)<3.4)&(X>x0+.2*(x1-x0))&(X<x1-.2*(x1-x0))]=rgb(GOLD[0])
    if k=='ba':
        xs=np.where(al[int(40+.9*H)])[0]; x0,x1=xs[0],xs[-1]; X=np.arange(L.shape[1])[None]*np.ones_like(L); b=al&(y>40+.70*H); u=(X-x0)/(x1-x0); o[b]=rgb(STONE[1]); o[b&(u>.72)]=rgb(STONE[0]); o[b&(y<40+.715*H)]=rgb(STONE[3])
        for q0,sl in((.12,.9),(.34,-.6),(.02,-1.1)): o[b&(y>40+.715*H)&(np.abs((y-40)/H-.74-q0*.6-(u-.5)*.12*sl-.012*np.sin(u*9+q0*30))<.0022)]=rgb(STONE[2])
    line=binary_dilation(al,iterations=11)&~binary_erosion(al,iterations=2); 
    if cut is not None: line|=(np.abs(y-(40+cut*H))<4)&al
    o=np.where(line[...,None],rgb(INK),o); A=binary_dilation(al,iterations=11).astype(float)
    r=Image.fromarray(np.dstack([np.clip(o,0,255),A*255]).astype(np.uint8)); r=r.crop(r.getchannel('A').getbbox()); r=r.convert('RGBa').resize((round(r.width*480/r.height),480),Image.LANCZOS).convert('RGBA'); r.save(f'home/dr-{k}.webp',quality=90); return r
if __name__=='__main__':
    S=[draw(k,d) for k,d in(('os',4),('gg',3.4),('cc',3),('ba',4),('ac',4))]; o=Image.new('RGB',(sum(s.width for s in S)*1+140,980),'#c33c6a'); x=20
    for s in S: o.paste(s,(x,10),s); z=s.resize((round(s.width*224/480),224),Image.LANCZOS); o.paste(z,(x,560),z); z=s.resize((round(s.width*80/480),80),Image.LANCZOS); o.paste(z,(x,860),z); x+=s.width+20
    o.save('tr/z.jpg')
