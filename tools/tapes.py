"one drawn tape per film: each box comes from that film's own world. every entry returns (width, ground colour, layers from back to front)"
import math,random
from spines import *
A={}
def tape(*n):
    def d(fn):
        for x in n: A[x]=fn
        return fn
    return d
class B:
    "a box being laid out"
    def __init__(s,z,w,g): s.z=z; s.w=w; s.g=g; s.o=[]
    def add(s,x): s.o.append(x); return s
    def svg(s,x,ex=''): return s.add(f'<svg style="left:0;top:0;width:{s.w}px;height:440px;{ex}" viewBox="0 0 {s.w} 440" fill="none">{x}</svg>')
    def bg(s,css): return s.add(f'<i style="inset:0;background:{css}"></i>')
    def pic(s,k,x,y,w,h,pos='50% 30%',ex='',dots=1):
        u=s.z['still'] if k=='s' else s.z['art']; s.add(P(u,x,y,w,h,pos,ex)); 
        if dots: s.add(f'<i class="ht" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{ex if "mask" in ex or "radius" in ex else ""}"></i>')
        return s
    def cut(s,h,bottom=10,x=0,k=None,ex='',wide=2.4):
        z=s.z; k=k or (None if z['sl'] in CUT else 's')
        if k: im=Image.open(f"vhs/cut/{z['sl']}-{k}.webp").convert('RGBA'); a=np.asarray(im.getchannel('A'))>110; ys=np.where(a.mean(1)>.02)[0]; xs=np.where(a.mean(0)>.02)[0]; im=im.crop((xs[0],ys[0],xs[-1]+1,ys[-1]+1)); im.thumbnail((620,620)); r=im.width/im.height; b=io.BytesIO(); im.save(b,'WEBP',quality=88); u=uri(b.getvalue())
        else: u=cut(z); r=z['ca']
        h=min(h,s.w*wide/r); return s.add(f'<img class="ct" src="{u}" style="height:{h:.0f}px;bottom:{bottom}px;margin-left:{x}px;{ex}">')
    def t(s,x,y,w,h,col=None,rot=90,f=None,words=False,m=1.5,out=0,sp=0,al='c',ex=''): 
        q=T(s.z,x,y,w,h,s.g,rot=rot,col=col,fs=f,words=words,max_=m,out=out,sp=sp,al=al); return s.add(q.replace('class="fit"',f'class="fit {ex}"') if ex else q)
    def col(s,t,x,y,w,h,c,f,m=1.8,ex=''): return s.add(f'<div class="fit" data-r="90" data-m="{m}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><span class="tx" style="font-family:{f};color:{c};{ex}">{esc(t)}</span></div>')
    def n(s,kind,y,x=0): 
        q=num(s.z,s.w+2*x,y,kind); return s.add(q) if q else s
    def sm(s,t,y,fs,c,ex='',x=0,w=0): return s.add(small(t,x,y,w or s.w-2*x,fs,c,ex))
    def v(s,t,x,y,h,fs,c,f='osw',ex=''): return s.add(vert(t,x,y,h,fs,c,f,ex))
    def head(s,c,g,y=11,d=26,t='OSCARS HOME VIDEO'): s.add(mark(s.w/2-d/2,y,d,c,g)); return s.sm(t,y+d+3,6,c) if t else s
    def by(s,y,c,fs=6.6): return s.sm(f'A FILM BY<br><b>{esc(last(s.z)).upper()}</b>',y,fs,c,'line-height:1.25')
    def ft(s,k,c,g='#000',y=0):
        w=s.w; z=s.z
        if k=='box': s.add(vhs(c,g,w/2-17,398,34,0))
        if k=='pill': s.add(vhs(g,c,w/2-17,398,34,1))
        if k=='red': s.add(vhs('#c01a2b','#fff',w/2-17,394,34,0)).sm(no(z),413,7,c)
        if k=='plain': s.sm(f'VHS<br><span style="font-size:7px">HI-FI {no(z)}</span>',394,13,c,'font-family:arch;line-height:12px')
        if k=='line': s.add(f'<i style="left:10px;right:10px;top:396px;height:1px;background:{c}"></i>').sm(f'VHS {no(z)}',400,8.4,c).sm('CLOSED CAPTIONED',411,5.4,c)
        if k=='stat': s.add(f'<span class="mk0" style="left:{w/2-10}px;top:384px;width:20px;height:34px;color:{c};border-radius:0">{STAT}</span>')
        if k=='time': s.sm(f'T-{z["t"] or 120}',392,14,c,'font-family:arch').sm('HI-FI STEREO',410,5.8,c)
        return s
    def end(s): return s.w,s.g,''.join(s.o),False
R=random.Random
L_=lambda pts:' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)
rays=lambda cx,cy,r,n,c,o=1,off=0:''.join(f'<path d="M{cx} {cy}L{cx+r*math.cos((k+off)*2*math.pi/n):.1f} {cy+r*math.sin((k+off)*2*math.pi/n):.1f}L{cx+r*math.cos((k+off+.5)*2*math.pi/n):.1f} {cy+r*math.sin((k+off+.5)*2*math.pi/n):.1f}z" fill="{c}" opacity="{o}"/>' for k in range(n))
rings=lambda cx,cy,n,d,c,sw=1,r0=0:''.join(f'<circle cx="{cx}" cy="{cy}" r="{r0+d*(k+1)}" stroke="{c}" stroke-width="{sw}"/>' for k in range(n))
waves=lambda y0,y1,st,w,c,sw=1.4,a=5,l=22:''.join(f'<path d="M-10 {y}'+''.join(f'q{l/4} {-a} {l/2} 0t{l/2} 0' for _ in range(int(w/l)+3))+f'" stroke="{c}" stroke-width="{sw}"/>' for y in range(int(y0),int(y1),st))
def hills(w,y,c,seed,amp=26,base=440):
    r=R(seed); p=[(0,y+r.random()*amp)]; x=0
    while x<w: x+=r.uniform(8,20); p.append((min(x,w),y+r.uniform(-amp,amp)*.7))
    return f'<path d="M{L_(p)}V{base}H0z" fill="{c}"/>'
def dotsv(w,y0,y1,n,c,seed,r0=.5,r1=1.5):
    r=R(seed); return ''.join(f'<circle cx="{r.uniform(0,w):.1f}" cy="{r.uniform(y0,y1):.1f}" r="{r.uniform(r0,r1):.1f}" fill="{c}" opacity="{r.uniform(.4,1):.2f}"/>' for _ in range(n))
zig=lambda w,y,h,c,n=6:f'<path d="M0 {y}'+''.join(f'L{w*(k+.5)/n:.1f} {y+h}L{w*(k+1)/n:.1f} {y}' for k in range(n))+f'" fill="{c}"/>'
# ------------------------------------------------- the films expected to win the most
@tape('odyssey')
def _(z):
    b=B(z,96,'#1d0d08'); key='M2 12V2h12v7H7V6h3'; g=lambda y:''.join(f'<path d="{key}" transform="translate({3+k*15} {y})" stroke="#e5b45a" stroke-width="1.6"/>' for k in range(6))
    return b.pic('a',0,34,96,250,'62% 22%','-webkit-mask:linear-gradient(transparent,#000 12% 62%,transparent 84%)').svg(f'<path d="M0 0h96v34H0z" fill="#7a2413"/>{g(10)}<path d="M0 420h96v20H0z" fill="#7a2413"/>').t(6,236,84,86,'#f2c56b',rot=0,f='lime',words=True,m=2.4).by(328,'#f2c56b',6.4).add(num(z,96,352,'gold')).sm('expected nominations',402,7.4,'#f2c56b').end()
@tape('la-bola-negra')
def _(z): return B(z,70,'#f3a5a2').svg('<circle cx="35" cy="402" r="46" fill="#17090a"/><path d="M8 380a34 34 0 0 1 20-17" stroke="#fff" stroke-opacity=".3" stroke-width="3" stroke-linecap="round"/>').cut(74,79,k='a').head('#17090a','#f3a5a2').t(6,62,58,178,'#17090a').n('gold',244).ft('pill','#f3a5a2','#17090a').end()
@tape('you-can-see-everything')
def _(z):
    b=B(z,72,'#2d718b'); e=lambda cy,s,c:f'<g transform="translate(36 {cy}) scale({s})"><path d="M-28 0Q0-24 28 0 0 24-28 0z" fill="#fff6ea"/><circle r="12" fill="{c}"/><circle r="5.500" fill="#0c2530"/><circle cx="4" cy="-4" r="2.200" fill="#fff"/></g>'
    return b.svg(rings(36,46,14,15,'#9fd3e2',.9,20)+e(46,1.05,'#3f8fd0'),'opacity:1').t(7,92,58,184,'#fff6ea').cut(136,4,k='a').n('price',290,14).end()
