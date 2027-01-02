"""wider cardboard for My ratings on iPad and PC, with the recipe of tools/cardboard.py. Two pictures for every point.
front = a strip that repeats seamlessly (1200 x 160 pt); hole, strip (parcel tape) and ring lie on it as pieces of their own. → wide/src/img/r-*.webp"""
import numpy as np, math, os
from PIL import Image
O='wide/src/img/'; r=np.random.default_rng(11)
def noise(h,w,s,ax=1.,per=False): # per: seamless from left to right
    H,W=h*2,w if per else w*2; f=np.fft.fftfreq(H)[:,None]**2+(np.fft.rfftfreq(W)[None,:]*ax)**2; a=np.fft.irfft2(np.fft.rfft2(r.standard_normal((H,W)))*np.exp(-2*math.pi**2*s*s*f),(H,W))[:h,:w]; return a/(a.std()*2)
def blur(a,s):
    h,w=a.shape; p=int(s*4)+2; b=np.pad(a,((p,p),(p,p)),mode='wrap'); b[:p]=b[p]; b[-p:]=b[-p-1]; H,W=b.shape; f=np.fft.fftfreq(H)[:,None]**2+np.fft.rfftfreq(W)[None,:]**2; return np.fft.irfft2(np.fft.rfft2(b)*np.exp(-2*math.pi**2*s*s*f),(H,W))[p:p+h,p:p+w]
def kraft(h,w,base,v=1.,k=1.):
    n=lambda s,a=1.: noise(h,w,s*k,a,True)
    c=np.ones((h,w,3))*np.array(base,float); t=n(1.1,.35)*.030+n(5,.4)*.030+n(60)*.035
    yy,xx=np.mgrid[0:h,0:w]; t+=np.sin(xx*2*math.pi/20)*.012*v
    fib=(n(.8,.12)>1.25)*.09-(n(.8,.14)>1.35)*.10; return c*(1+t+blur(fib,.7))[...,None]
def save(c,n,a=None,q=78):
    c=np.clip(c,0,255).astype('uint8'); im=Image.fromarray(c) if a is None else Image.fromarray(np.dstack([c,np.clip(a*255,0,255).astype('uint8')]),'RGBA'); im.save(f'{O}r-{n}.webp',quality=q,method=6); print(n,im.size,os.path.getsize(f'{O}r-{n}.webp'))
rr=lambda x,y,w,hh,rad:(lambda dx,dy:np.hypot(np.maximum(dx,0),np.maximum(dy,0))+np.minimum(np.maximum(dx,dy),0)-rad)(np.abs(x)-w/2+rad,np.abs(y)-hh/2+rad)
W,h=2400,340; yy,xx=np.mgrid[0:h,0:W].astype(float)
# ---- the front
c=kraft(h,W,(201,146,82)); ed=18+noise(1,W,34,1,True)[0]*.9; top=yy<ed
wave=np.abs(yy-ed/2-np.sin(xx*2*math.pi/20)*4.6)<1.8; cut=np.ones((h,W,3))*np.array((150,98,48.)); cut[wave]=(214,164,102); cut[yy<2.5]=(232,188,128); cut[(yy>ed-3)&top]=(226,178,114); cut*=(1+noise(h,W,1.2,1,True)*.05)[...,None]
c=np.where(top[...,None],cut,c); c*=(1-np.clip(1-(yy-ed)/18,0,1)*(yy>=ed)*.20)[...,None]
fw=noise(1,W,80,1,True)[0]*1.4
for y0,s in((216,1.),(221,-.8)): c*=(1+s*np.exp(-((yy-y0-fw)/1.8)**2)*-.13)[...,None]
for _ in range(11):
    a=r.uniform(-.5,.5); px,py=r.uniform(220,W-220),r.uniform(50,310); d=(xx-px)*math.sin(a)-(yy-py)*math.cos(a); t=(xx-px)*math.cos(a)+(yy-py)*math.sin(a); L=r.uniform(50,190); k=np.clip(1-np.abs(t)/L,0,1)*(yy>ed); c*=(1+(np.exp(-(d/1.4)**2)*.13-np.exp(-((d-3)/2.2)**2)*.11)*k)[...,None]
