"""The app's wax seal on the story picture: on the lower corner of the stub, where nothing is printed, in a colour of the movie"""
import numpy as np,cv2,json,os,sys,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
B=lambda a,s: cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
# the wax seal, from the app's own icon: shape, pressed disc, statue in relief
I=np.asarray(Image.open('home/sealed.png').convert('RGB'),np.float32); R,G,Bl=I[...,0],I[...,1],I[...,2]; red=(R-G>95)&(G<75); n,lab,st,_=cv2.connectedComponentsWithStats(red.astype(np.uint8)); k=1+np.argmax(st[1:,4]); blob=(lab==k).astype(np.uint8); cnt,_=cv2.findContours(blob,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cnt,key=cv2.contourArea); wax=np.zeros_like(blob); cv2.drawContours(wax,[c],-1,1,-1); stat=((wax>0)&(R>200)&(G>150)).astype(np.float32); stat=cv2.morphologyEx(stat,cv2.MORPH_OPEN,np.ones((3,3))); ys,xs=np.nonzero(wax); cy,cx=511,511
yy,xx=np.mgrid[0:1024,0:1024].astype(np.float32); M=cv2.moments(c); cx,cy=512,int(1024*.605); d=np.hypot(xx-cx,yy-cy)
def light(h,k): gy,gx=np.gradient(h); q=np.sqrt((gx*k)**2+(gy*k)**2+1); nx,ny,nz=-gx*k/q,-gy*k/q,1/q; L=np.array([-.48,-.62,.62]); L/=np.linalg.norm(L); dd=nx*L[0]+ny*L[1]+nz*L[2]; return dd,np.clip(2*dd*nz-L[2],0,1)
def seal(ramp,gloss=.75,seed=3):
    r=np.random.default_rng(seed); nz=lambda s:(lambda a:a/(a.std()*2+1e-9))(B(r.standard_normal((1024,1024)),s)); inn=cv2.distanceTransform(wax,cv2.DIST_L2,5); e=np.clip(inn/46,0,1); h=np.sqrt(np.clip(1-(1-e)**2,0,1))*44; disc=1/(1+np.exp(np.clip((d-220)/3.2,-60,60))); rim=np.exp(-((d-236)/13)**2); h=h-B(disc,3)*17+rim*9+B(stat,4)*27+B(stat,14)*9+nz(30)*2.6+nz(8)*.5; h=B(h,2.2); dd,rz=light(h,.62); v=np.clip(.50+(dd-.62)*.95,0,1); rp=np.array(ramp,float); col=np.stack([np.interp(v,rp[:,0],rp[:,i]) for i in(1,2,3)],-1); ao=np.clip(1-(B(h,16)-h)*.018,.6,1.12); col*=ao[...,None]; g=np.clip(rz,0,1)**28*gloss+np.clip(rz,0,1)**6*.10; col=col*(1-g[...,None])+255*g[...,None]; a=np.clip(B(wax.astype(np.float32),1.2)*1.6-.3,0,1); return Image.fromarray(np.dstack([col.clip(0,255),a*255]).astype(np.uint8),'RGBA').crop((int(xs.min())-8,int(ys.min())-8,int(xs.max())+8,int(ys.max())+8))
REDW=[[0,46,4,8],[.3,120,12,20],[.55,176,24,34],[.75,206,44,50],[1,238,112,104]]; GOLD=[[0,74,48,14],[.25,140,96,30],[.48,200,152,58],[.66,228,184,92],[.84,246,216,140],[1,255,246,214]]
def drop(im,o,xy,w,rot,sh=1.0):
    o=o.resize((w,round(o.height*w/o.width)),Image.LANCZOS).rotate(rot,Image.BICUBIC,expand=True); p=Image.new('RGBA',(o.width+120,o.height+120)); p.paste(o,(60,60)); a=np.asarray(p.getchannel('A'),np.float32)/255; s=np.clip(B(np.roll(a,(int(5*sh),int(3*sh)),(0,1)),4*sh)*.55+B(np.roll(a,(int(14*sh),int(8*sh)),(0,1)),13*sh)*.35,0,.75); S=Image.fromarray(np.dstack([np.zeros((*a.shape,3)),s*255]).astype(np.uint8),'RGBA'); x,y=int(xy[0]-p.width/2),int(xy[1]-p.height/2); im.paste(S,(x,y),S); im.paste(p,(x,y),p)