@tape('wild-horse-nine')
def _(z): return B(z,74,'#e9e0c8').pic('a',7,14,60,60,'50% 26%','border-radius:50%').svg('<circle cx="37" cy="44" r="30.500" stroke="#2a1712" stroke-width="2"/><path d="M37 10v68M3 44h68M37 34h4M37 54h4M27 41v6M47 41v6" stroke="#2a1712" stroke-width="1"/>').t(8,88,58,214,'#d9481c').svg('<g fill="#8f8772"><path d="M8 392V350l5-14 12-3 8 6v14l4 8-3 6v25z"/><path d="M46 392V358l4-11 10-2 7 5v11l3 7-2 5v19z"/></g><path d="M0 390q36-9 74 0v50H0z" fill="#7d8a3b"/><path d="M12 352h12M12 356l6 2M49 361h10" stroke="#5b543f" stroke-width="2"/>').n('red',304).ft('box','#e9e0c8','#5a6128').end()
@tape('the-invite')
def _(z):
    c='#174a47'; return B(z,72,'#f4ead3').bg('repeating-linear-gradient(90deg,#b3202c55 0 9px,transparent 9px 18px),repeating-linear-gradient(#b3202c55 0 9px,transparent 9px 18px),#f7efdc').svg(f'<rect x="8" y="98" width="56" height="230" fill="#fffaf0" stroke="{c}" stroke-width="1"/><rect x="11" y="101" width="50" height="224" stroke="{c}" stroke-width=".6"/><circle cx="36" cy="52" r="34" fill="#fff"/><circle cx="36" cy="52" r="33.500" stroke="#c9bfa8"/><path d="M4 344v22M8 344v22M12 344v22M8 366v28M62 344q8 14 0 28v22" stroke="{c}" stroke-width="2.200" stroke-linecap="round"/>').pic('a',11,27,50,50,'46% 22%','border-radius:50%').t(16,112,40,204,c).n('red',342).ft('plain',c).end()
@tape('project-hail-mary')
def _(z): return B(z,92,'#0a0a12').svg(dotsv(92,0,440,90,'#fff',3)+'<circle cx="46" cy="196" r="64" fill="#e0661a" opacity=".25"/><circle cx="46" cy="196" r="44" fill="#ff9a2e" opacity=".5"/><circle cx="46" cy="196" r="30" fill="#ffdf8a"/>').t(9,18,74,66,'#fff6e2',rot=0,m=1).cut(196,14,k='a').svg('<path d="M0 414h92v26H0z" fill="#0a0a12"/>').sm('IN SPACE, NOBODY SCIENCES ALONE'[:0]+'HI-FI STEREO&ensp;VHS '+no(z),419,6.6,'#ffb35c').n('kind',326,-22).by(92,'#ffb35c',5.8).end()
@tape('possible-love')
def _(z): return B(z,62,'#173b5e').bg('linear-gradient(#0f2a4b,#2f6b9a 55%,#123048)').svg('<circle cx="42" cy="40" r="13" fill="#f3f1dc"/><circle cx="37" cy="36" r="11" fill="#1c4468" opacity=".35"/>'+''.join(f'<path d="M{x} 440v-{h}" stroke="#0a1f1c" stroke-width="{s}"/>' for x,h,s in((4,130,5),(14,90,3),(56,150,6),(48,80,3)))).t(6,68,50,186,'#f6f2e4').pic('s',7,300,48,60,'50% 20%','box-shadow:0 0 0 3px #f6f2e4').svg('<path d="M31 297v66M7 330h48" stroke="#f6f2e4" stroke-width="2"/>').n('price',258,4).ft('time','#f6f2e4').end()
@tape('debut')
def _(z):
    f=''.join(f'<path d="M{k*9} 0h9v{70+14*abs(4-k)}q-4.500 9-9 0z" fill="{"#8f1420" if k%2 else "#b81c2a"}"/>' for k in range(9)); lamp=''.join(f'<circle cx="{x}" cy="{y}" r="2.300" fill="#ffe08a"/>' for y in range(136,322,15) for x in(5,71)); return B(z,76,'#2a0709').svg(f'<path d="M0 0h76v440H0z" fill="#3a0a0d"/><path d="M38 60L-30 440h136z" fill="#ffd978" opacity=".16"/>{f}<path d="M0 0h76v9H0z" fill="#e6b84a"/>{lamp}').t(12,128,52,190,'#ffe9b0',f='lime').cut(110,14).svg('<path d="M0 424h76v16H0z" fill="#8a5727"/>').n('gold',12).end()
@tape('i-play-rocky')
def _(z): return B(z,70,'#ddd9cf').pic('s',0,0,70,440,'52% 20%','filter:grayscale(1) contrast(1.25);-webkit-mask:linear-gradient(transparent 46%,#000 66%)').svg('<path d="M-5 300q40 9 80 0M-5 330q40 9 80 0M-5 360q40 9 80 0" stroke="#b3202c" stroke-width="5"/><path d="M-5 300q40 9 80 0" stroke="#fff" stroke-opacity=".35"/>').head('#17120f','#ddd9cf').t(6,60,58,218,'#17120f').n('price',282).ft('box','#17120f','#ddd9cf').end()
@tape('digger')
def _(z): return B(z,84,'#e8501a').svg('<path d="M0 372q14-20 26-8t24-6 34 6v76H0z" fill="#4a1c0c"/>'+dotsv(84,374,430,40,'#8b3d1c',5,1,3)).cut(276,60,k='a',wide=9,ex='max-height:276px').by(22,'#2a0f06',7).n('gold',52).ft('plain','#f7e3c8').end()
@tape('elsinore')
def _(z): return B(z,66,'#2c1c10').pic('s',0,232,66,208,'94% 60%','-webkit-mask:linear-gradient(transparent,#000 30%)').svg('<path d="M0 0h66v30H54v-9h-9v9H37v-9h-8v9h-8v-9h-9v9H0z" fill="#b98a4a"/>').t(12,48,42,204,'#eecf96').by(262,'#eecf96').n('kind',310).ft('pill','#2c1c10','#eecf96').end()
@tape('all-of-a-sudden')
def _(z): return B(z,64,'#7f86c4').bg('linear-gradient(#5b66b0,#b9a9d6 48%,#efc5d2 66%,#5a6a8e)').svg(hills(64,330,'#46557f',2,10)+hills(64,362,'#2c3a5c',7,7)).t(7,34,50,240,'#26306e').cut(74,38).n('gold',282).ft('line','#fff3fa').end()
@tape('dune-part-three')
def _(z): return B(z,74,'#e0a04a').bg('linear-gradient(#f7e2a6,#f0b95a 52%,#c8702a 78%,#7a3414)').svg('<circle cx="37" cy="330" r="40" fill="#fff3c8"/><path d="M0 346q26-30 74-8v102H0z" fill="#a8501c"/><path d="M0 372q40-22 74 4v64H0z" fill="#6d2b10"/>').cut(84,72).t(16,40,42,232,'#4a1c08').head('#4a1c08','#f7e2a6',9,20,'').n('red',384,-14).sm('VHS<br>HI-FI',392,8,'#f7e2a6','text-align:right',x=8).end()
@tape('club-kid')
def _(z):
    # the light of the poster shoots up from the two dancers; a paper wristband goes round the box
    bm=''.join(f'<path d="M36 336L{a} -4H{b}z" fill="{c}"/>' for a,b,c in((-170,-60,'#e8452c'),(-60,-8,'#f2693a'),(-8,14,'#ffab1f'),(14,44,'#ffe21a'),(44,58,'#ffb84a'),(58,84,'#f58a9b'),(84,130,'#e46fc4'),(130,260,'#8f6be0')))
    band='<g transform="rotate(-7 36 380)"><path d="M-6 364h84v27H-6z" fill="#e8ff3a"/><path d="M-6 367.500h84M-6 387.500h84" stroke="#0c0a0d" stroke-width="1" stroke-dasharray="2.500 2"/></g>'
    return B(z,72,'#0c0a0d').svg(bm).pic('a',0,196,72,176,'50% 0%','background-size:158px auto;-webkit-mask:linear-gradient(transparent,#000 26%,#000 80%,transparent);filter:saturate(1.25) contrast(1.05)').t(9,14,54,206,'#0c0a0d').svg(band).sm('COMEDY DRAMA',374,6.6,'#0c0a0d','font-family:arch;transform:rotate(-7deg)').ft('box','#fff','#0c0a0d').end()
# ------------------------------------------------- one or two expected
@tape('fatherland')
def _(z): return B(z,68,'#26272a').bg('linear-gradient(#c9c8c2 0 38%,#26272a 38%)').svg('<path d="M34 250L-26 440h120z" fill="#101113"/><path d="M0 167h68" stroke="#111" stroke-width="2"/>').pic('s',0,0,68,150,'50% 30%').t(9,178,50,200,'#f4f1e6').n('price',118,10).ft('plain','#f4f1e6').end()
@tape('the-only-living-pickpocket-in-new-york')
def _(z):
    r=R(4); sk=''.join(f'<path d="M{x} 440V{(h:=r.randint(236,330))}h12v{440-h}z" fill="{c}"/>'+''.join(f'<path d="M{x+3+4*(i%2)} {h+8+i*9}h2v3h-2z" fill="#ffd36a" opacity=".9"/>' for i in range(8)) for x,c in((0,'#3d0c10'),(13,'#570f16'),(26,'#3d0c10'),(39,'#570f16'),(52,'#3d0c10'),(63,'#570f16'))); return B(z,74,'#cf3a2a').bg('linear-gradient(#a81e22,#f08a4a 70%)').svg(sk).cut(146,8).t(8,46,58,206,'#fff0d8').sm('OSCARS HOME VIDEO',14,7,'#fff0d8').by(24,'#fff0d8',5.6).n('gold',242,18).end()
