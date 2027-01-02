"""Reaction stickers for the story picture. One object each, the word is part of it. react/*.svg.html -> Chrome -> tools/react_print.py"""
import sys,math,random,os
sys.path.insert(0,'tools'); import home as H
RED,CR,BK,TE,YE,IN,PK,RO,WI,SK,NV=['#e23b1e','#fff1d6','#17110f','#0f5d57','#f8b93d','#2b2a86','#fdb9c4','#f98ba0','#6d0f2c','#6296ff','#14223a']
T=lambda s,x,y,z,c,w=800,sp=-.045,extra='': f'<text x="{x}" y="{y}" font-family="Fr" font-weight="{w}" font-size="{z}" letter-spacing="{sp*z:.1f}" text-anchor="middle" fill="{c}" {extra}>{s}</text>'
sh=lambda d,dx=4,dy=5,o=.24: f'<path d="{d}" transform="translate({dx} {dy})" fill="#000" opacity="{o}"/>'
P=lambda d,c,e='': f'<path d="{d}" fill="{c}" {e}/>'
pol=lambda cx,cy,r,a: (cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)))
W={'pt':dict(cry=('Chorei',),sleep=('Dormi',),laugh=('Ri alto',),wreck=('Me destruiu',),twice=('Vi duas','vezes'),blink=('Não pisquei',),jump=('Pulei','da cadeira'),lost=('Não','entendi','nada'),over=('Superestimado',),oscar=('Leva o','Oscar'),love=('Romântico',),master=('Obra-','prima')),
   'en':dict(cry=('I cried',),sleep=('I slept',),laugh=('So funny',),wreck=('It broke me',),twice=('Saw it','twice'),blink=('Didn’t blink',),jump=('I jumped','off my seat'),lost=('I got','so','lost'),over=('Overrated',),oscar=('Give it','the Oscar'),love=('Romantic',),master=('Master-','piece'))}
def cry(w):
    t="M138,186 C150,150 112,128 140,92 C156,72 170,104 186,74 C198,48 214,34 236,58 C250,76 268,66 274,94 C282,126 250,150 264,186 Z"
    return P("M52,206 L98,168 L302,168 L348,206 Z",'#15766e')+'<ellipse cx="200" cy="186" rx="82" ry="10" fill="#07302d"/>'+P(t,CR)+P("M186,74 C192,110 168,140 182,186 L160,186 C146,150 176,120 170,92 Z",'#e6d2ad')+P("M236,58 C228,96 250,120 236,186 L220,186 C232,130 212,104 222,48 Z",'#e6d2ad')+P("M52,206 H348 V346 H52 Z",TE)+P("M52,206 H348 V216 H52 Z",'#0b4a45')+T(w[0],198,308,100 if len(w[0])<7 else 88,YE)
def sleep(w):
    m="M44,196 C40,128 118,112 200,126 C282,112 360,128 356,196 C352,262 296,294 250,282 C222,274 216,246 200,246 C184,246 178,274 150,282 C104,294 48,262 44,196 Z"; lash=lambda cx: ''.join(f'<path d="M{cx+r*34},{246+10*(1-r*r)} l{r*9},{13-abs(r)*3}" stroke="{PK}" stroke-width="5" stroke-linecap="round"/>' for r in(-.9,-.45,0,.45,.9))+f'<path d="M{cx-36},243 Q{cx},262 {cx+36},243" stroke="{PK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return P("M8,168 L70,158 L70,204 L8,196 Z M392,168 L330,158 L330,204 L392,196 Z",WI)+P(m,IN)+f'<path d="{m}" transform="translate(200 198) scale(.93 .90) translate(-200 -198)" fill="none" stroke="{PK}" stroke-width="3.4" stroke-dasharray="9 6"/>'+T(w[0],198,222,100 if len(w[0])<7 else 84,PK)+lash(118)+lash(282)
def laugh(w):
    o="M22,152 C78,84 140,74 200,106 C260,74 322,84 378,152 C360,272 286,340 200,340 C114,340 40,272 22,152 Z"; i="M58,160 C110,136 150,134 200,144 C250,134 290,136 342,160 C322,250 266,304 200,304 C134,304 78,250 58,160 Z"
    return P(o,RED)+P("M22,152 C78,84 140,74 200,106 C260,74 322,84 378,152 C320,120 262,112 200,130 C138,112 80,120 22,152 Z",'#b92a12')+f'<clipPath id="m"><path d="{i}"/></clipPath><g clip-path="url(#m)">'+P(i,BK)+'<ellipse cx="200" cy="322" rx="104" ry="52" fill="#f98ba0"/><path d="M200,282 V330" stroke="#d9607a" stroke-width="5"/>'+''.join(f'<path d="M{x},120 h38 v{h} q-19,13 -38,0 Z" fill="{CR}" stroke="{BK}" stroke-width="2.5"/>' for x,h in((67,50),(105,57),(143,62),(181,64),(219,62),(257,57),(295,50)))+'</g>'+T(w[0],198,256,82 if len(w[0])<8 else 64,CR)