def word(t,z,c,font='s3/t/bold.ttf',sp=-.03):
    f=ImageFont.truetype(font,z*4); w=int(sum(f.getlength(q)+sp*z*4 for q in t)); i=Image.new('RGBA',(w+40,int(z*5.4)),(*c,0)); d_=ImageDraw.Draw(i); x=20
    for q in t: d_.text((x,0),q,font=f,fill=(*c,255)); x+=f.getlength(q)+sp*z*4
    return i.crop(i.getchannel('A').getbbox()).resize((lambda b:(max(1,(b[2]-b[0])//4),max(1,(b[3]-b[1])//4)))(i.getchannel('A').getbbox()),Image.LANCZOS)

# movie: wax colour, how the ticket is turned (degrees, right side up is +), how much light falls on it
FILM={'dune-part-three':('#5b1a0a',4,1.0),'the-odyssey':('#b8381b',-5,.92),'backrooms':('#c9971c',-5,1.0),'the-invite':('#17495a',-4,.95),'you-can-see-everything':('#4aa3c4',5,.9),'club-kid':('#e0318a',4,.9),'coward':('#1f4d40',-4,1.0),'la-bola-negra':('#e98a86',4,.85),
 'wild-horse-nine':('#4f631c',4,1.0),'project-hail-mary':('#c2271a',6,1.0),'the-debut':('#14565c',2,.95),'possible-love':('#1f5870',-6,.95),'i-play-rocky':('#8c141d',5,1.0),'elsinore':('#4a2f63',-4,.95),'obsession':('#a3141c',-5,.95),'rose':('#4a4845',-4,.95),
 'artificial':('#e07a3a',-4,1.0),'all-of-a-sudden':('#4a4fa0',4,.95),'tender-loving-care':('#d9605c',-4,1.0),'fjord':('#1f6f78',4,.95),'fatherland':('#3a3a3a',-3,.95),'wildwood':('#2f6a3c',5,.95),'coyote-vs-acme':('#d9772e',-4,1.0),'toy-story-5':('#c9342c',-4,1.0),'tangles':('#7a3fb0',4,.95),'iron-boy':('#1f6fb8',-3,1.0),'once-upon-a-time-in-harlem':('#b5502a',4,.95),'naza':('#3d4a5c',-3,.9),'american-doctor':('#1f7a70',4,.95),'musk':('#c9201c',-4,1.0)}
AT={} # a ticket that does not lie at the usual place: slug:(x,y,width of the seal), filled from shr/*.json by tools/story_scores.py
def ramp(c):
    c=np.array([int(c[i:i+2],16) for i in(1,3,5)],float); w=np.array([255,246,232.]); return [[0,*(c*.16)],[.3,*(c*.52)],[.56,*(c*.90)],[.76,*(c*.88+w*.14)],[1,*(c*.45+w*.55)]]
def put(im,slug,w=138):
    if slug=='dune-part-three': w=128 # its stub is printed lower down
    c,roll,f=FILM[slug]; o=seal(ramp(c),.8,len(slug)); a=np.asarray(o,np.float32).copy(); a[...,:3]*=f; t=-math.radians(roll); k=-12 if slug=='dune-part-three' else 15; hx,hy=.43*1080-k,.43*1080*150/354-k; x=540+hx*math.cos(t)-hy*math.sin(t); y=.69*1920+hx*math.sin(t)+hy*math.cos(t)
    if os.path.exists(f'shr/{slug}-seal.json'): x,y,w=json.load(open(f'shr/{slug}-seal.json'))
    if x>1080-w/2-16: x=1080-w/2-16; y+=10 # never cut by the edge of the picture
    drop(im,Image.fromarray(a.clip(0,255).astype(np.uint8),'RGBA'),(x,y),w,(roll*.5+7),.8); return x,y
if __name__=='__main__':
    o=Image.new('RGB',(4*450,2*790),'#17110f'); z=Image.new('RGB',(4*400,2*330),'#17110f')
    for i,s_ in enumerate(FILM): im=Image.open(f'stories-final/{s_.replace("-part-three","")}.jpg').convert('RGB'); x,y=put(im,s_); im.save(f'logo/f-{s_}.jpg',quality=94); o.paste(im.resize((440,782),3),(i%4*450,i//4*790)); q=im.crop((int(x-330),int(y-270),min(1080,int(x-330)+460),int(y+110))); z.paste(q.resize((round(q.width*320/q.height),320),3),(i%4*400,i//4*330))
    o.save('logo/oito.jpg',quality=93); z.save('tr/ck.jpg',quality=92)
