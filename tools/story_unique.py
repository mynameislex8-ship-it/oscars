"""A ticket drawn for one movie only: its own shape, its own picture, its own place for the score. → s3/t/tk-*-own.png and where the gold stars lie → s3/t/stars.json"""
import sys,math,json,random,os; ONE=float(os.environ.get('V') or 0); sys.path.insert(0,'tools')
import home as H
from story_page import SP
W,HH=354,150; ST={}; TAG=f'{ONE:g}' if ONE else ''
pi=math.pi
def num(v,x,y,s,c,ls='-.04em',fam="'Instrument Serif'",wt=400):
    if v<1: return f'<text x="{x}" y="{y+s*.03:.1f}" text-anchor="middle" fill="{c}" style="font:{wt} {s*1.02:.0f}px {fam}">½</text>'
    n=str(int(v)) if v>=1 else ''; return f'<text x="{x}" y="{y}" text-anchor="middle" fill="{c}" style="font:{wt} {s}px {fam};letter-spacing:{ls}">{n}'+(f'<tspan style="font-size:{s*.5:.0f}px" dy="{-s*.28:.0f}">½</tspan>' if v%1 else '')+'</text>'
def empt(v,P,c): return ''.join(f'<polygon points="{SP(x,y,r*.92)}" fill="none" stroke="{c}" stroke-opacity=".7" stroke-width="1.1" stroke-linejoin="round"/>' for i,(x,y,r) in enumerate(P) if i+1>v)
T=lambda x,y,s,t,c,w=800,a='start',ls='-.045em': f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}" style="font:{w} {s}px Fr,serif;letter-spacing:{ls}">{t}</text>'
def rough(P,amp,seed,step=3.2):
    "an edge that broke or was torn"
    r=random.Random(seed); o=[]
    for (ax,ay),(bx,by) in zip(P,P[1:]+P[:1]):
        n=max(1,int(math.hypot(bx-ax,by-ay)/step))
        for i in range(n): t=i/n; o.append((ax+(bx-ax)*t+r.gauss(0,amp),ay+(by-ay)*t+r.gauss(0,amp)))
    return 'M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in o)+'Z'
def stub(c,ink,line,mins,top=0,X=316,orn=''):
    "the part the usher tears off"
    m=(top+150)/2; return f'<rect x="{X}" y="{top}" width="40" height="{150-top}" fill="{c}"/>{orn}<path d="M{X} {top+11}V140" stroke="{line}" stroke-width="2.100" stroke-dasharray=".1 5.200" stroke-linecap="round"/><g transform="translate({X+(16 if mins else 7.5)} {m}) rotate(90)" text-anchor="middle" fill="{ink}"><text y="0" style="font:800 {20 if mins else 18.5}px Fr,serif;letter-spacing:-.01em">Admit one</text>'+(f'<text y="10.800" style="font:500 9.200px Jost;letter-spacing:.06em">{mins} min</text>' if mins else '')+'</g>'
def bites(top=0,X=316,L=1,R=1): # round bites at both ends, and the two notches where it is torn
    o=''.join(f'<circle cx="{x}" cy="{y}" r="2.900"/>' for x in ([0] if L else [])+([354] if R else []) for y in range(top+6,150,9)); return o+f'<circle cx="{X}" cy="{top}" r="6.500"/><circle cx="{X}" cy="150" r="6.500"/>'
tl=lambda x,y,t,c,a='start',z=8.8,ls='.05em': f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}" style="font:500 {z}px Jost,sans-serif;letter-spacing:{ls}">{t}</text>'
def band(x,y,w,h,c,o=.75): # the frame inside the dark band, with a small jewel at each end
    return f'<rect x="{x+3}" y="{y+3}" width="{w-6}" height="{h-6}" fill="none" stroke="{c}" stroke-opacity="{o}" stroke-width=".9"/>'+''.join(f'<path d="M{q-3} {y+h/2}l3-4 3 4-3 4Z" fill="{c}" fill-opacity="{o}"/>' for q in(x+3,x+w-3))
def rose(x,y,R,c,d,n=9,layers=4,seed=1): # a flower with frilled petals, cut in layers
    q=random.Random(seed); o=''
    for l in range(layers):
        rr=R*(1-l*.235); p=[]
        for k in range(n*6): a=2*pi*k/(n*6)+l*.5; f=rr*(1+.13*math.sin(k*pi/3*1.0+l)+q.uniform(-.05,.05)); p.append(f'{x+f*math.cos(a):.1f} {y+f*math.sin(a):.1f}')
        o+=f'<path d="M{"L".join(p)}Z" fill="{c if l%2==0 else d}" stroke="{d}" stroke-width=".7"/>'
    return o