rub=np.clip((noise(h,W,9,.6,True)-1.0)*2.2,0,1)*np.clip(noise(h,W,2,1,True)+.6,0,1)*(yy>ed); c=c*(1-rub[...,None]*.5)+np.array((236,200,150))*rub[...,None]*.5
save(c,'front',q=80)
# ---- the hole to carry it, 124 x 44 pt with room around it
h2,w2=104,272; yy,xx=np.mgrid[0:h2,0:w2].astype(float); d=rr(xx-136,yy-52,236,70,35)+noise(h2,w2,12)*.8; hole=np.clip(.5-d,0,1); wall=np.clip(.5+rr(xx-136,yy-45,236,70,35),0,1)*hole
ins=np.array((58,32,12.))*(1+noise(h2,w2,3)*.08)[...,None]*(.62+.38*np.clip((yy-20)/70,0,1))[...,None]; wv=np.array((222,174,112.))*(1-.25*(np.sin(xx*2*math.pi/20)>.3))[...,None]
c=ins*(1-wall[...,None])+wv*wall[...,None]; sh=np.exp(-np.clip(d,0,99)/4)*(d>0)*.20; sh*=np.clip(np.minimum(np.minimum(xx,w2-xx),np.minimum(yy,h2-yy))/8,0,1); A=hole+sh*(1-hole); save((c*hole[...,None]+np.array((70,36,8))*(sh*(1-hole))[...,None])/np.maximum(A,1e-6)[...,None],'hole',A,82)
# ---- parcel tape over the edge, 52 x 84 pt
h3,w3=188,124; yy,xx=np.mgrid[0:h3,0:w3].astype(float); lb=166+np.abs(((xx/6)%2)-1)*6+noise(1,w3,20)[0]*2; x0,x1=10,112; inn=(xx>x0+noise(h3,1,40)*1.3)&(xx<x1+noise(h3,1,40)*1.3)&(yy<lb); tp=np.clip(blur(np.pad(inn*1.,((8,8),(8,8)),mode='edge'),.7)[8:-8,8:-8],0,1)
sh=1+noise(h3,w3,26,.3)*.06+np.exp(-((xx-40-yy*.10)/13)**2)*.20+np.exp(-((xx-88)/4)**2)*.09+np.clip(noise(h3,w3,5)-1.05,0,1)*.2; col=np.array((206,146,70.))*sh[...,None]; save(col,'strip',tp*.80,82)
# ---- the inside: the back wall in the shade
W,h=1600,520; yy,xx=np.mgrid[0:h,0:W].astype(float); c=kraft(h,W,(116,74,34),1.6); c*=np.interp(yy,[0,8,50,230,520],[1.25,1.05,.88,.56,.34])[...,None]; c[:6]=np.array((214,164,102))*(1+noise(6,W,1.2,1,True)*.05)[...,None]; save(c,'inside',q=70)
# ---- an index card, 420 x 300 pt: the part behind the tab, as wide as it is needed (cut from the left)
w,h=840,620; yy,xx=np.mgrid[0:h,0:w].astype(float); c=np.ones((h,w,3))*np.array((243,231,206.))*(1+noise(h,w,1)*.02+noise(h,w,40)*.035)[...,None]; c*=(1+(noise(h,w,.8,.14)>1.5)*-.05)[...,None]
ln=(np.abs((yy-64)%44-22)<1.)&(yy>80); c[ln]=c[ln]*.45+np.array((120,168,196))*.55; rd=np.abs(yy-76)<1.3; c[rd]=c[rd]*.35+np.array((206,72,72))*.65; c[:3]=c[:3]*.4+np.array((255,250,236))*.6
for cx in(.22,.71):
    d=np.abs(xx-w*cx-noise(h,1,40)*2); c*=(1-np.exp(-(d/2)**2)*.05)[...,None]
save(c,'index',q=76)
# ---- the letter: a big sheet torn from a pad; its edges keep their size (border-image), 520 x 420 pt
w,h=1040,840; yy,xx=np.mgrid[0:h,0:w].astype(float); foot=h-40+noise(1,w,14)[0]*7+noise(1,w,3)[0]*2.6; c=np.ones((h,w,3))*np.array((255,244,220.))*(1+noise(h,w,1)*.016+noise(h,w,80)*.024)[...,None]
fo=np.exp(-((xx-w*.52-noise(h,1,60)*2)/3)**2)*.05; c*=(1+fo-np.roll(fo,5,1)*1.5)[...,None]; fo=np.exp(-((yy-h*.47-noise(1,w,60)*2)/3)**2)*.045; c*=(1+fo-np.roll(fo,5,0)*1.5)[...,None]
a=np.clip(foot-yy,0,1)*np.clip(xx-8-np.abs(noise(h,1,7)),0,1)*np.clip(w-14-xx-np.abs(noise(h,1,7)),0,1)*np.clip(yy-8,0,1); fb=np.clip(1-(foot-yy)/11,0,1)*a; c=c*(1-fb[...,None])+np.array((255,252,244))*fb[...,None]; c*=(1-np.exp(-((foot-yy-13)/4.5)**2)*.10)[...,None]
s=np.clip(blur(np.roll(a,(10,6),(0,1)),7),0,1)*.40; s*=np.clip(np.minimum(np.minimum(xx,w-1-xx),h-1-yy)/8,0,1); A=a+s*(1-a); save((c*a[...,None]+np.array((20,8,0))*(s*(1-a))[...,None])/np.maximum(A,1e-6)[...,None],'letter',A,80)
# ---- the two movies with pages of their own: poster in full size, and the scene for the back
i=Image.open('assets/dcab9638_3e881d1b.jpeg').convert('RGB'); i.resize((860,round(i.height*860/i.width)),Image.LANCZOS).save(O+'r-the-odyssey.webp',quality=78,method=6)
i=Image.open('assets/501ab8a7_b277bd04.png').convert('RGB'); i.save(O+'r-the-debut.webp',quality=78,method=6)
i=Image.open('assets/52451d11_71b72545.png').convert('RGB'); i.crop((430,0,1510,1080)).resize((800,800),Image.LANCZOS).save(O+'r-the-debut-still.webp',quality=78,method=6)
o=Image.new('RGB',(2400,1900),'#2b7fb8'); y=0
for n,x in(('front',0),('inside',0),('index',0),('hole',900),('strip',1200)):
    i=Image.open(f'{O}r-{n}.webp').convert('RGBA'); o.paste(i,(x,y),i); y+=i.height+6 if n in('front','inside') else 0
i=Image.open(f'{O}r-letter.webp'); o.paste(i,(1350,y),i); o.save('wide/out-ratings/box.jpg')
