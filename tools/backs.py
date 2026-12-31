"three things to stand behind the Oscar, none of them from the film: A velvet curtain, B stage lights, C a row of Oscars out of focus"
import numpy as np,sys
from PIL import Image,ImageFilter
sys.path.insert(0,'tools'); import details as DT
W,H=780,1120; Y,X=np.mgrid[0:H,0:W].astype(float); x=X/W; y=Y/H; rnd=np.random.default_rng(4)
hx=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],float)
def noise(cells,seed,blur=0):
    g=np.random.default_rng(seed).random((max(2,int(cells*H/W)),cells))*255
    return np.asarray(Image.fromarray(g.astype(np.uint8)).resize((W,H),Image.BICUBIC),float)/255
def fade(a,bg,top=.10,bot=.62):
    k=np.clip((y-bot)/(1-bot),0,1)**1.3; t=np.clip(1-y/top,0,1)*.8; k=np.maximum(k,t)[...,None]; return a*(1-k)+bg*k
def save(a,n):
    a=a+rnd.normal(0,2.2,(H,W,1)); Image.fromarray(a.clip(0,255).astype(np.uint8)).save(f'home/back-{n}.webp',quality=82)
for k in 'od':
    f=DT.F[k]; bg=hx(f['bg']); am=hx(f['am']); vel={'o':np.array([150,26,22.]),'d':np.array([24,58,84.])}[k]
    # A: velvet folds, lit from above where the statue stands
    u=x*W+14*np.sin(y*3.1+x*5)+10*np.sin(y*1.7+x*13); p=np.cumsum(np.full(W,1.0)*(1+.55*np.interp(np.arange(W),np.linspace(0,W,14),np.random.default_rng(7).random(14)*2-1)))
    ph=np.interp(u,np.arange(W),p)/W*2*np.pi*8.5; fold=.5+.5*np.sin(ph); fine=.5+.5*np.sin(ph*2.7+1.3+y*1.4)
    s=.10+.72*fold**1.7+.13*fine*fold; sheen=np.exp(-((fold-.86)/.10)**2)*.30
    spot=np.exp(-(((x-.27)/.42)**2+((y-.36)/.42)**2)); L=.22+1.0*spot
    A=vel*(s*L)[...,None]*1.25+(vel*.5+np.array([255,170,120])*.5)*(sheen*L*.55)[...,None]
    save(fade(A,bg),f'A-{k}')
    # B: beams crossing in the haze above the stage
    haze=.55*noise(5,11)+.3*noise(11,12)+.15*noise(23,13); B=np.zeros((H,W))
    for ox,oy,ang,w,g in((-.10,-.04,.36,.050,1.5),(.27,-.25,.0,.095,1.5),(.70,-.06,-.36,.045,1.5),(1.10,-.02,-.62,.050,1.5),(1.02,-.06,-.20,.034,1.0)):
        dx=(x-ox)*W; dy=(y-oy)*H; l=np.hypot(dx,dy); a=np.arctan2(dx,dy)-ang; B+=g*np.exp(-np.abs(a/w)**3.2)*np.exp(-l/(H*.85))*(.45+.9*haze)
        B+=g*.12*np.exp(-(a/(w*2.6))**2)*np.exp(-l/(H*.8))
    pool=np.exp(-(((x-.27)/.30)**2+((y-.80)/.05)**2))*.35; warm=am*.55+np.array([255,236,196])*.45
    C=bg*.75+warm*(np.clip(B,0,1.5)*.74+pool)[...,None]
    d=np.zeros((H,W));
    for _ in range(150):
        px,py=rnd.integers(4,W-4),rnd.integers(4,int(H*.75)); d[py-1:py+1,px-1:px+1]+=rnd.random()*2
    d=np.asarray(Image.fromarray((d.clip(0,2)*127).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.3)),float)/255; C+=(warm*(d*np.clip(B,0,1)*2.2)[...,None])
    save(fade(C,bg,.02,.68),f'B-{k}')
    # C: more statues waiting behind, each row further out of focus
    im=Image.new('RGB',(W,H),tuple(int(v*.8) for v in bg)); gl=np.exp(-(((x-.55)/.7)**2+((y-.42)/.34)**2))
    im=Image.fromarray((np.asarray(im,float)+am*(gl*.42)[...,None]).clip(0,255).astype(np.uint8)); O=Image.open('home/oscar.webp').convert('RGBA')
    for h,b,gap,off,base,dim in((330,13,118,30,640,.62),(470,9,168,-60,770,.80),(660,5,236,90,925,1.0)):
        lay=Image.new('RGBA',(W,H)); t=O.resize((round(O.width*h/O.height),h),Image.LANCZOS)
        for i in range(-1,9): lay.alpha_composite(t,(max(0,off+i*gap),base-h)) if 0<=off+i*gap<W else None
        lay=lay.filter(ImageFilter.GaussianBlur(b)); q=np.asarray(lay,float); al=q[...,3:]/255; rgb=(q[...,:3]*np.array([1.0,.86,.62]))*dim*.92+bg*(1-dim)
        im=Image.fromarray((np.asarray(im,float)*(1-al)+rgb*al).clip(0,255).astype(np.uint8))
    save(fade(np.asarray(im,float),bg,.12,.60),f'C-{k}')
    # chosen: B's lights falling on A's curtain, the curtain red for every film
    red=np.array([168,24,22.]); L2=.42+.75*spot; beam=np.clip(B,0,1.5)
    c=red*(s*L2)[...,None]*1.15+(red*.5+np.array([255,170,120])*.5)*(sheen*L2*.5)[...,None]
    c=c*.80*(1+beam[...,None]*.25)+np.array([255,206,128])*(beam*.56*(.9+.1*fold))[...,None]+np.array([255,226,180])*(d*np.clip(B,0,1)*2.0)[...,None]
    save(fade(c,bg,.09,.66),f'S-{k}')