spark=lambda x,y,z,c: f'<path d="M{x} {y-z}Q{x+z*.14:.1f} {y-z*.14:.1f} {x+z} {y}Q{x+z*.14:.1f} {y+z*.14:.1f} {x} {y+z}Q{x-z*.14:.1f} {y+z*.14:.1f} {x-z} {y}Q{x-z*.14:.1f} {y-z*.14:.1f} {x} {y-z}Z" fill="{c}"/>'
def DET(s):
    if s=='odyssey':
        K,E,SEA,RED='#2a120b','#fbe8c6','#0f4a52','#a8341a'
        return tl(160,37,'from Troy to Ithaca',SEA)+f'<path d="M263 34Q276 14 299 22Q314 33 308 70L299 67Q304 46 295 36Q284 28 268 38Z" fill="{RED}" stroke="{K}" stroke-width="1"/>'+''.join(f'<path d="M{281+15*math.cos(a):.1f} {50+15*math.sin(a):.1f}L{281+27*math.cos(a):.1f} {49+27*math.sin(a):.1f}" stroke="{K}" stroke-width=".8"/>' for k in range(9) for a in [-2.2+k*.29])+f'<path d="M265 42Q281 27 295 41Q302 56 297 81L285 83L284 66L277 62L275 81L266 79L268 63L261 57Q260 48 265 42Z" fill="{K}"/><path d="M268 52L281 55Q279 60 270 57Z" fill="{E}"/><path d="M270 44Q282 34 292 46" stroke="{E}" stroke-width="1" fill="none"/>'+band(126,88,174,37,E)+''.join(f'<path d="M{x} {y}q3-3 5 0q2-3 5 0" stroke="{K}" stroke-width="1.200" fill="none"/>' for x,y in((108,36),(100,28),(8,40)))+''.join(f'<circle cx="{x}" cy="{y}" r="1.300" fill="{E}"/>' for x,y in((20,97),(28,99)) )
    if s=='dune-part-three':
        DK,S0,S2='#3c1409','#fbe3ae','#cf6f28'
        worm='M126 96C124 46 171 46 170 96'
        return f'<path d="{worm}" fill="none" stroke="{DK}" stroke-width="15"/><path d="{worm}" fill="none" stroke="#9c4418" stroke-width="12.500"/><path d="{worm}" fill="none" stroke="{DK}" stroke-width="12.500" stroke-dasharray="1.300 4.200"/><path d="M116 92q9-7 18 0t20 0 24 2v6H116Z" fill="{S2}"/>'+f'<circle cx="122" cy="36" r="5.500" fill="none" stroke="{DK}" stroke-width="1.200"/><path d="M119 33a5.500 5.500 0 0 0 0 7" stroke="{DK}" fill="none"/><circle cx="136" cy="31" r="2.800" fill="{DK}"/>'+''.join(f'<path d="M{150+k*3} {29+k*4.200:.1f}H{178-k*2.600:.1f}" stroke="{S2}" stroke-width=".9"/>' for k in range(5))+''.join(f'<path d="M{x} {y}c-1-5 0-8 2-9a2 2 0 1 1 2 0c2 2 4 5 6 9Z" fill="{DK}"/>' for x,y in((282,77.500),(293,78.500)))+''.join(f'<circle cx="{205+k*23}" cy="{124+(k%2)*9}" r="1.300" fill="{S2}"/>' for k in range(5))+f'<path d="M206 141q24-8 48 0t48 0" stroke="{S2}" stroke-width="1" fill="none"/>'+tl(300,126,'Arrakis',S0,'end',9.5,'.16em')
    if s=='backrooms':
        DK,Y0,Y3='#1f1806','#efd966','#7e6418'
        d=''.join(f'<circle cx="{x}" cy="{y}" r=".9" fill="{DK}" fill-opacity=".38"/>' for y in range(104,150,6) for x in range(56-int((y-96)*.95),57+int((y-96)*.95),7))
        d+=f'<path d="M4 128V52L10 55V121Z" fill="{DK}"/><path d="M108 128V52L102 55V121Z" fill="{DK}"/><path d="M17 110V63L21 65V107ZM95 110V63L91 65V107Z" fill="{DK}"/><circle cx="8.500" cy="92" r="1" fill="{Y0}"/><circle cx="103.500" cy="92" r="1" fill="{Y0}"/>'
        d+=f'<rect x="43" y="31.500" width="26" height="7" fill="{DK}"/><text x="56" y="37.300" text-anchor="middle" fill="{Y0}" style="font:600 6.200px Jost;letter-spacing:.12em">EXIT?</text>'
        mz='M126 12h20v-6h14v6h22v-6h10v6h26v-6h16v6h24v-6h12v6h32'; mb='M126 141h20v-6h14v6h22v-6h10v6h26v-6h16v6h24v-6h12v6h32'
        return d+f'<path d="{mz}" stroke="{DK}" stroke-width="1.500" fill="none"/><path d="{mb}" stroke="{DK}" stroke-width="1.500" fill="none"/>'+tl(212,70.500,'the door is behind you, no, the other one',DK,'middle',7.6,'.01em')+band(119,88,187,41,Y0)+f'<ellipse cx="292" cy="30" rx="11" ry="8" fill="{Y3}" fill-opacity=".20"/><ellipse cx="290" cy="31" rx="7" ry="5" fill="{Y3}" fill-opacity=".16"/>'
    if s=='the-invite':
        CR,RD,TL='#fbf1dc','#b81f2b','#143c4a'
        return tl(70,43,'dinner for four',RD)+f'<path d="M150 38Q148 62 160 63T170 38Z" fill="{CR}" stroke="{TL}" stroke-width="1.300"/><path d="M150 48Q150 62 160 62T170 48Z" fill="{RD}"/><path d="M160 63V83M152 84.500H168" stroke="{TL}" stroke-width="1.600" stroke-linecap="round"/><path d="M153 51q1 6 4 8" stroke="{CR}" stroke-width="1.300" fill="none"/><rect x="177" y="54" width="7.500" height="27" fill="{CR}" stroke="{TL}" stroke-width="1.200"/><path d="M180.700 54v-4" stroke="{TL}"/><path d="M180.700 50q-4-4 0-11q4 7 0 11Z" fill="#e9a928" stroke="{RD}" stroke-width=".8"/><path d="M173 82.500H189L186 86.500H176Z" fill="{TL}"/>'+''.join(f'<path d="M{x} {y+3.5}c-5-4-4-7-2-7 1 0 2 1 2 2 0-1 1-2 2-2 2 0 3 3-2 7Z" fill="{RD}"/>' for x,y in((27,27),(289,27),(289,123)))+f'<path d="M16 128L23 134V128Z" fill="#08222c"/>'+''.join(f'<circle cx="{200+k*9.5:.1f}" cy="124.500" r="1.200" fill="{TL}"/>' for k in range(9))+f'<path d="M{206} 118q9-8 18 0t18 0 18 0 18 0" stroke="{RD}" stroke-width="1" fill="none"/>'
    if s=='you-can-see-everything':
        CR,DK,RD='#fdeedd','#0b1e28','#e0412f'; d=''
        for k in range(15): a=-pi+.42+k*(pi-.84)/14; x,y=78+66*math.cos(a),75+50*math.sin(a); d+=f'<path d="M{x:.1f} {y:.1f}l{9*math.cos(a)*1.1:.1f} {10*math.sin(a)-1:.1f}" stroke="{DK}" stroke-width="2.300" stroke-linecap="round"/>'
        for x,y,sx,sy in((156,15,1,1),(306,15,-1,1)): d+=f'<path d="M{x} {y+9}V{y}H{x+9*sx}" stroke="{CR}" stroke-width="1.700" fill="none"/>'
        for q in((14,76,26,70),(18,80,28,84),(142,74,131,69),(139,80,129,84),(20,72,29,77)): d+=f'<path d="M{q[0]} {q[1]}Q{(q[0]+q[2])/2} {q[1]-3} {q[2]} {q[3]}" stroke="{RD}" stroke-width=".9" fill="none"/>'
        return d+f'<circle cx="281" cy="33" r="3.200" fill="{RD}"/>'+tl(287,36.300,'REC',CR,z=8.6)+tl(163,24.500,'02:55:00',CR,z=8.2)+f'<rect x="283" y="42" width="16" height="7.500" fill="none" stroke="{CR}" stroke-width="1"/><rect x="284.500" y="43.500" width="6" height="4.500" fill="{CR}"/><rect x="299.500" y="44" width="1.600" height="3.500" fill="{CR}"/>'+band(152,98,156,33,CR,.6)
    if s=='club-kid':
        YE,OR,PK,VI,GR,BK,WH='#ffd21f','#ff6f45','#e0358b','#5f2fb0','#17826f','#140e18','#fff6ea'; q=random.Random(7); d=''
        for x,y in((12,20),(134,14),(138,128),(20,134),(124,140),(8,76),(313,14)): d+=spark(x,y,q.uniform(6,10),WH)
        for k in range(34):
            x,y=q.choice([(q.uniform(132,310),q.uniform(3,17)),(q.uniform(132,312),q.uniform(133,147)),(q.uniform(2,24),q.uniform(3,147))]); a=q.uniform(0,180); c=q.choice([WH,BK,YE,PK,GR]); d+=f'<rect x="{x:.1f}" y="{y:.1f}" width="{q.uniform(3,6):.1f}" height="2.200" fill="{c}" transform="rotate({a:.0f} {x:.1f} {y:.1f})"/>'
        d+=f'<path d="M238 32L235 22 243 28 249 18 255 28 264 21 261 32Z" fill="none" stroke="{PK}" stroke-width="2.200" stroke-linejoin="round" stroke-linecap="round"/><path d="M237 34.500L263 33.500M239 30l21 1" stroke="{PK}" stroke-width="1.500" stroke-linecap="round"/><path d="M230 71q14-5 25-1t24-2" stroke="{PK}" stroke-width="2.200" fill="none" stroke-linecap="round"/>'+tl(156,77.500,'New York, all night',WH,z=8.2)+f'<path d="M286 66l3-9 3 9-8-5.500h10Z" fill="none" stroke="{YE}" stroke-width="1.300" stroke-linejoin="round"/>'
        for k in range(38): h_=2+5.5*abs(math.sin(k*.9)*math.cos(k*.37)); d+=f'<rect x="{146.5+k*4.2:.1f}" y="{131-h_:.1f}" width="2.800" height="{h_:.1f}" fill="{[YE,OR,PK,VI,GR][k//2%5]}"/>'
        for x,y,z in((50,50,7),(104,44,5),(108,104,6.5)): d+=spark(x,y,z,'#ffffff')
        return d
    if s=='coward':
        CR,GN,RD,OL,DK='#efe5c8','#1f3b38','#a8241c','#6d7350','#14211f'; d=''
        for y in(7,143): d+=f'<path d="M156 {y}H308" stroke="{DK}" stroke-width="1.100"/><path d="M156 {y+1.5}'+''.join(f'q4-3 8 0t8 0' for _ in range(9))+f'" stroke="{DK}" stroke-width=".8" fill="none"/>'+''.join(f'<path d="M{x-3} {y-3.5}l6 7M{x+3} {y-3.5}l-6 7" stroke="{DK}" stroke-width="1.100"/>' for x in range(168,306,22))
        d+=''.join(f'<path d="M{x-4.5} 137a4.500 4.500 0 0 1 9 0Z" fill="{CR}" stroke="{DK}" stroke-width=".8"/>' for x in range(30,134,14))+''.join(f'<path d="M{x} 92v10l-3 7h6l-3-7" fill="#d9a441" stroke="#d9a441" stroke-width="2"/>' for x in(28,130))
        for x,y,R,t in((287,39,10.5,1),(301,53,8,2)): d+=f'<path d="M{x} {y+6}Q{x-3} {y+22} {295-t} 79" stroke="{OL}" stroke-width="1.700" fill="none"/>'+rose(x,y,R,'#c9301f','#7d1610',5,2,t)+f'<circle cx="{x}" cy="{y}" r="{R*.27:.1f}" fill="{DK}"/>'
        return d+f'<path d="M291 70q-8-5-12 0 6 4 12 0" fill="{OL}"/>'+tl(157,27,'a theatre behind the front',RD,z=9)+band(156,91,151,38,CR,.6)+''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="#d9a441"/>' for x in(14,144) for y in(16,128))
    if s=='la-bola-negra':
        PI_,BK,GO,CR,RD='#f2a19c','#15100d','#a4600f','#fdeede','#b3202a'
        d=f'<path d="M258 62Q254 78 246 88" stroke="#2f4a33" stroke-width="2.200" fill="none"/><path d="M254 74q10-7 15 0-8 5-15 0M250 80q-8-6-11 1 6 4 11-1" fill="#2f4a33"/>'+rose(257,50,14.5,RD,'#7d0f18',11,5,4)
        for k,t in enumerate(('1932','1937','2017')): d+=tl(307,54+k*12,t,BK,'end',10.5,'.02em')
        d+=''.join(f'<path d="M{x} {y}q5-3.500 10 0t10 0" stroke="{BK}" stroke-width="1" fill="none"/>' for x,y in((52,144),(74,147),(152,143),(178,146),(206,143),(234,146),(262,143),(286,146)))+band(148,93,161,39,PI_,.7)
        q=random.Random(3); return d+''.join(f'<circle cx="{q.uniform(30,122):.1f}" cy="{q.uniform(36,116):.1f}" r="{q.uniform(.5,1.1):.1f}" fill="{PI_}" fill-opacity=".7"/>' for _ in range(26))
    return ''
