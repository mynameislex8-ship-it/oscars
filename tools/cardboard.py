"the cardboard of the box of tapes, as pictures: front with a cut edge, a hole to carry it, creases, rubbed spots and a strip of parcel tape; the inside; a card between the scores; the torn note. → home/box/*.webp"
import numpy as np, math, os
from PIL import Image
os.makedirs('home/box',exist_ok=True); r=np.random.default_rng(7)
def noise(h,w,s,ax=1.): # soft noise, stretched sideways by ax
    H,W=h*2,w*2; f=np.fft.fftfreq(H)[:,None]**2+(np.fft.rfftfreq(W)[None,:]*ax)**2; a=np.fft.irfft2(np.fft.rfft2(r.standard_normal((H,W)))*np.exp(-2*math.pi**2*s*s*f),(H,W))[:h,:w]; return a/(a.std()*2)
def blur(a,s):
    h,w=a.shape; p=int(s*4)+2; b=np.pad(a,p,mode='edge'); H,W=b.shape; f=np.fft.fftfreq(H)[:,None]**2+np.fft.rfftfreq(W)[None,:]**2; return np.fft.irfft2(np.fft.rfft2(b)*np.exp(-2*math.pi**2*s*s*f),(H,W))[p:p+h,p:p+w]
def kraft(h,w,base,v=1.):
    c=np.ones((h,w,3))*np.array(base,float); t=noise(h,w,1.1,.35)*.030+noise(h,w,5,.4)*.030+noise(h,w,60)*.035
    yy,xx=np.mgrid[0:h,0:w]; t+=np.sin(xx*2*math.pi/21)*.012*v   # the waves of the board show through
    fib=(noise(h,w,.8,.12)>1.25)*.09-(noise(h,w,.8,.14)>1.35)*.10; return c*(1+t+blur(fib,.7))[...,None]
def save(c,n,a=None,q=80):
    c=np.clip(c,0,255).astype('uint8'); im=Image.fromarray(c) if a is None else Image.fromarray(np.dstack([c,np.clip(a*255,0,255).astype('uint8')]),'RGBA'); im.save(f'home/box/{n}.webp',quality=q,method=6)
W=1170
# ---- the front, 390 x 104
h=312; c=kraft(h,W,(201,146,82)); yy,xx=np.mgrid[0:h,0:W].astype(float)
edge=26+noise(1,W,40)[0]*1.2; top=yy<edge  # the cut edge from above: two sheets of paper and the wave between them
wave=np.abs(yy-edge/2-np.sin(xx*2*math.pi/21)*6.5)<2.4; cut=np.ones((h,W,3))*np.array((150,98,48.)); cut[wave]=(214,164,102); cut[(yy<3.5)]=(232,188,128); cut[(yy>edge-4)&top]=(226,178,114); cut*=(1+noise(h,W,1.2)*.05)[...,None]
c=np.where(top[...,None],cut,c); c*=(1-np.clip(1-(yy-edge)/22,0,1)*(yy>=edge)*.20)[...,None]
for y0,s in((262,1.),(268,-.8)): c*=(1+s*np.exp(-((yy-y0-noise(1,W,90)[0]*1.5)/2.2)**2)*-.13)[...,None]   # the fold near the bottom
for _ in range(5): # creases
    a=r.uniform(-.5,.5); px,py=r.uniform(60,W-60),r.uniform(60,250); d=(xx-px)*math.sin(a)-(yy-py)*math.cos(a); t=(xx-px)*math.cos(a)+(yy-py)*math.sin(a); L=r.uniform(50,170); k=np.clip(1-np.abs(t)/L,0,1)*(yy>edge); c*=(1+(np.exp(-(d/1.6)**2)*.13-np.exp(-((d-3.5)/2.6)**2)*.11)*k)[...,None]
