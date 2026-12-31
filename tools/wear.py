"Wear of an old rental box: rubbed edges, soft white corners, creases, fine scratches and a little dirt. Three different sheets."
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
W,H=504,800
def nz(r,s):
    a=gf(r.standard_normal((H,W)),s,mode='wrap'); return (a-a.min())/(a.max()-a.min())
def sheet(seed):
    r=np.random.default_rng(seed); yy,xx=np.mgrid[0:H,0:W].astype(float)
    big,mid,fin,gr=nz(r,46),nz(r,9),nz(r,1.6),nz(r,.7)
    rough=.5*mid+.33*fin+.17*gr
    dl,dr,dt,db=xx,W-1-xx,yy,H-1-yy
    # bare board: paper rubbed off along the edges, most of all in the corners
    lim=lambda d,w:np.clip(1-d/(w*(.35+1.5*big)),0,1)
    edge=np.maximum.reduce([lim(dl,11),lim(dr,15),lim(dt,12),lim(db,17)])
    cor=np.zeros((H,W))
    for cx,cy,s in((0,0,24),(W,0,40),(0,H,34),(W,H,56)):
        s*=r.uniform(.75,1.25); cor=np.maximum(cor,np.clip(1-((abs(xx-cx)**1.25+abs(yy-cy)**1.25)**.8)/s,0,1))
    bare=np.clip((edge*.62+cor*.95+rough*.85-.86)*7,0,1)
    # creases: a pale broken line with a shadow beside it
    im=Image.new('L',(W,H)); d=ImageDraw.Draw(im); sh=Image.new('L',(W,H)); e=ImageDraw.Draw(sh)
    def line(p,q,w,amp=3,n=26):
        t=np.linspace(0,1,n); j=np.cumsum(r.standard_normal(n))*.35*amp; j-=np.linspace(j[0],j[-1],n)
        a=np.array(p,float);b=np.array(q,float);u=(b-a)/np.linalg.norm(b-a);v=np.array([-u[1],u[0]])
        P=[tuple(a+(b-a)*k+v*z) for k,z in zip(t,j)]; d.line(P,fill=255,width=w); e.line([(x+2,y+2.5) for x,y in P],fill=255,width=w+4)
    k=r.uniform(70,105); line((W,H-k),(W-k*r.uniform(.8,1.15),H),3)
    if seed%2: k=r.uniform(46,70); line((W-k,0),(W,k*r.uniform(.8,1.3)),2)
    else: k=r.uniform(50,80); line((0,H-k),(k*.9,H),2)
    line((19,-4),(20+r.uniform(-3,3),H+4),2,1.4,60)            # the fold beside the spine
    y=r.uniform(.3,.62)*H; line((W,y),(W-r.uniform(90,170),y+r.uniform(-34,34)),2,5)
    cr=np.asarray(im,float)/255; cs=gf(np.asarray(sh,float)/255,2.2)
    cr=gf(cr,.6)*np.clip((rough-.33)*5,.12,1)
    # hair scratches from years on the shelf
    im=Image.new('L',(W*2,H*2)); d=ImageDraw.Draw(im)
    for _ in range(95):
        x,y=r.uniform(0,2*W),r.uniform(0,2*H); a=r.normal(np.pi/2,.32) if r.random()<.75 else r.uniform(0,np.pi); l=r.exponential(95)+14
        d.line((x,y,x+np.cos(a)*l,y+np.sin(a)*l),fill=int(r.uniform(45,190)),width=1)
    sc=np.asarray(im.resize((W,H),Image.LANCZOS),float)/255*np.clip((mid-.2)*2.2,0,1)
    # places rubbed thin
    rub=np.clip((big-.56)*3,0,1)*np.clip((fin-.5)*5,0,1)*.38
    white=np.clip(np.maximum.reduce([bare*.96,cr*.85,sc*.62,rub]),0,1)
    # dirt and tired colour
    dk=np.clip(gf(np.clip(edge+cor,0,1),7)*.5*(.4+mid),0,.42); dk=np.maximum(dk,cs*.34); dk=np.maximum(dk,np.clip((nz(r,20)-.66)*2,0,1)*.2)
    tone=np.array([233,224,203.])*(1-.16*(gr[...,None]))*(1-.13*(fin[...,None]>.62)); dirt=np.array([44,29,17.])
    haze=.075                                                    # sun-bleached: the blacks are no longer black
    a2=haze+(1-haze)*dk; c2=(np.array([214,186,140.])*haze+dirt*((1-haze)*dk)[...,None])/a2[...,None] if 0 else (np.array([214,186,140.])*(haze*(1-dk))[...,None]+dirt*dk[...,None])/a2[...,None].clip(1e-6)
    A=white+(1-white)*a2; C=(tone*white[...,None]+c2*((1-white)*a2)[...,None])/A[...,None]
    return Image.fromarray(np.dstack([C,A*255]).clip(0,255).astype('uint8'),'RGBA')
for i,s in enumerate((3,8,21)):
    im=sheet(s); im.save(f'vhs/wear-{i}.webp',quality=62,alpha_quality=72,method=6)