def build(s,v,shape,art,stars,extra='',cut=''):
    art+=DET(s)
    ST[s]=[[x,y,r] for x,y,r in stars]
    svg=f'''<svg width="{W}" height="{HH}" viewBox="0 0 {W} {HH}" style="display:block"><defs><mask id="sh"><g fill="#fff">{shape}</g><g fill="#000">{cut}</g></mask>{extra}<filter id="fib" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".09 .5" numOctaves="4" seed="7"/><feColorMatrix values="0 0 0 0 .25 0 0 0 0 .14 0 0 0 0 .05 .9 0 0 0 -.42"/></filter><filter id="wo" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="3" seed="3"/><feColorMatrix values="0 0 0 0 .97 0 0 0 0 .91 0 0 0 0 .80 0 2.6 0 0 -1.60"/></filter></defs><g mask="url(#sh)">{art}<rect width="{W}" height="{HH}" filter="url(#fib)" opacity=".30"/><rect width="{W}" height="{HH}" filter="url(#wo)" opacity=".30"/></g></svg>'''
    open(f'story/tk-{s}-own{TAG}.html','w').write(f'<!DOCTYPE html><meta charset="utf-8"><style>{H.FONTS}*{{margin:0}}body{{background:transparent;width:{W}px;height:{HH}px;overflow:hidden}}</style>{svg}')

