"""The tickets on one grid. Left: ONE drawing. Right: a single column (title, line, stars) with the same left edge, the same width and even gaps. → s3/t/tk-*-own.png, s3/t/stars.json"""
src=open('tools/story_unique.py').read(); exec(src[:src.index('# 1 ·')]); DET=lambda s:''
X0,X1=130,302; CW=X1-X0; BY,BH=95,38     # column and star band
def stub(c,ink,line,mins,top=0,X=316,off=18.5):
    m=(top+150)/2; return f'<rect x="{X}" y="{top}" width="40" height="{150-top}" fill="{c}"/><path d="M{X} {top+11}V140" stroke="{line}" stroke-width="2.100" stroke-dasharray=".1 5.200" stroke-linecap="round"/><g transform="translate({X+off} {m}) rotate(90)" text-anchor="middle" fill="{ink}"><text style="font:800 17px Fr,serif;letter-spacing:0">Admit one</text><text y="11.200" style="font:500 8px Jost;letter-spacing:.08em">{mins} min</text></g>'
def col(x0=X0,x1=X1,r=12.4,y=BY+BH/2): # five stars, even gaps, the same air at both ends
    g=(x1-x0-2*r-22)/4; return [(x0+11+r+i*g,y,r) for i in range(5)]
def strip(c,line,x0=X0,x1=X1,y=BY,h=BH): return f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="{h}" fill="{c}"/><rect x="{x0+3.2}" y="{y+3.2}" width="{x1-x0-6.4}" height="{h-6.4}" fill="none" stroke="{line}" stroke-opacity=".6" stroke-width=".9"/>'
RECT='<rect width="354" height="150"/>'

# The Odyssey: the ship between two borders
v=ONE or 4; K,C,E,SEA,RED='#2a120b','#f0c486','#fbe8c6','#0f4a52','#a8341a'
key=lambda y: ''.join(f'<path d="M{x} {y+4.4}V{y-4.4}H{x+10}V{y+2.4}H{x+4.2}V{y-1}H{x+6.8}" fill="none" stroke="{E}" stroke-width="1.500"/><path d="M{x+10} {y+4.4}H{x+13}" stroke="{E}" stroke-width="1.500"/><path d="M{x+10} {y+2}V{y+4.4}" stroke="{E}" stroke-width="1.500"/>' for x in range(-2,356,13))
sea=lambda y,c,a,ph: f'<path d="M0 {y}'+''.join(f'q6.200-{a} 12.400 0t12.400 0' for _ in range(16))+f'V150H0Z" fill="{c}" transform="translate({-ph} 0)"/>'
ship=f'''<g transform="translate(2 1)"><path d="M8 76c-3-9 3-15 9-13-5 2-5 7-2 12 3 6 8 10 16 11h58c9 0 15-4 20-13l7 3c-4 16-13 26-27 26H31C18 102 11 90 8 76Z" fill="{K}"/><path d="M18 90h84" stroke="{C}" stroke-width="1.400"/><circle cx="103" cy="88" r="4.400" fill="{E}"/><circle cx="104" cy="88" r="1.900" fill="{K}"/><path d="M60 88V21" stroke="{K}" stroke-width="3"/><path d="M27 30Q62 26 93 30" stroke="{K}" stroke-width="3" fill="none"/><path d="M28 31Q60 27 92 31Q98 52 90 77Q60 70 30 77Q22 52 28 31Z" fill="{RED}" stroke="{K}" stroke-width="1.500"/><path d="M90 77L110 82M30 77L16 82" stroke="{K}" stroke-width="1"/></g>'''
art=f'<rect width="354" height="150" fill="{C}"/><rect width="117" height="150" fill="#e9ae68"/><circle cx="60" cy="68" r="46" fill="#f8dba4"/>{ship}<g clip-path="url(#lft)">{sea(103,SEA,7,0)}{sea(112,"#17646c",6,7)}{sea(121,SEA,5,3)}</g>{num(v,62,70,48,E)}<path d="M117 14V136" stroke="{K}" stroke-width="1.600"/><rect width="354" height="14" fill="{SEA}"/><rect y="136" width="354" height="14" fill="{SEA}"/>{key(7)}{key(143)}{T(X0,38,20,"The",K,300)}{tl(X1,37,"from Troy to Ithaca",SEA,"end",8.6)}{T(X0-1,79,51,"Odyssey",K)}'
P=col(y=111); art+=strip(K,E,y=93,h=36)+empt(v,P,E)+stub(SEA,E,E,173)+f'<rect x="316" width="38" height="14" fill="{SEA}"/>'
build('odyssey',v,RECT,art,P,'<clipPath id="lft"><rect width="117" height="137"/></clipPath>',bites())

