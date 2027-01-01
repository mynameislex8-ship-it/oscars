"an award envelope of heavy gold paper with a wax seal, for the guild days that have no trophy here → home/big/en.webp"
import numpy as np,math,os
from PIL import Image,ImageDraw
from scipy import ndimage as N
rng=np.random.default_rng(8); W,H=1500,1040; Y,X=np.mgrid[0:H,0:W].astype(float)
def nz(s): a=N.gaussian_filter(rng.standard_normal((H,W)),s); return a/a.std()
def pol(P,s=1.2): m=Image.new('L',(W,H)); ImageDraw.Draw(m).polygon(P,fill=255); return N.gaussian_filter(np.asarray(m).astype(float)/255,s)
M=40; L,T,R,B=M,M,W-M,H-M; rad=10
m=Image.new('L',(W,H)); ImageDraw.Draw(m).rounded_rectangle((L,T,R,B),rad,fill=255); al=N.gaussian_filter(np.asarray(m).astype(float)/255,1)
paper=1+nz(1.1)*.020+nz(4)*.016+nz(60)*.03; gold=np.array([214,162,72.]); im=np.zeros((H,W,3))+gold*.80
cx,cy=W/2,H*.56
side=pol([(L,T),(cx-10,cy-10),(L,B)])+pol([(R,T),(cx+10,cy-10),(R,B)]); im=im*(1-side[...,None])+gold*(.74+.10*np.abs(X-cx)[...,None]/cx)*side[...,None]
def flap(im,P,c,sh,off):
    a=pol(P); s=np.clip(N.gaussian_filter(np.roll(a,off,(0,1)),sh)-a*1,0,1); im=im*(1-s[...,None]*.55); im=im*(1-a[...,None])+c*a[...,None]; d=N.distance_transform_edt(a>.5); return im+(np.exp(-((d-4)/2.6)**2)*(a>.5))[...,None]*34-(np.exp(-((d-11)/5)**2)*(a>.5))[...,None]*9
im=flap(im,[(L,B),(cx-70,cy-36),(cx,cy-74),(cx+70,cy-36),(R,B)],gold*(.90+.10*((B-Y)/(B-cy))[...,None]),16,(-12,0))
im=flap(im,[(L,T),(R,T),(cx+64,cy+4),(cx,cy+40),(cx-64,cy+4)],gold*(1.10-.12*((Y-T)/(cy-T))[...,None]),22,(18,0))
im*=paper[...,None]; im*=(1+.10*np.exp(-(((X-W*.34)+(Y-H*.2)*.6)/330)**2))[...,None]; im+=(np.exp(-N.distance_transform_edt(al>.5)/3)*(al>.5))[...,None]*26
# wax: an uneven pressed puddle with a raised rim and a star standing in it
sx,sy=cx,cy+8; th=np.arctan2(Y-sy,X-sx); rr=np.hypot(X-sx,Y-sy); edge=206+13*np.sin(3*th+.6)+9*np.sin(5*th+2)+6*np.sin(8*th+1); inside=edge-rr; wax=np.clip(inside/2+.5,0,1)
star=pol([(sx+(104 if k%2==0 else 43)*math.sin(k*math.pi/5),sy-(104 if k%2==0 else 43)*math.cos(k*math.pi/5)) for k in range(10)],1.5)
h=np.clip(inside/46,0,1); h=np.sin(h*math.pi/2)*30; disc=1/(1+np.exp((rr-142)/3.4)); h=h*(1-disc)+(13+1.5*nz(26))*disc; ring=np.exp(-((rr-132)/3.6)**2)*4; h+=ring; sd=N.distance_transform_edt(star>.5); h+=np.minimum(sd*.52,15)*(star>.5)+N.gaussian_filter(star,2)*3; h+=nz(9)*.45
h=N.gaussian_filter(h,1.5); gy,gx=np.gradient(h); n=np.dstack([-gx,-gy,np.ones_like(gx)*1.0]); n/=np.linalg.norm(n,axis=2,keepdims=True); lg=np.array([-.48,-.62,.62]); lg/=np.linalg.norm(lg); df=np.clip((n*lg).sum(2),0,1); hv=lg+np.array([0,0,1]); hv/=np.linalg.norm(hv); sp=np.clip((n*hv).sum(2),0,1)
c=np.array([176,20,34.])*(.34+.82*df)[...,None]+np.array([255,190,180.])*(sp**46*.62)[...,None]+np.array([255,140,120.])*(sp**9*.10)[...,None]
sh=N.gaussian_filter(np.roll(wax,(14,6),(0,1)),13)*.58; im*=(1-sh*(1-wax))[...,None]; im=im*(1-wax[...,None])+c*wax[...,None]
o=Image.fromarray(np.dstack([np.clip(im,0,255),al*255]).astype('uint8'),'RGBA').crop((M-2,M-2,W-M+2,H-M+2)).resize((1000,680),Image.LANCZOS); o.save('home/big/en.webp',quality=82,method=6); print(os.path.getsize('home/big/en.webp')//1000,'KB')
q=Image.new('RGB',(1100,780),'#3a160c'); q.paste(o,(50,50),o); q.save('tr/en.jpg')