# 1 · The Odyssey: a piece of a Greek vase; the score is painted on the sail
v=ONE or 4; K,C,E,SEA,RED='#2a120b','#f0c486','#fbe8c6','#0f4a52','#a8341a'
key=lambda y,f=1: ''.join(f'<path d="M{x} {y+5.5*f}V{y-5.5*f}H{x+12}V{y+3*f}H{x+5}V{y-1.5*f}H{x+8}M{x+12} {y-5.5*f}" fill="none" stroke="{E}" stroke-width="1.7"/><path d="M{x} {y+5.5*f}H{x-3}" stroke="{E}" stroke-width="1.7"/>' for x in range(2,356,15))
surf=''.join(f'<path d="M{x} 130.500c5 0 8-3 8-6 0-2.500-2-3.800-4-3.600s-2.800 2.400-1.300 3.600M{x} 130.500h17" fill="none" stroke="{SEA}" stroke-width="2.400"/>' for x in range(-6,120,17))
oars=''.join(f'<path d="M{36+i*8} 101l-6 13" stroke="{K}" stroke-width="1.7"/><path d="M{30.6+i*8} 112.500l-2.600 5.500" stroke="{K}" stroke-width="3.200"/>' for i in range(8))
ship=f'''{oars}<path d="M10 78c-3-9 3-15 9-13-5 2-5 7-2 12 3 6 8 10 16 11h58c9 0 15-4 20-13l7 3c-4 16-13 26-27 26H33C20 104 13 92 10 78Z" fill="{K}"/><path d="M20 92h84" stroke="{C}" stroke-width="1.4"/><circle cx="105" cy="90" r="4.6" fill="{E}"/><circle cx="106" cy="90" r="2" fill="{K}"/><path d="M62 90V22" stroke="{K}" stroke-width="3"/><path d="M27 30Q62 24 97 30" stroke="{K}" stroke-width="3" fill="none"/><path d="M29 31Q62 26 95 31Q101 53 92 78Q62 70 32 78Q23 53 29 31Z" fill="{RED}" stroke="{K}" stroke-width="1.6"/><path d="M92 78L112 84M32 78L18 84M62 22L110 82M62 22L14 74" stroke="{K}" stroke-width="1"/>'''
P=[(146+i*33,106,13.8) for i in range(5)]
art=f'<rect width="316" height="150" fill="{C}"/>{stub(SEA,E,E,173)}<rect width="354" height="15" y="0" fill="{SEA}"/><rect y="135" width="354" height="15" fill="{SEA}"/>{key(7.5)}{key(142.5)}<path d="M0 17.500H316M0 132.500H316" stroke="{SEA}" stroke-width="1.300"/>{surf}{ship}{num(v,61,70,50,E)}{T(128,39,21,"The",K,300)}{T(126,74,42,"Odyssey",K)}<path d="M126 88H300V125H126Z" fill="{K}"/>{empt(v,P,E)}'
build('odyssey',v,'<rect width="354" height="150"/>',art,P,cut=bites())

