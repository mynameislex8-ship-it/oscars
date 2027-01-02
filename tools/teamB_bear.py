"""HIS NAME: hundreds of times "Bear", scratched into the table with fingernails → s3/t/teamB-bear-{c.jpg,h.npy,m.png}; world x -2.3..2.3, z -2.2..3.9"""
import numpy as np,cv2,math,random
q=random.Random(23); nr=np.random.default_rng(23); R=800; W,H=int(4.6*R),int(6.1*R); px=lambda x,z: ((x+2.3)*R,(3.9-z)*R)
D=np.zeros((H,W),np.float32); AGE=np.zeros((H,W),np.float32) # depth 0..1, and how fresh
G={'B':[[(.04,1.0),(.0,.5),(.03,-.02)],[(-.06,.98),(.34,1.02),(.52,.80),(.36,.58),(.04,.53)],[(.03,.54),(.44,.52),(.62,.27),(.42,.03),(-.05,.0)]],
'e':[[(.04,.30),(.28,.32),(.48,.40),(.44,.58),(.24,.63),(.06,.46),(.05,.20),(.20,.02),(.50,.08)]],
'a':[[(.50,.52),(.30,.64),(.07,.50),(.03,.20),(.18,.01),(.38,.10),(.50,.40)],[(.52,.62),(.49,.30),(.52,.06),(.64,.0)]],
'r':[[(.06,.64),(.08,.30),(.05,-.02)],[(.07,.36),(.20,.56),(.40,.63),(.54,.54)]],
'E':[[(.04,1.0),(.0,.5),(.03,0)],[(.0,.98),(.30,1.0),(.56,1.03)],[(.02,.52),(.25,.54),(.46,.53)],[(.0,.02),(.3,.0),(.58,-.03)]],
'A':[[(.34,1.04),(.18,.50),(-.03,-.03)],[(.32,1.02),(.48,.5),(.66,-.04)],[(.10,.36),(.35,.38),(.60,.35)]],
'R':[[(.04,1.0),(.0,.5),(.02,-.02)],[(-.04,.99),(.36,1.02),(.52,.78),(.34,.55),(.02,.50)],[(.16,.50),(.36,.25),(.62,-.04)]]}
ADV={'B':.76,'e':.64,'a':.74,'r':.60,'E':.72,'A':.78,'R':.74}
def smooth(P,n=26):
    P=np.array(P,float); P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); O=[]
    for i in range(1,len(P)-2):
        t=np.linspace(0,1,n,endpoint=False)[:,None]; a,b,c,d=P[i-1:i+3]; O.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t**2+(-a+3*b-3*c+d)*t**3))
    return np.vstack(O+[P[-2][None]])
def groove(P,w,dep,fresh): # P in picture points; a nail digs in, skips, and runs out
    P=np.asarray(P,float); n=len(P); u=np.linspace(0,1,n); k=nr.uniform(0,9,4); sk=.80+.20*np.sin(u*q.uniform(14,40)+k[0])+.10*np.sin(u*q.uniform(60,120)+k[1]); e=np.clip(u/.05,.25,1)*np.clip((1-u)/q.uniform(.12,.40),.0,1)**.6; wd=w*(.45+.55*e)*sk; dp=dep*e*(.75+.25*sk)
    x0,y0=np.floor(P.min(0)-w*2-6).astype(int); x1,y1=np.ceil(P.max(0)+w*2+6).astype(int); x0,y0=max(0,x0),max(0,y0); x1,y1=min(W,x1),min(H,y1)
    if x1-x0<4 or y1-y0<4: return
    L=np.zeros((y1-y0,x1-x0),np.float32); S=16; Q=((P-[x0,y0])*S).astype(int)
    for f,val in((1.0,.30),(.66,.66),(.34,1.0)):
        for i in range(n-1):
            if dp[i]<.03: continue
            cv2.line(L,tuple(map(int,Q[i])),tuple(map(int,Q[i+1])),float(val*dp[i]),max(1,int(round(wd[i]*f))),cv2.LINE_AA,4)
    d=D[y0:y1,x0:x1]; a=AGE[y0:y1,x0:x1]; m=L>d*.8; a[m]=fresh; np.maximum(d,L,out=d)
