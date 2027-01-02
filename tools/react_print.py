"""From the drawing to a sticker that was printed, cut, stuck on and rubbed. react10/*.art.png -> react10/*.png"""
import numpy as np,cv2,math,sys,glob,os
from multiprocessing import Pool
from scipy.ndimage import binary_fill_holes
B=lambda a,s: cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
def noise(r,s,n,sx=None): a=r.standard_normal((n,n)).astype(np.float32); a=cv2.GaussianBlur(a,(0,0),sigmaX=sx or s,sigmaY=s) if s else a; return a/(a.std()*2+1e-9)
L0=np.array([-.5,-.68,.54])
def light(h,k): gy,gx=np.gradient(h); nx,ny,nz=-gx*k,-gy*k,1.; q=np.sqrt(nx*nx+ny*ny+1); nx,ny,nz=nx/q,ny/q,nz/q; d=nx*L0[0]+ny*L0[1]+nz*L0[2]; rz=2*d*nz-L0[2]; return d,np.clip(rz,0,1),nx,ny
KIND={1:'paper',2:'fluo',3:'dymo',4:'tape',5:'foil',6:'holo',7:'vinyl',8:'puffy',9:'stamp',10:'scraps'}
V2={'a-perfect':'gold','a-iconic':'holo','a-under':'fluo','a-weird':'gloss','a-stunning':'gloss'}
VK=dict(chorei='label',destruiu='label',dormi='label',sempal='label',pulei='label',uau='label',rialto='label',duasvezes='scraps',supere='fluo',oscar='gold',obra='gold',obra2='gold',nada='gloss')
def make(f):
    nm=os.path.basename(f).split('.')[0]; kind='cut' if 'vrd' in f or nm[:2]=='b-' else V2.get(nm,'label') if nm[:2]=='a-' else VK[nm] if nm in VK else KIND[int(nm[:2])]; seed=sum(map(ord,f)); r=np.random.default_rng(seed); im=cv2.cvtColor(cv2.imread(f,-1),cv2.COLOR_BGRA2RGBA).astype(np.float32); n=im.shape[0]; yy,xx=np.mgrid[0:n,0:n].astype(np.float32); a=im[...,3]/255; col=im[...,:3]
    if kind=='cut': # scissors: the edge wanders, and the print sits a little beside the middle
        q=noise(r,88,n)*5.0+noise(r,26,n)*.9; al=cv2.remap(a,(xx+q).astype(np.float32),(yy+np.roll(q,90,0)).astype(np.float32),cv2.INTER_LINEAR); K=np.float32([[1,0,r.uniform(-5,5)],[0,1,r.uniform(-5,5)]]); col=cv2.warpAffine(col,K,(n,n)); pr=cv2.warpAffine(a,K,(n,n)); col=col*pr[...,None]+np.array([243,239,230])*(1-pr[...,None]); a=al
    if f.endswith('07-cry.art.png'): # the letters weep
        rn=np.random.default_rng(3); c0=col[a>.9].mean(0)
        for x,l in((205,150),(345,70),(452,215),(560,95),(672,60),(742,190),(858,120),(905,45)):
            ys=np.nonzero(a[:,x]>.5)[0]
            if len(ys):
                y=int(ys[-1]); m=np.zeros_like(a); cv2.line(m,(x,y-18),(x,y+l),1,15,cv2.LINE_AA); cv2.circle(m,(x,y+l),12,1,-1,cv2.LINE_AA); m=np.clip(m,0,1); a=np.maximum(a,m)
        m=cv2.GaussianBlur((a>.5).astype(np.float32),(0,0),4); a=np.maximum(a,np.clip((m-.5)*6,0,1)); col=np.where(a[...,None]>0,c0,col)
    bw={'paper':17,'foil':15,'holo':15,'vinyl':19,'puffy':0,'stamp':0,'scraps':0,'dymo':0,'tape':0,'fluo':0,'label':0,'gold':0,'gloss':0,'cut':0}[kind]; solid=(a>.5); filled=binary_fill_holes(solid) if kind in('paper','vinyl','foil','holo') else solid
    dist=cv2.distanceTransform((~filled).astype(np.uint8),cv2.DIST_L2,5); inn=cv2.distanceTransform(filled.astype(np.uint8),cv2.DIST_L2,5); mask=np.clip(bw-dist+.5+noise(r,7,n)*.5,0,1) if bw else a.copy()
    if bw: mask=np.clip((B(binary_fill_holes(B(mask,5)>.5),1.0)-.2)/.6,0,1)
    edge=cv2.distanceTransform((mask>.5).astype(np.uint8),cv2.DIST_L2,5); grain=noise(r,.7,n)*.018+noise(r,2.2,n)*.014+noise(r,40,n)*.03; pap=np.array([247,240,224],np.float32)*(1+grain[...,None])
    ink=a.copy(); M=np.float32([[1,0,r.uniform(-2.5,2.5)],[0,1,r.uniform(-2.5,2.5)]])
    wear=noise(r,2.6,n)*.5+noise(r,13,n)*.62; big=noise(r,70,n)
    def rubbed(k,near): return np.clip((wear+near-k)*3.2,0,1)
    alpha=mask; spec=0
    if kind in('paper','vinyl','stamp','scraps','fluo','label','gloss','cut'):
        if bw: ink=cv2.warpAffine(ink,M,(n,n)); col=cv2.warpAffine(col,M,(n,n))
        k_={'paper':1.16,'vinyl':1.35,'stamp':1.5,'scraps':1.45,'fluo':1.28,'label':1.20,'gloss':1.30,'cut':1.08}[kind]; nr=np.clip(1-edge/({'paper':30,'vinyl':34}.get(kind,16)),0,1)*.75; rb=rubbed(k_,nr)*ink
        cr=np.zeros_like(a) # a crease or two
        for _ in range({'paper':2,'vinyl':1,'stamp':1,'scraps':0,'fluo':2,'label':2,'gloss':2,'cut':2}[kind]): t=r.uniform(0,math.pi); px,py=n/2+r.uniform(-.3,.3)*n,n/2+r.uniform(-.3,.3)*n; d=(xx-px)*math.sin(t)-(yy-py)*math.cos(t)+noise(r,26,n)*3; cr+=np.exp(-(d/2.0)**2)*np.clip(noise(r,34,n)*1.2+.35,0,1)
        rb=np.maximum(rb,np.clip(cr*1.1-.25,0,1)*ink*.85); tone=(1+grain*1.5+big*.035)[...,None]; base=pap if kind!='fluo' else np.array([250,246,236],np.float32)*(1+grain[...,None]); c=col*tone*(1-(rb*.92*ink)[...,None])+base*(rb*.92*ink)[...,None]; w=ink[...,None] if bw else 1; out=c*w+base*(1-w) if bw else c
        out=np.clip(out+((np.roll(cr,2,0)-cr)*24)[...,None],0,255); d,rz,_,_=light(noise(r,55,n)*26+B(mask,3)*3,.10); out*=(.90+.18*np.clip(d/.54,0,1.4))[...,None]
        if kind=='cut': # cheap matte print that has faded in blotches; black turned to dark grey
            fd=np.clip(.17+noise(r,24,n)*.11+noise(r,4,n)*.08+noise(r,70,n)*.13,0,.5)*a; fd*=.55+.45*np.clip(col.mean(-1)/120,0,1); out=out*(1-fd[...,None]*.62)+np.array([240,234,220])*(fd*.62)[...,None]; out=out*.94+12; out*=(1+noise(r,1.1,n)*.05)[...,None]; e_=np.clip(1-edge/4.5,0,1)*np.clip(noise(r,9,n)*.9+.75,0,1); out=out*(1-e_[...,None]*.8)+np.array([245,240,230])*(e_*.8)[...,None]
        if kind in('label','scraps'): # years in a shop: yellowed edges, thumb marks, ink that did not take everywhere
            old=np.clip(1-edge/70,0,1)*.55+np.clip(big-.1,0,1)*.55+np.clip(noise(r,17,n)-.45,0,1)*.30; out*=1-np.clip(old,0,1)[...,None]*np.array([.05,.11,.24]); dk=np.clip((110-col.mean(-1))/80,0,1)*a; out+=(dk*np.clip(noise(r,1.6,n)*.6+noise(r,6,n)*.5,0,1)*46)[...,None]
        b_=np.clip(1-edge/3.2,0,1)*mask; gy,gx=np.gradient(B(mask,1.4)); out=np.clip(out+((gx*.5+gy*.68)*150)[...,None]+(b_*10)[...,None],0,255)
        sheen=np.exp(-((xx*.6+yy*.8-n*.60+big*60)/95)**2)*{'paper':.10,'vinyl':.24,'fluo':.10,'gloss':.26}.get(kind,.0); out=out*(1-sheen[...,None])+255*sheen[...,None]
        if kind=='fluo': # cuts against swapping the label
            sl=np.zeros_like(a)
            for t in(-.9,-.25,.45,1.1): x,y=n/2+math.cos(t*2)*n*.30,n/2+math.sin(t*2)*n*.22; cv2.ellipse(sl,(int(x),int(y)),(58,58),t*57,20,110,1,2,cv2.LINE_AA)
            out*=(1-.42*sl)[...,None]; out+=(np.roll(sl,2,0)*38)[...,None]
    if kind=='dymo':
        t=np.clip((col.min(-1)-150)/70,0,1)*a; t=B(t,1.2); base=np.median(col[(a>.9)&(t<.05)],axis=0); h=B(t,2.6)*13+noise(r,30,n)*1.3+noise(r,6,n)*.12; d,rz,_,_=light(h,1.0); stress=np.clip(t*1.15+noise(r,2,n)*.10*t,0,1); halo=np.clip(B(t,7)-t*.5,0,1)*.20; c=base*(.72+.55*d)[...,None]; out=c*(1-(stress*.93+halo*(1-stress))[...,None])+np.array([248,246,240])*(.80+.34*d)[...,None]*(stress*.93+halo*(1-stress))[...,None]; gl=np.clip(rz,0,1)**26*.75+np.exp(-((yy+xx*.06-n*.44+noise(r,60,n)*16)/16)**2)*.20; out=out*(1-gl[...,None])+255*gl[...,None]; b=np.clip(1-edge/5,0,1); out*=(1-.25*b)[...,None]; spec=1
        sc=rubbed(1.7,0)*.35; out=out*(1-sc[...,None])+225*sc[...,None]
    if kind=='tape':
        T=np.median(col[(a>.9)&(col.sum(-1)>450)],axis=0); txt=np.clip((430-col.sum(-1))/260,0,1)*a; u,v=xx,yy; T=np.array([240,219,170.]); cre=noise(r,7,n,1.3)*.42+noise(r,12,n,3.4)*.5; d,rz,_,_=light(cre*.95+noise(r,26,n)*1.2,1.0); out=T*(.68+.60*d+grain*1.5+big*.05)[...,None]; tx=np.clip(txt*(1+noise(r,2,n)*.10)+B(txt,4)*.12,0,1)*(.92+.08*np.clip(cre,-1,1)); out=out*(1-tx[...,None])+np.array([30,29,40])*tx[...,None]
        xs=np.nonzero(a>.5); rag=noise(r,3.2,n,60)*9+noise(r,1.1,n,60)*4; ix=np.clip(xx+rag*1.0,0,n-1); alpha=cv2.remap(a,ix.astype(np.float32),yy,cv2.INTER_LINEAR); txt_=1; alpha=alpha*.955
    if kind=='foil':
        g=col.mean(-1)/255; R=np.clip((g-.36)/.62,0,1)*a; neg=np.clip((.25-g)*4,0,1)*a; body=np.clip(inn/15,0,1); h=B(R,2.4)*9+np.sqrt(np.clip(1-(1-body)**2,0,1))*7-B(neg,2.2)*12+noise(r,9,n)*.55+noise(r,2.4,n)*.10+noise(r,34,n)*2.4; d,rz,_,_=light(h,.62); v=np.clip(.40+(d-.54)*.95+np.exp(-((xx*.55+yy*.83-n*.60+big*70)/88)**2)*.20+R*.10,0,1)
        sT=np.array([[0,74,44,10],[.22,132,84,20],[.45,203,143,38],[.62,232,179,66],[.8,250,216,120],[1,255,246,204]]); c=np.stack([np.interp(v,sT[:,0],sT[:,i]) for i in(1,2,3)],-1); rb=np.maximum(rubbed(1.25,np.clip(1-inn/20,0,1)*.9),rubbed(1.55,R*.35))*a; ik=(a*(1-rb))[...,None]; out=pap*(1-ik)+c*ik; out*=(.95+.1*B(mask,2))[...,None]
    if kind=='gold': # a flat gold star with typed letters: thin foil that has wrinkled
        g=col.mean(-1)/255; blk=np.clip((.42-g)*4,0,1)*a; R=np.clip((g-.62)/.3,0,1)*a; body=np.clip(inn/11,0,1); cr=np.zeros_like(a)
        for _ in range(7): t=r.uniform(0,math.pi); px,py=n/2+r.uniform(-.3,.3)*n,n/2+r.uniform(-.3,.3)*n; d=(xx-px)*math.sin(t)-(yy-py)*math.cos(t)+noise(r,30,n)*14; al=(xx-px)*math.cos(t)+(yy-py)*math.sin(t); cr+=np.exp(-(d/5.)**2)*np.clip(1-np.abs(al)/r.uniform(70,210),0,1)*r.uniform(.5,1)
        h=B(R,2)*6+np.sqrt(np.clip(1-(1-body)**2,0,1))*7+cr*7+noise(r,8,n)*.35+noise(r,40,n)*3.2; d,rz,_,_=light(h,.62); v=np.clip(.47+(d-.54)*.92+np.exp(-((xx*.55+yy*.83-n*.52+big*80)/110)**2)*.22,0,1); sT=np.array([[0,74,48,14],[.22,136,94,30],[.45,196,148,58],[.62,222,178,88],[.8,243,213,140],[1,255,246,214]]); sT=np.array([[0,40,42,48],[.22,98,101,108],[.45,160,163,170],[.62,196,199,204],[.8,228,230,233],[1,255,255,255]]) if nm=='a-perfect' else sT; c=np.stack([np.interp(v,sT[:,0],sT[:,i]) for i in(1,2,3)],-1); rb=np.maximum(rubbed(1.30,np.clip(1-inn/16,0,1)*.9),0)*a; out=c*(1-rb[...,None])+pap*rb[...,None]; tx=(blk*np.clip(1.0-np.clip(noise(r,1.8,n)*.7+noise(r,9,n)*.4-.35,0,1)*.8,0,1))[...,None]; out=out*(1-tx)+np.array([30,22,18])*tx
    if kind=='holo':
        g=col.mean(-1)/255; blk=np.clip((.55-g)/.35,0,1)*a; wv=noise(r,24,n)*.10+noise(r,80,n)*.55; ph=(xx*.75+yy*.9)/n*2.3+wv; rgb=np.stack([.70+.34*np.cos(2*math.pi*(ph+q)) for q in(0,.33,.67)],-1); lum=.90+.16*np.cos(2*math.pi*((xx*.9-yy*.5)/n*2.0+wv*1.4)); tile=((xx//26).astype(int)*7+(yy//26).astype(int)*13)%11/11.; rgb=rgb*(lum+.07*tile)[...,None]; spark=(r.random((n,n))>.9975).astype(np.float32); spark=np.clip(B(spark,1.3)*9,0,1)*np.clip(lum,0,1); fo=np.clip(rgb*255+34,0,255)+spark[...,None]*120; rb=rubbed(1.5,np.clip(1-inn/14,0,1)*.6)*a; ik=a[...,None]; bk=(blk*(1-rb*.8))[...,None]; c=fo*(1-bk)+np.array([20,17,20])*bk; out=pap*(1-ik)+c*ik; gl=np.exp(-((xx*.7+yy*.7-n*.52+big*80)/34)**2)*.42; out=out*(1-gl[...,None])+255*gl[...,None]
    if kind=='puffy':
        Rr=74; e=np.clip(inn/Rr,0,1); h=np.sqrt(np.clip(1-(1-e)**2,0,1)); h=B(h,7)*64+noise(r,40,n)*3.5; d,rz,nx,ny=light(h,1.0); out=col*(.58+.66*np.clip(d,0,1.1))[...,None]; rim=np.clip(1-inn/9,0,1); out*=(1-.16*rim)[...,None]; gl=np.clip(rz,0,1)**34*.95+np.clip((-ny)*.8-.28,0,1)*.28; bounce=np.clip(ny*.9-.38,0,1)*.30; out=out*(1-gl[...,None])+255*gl[...,None]; out=out+np.array([255,190,170])*bounce[...,None]*.5
        seam=np.exp(-((inn-15)/2.2)**2)*.14; out*=(1-seam)[...,None]; sc=rubbed(1.9,0)*.25; out=out*(1-sc[...,None])+240*sc[...,None]; spec=1
    if kind=='stamp': out*=(.97+.05*noise(r,30,n))[...,None]
    # one place comes loose: folded back, the paper side shows
    fl=np.zeros_like(a)
    if (kind in('paper','foil','fluo','vinyl','stamp','holo') and seed%3!=1) or nm in('chorei','sempal','rialto','nada','a-damaged','a-score','a-weird'):
        t=math.radians({0:-38,2:142,1:30}[seed%3]+r.uniform(-8,8)); ux,uy=math.cos(t),math.sin(t); pr=(xx*ux+yy*uy); mx=pr[mask>.5].max(); dp={'stamp':70,'vinyl':34}.get(kind,48); tt=pr-(mx-dp); keep=np.clip(-tt,0,1); mxp=(xx-2*tt*ux).astype(np.float32); myp=(yy-2*tt*uy).astype(np.float32); fl=cv2.remap(mask.astype(np.float32),mxp,myp,cv2.INTER_LINEAR)*np.clip(-tt+.5,0,1); s_=B(np.roll(fl,(9,7),(0,1)),9)*.55*keep; out=out*(1-s_)[...,None]; sh=np.interp(-tt,[0,8,26,70],[1.02,1.07,.95,.84]); bk=np.array([240,231,211])*(sh*(1+grain))[...,None]; out=out*(1-fl[...,None])+bk*fl[...,None]; alpha=np.maximum(alpha*keep,fl)
    hi=np.clip(1-edge/2.5,0,1)*.0; lift={'puffy':2.0,'dymo':1.3,'scraps':.8,'tape':.6}.get(kind,1.0); s1=B(np.roll(alpha,(int(4*lift),int(3*lift)),(0,1)),3*lift)*.50; s2=B(np.roll(alpha,(int(12*lift),int(7*lift)),(0,1)),12*lift)*.30; sa=np.clip(s1+s2,0,.72); Aa=alpha+sa*(1-alpha); rgb=(np.clip(out,0,255)*alpha[...,None]+np.array([16,8,6])*(sa*(1-alpha))[...,None])/np.maximum(Aa,1e-5)[...,None]
    cv2.imwrite(f.replace('.art',''),cv2.cvtColor(np.dstack([np.clip(rgb,0,255),Aa*255]).astype(np.uint8),cv2.COLOR_RGBA2BGRA)); return f
if __name__=='__main__':
    cv2.setNumThreads(1); L=sorted(glob.glob(sys.argv[1] if len(sys.argv)>1 else 'react10/*.art.png'))
    with Pool(3) as p: list(p.imap_unordered(make,L))