@tape('primetime')
def _(z): return B(z,76,'#0c1c33').bg('repeating-linear-gradient(#0c2d5c 0 2px,#08203f 2px 4px)').svg('<rect x="6" y="14" width="64" height="66" rx="9" fill="#26201c"/><rect x="11" y="19" width="54" height="46" rx="10" fill="#000"/><path d="M28 14L16 0M48 14L60 0" stroke="#8d857a" stroke-width="2"/><circle cx="18" cy="73" r="2.500" fill="#e33"/><path d="M30 73h30" stroke="#8d857a" stroke-width="2"/>').pic('s',12,20,52,44,'50% 40%','border-radius:9px').t(8,96,60,226,'#f2f7ff').sm('ON AIR',336,11,'#fff','font-family:arch;background:#d3202c;padding:3px 0;border-radius:3px',x=14).ft('red','#cfe2ff').end()
@tape('obsession')
def _(z): return B(z,64,'#120308').pic('s',0,0,64,220,'76% 40%','-webkit-mask:linear-gradient(#000 60%,transparent)').svg('<path d="M32 392c-26-20-30-40-14-46 8-2 13 5 14 10 1-5 6-12 14-10 16 6 12 26-14 46z" stroke="#ff2b45" stroke-width="3" style="filter:drop-shadow(0 0 5px #ff2b45)"/><path d="M34 360l-6 9 8 6-7 11" stroke="#ff2b45" stroke-width="1.500"/>').t(8,132,48,200,'#ff5a6b',ex='gl').ft('line','#ffb3ba',y=0).n('gold',84,16).end()
@tape('disclosure-day')
def _(z): return B(z,66,'#dfe9e6').bg('linear-gradient(#f4faf7,#a9c1bd)').svg(rings(33,68,9,9,'#5c7d7a',.7,14)).pic('a',5,38,56,60,'88% 34%','background-size:auto 150px;border-radius:50%').t(9,116,48,204,'#101a1c').svg('<ellipse cx="33" cy="360" rx="24" ry="6" fill="#101a1c"/><path d="M22 357a11 9 0 0 1 22 0z" fill="#101a1c"/><path d="M20 364L8 394h50L46 364z" fill="#fff" opacity=".7"/>').n('price',328,8).ft('plain','#101a1c').end()
@tape('rose')
def _(z): return B(z,64,'#0d0d0d').pic('s',0,232,64,208,'74% 50%','filter:grayscale(1);-webkit-mask:linear-gradient(transparent,#000 26%)').head('#caa84a','#0d0d0d',12).t(14,62,36,196,'#caa84a').svg('<path d="M10 396q22-8 44 0" stroke="#caa84a"/><g transform="translate(32 280)" stroke="#caa84a" stroke-width="1.300"><path d="M0 0c-6-2-7-9 0-11 7 2 6 9 0 11zM-8-3c-3-10 4-15 8-15s11 5 8 15c-2 7-14 7-16 0zM0 5v16M0 14c5-6 9-5 10-4-2 5-6 6-10 4"/></g>').ft('line','#caa84a').end()
@tape('fjord')
def _(z): return B(z,74,'#1f5f86').bg('linear-gradient(#9cc7d8,#e6eee9 40%,#2b7390 41%,#0f3a54)').svg(hills(74,118,'#6e93a6',3,18,190)+hills(74,142,'#33566b',9,16,190)+'<path d="M14 118l5-9 6 9zM52 128l5-9 6 9z" fill="#fff"/><g><path d="M10 190v-18l8-8 8 8v18z" fill="#b3202c"/><path d="M8 173l10-10 10 10" stroke="#fff" stroke-width="1.500"/><path d="M44 190v-15l7-7 7 7v15z" fill="#b3202c"/><path d="M15 178h6v6h-6zM48 179h5v5h-5z" fill="#ffe08a"/></g>'+waves(198,244,9,74,'#bfe0ea',1,2,18)).t(8,232,58,106,'#ffffff').n('red',344).by(20,'#0f3a54').ft('box','#fff','#1f5f86').end()
@tape('being-heumann')
def _(z): return B(z,72,'#c9281e').svg('<g transform="translate(36 356)"><circle r="46" stroke="#5a0d0a" stroke-width="5"/><circle r="40" stroke="#ffd9b8" stroke-width="1.200"/>'+''.join(f'<path d="M0 0L{40*math.cos(k*math.pi/12):.1f} {40*math.sin(k*math.pi/12):.1f}" stroke="#ffd9b8" stroke-width=".8"/>' for k in range(24))+'<circle r="6" fill="#ffd9b8"/></g>').head('#fff0dc','#c9281e').t(7,60,58,236,'#fff0dc').cut(92,30).ft('','').end()
@tape('artificial')
def _(z):
    r=R(9); bits=''.join(f'<text x="{4+x*8.500}" y="{12+y*11}" font-family="type" font-size="9" fill="#ff9fc0" opacity="{max(0,.75-y*.022)*r.uniform(.4,1):.2f}">{r.choice("01")}</text>' for y in range(34) for x in range(8)); return B(z,70,'#3a1c33').bg('linear-gradient(#5d2742,#2a1430)').svg(bits).t(17,58,36,212,'#ffe3ec').cut(150,8).n('price',262,12).head('#ffe3ec','#3a1c33',12,24,'').end()