def wreck(w):
    loop="M118,262 C60,300 20,262 48,232 C80,200 120,300 84,342 C52,372 24,330 66,314 C130,292 150,384 206,350 C250,322 190,290 180,326 C172,372 262,378 296,338 C330,300 268,282 268,318 C268,360 356,366 372,312 C382,276 330,262 290,262"
    reel=lambda x: f'<circle cx="{x}" cy="146" r="33" fill="#4a2a1c"/><circle cx="{x}" cy="146" r="17" fill="{CR}"/>'+''.join(f'<rect x="{x-3.5}" y="128" width="7" height="10" fill="{BK}" transform="rotate({a} {x} 146)"/>' for a in range(0,360,60))+f'<circle cx="{x}" cy="146" r="6" fill="{BK}"/>'
    return f'<path d="{loop}" fill="none" stroke="#2a140c" stroke-width="15" stroke-linejoin="round"/><path d="{loop}" fill="none" stroke="#7a4630" stroke-width="9"/><path d="{loop}" fill="none" stroke="#a8694a" stroke-width="2"/><g transform="rotate(-5 200 170)">'+P("M44,92 Q44,80 56,80 H344 Q356,80 356,92 V258 Q356,270 344,270 H56 Q44,270 44,258 Z",BK)+f'<rect x="76" y="106" width="248" height="80" rx="8" fill="#332824"/>'+reel(126)+reel(274)+f'<rect x="172" y="120" width="56" height="52" rx="4" fill="#5b4a42"/><rect x="62" y="194" width="276" height="60" fill="{CR}"/><rect x="62" y="194" width="276" height="9" fill="{RED}"/>'+T(w[0],198,243,49,BK)+'</g>'
def tick(c,k,inner): # teeth on both short sides
    n=9; L='M30,0 H290'; y=[i*150/n for i in range(n+1)]
    d='M0,0 H320 '+' '.join(f'L{320 if i%2==0 else 320},{y[i]} q-9,{75/n} 0,{150/n}' for i in range(n))+' H0 '+' '.join(f'q9,{-75/n} 0,{-150/n}' for i in range(n))+' Z'
    return f'<g transform="{k}">{sh(d,5,6,.28)}{P(d,c)}{inner}</g>'
def twice(w):
    dash=lambda c: f'<path d="M244,10 V140" stroke="{c}" stroke-width="4" stroke-dasharray="1 9" stroke-linecap="round"/>'
    a=tick(TE,'translate(52 66) rotate(-11 160 75)',dash(YE)+f'<text x="282" y="96" font-family="Fr" font-weight="800" font-size="64" text-anchor="middle" fill="{YE}">1</text>'+f'<rect x="18" y="14" width="212" height="122" fill="none" stroke="{YE}" stroke-width="3"/>'+T(w[0],124,62,46,YE))
    b=tick(YE,'translate(36 168) rotate(7 160 75)',dash(RED)+f'<text x="281" y="98" font-family="Fr" font-weight="800" font-size="70" text-anchor="middle" fill="{RED}">2</text>'+f'<rect x="18" y="14" width="212" height="122" fill="none" stroke="{RED}" stroke-width="3"/>'+T(w[0],124,70,56,BK)+T(w[1],124,119,56,BK))
    return a+b
def blink(w):
    e="M26,166 C86,76 314,76 374,166 C314,256 86,256 26,166 Z"; L=''
    for k in range(9):
        t=(k+.5)/9; x=26+348*t; y=166-4*t*(1-t)*68; a=-90+(t-.5)*96; x1,y1=pol(x,y,50+14*math.sin(t*3.14),a); nx,ny=pol(0,0,8,a+90); L+=P(f'M{x-nx:.1f},{y-ny:.1f} L{x1:.1f},{y1:.1f} L{x+nx:.1f},{y+ny:.1f} Z',BK)
    return L+P("M14,166 C80,58 320,58 386,166 C320,274 80,274 14,166 Z",BK)+P(e,CR)+f'<clipPath id="e"><path d="{e}"/></clipPath><g clip-path="url(#e)"><circle cx="200" cy="164" r="76" fill="{SK}"/>'+''.join('<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="5"/>'%(*pol(200,164,40,a),*pol(200,164,70,a),NV) for a in range(0,360,15))+f'<circle cx="200" cy="164" r="42" fill="{BK}"/><rect x="206" y="130" width="26" height="22" fill="{CR}"/><path d="M219,130 V152 M206,141 H232" stroke="{BK}" stroke-width="3"/>'+P("M26,166 C86,76 314,76 374,166 C314,104 86,104 26,166 Z",'#000','opacity=".18"')+'</g>'+f'<path d="M62,262 H338 L350,294 L338,334 H62 L50,300 Z" fill="{RED}"/>'+T(w[0],198,317,54,CR)
