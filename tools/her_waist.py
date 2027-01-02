# her shadow: a real waist, so that the light of the doorway passes on both sides of her over the tape
from PIL import Image,ImageFilter; import numpy as np, math
B='/tmp/claude-0/s/354872677911/scratchpad/'
a=np.array(Image.open(B+'old/seen/her-1.png').convert('L')); H,W=a.shape; o=a.copy(); c=int(W*.492); y0,y1=.452,.70
for y in range(int(H*y0),int(H*y1)):
    u=(y/H-y0)/(y1-y0); f=1-.25*max(0.,math.sin(math.pi*max(0.,u)**.62))**1.0; r=a[y]; l=c
    while l>0 and r[l]<30: l-=1
    q=c
    while q<W-1 and r[q]<30: q+=1
    if l<W*.22 or q>W*.80: continue
    nl,nq=int(c-(c-l)*f),int(c+(q-c)*f); o[y,l:nl]=r[max(0,l-8)]; o[y,nq:q+1]=r[min(W-1,q+8)]
im=Image.fromarray(o).filter(ImageFilter.GaussianBlur(7)); k=1.075; cx,cy=W*.52,H*.31
im.transform((W,H),Image.AFFINE,(1/k,0,cx-cx/k,0,1/k,cy-cy/k),Image.BICUBIC,fillcolor=0).save(B+'s3/t/teamA-her.png')
