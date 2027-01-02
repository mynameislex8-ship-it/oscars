"""Smoke of a smoke machine: low billows on both sides, coloured by the beams → s3/t/smoke2.png (light only)"""
import numpy as np
from PIL import Image,ImageFilter
W,H=1600,800; nr=np.random.default_rng(23); yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def nz(s): h=nr.random((int(H/s)+5,int(W/s)+5)).astype(np.float32); return np.asarray(Image.fromarray(h).resize((int((W/s+5)*s),int((H/s+5)*s)),3),np.float32)[:H,:W]-.5
def fb(s0,n,p=.55): return sum(p**k*nz(s0/2**k) for k in range(n))
def warp(f,a): ix=np.clip(xx+fb(260,3)*a,0,W-1).astype(int); iy=np.clip(yy+fb(260,3)*a,0,H-1).astype(int); return f[iy,ix]
f=warp(warp(fb(240,7),190),90); f=(f-f.mean())/f.std(); z=1-yy/H; x=xx/W
top=.46+.10*np.sin(x*7.3+.6)+.07*np.sin(x*17); body=np.clip((top-z)/.30+f*.34,0,1)**1.5; sh=np.clip(.55+.33*f+.9*(np.roll(f,14,0)-f)*.6,.10,1.3); d=body*sh*np.clip(z/.16,0,1)*np.clip(np.minimum(x,1-x)*7,0,1)
g=np.stack([np.interp(x,[0,.2,.36,.5,.66,.82,1],c) for c in((255,255,235,170,90,60,40),(150,70,40,40,60,110,190),(40,80,150,235,255,240,170))],-1)/255
im=Image.fromarray((np.clip(g*d[...,None]*.85,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.5)); im.save('s3/t/smoke2.png'); im.save('tr/smk.jpg')