def pop(x,y,s,r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><path d="M-20,6 C-34,-4 -24,-24 -10,-18 C-8,-34 16,-34 16,-16 C32,-18 34,4 20,8 C22,24 2,28 -4,16 C-14,24 -26,16 -20,6 Z" fill="{CR}"/><path d="M-8,-4 C-2,-12 8,-8 8,0 C4,8 -6,8 -8,-4 Z" fill="{YE}"/><path d="M-16,4 C-10,12 -4,10 -4,16 M16,-14 C10,-10 12,-4 18,6" stroke="#d9b777" stroke-width="3" fill="none"/></g>'
def jump(w):
    return ''.join(pop(*q) for q in((92,64,1.0,10),(150,34,.86,80),(206,58,1.1,-20),(262,28,.9,140),(318,66,1.05,40),(52,112,.7,0),(354,122,.74,90)))+P("M104,330 L92,384 H124 L134,330 Z M296,330 L308,384 H276 L266,330 Z",BK)+P("M88,128 C88,96 112,92 200,92 C288,92 312,96 312,128 L300,262 H100 Z",RED)+P("M108,134 C110,112 126,110 200,110 C274,110 290,112 292,134 L283,250 H117 Z",'none','stroke="#a92512" stroke-width="4"')+P("M84,258 C84,246 92,244 200,244 C308,244 316,246 316,258 L326,318 C326,336 314,338 200,338 C86,338 74,336 74,318 Z",'#b92a12')+P("M48,214 H84 V344 H62 C54,344 48,338 48,330 Z M352,214 H316 V344 H338 C346,344 352,338 352,330 Z",BK)+P("M40,206 H94 V224 H40 Z M306,206 H360 V224 H306 Z",'#6b4024')+T(w[0],198,200,84 if len(w[0])<7 else 58,CR)+T(w[1],198,309,50 if len(w[1])<11 else 44,CR)
def lost(w):
    rn=random.Random(12); s=f'<circle cx="200" cy="200" r="184" fill="{SK}"/>'; R=[176,154,132,110,88]; gap=[90,250,40,200,320]
    for r,g in zip(R,gap):
        q=14*176/r/1.3; a,b=pol(200,200,r,g+q),pol(200,200,r,g-q); s+=f'<path d="M{a[0]:.1f},{a[1]:.1f} A{r},{r} 0 1 1 {b[0]:.1f},{b[1]:.1f}" fill="none" stroke="{NV}" stroke-width="8" stroke-linecap="round"/>'
    for i in range(4):
        for k in range(3): a=gap[i]+45+k*100+rn.uniform(-14,14); u,v=pol(200,200,R[i],a),pol(200,200,R[i+1],a); s+=f'<path d="M{u[0]:.1f},{u[1]:.1f} L{v[0]:.1f},{v[1]:.1f}" stroke="{NV}" stroke-width="8" stroke-linecap="round"/>'
    return s+f'<circle cx="200" cy="200" r="84" fill="{CR}"/><circle cx="200" cy="200" r="84" fill="none" stroke="{NV}" stroke-width="8"/>'+T(w[0],199,176,42,NV)+T(w[1],199,214,42,RED)+T(w[2],199,250,42,NV)
def over(w):
    b="M200,40 C318,40 380,108 372,176 C364,250 270,286 214,294 L226,316 H174 L186,294 C130,286 36,250 28,176 C20,108 82,40 200,40 Z"
    return f'<path d="M200,314 C226,340 170,352 198,390" fill="none" stroke="{BK}" stroke-width="5"/>'+P(b,RO)+P("M200,40 C318,40 380,108 372,176 C364,250 270,286 214,294 L200,294 C300,270 340,220 338,160 C336,104 290,56 200,40 Z",'#e0607a')+P("M84,92 C100,74 124,64 146,62 C130,76 108,92 98,116 C90,122 78,108 84,92 Z",CR)+T(w[0],197,188,56 if len(w[0])>10 else 74,WI)+f'<g transform="rotate(24 330 290)"><path d="M322,250 L330,214 L338,250 V330 H322 Z" fill="#8d8f98"/><path d="M330,214 L338,250 V330 H330 Z" fill="#5d5f69"/><circle cx="330" cy="342" r="25" fill="{RED}"/><path d="M314,334 a18,18 0 0 1 14,-11" stroke="{CR}" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
def oscar(w):
    s=P("M132,262 L96,392 L140,366 L170,394 L196,280 Z",'#b92a12')+P("M268,262 L304,392 L260,366 L230,394 L204,280 Z",RED); n=26
    for k in range(n): a,b,c=k*360/n,(k+.5)*360/n,(k+1)*360/n; p0,p1,p2=pol(200,172,160,a),pol(200,172,166,b),pol(200,172,160,c); s+=P('M200,172 L%.1f,%.1f L%.1f,%.1f Z'%(*p0,*p1),'#f8b93d')+P('M200,172 L%.1f,%.1f L%.1f,%.1f Z'%(*p1,*p2),'#d8921c')
    return s+'<circle cx="204" cy="177" r="118" fill="#000" opacity=".22"/>'+f'<circle cx="200" cy="172" r="118" fill="{RED}"/><circle cx="200" cy="172" r="106" fill="none" stroke="{CR}" stroke-width="3.5"/>'+T(w[0],199,164,58 if len(w[0])<8 else 54,CR)+T(w[1],198,218,70 if len(w[1])<7 else 46,YE)
def love(w):
    pet=lambda d,c: sh(d,3,4,.26)+P(d,c); s=f'<path d="M200,230 C206,280 192,320 200,388" stroke="{TE}" stroke-width="13" fill="none" stroke-linecap="round"/>'+P("M204,300 C240,258 300,262 322,246 C318,292 268,326 204,318 Z",TE)+P("M196,330 C160,300 112,306 88,290 C94,332 142,360 196,346 Z",'#0b4a45')
    for d,c in(("M200,262 C110,262 74,196 92,130 C130,150 150,170 200,176 C250,170 270,150 308,130 C326,196 290,262 200,262 Z",'#b92a12'),("M200,246 C130,240 82,176 112,92 C150,108 160,150 200,160 Z",RED),("M200,246 C270,240 318,176 288,92 C250,108 240,150 200,160 Z",'#d23317'),("M200,216 C140,206 130,120 158,68 C186,60 214,60 242,68 C270,120 260,206 200,216 Z",'#b92a12'),("M200,186 C156,176 154,118 172,86 C196,112 226,104 238,92 C250,126 244,178 200,186 Z",RED),("M202,158 C180,150 180,120 190,106 C204,122 216,118 224,112 C228,132 222,154 202,158 Z",WI)): s+=pet(d,c)
    return s+f'<path d="M30,262 L370,246 L356,284 L372,320 L32,336 L46,298 Z" fill="{PK}"/>'+T(w[0],198,311,64 if len(w[0])>8 else 70,WI,extra='transform="rotate(-2.7 200 300)"')
def master(w):
    s=''; 
    for k in range(20): x,y=200+172*math.cos(k*math.pi/10),200+150*math.sin(k*math.pi/10); s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{20 if k%5 else 31}" fill="#d8921c"/><circle cx="{x-2:.1f}" cy="{y-3:.1f}" r="{13 if k%5 else 21}" fill="{YE}"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{5 if k%5 else 8}" fill="#9a5f10"/>'
    return s+f'<ellipse cx="200" cy="200" rx="172" ry="150" fill="{YE}"/><ellipse cx="200" cy="200" rx="160" ry="138" fill="#9a5f10"/><ellipse cx="200" cy="200" rx="154" ry="132" fill="#f3cf74"/><ellipse cx="200" cy="200" rx="140" ry="118" fill="{WI}"/><ellipse cx="200" cy="200" rx="130" ry="108" fill="none" stroke="{YE}" stroke-width="2.5"/>'+T(w[0],198,192,76 if len(w[0])<7 else 58,CR)+T(w[1],198,254,76 if len(w[1])<7 else 68,CR)
ALL=[cry,sleep,laugh,wreck,twice,blink,jump,lost,over,oscar,love,master]
if __name__=='__main__':
    L=sys.argv[1] if len(sys.argv)>1 else 'pt'
    for f in ALL: open(f'react/{f.__name__}.html','w').write(f'<!doctype html><meta charset="utf8"><style>{H.FONTS}body{{margin:0;background:transparent}}svg{{display:block}}</style><svg width="440" height="440" viewBox="-20 -20 440 440">{f(W[L][f.__name__])}</svg>')
