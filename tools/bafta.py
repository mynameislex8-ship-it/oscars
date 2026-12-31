"the BAFTA mask, modelled as a relief and lit like the other trophies -> home/bafta.webp; and the Actor statue cut out cleanly -> home/actor.webp"
import numpy as np
from PIL import Image,ImageFilter
H,W=1000,800; y,x=np.mgrid[0:H,0:W].astype(float); X=(x-W/2)/300; Y=(y-400)/360
g=lambda cx,cy,sx,sy,r=0:np.exp(-((((X-cx)*np.cos(r)+(Y-cy)*np.sin(r))/sx)**2+((-(X-cx)*np.sin(r)+(Y-cy)*np.cos(r))/sy)**2))
hw=np.where(Y<0,1-.10*np.clip(-Y-.55,0,1)**1.2*4,1-.62*np.clip(Y,0,1.1)**1.9); R=(np.abs(X)/np.maximum(hw,.05))**2.5+np.where(Y<0,(-Y/.98)**5,(Y/1.06)**6); face=R<1
h=np.sqrt(np.clip(1-R,0,1))**.75*.62
h+=.15*g(0,-.02,.10,.34)+.10*g(0,.2,.13,.09)+.05*g(-.13,.23,.07,.06)+.05*g(.13,.23,.07,.06)            # nose
for s in(-1,1): h+=.10*g(s*.42,-.36,.26,.055,s*.12)+.07*g(s*.48,.2,.24,.2)-.10*g(s*.4,-.15,.25,.12)+.03*g(s*.4,-.02,.22,.04)  # brow, cheek, socket
h+=.06*g(0,.44,.24,.035)+.07*g(0,.66,.2,.045)+.08*g(0,.86,.16,.1)+.03*g(0,-.62,.5,.2)
eye=lambda s:(((X-s*.4)/.21)**2+((Y+.13+.10*((X-s*.4)/.21)**2*0)/np.where(Y<-.13,.105,.065))**2)<1
mo=((X/.34)**2+((Y-.54+.10*(X/.34)**2)/.075)**2)<1
hole=(eye(-1)|eye(1)|mo)&face
from scipy.ndimage import gaussian_filter as GF
sm=lambda a,r:GF(a.astype(float),r)
h=sm(h,4); gy,gx=np.gradient(h*300); n=np.dstack([-gx,-gy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2)[...,None]
L=lambda v:np.clip((n*(np.array(v)/np.linalg.norm(v))).sum(2),0,1)
d=.16+.74*L((-.55,-.6,.75))+.22*L((.9,.1,.4)); refl=2*n[...,2:3]*n-np.array([0,0,1]); ry=refl[...,1]; env=np.exp(-((ry+.52)/.13)**2)*.5+np.exp(-((refl[...,0]-.72)/.12)**2)*.32
sp=L((-.42,-.52,1))**38*.75; v=np.clip(d,0,1.1)
ramp=np.array([[34,14,5],[104,54,18],[186,114,46],[236,178,98],[255,232,178]],float); t=np.clip(v*3.6,0,3.999); i=t.astype(int); f=(t-i)[...,None]; c=ramp[i]*(1-f)+ramp[i+1]*f; c+=(env+sp)[...,None]*np.array([255,226,170])*.62
sh=sm(hole.astype(float),7); c=np.where(hole[...,None],np.array([30,12,5])+18*(Y[...,None]>0),c*(1-.35*np.clip(sh,0,1))[...,None]); a=sm(face.astype(float),1)
# the stand
for (x0,x1,y0,y1) in((370,430,740,850),(255,545,850,985)):
    m=(x>x0)&(x<x1)&(y>=y0)&(y<y1); u=(x-x0)/(x1-x0); k=(26+70*np.exp(-((u-.24)/.10)**2)+26*np.exp(-((u-.82)/.06)**2)+30*(y-y0<5))[...,None]; m&=~face; c=np.where(m[...,None],k*np.array([1,.93,.88]),c); a=np.maximum(a,m)
o=Image.fromarray(np.dstack([np.clip(c,0,255),a*255]).astype(np.uint8)); o=o.crop(o.getchannel('A').point(lambda q:255*(q>30)).getbbox()); o=o.resize((round(o.width*480/o.height),480),Image.LANCZOS); o.save('home/bafta.webp',quality=88); print(o.size)
s=Image.open('tr/actor.png'); q=np.array(s).astype(float); al=np.asarray(s.getchannel('A').filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.6)),float); q[...,3]=al
lum=q[...,:3].mean(2); yy=np.arange(q.shape[0])[:,None]; q[...,3]=np.where((lum>150)&(al<250),0,q[...,3]); q[int(q.shape[0]*.955):]=0
q[...,:3]=255*(np.clip(q[...,:3]/255*1.12,0,1)**.8); r=Image.fromarray(np.clip(q,0,255).astype(np.uint8)); r=r.crop(r.getchannel('A').point(lambda v:255*(v>40)).getbbox()); r=r.resize((round(r.width*480/r.height),480),Image.LANCZOS); r.save('home/actor.webp',quality=88); print(r.size)