# 2 · Dune: the sun is the mouth of the worm and stands out of the paper; the stars lie along the dune
v=ONE or 3; S0,S1,S2,S3,DK='#fbe3ae','#f0b04c','#cf6f28','#8a3415','#3c1409'
cx,cy=243,68; teeth=''.join(f'<path d="M{cx+62*math.cos(a-.060):.1f} {cy+62*math.sin(a-.060):.1f}L{cx+(38 if k%2 else 45)*math.cos(a):.1f} {cy+(38 if k%2 else 45)*math.sin(a):.1f}L{cx+62*math.cos(a+.060):.1f} {cy+62*math.sin(a+.060):.1f}Z" fill="{S0}"/>' for k in range(40) for a in [k*pi/20])
dune=lambda y,a,ph,c: f'<path d="M0 {y+a*math.sin(ph):.1f}'+''.join(f'L{x} {y+a*math.sin(x/62+ph)+a*.35*math.sin(x/23+ph*2):.1f}' for x in range(0,360,4))+f'V160H0Z" fill="{c}"/>'
yd=lambda x: 103+5*math.sin(x/62+2.2)+1.75*math.sin(x/23+4.4)
P=[(27+i*35,yd(27+i*35)+21,14) for i in range(5)]
rip=''.join(f'<path d="M0 {yd(0)+k}'+''.join(f'L{x} {yd(x)+k:.1f}' for x in range(0,360,4))+f'" fill="none" stroke="{S2}" stroke-opacity=".55" stroke-width=".8"/>' for k in(3.5,39,42.5))
art=f'<rect width="354" height="150" fill="{S0}"/><circle cx="{cx}" cy="{cy}" r="66" fill="{DK}"/><circle cx="{cx}" cy="{cy}" r="62.500" fill="{S3}"/>{teeth}<circle cx="{cx}" cy="{cy}" r="36.500" fill="{DK}"/><circle cx="{cx}" cy="{cy}" r="33" fill="none" stroke="{S1}" stroke-width=".8"/>{num(v,cx-1,72,52,S0)}'+dune(84,7,.4,S1)+dune(94,6,1.3,S2)+dune(103,5,2.2,DK)+rip+stub(S3,S0,S0,151,22)+T(20,61,46,'Dune',DK)+T(21,78,18,'Part Three',DK,300,ls='-.02em')+empt(v,P,S0)
build('dune-part-three',v,f'<circle cx="{cx}" cy="{cy}" r="66"/><path d="M0 22H354V150H0Z"/>',art,P,cut=bites(22))

# 3 · Backrooms: a corridor that does not end; the score waits at the far side
v=ONE or 3.5; Y0,Y1,Y2,Y3,DK='#efd966','#d9bd43','#b6962c','#7e6418','#1f1806'
rooms='';L=[(0,0,112,150),(13,15,86,112),(25,29,62,82),(34,40,44,59)]; cols=[Y1,Y0,Y1,Y0]
for k,(x,y,w,h) in enumerate(L): rooms+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{cols[k]}"/>'
for (a,b,c,d),(e,f,g,h) in zip(L,L[1:]): rooms+=f'<path d="M{a} {b+d}L{e} {f+h}H{e+g}L{a+c} {b+d}Z" fill="{Y2}"/><path d="M{a} {b}L{e} {f}H{e+g}L{a+c} {b}Z" fill="#f6e893"/><path d="M{a} {b}L{e} {f}V{f+h}L{a} {b+d}" fill="{Y1}" fill-opacity=".55"/><path d="M{a} {b}L{e} {f}M{a+c} {b}L{e+g} {f}M{a} {b+d}L{e} {f+h}M{a+c} {b+d}L{e+g} {f+h}" stroke="{Y3}" stroke-width=".9"/><path d="M{a+c*.36:.1f} {b+(f-b)*.28:.1f}L{e+g*.38:.1f} {b+(f-b)*.78:.1f}H{e+g*.62:.1f}L{a+c*.64:.1f} {b+(f-b)*.28:.1f}Z" fill="#fffbe2" stroke="{Y3}" stroke-width=".5"/>'
x,y,w,h=L[-1]; rooms+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{DK}"/>{num(v,56,y+43,36,"#fff3b8")}'
pap=''.join(f'<path d="M{x} -4V154" stroke="{Y2}" stroke-width="3" stroke-opacity=".42"/><path d="M{x+5.5} -4V154" stroke="{Y2}" stroke-width=".8" stroke-opacity=".6"/>' for x in range(116,320,11))+''.join(f'<path d="M{x-2.5} {y}l2.500-3 2.500 3-2.500 3Z" fill="{Y3}" fill-opacity=".5"/>' for x in range(122,320,22) for y in range(9,150,18))
P=[(139+i*33,108,13.6) for i in range(5)]
mz=f'<path d="M113 0V150" stroke="{DK}" stroke-width="1.600"/>'
art=f'<rect width="316" height="150" fill="{Y0}"/>{pap}{rooms}{mz}{stub(DK,Y0,Y0,111)}<rect x="121" y="20" width="183" height="56" fill="{Y0}"/><rect x="121" y="20" width="183" height="56" fill="none" stroke="{DK}" stroke-width="1.2"/>{T(212,55,36,"Backrooms",DK,a="middle")}<rect x="119" y="88" width="187" height="41" fill="{DK}"/>{empt(v,P,Y0)}'
build('backrooms',v,'<rect width="354" height="150"/>',art,P,cut=bites())

