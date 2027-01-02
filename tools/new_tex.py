"""flat pictures the new scenes need"""
import numpy as np,cv2,random,math
from PIL import Image,ImageDraw,ImageFilter
B=lambda a,s: cv2.GaussianBlur(a.astype(np.float32),(0,0),s); r=np.random.default_rng(4); rn=random.Random(4)
N=1600; yy,xx=np.mgrid[0:N,0:N].astype(np.float32); X,Y=(xx-N/2)/(N/2)*2.3,(yy-N/2)/(N/2)*2.3; R=np.hypot(X,Y); T=np.arctan2(Y,X)
ang=np.zeros(4096); 
for k,a in((9,1),(23,.7),(51,.5),(120,.35)): ang+=a*np.sin(np.linspace(0,2*np.pi,4096)*k+r.uniform(0,6))*np.sin(np.linspace(0,2*np.pi,4096)*(k//3+1)+r.uniform(0,6))
an=np.interp((T+np.pi)/(2*np.pi)*4095,np.arange(4096),ang); I=np.exp(-np.maximum(R-.98,0)/(.14+.07*np.clip(an,-1,1.5)))*(R>.96)*np.clip((2.25-R)/.5,0,1); c=np.stack([I*1.0,I**1.35*.52,I**2.0*.16],-1); Image.fromarray((np.clip(c,0,1)*255).astype('uint8')).save('s3/t/corona.png')
I=np.exp(-R/.42)*np.clip((2.2-R)/.8,0,1); Image.fromarray((np.clip(np.stack([I*.62,I*.80,I*.78],-1),0,1)*255).astype('uint8')).save('s3/t/glowm.png')
def trees(f,W,H,base,amp,seed,leaf):
    q=random.Random(seed); m=Image.new('L',(W,H)); d=ImageDraw.Draw(m); x=-60
    while x<W+60:
        w=q.uniform(.10,.24)*H; top=H*(base-amp*(.35+.65*abs(math.sin(x/W*5+seed)))*q.uniform(.7,1.15))-H*.10*abs(x/W-.5)*2
        for _ in range(46): a=q.uniform(0,6.28); u=q.random()**.5; cx,cy=x+w*u*math.cos(a),top+w*.9+w*1.05*u*math.sin(a); rr=q.uniform(.03,.085)*H; d.ellipse((cx-rr,cy-rr*.85,cx+rr,cy+rr*.85),fill=255)
        d.rectangle((x-w*.9,top+w*1.1,x+w*.9,H),fill=255); x+=w*q.uniform(.75,1.15)
    a=np.asarray(m,np.float32)/255; n=B(r.standard_normal((H,W)),leaf); n/=n.std(); e=B(a,leaf*2.2); a=np.clip((e+n*.20-.5)*5,0,1); Image.merge('RGBA',[Image.new('L',(W,H),9)]*3+[Image.fromarray((a*255).astype('uint8'))]).save(f)
trees('s3/t/trees1.png',3200,1000,.52,.26,3,3.0); trees('s3/t/trees2.png',2600,1000,.74,.34,8,3.6)
# painted brick on cardboard, 6.8 x 4.0
W,H=3400,2000; im=Image.new('RGB',(W,H),'#6f1f1a'); d=ImageDraw.Draw(im); bh,bw=46,116; C_=['#a83528','#b43d2d','#9c2f25','#bb4734','#a23a2c']
for j in range(H//bh+1):
    for i in range(-1,W//bw+2): x=i*bw+(bw//2 if j%2 else 0); q=lambda:rn.uniform(-3.5,3.5); d.polygon([(x+5+q(),j*bh+5+q()),(x+bw-5+q(),j*bh+5+q()),(x+bw-5+q(),j*bh+bh-5+q()),(x+5+q(),j*bh+bh-5+q())],fill=rn.choice(C_))
px=lambda X,Z:(int((X/6.8+.5)*W),int(H-Z/4.0*H)); CR='#ecd9b4'
for a in(-2.42,-1.24,-.06,1.12,2.30):
    for b in(.55,2.15):
        x0,y0=px(a-.33-.07,b+1.06+.07); x1,y1=px(a+.33+.07,b-.07); d.rectangle((x0,y0,x1,y1),fill=CR); d.rectangle((x0-26,y1-6,x1+26,y1+30),fill='#d9c191'); d.polygon([(x0-16,y0+4),((x0+x1)//2,y0-62),(x1+16,y0+4)],fill='#d9c191'); d.polygon([(x0+44,y0-6),((x0+x1)//2,y0-42),(x1-44,y0-6)],fill='#14545a')
for z,c,t in((1.86,'#14545a',20),(3.60,'#14545a',70)): y=px(0,z)[1]; d.rectangle((0,y-t,W,y+t),fill=c); d.rectangle((0,y+t,W,y+t+10),fill='#0c3236')
d.rectangle((0,px(0,.30)[1],W,H),fill='#3d1512'); d.rectangle((0,0,W,px(0,3.78)[1]),fill='#14545a')
a=np.asarray(im,np.float32); s1=cv2.GaussianBlur(r.standard_normal((H,W)).astype(np.float32),(0,0),sigmaX=26,sigmaY=2.2); s1/=s1.std(); s2=B(r.standard_normal((H,W)),60); s2/=s2.std(); a*=(1+.055*s1+.06*s2)[...,None]; Image.fromarray(a.clip(0,255).astype('uint8')).save('s3/t/house.png')

# inside the line: red light that streams out of one far point
W,H=1000,1776; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X,Y=(xx-W*.5)/W,(yy-H*.40)/W; R=np.hypot(X,Y*.86); T=np.arctan2(Y*.86,X); an=np.zeros(4096)
for k,a in((7,1),(17,.8),(41,.7),(97,.5),(211,.3)): an+=a*np.sin(np.linspace(0,2*np.pi,4096)*k+r.uniform(0,6))*np.sin(np.linspace(0,2*np.pi,4096)*(k//4+1)+r.uniform(0,6))
st=np.interp((T+np.pi)/(2*np.pi)*4095,np.arange(4096),an); st=np.clip(.5+st*.32,0,1.4); n=B(r.standard_normal((H,W)),60); n/=n.std(); I=np.exp(-R/.34)*1.25+.30*st*np.exp(-np.abs(R-.30)/.42)+.05; I*=(1+.16*n); c=np.stack([np.clip(I*1.05+.07,0,1),np.clip(I**2.1*.34,0,1),np.clip(I**2.6*.16,0,1)],-1); Image.fromarray((np.clip(c,0,1)*255).astype('uint8')).save('s3/t/redline.png')

# fair weather clouds, and what the camera sees
W,H=2400,1200; f=sum(a*cv2.resize(r.standard_normal((max(3,int(H/s/.6)),max(3,int(W/s)))).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC) for s,a in((420,1),(210,.62),(105,.40),(52,.26),(26,.16),(13,.09))); f/=f.std(); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); z=1-yy/H; d=np.clip((f*.55+.05-.9*np.abs(z-.50)*1.1)*2.3,0,1); sh=np.clip(.80+.55*(B(d,26)-np.roll(B(d,26),-34,0))*-1+.12*(f*.3),.45,1.0); a=np.clip(B(d,1.5)*1.25,0,1)*np.clip(z/.06,0,1); c=np.stack([236*sh+12,240*sh+12,246*sh+9],-1); Image.fromarray(np.dstack([c.clip(0,255),a*255]).astype('uint8'),'RGBA').save('s3/t/clouds.png')
im=Image.new('RGB',(476,270),'#0d2a3c'); d=ImageDraw.Draw(im); d.rectangle((0,182,476,270),fill='#123c4e'); d.ellipse((170,34,306,170),fill='#f6efd2')
for y,w in((192,40),(204,70),(218,54),(234,96)): d.rounded_rectangle((238-w/2,y,238+w/2,y+5),3,fill='#dfe3cf')
im=im.filter(ImageFilter.GaussianBlur(1.4)); d=ImageDraw.Draw(im)
for p in(((22,44),(22,20),(50,20)),((454,44),(454,20),(426,20)),((22,226),(22,250),(50,250)),((454,226),(454,250),(426,250))): d.line(p,fill='#f4f4ee',width=5)
d.ellipse((416,36,434,54),fill='#ff2a1a'); im.save('s3/t/camscreen.png')
