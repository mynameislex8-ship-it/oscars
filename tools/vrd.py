"""Round paper stickers, in the spirit of the second picture (plain words, faded matte paper, cut by hand): vrd/{name}.html"""
import sys,math,random,base64
sys.path.insert(0,'tools'); import vst; from vst import X,J,R,star,pol,ff
BK='#262223'; WH='#f3efe6'
FX=vst.FX+ff('B7','archivo',700)+ff('B5','archivo',500)+ff('Rock','rock-salt',400)+ff('Mrk','permanent-marker',400)+ff('Slab','alfa-slab-one',400)
disc=lambda c,r=190: f'<circle cx="200" cy="200" r="{r}" fill="{c}"/>'
W=lambda s,z,c=BK,y=None,f='B7',rot=0: f'<g transform="rotate({rot} 200 200)">'+''.join(X(t,200,(y or 200+z*.36)+(i-(len(s)-1)/2)*z*1.02,z,c,f) for i,t in enumerate(s))+'</g>'
def arc(s,r,z,c,top=True,f='B7',sp=2,k=[0]):
    k[0]+=1; d=f'M{200-r},200 A{r},{r} 0 0 1 {200+r},200' if top else f'M{200-r},200 A{r},{r} 0 0 0 {200+r},200'; return f'<path id="a{k[0]}" d="{d}" fill="none"/><text font-family="{f}" font-size="{z}" fill="{c}" letter-spacing="{sp}" text-anchor="middle"><textPath href="#a{k[0]}" startOffset="50%">{s}</textPath></text>'
def multa(): return disc('#ef6a3c')+X('MULTA DE',200,104,42,BK,'B7')+X('R$ 5',200,160,60,BK,'B7')+X('se você',200,208,40,BK,'B5')+X('não chorou',200,250,40,BK,'B5')+X('NESTA FITA',200,300,42,BK,'B5')
def smile(): return disc('#f4b944')+arc('SEEN',138,54,BK,f='B5',sp=6)+arc('TWICE',176,54,BK,False,'B5',5)+f'<circle cx="200" cy="200" r="88" fill="none" stroke="{BK}" stroke-width="5"/><ellipse cx="172" cy="178" rx="8" ry="13" fill="{BK}"/><ellipse cx="228" cy="178" rx="8" ry="13" fill="{BK}"/><path d="M146,212 Q200,278 254,212 M138,206 q8,0 12,10 M262,206 q-8,0 -12,10" fill="none" stroke="{BK}" stroke-width="5" stroke-linecap="round"/>'
def aviso():
    dr=''.join(f'<path d="M{x},248 v{l} a{w/2},{w/2} 0 0 0 {w},0 v-{l} Z" fill="{BK}"/>' for x,l,w in((66,24,13),(112,46,15),(160,18,12),(204,38,14),(252,52,15),(306,26,13)))
    return R(20,20,360,360,BK,4)+J('WARNING',58,342,86,60,'#f2c53d','B7')+R(38,104,324,258,'#f2c53d',14)+X('THIS FILM IS',200,152,36,BK,'B7')+J('BRUTAL',58,342,250,100,BK,'Slab')+dr
def cult(): return f'<clipPath id="c"><circle cx="200" cy="200" r="190"/></clipPath>'+disc(BK)+f'<g clip-path="url(#c)">{R(0,106,400,188,"#ee6a2e")}</g>'+X('INSTANT',200,190,62,BK,'B7')+X('CLASSIC',200,256,62,BK,'B7')
def trash():
    rn=random.Random(8); P=[]; n=17
    for i in range(n):
        a=i*360/n; L=rn.uniform(128,172); w=5.2; P+=[('L',pol(200,200,92+rn.uniform(-6,8),a-360/n/2)),('S',a,L,w)]
    d=''
    for i in range(n):
        a=i*360/n; L=rn.uniform(124,170); b0=pol(200,200,96,a-9.5); t0=pol(200,200,L,a-2.6); t1=pol(200,200,L,a+2.6); b1=pol(200,200,96,a+9.5); q=pol(200,200,106,a-3); q2=pol(200,200,106,a+3); m=pol(200,200,L+13,a); nx=pol(200,200,88,a+360/n/2); d+=('M%.1f,%.1f '%b0 if i==0 else 'L%.1f,%.1f '%b0)+'Q%.1f,%.1f %.1f,%.1f '%(*q,*t0)+'Q%.1f,%.1f %.1f,%.1f '%(*m,*t1)+'Q%.1f,%.1f %.1f,%.1f '%(*q2,*b1)
    return disc(BK)+f'<path d="{d}Z" fill="#8fd069" transform="translate(0 2)"/><circle cx="330" cy="292" r="8" fill="#8fd069"/><circle cx="82" cy="300" r="6" fill="#8fd069"/>'+X('TRASH',200,219,47,BK,'Arc')
