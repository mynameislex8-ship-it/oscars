"""Real chalk on the floor of the club: s3/t/chalk-a.png. No halo: dry strokes that break on the grain, hand-drawn numbers, dust dragged one way."""
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,math,random
W,H=2400,4160 # 1.5 x 2.6 of floor seen from above; the near edge is the bottom
nr=np.random.default_rng(7); rn=random.Random(7)
def noise(sx,sy): h=nr.random((int(H/sy)+3,int(W/sx)+3)); return np.asarray(Image.fromarray((h*255).astype('uint8')).resize((W,H),3),np.float32)/255
def even(g): r=np.argsort(np.argsort(g[::4,::4].ravel())); q=np.quantile(g[::4,::4],np.linspace(0,1,257)); return np.interp(g,q,np.linspace(0,1,257)).astype(np.float32)
tooth=even(.26*noise(4,9)+.38*noise(7,17)+.20*noise(5,90)+.16*noise(20,44)) # specks, and the long grain of the boards
patch=noise(150,110)
C=np.zeros((H,W,3),np.float32); A=np.zeros((H,W),np.float32)
def put(a,col,x0=0,y0=0): # a may be only a part of the floor
    h,w=a.shape; z=np.s_[y0:y0+h,x0:x0+w]; c=np.array(col,np.float32)*(.90+.16*(1-tooth[z][...,None])); C[z]=C[z]*(1-a[...,None])+c*a[...,None]; A[z]=a+A[z]*(1-a)
def path(P,step=9):
    Q=[]
    for (ax,ay),(bx,by) in zip(P,P[1:]):
        n=max(1,int(math.hypot(bx-ax,by-ay)/step)); Q+=[(ax+(bx-ax)*i/n,ay+(by-ay)*i/n) for i in range(n)]
    return np.array(Q+[P[-1]],float)
def stroke(P,col,w=28,press=.84,wob=5):
    Q=path(P); n=len(Q); t=np.arange(n)*9; ph=[rn.uniform(0,6.28) for _ in range(4)]
    d=np.gradient(Q,axis=0); d/=np.maximum(np.hypot(*d.T),1e-6)[:,None]; N=np.c_[-d[:,1],d[:,0]]; Q=Q+N*(wob*(.6*np.sin(t/170+ph[0])+.4*np.sin(t/63+ph[1])))[:,None]
    x0,y0=np.maximum(Q.min(0)-70,0).astype(int); x1,y1=Q.max(0).astype(int)+70; x1,y1=min(x1,W),min(y1,H); m=np.zeros((y1-y0,x1-x0),np.float32)
    pr=press*(1+.20*np.sin(t/240+ph[2])+.10*np.sin(t/80+ph[3])); pr[:3]*=1.15; pr*=np.where(np.arange(n)>n-7,.75,1)
    for h in range(11): # the face of the stick is rough: each ridge leaves its own line
        o=(h-5)/5*w/2+rn.gauss(0,.8); g=rn.uniform(.62,1.12)*(1-.34*abs(h-5)/5); im=Image.new('L',m.shape[::-1]); dr=ImageDraw.Draw(im); R=Q+N*o-[x0,y0]; k=0
        while k<n-1:
            e=min(n-1,k+rn.randint(5,16)); v=g*rn.uniform(.80,1.15)*pr[k:e+1].mean(); dr.line([tuple(p) for p in R[k:e+1]],fill=int(max(0,min(255,v*200))),width=max(2,round(w/8))); k=e
        m=np.maximum(m,np.asarray(im,np.float32)/200)
    m=np.asarray(Image.fromarray((np.clip(m,0,1.25)*200).astype('uint8')).filter(ImageFilter.GaussianBlur(1.1)),np.float32)/200; tt=tooth[y0:y1,x0:x1]
    a=np.clip((m*1.10-tt)*4.2,0,1)*np.clip(m*3,0,1)*.60; put(a,col,x0,y0); M[y0:y1,x0:x1]=np.maximum(M[y0:y1,x0:x1],a)
def twice(P,col,w=28,press=.80): # every line is gone over once more, a little off
    stroke(P,col,w,press); j=lambda p,s: (p[0]+rn.gauss(0,s),p[1]+rn.gauss(0,s)); stroke([j(p,4) for p in P],col,w*.7,press*.62)