# 4 · The Invite: a card for dinner with a lace edge; the score is served on the plate
v=ONE or 4.5; CR,RD,TL='#fbf1dc','#b81f2b','#143c4a'
sc=''.join(f'<circle cx="{x:.1f}" cy="{y}" r="7.600"/>' for x in [8+i*15 for i in range(23)] for y in(8,142))+''.join(f'<circle cx="{x}" cy="{y:.1f}" r="7.600"/>' for y in [8+i*14.9 for i in range(10)] for x in(8,338))+'<rect x="7" y="7" width="332" height="136"/>'
hol=''.join(f'<circle cx="{x:.1f}" cy="{y}" r="2.100" fill="{RD}"/>' for x in [8+i*15 for i in range(23)] for y in(7,143))+''.join(f'<circle cx="{x}" cy="{y:.1f}" r="2.100" fill="{RD}"/>' for y in [22.9+i*14.9 for i in range(8)] for x in(7,339))
ging=f'<pattern id="gi" width="9" height="9" patternUnits="userSpaceOnUse"><rect width="9" height="9" fill="{CR}"/><rect width="4.500" height="9" fill="{RD}" fill-opacity=".5"/><rect width="9" height="4.500" fill="{RD}" fill-opacity=".5"/></pattern>'
px,py=243,74; plate=f'<circle cx="{px+1.5}" cy="{py+2.5}" r="38.500" fill="#5a0d16" fill-opacity=".32"/><circle cx="{px}" cy="{py}" r="38.500" fill="#fffaf0" stroke="{TL}" stroke-width="1"/><circle cx="{px}" cy="{py}" r="36.500" fill="none" stroke="{RD}" stroke-width="1.400"/><circle cx="{px}" cy="{py}" r="28" fill="none" stroke="{TL}" stroke-width=".7"/>'+''.join(f'<circle cx="{px+32.300*math.cos(k*pi/12):.1f}" cy="{py+32.300*math.sin(k*pi/12):.1f}" r="1.300" fill="{TL}"/>' for k in range(24))
fork=f'<g fill="none" stroke="{TL}" stroke-linecap="round"><path d="M192 42v15M196 42v15M200 42v15M192 57q0 8 4 9t4-9" stroke-width="1.700"/><path d="M196 66V108" stroke-width="3"/><path d="M288 108V72" stroke-width="3"/></g><path d="M286.500 73V42q6 6 5 20 0 8-2 11Z" fill="{TL}"/>'
P=[(39+i*32,112,13.2) for i in range(5)]
rib=f'<path d="M16 96H190L181 112L190 128H16Z" fill="{TL}"/><path d="M20 99.500H183M20 124.500H183" stroke="{CR}" stroke-opacity=".55" stroke-width=".8"/>'
art=f'<rect width="354" height="150" fill="{CR}"/><rect x="15" y="15" width="286" height="120" fill="url(#gi)"/><rect x="21" y="21" width="274" height="108" fill="{CR}"/><rect x="21" y="21" width="274" height="108" fill="none" stroke="{TL}" stroke-width=".8"/>{fork}{plate}{num(v,px-1,py+17,50,TL)}{T(32,44,22,"The",TL,300)}{T(30,85,48,"Invite",TL)}{rib}{empt(v,P,CR)}{stub(RD,CR,CR,0,0,305)}<rect x="331" width="23" height="150" fill="{CR}"/><rect x="305" width="49" height="14.500" fill="{CR}"/><rect x="305" y="135.500" width="49" height="14.500" fill="{CR}"/>{hol}'
build('the-invite',v,sc,art,P,ging,cut=bites(0,305,0,0))