# Dune: as it was, with more air between the title, the worm and the sun
v=ONE or 3; S0,S1,S2,S3,DK='#fbe3ae','#f0b04c','#cf6f28','#8a3415','#3c1409'; cx,cy=243,68
teeth=''.join(f'<path d="M{cx+62*math.cos(a-.060):.1f} {cy+62*math.sin(a-.060):.1f}L{cx+(38 if k%2 else 45)*math.cos(a):.1f} {cy+(38 if k%2 else 45)*math.sin(a):.1f}L{cx+62*math.cos(a+.060):.1f} {cy+62*math.sin(a+.060):.1f}Z" fill="{S0}"/>' for k in range(40) for a in [k*pi/20])
yd=lambda x: 100+4*math.sin(x/62+2.2)+1.4*math.sin(x/23+4.4)
dune=lambda y,a,ph,c: f'<path d="M0 {y+a*math.sin(ph):.1f}'+''.join(f'L{x} {y+a*math.sin(x/62+ph)+a*.35*math.sin(x/23+ph*2):.1f}' for x in range(0,360,4))+f'V160H0Z" fill="{c}"/>'
wm='M128 98C127 58 160 58 159 98'; worm=f'<path d="{wm}" fill="none" stroke="{DK}" stroke-width="12"/><path d="{wm}" fill="none" stroke="#9c4418" stroke-width="9.800"/><path d="{wm}" fill="none" stroke="{DK}" stroke-width="9.800" stroke-dasharray="1.200 3.600"/>'
rip=''.join(f'<path d="M0 {yd(0)+k}'+''.join(f'L{x} {yd(x)+k:.1f}' for x in range(0,360,4))+f'" fill="none" stroke="{S2}" stroke-opacity=".55" stroke-width=".8"/>' for k in(3.5,40,43.5))
P=[(32+i*33,yd(32+i*33)+21.5,12.8) for i in range(5)]
art=f'<rect width="354" height="150" fill="{S0}"/><circle cx="{cx}" cy="{cy}" r="66" fill="{DK}"/><circle cx="{cx}" cy="{cy}" r="62.500" fill="{S3}"/>{teeth}<circle cx="{cx}" cy="{cy}" r="36.500" fill="{DK}"/><circle cx="{cx}" cy="{cy}" r="33" fill="none" stroke="{S1}" stroke-width=".8"/>{num(v,cx,73,54,S0)}{dune(82,6,.4,S1)}{worm}{dune(91,5,1.3,S2)}{dune(100,4,2.2,DK)}{rip}{T(19,61,46,"Dune",DK)}{T(20,77,17,"Part Three",DK,300,ls="-.02em")}{empt(v,P,S0)}{tl(300,126,"Arrakis",S0,"end",9.5,".16em")}{stub(S3,S0,S0,151,22)}'
build('dune-part-three',v,f'<circle cx="{cx}" cy="{cy}" r="66"/><path d="M0 22H354V150H0Z"/>',art,P,cut=bites(22))

