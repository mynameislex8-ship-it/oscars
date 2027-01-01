"the five trophies large, from their photos (enlarged with Real-ESRGAN, up/*.png) and the crystal of tools/crystal.py; and the stage they stand on → home/big/*.webp"
import numpy as np,math,os
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as N
H=1160; rng=np.random.default_rng(11)
def out(i,n,h=H,q=84):
    i=i.crop(i.getchannel('A').point(lambda v:255*(v>40)).getbbox()); i=i.resize((round(i.width*h/i.height),h),Image.LANCZOS); i.save(f'home/big/{n}.webp',quality=q,method=6); print(n,i.size,os.path.getsize(f'home/big/{n}.webp')//1000,'KB')
def tone(a,c=1.,m=(1,1,1)): f=a[...,:3].astype(float)/255; f=np.clip((f-.5)*c+.5,0,1)*np.array(m); return np.clip(f*255,0,255)
def edge(al,k): al=al.astype(float)/255; e=N.grey_erosion(al,size=(k,k)); return np.clip(N.gaussian_filter(e,1.3),0,1)
# a warm light from behind runs along both sides, so that the figure belongs to its stage
def rim(c,al,col,w=9,s=.55): d=N.distance_transform_edt(al>.5); k=(np.exp(-d/w)*(al>.5))[...,None]*s; return np.clip(c*(1-k*.35)+np.array(col)*k,0,255)
i=Image.open('up/gg-cut.png'); a=np.array(i); al=edge(a[...,3],3); out(Image.fromarray(np.dstack([rim(tone(a,1.08,(1.04,1,.94)),al,(255,214,130),7,.35),al*255]).astype('uint8')),'gg')
i=Image.open('up/ba-cut.png'); i=i.resize((i.width*2,i.height*2),Image.LANCZOS); a=np.array(i); al=edge(a[...,3],5); out(Image.fromarray(np.dstack([tone(a,1.03),al*255]).astype('uint8')),'ba')
i=Image.open('up/os4.png').convert('RGBA'); i=i.resize((i.width//2,i.height//2),Image.LANCZOS); a=np.array(i); al=edge(a[...,3],3); out(Image.fromarray(np.dstack([tone(a,1.,(1,.955,.9)),al*255]).astype('uint8')),'os')
# the Actor: clean edge, a plain brass plate, the black base closed below
i=Image.open('up/ac4.png').convert('RGBA'); a=np.array(i); h,w=a.shape[:2]; al=edge(a[...,3],13); c=a[...,:3].astype(float); g=c.mean(2,keepdims=True); body=np.clip((g/255-.03)*1.28,0,1)**.92; c=body*np.array([236,232,214.])+np.array([0,3,2.])
y,x=np.mgrid[0:h,0:w].astype(float); sx=w/264; X=lambda p:(p-1262)*w/257; Yy=lambda p:(p-52)*h/1000   # places read from tr/five.jpg
L,Rr=X(1270),X(1513); cxx=(L+Rr)/2; rx=(Rr-L)/2; t0,t1=Yy(772),Yy(985); p=np.clip((x-L)/(Rr-L),0,1); curve=np.sqrt(np.clip(1-((x-cxx)/rx)**2,0,1))*Yy(52+22)
cyl=(x>=L)&(x<=Rr)&(y>=t0)&(y<=t1+curve); ramp=np.dstack([np.interp(p,[0,.07,.16,.26,.5,.78,.88,1],v) for v in([14,30,118,26,15,20,62,10],[14,30,122,26,15,20,58,10],[18,36,132,32,19,24,58,12])]); top=np.exp(-np.clip(y-t0,0,999)/9)[...,None]*70; ramp=ramp+top+np.exp(-((y-t1-curve+10)/6)**2)[...,None]*45; c[cyl]=ramp[cyl]
pl=(x>=X(1284))&(x<=X(1499))&(y>=Yy(834)+curve*.35)&(y<=Yy(940)+curve*.35); q=np.dstack([np.interp(p,[0,.12,.3,.5,.72,1],v) for v in([96,206,240,176,222,90],[70,164,204,134,178,62],[34,92,128,66,98,28])]); q=q*(1+N.gaussian_filter(rng.standard_normal((h,w)),(1,14))*.5)[...,None]; c[pl]=q[pl]; pe=pl&~N.binary_erosion(pl,iterations=5); c[pe]*=.62
keep=np.where(y>t0,cyl.astype(float),al); keep=np.where((y>t0-6)&(y<=t0),np.maximum(al,0),keep); keep=N.gaussian_filter(keep,1.1)*(1-(y>t1+curve+2)); out(Image.fromarray(np.dstack([rim(c,keep,(255,196,120),8,.55),keep*255]).astype('uint8')),'ac')
# ---- the stage: 390 x 740 at two points each, one red for ceremonies, one amber for everything else
W2,H2=780,1480; Y,X2=np.mgrid[0:H2,0:W2].astype(float); cx,cy=560,560
def stage(n,deep,mid,hot):
    d=np.hypot((X2-cx)/470,(Y-cy)/640); k=np.clip(1-d,0,1)**1.35; im=np.array(deep,float)+(np.array(mid,float)-np.array(deep,float))*k[...,None]+(np.array(hot,float)-np.array(mid,float))*(np.clip(1-d*1.75,0,1)**1.7)[...,None]
    # a wall of soft velvet folds far behind, only just visible
    im*=(1+.07*np.sin(X2/23+.9*np.sin(X2/61))*np.clip(1-Y/1100,0,1))[...,None]
    b=np.zeros((H2,W2))
    for x0,x1,wd,s in((250,470,58,.55),(470,540,70,.9),(640,590,64,.9),(860,660,60,.6),(40,380,48,.28)):   # light beams from above, soft at both sides and ending in nothing
        t=(Y+160)/1180; c_=x0+(x1-x0)*t; ww=14+wd*t; b+=np.exp(-((X2-c_)/ww)**2)*s*np.clip(1.05-t,0,1)**1.15
    im+=N.gaussian_filter(b,5)[...,None]*np.array([255,206,138.])*.42
    # the film strip swings through the whole picture, from edge to edge, out of focus where it is far
    S=3; f=Image.new('L',(W2,H2),0); hole=Image.new('L',(W2,H2),0); fr=Image.new('L',(W2,H2),0); D,Dh,Df=map(ImageDraw.Draw,(f,hole,fr)); P=[]
    for u in np.linspace(-.12,1.12,420): P.append((u*W2,1010-560/(1+math.exp(-(u-.50)*8.5))-70*math.sin(u*3.1)+110*max(0,u-.72)))
    P=np.array(P); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; NN=np.stack([-T[:,1],T[:,0]],1); hw=66; D.polygon([tuple(a) for a in P+NN*hw]+[tuple(a) for a in (P-NN*hw)[::-1]],fill=255)
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; at=lambda q:(np.array([np.interp(q,s,P[:,0]),np.interp(q,s,P[:,1])]),np.array([np.interp(q,s,T[:,0]),np.interp(q,s,T[:,1])]))
    for q in np.arange(8,s[-1],27):
        for sd in(-1,1): p_,t_=at(q); n_=np.array([-t_[1],t_[0]])*sd; m_=p_+n_*55; Dh.polygon([tuple(m_+t_*a+n_*b_) for a,b_ in((-7,-6),(7,-6),(7,6),(-7,6))],fill=255)
    for q in np.arange(20,s[-1]-90,104):
        pts=[]; 
        for a in np.linspace(0,90,7): p_,t_=at(q+a); pts.append(p_+np.array([-t_[1],t_[0]])*42)
        for a in np.linspace(90,0,7): p_,t_=at(q+a); pts.append(p_-np.array([-t_[1],t_[0]])*42)
        Df.polygon([tuple(v) for v in pts],fill=255)
    f,hole,fr=[np.asarray(v).astype(float)/255 for v in(f,hole,fr)]; far=np.clip(np.abs(X2-430)/430,0,1); so=lambda a:N.gaussian_filter(a,1.2)*(1-far)+N.gaussian_filter(a,4.5)*far
    f,hole,fr=so(f),so(hole),so(fr); shp=.55+.45*np.sin(X2/95+Y/160); sc=np.zeros((H2,W2,3))+np.array([46,22,12.]); sc+=hole[...,None]*np.array([190,140,84.])*.75; sc+=(fr*(.35+.65*shp))[...,None]*np.array([216,146,58.])*.72; A=f*.80*np.clip(1.25-np.abs(Y-620)/760,0,1); im=im*(1-A[...,None])+sc*(A*(.55+.55*k))[...,None]+im*(A*.18)[...,None]
    # gold dust in the light, near pieces big and soft
    for _ in range(95):
        x0,y0,z=rng.uniform(0,W2),rng.uniform(40,1000),rng.random(); rr=1.2+z**4*13; a=(.75-.55*z)*(.35+.65*k[int(y0),int(x0)]); g=np.exp(-(np.hypot(X2[max(0,int(y0-50)):int(y0+50),max(0,int(x0-50)):int(x0+50)]-x0,Y[max(0,int(y0-50)):int(y0+50),max(0,int(x0-50)):int(x0+50)]-y0)/rr)**(6 if z>.75 else 2)); im[max(0,int(y0-50)):int(y0+50),max(0,int(x0-50)):int(x0+50)]+=g[...,None]*np.array([255,206,120.])*a
    im+=rng.standard_normal((H2,W2,1))*1.1; Image.fromarray(np.clip(im,0,255).astype('uint8')).save(f'home/big/{n}.webp',quality=78,method=6); print(n,os.path.getsize(f'home/big/{n}.webp')//1000,'KB')
stage('red',(44,6,14),(158,22,34),(236,96,54)); stage('amber',(34,15,9),(132,70,22),(232,156,60))
t=[Image.open(f'home/big/{k}.webp').convert('RGBA') for k in('cc','gg','ba','ac','os')]; o=Image.new('RGB',(5*800,1480))
for n,i in enumerate(t):
    b=Image.open('home/big/%s.webp'%('red','amber')[n%2]).convert('RGB'); hh=740; j=i.resize((round(i.width*hh/i.height),hh),Image.LANCZOS); b.paste(j,(560-j.width//2,170),j); o.paste(b,(n*800,0))
o.resize((2000,740)).save('tr/stage.jpg',quality=92)