def word(x,z,h_,ang,caps,dep,fresh,nails=1,passes=1,loose=1.0):
    c,s=math.cos(ang),math.sin(ang); cx=0; wn=max(3.2,min(30,(.0030+.085*h_)*R*q.uniform(.88,1.12)))
    for ch in('BEAR' if caps else 'Bear'):
        kh=q.uniform(.90,1.12); kx=q.uniform(.88,1.14); dy=q.gauss(0,.045)*loose; rt=q.gauss(0,.07)*loose
        for st in G[ch]:
            for ps in range(passes):
                P=smooth([(a*kx+q.gauss(0,.030)*loose,b*kh+dy+q.gauss(0,.030)*loose) for a,b in st]); P[:,0]+=.010*np.sin(np.linspace(0,1,len(P))*q.uniform(9,26)+q.uniform(0,6))*loose; P[:,1]+=.010*np.sin(np.linspace(0,1,len(P))*q.uniform(9,26)+q.uniform(0,6))*loose
                P=P@np.array([[math.cos(rt),math.sin(rt)],[-math.sin(rt),math.cos(rt)]]); P[:,0]+=cx
                for nl in range(nails): # two or three nails at once run beside each other
                    of=nl*.085*q.uniform(.85,1.15); X=(P[:,0]+of)*h_; Y=(P[:,1]-of*.55)*h_; wx,wz=x+X*c-Y*s,z+X*s+Y*c; groove(np.stack(px(wx,wz),1),wn*(1 if nl==0 else q.uniform(.5,.85)),dep*(1 if nl==0 else q.uniform(.45,.8)),fresh)
        cx+=ADV[ch]*kx+q.uniform(-.06,.05)