# Backrooms: as it was, everything on the right on one pair of edges
v=ONE or 3.5; Y0,Y1,Y2,Y3,DK='#efd966','#d9bd43','#b6962c','#7e6418','#1f1806'
rooms='';L=[(0,0,112,150),(13,15,86,112),(25,29,62,82),(34,40,44,59)]; cols=[Y1,Y0,Y1,Y0]
for k,(x,y,w,h) in enumerate(L): rooms+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{cols[k]}"/>'
for (a,b,c,d),(e,f,g,h) in zip(L,L[1:]): rooms+=f'<path d="M{a} {b+d}L{e} {f+h}H{e+g}L{a+c} {b+d}Z" fill="{Y2}"/><path d="M{a} {b}L{e} {f}H{e+g}L{a+c} {b}Z" fill="#f6e893"/><path d="M{a} {b}L{e} {f}V{f+h}L{a} {b+d}" fill="{Y1}" fill-opacity=".55"/><path d="M{a} {b}L{e} {f}M{a+c} {b}L{e+g} {f}M{a} {b+d}L{e} {f+h}M{a+c} {b+d}L{e+g} {f+h}" stroke="{Y3}" stroke-width=".9"/><path d="M{a+c*.36:.1f} {b+(f-b)*.28:.1f}L{e+g*.38:.1f} {b+(f-b)*.78:.1f}H{e+g*.62:.1f}L{a+c*.64:.1f} {b+(f-b)*.28:.1f}Z" fill="#fffbe2" stroke="{Y3}" stroke-width=".5"/>'
x,y,w,h=L[-1]; rooms+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{DK}"/>{num(v,56.5,y+42,36,"#fff3b8")}'
rooms+=''.join(f'<circle cx="{x}" cy="{y}" r=".9" fill="{DK}" fill-opacity=".38"/>' for y in range(104,150,6) for x in range(56-int((y-96)*.95),57+int((y-96)*.95),7))+f'<path d="M4 128V52L10 55V121ZM108 128V52L102 55V121ZM17 110V63L21 65V107ZM95 110V63L91 65V107Z" fill="{DK}"/><circle cx="8.500" cy="92" r="1" fill="{Y0}"/><circle cx="103.500" cy="92" r="1" fill="{Y0}"/><rect x="43" y="31.500" width="26" height="7" fill="{DK}"/><text x="56" y="37.300" text-anchor="middle" fill="{Y0}" style="font:600 6.200px Jost;letter-spacing:.12em">EXIT?</text>'
pap=''.join(f'<path d="M{x} 0V150" stroke="{Y2}" stroke-width="3" stroke-opacity=".42"/><path d="M{x+5.5} 0V150" stroke="{Y2}" stroke-width=".8" stroke-opacity=".6"/>' for x in range(117,320,11))+''.join(f'<path d="M{x-2.5} {y}l2.500-3 2.500 3-2.500 3Z" fill="{Y3}" fill-opacity=".55"/>' for x in range(128,312,22) for y in(8.5,141.5))
xa,xb=126,304; P=col(xa,xb,12.6,113)
art=f'<rect width="354" height="150" fill="{Y0}"/>{pap}{rooms}<path d="M113 0V150" stroke="{DK}" stroke-width="1.600"/><rect x="{xa}" y="17" width="{xb-xa}" height="68" fill="{Y0}" stroke="{DK}" stroke-width="1.300"/>{T((xa+xb)/2,57,38,"Backrooms",DK,a="middle")}{tl((xa+xb)/2,74,"the door is behind you, no, the other one",DK,"middle",7.6,".01em")}{strip(DK,Y0,xa,xb,94,38)}{empt(v,P,Y0)}{stub(DK,Y0,Y0,111)}'
build('backrooms',v,RECT,art,P,cut=bites())