DIM=.46 # a thing one finds later, not the first thing seen
M=np.zeros((H,W),np.float32)
WT,YE,PK,BL=(206,200,190),(214,184,104),(206,122,152),(134,168,202)
arc=lambda cx,cy,rx,ry,a,b,n=14: [(cx+rx*math.cos(math.radians(a+(b-a)*i/n)),cy+ry*math.sin(math.radians(a+(b-a)*i/n))) for i in range(n+1)]
DG={'1':[[(-.22,-.30),(.04,-.52),(.02,.50)],[(-.24,.50),(.28,.50)]],'2':[arc(0,-.22,.29,.29,-165,35)+[(-.30,.48),(.33,.47)]],'3':[arc(-.02,-.26,.27,.25,-150,80)+arc(-.02,.22,.31,.29,-80,150)],
 '4':[[(.06,-.52),(-.32,.18),(.34,.16)],[(.14,-.12),(.12,.52)]],'5':[[(.28,-.50),(-.20,-.49),(-.25,-.06)]+arc(-.02,.18,.31,.31,-115,145)],'6':[[(.20,-.52),(-.12,-.20)]+arc(0,.20,.29,.30,-170,195)],'7':[[(-.30,-.49),(.30,-.50),(-.06,.52)],[(-.16,.02),(.24,0)]],'8':[arc(0,-.25,.23,.25,90,450,20),arc(0,.25,.29,.26,-90,270,20)]}
cx0=W/2; cw,ch=344,392; y=H-170; n=1; cols=[1,1,2,1,2,1]
side=lambda a,b,o=16: twice([(a[0]-(b[0]-a[0])/math.hypot(b[0]-a[0],b[1]-a[1])*o*rn.uniform(-.2,1),a[1]-(b[1]-a[1])/math.hypot(b[0]-a[0],b[1]-a[1])*o*rn.uniform(-.2,1)),(b[0]+(b[0]-a[0])/math.hypot(b[0]-a[0],b[1]-a[1])*o*rn.uniform(-.2,1)+rn.gauss(0,4),b[1]+(b[1]-a[1])/math.hypot(b[0]-a[0],b[1]-a[1])*o*rn.uniform(-.2,1)+rn.gauss(0,4))],WT)
num=[]
for q,k in enumerate(cols): # away from the one who plays: 1 is the nearest, and every number is read from there
    kp=cols[q-1] if q else 0; kk=max(k,kp); side((cx0-kk*cw/2,y),(cx0+kk*cw/2,y)); side((cx0-k*cw/2,y),(cx0-k*cw/2,y-ch)); side((cx0+k*cw/2,y),(cx0+k*cw/2,y-ch))
    if k==2: side((cx0,y),(cx0,y-ch))
    for r in range(k): num.append((n,cx0+(r-(k-1)/2)*cw,y-ch/2)); n+=1
    y-=ch
side((cx0-cw/2,y),(cx0+cw/2,y)); twice(arc(cx0,y,cw/2,ch*.8,180,360,18),WT)
for k,cx,cy in num:
    for s in DG[str(k)]: twice([(cx+u*190,cy+v*236) for u,v in s],(YE,PK,BL)[k%3],26,.84)
# a foot has passed over it: some of the chalk is dragged to the right, and the boards show through
sm=M.copy(); kern=170; cs=np.cumsum(np.pad(sm,((0,0),(kern,0))),1); sm=(cs[:,kern:]-cs[:,:-kern])/kern; S=np.clip(patch*2.4-1.15,0,1); put(np.clip(sm*1.5*S*(1-.75*tooth)-.03,0,.12),WT)
# crumbs of chalk, mostly below the line they fell from
ys,xs=np.nonzero(M>.5); im=Image.new('L',(W,H)); d=ImageDraw.Draw(im)
for i in nr.integers(0,len(xs),1100): r=abs(rn.gauss(0,1.6))+.8; X,Y=xs[i]+rn.gauss(4,16),ys[i]+rn.gauss(0,22); d.ellipse((X-r,Y-r,X+r,Y+r),fill=rn.randint(60,190))
put(np.asarray(im,np.float32)/255*.4,WT)
rgb=np.clip(C/np.maximum(A[...,None],1e-3),0,255); rgb[A<.004]=WT; pre=Image.fromarray(np.dstack([rgb,A*255*DIM]).clip(0,255).astype('uint8'),'RGBA'); pre.save('s3/t/chalk-a.png')
bg=Image.new('RGB',(W,H),'#1a1418'); bg.paste(pre,(0,0),pre); bg.crop((500,900,1900,4160)).resize((560,1304),3).save('tr/ck.jpg',quality=93)
