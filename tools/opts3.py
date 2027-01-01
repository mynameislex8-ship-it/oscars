"third round for my ratings: three pages with an object of their own, none like another tab"
import sys,json,math,random; sys.path.insert(0,'tools')
import home as H,opts as O1,opts2 as O2
from opts2 import star,kern,f
FM=json.load(open('home/films-map.json'))
RT=[('The Odyssey',5,1,'A storm you can hear with your eyes closed.'),('La Bola Negra',5,1,''),('Project Hail Mary',5,0,'Cried twice, laughed more.'),('The Invite',4,1,'The dinner scene!'),('Obsession',4,0,''),('Toy Story 5',4,1,''),('Wild Horse Nine',4,0,'Two old men and a very long walk.'),('I Love Boosters',4,0,''),('Backrooms',3,0,''),('The Debut',3,0,''),('Hoppers',3,1,''),('Digger',2,0,'')]
Q='.q{filter:drop-shadow(3px 4px 0 rgba(0,0,0,.24))}.pg{position:absolute;inset:0;overflow:hidden}svg{display:block}'
def num(x,y,r,n,c='#f8b93d',k='#14223a',o=0): return star(x,y,r,c,o)+f'<text x="{x}" y="{y+r*.36:.1f}" text-anchor="middle" font-family="Fr" font-weight="800" font-size="{r*1.02:.0f}" fill="{k}">{n}</text>'
hrt=lambda x,y,s,c='#ff9fb6':f'<path class="q" transform="translate({x} {y}) scale({s}) rotate(8)" fill="{c}" d="M0 11C-10 3-13-1-13-6A6.500 6.500 0 0 1 0-8A6.500 6.500 0 0 1 13-6C13-1 10 3 0 11z"/>'
pic=lambda F_,x,y,w,h,a,b='#fff1d6':f'<g transform="translate({x} {y}) rotate({a})"><rect class="q" x="{-w/2-3}" y="{-h/2-3}" width="{w+6}" height="{h+6}" fill="{b}"/><image href="IMG_{F_}_" x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice"/></g>'
fill="{const A=document.querySelector('.pg');A.innerHTML=A.innerHTML.replace(/IMG_(.+?)_/g,(m,f)=>IMG[f.replace(/&amp;/g,'&')])}"
O={}
# ---- A: the page is the popcorn bucket; the films stick on its five stripes
r=random.Random(5); HH=1500; top=446
heap=''
for row in range(5,-1,-1):
    y=top-6-row*31; w=[336,336,310,270,214,140,60][row]; n=max(2,int(w/46))
    for i in range(n): heap+=kern(195+(i-(n-1)/2)*w/max(1,n-1)*.96+r.uniform(-7,7),y+r.uniform(-7,7),r.uniform(1.750,2.150),r.randrange(360),r.randrange(3))
cw=390/5
A=f'<svg viewBox="0 0 390 {HH}" width="390" height="{HH}">{kern(338,74,2.2,20,1)}{kern(262,52,1.2,80,2)}{heap}'
A+=f'<g class="q"><path fill="#fff1d6" d="M0 {top}H390V{HH}H0z"/></g>'+''.join(f'<path fill="#d8242f" d="M{k*cw} {top}h{cw}V{HH}h-{cw}z"/>' for k in(0,2,4))
A+=f'<path fill="#14223a" fill-opacity=".2" d="M0 {top+30}H390v9'+''.join(f'a{cw/4:.2f} {cw/4*.8:.2f} 0 0 1-{cw/2} 0' for _ in range(10))+'z"/>'
A+=f'<path fill="#fff1d6" d="M0 {top-12}H390V{top+32}'+''.join(f'a{cw/4:.2f} {cw/4*.8:.2f} 0 0 1-{cw/2} 0' for _ in range(10))+f'z"/><path stroke="#d9bf8a" stroke-width="1.500" d="M0 {top-2}H390"/>'
for n in range(1,6):
    x=cw*(n-.5); L=[q for q in RT if q[1]==n]; A+=num(x,top+22,33,n,o=.06*(-1)**n)
    for i,q in enumerate(L):
        y=top+122+i*116; A+=pic(q[0],x,y,62,94,(-2.2,1.8,-1.2,2.4)[(i+n)%4])
        if q[2]: A+=hrt(x+25,y-46,.95)
