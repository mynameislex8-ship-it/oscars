"""What the mirror ball throws (s3/t/ball.png, added as light) and the people behind (s3/t/crowd.png, s3/t/low.png)"""
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,math,random
rn=random.Random(5); S=2400; U=S/6.0; c=S/2 # 6 x 6 units round the ball
COL=[(255,210,60),(255,138,60),(255,90,90),(255,90,175),(190,110,255),(110,130,255),(60,215,180),(255,210,60),(255,138,60)]
def tint(a,k): # the light takes the colour of the beam it crosses
    i=max(0,min(8,round((a+74)/18.5))); q=COL[i]; return tuple(int(255*(1-k)+v*k) for v in q)
acc=np.zeros((S,S,3),np.float32)
# the specks: every small mirror sends one, in rows and columns, so the pattern opens towards the edges
im=Image.new('RGB',(S,S)); d=ImageDraw.Draw(im); D=1.15
for i in range(-7,9):
    for j in range(-9,10):
        if rn.random()<.16: continue
        la,lo=math.radians(i*9.2+rn.gauss(0,.5)),math.radians(j*9.2+(4.6 if i%2 else 0)+rn.gauss(0,.5)); vx,vy,vz=math.cos(la)*math.sin(lo),math.cos(la)*math.cos(lo),math.sin(la)
        if vy<.33: continue
        x,z=vx/vy*D,vz/vy*D; r=math.hypot(x,z)
        if r<.45 or r>2.9: continue
        a=math.atan2(z,x); w=.014+.0045*r; l=w*(1+.55*r/2); q=[(u*l*math.cos(a)-v*w*math.sin(a),u*l*math.sin(a)+v*w*math.cos(a)) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))]; b=rn.choice((1,.7,.45,.28,.2))*(1-.25*r/2.9)*(1 if z>-.9 else .42); k=tint(math.degrees(math.atan2(x,z)),.80)
        d.polygon([(c+(x+p)*U,c-(z+s)*U) for p,s in q],fill=tuple(int(v*b) for v in k))
a=np.asarray(im.filter(ImageFilter.GaussianBlur(5)),np.float32)/255; acc+=a*1.0+np.asarray(im.filter(ImageFilter.GaussianBlur(11)),np.float32)/255*.7
dots=acc.copy(); acc=np.zeros_like(acc)
# the rays: they begin at the ball, open and die away
yy,xx=np.mgrid[0:S,0:S].astype(np.float32); X,Z=(xx-c)/U,(c-yy)/U; R=np.hypot(X,Z); TH=np.degrees(np.arctan2(X,Z))
for k in range(30):
    t=-174+k*12+rn.gauss(0,1.5); w=rn.choice((.55,.8,1.25)); L=rn.uniform(.55,1.25)*(1 if abs(t)<100 else .6); e=rn.uniform(.16,.42); dd=np.abs((TH-t+180)%360-180); acc+=(np.exp(-(dd/w)**2)*np.exp(-np.maximum(R-.30,0)/L)*np.clip((R-.24)/.08,0,1)*e)[...,None]*np.array(tint(t,.60),np.float32)/255
acc+=(np.exp(-((R/.62)**2))*.16)[...,None]*np.array((1,.90,.95),np.float32) # the air round it
edge=np.clip((2.95-R)/.5,0,1)[...,None]
for n_,v_ in(('rays',acc),('dots',dots),('ball',acc+dots)): Image.fromarray((np.clip(v_*edge,0,1)*255).astype('uint8')).save(f's3/t/{n_}.png')
# the people
W,H=2600,1000; cr=Image.new('L',(W,H)); u=H/1.7 # 4.42 x 1.7 units
def person(d,x,z,s,f): # x, height of the head, size
    Y=lambda q: H-q*u; hw=.085*s; cap=lambda p,w: (d.line([(a*u+x*u,Y(z+b)) for a,b in p],fill=f,width=int(w*u),joint='curve'),[d.ellipse((a*u+x*u-w*u/2,Y(z+b)-w*u/2,a*u+x*u+w*u/2,Y(z+b)+w*u/2),fill=f) for a,b in p])
    t=rn.gauss(0,.03)*s; d.ellipse((x*u-hw*u*.80,Y(z+.115*s),x*u+hw*u*.80,Y(z-.095*s)),fill=f)
    if rn.random()<.45: d.ellipse((x*u-hw*u*1.05,Y(z+.15*s),x*u+hw*u*1.05,Y(z-.05*s)),fill=f)
    cap([(0,-.05*s),(t,-.15*s)],.078*s); B=[] # neck, sloping shoulders, a waist
    for a,b in((.035,-.10),(.075,-.155),(.145,-.185),(.185,-.225),(.198,-.30),(.172,-.45),(.145,-.62),(.155,-.80),(.15,-1.2)): B.append((a*s,b*s))
    lean=rn.gauss(0,.05)*s; d.polygon([((x+t+a+lean*abs(b)/.6)*u,Y(z+b)) for a,b in B]+[((x+t-a+lean*abs(b)/.6)*u,Y(z+b)) for a,b in B[::-1]],fill=f)
    for q in(-1,1):
        m=rn.random()
        if m<.70: e=(q*rn.uniform(.24,.33)*s,rn.uniform(-.12,.02)*s); h_=(q*rn.uniform(.06,.27)*s,rn.uniform(.22,.38)*s); cap([(q*.16*s+t,-.21*s),e,h_],.058*s); a,b=h_; d.ellipse(((x+a)*u-.036*s*u,Y(z+b+.055*s),(x+a)*u+.036*s*u,Y(z+b-.03*s)),fill=f); [cap([(a,b+.02*s),(a+g*.032*s,b+.085*s)],.016*s) for g in(-1,0,1)]
        elif m<.8: cap([(q*.16*s+t,-.22*s),(q*.30*s,-.36*s),(q*.36*s,-.16*s)],.058*s)
