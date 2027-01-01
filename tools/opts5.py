"five takes on: the audience votes for my movies"
import sys,json,math,random; sys.path.insert(0,'tools')
import home as H,opts as O1
from opts2 import star
from opts3 import RT,num,hrt,pic,ST,fill,Q
SK=[('#f2c6a0','#d99a72'),('#8d5636','#6b3d24'),('#dca173','#b97a4c'),('#613a25','#452717'),('#f7d8bd','#dfae8c')]; SL=['#e23b1e','#2b2a86','#0f5d57','#6296ff','#f8b93d','#17110f']
R=lambda x,y,w,h,r,c,e='':f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="{r}" fill="{c}" {e}/>'
def fing(x,y,w,l,a,sk,nail=0): # one straight finger: soft tip, a crease, a nail if we see the back
    c,d=sk; return f'<g transform="translate({x} {y}) rotate({a})"><path fill="{c}" stroke="{d}" stroke-width="1.300" d="M{-w/2} 6V{-l+w/2}a{w/2} {w/2} 0 0 1 {w} 0V6z"/><path fill="none" stroke="{d}" stroke-width="1.200" stroke-linecap="round" d="M{-w*.28:.1f} {-l*.36:.1f}h{w*.56:.1f}M{-w*.26:.1f} {-l*.64:.1f}h{w*.52:.1f}"/></g>'
def palm(n,sk): # an open hand, palm to us, that counts to n; wrist at 0,0
    c,d=sk; up={1:[0],2:[0,1],3:[0,1,2],4:[0,1,2,3],5:[0,1,2,3]}[n]; P=[(-21,-62,56,-9),(-7,-66,63,-2),(8,-64,58,5),(22,-57,45,13)]
    o='<g class="q">'+(fing(-24,-28,17,46,-48,sk) if n==5 else '')+''.join(fing(x,y,15,l,a,sk) for i,(x,y,l,a) in enumerate(P) if i in up)
    o+=f'<path fill="{c}" d="M-17 8C-20-8-31-20-30-40C-30-56-29-68-22-69H24C31-66 31-50 29-36C27-20 19-10 17 8z"/>'
    for i,(x,y,l,a) in enumerate(P):
        if i not in up: o+=f'<path fill="{c}" stroke="{d}" stroke-width="1.300" d="M{x-7.500} {y+22}V{y-3}a7.500 8 0 0 1 15 0V{y+22}a7.500 6 0 0 1-15 0z"/>'
    if n<5: o+=f'<path fill="{c}" stroke="{d}" stroke-width="1.300" d="M-28-34C-22-46-8-46 6-42C13-40 13-30 5-29C-4-29-10-26-14-18"/>'
    else: o+=f'<path fill="none" stroke="{d}" stroke-width="1.400" stroke-linecap="round" d="M-17-56C-12-46 6-44 22-48M-20-44C-10-38 6-32 18-30M-12-58C-20-38-14-18-8-4"/>'
    return o+'</g>'
def fist(sk,fl=1): # closed around a pole, at 0,0
    c,d=sk; o=f'<g class="q" transform="scale({fl} 1)"><path fill="{c}" d="M-15 34C-20 18-20-6-16-17H15C21-10 20 16 15 34z"/>'
    o+=''.join(f'<path fill="{c}" stroke="{d}" stroke-width="1.200" d="M-14 {-19+k*10}H10a5.500 5.500 0 0 1 0 11H-14a5.500 5.500 0 0 1 0-11z"/>' for k in range(4))
    return o+f'<path fill="{c}" stroke="{d}" stroke-width="1.200" d="M20 16C22 0 14-14 2-15C-6-15-7-5 1-4C7-2 6 12 11 22z"/><path fill="#fff" fill-opacity=".35" d="M-3-13C-6-12-6-7-2-6.500C2-7 2-12-3-13z"/></g>'