O['A']=('#d8242f','#fff1d6',Q+'#app{background:#6296ff}h1{position:absolute;left:21px;top:46px;z-index:0;font:300 104px/.84 Fr,serif;letter-spacing:-.05em;color:#14223a}h1 strong{font-weight:800;display:block}.pg>svg{position:relative;z-index:1}.pg{background:#6296ff}.ct1{position:absolute;left:24px;top:88px;font:500 16px/22px Jost;color:#14223a}',f'<h1>My <strong>ratings</strong></h1>{A}</svg>',fill)
# ---- B: a strip of film; the review is the subtitle, a better film is a bigger picture
ST={q[0]:json.load(open(f'out/films/{FM[q[0]][0]}.json'))['still'] if q[0] not in('The Odyssey','The Debut') else None for q in RT}
import re
for k_,n_ in(('The Odyssey','odyssey'),('The Debut','debut')):
    t=open(f'app/screens/{n_}.html').read(); m=max(re.findall(r'data:image/(?:webp|jpeg);base64,[A-Za-z0-9+/=]+',t),key=len); ST[k_]=m
B=''; 
def fr(q,cls):
    sp=q[0].rsplit(' ',1); nm=f'{sp[0]} <strong>{sp[1]}</strong>' if len(sp)>1 else f'<strong>{sp[0]}</strong>'
    return f'<figure class="{cls}"><div class="im" style="background-image:url({ST[q[0]]})">{f"<p>{q[3]}</p>" if q[3] and cls!="s" else ""}</div><svg class="nm" viewBox="0 0 80 80">{num(40,40,34,q[1])}</svg>{"<svg class=hh viewBox=\'0 0 40 40\'>"+hrt(20,20,1.1)+"</svg>" if q[2] else ""}<figcaption>{nm}</figcaption></figure>'
B=''.join(fr(q,'b' if q[1]==5 else 'm' if q[3] else 's') for q in RT)
O['B']=('#17110f','#f8b93d',Q+'''#app,.pg{background:#17110f}.fl0{position:absolute;inset:0;background:#17110f}.fl0:before,.fl0:after{content:"";position:absolute;top:0;bottom:0;width:11px;background:repeating-linear-gradient(#0000 0 8px,#fff1d6 8px 24px,#0000 24px 32px)}.fl0:before{left:6px}.fl0:after{right:6px}.in{position:absolute;left:24px;right:24px;top:0}.in h1{padding:44px 0 6px;font:800 84px/.86 Fr,serif;letter-spacing:-.05em;color:#f8b93d}.in h1 strong{font-weight:800}.in h1 i{display:block;font-style:normal;font-weight:300}.gr3{display:grid;grid-template-columns:1fr 1fr;gap:22px 14px;margin-top:18px}figure{margin:0;position:relative}figure.b,figure.m{grid-column:1/3}.im{background:50% 26%/cover;position:relative}.b .im{height:214px}.m .im{height:150px;background-position:50% 30%}.s .im{height:106px}.im p{position:absolute;left:18px;right:18px;bottom:12px;margin:0;text-align:center;font:500 19px/24px Jost;color:#ffe14d;text-shadow:0 0 3px #000,0 1px 2px #000,1px 0 2px #000,-1px 0 2px #000;text-wrap:balance}.nm{position:absolute;right:-12px;top:-18px;width:74px}.s .nm{width:56px;right:-10px;top:-14px}.hh{position:absolute;left:-8px;top:-14px;width:38px}figcaption{font:300 25px/28px Fr,serif;letter-spacing:-.025em;color:#fff1d6;padding-top:7px}.s figcaption{font-size:21px;line-height:24px}figcaption strong{font-weight:700}''',f'<div class="fl0"></div><div class="in"><h1><i>My</i><strong>ratings</strong></h1><div class="gr3">{B}</div></div>','')
# ---- C: the audience votes; the better the film, the higher the sign
def arm(F_,n,x,y0,w,sl,sk,like,up,fl=1):
    h=w*1.5; y=y0-up; o=f'<path fill="#c98f4a" d="M{x-4} {y-6}h8V{y+66}h-8z"/>'
    o+=f'<path class="q" fill="{sl}" d="M{x-17} {y+66}L{x+17} {y+66}L{x+26+fl*5} {y0+190}H{x-24+fl*5}z"/><path fill="#fff1d6" d="M{x-19} {y+58}H{x+19}V{y+72}H{x-19}z"/>'
    o+=f'<g class="q"><path fill="{sk}" d="M{x-14} {y+60}C{x-20} {y+44} {x-19} {y+24} {x-15} {y+20}H{x+14}C{x+20} {y+26} {x+19} {y+46} {x+14} {y+60}z"/></g>'+''.join(f'<rect x="{x-17}" y="{y+17+k*9.4:.1f}" width="33" height="10.500" rx="5.200" fill="{sk}" stroke="#17110f" stroke-opacity=".28" stroke-width="1.200"/>' for k in range(4))+f'<path fill="{sk}" stroke="#17110f" stroke-opacity=".28" stroke-width="1.200" d="M{x+fl*18} {y+50}C{x+fl*22} {y+36} {x+fl*12} {y+20} {x-fl*2} {y+18}C{x-fl*9} {y+18} {x-fl*8} {y+27} {x} {y+28}C{x+fl*6} {y+31} {x+fl*4} {y+46} {x+fl*8} {y+54}z"/>'
    SR.append(num(x+w/2-2,y-h+8,w*.25,n,'#f8b93d')+(hrt(x-w/2+5,y-h+10,1.05,'#e23b1e') if like else '')); return o+pic(F_,x,y-h/2+4,w,h,fl*-2.4)