# The Invite: the laid table, seen from above
v=ONE or 4.5; CR,RD,TL='#fbf1dc','#b81f2b','#143c4a'
sc=''.join(f'<circle cx="{8+i*15.364:.1f}" cy="{y}" r="7.900"/>' for i in range(23) for y in(8,142))+''.join(f'<circle cx="{x}" cy="{8+i*14.9:.1f}" r="7.900"/>' for i in range(10) for x in(8,346))+'<rect x="7" y="7" width="340" height="136"/>'
hol=''.join(f'<circle cx="{8+i*15.364:.1f}" cy="{y}" r="1.900" fill="{RD}"/>' for i in range(23) for y in(6.8,143.2))+''.join(f'<circle cx="{x}" cy="{8+i*14.9:.1f}" r="1.900" fill="{RD}"/>' for i in range(1,9) for x in(6.8,347.2))
gi=f'<pattern id="gi" width="13" height="13" patternUnits="userSpaceOnUse" x="14" y="14"><rect width="13" height="13" fill="{CR}"/><rect width="6.500" height="13" fill="{RD}" fill-opacity=".52"/><rect width="13" height="6.500" fill="{RD}" fill-opacity=".52"/></pattern>'
px,py=72,75; R=34; tab=f'<rect x="14" y="14" width="118" height="122" fill="url(#gi)"/><circle cx="{px+2}" cy="{py+3}" r="{R}" fill="#5a0d16" fill-opacity=".38"/><circle cx="{px}" cy="{py}" r="{R}" fill="#fffaf0" stroke="{TL}" stroke-width="1.100"/><circle cx="{px}" cy="{py}" r="{R-3.5}" fill="none" stroke="{RD}" stroke-width="1.300"/><circle cx="{px}" cy="{py}" r="{R-9.5}" fill="none" stroke="{TL}" stroke-width=".7"/>'+''.join(f'<circle cx="{px+(R-6.5)*math.cos(k*pi/12):.1f}" cy="{py+(R-6.5)*math.sin(k*pi/12):.1f}" r="1.100" fill="{TL}"/>' for k in range(24))
cut_=lambda x,d: f'<g fill="none" stroke="{d}" stroke-linecap="round"><path d="M{x-3.6} 46v13M{x} 46v13M{x+3.6} 46v13M{x-3.6} 59q0 7 3.600 8t3.600-8" stroke-width="1.700"/><path d="M{x} 67V106" stroke-width="3.200"/></g>'; kn=lambda x,d: f'<path d="M{x} 75V46q6 6 5 19 0 8-2 10Z" fill="{d}"/><path d="M{x+1.5} 106V74" stroke="{d}" stroke-width="3.200" stroke-linecap="round"/>'
P=col(146,X1-4,11.8,110)
art=f'<rect width="354" height="150" fill="{CR}"/>{tab}{cut_(26,TL)}{kn(115.5,TL)}{num(v,px,py+15,44,TL)}<path d="M132 14V136" stroke="{TL}" stroke-width="1"/><rect x="14" y="14" width="294" height="122" fill="none" stroke="{TL}" stroke-width="1"/>{T(146,37.500,20,"The",TL,300)}{tl(X1-4,37,"dinner for four",RD,"end",8.8)}{T(145,80,51,"Invite",TL)}{strip(TL,CR,146,X1-4,92,36)}{empt(v,P,CR)}{stub(RD,CR,CR,107,0,308,15.8)}<path d="M308 0H354V14H308ZM308 136H354V150H308ZM339.500 0H354V150H339.500Z" fill="{CR}"/>{hol}'
build('the-invite',v,sc,art,P,gi,bites(0,308,0,0))