def sleeve(w,l,c,tw=1.2): return f'<path class="q" fill="{c}" d="M{-w/2} 0H{w/2}L{w/2*tw:.1f} {l}H{-w/2*tw:.1f}z"/><path fill="#fff1d6" d="M{-w/2-2} -7H{w/2+2}V8H{-w/2-2}z"/><path fill="none" stroke="#000" stroke-opacity=".16" stroke-width="1.500" d="M{-w*.12:.1f} 12L{-w*.18:.1f} {l}"/>'
G=lambda x,y,b,a=0,s=1:f'<g transform="translate({x:.1f} {y:.1f}) rotate({a}) scale({s})">{b}</g>'
T='h1{position:absolute;left:21px;top:44px;z-index:3;font:300 92px/.84 Fr,serif;letter-spacing:-.05em}h1 strong{display:block;font-weight:800}.pg>svg{position:absolute;left:0;top:0}'
ttl='<h1>My <strong>ratings</strong></h1>'; O={}
nm=lambda t:(lambda p:f'{p[0]} <strong>{p[1]}</strong>' if len(p)>1 else f'<strong>{p[0]}</strong>')(t.rsplit(' ',1))
# heads seen from behind: six haircuts
def head(k,c,l):
    b={0:'M-62 120C-60 78-34 72-17 66C-34 52-38 20-24 2C-10-14 16-14 28 2C40 20 36 52 18 66C36 72 60 78 62 120z',1:'M-62 120C-60 80-34 74-16 68C-42 62-50 30-38 8C-24-18 24-18 38 8C50 30 42 62 16 68C34 74 60 80 62 120z',2:'M-62 120C-60 80-40 76-34 70C-38 40-36 8-22-4C-10-14 14-14 24-4C38 8 40 44 36 72C44 76 60 82 62 120z',3:'M-62 120C-60 78-34 72-17 66C-32 50-36 24-26 8C-20-2-14-6-12-8C-18-26 14-28 12-8C16-6 24 0 28 8C36 26 34 52 18 66C36 72 60 78 62 120z',4:'M-62 120C-60 78-34 72-17 66C-28 56-31 40-30 22L-46 20C-46 14-32 12-28 10L-24-16C-10-22 14-22 26-16L30 10C36 12 48 14 48 20L32 22C32 42 30 56 18 66C36 72 60 78 62 120z',5:'M-62 120C-60 78-34 72-17 66C-34 56-52 58-50 40C-58 28-50 12-42 8C-42-8-24-18-12-14C0-24 20-20 26-10C42-10 48 6 44 14C56 24 52 42 44 46C44 60 30 60 18 66C36 72 60 78 62 120z'}[k%6]
    return f'<path class="q" fill="{c}" d="{b}"/><path fill="none" stroke="{l}" stroke-width="1.700" stroke-linecap="round" d="M-20 4C-10-8 14-9 24 3M-54 104C-50 86-38 80-26 76M54 104C50 86 38 80 26 76"/>'
# ---- 1: in the cinema, behind the audience
rows=[(470,[(78,100,46,0),(196,104,82,1),(312,100,40,2)],[(20,1),(137,3),(254,0),(372,5)],'#8f1b3e','#ffb3c0'),(716,[(70,88,30,3),(196,88,62,4),(320,88,34,5)],[(8,4),(133,2),(258,5),(384,1)],'#741433','#f98ba0'),(950,[(78,88,34,6),(200,88,60,7),(318,88,26,8)],[(18,0),(139,5),(260,4),(376,3)],'#5a0e29','#d66b84'),(1180,[(70,84,34,9),(196,84,50,10),(318,84,8,11)],[(8,2),(133,1),(258,3),(384,0)],'#430a20','#b04c68')]
def sign(q,x,y,w,i,sh,yb): # poster on a stick with hand and sleeve, bottom at yb
    h=w*1.5; fl=1 if i%2 else -1; b=f'<path fill="#c98f4a" d="M-4-20h8V46h-8z"/>'+G(0,60,sleeve(34,yb-y-60,SL[(i*5+1)%6]))+G(0,24,fist(SK[i%5],fl)); sh.append(G(x,y,pic(q[0],0,-h/2-2,w,h,fl*2.2)+'').replace('</g></g>','</g></g>')); return G(x,y,b)
S1=''
for y,P,Hd,c,l in rows:
    sh=[]; st=[]
    for x,w,up,i in P: S1+=sign(RT[i],x,y-up+30,w,i,sh,y+90)
    S1+=''.join(sh)
    for x,w,up,i in P: S1+=num(x+w/2-3,y-up+30-w*1.5+6,w*.24,RT[i][1])+(hrt(x-w/2+5,y-up+30-w*1.5+8,1.05,'#ff5a4a') if RT[i][2] else '')
    S1+=f'<path fill="{c}" d="M0 {y+118}H390V{y+420}H0z"/>'+''.join(G(x,y+14,head(k,c,l)) for x,k in Hd)