@tape('mouse')
def _(z): return B(z,74,'#ff86c8').svg('<path d="M0 0h74v440H0z" fill="#ffa8d8"/>'+''.join(f'<path d="M0 {y}h74" stroke="#5b8fd6" stroke-opacity=".5" stroke-width=".8"/>' for y in range(16,440,13))+'<path d="M12 0v440" stroke="#e0305a" stroke-width="1"/>').t(14,24,54,196,'#e0127a').cut(150,34,k='a',x=30).n('kind',226).ft('line','#a10d58').end()
@tape('tender-loving-care')
def _(z): 
    b=B(z,72,'#e8746a')
    for i,(x,y) in enumerate(((0,6),(100,8),(12,99),(100,96))): b.pic('a',4,12+[0,1,2,3][i]*0+(i//2)*0,0,0) if 0 else None
    b.pic('a',6,14,60,62,'0% 2%','background-size:auto 186px').pic('a',6,312,60,70,'100% 100%','background-size:auto 186px')
    return b.t(8,94,56,198,'#1c2c63',f='arch').ft('box','#1c2c63','#e8746a').end()
@tape('the-further-mis-adventures-of-cliff-booth')
def _(z): return B(z,76,'#e88a1c').bg('#f0a22a').svg(rays(38,96,420,22,'#c8541a',.75)+'<path d="M0 398h76v42H0z" fill="#5a1d0a"/>').pic('a',6,24,64,86,'50% 12%','border-radius:32px;box-shadow:0 0 0 3px #5a1d0a').t(6,124,64,240,'#3a1206').svg(''.join(f'<path d="M-4 {372+i*9}h84" stroke="{c}" stroke-width="7"/>' for i,c in enumerate(('#8c2a12','#d9481c','#f6c244')))).sm('STUNTS BY C. BOOTH'[:0]+'VHS '+no(z),406,7.6,'#f6c244').end()
@tape('wildwood')
def _(z):
    r=R(3); tr=''.join(f'<path d="M{x} 440L{x+s*.5:.0f} {440-h}L{x+s} 440z" fill="{c}"/>' for x,s,h,c in((-12,34,190,'#16324a'),(30,36,220,'#16324a'),(58,34,170,'#16324a'),(-4,26,120,'#0c1f30'),(18,30,140,'#0c1f30'),(50,28,110,'#0c1f30'))); cr=''.join(f'<path d="M{x} {y}q4-6 8 0 4-6 8 0-4-2-8 3-4-5-8-3z" fill="#0c1420"/>' for x,y in((6,16),(46,12),(26,30),(54,38)))
    return B(z,72,'#6e9ac4').bg('linear-gradient(#9cc0de,#3f6f9e)').svg(tr+cr).t(8,56,56,202,'#0c1f30').cut(130,20,k='a').svg('<circle cx="0" cy="0" r="0"/>').n('gold',262,18).ft('','').end()
@tape('coyote-vs-acme')
def _(z): return B(z,84,'#f0a040').bg('linear-gradient(#f7c257,#ef8a3a)').svg('<path d="M-4 350l10-60h26l8 60zM52 350l6-84h20l12 84z" fill="#c2511f"/><path d="M0 346q40-10 84 0v94H0z" fill="#a03c16"/><path d="M34 440l6-90h6l12 90z" fill="#3a2a24"/><path d="M43 356v14M44 380v18M45 408v22" stroke="#f6d34a" stroke-width="2"/>').cut(236,112,k='a',wide=1.4,ex='filter:brightness(1.3) contrast(1.1)').add('<b class="st" style="left:16px;top:16px;width:52px;height:46px;background:#e3b06a;font:14px/17px arch;padding-top:6px;box-shadow:inset 0 0 0 2px #7a4517;--r:-3deg;color:#5a2f0c">ACME<br><span style="font:7px/9px osw">FRAGILE<br></span></b>').n('red',334,-18).ft('plain','#ffe9c4').end()
@tape('toy-story-5')
def _(z):
    cl=lambda x,y,s:f'<g transform="translate({x} {y}) scale({s})" fill="#fff"><circle r="10"/><circle cx="12" cy="-5" r="12"/><circle cx="26" cy="0" r="10"/><path d="M-6 0h36v10H-4z"/></g>'
    return B(z,100,'#7cc3ee').svg(cl(10,40,.8)+cl(60,24,.9)+cl(66,160,.8)+cl(4,190,.9)+cl(40,262,.7)+cl(-6,300,.8)+cl(76,310,.8)+'<path d="M0 392h100v48H0z" fill="#b87a3c"/><path d="M0 402h100M0 416h100M30 392v10M70 402v14M44 416v24" stroke="#8a5424"/>').t(5,54,90,130,'keep',rot=0,m=1).cut(150,30).n('red',206).by(20,'#123f6b',6.4).end()
@tape('tangles')
def _(z):
    r=R(6); s=''.join(f'<path d="M{r.uniform(-10,70):.0f} {r.uniform(0,60):.0f}'+''.join(f'q{r.uniform(-60,60):.0f} {r.uniform(10,50):.0f} {r.uniform(-30,30):.0f} {r.uniform(20,60):.0f}' for _ in range(8))+'" stroke="#5a5a5e" stroke-width="1.300" opacity=".55"/>' for _ in range(11)); return B(z,68,'#e9e8e4').svg(s).t(8,34,52,210,'#141416').cut(150,30).ft('','').end()
@tape('iron-boy')
def _(z): return B(z,68,'#59b4e8').pic('a',0,232,68,208,'52% 100%','background-size:auto 300px;-webkit-mask:linear-gradient(transparent,#000 16%)').svg('<g fill="#fff" opacity=".9"><circle cx="10" cy="30" r="14"/><circle cx="28" cy="24" r="16"/><circle cx="60" cy="58" r="13"/><circle cx="46" cy="66" r="10"/></g>').head('#0f4a78','#fff',14).t(8,66,52,170,'#ffffff').n('red',246,14).ft('box','#0f4a78','#fff').end()
@tape('ray-gunn')
def _(z): return B(z,76,'#123a8c').svg('<path d="M0 0h76v440H0z" fill="#0f2f78"/>'+rays(38,440,470,26,'#f4c62f',.92)+'<path d="M38 76l30 40H8z" fill="#0b1c4a"/><path d="M0 0h76v80H0z" fill="#0b1c4a"/>').sm('RAY<br>GUNN',14,32,'#ff8a2a','font-family:bebas;line-height:28px').cut(214,60,wide=1.5).svg('<path d="M0 380h76v60H0z" fill="#0b1c4a"/><path d="M0 383h76M0 387h76" stroke="#f4c62f"/>').ft('pill','#0b1c4a','#f4c62f').end()
@tape('hoppers')
def _(z): return B(z,78,'#ffc21a').svg('<path d="M0 340q20-26 40-8t38-12v120H0z" fill="#3f9b3a"/><path d="M0 390q30-22 78 0v50H0z" fill="#2b7fc4"/>'+waves(402,436,9,78,'#bfe6ff',1.200,2,18)).t(8,20,62,238,'#7a3408').cut(140,42).ft('plain','#fff').end()
@tape('forgotten-island')
def _(z):
    pl=lambda x,y,s,c:f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0q6 50-2 120" stroke="{c}" stroke-width="5"/>'+''.join(f'<path d="M0 0Q{20*math.cos(a):.0f} {20*math.sin(a)-14:.0f} {42*math.cos(a):.0f} {42*math.sin(a)+6:.0f}Q{20*math.cos(a):.0f} {20*math.sin(a)-4:.0f} 0 0z" fill="{c}"/>' for a in(-.3,-1,-1.9,-2.7,.35,2.8))+'</g>'
    return B(z,72,'#7a1c9e').bg('linear-gradient(#4a1280,#d0409c 55%,#ffb14a 82%)').svg('<circle cx="36" cy="330" r="24" fill="#ffe27a"/>'+pl(14,250,1.300,'#2b0a4a')+pl(60,280,1.100,'#2b0a4a')).t(9,24,54,216,'#ffe27a').cut(100,24).ft('','').end()
@tape('shaun-the-sheep-the-beast-of-mossy-bottom')
def _(z): return B(z,80,'#5a1e96').svg('<g stroke="#e9b3ff" stroke-width="2"><path d="M12 0l8 26-12 6 16 34M64 0l-10 30 13 8-18 40"/></g><path d="M0 440v-60q8-14 20-6 8-16 22-6 10-12 20 0 12-8 18 6v66z" fill="#f4efe2"/>').pic('a',8,44,64,150,'78% 0%','background-size:auto 226px;border-radius:32px 32px 6px 6px').t(6,220,68,104,'keep',rot=0,m=1).by(336,'#f4efe2',6).ft('plain','#5a1e96').end()
@tape('in-waves')
def _(z): return B(z,70,'#1f86c8').bg('linear-gradient(#9ad8f2,#1f86c8)').svg(''.join(f'<path d="M0 {250+i*26}q18-34 35 0t35 0v200H0z" fill="{c}"/>' for i,c in enumerate(('#7cc8ec','#4aa6dc','#2a86c4','#16659f','#0d4a7a','#083556')))).pic('s',8,14,54,54,'86% 40%','border-radius:50%').t(8,82,54,196,'#ff6f6a').n('gold',0).ft('box','#fff','#0d4a7a').end()
@tape('minotaur')
def _(z):
    m=''.join(f'<path d="M{x} {y}h{d}v{e}" stroke="#a9adc4" stroke-width="2" opacity=".5"/>' for x,y,d,e in [(R(i).randrange(-6,66,12),R(i+99).randrange(0,440,12),R(i+7).choice((12,24,36)),R(i+5).choice((12,24,-12))) for i in range(110)]); return B(z,68,'#3b3e55').svg(m).pic('s',7,16,54,84,'40% 40%').svg('<rect x="9" y="112" width="50" height="230" fill="#3b3e55"/>').t(12,116,44,212,'#f1f0ea').n('price',346).ft('plain','#f1f0ea').end()
@tape('benimana')
def _(z): return B(z,70,'#14264f').svg(''.join(zig(70,y,9,c) for y,c in((0,'#e8622c'),(9,'#f2b52b'),(18,'#1f8a5a'),(27,'#c42a3a')))+''.join(zig(70,y,8,c) for y,c in((404,'#c42a3a'),(412,'#1f8a5a'),(420,'#f2b52b'),(428,'#e8622c')))).t(10,54,50,196,'#fff2d8').cut(142,38,k='a').svg(zig(70,428,12,'#e8622c')).end()
@tape('coward')
def _(z):
    r=R(12); cam=''.join(f'<ellipse cx="{r.uniform(0,68):.0f}" cy="{r.uniform(0,440):.0f}" rx="{r.uniform(9,22):.0f}" ry="{r.uniform(6,14):.0f}" transform="rotate({r.uniform(-30,30):.0f} 34 220)" fill="{r.choice(["#33452f","#5f6b3c","#23301f"])}"/>' for _ in range(60)); return B(z,68,'#47553a').svg(cam).add('<i style="left:9px;top:46px;width:50px;height:226px;background:#e6dfc4"></i>').head('#e6dfc4','#23301f',10,24,'').t(13,54,42,210,'#1c2418').cut(112,30).ft('','').end()
@tape('filipinana')
def _(z): return B(z,72,'#3f86b8').bg('linear-gradient(#5f9fd0,#cfe4ea 62%,#3f8f4a 62.200%,#1f6a34)').cut(112,322,k='a',ex='-webkit-mask:linear-gradient(#000 60%,transparent 62%)') .t(9,126,54,196,'#ffffff',f='arch').svg('<path d="M52 330v66" stroke="#fff" stroke-width="2"/><path d="M52 330l-20 8 20 9z" fill="#e0303a"/><ellipse cx="52" cy="398" rx="9" ry="2.500" fill="#0c3318"/><circle cx="22" cy="402" r="4" fill="#fff"/>').sm(f'VHS {no(z)}',416,7.6,'#fff').end()
@tape('adult-supervision')
def _(z): return B(z,68,'#2a5f92').bg('linear-gradient(#77aede,#2a5f92)').svg('<g>'+''.join(f'<path d="M{x} 0h12l-14 26h-12z" fill="#17120f"/>' for x in range(-4,100,24))+'</g><path d="M0 26h68" stroke="#17120f" stroke-width="2"/>','background:linear-gradient(#f4c62f 26px,transparent 26px)').t(7,38,54,218,'#fff6e2',f='arch').cut(170,8,k='a').end()
@tape('the-dreamed-adventure')
def _(z): return B(z,68,'#f0b544').bg('radial-gradient(circle,#0003 1px,transparent 1.500px) 0 0/5px 5px,linear-gradient(#f4b63c,#8fc9b0)').head('#1b1a14','#f4b63c').t(8,60,52,212,'#1b1a14').cut(150,8,k='a',ex='filter:grayscale(1) contrast(1.6)').end()
@tape('once-upon-a-time-in-the-middle-east')
def _(z):
    la=lambda x,y,s:f'<g transform="translate({x} {y}) scale({s})"><path d="M0-22v8M0 14v12M-3 26h6" stroke="#f6c244" stroke-width="1.500"/><ellipse rx="15" ry="14" fill="#e0301e"/><ellipse rx="7" ry="14" stroke="#f6c244"/><path d="M-8-14h16M-8 14h16" stroke="#f6c244" stroke-width="3"/></g>'
    return B(z,82,'#8c0f18').svg('<path d="M0 6h82" stroke="#f6c244" stroke-width="1"/>'+la(18,32,1)+la(62,36,1)+la(40,54,.8)).col('Once upon a Time',44,80,26,176,'#ffe7b0','play',1.6).col('in the Middle East',14,80,26,176,'#ffe7b0','play',1.6).cut(172,8,k='a').end()
@tape('rehearsals-for-a-revolution')
def _(z): return B(z,76,'#bfe0dc').svg(dotsv(76,0,440,120,'#e0402c',4,.5,2)).pic('a',0,262,76,178,'50% 100%','background-size:auto 300px;-webkit-mask:linear-gradient(transparent,#000 16%)').t(8,16,60,232,'#d8341f',f='anton').ft('box','#d8341f','#fff').end()
@tape('woman-unknown')
def _(z): return B(z,68,'#8f0a10').pic('s',0,0,68,250,'60% 40%','filter:grayscale(1)').svg('<path d="M14 40q4-14 9-4t8-6 7 8 9-3 8 10l3 120q-3 40-6 10t-7 30-6-22-8 40-6-34-8 10-4-44z" fill="#d1121b" opacity=".93"/><path d="M22 60l2 150M34 56l1 170M46 60l1 130" stroke="#8f0a10" stroke-opacity=".5" stroke-width="2"/>').t(10,196,48,186,'#fff0e6',f='osw').ft('line','#fff0e6').end()
@tape('naza')
def _(z):
    fg=lambda x,y,s:f'<g transform="translate({x} {y}) scale({s})" stroke="#f4f1e8" stroke-width="1.600" stroke-linecap="round"><circle cy="-14" r="3.500"/><path d="M0-10V2M0-7l-6 6M0-7l6 6M0 2l-4 9M0 2l4 9"/></g>'
    return B(z,66,'#15151a').svg(fg(16,34,1)+fg(28,38,.7)+fg(52,60,1)+fg(18,298,1)+'<rect x="24" y="306" width="30" height="34" stroke="#f4f1e8" stroke-width="1.500"/>'+fg(39,328,.8)+fg(10,350,.7)+''.join(f'<path d="M0 {y}h66" stroke="#fff" stroke-opacity=".05" stroke-width="5"/>' for y in range(0,440,17))).t(8,80,50,200,'#f4f1e8').pic('s',0,356,66,84,'50% 100%','-webkit-mask:linear-gradient(transparent,#000 40%)').n('gold',0).sm('VHS HI-FI',412,8,'#f4f1e8').end()
@tape('once-upon-a-time-in-harlem')
def _(z): return B(z,82,'#5a2410').svg(''.join(f'<path d="M-6 {300-i*13}C30 {300-i*13} 40 {150-i*13} 90 {150-i*13}" stroke="{c}" stroke-width="13"/>' for i,c in enumerate(('#e0402c','#ef8a2a','#f6c65a','#2a8a78')))).t(9,14,64,96,'#ffe7bd',rot=0,m=1).cut(140,26).n('gold',236,20).svg('<path d="M0 414h82v26H0z" fill="#2c1006"/>').sm(f'VHS {no(z)}',420,8,'#f6c65a').end()
@tape('american-doctor')
def _(z): return B(z,68,'#efe3c8').svg(''.join(f'<path d="M{x} 0h8v96H{x}z" fill="#c4303a"/>' for x in(2,18,34,50))+'<path d="M0 0h68v40H0z" fill="#26406e"/>'+''.join(f'<circle cx="{8+13*(i%5)+(6 if i//5%2 else 0)}" cy="{8+i//5*12}" r="2.200" fill="#fff"/>' for i in range(14))+'<path d="M27 318h14v14h14v14H41v14H27v-14H13v-14h14z" fill="#c4303a"/>').t(8,108,52,196,'#26406e').cut(70,16).n('gold',0).end()
@tape('steal-this-story-please')
def _(z):
    r=R(2); nw=''.join(f'<path d="M{x} {y}h{r.randint(12,28)}" stroke="#1a1f18" stroke-width="1.600" opacity=".35"/>' for y in range(6,440,6) for x in(4,37)); return B(z,72,'#dfe0cf').svg(nw).add('<i style="left:0;top:18px;width:72px;height:30px;background:#1a1f18"></i>').sm('THE DAILY<br>OSCARS',21,11,'#dfe0cf','font-family:play;line-height:12px').add('<i style="left:7px;top:58px;width:58px;height:212px;background:#2f6b3c"></i>').t(12,64,48,200,'#fff6e2',f='anton').cut(158,8,ex='filter:grayscale(1) contrast(1.15)').end()
@tape('ask-e-jean')
def _(z): return B(z,70,'#e9e2f0').sm('ASK',10,31,'#c01a5a','font-family:play;line-height:30px').sm('SINCE 1993'[:0]+'DEAR READER',42,6.4,'#2b2f6e','letter-spacing:.12em').add('<i style="left:6px;right:6px;top:53px;height:2px;background:#2b2f6e"></i>').t(12,64,46,196,'#2b2f6e',f='play').svg('<path d="M10 262h50v34H26l-9 9v-9h-7z" fill="#c01a5a"/>').sm('Q&amp;A',266,17,'#fff','font-family:play').cut(136,8,k='a').end()
@tape('the-bend-in-the-river')
def _(z): return B(z,72,'#b5502a').svg(''.join(f'<path d="M0 {i*30}q20-18 40 0t40-4V440H0z" fill="{c}"/>' for i,c in enumerate(('#e8a468','#d98a4e','#c96f38','#b5562a','#a04522','#8c381b','#7a2e16','#8c381b','#a04522','#7a2e16','#642411','#521c0d','#431508')))+'<path d="M52 0q-60 70 0 130t-20 120 14 110-20 90" stroke="#2f7f8f" stroke-width="13"/><path d="M52 0q-60 70 0 130t-20 120 14 110-20 90" stroke="#9fd8d8" stroke-width="1.500"/>').t(8,60,56,250,'#fff0d6').ft('box','#fff0d6','#642411').end()
@tape('birds-of-war')
def _(z):
    bd=lambda x,y,s,c,r=0:f'<path transform="translate({x} {y}) rotate({r}) scale({s})" d="M-14 0q10-10 18-2l10-4-7 8q-4 8-14 6l-9 5 5-8z" fill="{c}"/>'
    return B(z,70,'#58bccb').svg('<circle cx="35" cy="34" r="12" fill="#c4303a"/>'+rays(35,34,24,12,'#c4303a',.9)+''.join(bd(x,y,1,c,r) for x,y,c,r in((14,76,'#17343c',-10),(52,84,'#17343c',12),(20,300,'#17343c',8),(54,288,'#c4303a',-14)))).t(8,94,54,188,'#8c1a2c').cut(92,8,k='s').n('gold',0).end()
@tape('14th')
def _(z): return B(z,80,'#efe2bd').svg(''.join(f'<path d="M8 {y}q6-4 12 0t12 0 12 0 12 0 12 0" stroke="#5a4318" stroke-width=".9" opacity=".45"/>' for y in range(20,300,8))+'<path d="M0 300q20-16 40 0t40 0v140H0z" fill="#b3202c"/>'+''.join(f'<path d="M0 {326+i*26}q20-16 40 0t40 0v13q-20 16-40 0t-40 0z" fill="#fff6e2"/>' for i in range(5))).add('<i style="left:0;top:70px;width:80px;height:96px;background:#17223f"></i>').t(8,78,64,80,'#fff6e2',rot=0,m=1.5).sm('WE THE<br>PEOPLE',22,17,'#3a2a0c','font-family:play;line-height:17px').by(180,'#3a2a0c',7).pic('s',10,212,60,74,'34% 40%').ft('box','#17223f','#fff6e2').end()
@tape('a-fox-under-a-pink-moon')
def _(z): return B(z,70,'#0f3a44').svg('<circle cx="35" cy="58" r="33" fill="#ff9ec4"/><circle cx="26" cy="48" r="6" fill="#ee82ae"/><circle cx="46" cy="66" r="8" fill="#ee82ae"/><circle cx="38" cy="38" r="3" fill="#ee82ae"/><path d="M0 382q34-26 70 0v58H0z" fill="#08252c"/><path d="M14 386q2-20 18-22l2-10 6 6 6-4 1 9 7 6-9 4q-3 9-12 11l4 8h-6l-5-7-6 7h-5z" fill="#e8662a"/><path d="M16 384q-14-4-10-20 4 10 13 11z" fill="#e8662a"/><path d="M5 364l3 6-3 2z" fill="#fff"/>'+dotsv(70,100,360,26,'#ffd7e6',6)).t(9,100,52,238,'#ff9ec4').ft('line','#ff9ec4').end()
@tape('musk')
def _(z): return B(z,72,'#050507').svg(dotsv(72,0,300,80,'#fff',11,.3,1.1)).t(9,18,54,216,'#ffd21a',f='arch').cut(176,10,k='s').sm('A FILM BY ALEX GIBNEY'[:0],0,1,'#000').n('gold',0).end()
@tape('one-in-a-million')
def _(z): return B(z,72,'#5e5fd0').svg(''.join(f'<circle cx="{6+x*10}" cy="{8+y*10}" r="2.300" fill="{"#ffd21a" if (x,y)==(3,4) else "#c9caff"}" opacity="{1 if (x,y)==(3,4) else .55}"/>' for y in range(26) for x in range(7))).add('<i style="left:14px;top:76px;width:44px;height:190px;background:#5e5fd0"></i>').t(17,80,38,182,'#ffffff',f='play').pic('a',0,262,72,178,'40% 30%','-webkit-mask:linear-gradient(transparent,#000 18%)').end()
@tape('remake')
def _(z): return B(z,70,'#1b1a17').svg(''.join(f'<rect x="{x}" y="{y}" width="6" height="8" rx="1.500" fill="#e9dfc4"/>' for y in range(5,440,14) for x in(4,60))).pic('s',14,8,42,60,'20% 50%').pic('a',14,72,42,60,'88% 100%','background-size:auto 150px').add('<i style="left:14px;top:136px;width:42px;height:226px;background:#3d6b3a"></i>').t(17,142,36,214,'#fff6e2').pic('s',14,366,42,60,'70% 40%').end()
@tape('to-hold-a-mountain')
def _(z): return B(z,72,'#dcd6b4').bg('linear-gradient(#bfc8b8,#efe6c0 45%)').svg('<path d="M36 40L74 150H-4z" fill="#8a9478"/><path d="M36 40l11 32-7-4-5 8-6-7-5 5z" fill="#fff"/>'+hills(72,300,'#6d7a4a',5,10)+hills(72,350,'#4c5a34',8,8)).t(9,96,54,184,'#26301c',f='abril').cut(150,8,k='a').by(14,'#26301c',6).end()
@tape('clarissa')
def _(z):
    fl=lambda x,y,s,c,d:f'<g transform="translate({x} {y}) scale({s})">'+''.join(f'<ellipse cy="-11" rx="6.500" ry="12" fill="{c}" transform="rotate({k*60})"/>' for k in range(6))+f'<circle r="5" fill="{d}"/></g>'
    return B(z,70,'#c4581a').svg(fl(12,20,1.1,'#ffb13a','#7a2408')+fl(56,34,1.3,'#fff0dc','#e88a1c')+fl(26,58,.9,'#e0305a','#ffd36a')+fl(60,72,.8,'#ffb13a','#7a2408')).t(10,92,50,176,'#fff0dc').cut(156,8).svg(fl(8,416,1.1,'#fff0dc','#e88a1c')+fl(62,420,1.2,'#ffb13a','#7a2408')+fl(36,430,.9,'#e0305a','#ffd36a')).end()
@tape('werwulf')
def _(z): return B(z,68,'#101316').svg('<circle cx="34" cy="66" r="30" fill="#e8e6d8"/><circle cx="26" cy="58" r="5" fill="#cfcdbd"/><circle cx="44" cy="74" r="7" fill="#cfcdbd"/><path d="M30 112c-3-16-6-26-10-34l5 1-3-13 6 8 1-14 5 14 5-13 1 14 6-7-3 15 5-2c-5 10-6 18-6 31z" fill="#101316"/>'+''.join(f'<path d="M{x} 440V{y}" stroke="#000" stroke-width="{s}"/><path d="M{x} {y+40}l-12-14M{x} {y+70}l11-16" stroke="#000" stroke-width="2"/>' for x,y,s in((6,250,5),(58,230,6),(22,310,3),(46,300,3)))).pic('s',0,322,68,118,'40% 50%','-webkit-mask:linear-gradient(transparent,#000 40%)').t(10,120,48,214,'#e8e6d8').ft('plain','#e8e6d8').end()
@tape('the-bride')
def _(z): return B(z,70,'#ece7da').pic('s',0,0,70,176,'34% 40%','filter:contrast(1.3)').svg('<path d="M35 170c12 4 10 20 4 30s4 24-3 60c-6-20 0-40-6-56s-8-30 5-34z" fill="#0c0b0b"/>'+dotsv(70,150,330,30,'#0c0b0b',9,.6,4)+'<path d="M0 340h70v100H0z" fill="#d1521a"/>').t(8,178,54,176,'#d1521a').ft('pill','#d1521a','#0c0b0b').by(352,'#0c0b0b',7).end()
@tape('paper-tiger')
def _(z): 
    r=R(3); st=''.join(f'<path d="M{0 if k%2 else 72} {y}q{(24 if k%2 else -24)} {r.randint(-10,4)} {(46 if k%2 else -46)} {r.randint(6,16)}q{(-22 if k%2 else 22)} -2 {(-46 if k%2 else 46)} 2z" fill="#17100a"/>' for k,y in enumerate(range(4,420,15))); return B(z,72,'#d9861f').svg(st).add('<i style="left:11px;top:44px;width:50px;height:214px;background:#17100a"></i>').t(15,50,42,202,'#ffd89a').cut(150,8,k='s').end()
@tape('queen-at-sea')
def _(z): return B(z,68,'#a9c6d2').svg(waves(300,440,11,68,'#2f6078',1.600,4,24)+'<path d="M16 56V30l9 10 9-15 9 15 9-10v26z" fill="#2f6078"/><path d="M16 60h36" stroke="#2f6078" stroke-width="3"/>').t(8,78,52,216,'#1d4257').pic('a',8,304,52,62,'0% 100%','background-size:auto 124px;box-shadow:0 0 0 3px #a9c6d2').ft('box','#1d4257','#dbe9ee').end()
@tape('your-mother-your-mother-your-mother')
def _(z):
    b=B(z,72,'#7c1414').bg('linear-gradient(#a81e16,#3f1a12 60%,#123a30)')
    for i,(x,c) in enumerate(((48,'#ff9a2a'),(28,'#2fae8c'),(8,'#ff9a2a'))): b.col('YOUR MOTHER',x-2,14,22,246,c,'anton',2.6)
    return b.cut(168,8).end()
@tape('behemoth')
def _(z): return B(z,70,'#3a2212').svg(''.join(f'<path d="M{x} 0v440" stroke="#e8c48a" stroke-width=".9" opacity=".7"/>' for x in(15,25,35,45,55))+''.join(f'<g transform="translate({x} {y})"><ellipse rx="5" ry="3.800" transform="rotate(-20)" fill="#e8c48a"/><path d="M4.500 0v-22" stroke="#e8c48a" stroke-width="1.500"/></g>' for x,y in((20,40),(40,58),(30,82),(50,30),(16,270),(46,256)))).add('<i style="left:9px;top:92px;width:52px;height:158px;background:#3a2212"></i>').t(11,94,48,154,'#ffe6bd').cut(166,8,k='a').n('price',10).end()
@tape('backrooms')
def _(z): return B(z,68,'#c9bb4c').bg('radial-gradient(circle at 50% 50%,#a8993a 1.500px,transparent 2px) 0 0/11px 18px,repeating-linear-gradient(90deg,#cfc254 0 10px,#c0b246 10px 11px)').svg('<path d="M8 16h52l6 20H2z" fill="#fffbe0"/><path d="M8 16h52l6 20H2zM25 16l-4 20M43 16l4 20" stroke="#8a7f30"/><path d="M0 36h68v20H0z" fill="#fffbe0" opacity=".3"/>').t(10,62,48,200,'#3a3510').cut(168,6,k='s').end()
@tape('wuthering-heights')
def _(z): return B(z,80,'#2c4a52').bg('linear-gradient(#16282e,#4f7a80 60%,#1b2f34)').svg('<path d="M50 0L38 46l12-3-20 56 9-3-14 52" stroke="#f2ffff" stroke-width="2.500" style="filter:drop-shadow(0 0 5px #bff)"/><path d="M38 46L18 70M30 99l22 26" stroke="#f2ffff"/>'+hills(80,376,'#0f1c20',4,8)+'<path d="M-4 250q30-26 50 0t40-14" stroke="#c0222e" stroke-width="5"/>').t(8,136,64,96,'#ffb3ae',rot=0,m=1).cut(156,30,k='s').ft('','').n('gold',10,22).sm(f'VHS {no(z)}',418,8,'#ffb3ae').end()
@tape('i-love-boosters')
def _(z):
    r=R(21); lp=''.join(f'<g transform="translate({r.uniform(0,84):.0f} {r.uniform(0,440):.0f}) rotate({r.uniform(0,360):.0f})"><path d="M-7 0a7 5.500 0 1 1 9 4.500" stroke="#2a0a2a" stroke-width="3.500"/><circle r="2.600" fill="#c02a90"/></g>' for _ in range(95)); return B(z,88,'#ff7ab8').svg(lp).add('<i style="left:8px;top:92px;width:72px;height:104px;background:#2fd0b0;transform:rotate(-3deg)"></i>').t(12,98,64,92,'#2a0a2a',rot=0,m=1.2).pic('a',10,226,68,124,'20% 100%','box-shadow:0 0 0 3px #ffe600;background-size:auto 330px').pic('a',10,14,68,64,'60% 0%','box-shadow:0 0 0 3px #ffe600;background-size:auto 190px').add('<b class="st" style="left:20px;top:366px;width:48px;height:44px;background:#ffe600;font:9px/10px osw;padding-top:7px;border-radius:3px;--r:5deg">SALE<em style="font:17px/18px arch">100%</em></b>').end()
@tape('michael')
def _(z): return B(z,72,'#a3121a').bg('linear-gradient(90deg,#8a0c14,#c81e24 40%,#a3121a)').svg('<path d="M36 0v440" stroke="#2a0608" stroke-width="9"/>'+''.join(f'<path d="M{31 if k%2 else 36} {k*5}h5v2.600h-5z" fill="#e6cf8a"/>' for k in range(88))+'<path d="M0 60l22 26M72 60L50 86M0 78l18 22M72 78l-18 22" stroke="#2a0608" stroke-width="5"/><path d="M4 330l18 10M68 330l-18 10" stroke="#e6cf8a" stroke-width="3"/>').add('<i style="left:12px;top:112px;width:48px;height:196px;background:#120606;border-radius:3px"></i>').t(15,118,42,184,'#f0cf72',f='script').pic('a',14,14,44,56,'50% 0%','background-size:auto 92px;border-radius:50%;box-shadow:0 0 0 2px #e6cf8a').n('gold',314).ft('box','#120606','#f0cf72').end()
@tape('wicker')
def _(z): return B(z,78,'#b07a3a').bg('repeating-linear-gradient(0deg,#0000 0 9px,#5a3512 9px 10px),repeating-linear-gradient(90deg,#c9944c 0 13px,#8a5a26 13px 26px)').svg(''.join(f'<path d="M{(-13 if j%2 else 0)+i*26} {j*10}h13v9h-13z" fill="#dcae66"/>' for j in range(45) for i in range(5))).add('<i style="left:9px;top:34px;width:60px;height:372px;background:#3f6f9a;border-radius:30px 30px 4px 4px;box-shadow:0 0 0 3px #5a3512"></i>').t(14,62,50,150,'#ffe0d2').cut(186,34,k='s').ft('','').sm('VHS '+no(z),414,8,'#2a1606','background:#dcae66',x=14).end()
@tape('sense-and-sensibility')
def _(z):
    r=R(5); return B(z,74,'#f0dfba').svg(''.join(f'<path d="M8 {y}'+''.join(f'q{r.uniform(2,5):.1f} {r.uniform(-5,-1):.1f} {r.uniform(6,10):.1f} 0' for _ in range(7))+'" stroke="#6b4a22" stroke-width=".8" opacity=".6"/>' for y in range(20,280,11))).add('<i style="left:9px;top:54px;width:56px;height:184px;background:#f0dfba"></i>').t(12,58,50,176,'#4a2c10').cut(150,8,k='s').svg('<circle cx="37" cy="266" r="17" fill="#a31b24"/><circle cx="37" cy="266" r="12" stroke="#6d0f16"/>').add(f'<span class="mk0" style="left:29px;top:255px;width:16px;height:22px;color:#ffd9c9;border-radius:0">{STAT}</span>').end()
@tape('the-devil-wears-prada-2')
def _(z): return B(z,82,'#f3eeea').svg(''.join(f'<path d="M{r_[0]} {r_[1]}q{r_[2]} 30 {r_[3]} 70" stroke="#b9b1ad" stroke-width=".9"/>' for r_ in [(R(i).randint(-10,80),R(i+50).randint(0,400),R(i+9).randint(-20,20),R(i+3).randint(-40,40)) for i in range(34)])+'<path d="M0 0h82v92H0z" fill="#c8102e"/><g fill="#fff"><path d="M12 62q22 2 34-22 6-10 14-10 10 0 12 6-14 2-18 14-2 8-4 24h-4l1-20q-9 14-22 14z"/></g>').t(8,102,66,112,'#c8102e',rot=0,m=1.1).cut(196,8,k='s',wide=2.6).end()
@tape('ebenezer')
def _(z): return B(z,68,'#10204a').bg('radial-gradient(60px 60px at 50% 70px,#ffb54a,#0000),linear-gradient(#142a5e,#060c22)').svg('<path d="M29 74h10v40H29z" fill="#f4ead3"/><path d="M34 40q10 14 6 22-2 8-6 8t-6-8q-3-8 6-22z" fill="#ffd36a"/><path d="M34 54q4 7 2 11t-4 0q-1-5 2-11z" fill="#fff"/><path d="M22 114h24v5H22z" fill="#c9a24a"/>'+''.join(f'<path d="M{x} 440q-20-60 6-110t-4-90" stroke="#7fb0f0" stroke-opacity=".25" stroke-width="9"/>' for x in(10,36,60))).t(8,126,52,158,'#ffe0a0').cut(150,8,k='s').end()
@tape('the-eyes-of-ghana')
def _(z): 
    k=''.join(f'<path d="M{x} {y}h{q}v9h-{q}z" fill="{c}"/>' for y in list(range(0,36,9))+list(range(404,440,9)) for x,q,c in((0,17,('#f2b52b','#c42a3a','#0f6a3e','#111')[y//9%4]),(17,17,('#c42a3a','#111','#f2b52b','#0f6a3e')[y//9%4]),(34,17,('#0f6a3e','#f2b52b','#111','#c42a3a')[y//9%4]),(51,21,('#111','#0f6a3e','#c42a3a','#f2b52b')[y//9%4]))); return B(z,72,'#0f4a34').svg(k+'<g transform="translate(36 330)"><circle r="42" fill="#0a2a1e" stroke="#e6d9b0" stroke-width="2"/>'+''.join(f'<circle cx="{31*math.cos(a*math.pi/3):.1f}" cy="{31*math.sin(a*math.pi/3):.1f}" r="7" fill="#e6d9b0"/>' for a in range(6))+'</g>').t(9,46,54,232,'#fff0c8').cut(74,72,k='a').end()
@tape('tenzing')
def _(z):
    fl=lambda y,d:f'<path d="M0 {y}Q35 {y+d} 70 {y}" stroke="#3a2a1c"/>'+''.join(f'<path d="M{3+i*13} {y+d*.5*math.sin((9+i*13)/70*math.pi):.1f}h11v14h-11z" fill="{c}"/>' for i,c in enumerate(('#2a6fc0','#fff','#d3303a','#2f9a4e','#f2c230'))); return B(z,70,'#7fb4d6').bg('linear-gradient(#3f86b8,#d6e8ee 70%)').svg('<path d="M42 180L80 330H-10z" fill="#5f7f94"/><path d="M42 180l14 54-9-7-8 12-8-12-9 9z" fill="#fff"/>'+hills(70,330,'#e9f1f3',3,8)+fl(14,14)+fl(46,12)).t(10,80,50,196,'#123a5a').cut(150,8,k='s').end()
@tape('gregg-allman-the-music-of-my-soul')
def _(z): return B(z,72,'#1fc9a8').svg('<g transform="translate(36 392)"><circle r="54" fill="#0f0f10"/>'+rings(0,0,9,4,'#3a3a3c',.8,14)+'<circle r="16" fill="#d8341f"/><circle r="2.500" fill="#1fc9a8"/></g>').pic('a',8,14,56,92,'50% 0%','background-size:auto 128px').t(8,116,56,206,'#1a0f0d').end()
@tape('maserati-the-brothers')
def _(z): return B(z,72,'#a8101a').svg('<path d="M24 0h8v440h-8zM40 0h8v440h-8z" fill="#fff6e2"/><circle cx="36" cy="52" r="27" fill="#fff6e2"/><path d="M36 52m-27 0a27 27 0 1 0 54 0a27 27 0 1 0-54 0" stroke="#17120f" stroke-width="2"/><path d="M0 98h72v218H0z" fill="#a8101a"/>').sm('20',31,38,'#17120f','font-family:arch;line-height:42px').add('<div class="fit" data-r="90" data-m="1.5" style="left:22px;top:106px;width:44px;height:202px"><span class="tx" style="font-family:play;color:#fff6e2">Maserati</span></div>').v('THE BROTHERS',9,110,194,10,'#ffc9a8','osw','letter-spacing:.2em').pic('s',6,322,60,62,'50% 30%').ft('plain','#17120f').end()
@tape('by-any-means')
def _(z): return B(z,72,'#f2b61c').bg('linear-gradient(90deg,#141210 50%,#f2b61c 50%)').pic('a',0,262,72,178,'50% 12%','background-size:auto 290px;filter:grayscale(1) contrast(1.2);-webkit-mask:linear-gradient(transparent,#000 18%)').col('BY ANY',38,18,32,236,'#141210','anton',2.4).col('MEANS',2,18,32,236,'#f2b61c','anton',2.4).ft('box','#f2b61c','#141210').end()
@tape('the-hunger-games-sunrise-on-the-reaping')
def _(z): return B(z,80,'#eceae0').bg('radial-gradient(circle at 50% 300px,#fff,#cfd6cf)').cut(150,66,k='s').head('#8c6a1c','#eceae0').col('THE HUNGER GAMES',40,58,28,186,'#8c6a1c','bebas',1.9).col('SUNRISE ON THE REAPING',18,58,18,186,'#4a3a12','bebas',1.5).sm(f'VHS {no(z)}',412,8,'#4a3a12').end()
@tape('linda-perry-let-it-die-here')
def _(z): return B(z,70,'#1a8fb4').svg('<circle cx="35" cy="300" r="60" fill="#ffd27a"/>'+''.join(f'<path d="M0 {300+i*11}h70v{3+i*1.300}H0z" fill="#1a8fb4"/>' for i in range(8))).t(9,20,52,212,'#fff3dc',f='type').cut(176,6,k='a').end()
@tape('tuner')
def _(z): return B(z,72,'#4f5190').svg(rings(8,96,16,9,'#c9caf0',.9,8)).pic('a',0,0,72,172,'30% 0%','background-size:auto 236px;-webkit-mask:linear-gradient(#000 60%,transparent)').svg(''.join(f'<path d="M0 {330+i*14}h72v13H0z" fill="#fffaf0" stroke="#22204a" stroke-width="1"/>' for i in range(8))+''.join(f'<path d="M0 {339+i*14}h42v8H0z" fill="#17152e"/>' for i in(0,1,3,4,5))).t(9,172,54,150,'#ffcf3a').end()
@tape('spider-man-brand-new-day')
def _(z):
    c=(36,70); wb=''.join(f'<path d="M{c[0]} {c[1]}L{c[0]+500*math.cos(k*math.pi/9):.0f} {c[1]+500*math.sin(k*math.pi/9):.0f}" stroke="#2a0408" stroke-width="1.200"/>' for k in range(18))+''.join('<path d="M'+'Q'.join([]) + ''.join((f'{c[0]+q*math.cos(k*math.pi/9):.1f} {c[1]+q*math.sin(k*math.pi/9):.1f}' if k==0 else f'Q{c[0]+q*.88*math.cos((k-.5)*math.pi/9):.1f} {c[1]+q*.88*math.sin((k-.5)*math.pi/9):.1f} {c[0]+q*math.cos(k*math.pi/9):.1f} {c[1]+q*math.sin(k*math.pi/9):.1f}') for k in range(19))+'" stroke="#2a0408" stroke-width="1.100"/>' for q in(16,34,56,82,112,146,184,226,272,322,376))
    return B(z,82,'#c4161c').svg(wb+'<path d="M0 330h82v110H0z" fill="#16418c"/><path d="M0 330h82" stroke="#0a1c40" stroke-width="3"/><path d="M8 84q4-32 26-20-2 26-26 20zM66 84q-4-32-26-20 2 26 26 20z" fill="#f4f4f0" stroke="#17080a" stroke-width="3.500"/>').add('<div class="fit" data-r="90" data-m="1.6" style="left:12px;top:104px;width:58px;height:218px"><span class="tx" style="font-family:anton;color:#fff;-webkit-text-stroke:2px #0a1c40;paint-order:stroke">SPIDER-MAN</span></div>').sm('BRAND<br>NEW DAY',342,15,'#ffd21a','font-family:arch;line-height:16px').ft('pill','#16418c','#fff').end()
@tape('godzilla-minus-zero')
def _(z): return B(z,78,'#0c1a2c').pic('s',0,0,78,260,'50% 40%','filter:contrast(1.2) brightness(1.25);-webkit-mask:linear-gradient(#000 70%,transparent)').svg(''.join(f'<path d="M39 {276+i*24}l-{s} 14 {s*.55:.0f} 2-{s*.4:.0f} 9 {s*.85:.0f}-2 {s*.85:.0f} 2-{s*.4:.0f}-9 {s*.55:.0f}-2z" fill="#58c8ff" opacity=".9" style="filter:drop-shadow(0 0 4px #2aa0ff)"/>' for i,s in enumerate((16,24,30,26,18)))).add('<div class="fit" data-r="90" data-m="1.8" style="left:10px;top:46px;width:58px;height:210px"><span class="tx" style="font-family:anton;color:#eaf6ff;-webkit-text-stroke:2px #0c1a2c;paint-order:stroke">GODZILLA</span></div>').sm('MINUS ZERO',262,11,'#eaf6ff','font-family:anton').sm('ゴジラ',14,15,'#eaf6ff','font-family:sans-serif').ft('line','#eaf6ff').end()
@tape('the-sheep-detectives')
def _(z): return B(z,96,'#7cc0e6').svg('<g fill="#fff">'+''.join(f'<circle cx="{x}" cy="{y}" r="{q}"/>' for x,y,q in((14,20,16),(36,14,18),(60,18,17),(82,16,18),(24,34,13),(52,36,15),(76,36,13)))+'</g><path d="M0 330q50-24 96 0v110H0z" fill="#4c8f34"/>').t(8,66,80,70,'#2c4a16',rot=0,m=1).pic('a',8,146,80,136,'50% 0%','background-size:auto 262px;border-radius:40px 40px 4px 4px;box-shadow:0 0 0 3px #fff').svg('<g transform="translate(48 366)"><circle r="17" fill="#fff" opacity=".35"/><circle r="17" stroke="#2c1c0c" stroke-width="4"/><path d="M12 12l15 15" stroke="#2c1c0c" stroke-width="6" stroke-linecap="round"/><path d="M-6 4c-2-6 4-10 6-4 2-6 8-2 6 4-2 5-10 5-12 0z" fill="#2c1c0c"/></g>').sm(f'VHS {no(z)}',414,8,'#fff').end()
@tape('star-wars-the-mandalorian-and-grogu')
def _(z): return B(z,82,'#e8921c').svg('<path d="M0 0h82v440H0z" fill="#14110f"/>'+dotsv(82,0,160,50,'#fff',14,.3,1)+'<circle cx="41" cy="210" r="66" fill="#ef7a1a"/><path d="M0 250q40-14 82 0v190H0z" fill="#8a3f12"/>').t(6,22,70,76,'keep',rot=0,m=1).pic('a',5,118,72,222,'52% 6%','background-size:auto 350px;border-radius:36px 36px 3px 3px').by(352,'#ffd9a0',7).ft('box','#ffd9a0','#14110f').end()
@tape('heart-of-the-beast')
def _(z):
    pw=lambda x,y,s,r:f'<g transform="translate({x} {y}) rotate({r}) scale({s})" fill="#0f2a1e"><ellipse cy="5" rx="7" ry="6"/><ellipse cx="-8" cy="-3" rx="3" ry="4"/><ellipse cx="-3" cy="-8" rx="3" ry="4.200"/><ellipse cx="3" cy="-8" rx="3" ry="4.200"/><ellipse cx="8" cy="-3" rx="3" ry="4"/></g>'
    return B(z,74,'#3f7a58').bg('linear-gradient(#d8c27a,#3f7a58 45%,#17402c)').svg(pw(16,32,1,-15)+pw(54,56,1,15)+pw(18,86,1,-15)+pw(56,112,1,15)).t(6,128,62,92,'#fff4d8',rot=0,m=1.2).cut(196,6,k='a').end()
def generic(z):
    "a short film without a poster: the shop's own plain sleeve, coloured by hand"
    i=z['i']; q=[('#b3202c','#f6d98a'),('#174c40','#f3e3bd'),('#26407a','#ffd36a'),('#5a2b6e','#ffc4dc'),('#c4581a','#fff0d8'),('#1f1b1a','#f0b84a'),('#e6c04a','#3a1410'),('#dfd3b4','#8c1220')][i%8]; g,c=q; k=(i//8+i)%5; w=(52,56,54,58,50)[k]; b=B(z,w,g); f=('play','anton','osw','slab','abril')[k]
    if k==0: b.svg(f'<path d="M0 0h{w}v64H0z" fill="{c}"/>').add(mark(w/2-15,16,30,g,c)).t(8,80,w-16,250,c,f=f)
    if k==1: b.svg(f'<rect x="5" y="70" width="{w-10}" height="270" fill="{c}"/>').head(c,g,14,26).t(10,78,w-20,254,g,f=f)
    if k==2: b.svg(''.join(f'<path d="M0 {14+j*9}h{w}" stroke="{c}" stroke-width="{6-j}"/>' for j in range(5))).t(9,74,w-18,262,c,f=f)
    if k==3: b.svg(f'<circle cx="{w/2}" cy="44" r="22" fill="{c}"/><circle cx="{w/2}" cy="44" r="7" fill="{g}"/>'+rings(w/2,44,2,4,g,1,9)).t(9,84,w-18,250,c,f=f)
    if k==4: b.svg(f'<rect x="4" y="8" width="{w-8}" height="376" stroke="{c}" stroke-width="1.500"/><rect x="7" y="11" width="{w-14}" height="370" stroke="{c}" stroke-width=".6"/>').t(11,24,w-22,310,c,f=f)
    b.sm((f'SHORT FILM<br>{z["t"]} MIN' if z['t'] else 'SHORT FILM'),350,(6.6 if k==4 or w<54 else 8),c,'line-height:10px'); return b.ft(('box','pill','line','plain','time')[k],c,g).end()