# 5 · You Can See Everything: the ticket looks back; the score sits in the pupil
v=ONE or 4.5; B0,B1,B2,CR,DK='#12384a','#2d7f9f','#8fd0e4','#fdeedd','#0b1e28'
ex,ey=78,75; iris=''.join(f'<path d="M{ex+24*math.cos(a):.1f} {ey+24*math.sin(a):.1f}L{ex+(43 if k%3 else 37)*math.cos(a+.03):.1f} {ey+(43 if k%3 else 37)*math.sin(a+.03):.1f}" stroke="{B2 if k%2 else B0}" stroke-width="{1.5 if k%3 else 2.4}" stroke-opacity=".9"/>' for k in range(64) for a in [k*pi/32])
lash=''.join(f'<path d="M{ex+72*math.cos(a):.1f} {ey+2+62*math.sin(a):.1f}L{ex+(84+4*(k%2))*math.cos(a):.1f} {ey+2+(75+4*(k%2))*math.sin(a):.1f}" stroke="{DK}" stroke-width="2.6" stroke-linecap="round"/>' for k in range(13) for a in [-pi+.34+k*(pi-.68)/12])
eye=f'<path d="M2 {ey}Q{ex} -28 154 {ey}Q{ex} 178 2 {ey}Z" fill="{CR}" stroke="{DK}" stroke-width="3.500"/><clipPath id="ec"><path d="M2 {ey}Q{ex} -28 154 {ey}Q{ex} 178 2 {ey}Z"/></clipPath><g clip-path="url(#ec)"><circle cx="{ex}" cy="{ey}" r="46" fill="{B1}"/>{iris}<circle cx="{ex}" cy="{ey}" r="46" fill="none" stroke="{DK}" stroke-width="2.600"/><circle cx="{ex}" cy="{ey}" r="29" fill="{DK}"/></g>{num(v,ex-1,ey+15,44,CR)}<path d="M{ex+20} {ey-34}q9 3 11 12" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none"/>'
scan=''.join(f'<path d="M0 {y}H316" stroke="{DK}" stroke-opacity=".11" stroke-width="1.100"/>' for y in range(2,150,4))
mini=''.join(f'<g transform="translate({x} {y})"><path d="M-9 0Q0-9 9 0Q0 9-9 0Z" fill="none" stroke="{B2}" stroke-opacity=".38" stroke-width="1"/><circle r="2.600" fill="{B2}" fill-opacity=".38"/></g>' for j,y in enumerate(range(12,150,21)) for x in range(150+(j%2)*13,330,26) if y<26 or y>134)
P=[(171+i*29.5,114,12.6) for i in range(5)]
art=f'<rect width="316" height="150" fill="{B1}"/>{mini}{scan}{T(163,47,25,"You Can See",CR,300)}{T(162,81,33,"Everything",CR)}<rect x="152" y="98" width="156" height="33" rx="3" fill="{DK}"/>{eye}{empt(v,P,CR)}{stub(B0,CR,CR,175)}'
build('you-can-see-everything',v,'<path d="M24 0H354V150H24Q8 149 5 132Q-3 75 5 18Q8 1 24 0Z"/>',art,P,cut=bites(0,316,0,1))
# 6 · Club Kid: the rays of the poster come out of the mirror ball, and the score is in it
v=4; YE,OR,PK,VI,GR,BK,WH='#ffd21f','#ff6f45','#e0358b','#5f2fb0','#17826f','#140e18','#fff6ea'
cx,cy=78,75; COL=[YE,OR,PK,VI,GR,PK,YE,VI,OR,GR,PK,YE]; n=30
rays=''.join(f'<path d="M{cx} {cy}L{cx+420*math.cos(a):.1f} {cy+420*math.sin(a):.1f}L{cx+420*math.cos(a+2*pi/n):.1f} {cy+420*math.sin(a+2*pi/n):.1f}Z" fill="{COL[k%12]}"/>' for k in range(n) for a in [2*pi*k/n+.05])
rb=random.Random(2); tiles=''
for j in range(-5,6):
    y0,y1=cy+j*9.2-4.2,cy+j*9.2+4.2; hw=math.sqrt(max(0,52**2-(abs(j)*9.2)**2)); m=max(3,round(hw/5.2))
    for i in range(m*2):
        x0=cx-hw*math.cos(pi*i/(m*2)); x1=cx-hw*math.cos(pi*(i+1)/(m*2)); tiles+=f'<rect x="{x0+.5:.1f}" y="{y0:.1f}" width="{max(.6,x1-x0-1):.1f}" height="8.400" fill="{rb.choice(["#f4f0fa","#cfc6e0","#9b8fb8",YE,PK,"#ffffff","#6b5f88",OR,"#b9aed0"])}"/>'
ball=f'<circle cx="{cx}" cy="{cy}" r="54" fill="{BK}"/><clipPath id="cb"><circle cx="{cx}" cy="{cy}" r="51.500"/></clipPath><g clip-path="url(#cb)">{tiles}</g><path d="M{cx} 21V0" stroke="{BK}" stroke-width="2.500"/><circle cx="{cx}" cy="{cy}" r="28" fill="{BK}"/>'
P=[(165+i*31.5,111,13.2) for i in range(5)]
art=f'<rect width="354" height="150" fill="{PK}"/>{rays}{ball}{num(v,cx-1,cy+17,52,WH)}<path d="M146 20H304V82H140Z" fill="{BK}"/>{T(155,65,40,"Club",WH,300)}{T(226,65,40,"Kid",YE)}<rect x="143" y="91" width="164" height="40" fill="{BK}"/>{empt(v,P,WH)}{stub(YE,BK,BK,122)}'
build('club-kid',v,'<rect width="354" height="150"/>',art,P,cut=bites())