# You Can See Everything: an eye and one line of camera data
v=ONE or 4.5; B0,B1,B2,CR,DK='#12384a','#2d7f9f','#8fd0e4','#fdeedd','#0b1e28'; ex,ey=66,78
iris=''.join(f'<path d="M{ex+20*math.cos(a):.1f} {ey+20*math.sin(a):.1f}L{ex+(36 if k%3 else 31)*math.cos(a+.03):.1f} {ey+(36 if k%3 else 31)*math.sin(a+.03):.1f}" stroke="{B2 if k%2 else B0}" stroke-width="{1.4 if k%3 else 2.2}" stroke-opacity=".9"/>' for k in range(56) for a in [k*pi/28])
ed=f'M8 {ey}Q{ex} {ey-84} 124 {ey}Q{ex} {ey+84} 8 {ey}Z'
lash=''.join(f'<path d="M{x:.1f} {y:.1f}l{dx*10:.1f} {dy*10:.1f}" stroke="{DK}" stroke-width="2.400" stroke-linecap="round"/>' for k in range(11) for t in [.10+k*.08] for x in [8*(1-t)**2+2*ex*t*(1-t)+124*t*t] for y in [ey-2*84*t*(1-t)] for a in [-pi/2+(t-.5)*1.9] for dx,dy in [(math.cos(a),math.sin(a))])
eye=f'{lash}<path d="{ed}" fill="{CR}" stroke="{DK}" stroke-width="3.200"/><circle cx="{ex}" cy="{ey}" r="38.500" fill="{B1}"/>{iris}<circle cx="{ex}" cy="{ey}" r="38.500" fill="none" stroke="{DK}" stroke-width="2.400"/><circle cx="{ex}" cy="{ey}" r="25" fill="{DK}"/>{num(v,ex,ey+13,38,CR)}<path d="M{ex+17} {ey-28}q8 3 10 11" stroke="#fff" stroke-width="4.500" stroke-linecap="round" fill="none"/>'
scan=''.join(f'<path d="M0 {y}H316" stroke="{DK}" stroke-opacity=".12" stroke-width="1.100"/>' for y in range(2,150,4)); xa=138; P=col(xa,X1,12.2,113.5)
art=f'<rect width="354" height="150" fill="{B1}"/>{scan}{eye}<circle cx="{xa+3.2}" cy="24" r="3.200" fill="#e8452f"/>{tl(xa+10,27.200,"REC",CR,z=8.8)}{tl(X1,27.200,"02:55:00",CR,"end",8.8)}<path d="M{xa} 34H{X1}" stroke="{CR}" stroke-opacity=".55" stroke-width=".9"/>{T(xa,53,22,"You Can See",CR,300)}{T(xa-1,84,36.5,"Everything",CR)}{strip(DK,CR,xa,X1)}{empt(v,P,CR)}{stub(B0,CR,CR,175)}'
build('you-can-see-everything',v,'<path d="M24 0H354V150H24Q8 149 5 132Q-3 75 5 18Q8 1 24 0Z"/>',art,P,cut=bites(0,316,0,1))

# Club Kid: the mirror ball sends its rays over everything; one dark sign holds the words and the stars
v=ONE or 4; YE,OR,PK,VI,GR,BK,WH='#ffd21f','#ff6f45','#e0358b','#5f2fb0','#17826f','#140e18','#fff6ea'; cx,cy=64,78; COL=[YE,OR,PK,VI,GR,PK,YE,VI,OR,GR,PK,YE]; n=30
rays=''.join(f'<path d="M{cx} {cy}L{cx+420*math.cos(a):.1f} {cy+420*math.sin(a):.1f}L{cx+420*math.cos(a+2*pi/n):.1f} {cy+420*math.sin(a+2*pi/n):.1f}Z" fill="{COL[k%12]}"/>' for k in range(n) for a in [2*pi*k/n+.05]); rb=random.Random(2); tiles=''; RB=46
for j in range(-5,6):
    y0=cy+j*8.3-3.8; hw=math.sqrt(max(0,RB**2-(abs(j)*8.3)**2)); m=max(3,round(hw/4.9))
    for i in range(m*2): x0=cx-hw*math.cos(pi*i/(m*2)); x1=cx-hw*math.cos(pi*(i+1)/(m*2)); tiles+=f'<rect x="{x0+.5:.1f}" y="{y0:.1f}" width="{max(.6,x1-x0-1):.1f}" height="7.600" fill="{rb.choice(["#f4f0fa","#cfc6e0","#9b8fb8",YE,PK,"#ffffff","#6b5f88",OR,"#b9aed0"])}"/>'
