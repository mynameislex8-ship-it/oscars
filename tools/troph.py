"trophy pictures: Golden Globe cut out of its photo, Critics Choice shaded as crystal from its official outline"
import cv2,numpy as np
from PIL import Image,ImageFilter,ImageDraw
# --- globe
a=cv2.imread('troph/gg.jpg'); a=cv2.resize(a,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC); h,w=a.shape[:2]
m=np.full((h,w),cv2.GC_BGD,np.uint8); S=3*379/690
def P(p): return np.array([[int(x*S),int(y*S)] for x,y in p],np.int32)
cv2.ellipse(m,(int(229*S),int(116*S)),(int(86*S),int(88*S)),0,0,360,cv2.GC_PR_BGD,-1); cv2.fillPoly(m,[P([(190,180),(285,180),(300,225),(300,300),(300,520),(338,560),(338,650),(300,680),(180,680),(144,650),(144,560),(168,520),(168,225)])],cv2.GC_PR_FGD)
cv2.circle(m,(int(229*S),int(116*S)),int(74*S),cv2.GC_FGD,-1); cv2.fillPoly(m,[P([(186,312),(284,312),(284,530),(186,530)]),P([(170,570),(310,570),(320,640),(240,662),(162,640)]),P([(182,240),(284,240),(262,262),(204,262)])],cv2.GC_FGD)
cv2.grabCut(a,m,None,np.zeros((1,65)),np.zeros((1,65)),8,cv2.GC_INIT_WITH_MASK)
k=((m==1)|(m==3)).astype(np.uint8)*255; k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((7,7))); n,l,s,_=cv2.connectedComponentsWithStats(k); k=(l==1+s[1:,4].argmax()).astype(np.uint8)*255; k=cv2.erode(cv2.medianBlur(k,13),np.ones((3,3))); k=cv2.GaussianBlur(k,(0,0),1.6)
f=cv2.cvtColor(a,cv2.COLOR_BGR2RGB).astype(float)/255; g=f.mean(2,keepdims=True)
f=np.clip((f-.5)*1.22+.5,0,1)*np.array([1.12,1.0,.70])+np.array([.03,.0,-.02]); f=np.clip(f,0,1)
o=Image.fromarray(np.dstack([(f*255).astype(np.uint8),k])); o=o.crop(o.getchannel('A').point(lambda v:255*(v>30)).getbbox()); o=o.resize((round(o.width*480/o.height),480),Image.LANCZOS); o.save('home/globe.webp',quality=88)
# --- critics choice, shaded from the outline's own shapes
i=Image.open('troph/cc.png').convert('RGBA'); b=i.getchannel('A').getbbox(); i=i.crop(b); i=i.resize((round(i.width*1440/i.height),1440),Image.LANCZOS); r=np.array(i).astype(int); H,W=r.shape[:2]
A=r[...,3]>128; near=lambda c,t=9:A&(abs(r[...,:3]-np.array(c)).max(2)<t)
def col(x,y): return r[int(y*H),int(x*W),:3]
star,blade,ring,base=[near(col(*p)) for p in((.5,.14),(.5,.40),(.12,.18),(.5,.9))]
Y,X=np.mgrid[0:H,0:W]; y=Y/H; x=X/W; out=np.zeros((H,W,3))
ramp=lambda t,cs:np.dstack([np.interp(t,np.linspace(0,1,len(cs)),[c[j] for c in cs]) for j in range(3)])
L=x<.5
ringc=np.where(L[...,None],ramp(np.clip((x-.05)/.42+.22*np.sin(y*9),0,1),[(255,255,255),(198,216,230),(120,146,168),(226,238,246)]),ramp(np.clip((x-.53)/.42+.22*np.sin(y*9+1),0,1),[(96,122,146),(176,198,214),(242,250,255),(150,176,196)]))
bladec=ramp(np.clip(y*1.35+.25*(x-.5)*8,0,1),[(214,230,240),(140,168,190),(250,254,255),(116,144,168),(214,230,242)])
ang=np.arctan2(Y-.128*H,X-.5*W); starc=np.where(((np.floor((ang+np.pi/2)/(np.pi/5))%2)==0)[...,None],np.array([255,250,232.]),np.array([172,186,198.]))
basec=ramp(np.clip(x*1.0,0,1),[(20,20,24),(92,92,102),(34,34,40),(16,16,20),(60,60,68),(12,12,14)])*(1-.25*(y[...,None]-.78)/.22)
edge=A&~(star|blade|ring|base)
for q,c in((ring,ringc),(blade,bladec),(star,starc),(base,basec)): out[q]=c[q]
out[edge]=np.where(y[edge][:,None]<.775,np.array([246,251,255.]),np.array([24,24,28.]))
c=Image.fromarray(np.dstack([out.clip(0,255).astype(np.uint8),r[...,3].astype(np.uint8)])); c=c.resize((round(W/3),480),Image.LANCZOS); c.save('home/critics.webp',quality=90)
Z=Image.new('RGB',(900,520),(44,16,10)); x0=30
for n in('oscar','critics','globe'):
    t=Image.open(f'home/{n}.webp').convert('RGBA'); t=t.resize((round(t.width*480/t.height),480)); Z.paste(t,(x0,20),t); x0+=290
Z.save('home/tro.png'); print(o.size,c.size)
