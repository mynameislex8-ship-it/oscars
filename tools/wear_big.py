"The same wear, drawn at the size of a photograph, with a height picture for the light. Wear of an old rental box: rubbed edges, soft white corners, creases, fine scratches and a little dirt. Three different sheets."
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
K=3.68; W,H=1856,2944
def nz(r,s):
    a=gf(r.standard_normal((H,W)),s,mode='wrap'); return (a-a.min())/(a.max()-a.min())
def sheet(seed):
    r=np.random.default_rng(seed); yy,xx=np.mgrid[0:H,0:W].astype(float)
    big,mid,fin,gr=nz(r,46*K),nz(r,9*K),.6*nz(r,2.4*K)+.4*nz(r,3),nz(r,1.1)
    rough=.5*mid+.33*fin+.17*gr
    dl,dr,dt,db=xx,W-1-xx,yy,H-1-yy
    # bare board: paper rubbed off along the edges, most of all in the corners
    lim=lambda d,w:np.clip(1-d/(w*K*(.26+1.22*big)),0,1)
    edge=np.maximum.reduce([lim(dl,11),lim(dr,15),lim(dt,12),lim(db,17)])
    cor=np.zeros((H,W))
    for cx,cy,s in((0,0,24),(W,0,40),(0,H,34),(W,H,56)):
        s*=r.uniform(.62,1.0)*K; cor=np.maximum(cor,np.clip(1-((abs(xx-cx)**1.25+abs(yy-cy)**1.25)**.8)/s,0,1))
    bare=np.clip((edge*.62+cor*.95+rough*.85-.86)*7,0,1)
    # creases: a pale broken line with a shadow beside it
    im=Image.new('L',(W,H)); d=ImageDraw.Draw(im); sh=Image.new('L',(W,H)); e=ImageDraw.Draw(sh)
    def line(p,q,w,amp=3,n=60):
        w=max(1,round(w*K*.8)); amp*=K*.62
        t=np.linspace(0,1,n); j=np.cumsum(r.standard_normal(n))*.35*amp; j-=np.linspace(j[0],j[-1],n)
        a=np.array(p,float);b=np.array(q,float);u=(b-a)/np.linalg.norm(b-a);v=np.array([-u[1],u[0]])
        P=[tuple(a+(b-a)*k+v*z) for k,z in zip(t,j)]; d.line(P,fill=255,width=w); e.line([(x+2*K,y+2.5*K) for x,y in P],fill=255,width=w+round(4*K))
    k=K*r.uniform(70,105); line((W,H-k),(W-k*r.uniform(.8,1.15),H),3)
    if seed%2: k=K*r.uniform(46,70); line((W-k,0),(W,k*r.uniform(.8,1.3)),2)
    else: k=K*r.uniform(50,80); line((0,H-k),(k*.9,H),2)
    line((19*K,-4),((20+r.uniform(-2,2))*K,H+4),2,1.0,140)            # the fold beside the spine
    y=r.uniform(.56,.66)*H; line((W,y),(W-K*r.uniform(90,170),y+K*r.uniform(-34,34)),2,5)
    cr=np.asarray(im,float)/255; cs=gf(np.asarray(sh,float)/255,2.2*K)
    cr=gf(cr,1.1)*np.clip((rough-.30)*5,.18,1)
    # hair scratches from years on the shelf
    im=Image.new('L',(W,H)); d=ImageDraw.Draw(im)
    for _ in range(150):
        x,y=r.uniform(0,W),r.uniform(0,H); a=r.normal(np.pi/2,.32) if r.random()<.75 else r.uniform(0,np.pi); l=(r.exponential(60)+10)*K*.8
        d.line((x,y,x+np.cos(a)*l,y+np.sin(a)*l),fill=int(r.uniform(45,190)),width=1)
    sc=np.asarray(im,float)/255*np.clip((mid-.2)*2.2,0,1)
    # places rubbed thin
    rub=np.clip((big-.56)*3,0,1)*np.clip((fin-.5)*5,0,1)*.16
    white=np.clip(np.maximum.reduce([bare*.96,cr*.85,sc*.62,rub]),0,1)
    # dirt and tired colour
    dk=np.clip(gf(np.clip(edge+cor,0,1),7*K)*.5*(.4+mid),0,.42); dk=np.maximum(dk,cs*.34); dk=np.maximum(dk,np.clip((nz(r,20*K)-.66)*2,0,1)*.2)
    tone=np.array([233,224,203.])*(1-.16*(gr[...,None]))*(1-.13*(fin[...,None]>.62)); dirt=np.array([44,29,17.])
    haze=.03                                                    # sun-bleached: the blacks are no longer black
    a2=haze+(1-haze)*dk; c2=(np.array([214,186,140.])*haze+dirt*((1-haze)*dk)[...,None])/a2[...,None] if 0 else (np.array([214,186,140.])*(haze*(1-dk))[...,None]+dirt*dk[...,None])/a2[...,None].clip(1e-6)
    A=white+(1-white)*a2; C=(tone*white[...,None]+c2*((1-white)*a2)[...,None])/A[...,None]
    hh=gf(np.clip(1-.55*bare-.5*cs+.35*cr-.10*sc,0,1.4),1.0)+.05*gr; hh=(hh-hh.min())/(hh.max()-hh.min())
    return Image.fromarray((hh*255).astype('uint8')),Image.fromarray((np.clip(white*1.3,0,1)*255).astype('uint8')),Image.fromarray(np.dstack([C,A*255]).clip(0,255).astype('uint8'),'RGBA')

import sys,json
if __name__=='__main__':
    for i,q in enumerate((3,8,21)):
        h_,w_,im=sheet(q); im.save(f's3/t/wear-{i}.png'); h_.save(f's3/t/wear-{i}-h.png'); w_.save(f's3/t/wear-{i}-w.png')