ball=f'<path d="M{cx} {cy-RB}V0" stroke="{BK}" stroke-width="2.400"/><circle cx="{cx}" cy="{cy}" r="{RB+2}" fill="{BK}"/><clipPath id="cb"><circle cx="{cx}" cy="{cy}" r="{RB}"/></clipPath><g clip-path="url(#cb)">{tiles}</g><circle cx="{cx}" cy="{cy}" r="25" fill="{BK}"/>{spark(cx-26,cy-27,8,"#fff")}{spark(cx+30,cy+24,6,"#fff")}{spark(cx+22,cy-34,4.500,"#fff")}'
xa,xb=126,304; P=col(xa+8,xb-8,12.4,112)
art=f'<rect width="354" height="150" fill="{PK}"/>{rays}{ball}{num(v,cx,cy+15,46,WH)}<rect x="{xa}" y="14" width="{xb-xa}" height="122" rx="5" fill="{BK}"/><rect x="{xa+3.5}" y="17.500" width="{xb-xa-7}" height="115" rx="3" fill="none" stroke="{YE}" stroke-width="1"/>{f'<text x="{xa+12}" y="63" fill="{WH}" style="font:300 50px Fr,serif;letter-spacing:-.045em">Club <tspan fill="{YE}" style="font-weight:800">Kid</tspan></text>'}<path d="M{xa+13} 88H{xb-13}" stroke="{PK}" stroke-width="1"/>{tl(xa+14,79,"New York, all night",WH,z=8.8)}{tl(xb-14,79,"kids welcome",PK,"end",8.8)}{empt(v,P,WH)}{stub(YE,BK,BK,122)}'
build('club-kid',v,RECT,art,P,cut=bites())

# Coward: the stage, and a poppy on the helmet
v=ONE or 3.5; CR,GN,RD,OL,DK='#efe5c8','#1f3b38','#a8241c','#6d7350','#14211f'
fold=lambda x0,x1,s: ''.join(f'<path d="M{x0+(x1-x0)*k/6:.1f} 14C{x0+(x1-x0)*k/6:.1f} 66 {(x0 if s<0 else x1)+(x1-x0)*(k/6-(0 if s<0 else 1))*.34:.1f} 66 {(x0 if s<0 else x1)+(x1-x0)*(k/6-(0 if s<0 else 1))*.34:.1f} 90S{x0+(x1-x0)*k/6*.8+(0 if s<0 else (x1-x0)*.2):.1f} 116 {x0+(x1-x0)*k/6*.8+(0 if s<0 else (x1-x0)*.2):.1f} 131" stroke="#6f120e" stroke-width="1.200" fill="none"/>' for k in range(1,6))
cur=f'<path d="M0 12H50C48 62 17 70 16 90 16 106 32 120 34 131H0Z" fill="{RD}"/><path d="M116 12H66C68 62 99 70 100 90 100 106 84 120 82 131H116Z" fill="{RD}"/>{fold(0,46,-1)}{fold(70,116,1)}<path d="M0 0H116V22'+''.join(f'Q{116-9.667*(i+.5):.1f} 33 {116-9.667*(i+1):.1f} 22' for i in range(12))+f'Z" fill="{RD}" stroke="#6f120e" stroke-width="1"/><path d="M0 8H116" stroke="#d9a441" stroke-width="1.800"/><path d="M12 90h8M96 90h8" stroke="#d9a441" stroke-width="3.400"/>'
hel=f'<g transform="translate(-21 3)"><path d="M41 99C38 68 56 54 79 54S120 68 117 99Z" fill="{OL}" stroke="{DK}" stroke-width="1.400"/><path d="M70 55Q72 46 79 46T88 55Q88 60 79 60T70 55Z" fill="#565c3c" stroke="{DK}" stroke-width="1.200"/><path d="M30 101Q34 94 48 94H110Q124 94 128 101Q106 111 79 111T30 101Z" fill="#565c3c" stroke="{DK}" stroke-width="1.400"/><path d="M50 87Q50 69 63 62" stroke="#9aa177" stroke-width="3" fill="none" stroke-linecap="round"/></g>'
pop=rose(90,86,9.5,'#d0301f','#7d1610',5,2,1)+f'<circle cx="90" cy="86" r="2.700" fill="{DK}"/>'
wire_=lambda y: f'<path d="M{X0} {y}H{X1}" stroke="{DK}" stroke-width="1.100"/>'+''.join(f'<path d="M{x-3:.1f} {y-3.2}l6 6.400M{x+3:.1f} {y-3.2}l-6 6.400" stroke="{DK}" stroke-width="1.100"/>' for k in range(8) for x in [X0+6+k*(CW-12)/7])
P=col(y=112); art=f'<rect width="354" height="150" fill="{CR}"/><rect width="116" height="150" fill="{DK}"/><path d="M44 20L18 131H98L72 20Z" fill="#f3d27a" fill-opacity=".22"/>{hel}{pop}{cur}{num(v,57,91,34,CR)}<path d="M0 131H116V150H0Z" fill="#7a5a34"/><path d="M0 137.500H116M0 144H116" stroke="#4f3820" stroke-width=".9"/>'+''.join(f'<path d="M{x-4.5} 134a4.500 4.500 0 0 1 9 0Z" fill="{CR}" stroke="{DK}" stroke-width=".8"/>' for x in range(9,112,14))+f'<path d="M116 0V150" stroke="{DK}" stroke-width="2"/>{wire_(13)}{wire_(141)}{tl(X0,32,"a theatre behind the front",RD,z=9.2)}{T(X0-1,78,54,"Coward",GN)}{strip(GN,CR,y=93,h=38)}{empt(v,P,CR)}{stub(RD,CR,CR,127)}'
build('coward',v,RECT,art,P,cut=bites())