# what lies on the table (x0,x1,z0,z1)
TAPE=(-.92,.96,-.02,1.90); TICK=(-.60,1.24,-1.00,-.12); rot=lambda x,z,h_,a: [(x+X*math.cos(a)-Y*math.sin(a),z+X*math.sin(a)+Y*math.cos(a)) for X in(0,h_*1.4,h_*2.75) for Y in(-.05*h_,h_*.5,h_*1.05)]
def hits(C,r,m): return any(r[0]-m<a<r[1]+m and r[2]-m<b<r[3]+m for a,b in C)
BOX=(-.80,1.02,1.76,2.68); PHONE=(.90,1.74,.60,2.12); TWIG=(-.50,1.34,-1.62,-.98)
K={'B':[((.03,1.06),(.0,-.05)),((-.05,1.0),(.40,.84)),((.42,.90),(.02,.53)),((.0,.56),(.46,.31)),((.47,.36),(-.05,-.01))],
'E':[((.02,1.05),(.0,-.05)),((-.04,.98),(.42,1.02)),((.0,.52),(.34,.54)),((-.03,.0),(.43,.03))],
'A':[((.24,1.06),(-.02,-.05)),((.20,1.05),(.48,-.05)),((.04,.34),(.42,.37))],
'R':[((.03,1.06),(.0,-.06)),((-.05,1.0),(.40,.82)),((.41,.88),(.01,.50)),((.06,.54),(.47,-.07))]}
def claw(x,z,h_,ang,w_=1.0): # BEAR in hard straight pulls; every stroke two or three times, never quite on the same place
    c,s=math.cos(ang),math.sin(ang); cx=0
    for ch in 'BEAR':
        kh=q.uniform(.94,1.07); dy=q.gauss(0,.025); rt=q.gauss(0,.035)
        for A,B in K[ch]:
            np_=q.choice((2,3,3)); nx,nz=-(B[1]-A[1]),(B[0]-A[0]); l_=math.hypot(nx,nz); nx/=l_; nz/=l_
            for k in range(np_):
                o=(k-(np_-1)/2)*q.uniform(.034,.050); a0,a1=q.uniform(-.05,.06),q.uniform(-.06,.05); P=np.linspace(0,1,70)[:,None]; A_=np.array(A)+(np.array(A)-np.array(B))*a0+np.array((nx,nz))*(o+q.gauss(0,.010)); B_=np.array(B)+(np.array(B)-np.array(A))*a1+np.array((nx,nz))*(o*q.uniform(.5,1.2)+q.gauss(0,.014))
                Q=A_*(1-P)+B_*P; u=P[:,0]; Q=Q+np.array((nx,nz))*(.010*np.sin(u*math.pi)*q.uniform(-1,1)+.0035*np.sin(u*q.uniform(20,45)+q.uniform(0,6)))[:,None]; X=(Q[:,0]*w_+cx+Q[:,1]*rt)*h_; Y=(Q[:,1]*kh+dy)*h_
                groove(np.stack(px(x+X*c-Y*s,z+X*s+Y*c),1),h_*R*q.uniform(.046,.062)*(1 if k==np_//2 else .8),q.uniform(.86,1.0) if k==np_//2 else q.uniform(.62,.9),1.0)
        cx+=(.60 if ch!='A' else .62)*w_
CL=[(1.03,.02,.45,.05,.67),(1.37,-.20,.40,-math.pi/2+.03,.96),(1.40,-.98,.01,0,1),(-.63,-1.02,.33,math.pi/2+.03,1.12),(-.99,-1.52,.42,.05,.72),(1.13,-1.84,.31,-.03,.92),(-1.02,2.74,.46,.03,.98),(.34,2.78,.52,-.04,1.0),(1.12,2.20,.36,.05,.86)]; CL=[k for k in CL if k[2]>.1]
quad=lambda x,z,h_,a,w_: [(x+X*math.cos(a)-Y*math.sin(a),z+X*math.sin(a)+Y*math.cos(a)) for X in(0,h_*1.15*w_,h_*2.3*w_) for Y in(-.03*h_,h_*.5,h_*1.05)]
BIG=[(min(a for a,_ in C),max(a for a,_ in C),min(b for _,b in C),max(b for _,b in C)) for C in (quad(*k) for k in CL)]
def fill(N,h0,h1,dp0,dp1,f0,f1,keep,seed):
    global q; q=random.Random(seed); n=t=0
    while n<N and t<60000:
        t+=1; x,z=q.uniform(-1.10,1.90),q.uniform(-2.05,3.30); h_=q.uniform(h0,h1); a=q.gauss(0,.20) if q.random()<.80 else q.choice((1.45,-1.5))+q.gauss(0,.2); C=rot(x,z,h_,a)
        if any(hits(C,k,.03) for k in keep): continue
        word(x,z,h_,a,True,q.uniform(dp0,dp1),q.uniform(f0,f1),1,1); n+=1
    print(N,n,t)
fill(170,.06,.14,.14,.26,.0,.25,[TICK,TAPE,BOX,PHONE],3)
D*=.9; q=random.Random(12)
for k in CL: claw(*k)
D=cv2.GaussianBlur(D,(0,0),.9)
def noise(f,s,kx=1): g=np.random.default_rng(s).random((max(2,int(f*H/W)),max(2,int(f*kx)))).astype(np.float32); return cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC)
fib=noise(900,1,.9)*.0+cv2.GaussianBlur(np.random.default_rng(5).standard_normal((H,W)).astype(np.float32),(0,0),sigmaX=1.2,sigmaY=26); fib/=fib.std() # wood runs upright
m=np.clip(D*1.5,0,1)
burr=np.clip((D-.36)*9,0,1)*0+np.clip(cv2.GaussianBlur((D>.40).astype(np.float32),(0,0),4.2)*2.0-(D>.10)*3,0,1)*np.clip(.35+.55*noise(520,7)+.18*fib,0,1.3) # wood pushed up beside the groove
ob=np.zeros((H,W),np.float32)
for r in((-.95,1.0,-.05,1.95),(-.62,1.28,-1.02,-.10),(-.85,1.05,1.80,2.66),(.90,1.72,.62,2.10)): a,b=px(r[0],r[3]); c,d=px(r[1],r[2]); ob[int(b):int(d),int(a):int(c)]=1
burr*=1-cv2.GaussianBlur(ob,(0,0),8)
gx=cv2.Sobel(cv2.GaussianBlur(D,(0,0),2.2),cv2.CV_32F,1,0,ksize=3); gy=cv2.Sobel(cv2.GaussianBlur(D,(0,0),2.2),cv2.CV_32F,0,1,ksize=3); side=np.clip((gx+.55*gy)*3.2,-1,1); print('side',side.min(),side.max()) # light from the left: the wall on that side stays dark
hgt=-.036*D*(1+.10*fib*(D>.1))+.0075*burr; np.save('s3/t/teamB-bear-h.npy',cv2.resize(hgt,(W//2,H//2),interpolation=cv2.INTER_AREA).astype(np.float32))
c=cv2.resize(cv2.imread('s3/t/table9.jpg'),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
fr=np.array([122,180,224],np.float32); old=np.array([22,40,70],np.float32); ag=cv2.GaussianBlur(AGE,(0,0),1.5)[...,None]; wood=(old*(1-ag)+fr*ag)*(1+.10*fib[...,None])*(.86+.28*noise(60,9)[...,None]); wood*=(1-.28*np.clip((D-.62)/.38,0,1)[...,None]) # the bottom of a deep one is dark
wood*=np.clip(1-.66*np.clip(side,0,1)+.38*np.clip(-side,0,1),.12,1.5)[...,None]; mm=np.clip(np.clip(D*1.9,0,1)+.40*burr*ag[...,0],0,1)[...,None]; dust=(cv2.GaussianBlur(m*ag[...,0],(0,0),12)*.07*np.clip(noise(700,4)*1.8-.5,0,1))[...,None]
o=c*(1-mm)+wood*mm; o=o*(1-dust)+fr*dust; o*=(1-.35*cv2.GaussianBlur(np.roll(m,(3,3),(0,1)),(0,0),3)[...,None]*(1-mm)); cv2.imwrite('s3/t/teamB-bear-c.jpg',o.clip(0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,93]); cv2.imwrite('s3/t/teamB-bear-m.png',(mm[...,0]*255).astype(np.uint8))
v=o[int((3.9-3.22)*R):int((3.9+1.95)*R),int(1.29*R):int(4.19*R)].clip(0,255).astype(np.uint8); cv2.imwrite('tr/teamB-bear-flat.jpg',cv2.resize(v,(v.shape[1]//3,v.shape[0]//3),interpolation=cv2.INTER_AREA))