O['1']=('#430a20','#fdb9c4',Q+T+'''#app,.pg{background:#f98ba0}.scn{position:absolute;left:0;right:0;top:0;height:262px;background:50% 24%/cover}.scn:after{content:"";position:absolute;left:0;right:0;bottom:0;height:9px;background:#17110f}.scn p{position:absolute;left:24px;right:24px;bottom:24px;text-align:center;font:500 20px/25px Jost;color:#ffe14d;text-shadow:0 0 3px #000,0 1px 2px #000,1px 0 2px #000,-1px 0 2px #000}h1{top:46px!important;font-size:40px!important;line-height:42px!important;letter-spacing:-.03em!important;left:24px!important;color:#fff1d6}h1 strong{display:inline!important}.cap{position:absolute;left:24px;right:24px;top:276px;display:flex;justify-content:space-between;font:300 27px/30px Fr,serif;letter-spacing:-.03em;color:#fdb9c4}.cap strong{font-weight:800}''',f'<div class="scn" style="background-image:linear-gradient(rgba(20,4,15,.72),rgba(20,4,15,0) 46%),url({ST["Project Hail Mary"]})"><p>Cried twice, laughed more.</p></div>{ttl}<svg viewBox="0 0 390 1500" width="390" height="1500">{S1}</svg>',fill)
# ---- 2: five people per movie, one hand up for every star
S2=''; y=236
for i,q in enumerate(RT[:3]+RT[3:5]+[RT[8]]):
    c=('#6d0f2c','#8f1b3e')[i%2]; a=''
    for k in range(5):
        x=166+k*46
        if k<q[1]: u=(0,-9,4,-5,2)[(k+i)%5]; a+=G(x,y+122+u,sleeve(23,62,SL[(k*2+i)%6],1.15)+G(0,-18,fist(SK[(k+i)%5],1 if k%2 else -1),0,.72)+star(0,-51,18,'#f8b93d',.1*(-1)**k)+'<path stroke="#c98f4a" stroke-width="4" d="M0-34V-28"/>')
    S2+=a+''.join(f'<path class="q" fill="{c}" d="M{146+k*46} {y+196}V{y+162}q0-17 17-17h8q17 0 17 17V{y+196}z"/><path fill="none" stroke="#f98ba0" stroke-width="1.300" d="M{151+k*46} {y+190}V{y+164}q0-13 13-13h6q13 0 13 13V{y+190}"/>' for k in range(5))+pic(q[0],76,y+108,104,156,(-2,1.8)[i%2])+(hrt(28,y+32,1.2,'#e23b1e') if q[2] else '')+f'<path fill="{c}" d="M0 {y+186}H390V{y+198}H0z"/>'
    y+=222
O['2']=('#6d0f2c','#fff1d6',Q+T+'#app,.pg{background:#f98ba0;color:#6d0f2c}.nn{position:absolute;left:146px;right:20px;font:300 27px/28px Fr,serif;letter-spacing:-.03em;z-index:2}.nn strong{font-weight:800}',ttl+f'<svg viewBox="0 0 390 1700" width="390" height="1700">{S2}</svg>'+''.join(f'<div class="nn" style="top:{y0+2}px">{nm(q[0])}</div>' for y0,q in zip(range(236,9999,222),RT[:3]+RT[3:5]+[RT[8]])),fill)
# ---- 3: one crowd, signs as high as the score; it goes on sideways
base=742; lev={5:352,4:440,3:506,2:566,1:620}
order=[3,0,8,1,5,2,10]; X=[44,118,196,268,344,420]; S3=''
S3+=''.join(f'<path stroke="#14223a" stroke-opacity=".34" stroke-width="1.500" stroke-dasharray="1 7" stroke-linecap="round" d="M0 {lev[n]-52}H390"/>' for n in(5,4,3,2))
sh='';st=''
for j,i in enumerate([4,0,11,1,8,2]):
    q=RT[i]; x=(46,116,182,246,312,372)[j]; w=(82,104,70,104,76,104)[j]; y=lev[q[1]]+w*.72+(0,14,0,-16,0,20)[j]; h=w*1.5; fl=1 if j%2 else -1
    S3+=f'<path fill="#c98f4a" d="M{x-4} {y-20}h8V{base}h-8z"/>'+G(x,y+(62,78,30,84,50,70)[j],G(0,40,sleeve(34,360,SL[(i*5+j)%6]))+fist(SK[(i+j)%5],fl)); sh+=G(x,y,pic(q[0],0,-h/2,w,h,fl*2.4))+num(x+w/2-6,y-h+8,w*.24,q[1])+(hrt(x-w/2+7,y-h+10,1.1,'#e23b1e') if q[2] else '')
