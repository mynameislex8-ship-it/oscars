"""The people who dance behind the tape → s3/t/crowd.png (4.42 x 1.7 units). Each has a pose; crisp and black, so they read as people."""
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,math
W,H=3536,1360; u=H/1.7; X0=-2.21
def person(x,top,s,P,flip=1,hair='short',soft=2.2,val=255):
    """top: height of the crown. P: sway, tilt of head, left elbow, left hand, right elbow, right hand (in heads-and-shoulders units from the neck)"""
    im=Image.new('L',(W,H)); d=ImageDraw.Draw(im); O=(x,top-.25*s)
    T=lambda p: ((O[0]+flip*p[0]*s-X0)*u,H-(O[1]+p[1]*s)*u)
    def cap(a,b,ra,rb):
        (ax,ay),(bx,by)=T(a),T(b); ra,rb=ra*s*u,rb*s*u; L=math.hypot(bx-ax,by-ay) or 1; nx,ny=-(by-ay)/L,(bx-ax)/L
        d.polygon([(ax+nx*ra,ay+ny*ra),(bx+nx*rb,by+ny*rb),(bx-nx*rb,by-ny*rb),(ax-nx*ra,ay-ny*ra)],fill=255); d.ellipse((ax-ra,ay-ra,ax+ra,ay+ra),fill=255); d.ellipse((bx-rb,by-rb,bx+rb,by+rb),fill=255)
    sw,ti,le,lh,re,rh=P; hx=ti; c=(hx,.135)
    T0=T; T=lambda p: T0((p[0],p[1]-.045)) # a short neck
    cap((hx*1.05,.165),(hx*.9,.085),.078,.055); cap((hx*.5,.07),(0,-.03),.056,.064) # skull and jaw, neck
    if hair=='long': cap((hx*1.15,.19),(hx*1.1-.05,.0),.088,.060); cap((hx-.06,.03),(hx*.6-.085,-.16),.058,.030)
    if hair=='bun': cap((hx*1.3-.02,.275),(hx*1.3-.02,.275),.042,.042); cap((hx*1.1,.18),(hx*1.1,.17),.086,.084)
    if hair=='curly': [cap((hx+.075*math.cos(a),.185+.062*math.sin(a)),)*1 if 0 else cap((hx+.075*math.cos(a),.185+.062*math.sin(a)),(hx,.18),.040,.05) for a in np.linspace(-.5,3.6,9)]
    if hair=='cap': cap((hx-.02,.20),(hx+.03,.20),.083,.078); cap((hx+.06,.175),(hx+.155,.165),.016,.010)
    T=T0
    cap((-.085,-.085),(.085,-.085),.058,.058); cap((-.155,-.115),(.155,-.115),.055,.055); cap((0,-.17),(sw*.5,-.42),.150,.112); cap((sw*.5,-.42),(sw,-.62),.112,.148); cap((sw-.06,-.62),(sw*.4-.09,-1.15),.088,.060); cap((sw+.06,-.62),(sw*.4+.12,-1.15),.088,.060)
    for q,e,h in((-1,le,lh),(1,re,rh)):
        sh=(q*.165,-.115); cap(sh,e,.054,.040); cap(e,h,.040,.026); dx,dy=h[0]-e[0],h[1]-e[1]; L=math.hypot(dx,dy); dx,dy=dx/L,dy/L; m=(h[0]+dx*.038,h[1]+dy*.038); cap(h,m,.027,.034)
        for k,(a,l) in enumerate(((-.42,.050),(-.14,.066),(.14,.064),(.42,.050),(1.15,.045))): a*=q*flip; cap((m[0]+.018*(k-1.5)*-dy*q*flip,m[1]+.018*(k-1.5)*dx*q*flip),(m[0]+(dx*math.cos(a)-dy*math.sin(a))*l,m[1]+(dx*math.sin(a)+dy*math.cos(a))*l),.011,.008)
    a=np.asarray(im.filter(ImageFilter.GaussianBlur(.0055*s*u)),np.float32)/255; a=np.clip((a-.42)*9,0,1); return np.asarray(Image.fromarray((a*val).astype('uint8')).filter(ImageFilter.GaussianBlur(soft)),np.float32)
UP=(.05,.03,(-.33,.06),(-.25,.36),(.30,.10),(.17,.40)); ONE=(-.06,-.035,(-.36,-.27),(-.20,-.08),(.29,.13),(.33,.44)); HEAD=(.08,-.03,(-.31,.13),(-.07,.31),(.34,.05),(.30,.35)); WAVE=(-.05,.04,(-.35,.02),(-.40,.33),(.35,-.25),(.24,-.04)); CLAP=(.04,.02,(-.27,.12),(-.05,.40),(.27,.14),(.04,.41)); LOW=(.07,-.04,(-.34,-.30),(-.38,-.05),(.33,-.28),(.20,-.07))
if __name__=='__main__':
    A=np.zeros((H,W),np.float32); far=[(-1.98,1.20,.62,UP,1,'short'),(-1.66,1.16,.60,WAVE,1,'long'),(-1.22,1.22,.62,CLAP,-1,'curly'),(-.85,1.18,.6,ONE,1,'cap'),(-.4,1.2,.62,UP,-1,'bun'),(.1,1.19,.6,HEAD,1,'short'),(.55,1.21,.62,WAVE,-1,'curly'),(.95,1.19,.60,UP,1,'long'),(1.37,1.21,.62,ONE,1,'short'),(1.72,1.18,.6,CLAP,-1,'bun'),(2.05,1.2,.62,UP,1,'cap')]
    for q in far: A=np.maximum(A,person(*q[:4],flip=q[4],hair=q[5],soft=4,val=150))
    near=[(-1.93,1.17,.92,WAVE,-1,'short'),(-1.46,1.26,.95,ONE,-1,'curly'),(-1.02,1.20,.92,HEAD,1,'long'),(-.5,1.22,.95,UP,1,'short'),(.0,1.20,.9,LOW,1,'cap'),(.52,1.20,.92,CLAP,1,'bun'),(1.17,1.25,.95,HEAD,-1,'long'),(1.62,1.19,.92,UP,1,'cap'),(2.05,1.2,.9,ONE,1,'short')]
    for q in near: A=np.maximum(A,person(*q[:4],flip=q[4],hair=q[5]))
    k=Image.new('L',(W,H),0); Image.merge('RGBA',(k,k,k,Image.fromarray(A.clip(0,255).astype('uint8')))).save('s3/t/crowd.png')
    lo=Image.open('s3/t/low.png').resize((W,H)); k=Image.open('s3/t/crowd.png'); o=Image.new('RGB',(W,H)); o.paste(lo); o.paste(k,(0,0),k); o.resize((1500,577),3).save('tr/ck.jpg',quality=92)
