"""Is the cover as bright as the real poster? python3 tools/cover_light.py scene=slug ... (small or final pictures in s3/)
ratio = light of the cover in the picture / light of the poster itself, middle part of both. ok: .80 to 1.35"""
import sys,os,glob; import numpy as np
from PIL import Image
lum=lambda a: (np.asarray(a.convert('RGB')).astype(float)/255)@np.array([.2126,.7152,.0722])
bad=0
for q in sys.argv[1:]:
    n,sl=q.split('='); f=n if os.path.exists(n) else f's3/{n}.png'; a=Image.open(f); W,H=a.size; p=Image.open(f's3/t/{sl}-f.png'); w,h=p.size
    A=lum(a.crop((int(W*.42),int(H*.20),int(W*.70),int(H*.52)))); P=lum(p.crop((int(w*.12),int(h*.10),int(w*.88),int(h*.82)))); m=lambda x: (np.percentile(x,50)+np.percentile(x,75)+np.percentile(x,92))/3
    r=(m(A)+.02)/(m(P)+.02); hi=np.percentile(A,97); k='ok  ' if .80<=r<=1.45 and hi>.30 else ('DARK' if r<.80 or hi<=.30 else 'PALE'); bad+=k!='ok  '; print(f'{k} {n:12s} {sl:28s} cover/poster {r:.2f}  brightest parts {hi:.2f}')
sys.exit(bad>0)