# 7 · Coward: the curtain opens on a helmet; the score is painted on it
v=3.5; CR,GN,RD,OL,DK='#efe5c8','#1f3b38','#a8241c','#6d7350','#14211f'
fold=lambda x0,x1,s: ''.join(f'<path d="M{x0+(x1-x0)*k/6:.1f} 14C{x0+(x1-x0)*k/6:.1f} 70 {(x0 if s<0 else x1)+(x1-x0)*(k/6-(0 if s<0 else 1))*.34:.1f} 70 {(x0 if s<0 else x1)+(x1-x0)*(k/6-(0 if s<0 else 1))*.34:.1f} 92S{x0+(x1-x0)*k/6*.8+(0 if s<0 else (x1-x0)*.2):.1f} 120 {x0+(x1-x0)*k/6*.8+(0 if s<0 else (x1-x0)*.2):.1f} 136" stroke="#6f120e" stroke-width="1.300" fill="none"/>' for k in range(1,6))
cur=f'<path d="M12 14H66C64 66 30 72 29 92 29 110 48 124 50 136H12Z" fill="{RD}"/><path d="M146 14H92C94 66 128 72 129 92 129 110 110 124 108 136H146Z" fill="{RD}"/>{fold(12,62,-1)}{fold(96,146,1)}<path d="M12 14H146V24'+''.join(f'Q{146-9.57*(i+.5):.1f} 36 {146-9.57*(i+1):.1f} 24' for i in range(14))+f'Z" fill="{RD}" stroke="#6f120e" stroke-width="1"/><path d="M26 92h7M125 92h7" stroke="{CR}" stroke-width="3.500"/>'
hel=f'<path d="M41 99C38 68 56 54 79 54S120 68 117 99Z" fill="{OL}" stroke="{DK}" stroke-width="1.400"/><path d="M70 55Q72 45 79 45T88 55Q88 60 79 60T70 55Z" fill="#565c3c" stroke="{DK}" stroke-width="1.200"/><path d="M26 101Q30 93 46 93H112Q128 93 132 101Q108 112 79 112T26 101Z" fill="#565c3c" stroke="{DK}" stroke-width="1.400"/><path d="M32 99Q79 90 126 99" stroke="#8d946c" stroke-width="1.600" fill="none"/><path d="M49 88Q49 69 63 62" stroke="#9aa177" stroke-width="3.200" fill="none" stroke-linecap="round"/><path d="M49 108Q56 130 79 131T109 108" stroke="#7a5a34" stroke-width="2.600" fill="none"/>'
P=[(172+i*29.5,110,12.6) for i in range(5)]
art=f'<rect width="354" height="150" fill="{CR}"/><rect x="9" y="11" width="140" height="128" fill="{DK}"/><path d="M62 14L36 139H122L96 14Z" fill="#f3d27a" fill-opacity=".22"/>{hel}{cur}{num(v,80,90,36,CR)}<rect x="9" y="11" width="140" height="128" fill="none" stroke="{GN}" stroke-width="2"/><path d="M9 132H149V139H9Z" fill="#7a5a34"/>{T(156,70,42,"Coward",GN)}<path d="M157 80H306" stroke="{RD}" stroke-width="2.200"/><path d="M157 83.500H306" stroke="{RD}" stroke-width=".8"/><rect x="156" y="91" width="151" height="38" fill="{GN}"/>{empt(v,P,CR)}{stub(RD,CR,CR,127)}'
build('coward',v,'<rect width="354" height="150"/>',art,P,cut=bites())

# 8 · La Bola Negra: one black ball among the white ones, and gold that falls
v=5; PI_,BK,GO,CR,DP='#f2a19c','#15100d','#a4600f','#fdeede','#c9605f'
cx,cy=76,78; rb=random.Random(9); rain=''
for k in range(40):
    x=rb.uniform(128,314); y=rb.uniform(-12,8); l=rb.uniform(8,20) if x<242 else rb.uniform(14,34); dx=(x-225)*.05; rain+=f'<path d="M{x:.1f} {y:.1f}l{dx:.1f} {l:.1f}" stroke="{GO}" stroke-width="1.500" stroke-dasharray="{rb.uniform(1,4):.1f} {rb.uniform(2,4):.1f}" stroke-linecap="round"/><circle cx="{x+dx:.1f}" cy="{y+l+2:.1f}" r="1.700" fill="{GO}"/>'
wh=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{CR}" stroke="{BK}" stroke-width="1.300"/><path d="M{x-r*.45:.1f} {y-r*.35:.1f}a{r*.6:.1f} {r*.6:.1f} 0 0 1 {r*.5:.1f} -{r*.32:.1f}" stroke="{PI_}" stroke-width="1.600" fill="none" stroke-linecap="round"/>' for x,y,r in((16,133,10.5),(38,138,10),(122,133,10.5),(140,139,9),(101,140,9.5),(13,20,8),(135,24,7.5)))
P=[(168+i*31,112,13.2) for i in range(5)]
art=f'<rect width="354" height="150" fill="{PI_}"/>{rain}{wh}<circle cx="{cx+2}" cy="{cy+3}" r="55" fill="{DP}" fill-opacity=".7"/><circle cx="{cx}" cy="{cy}" r="55" fill="{BK}"/><path d="M{cx-41} {cy-14}A44 44 0 0 1 {cx-10} {cy-42}" stroke="{CR}" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M{cx+30} {cy+34}A46 46 0 0 1 {cx+4} {cy+46}" stroke="{PI_}" stroke-opacity=".55" stroke-width="2.500" fill="none" stroke-linecap="round"/>{num(v,cx,cy+25,78,PI_)}{T(149,44,26,"La Bola",BK,300)}{T(147,80,40,"Negra",BK)}<rect x="148" y="93" width="161" height="39" fill="{BK}"/>{empt(v,P,CR)}{stub(BK,PI_,PI_,159)}'
build('la-bola-negra',v,'<rect width="354" height="150"/>',art,P,cut=bites())
json.dump(ST,open('s3/t/stars.json','w'))
