# a child's drawing of the club lights: wax crayon on black paper
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,math,random
W,H=2400,4200; rn=random.Random(4); nr=np.random.default_rng(4); k=3; g=np.zeros((H//k,W//k))
for s,a in((1,.55),(3,.3),(9,.15)): h=nr.random((H//k//s+2,W//k//s+2)); g+=a*np.asarray(Image.fromarray((h*255).astype('uint8')).resize((W//k,H//k),3),float)/255
tooth=np.asarray(Image.fromarray((g/g.max()*255).astype('uint8')).resize((W,H),3),np.float32)/255
pap=np.array([24,20,30.])[None,None]*(1+.5*(tooth[...,None]-.5)); out=np.broadcast_to(pap,(H,W,3)).astype(np.float32).copy()
def lay(draw,col,press=.62):
    m=Image.new('L',(W,H)); draw(ImageDraw.Draw(m)); bb=m.getbbox()
    if not bb: return
    x0,y0,x1,y1=max(0,bb[0]-6),max(0,bb[1]-6),min(W,bb[2]+6),min(H,bb[3]+6); q=np.asarray(m.crop((x0,y0,x1,y1)).filter(ImageFilter.GaussianBlur(1.6)),np.float32)/255; tt=tooth[y0:y1,x0:x1]; a=(np.clip((q*press*1.55-tt*.95+.30*q)*2.6,0,1)*q)[...,None]*.94; o=out[y0:y1,x0:x1]; o*=1-a; o+=np.array(col,np.float32)*(1+.16*(tt[...,None]-.5))*a
cx,cy=W*.5,H*.40; C=[(255,206,40),(255,122,38),(240,62,60),(255,70,160),(160,80,240),(66,96,245),(28,190,160),(255,206,40),(255,122,38)]
n=9
for q,c in enumerate(C): # every ray is scribbled to and fro, as a child fills a shape
    a0=-math.pi/2+(q-(n-1)/2)*.345
    for lay_ in range(4):
        def dr(d):
            P=[]; r=300+rn.uniform(0,40)
            while r<3000: w_=(.118,.104,.112,.085)[lay_]+rn.uniform(-.020,.016); s=1 if len(P)%2 else -1; a=a0+s*w_; P.append((cx+r*math.cos(a)+rn.gauss(0,7),cy+r*math.sin(a)+rn.gauss(0,7))); r+=rn.uniform(15,30)*(1+r/2400)*(1,1,1.25,1.5)[lay_]
            d.line(P,fill=255,width=(36,32,28,24)[lay_],joint='curve')
        lay(dr,c if lay_<3 else tuple(min(255,v*1.14+14) for v in c),(.40,.44,.50,.66)[lay_])
def L(pts,w=20): return lambda d: d.line(pts,fill=255,width=w,joint='curve')
def circ(x,y,r,rr=1.06): return [(x+r*(1+.03*math.sin(3*t))*math.cos(t),y+r*(1+.03*math.cos(2*t))*math.sin(t)) for t in np.linspace(0,6.4*rr/1.06,50)]
Wt=(246,240,226)
# the mirror ball, as a child sees it
bx,by,br=W*.5,H*.092,200
lay(lambda d: d.ellipse((bx-br,by-br,bx+br,by+br),fill=255),(120,112,140),.50); lay(L([(bx,0),(bx+4,by-br)],22),Wt); lay(L(circ(bx,by,br),30),Wt,.9)
for t in(-.66,-.33,0,.33,.66): hw=br*math.sqrt(1-t*t); lay(L([(bx-hw+u*hw*2/8+rn.gauss(0,3),by+t*br+18*math.sin(u/8*math.pi)+rn.gauss(0,4)) for u in range(9)],13),Wt,.7); lay(L([(bx+t*br*math.cos(u)*1.0,by+br*math.sin(u)) for u in np.linspace(-1.5,1.5,14)],13),Wt,.7)
for _ in range(16): a,r=rn.uniform(0,6.3),rn.uniform(0,.8)*br; x,y=bx+r*math.cos(a),by+r*math.sin(a); lay(L([(x-20+i%2*40,y-18+i*6) for i in range(7)],11),rn.choice(C),.7)
# the two of them, hand in hand, one big and one small
def w2(p,c,w=30,pr=.72): lay(L([(x+rn.gauss(0,2.5),y+rn.gauss(0,2.5)) for x,y in p],w),c,pr); lay(L([(x+rn.gauss(4,4),y+rn.gauss(2,4)) for x,y in p],int(w*.6)),c,pr*.8)
def man(x,y,s,c,hand,up,hair):
    def fill(d): d.ellipse((x-74*s,y-76*s,x+74*s,y+76*s),fill=255)
    lay(fill,(255,214,176),.50); w2(circ(x,y,76*s),Wt,20); body=[(x-50*s,y+96*s),(x+50*s,y+96*s),(x+78*s,y+290*s),(x-78*s,y+290*s),(x-50*s,y+96*s)]
    for k in range(3): lay(L([(x+(-1 if i%2 else 1)*(44+26*i/15)*s+rn.gauss(0,5),y+(100+i*12.5)*s) for i in range(16)],int(27*s+6)),c,.62)
    w2(body,c,20); w2([(x-32*s,y+290*s),(x-42*s,y+430*s),(x-86*s,y+434*s)],Wt,24); w2([(x+32*s,y+290*s),(x+42*s,y+430*s),(x+86*s,y+434*s)],Wt,24); w2([(x+(46 if hand>0 else -46)*s,y+130*s),(x+hand*150*s,y+215*s)],c,24); w2([(x-(46 if hand>0 else -46)*s,y+130*s),(x-hand*132*s,y+30*s),(x-hand*(150)*s,y-60*s)],c,24)
    for q in(-1,1): lay(L([(x+q*26*s,y-16*s),(x+q*26*s,y-4*s)],int(13*s+5)),(40,26,30),1)
    lay(L([(x-36*s,y+20*s),(x-16*s,y+40*s),(x+14*s,y+41*s),(x+36*s,y+19*s)],int(9*s+5)),(214,40,60),1); w2([(x+(-78+i*13)*s,y+(-58-(34 if i%2 else 4))*s) for i in range(13)],hair,16)
man(W*.265,H*.812,.98,(66,96,245),1,1,(120,70,40)); man(W*.398,H*.8395,.66,(255,70,160),-1,1,(120,70,40)); kx,ky=W*.398,H*.8395-64
w2([(kx-44,ky-22),(kx-54,ky-84),(kx-24,ky-52),(kx,ky-96),(kx+24,ky-52),(kx+54,ky-84),(kx+44,ky-22),(kx-44,ky-22)],(255,206,40),17)
for x,y,r_,c_ in((W*.70,H*.848,92,(255,206,40)),(W*.845,H*.886,56,(28,190,160))): w2([(x+(r_ if i%2==0 else r_*.42)*math.cos(-1.57+i*.6283),y+(r_ if i%2==0 else r_*.42)*math.sin(-1.57+i*.6283)) for i in range(11)],c_,22)
for _ in range(900): x,y=rn.uniform(0,W),rn.gauss(H*.3,H*.22); q=rn.choice(C); lay_=None; X_,Y_=int(x),int(max(4,min(H-5,y))); out[Y_-rn.randint(1,3):Y_+2,X_-rn.randint(1,3):X_+2]=q # crumbs of wax
Image.fromarray(out.clip(0,255).astype('uint8')).save('s3/t/crayon.png')
