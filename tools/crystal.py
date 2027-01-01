"the Critics Choice trophy as cut crystal on a black base, rendered large from its real outline → home/big/cc.webp"
import numpy as np,os,math
from PIL import Image
from scipy import ndimage as N
os.makedirs('home/big',exist_ok=True); rng=np.random.default_rng(4)
i=Image.open('troph/cc.png').convert('RGBA'); i=i.crop(i.getchannel('A').getbbox()); H=2400; W=round(i.width*H/i.height); r=np.array(i.resize((W,H),Image.LANCZOS)).astype(int); A0=r[...,3]/255.; A=r[...,3]>128
near=lambda c,t=10:A&(abs(r[...,:3]-np.array(c)).max(2)<t); col=lambda x,y:r[int(y*H),int(x*W),:3]
lab={}
for n,p in dict(star=(.5,.14),blade=(.5,.40),ring=(.12,.18),base=(.5,.9)).items(): lab[n]=near(col(*p))
# the ink lines of the outline go to the nearest face
line=A&~(lab['star']|lab['blade']|lab['ring']|lab['base']); idx=N.distance_transform_edt(line|~A,return_distances=False,return_indices=True); full={n:m[idx[0],idx[1]]&A for n,m in lab.items()}
# star and blade drawn again from exact curves: corners of the star from the outline, the long sides of the blade as one smooth line each
from PIL import ImageDraw
def poly(P): Q=2; m=Image.new('L',(W*Q,H*Q)); ImageDraw.Draw(m).polygon([(a*W*Q,b*H*Q) for a,b in P],fill=255); return np.array(m.resize((W,H),Image.LANCZOS))>127
c0=(.5,.128); tips=[(.5,.0015),(.8214,.0858),(.676,.1975),(.324,.1975),(.1786,.0858)]; ins=[(.592,.0833),(.640,.1317),(.5,.164),(.36,.1317),(.408,.0833)]
S5=[p for k in range(5) for p in(tips[k],ins[k])]; star=poly(S5)
from scipy.interpolate import PchipInterpolator as PI
t_=np.linspace(.1975,.735,120); w_=PI([.1975,.27,.36,.46,.60,.735],[.176,.152,.113,.082,.066,.062])(t_)
blade=poly([(.5-b,a) for a,b in zip(t_,w_)]+[(.5,.775)]+[(.5+b,a) for a,b in reversed(list(zip(t_,w_)))]+[ins[2]])
base=full['base']; full={'star':star&A&~base,'blade':blade&A&~star&~base,'base':base}; full['ring']=A&~(full['star']|full['blade']|base); SY=c0[1]
Y,X=np.mgrid[0:H,0:W].astype(float); y=Y/H; x=X/W; B=lambda a,s:N.gaussian_filter(a.astype(float),s)
def noise(s,ax=1): a=N.gaussian_filter(rng.standard_normal((H//4,W//4)),(s*ax,s)); a/=a.std(); return np.kron(a,np.ones((4,4)))[:H,:W] if 0 else np.array(Image.fromarray(a.astype('float32')).resize((W,H),Image.BICUBIC))
ramp=lambda t,cs:np.dstack([np.interp(t,np.linspace(0,1,len(cs)),[c[j] for c in cs]) for j in range(3)])
# what the crystal shows: a studio behind it, bent differently by every facet
def room(u,v): # u sideways, v downwards: dark blue depths, white soft boxes, a warm light from the stage
    t=.5+.5*np.sin(u*2.1+.7*np.sin(v*1.7)); k=ramp(t,[(16,34,58),(44,84,120),(118,164,196),(206,228,240),(255,255,255)])
    k+=np.exp(-((np.mod(u*.35+v*.2,1)-.5)/.045)**2)[...,None]*np.array([150,165,175.]); k+=np.exp(-((np.mod(u*.23-v*.31+.3,1)-.5)/.09)**2)[...,None]*np.array([150,70,26.])*.75; return k
out=np.zeros((H,W,3)); cx=.5
L=full['ring']&(x<cx); R=full['ring']&(x>=cx)
inn=N.distance_transform_edt(A&(y<.775))/W  # distance from the rim, as thickness
for m,s,sg in((L,0,1),(R,2.3,-1)):
    d=np.clip(inn/.16,0,1); u=x*9*sg+s+d*2.2+y*3.2; v=y*7+d*1.3; out[m]=(room(u,v)*(.62+.42*d[...,None]))[m]
bl=full['blade']; bd=N.distance_transform_edt(bl)/W; side=np.where(x<cx+.012*np.sin(y*30),1.,-1.); u=(x-.5)*16*side+y*5.2+1.1; v=y*9-side*.9; b=room(u,v); b=b*(.84+.16*side)[...,None]+np.array([16,20,24.]); out[bl]=b[bl]
st=full['star']; sy=SY; ang=np.arctan2(Y-sy*H,X-.5*W); VA=[math.atan2((b-SY)*H,(a-.5)*W) for a,b in S5]; rel=lambda a:(a+np.pi/2)%(2*np.pi); f=np.clip(np.searchsorted(np.array([rel(a) if k else 0 for k,a in enumerate(VA)]),rel(ang),side='right')-1,0,9); tone=np.array([1.,.52,.92,.46,.80,.42,.74,.50,.97,.60])[f]; s=ramp(np.clip(tone+noise(10)*.03+(.13-y)*.8,0,1),[(40,70,104),(120,160,190),(212,230,242),(255,255,255)]); out[st]=s[st]
# edges of the facets: a bright cut with a dark one beside it
E=np.zeros((H,W))
for n,m in full.items(): e=m&~N.binary_erosion(m,iterations=2); E=np.maximum(E,e*(n!='base'))
E*=(y<.772); E*=(inn*W>6); hl=B(E,1.5); out+=hl[...,None]*np.array([190,205,215.])*1.2; out*=(1-np.roll(B(E,3),5,1)*.55)[...,None]
# rays of the star over its own faces
for k in range(10):
    a=VA[k]; dd=np.abs((X-.5*W)*math.sin(a)-(Y-sy*H)*math.cos(a)); t=(X-.5*W)*math.cos(a)+(Y-sy*H)*math.sin(a); out[st]+=(np.clip(2.6-dd,0,1)*(t>0))[...,None][st]*(95 if k%2==0 else -70)
# caustics, little bubbles of light, and the brightest glints
c=np.clip(noise(5,5)-1.35,0,1.5)*(y<.77); out+=B(c,2)[...,None]*np.array([120,130,140.]); out*=(1+noise(70)[...,None]*.045)
body=A&(y<.772); rim=np.exp(-inn*W/4.5)*body; out+=rim[...,None]*np.where(x<cx,1,.55)[...,None]*np.array([105,120,132.]); out+=(np.exp(-inn*W/26)*body*(x>=cx))[...,None]*np.array([120,58,20.])*.8
# the base: polished black, with a soft box on the left, the crystal mirrored at the top
ba=full['base']; bt=np.clip((y-.778)/.222,0,1); l,rg=.5-.265-.235*bt,.5+.265+.235*bt; p=np.clip((x-l)/(rg-l+1e-6),0,1); k=ramp(p,[(10,9,12),(24,22,28),(86,80,92),(40,36,44),(16,14,18),(13,11,15),(30,24,26),(58,40,34),(14,11,13)]); k*=(1.02-.35*bt)[...,None]; k+=np.exp(-((bt-.0)/.035)**2)[...,None]*120*(p*(1-p)*4)[...,None]; k+=np.exp(-((bt-.965)/.018)**2)[...,None]*42; k+=(np.exp(-bt/.22)*np.exp(-((p-.5)/.20)**2))[...,None]*np.array([50,70,86.]); k+=noise(2)[...,None]*1.6; out[ba]=k[ba]
gap=(y>.768)&(y<.782)&A; out[gap]*=np.interp(y[gap],[.768,.775,.782],[1,.35,.8])[:,None]
out=np.clip(out,0,255); out=255*(out/255)**.96
g=Image.fromarray(np.dstack([out.astype('uint8'),(A0*255).astype('uint8')]),'RGBA')
h=1200; g=g.resize((round(W*h/H),h),Image.LANCZOS); g.save('home/big/cc.webp',quality=86,method=6); print(g.size,os.path.getsize('home/big/cc.webp'))
o=Image.new('RGB',(g.width+160,h+80),'#7c1420'); o.paste(g,(80,40),g); o.save('tr/cc.jpg')
