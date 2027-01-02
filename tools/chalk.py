"""Chalk on the floor of the club → s3/t/chalk-a.png (hopscotch), chalk-b.png (the steps of a dance, one big pair of shoes and one small)"""
from PIL import Image,ImageDraw,ImageFilter,ImageFont
import numpy as np,math,random
W,H=2400,2480; F=2.75 # the floor is seen very flat: everything is drawn that much longer
nr=np.random.default_rng(4); g=np.zeros((H,W),np.float32)
for sx,a in((5,.34),(11,.40),(30,.26)): sy=int(sx*F); h=nr.random((H//sy+2,W//sx+2)); g+=a*np.asarray(Image.fromarray((h*255).astype('uint8')).resize(((W//sx+2)*sx,(H//sy+2)*sy),3),np.float32)[:H,:W]/255 # the grain of the boards, long like everything else
g=(g-g.min())/(g.max()-g.min()); tooth=np.clip((g-.5)*1.9+.5,0,1)
class Chalk:
    def __init__(s): s.c=np.zeros((H,W,3),np.float32); s.a=np.zeros((H,W),np.float32); s.r=random.Random(3)
    def lay(s,draw,col,press=.7,blur=2.2):
        m=Image.new('L',(W,H)); draw(ImageDraw.Draw(m)); q=np.asarray(m.filter(ImageFilter.GaussianBlur(blur)),np.float32)/255; a=np.clip((q*press*1.50-tooth*1.06+.10*q)*3.2,0,1)*q; d=np.asarray(m.filter(ImageFilter.GaussianBlur(26)),np.float32)/255*.11; a=np.maximum(a*.88,d); s.c=s.c*(1-a[...,None])+np.array(col,np.float32)*a[...,None]; s.a=a+s.a*(1-a)
    def line(s,P,col,w=20,press=.7): # a hand that goes over the line twice
        for k in range(2):
            Q=[]
            for (ax,ay),(bx,by) in zip(P,P[1:]):
                n=max(2,int(math.hypot(bx-ax,(by-ay)/F)/46)); Q+=[(ax+(bx-ax)*i/n+s.r.gauss(0,3.2),ay+(by-ay)*i/n+s.r.gauss(0,3.2*F)) for i in range(n)]
            Q.append(P[-1]); s.lay(lambda d: [d.ellipse((x-w/2,y-w*F/2*.62,x+w/2,y+w*F/2*.62),fill=255) for (a,b),(c,e) in zip(Q,Q[1:]) for t in np.linspace(0,1,max(2,int(math.hypot(c-a,e-b)/7))) for x,y in [(a+(c-a)*t,b+(e-b)*t)]],col,press*(1 if k==0 else .8))
    def text(s,t,x,y,size,col,press=.8):
        f=ImageFont.truetype('s3/t/jost.ttf',int(size)); m=Image.new('L',(900,500)); d=ImageDraw.Draw(m); d.text((450,250),t,font=f,fill=255,anchor='mm',stroke_width=3,stroke_fill=255); m=m.resize((900,int(500*F)),3); big=Image.new('L',(W,H)); big.paste(m,(int(x-450),int(y-250*F))); s.lay(lambda d: d.bitmap((0,0),big,fill=255),col,press,1.6)
    def save(s,p): a=np.clip(s.a,0,1); Image.fromarray(np.dstack([np.clip(s.c/np.maximum(a[...,None],1e-3),0,255),a*255]).astype('uint8'),'RGBA').save(p)
WT,YE,PK,BL=(246,243,236),(255,214,70),(255,120,176),(120,190,255)
if __name__=='__main__':
    # hopscotch, across the picture
    c=Chalk(); x0,cw,y0,ch=705,196,1460,196*F*.98; n=1; cols=[1,1,2,1,2,1]; x=x0
    for q,k in enumerate(cols):
        for r in range(k):
            yy=y0+(0 if k==2 else ch/2)+(r)*ch-(ch/2 if k==2 else 0)+0; yy=y0+(r-(k-1)/2)*ch; sk=s_=c.r.gauss(0,5); col=WT
            c.line([(x+sk,yy-ch/2),(x+cw+sk,yy-ch/2),(x+cw,yy+ch/2),(x,yy+ch/2),(x+sk,yy-ch/2)],col,17); c.text(str(n),x+cw/2,yy,124,(YE,PK,BL)[n%3]); n+=1
        x+=cw
    c.line([(x+cw*.95*math.sin(t),y0-ch*.95*.5*2*math.cos(t)*.5) for t in np.linspace(0,math.pi,16)],WT,17); c.line([(x0-120,y0),(x0-40,y0)],YE,20); c.line([(x0-70,y0-42*F),(x0-34,y0),(x0-70,y0+42*F)],YE,20)
    c.save('s3/t/chalk-a.png')
    # the steps of a dance
    c=Chalk()
    def sole(cx,cy,s,a,left,col,press):
        P=[(.02,-1),(.25,-.95),(.38,-.72),(.40,-.45),(.33,-.15),(.24,.10),(.25,.30),(.29,.55),(.26,.80),(.10,.97),(-.10,.97),(-.24,.80),(-.25,.55),(-.20,.30),(-.19,.10),(-.28,-.15),(-.33,-.45),(-.28,-.75),(-.14,-.94),(.02,-1)]; m=1 if left else -1; T=lambda u,v: (cx+(m*u*math.cos(a)-v*math.sin(a))*s,cy+(m*u*math.sin(a)+v*math.cos(a))*s*F); Q=[T(*p) for p in P]; c.line(Q,col,17,press); c.line([T(-.19,.17),T(.24,.17)],col,13,press)
        for v in(-.72,-.52,-.32): c.line([T(-.20,v),T(.27,v)],col,9,press*.8)
        c.line([T(-.14,.45),T(.17,.45)],col,9,press*.8); c.line([T(-.14,.68),T(.16,.68)],col,9,press*.8)
    def arrow(P,col):
        L=[((1-t)**2*P[0][0]+2*t*(1-t)*P[1][0]+t*t*P[2][0],(1-t)**2*P[0][1]+2*t*(1-t)*P[1][1]+t*t*P[2][1]) for t in np.linspace(0,1,25)]
        for i in range(0,22,4): c.line([L[i],L[i+2]],col,15)
        x,y=L[-1]; a=math.atan2((y-L[-4][1])/F,x-L[-4][0]); [c.line([(x-46*math.cos(a+q),y-46*math.sin(a+q)*F),(x,y)],col,16) for q in(-.6,.6)]
    sole(760,1290,142,-.16,1,WT,.85); sole(945,1325,142,.12,0,WT,.85); sole(1120,1690,92,-.20,1,PK,.9); sole(1248,1705,92,.16,0,PK,.9); sole(1480,1260,142,.20,1,WT,.85); sole(1665,1300,142,.40,0,WT,.85); sole(1640,1900,92,-.42,1,PK,.9)
    arrow([(1040,1180),(1200,1060),(1345,1180)],YE); arrow([(1345,1790),(1440,1960),(1545,1930)],YE)
    c.text('1',590,1180,112,YE); c.text('2',1815,1180,112,YE); c.text('3',1790,1800,112,YE); c.save('s3/t/chalk-b.png')