def seats(y,c,l,n=6): 
    w=390/(n-1); return ''.join(f'<path class="q" fill="{c}" d="M{k*w-w/2+3:.1f} {y+150}V{y+26}q0-26 26-26h{w-58:.1f}q26 0 26 26V{y+150}z"/><path fill="none" stroke="{l}" stroke-width="1.500" d="M{k*w-w/2+11:.1f} {y+150}V{y+30}q0-21 21-21h{w-64:.1f}q21 0 21 21V{y+150}"/>' for k in range(n))
SK=['#f0c09a','#8a5433','#d99a6c','#5e3621','#f5d0b0']; SL=['#e23b1e','#2b2a86','#0f5d57','#6296ff','#17110f','#f8b93d']
D=[(560,[(80,112,150,1),(200,112,196,-1),(310,108,160,1)],'#6d0f2c','#f98ba0'),(850,[(66,84,126,1),(196,84,150,-1),(316,84,122,1)],'#8f1b3e','#ffb3c0'),(1090,[(76,84,70,1),(196,84,96,-1),(314,84,60,1)],'#6d0f2c','#f98ba0'),(1330,[(70,84,60,1),(196,84,76,-1),(314,84,22,1)],'#8f1b3e','#ffb3c0')]
SR=[]; C=''; i=0
for y,L,c,l in D:
    for x,w,up,fl in L:
        q=RT[i]; C+=arm(q[0],q[1],x,y-40,w,SL[(i*5+1)%6],SK[i%5],q[2],up-60,fl); i+=1
    C+=''.join(SR); SR.clear(); C+=seats(y,c,l)+f'<path fill="{c}" d="M0 {y+80}H390V{y+375}H0z"/>'
O['C']=('#6d0f2c','#fff1d6',Q+'#app,.pg{background:#f98ba0}h1{position:absolute;left:21px;top:44px;font:800 96px/.84 Fr,serif;letter-spacing:-.05em;color:#6d0f2c}h1 strong{font-weight:800}h1 i{font-style:normal;font-weight:300;display:block}.pg>svg{position:absolute;left:0;top:0}',f'<h1><i>My</i><strong>ratings</strong></h1><svg viewBox="0 0 390 1480" width="390" height="1480"><g transform="translate(0 40)">{C}</g></svg>',fill)
for k,(nb,ni,css,body,js) in O.items(): open(f'tr/op/T{k}.html','w').write(H.page(css,f'<div class="pg">{body}</div>'+O1.nav('r',nb,ni),js,k,set(O1.F)))
