"""A ticket drawn for one movie only: its own shape, its own picture, its own place for the score. → s3/t/tk-*-own.png and where the gold stars lie → s3/t/stars.json"""
import sys,math,json,random,os; ONE=float(os.environ.get('V') or 0); sys.path.insert(0,'tools')
import home as H
from story_page import SP
W,HH=354,150; ST={}; TAG=f'{ONE:g}' if ONE else ''
pi=math.pi
def num(v,x,y,s,c,ls='-.04em',fam="'Instrument Serif'",wt=400):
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
def build(s,v,shape,art,stars,extra='',cut=''):
    ST[s]=[[x,y,r] for x,y,r in stars]
    svg=f'''<svg width="{W}" height="{HH}" viewBox="0 0 {W} {HH}" style="display:block"><defs><mask id="sh"><g fill="#fff">{shape}</g><g fill="#000">{cut}</g></mask>{extra}<filter id="fib" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".09 .5" numOctaves="4" seed="7"/><feColorMatrix values="0 0 0 0 .25 0 0 0 0 .14 0 0 0 0 .05 .9 0 0 0 -.42"/></filter><filter id="wo" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="3" seed="3"/><feColorMatrix values="0 0 0 0 .97 0 0 0 0 .91 0 0 0 0 .80 0 2.6 0 0 -1.60"/></filter></defs><g mask="url(#sh)">{art}<rect width="{W}" height="{HH}" filter="url(#fib)" opacity=".30"/><rect width="{W}" height="{HH}" filter="url(#wo)" opacity=".30"/></g></svg>'''
    open(f'story/tk-{s}-own{TAG}.html','w').write(f'<!DOCTYPE html><meta charset="utf-8"><style>{H.FONTS}*{{margin:0}}body{{background:transparent;width:{W}px;height:{HH}px;overflow:hidden}}</style>{svg}')

# 1 · The Odyssey: a piece of a Greek vase; the score is painted on the sail
v=ONE or 4; K,C,E='#1c0f0a','#d0672c','#f6e2bb'
key=lambda y,f=1: ''.join(f'<path d="M{x} {y+5.5*f}V{y-5.5*f}H{x+12}V{y+3*f}H{x+5}V{y-1.5*f}H{x+8}M{x+12} {y-5.5*f}" fill="none" stroke="{E}" stroke-width="1.7"/><path d="M{x} {y+5.5*f}H{x-3}" stroke="{E}" stroke-width="1.7"/>' for x in range(2,356,15))
surf=''.join(f'<path d="M{x} 130.500c5 0 8-3 8-6 0-2.500-2-3.800-4-3.600s-2.800 2.400-1.300 3.600M{x} 130.500h17" fill="none" stroke="{K}" stroke-width="2.2"/>' for x in range(-6,120,17))
oars=''.join(f'<path d="M{36+i*8} 101l-6 13" stroke="{K}" stroke-width="1.7"/><path d="M{30.6+i*8} 112.500l-2.600 5.500" stroke="{K}" stroke-width="3.200"/>' for i in range(8))
ship=f'''{oars}<path d="M10 78c-3-9 3-15 9-13-5 2-5 7-2 12 3 6 8 10 16 11h58c9 0 15-4 20-13l7 3c-4 16-13 26-27 26H33C20 104 13 92 10 78Z" fill="{K}"/><path d="M20 92h84" stroke="{C}" stroke-width="1.4"/><circle cx="105" cy="90" r="4.6" fill="{E}"/><circle cx="106" cy="90" r="2" fill="{K}"/><path d="M62 90V22" stroke="{K}" stroke-width="3"/><path d="M27 30Q62 24 97 30" stroke="{K}" stroke-width="3" fill="none"/><path d="M29 31Q62 26 95 31Q101 53 92 78Q62 70 32 78Q23 53 29 31Z" fill="{E}" stroke="{K}" stroke-width="1.6"/><path d="M92 78L112 84M32 78L18 84M62 22L110 82M62 22L14 74" stroke="{K}" stroke-width="1"/>'''
P=[(146+i*33,106,13.8) for i in range(5)]
art=f'<rect width="316" height="150" fill="{C}"/>{stub(K,E,E,173)}<rect width="354" height="15" y="0" fill="{K}"/><rect y="135" width="354" height="15" fill="{K}"/>{key(7.5)}{key(142.5)}<path d="M0 17.500H316M0 132.500H316" stroke="{K}" stroke-width="1.300"/>{surf}{ship}{num(v,61,70,50,K)}{T(128,39,21,"The",K,300)}{T(126,74,42,"Odyssey",K)}<path d="M126 88H300V125H126Z" fill="{K}"/>{empt(v,P,E)}'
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
art=f'<rect width="316" height="150" fill="{Y0}"/>{pap}{rooms}{mz}{stub(DK,Y0,Y0,111)}<rect x="121" y="20" width="183" height="56" fill="{Y0}"/><rect x="121" y="20" width="183" height="56" fill="none" stroke="{DK}" stroke-width="1.2"/>{T(212,59,36,"Backrooms",DK,a="middle")}<rect x="119" y="88" width="187" height="41" fill="{DK}"/>{empt(v,P,Y0)}'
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
json.dump(ST,open('s3/t/stars.json','w'))