# La Bola Negra: the black ball goes down in the lake like a sun, gold falls around it; the stars float in the water
v=ONE or 5; PI_,PA,BK,GO,WA='#f2a19c','#f9cfc2','#15100d','#c98a2b','#5a1a24'; cx,cy=70,70; rb=random.Random(4)
halo=''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff3ea" stroke-opacity="{o}" stroke-width="{w}"/>' for r,o,w in((57,.9,1.6),(63,.65,1.2),(70,.45,1),(78,.28,.9)))
rain=''.join(f'<path d="M{x:.1f} 0V{l:.1f}" stroke="{GO}" stroke-width="1.100" stroke-dasharray="1 2.600" stroke-linecap="round"/><path d="M{x:.1f} {l:.1f}l1.800 3-1.800 3-1.800-3Z" fill="{GO}"/>' for k in range(13) for x in [8+k*10.4] for l in [12+abs(x-cx)*.32+rb.uniform(0,9)])
wl=lambda y,a,ph,c: f'<path d="M0 {y+a*math.sin(ph):.1f}'+''.join(f'L{x} {y+a*math.sin(x/11+ph):.1f}' for x in range(0,360,3))+f'V160H0Z" fill="{c}"/>'
ref=''.join(f'<path d="M{cx-w/2:.1f} {y}q{w/8:.1f}-2.200 {w/4:.1f} 0t{w/4:.1f} 0 {w/4:.1f} 0 {w/4:.1f} 0" stroke="{PI_}" stroke-opacity="{o}" stroke-width="1.700" fill="none" stroke-linecap="round"/>' for y,w,o in((97,92,.9),(104,74,.75),(112,84,.6),(120,58,.5),(129,66,.38),(138,40,.3)))
P=[(150+i*33.5,118,13) for i in range(5)]
art=f'<rect width="354" height="150" fill="{PI_}"/>{halo}{rain}<circle cx="{cx}" cy="{cy}" r="50" fill="{BK}"/><path d="M{cx-37} {cy-13}A40 40 0 0 1 {cx-9} {cy-38}" stroke="#fff3ea" stroke-width="4.500" fill="none" stroke-linecap="round"/>{num(v,cx,cy+17,68,PI_)}{wl(91,1.5,.5,WA)}{wl(99,1.7,2,BK)}{ref}{T(138,36,24,"La Bola",BK,300)}{tl(X1,35.500,"Spain, 1932 to 2017",BK,"end",8.6)}{T(137,77,47,"Negra",BK)}{empt(v,P,"#fff3ea")}{stub(WA,PA,PA,159)}'
build('la-bola-negra',v,RECT,art,P,cut=bites())
json.dump(ST,open('s3/t/stars.json','w'))