S3+=sh+st; HC=['#2b2a86','#6d0f2c','#0f5d57','#17110f','#e23b1e','#14223a']
S3+=''.join(G(x,644+(k%2)*10,head(k+1,HC[k%6],'#fff1d6')) for k,x in enumerate((-6,64,140,214,288,362)))+''.join(G(x,702,head(k+3,HC[(k+3)%6],'#fdb9c4'),0,1.12) for k,x in enumerate((26,112,196,280,366)))
O['3']=('#14223a','#fff1d6',Q+T+'#app,.pg{background:#6296ff;color:#14223a}',ttl+f'<svg viewBox="0 0 390 900" width="390" height="900">{S3}</svg>',fill)
# ---- 4: one big hand holds my movies like cards
S4=''; piv=(196,776); cards=[(8,-41),(4,-27.500),(3,-14),(2,0),(1,13.500),(0,27)]; sk=SK[0]
rays=''.join(f'<path fill="#136a63" d="M196 760L{196+900*math.cos(a):.0f} {760-900*math.sin(a):.0f}L{196+900*math.cos(a+.09):.0f} {760-900*math.sin(a+.09):.0f}z"/>' for a in [k*.18+.02 for k in range(18)])
S4+=rays
for i,a in cards:
    q=RT[i]; w,h=150,225; S4+=f'<g transform="translate({piv[0]} {piv[1]}) rotate({a}) translate(0 -268)"><rect class="q" x="{-w/2-7}" y="{-h/2-7}" width="{w+14}" height="{h+14}" rx="9" fill="#fff1d6"/><image href="IMG_{q[0]}_" x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice"/>'+num(-w/2+12,-h/2+13,25,q[1])+(hrt(-w/2+10,-h/2+50,1,'#e23b1e') if q[2] else '')+'</g>'
S4+=G(204,742,G(0,34,sleeve(34,60,'#e23b1e',1.3))+fist(SK[0],1),4,4.1)+G(196,884,star(0,0,19,'#f8b93d',.2))
sel=''.join(G(40+k*30,226,star(0,0,14 if k<4 else 21,'#f8b93d' if k==4 else '#0a4540',.05)+f'<text y="{5 if k<4 else 7.500}" text-anchor="middle" font-family="Fr" font-weight="800" font-size="{14 if k<4 else 21}" fill="{"#14223a" if k==4 else "#f8b93d"}">{k+1}</text>') for k in range(5))
O['4']=('#e23b1e','#fff1d6',Q+T+'#app,.pg{background:#0f5d57;color:#f8b93d}',ttl+f'<svg viewBox="0 0 390 960" width="390" height="960">{S4}</svg>',fill)
# ---- 5: arms reach in from both sides, the fingers count, the movies hang on the sleeve
S5=''; y=296
peg=lambda x,y:f'<path class="q" fill="#c98f4a" d="M{x-4} {y-14}h8l1.500 28h-11z"/><path stroke="#7d4f1d" stroke-width="1.500" d="M{x-5} {y-1}h10"/>'
for n,idx,sl,s in ((5,[0,1,2],'#e23b1e',0),(4,[3,4,5,6],'#2b2a86',3),(3,[8,9,10],'#0f5d57',2),(2,[11],'#f8b93d',1)):
    fl=1 if n%2 else -1; lab=''
    arm=f'<g transform="translate({195-fl*195} {y}) scale({fl} 1)"><path class="q" fill="{sl}" d="M-10-34L206-23V23L-10 34z"/><path fill="none" stroke="#000" stroke-opacity=".16" stroke-width="1.600" d="M20 8L200 5M60-16L150-13"/><path fill="#fff1d6" d="M204-26h15V26h-15z"/><g transform="translate(219 0) rotate(90) scale(1.02)">{palm(n,SK[s])}</g></g>'
    S5+=arm; w=80 if len(idx)<4 else 76; h=w*1.5
    for j,i in enumerate(idx):
        q=RT[i]; x0=24+w/2+j*(w+(14 if len(idx)<4 else 12.500)); x=x0 if fl>0 else 390-x0; a=(-2.5,2,-1.5,2.4)[j%4]; S5+=pic(q[0],x,y+24+h/2+6,w,h,a)+peg(x,y+24)+(hrt(x+w/2-5,y+38,1,'#ff5a4a' if n!=5 else '#fff1d6') if q[2] else '')
    y+=226
O['5']=('#6d0f2c','#fff1d6',Q+T+'#app,.pg{background:#f98ba0;color:#6d0f2c}',ttl+f'<svg viewBox="0 0 390 1300" width="390" height="1300">{S5}</svg>',fill)
for k,(nb,ni,css,body,js) in O.items(): open(f'tr/op/V{k}.html','w').write(H.page(css,f'<div class="pg">{body}</div>'+O1.nav('r',nb,ni),js,k,set(O1.F)))
