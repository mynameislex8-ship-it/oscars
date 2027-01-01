"gold foil star stickers, as if they had been stuck on a rental tape: embossed, rubbed at the edges, one tip coming loose; and one torn in half. → home/stickers/*.webp"
import numpy as np, os, math
from PIL import Image, ImageFilter
os.makedirs('home/stickers',exist_ok=True); N=720; C=N/2; R=270
yy,xx=np.mgrid[0:N,0:N].astype(float)
FQ=np.fft.rfftfreq(N)[None,:]**2+np.fft.fftfreq(N)[:,None]**2
def blur(a,s): return np.fft.irfft2(np.fft.rfft2(a)*np.exp(-2*math.pi**2*s*s*FQ),(N,N))
def noise(r,s): # soft noise, about -1..1
    a=blur(r.standard_normal((N,N)),s) if s else r.standard_normal((N,N)); return a/(a.std()*2+1e-9)
def make(seed,peel=0,torn=0,heart=0):
    r=np.random.default_rng(seed)
    P=[]
    for k in range(10):
        a=k*math.pi/5+r.normal(0,.008); q=(R if k%2==0 else R*.455)*(1+r.normal(0,.012)); P.append((C+q*math.sin(a),C-q*math.cos(a)))
    # inside the star, corners a little round as a cutter leaves them
    th=np.arctan2(xx-C,C-yy)%(2*math.pi); rad=np.hypot(xx-C,yy-C); f=np.zeros((N,N)); z=np.zeros((N,N)); nx=np.zeros((N,N)); ny=np.zeros((N,N))
    for k in range(10):
        (x0,y0),(x1,y1)=P[k],P[(k+1)%10]; w0=(x0-C)*(yy-C)-(y0-C)*(xx-C); w1=(x1-C)*(yy-C)-(y1-C)*(xx-C); s=(w0>=0)&(w1<0)
        ex,ey=x1-x0,y1-y0; L=math.hypot(ex,ey); ox,oy=ey/L,-ex/L; d=(x0-xx)*ox+(y0-yy)*oy; f[s]=d[s]; nx[s]=ox; ny[s]=oy
    if heart: # a red paper heart, softly domed
        X=(xx-C)/R*1.18; Y=(C-yy)/R*1.18+.16; f=-((X*X+Y*Y-1)**3-X*X*Y**3); d=blur((f>0)*1.,60); gy,gx=np.gradient(d); nx,ny=-gx*95,-gy*95
    m=blur((f>-1e9)*(f>0)*1.,8); foil=np.clip((m-.5+noise(r,9)*.012)/.05,0,1); off=(noise(r,60)*3,noise(r,60)*3); big=blur(foil,13); mask=np.clip((big-.115)/.03,0,1)  # printed a little off the middle of its white paper
    foil=np.roll(foil,(int(r.integers(-4,5)),int(r.integers(-4,5))),(0,1))
   
    inn=blur(foil,5); rim=np.clip((.93-inn)/.10,0,1)*foil   # the flat lip around the relief
    nx,ny=blur(nx,2.2)*.50,blur(ny,2.2)*.50; nx*=1-rim*.6; ny*=1-rim*.6
    # the lip steps up to the relief
    g=blur(1-rim,3); gy,gx=np.gradient(g); nx-=gx*1.6; ny-=gy*1.6
    cr=noise(r,8)*.30+noise(r,2.4)*.10+noise(r,30)*.55; cy,cx=np.gradient(cr); nx+=cx*4.2; ny+=cy*4.2
    lx,ly=-.55,-.75; lam=.60+.46*(nx*lx+ny*ly); sheen=np.exp(-((xx*.55+yy*.83-N*.56+noise(r,40)*26)/60)**2)*.16; v=np.clip(lam+sheen+noise(r,0)*.018,0,1)
    st=np.array([[0,74,44,10],[.22,132,84,20],[.45,203,143,38],[.62,232,179,66],[.8,250,216,120],[1,255,246,204]])
    if heart: st=np.array([[0,70,6,10],[.3,140,14,20],[.55,204,30,30],[.72,226,52,42],[.86,240,98,78],[1,255,190,170]])
    col=np.stack([np.interp(v,st[:,0],st[:,i]) for i in(1,2,3)],-1)
    # rubbed: the paper under the foil shows at the edge and on the ridges
    ed=np.clip((.72-blur(foil,8))/.24,0,1); wear=noise(r,3.2)*.55+noise(r,11)*.6; rub=np.clip((wear+ed*1.25-1.05)*3.4,0,1)*foil
    ridge=0 if heart else np.clip(1-np.abs(np.sin(5*th))*rad/26,0,1)*(rad<R*.95); rub=np.maximum(rub,np.clip((wear+ridge*1.0-1.22)*3,0,1)*foil*.9)
    pap=np.array([244,235,214])*(1+noise(r,1.2)[...,None]*.035); fw=(foil*(1-rub))[...,None]; pap=np.clip(pap*(1+(noise(r,34)*.035)[...,None])-np.array([10,16,28])*np.clip(noise(r,24)-.15,0,1)[...,None],0,255); col=col*fw+pap*(1-fw)
    for _ in range(7): # hair scratches
        a=r.uniform(0,math.pi); px,py=C+r.uniform(-150,150),C+r.uniform(-150,150); d=np.abs((xx-px)*math.sin(a)-(yy-py)*math.cos(a)); t=(xx-px)*math.cos(a)+(yy-py)*math.sin(a); k=foil[...,None]*(np.clip(1.3-d,0,1)*(np.abs(t)<r.uniform(30,110)))[...,None]*r.uniform(.25,.6); col=col*(1-k)+np.array([255,240,200] if r.random()<.6 else [110,70,20])*k
    # die-cut edge: a thin light line above, a dark one below
    gy,gx=np.gradient(blur(mask,1.6)); e=(gx*lx+gy*ly)*-1; col=np.clip(col+(-e*170)[...,None],0,255); alpha=mask.copy(); lift=np.zeros((N,N))
    if torn: # torn by hand: ragged, with white fibres
        cut=C+12+noise(np.random.default_rng(seed+9),14)[:,0][:,None]*13+noise(np.random.default_rng(seed+5),3)[:,3][:,None]*4+(yy-C)*.05; keep=np.clip(cut-xx,0,1); fib=np.clip(1-(cut-xx)/(15+noise(r,5)*6),0,1)*keep; col=col*(1-fib[...,None])+pap*1.02*fib[...,None]; alpha*=keep
    if peel: # one tip bends up: what lies beyond the fold is laid back, we see its paper side
        a=peel*2*math.pi/5; ux,uy=math.sin(a),-math.cos(a); fo=R*.62; t=(xx-C)*ux+(yy-C)*uy-fo; keep=np.clip(-t,0,1)
        X=np.clip(xx-2*t*ux,0,N-1).astype(int); Y=np.clip(yy-2*t*uy,0,N-1).astype(int); fl=mask[Y,X]*np.clip(-t+.5,0,1)*(t>-R*.60); fl=blur(fl,.8)
        lift=blur(np.roll(fl,(9,7),(0,1)),9)*.62*mask*keep; col*=(1-lift)[...,None]; sh=np.interp(-t,[0,10,34,95],[.99,1.05,.93,.83]); back=np.array([238,228,206])*sh[...,None]*(1+noise(r,1.5)[...,None]*.03); alpha=np.maximum(alpha*keep,fl); col=col*(1-fl[...,None])+back*fl[...,None]
    # lies on the cover: a tight dark line and a soft shadow that is wider where it lifts
    s1=blur(np.roll(alpha,(4,2),(0,1)),3)*.55; s2=blur(np.roll(alpha,(9,5),(0,1)),9)*.26; sa=np.clip(s1+s2,0,.75); A=alpha+sa*(1-alpha); rgb=(col*alpha[...,None]+np.array([18,8,6])*(sa*(1-alpha))[...,None])/np.maximum(A,1e-6)[...,None]
    return Image.fromarray(np.dstack([np.clip(rgb,0,255),A*255]).astype('uint8'),'RGBA')
V=[dict(seed=3,peel=1),dict(seed=8),dict(seed=14,peel=4),dict(seed=21),dict(seed=35,peel=2),dict(seed=52)]
if __name__=='__main__':
    L=[make(**v) for v in V]+[make(61,torn=1),make(77,heart=1)]
    for i,m in enumerate(L): m.resize((360,360),Image.LANCZOS).save(f'home/stickers/{i if i<6 else ("half","heart")[i-6]}.webp',quality=88,method=6)
    o=Image.new('RGB',(4*420,2*420),'#7a2430')
    for i,m in enumerate(L): q=m.resize((420,420),Image.LANCZOS); o.paste(q,(i%4*420,i//4*420),q)
    o.save('tr/stick.jpg')
