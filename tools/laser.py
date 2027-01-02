"""Laser fans through smoke → s3/t/laser.png (5.4 x 6 units, light only)"""
import numpy as np,math
from PIL import Image,ImageFilter
W,H=1890,2100; U=W/5.4; nr=np.random.default_rng(8)
def nz(s): h=nr.random((int(H/s/.6)+4,int(W/s)+4)); return np.asarray(Image.fromarray((h*255).astype('uint8')).resize((int((W/s+4)*s),int((H/s/.6+4)*s*.6)+4),3),np.float32)[:H,:W]/255-.5
f=sum(a*nz(s) for s,a in((420,1),(200,.7),(95,.5),(46,.34),(22,.2))); f=(f-f.min())/(f.max()-f.min()); smoke=np.clip((f-.25)*1.9,.10,1)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X,Z=xx/U-2.7,(H-yy)/U-.70; acc=np.zeros((H,W,3),np.float32)
def fan(x,z,a0,a1,n,c,e,L,w=.0065):
    R=np.hypot(X-x,Z-z)+1e-4; T=np.arctan2(Z-z,X-x)
    for k in range(n):
        t=math.radians(a0+(a1-a0)*k/(n-1)); d=np.abs((T-t+math.pi)%(2*math.pi)-math.pi)*R; on=(np.abs((T-t+math.pi)%(2*math.pi)-math.pi)<1.2); g=(np.exp(-(d/w)**2)*(.55+.45*smoke)+.16*np.exp(-np.abs(d)/.028)*smoke)*np.exp(-R/L)*on; acc[:]+=g[...,None]*np.array(c,np.float32)*e
    lo,hi=math.radians(min(a0,a1)),math.radians(max(a0,a1)); acc[:]+=(smoke**2*.46*np.exp(-R/(L*.6))*(1/(1+np.exp(-(T-lo)*40)))*(1/(1+np.exp((T-hi)*40))))[...,None]*np.array(c,np.float32)*e
    acc[:]+=(np.exp(-(R/.035)**2)*1.5+np.exp(-R/.10)*.35)[...,None]*(np.array(c,np.float32)*.6+.4)
MG,GR,BL,YE=(1,.10,.50),(.05,1,.62),(.20,.32,1),(1,.72,.08)
fan(-1.62,1.16,8,78,13,MG,1.5,4.0); fan(1.45,1.16,172,102,13,GR,1.3,4.0); fan(-.03,3.02,-172,-128,8,BL,1.5,3.0); fan(-.03,3.02,-8,-52,8,YE,1.2,3.0)
acc*=np.clip(Z/.35,0,1)[...,None]; Image.fromarray((np.clip(acc,0,1)*255).astype('uint8')).save('s3/t/laser.png'); Image.open('s3/t/laser.png').resize((945,1050)).save('tr/ck.jpg')