rub=np.clip((noise(h,W,9,.6)-.95)*2.2,0,1)*np.clip(noise(h,W,2)+.6,0,1)*(yy>edge); c=c*(1-rub[...,None]*.5)+np.array((236,200,150))*rub[...,None]*.5
st=np.clip(1-np.abs(np.hypot(xx-214,(yy-196)*1.02)-58-noise(h,W,30)*3)/3.4,0,1)*np.clip(noise(h,W,26)+.75,0,1); c*=(1-st*.17)[...,None]   # a ring somebody's glass left
# the hole
def rr(x,y,w,hh,rad): dx=np.abs(x)-w/2+rad; dy=np.abs(y)-hh/2+rad; return np.hypot(np.maximum(dx,0),np.maximum(dy,0))+np.minimum(np.maximum(dx,dy),0)-rad
d=rr(xx-585,yy-140,300,82,41)+noise(h,W,14)*.9; hole=np.clip(.5-d,0,1); d2=rr(xx-585,yy-131,300,82,41); wall=np.clip(.5+d2,0,1)*hole; ins=np.array((70,40,16.))*(1+noise(h,W,3)*.08)[...,None]*(.62+.38*np.clip((yy-100)/90,0,1))[...,None]
wv=np.array((222,174,112.))*(1-.25*(np.sin(xx*2*math.pi/21)>.3))[...,None]; c=c*(1-hole[...,None])+(ins*(1-wall[...,None])+wv*wall[...,None])*hole[...,None]; c*=(1-np.exp(-np.clip(d,0,99)/5)*(d>0)*.16)[...,None]
# parcel tape over the edge, a little shiny, its end cut in teeth
x0,x1=930,1062; lb=206+np.abs(((xx/7.5)%2)-1)*7+noise(1,W,30)[0]*2; inn=(xx>x0+noise(h,1,50)*1.4)&(xx<x1+noise(h,1,50)*1.4)&(yy<lb); tp=blur(inn*1.,.8); sh=1+noise(h,W,30,.3)*.05+np.exp(-((xx-972-yy*.10)/15)**2)*.17+np.exp(-((xx-1030)/5)**2)*.07; col=c*np.array((.90,.80,.60))*.80+np.array((196,142,72))*.26; c=c*(1-tp[...,None])+col*sh[...,None]*tp[...,None]; out=blur(inn*1.,5)*(1-inn); c*=(1-out*.22)[...,None]
bub=np.clip(noise(h,W,6)-1.05,0,1)*tp; c*=(1+bub*.18)[...,None]
c[-1:]=c[-1:]; f=np.clip((yy-246)/34,0,1)[...,None]; NAV=np.array((181,127,67.)); c=c*(1-f*.94)+NAV*f*.94; save(c,'front',q=82)
# ---- the inside, 390 x 150: the back wall in the shade
h=450; yy,xx=np.mgrid[0:h,0:W].astype(float); c=kraft(h,W,(116,74,34),1.6); c*=(np.interp(yy,[0,10,60,260,450],[1.25,1.05,.86,.52,.34])*(1-.35*np.clip(1-np.minimum(xx,W-xx)/70,0,1)))[...,None]; c[:9]=np.array((214,164,102))*(1+noise(9,W,1.2)*.05)[...,None]; save(c,'inside',q=74)
# ---- a card between the scores, 46 x 240, with a worn upper corner
w,h=138,720; yy,xx=np.mgrid[0:h,0:w].astype(float); c=np.ones((h,w,3))*np.array((247,236,212.))*(1+noise(h,w,1)*.02+noise(h,w,30)*.03)[...,None]; ln=(np.abs((yy-250)%48-24)<1.1)&(yy>230); c[ln]=c[ln]*.35+np.array((120,168,196))*.65; rd=np.abs(yy-206)<1.4; c[rd]=c[rd]*.3+np.array((206,72,72))*.7
a=np.clip(.5-rr(xx-w/2,yy-h/2-6,w-6,h+4,14)-np.clip(noise(h,w,4),0,2)*1.2,0,1); e=np.clip(1-(a*1.-blur(a,4))*-1,0,1); c*=(1-(1-blur(a,3))*.35)[...,None]; ho=np.clip(.5-(np.hypot(xx-w/2,yy-172)-9),0,1); c=c*(1-ho[...,None]*.72); save(c,'card',a,80)
# ---- a sheet torn from a pad, 320 x 170: stretched to the length of the text, torn at the foot
w,h=960,510; yy,xx=np.mgrid[0:h,0:w].astype(float); foot=h-34+noise(1,w,16)[0]*8+noise(1,w,3)[0]*3; c=np.ones((h,w,3))*np.array((255,244,220.))*(1+noise(h,w,1)*.016+noise(h,w,70)*.022)[...,None]; fo=np.exp(-((xx-w*.52-noise(h,1,60)*2)/3)**2)*.05; c*=(1+fo-np.roll(fo,5,1)*1.5)[...,None]
a=np.clip(foot-yy,0,1)*np.clip(xx-6-np.abs(noise(h,1,8)),0,1)*np.clip(w-6-xx-np.abs(noise(h,1,8)),0,1)*np.clip(yy-6,0,1); fb=np.clip(1-(foot-yy)/13,0,1)*a; c=c*(1-fb[...,None])+np.array((255,252,244))*fb[...,None]; c*=(1-np.exp(-((foot-yy-15)/5)**2)*.10)[...,None]
s=blur(np.roll(np.pad(a,((0,0),(0,0))),(10,6),(0,1)),7)*.42; A=a+s*(1-a); C=(c*a[...,None]+np.array((20,8,0))*(s*(1-a))[...,None])/np.maximum(A,1e-6)[...,None]; save(C,'note',A,80)
for n in('front','inside','card','note'): print(n,os.path.getsize(f'home/box/{n}.webp'))
o=Image.new('RGB',(1170,1500),'#2b7fb8'); y=0
for n in('inside','front','note','card'):
    i=Image.open(f'home/box/{n}.webp').convert('RGBA'); o.paste(i,(0 if n!='card' else 1000,y if n!='card' else 780),i); y+=i.height+6
o.save('tr/box.jpg')