def cel(): return disc('#d8262b')+disc('#f1dc37',170)+f'<g transform="rotate(14 200 200)"><rect x="142" y="82" width="116" height="236" rx="16" fill="{BK}"/><rect x="153" y="108" width="94" height="172" fill="#f1dc37"/><circle cx="200" cy="299" r="9" fill="#f1dc37"/><path d="M178,95 H222" stroke="#f1dc37" stroke-width="5" stroke-linecap="round"/></g><path d="M80,80 L320,320" stroke="#d8262b" stroke-width="23"/>'
def fraco(): return disc(BK)+disc('#ef6a32',164)+X('TOO',200,190,84,BK,'B7')+X('LONG',200,270,84,BK,'B7')
def queer(): return f'<clipPath id="g"><circle cx="200" cy="200" r="190"/></clipPath><g clip-path="url(#g)">'+''.join(R(0,10+i*76,400,77,c) for i,c in enumerate(('#2f6fc4','#8ec963','#f2dd6a','#f08a35','#e0418f')))+'</g>'+f'<g transform="rotate(4 200 200)"><rect x="62" y="148" width="276" height="106" fill="none" stroke="{BK}" stroke-width="7"/>'+J('QUEER',82,318,233,88,BK,'Arc')+f'<path d="M78,213 H322" stroke="#f2dd6a" stroke-width="4"/></g>'
def ruim(): return disc(BK)+f'<circle cx="200" cy="200" r="172" fill="none" stroke="{WH}" stroke-width="3.5" stroke-dasharray="210 5 300 4"/>'+f'<g transform="rotate(-5 200 200)">'+X('SO',200,190,74,WH,'Rock')+X('BAD',200,290,82,WH,'Rock')+'</g>'
def doc():
    L=''.join(f'<path d="M78,{y:.1f} Q200,{y-64*(1-abs(y-214)/70):.1f} 322,{y:.1f}" fill="none" stroke="#3b332b" stroke-width="{1.6}" opacity=".75"/>' for y in [176+i*6 for i in range(5)]); ir=''.join('<path d="M%.1f,%.1f L%.1f,%.1f" stroke="#3b332b" stroke-width="2.6"/>'%(*pol(200,220,22,a),*pol(200,220,47,a)) for a in range(0,360,9))
    return disc('#d6ccb2')+arc('DOCUMENTARY',132,42,'#3b332b',sp=3,f='Cour')+f'<path d="M62,222 Q200,110 338,222 Q200,330 62,222 Z" fill="#efe6cf" stroke="#3b332b" stroke-width="5"/><circle cx="200" cy="220" r="52" fill="none" stroke="#3b332b" stroke-width="5"/>{ir}<circle cx="200" cy="220" r="23" fill="#3b332b"/><circle cx="208" cy="211" r="7" fill="#efe6cf"/><path d="M56,196 Q200,76 344,196" fill="none" stroke="#3b332b" stroke-width="4"/>'+''.join('<path d="M%.1f,%.1f l%.1f,%.1f" stroke="#3b332b" stroke-width="4" stroke-linecap="round"/>'%(200+x,222-56*(1-(x/138)**2)-10+56*.0,x*.10,-20) for x in ())
def pipoca(): return disc('#f5e04a')+W(['PIPOCA','MANTEIGA','& LÁGRIMAS'],48,f='B5',rot=-4)
def rom(): return disc(BK)+'<path d="M200,330 C90,258 84,170 138,146 C172,132 194,154 200,178 C206,154 228,132 262,146 C316,170 310,258 200,330 Z" fill="#e5397c"/>'+'<clipPath id="hh"><path d="M200,330 C90,258 84,170 138,146 C172,132 194,154 200,178 C206,154 228,132 262,146 C316,170 310,258 200,330 Z"/></clipPath><g clip-path="url(#hh)">'+''.join(f'<circle cx="{90+i*9+(j%2)*4.5}" cy="{140+j*8}" r="{max(0,(j-6)*.24):.2f}" fill="{BK}"/>' for i in range(26) for j in range(25))+'</g>'+arc('ROMANCE',128,58,WH,sp=3,f='Abr')
def twist():
    d='M'+' L'.join('%.1f,%.1f'%pol(200,200,2+a*.0335,a) for a in range(0,5650,9)); return disc(WH)+f'<path d="{d}" fill="none" stroke="{BK}" stroke-width="6.2"/>'+f'<g transform="rotate(-8 200 200)">{R(66,148,268,104,BK)}'+J('TWIST',92,308,228,80,WH,'OswB')+'</g>'
def dez(): return disc('#1d2f55')+f'<circle cx="200" cy="200" r="138" fill="#cfe0e2"/>'+arc('FILM OF THE YEAR',151,36,WH,sp=4)+arc('2026',176,36,WH,False,sp=6)+''.join('<path d="M200,200 L%.1f,%.1f" stroke="#1d2f55" stroke-width="1.6" opacity=".55"/>'%pol(200,200,138,a) for a in range(0,360,15))+X('10',200,262,170,'#cf2730','Ult')
P=lambda c,s,z,rot=0: (lambda: disc(c)+W(s,z,rot=rot))
N=dict(sad=P('#8d86b8',['SAD'],84,-3),holy=P('#9bd9b0',['HOLY','SHIT'],74,2),smile=smile,tender=P('#f3df55',['TENDER'],64,4),aviso=aviso,cult=cult,trash=trash,hot=P('#e9589f',['HOT'],92,-22),bleak=P('#a9a79c',['BLEAK'],66,3),long=fraco,queer=queer,bad=ruim,doc=doc,camp=P('#f59ac0',['CAMP'],76,-6),rom=rom,scary=P('#a5d56b',['SCARY'],70,3),twist=twist,boring=P('#e8dfc6',['BORING'],62,-2),dez=dez,slow=P('#8fc3dd',['SLOW'],78,-4))
if __name__=='__main__':
    for k,f in N.items(): open(f'vrd/{k}.html','w').write(f'<!doctype html><meta charset="utf8"><style>{FX}body{{margin:0;background:transparent}}svg{{display:block}}</style><svg width="440" height="440" viewBox="-20 -20 440 440">{f()}</svg>')