for lay,(n,s,z,f,bl) in enumerate(((17,.66,1.00,135,9),(9,1.0,.93,255,8))):
    im=Image.new('L',(W,H)); d=ImageDraw.Draw(im)
    for i in range(n): person(d,(i+.5)/n*W/u+rn.gauss(0,.05),z+rn.gauss(0,.075),s*rn.uniform(.92,1.1),f)
    cr=Image.fromarray(np.maximum(np.asarray(cr),np.asarray(im.filter(ImageFilter.GaussianBlur(bl)))))
Image.merge('RGBA',(Image.new('L',(W,H),5),Image.new('L',(W,H),3),Image.new('L',(W,H),8),cr)).save('s3/t/crowd-old.png')
# the glow low behind them
G=[(0,(255,120,30)),(.25,(255,40,110)),(.5,(190,40,220)),(.75,(70,60,255)),(1,(20,190,190))]; x=np.linspace(0,1,650); z=np.linspace(1,0,300)[:,None]; g=np.stack([np.interp(x,[p for p,_ in G],[v[i] for _,v in G]) for i in range(3)],-1)[None]/255
v=np.exp(-((z-.50)/.20)**2)*(.75+.25*np.sin(x*23+1)*np.sin(x*9))[None]*np.clip(np.minimum(x,1-x)*9,0,1)[None]; Image.fromarray((np.clip(g*v[...,None],0,1)*255).astype('uint8')).save('s3/t/low.png')
o=Image.new('RGB',(1300,500)); o.paste(Image.open('s3/t/low.png').resize((1300,500))); cc=Image.open('s3/t/crowd-old.png').resize((1300,500),3); o.paste(cc,(0,0),cc); p=Image.new('RGB',(1300,1310)); p.paste(o,(0,0)); p.paste(Image.open('s3/t/ball.png').resize((800,800),3),(250,505)); p.save('tr/ck.jpg',quality=92)
# a little smoke between the tape and the people → s3/t/smoke.png (5 x 2 units, light only)
W,H=1500,600; nr=np.random.default_rng(11)
def nz(sx,sy): h=nr.random((int(H/sy)+4,int(W/sx)+4)); return np.asarray(Image.fromarray((h*255).astype('uint8')).resize((int((W/sx+4)*sx),int((H/sy+4)*sy)),3),np.float32)[:H,:W]/255-.5
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); wx=(nz(260,150)*1.0+nz(110,70)*.5)*210; wy=(nz(240,130)*1.0+nz(100,60)*.5)*120
f=sum(a*nz(s,s*.52) for s,a in((330,1),(160,.62),(78,.38),(38,.22),(18,.11))); ix,iy=np.clip(xx+wx,0,W-1).astype(int),np.clip(yy+wy,0,H-1).astype(int); f=f[iy,ix]; f=np.asarray(Image.fromarray(((f-f.min())/(f.max()-f.min())*255).astype('uint8')).filter(ImageFilter.GaussianBlur(3)),np.float32)/255
z=1-yy/H; x=xx/W; rid=np.clip(1-np.abs(f-np.median(f))*7.5,0,1)**1.6; top=.40+.16*np.sin(x*9+1.2)*np.sin(x*4.1); dens=(.35*np.clip((f-.42)*2.4,0,1)+.75*rid*np.clip((f-.30)*3,0,1))*np.clip((z-.02)/.20,0,1)*np.clip((top+.22-z)/.34,0,1)*np.clip(np.minimum(x,1-x)*8,0,1)
g=np.stack([np.interp(x,[0,.28,.42,.58,.74,1],c) for c in((255,255,210,150,90,70),(150,60,60,90,110,190),(70,140,200,255,255,220))],-1)/255; Image.fromarray((np.clip(g*dens[...,None],0,1)*255).astype('uint8')).save('s3/t/smoke.png')
q_=np.asarray(Image.open('s3/t/smoke.png')); print('smoke',q_[:,:500].mean(),q_[:,1000:].mean())
