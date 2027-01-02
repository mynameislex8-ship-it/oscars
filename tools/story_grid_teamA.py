exec(open('tools/story_grid_head.py').read())
# team A
# Artificial: the ticket is the window everybody knows; the machine answers with the score, the stars stand in the line where you type
v=ONE or 3.5; PL,P2,P3,OR,O2,PK,CR,IN,TE,WA='#4b2340','#351730','#6d3153','#f28a4a','#f7b267','#d9626a','#fbead0','#23101c','#3aa6a0','#8c4463'; q=random.Random(6)
win_='M12 2H342Q352 2 352 12V138Q352 148 342 148H12Q2 148 2 138V12Q2 2 12 2Z'
hil=lambda y,a,f,c: f'<path d="M0 {y}'+''.join(f'L{x} {y-a*abs(math.sin(x*f+y))-a*.4*math.sin(x*f*2.3+1):.1f}' for x in range(0,360,4))+f'V150H0Z" fill="{c}"/>'
fir=lambda x,y,k,c: f'<path d="M{x} {y-34*k:.1f}l{6*k:.1f} {13*k:.1f}h{-3*k:.1f}l{6*k:.1f} {11*k:.1f}h{-3.400*k:.1f}l{6*k:.1f} {12*k:.1f}H{x-11.6*k:.1f}l{6*k:.1f} {-12*k:.1f}h{-3.400*k:.1f}l{6*k:.1f} {-11*k:.1f}h{-3*k:.1f}Z" fill="{c}"/>'
brg=f'<g stroke="{CR}" fill="none"><path d="M138 90V43M141.500 90V43M230 90V43M233.500 90V43" stroke-width="2.300"/><path d="M137 51H143M137 61H143M137 71H143M229 51H235M229 61H235M229 71H235" stroke-width="2"/><path d="M110 74Q128 62 139.500 44 184 104 231.500 44 246 66 268 78" stroke-width="1.300"/><path d="M104 81H300" stroke-width="2.600"/>'+''.join(f'<path d="M{x} 81V{44+36*(1-((x-185.500)/46)**2):.1f}" stroke-width=".7"/>' for x in range(147,228,7))+'</g>'
sky=f'<rect width="354" height="150" fill="{PK}"/><path d="M0 17H354V40Q240 52 120 40T0 46Z" fill="{WA}"/><path d="M0 17H354V26Q230 36 120 27T0 31Z" fill="{P3}"/><circle cx="62" cy="84" r="40" fill="{O2}"/><path d="M0 84H354V150H0Z" fill="{OR}"/>'+''.join(f'<path d="M{x} {y}h{w}" stroke="{O2}" stroke-width="1.700" stroke-linecap="round"/>' for x,y,w in((20,92,30),(44,98,44),(14,105,22),(64,106,26)))
ans=f'<path d="M28 31H103Q114 31 114 42V89Q114 100 103 100H46L24 115 29 100H28Q17 100 17 89V42Q17 31 28 31Z" fill="{IN}" fill-opacity=".28" transform="translate(2 3)"/><path d="M28 31H103Q114 31 114 42V89Q114 100 103 100H46L24 115 29 100H28Q17 100 17 89V42Q17 31 28 31Z" fill="{CR}"/>'
dot=f'<rect x="50" y="110" width="48" height="23" rx="11.500" fill="{CR}"/><circle cx="64" cy="121.500" r="3.300" fill="{P3}"/><circle cx="74" cy="121.500" r="3.300" fill="{P3}" fill-opacity=".62"/><circle cx="84" cy="121.500" r="3.300" fill="{P3}" fill-opacity=".34"/>'
P=[(142+i*29.7,113,10.8) for i in range(5)]
art=f'{sky}<path d="M0 138Q30 124 66 134T128 138Q190 128 236 139T316 133V150H0Z" fill="{PL}"/>'+''.join(fir(x,y,k,P2) for x,y,k in((8,150,1.0),(112,152,1.15),(104,154,.8)))+f'{ans}{num(v,66,83,52,IN)}{dot}<rect x="122" y="25" width="186" height="62" rx="9" fill="{PL}"/>{T(131,79,40.500,"Artificial",CR)}{tl(133,40,"How can I help you",O2,z=9.400,ls=".03em")}<rect x="225" y="31.500" width="2.200" height="10.500" fill="{CR}"/><rect x="122" y="94" width="186" height="38" rx="19" fill="{IN}"/><rect x="122" y="94" width="186" height="38" rx="19" fill="none" stroke="{OR}" stroke-width="1.300"/>{empt(v,P,CR)}<circle cx="293.500" cy="113" r="10" fill="{OR}"/><path d="M293.500 118.500V107.500M288.700 112L293.500 107.200 298.300 112" stroke="{IN}" stroke-width="2.300" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M0 0H354V17H0Z" fill="{IN}"/><circle cx="15" cy="9" r="3.400" fill="{PK}"/><circle cx="26" cy="9" r="3.400" fill="{O2}"/><circle cx="37" cy="9" r="3.400" fill="{TE}"/><path d="M50 17V8Q50 4.500 54 4.500H112Q116 4.500 116 8V17Z" fill="{PL}"/><path d="M58 11H92" stroke="{CR}" stroke-opacity=".7" stroke-width="2" stroke-linecap="round"/><path d="M104 8.500l5 5M109 8.500l-5 5" stroke="{CR}" stroke-opacity=".7" stroke-width="1.300" stroke-linecap="round"/><path d="M316 17H354V150H316Z" fill="{PL}"/><path d="M316 22V144" stroke="{CR}" stroke-width="2.100" stroke-dasharray=".1 5.200" stroke-linecap="round"/>{stub(CR,141,318,350,80)}'
build('artificial',v,f'<path d="{win_}"/>',art,P)

# All of a Sudden: the tram of the suburbs comes out of the dusk; the score is its line, the stars lie on its rails
v=ONE or 4; NG,N2,N3,PK,CR,DK,AM,TE,LI='#3b4485','#5862ad','#8a90d4','#f5c6d8','#fdf1e6','#161a3a','#ffb545','#1f8f86','#dfe4f5'; q=random.Random(8)
hou=''.join(f'<path d="M{x} 95V{y}H{x+w}V95Z" fill="{N2}"/>' for x,y,w in((112,58,20),(132,48,16),(150,62,26),(178,52,18),(198,60,24),(224,46,15),(241,56,26),(269,50,18),(289,60,28)))+''.join(f'<rect x="{x}" y="{y}" width="2.600" height="3.800" fill="{AM}" fill-opacity="{o}"/>' for x,y,o in((289,66,.9),(296,66,.5),(305,73,.9),(273,57,.8),(281,57,.5)))
tr=f'<path d="M20 148L24 30Q26 14 42 11Q63 7 84 11Q100 14 102 30L106 148Z" fill="{LI}"/><path d="M63 8Q74 8 84 11Q100 14 102 30L106 148H63Z" fill="#c3cae8"/><path d="M29 62Q63 56 97 62L98.500 103Q63 108 27.500 103Z" fill="{DK}"/><path d="M34 66Q48 63 58 62.500L44 104Q36 104 32 103Z" fill="#46509a"/><path d="M63 60V105" stroke="{LI}" stroke-width="2"/><path d="M22 112Q63 118 104 112L105 128Q63 134 21 128Z" fill="{TE}"/><circle cx="36" cy="121" r="6.200" fill="{CR}"/><circle cx="90" cy="121" r="6.200" fill="#fff6d8"/><circle cx="90" cy="121" r="9" fill="none" stroke="#fff6d8" stroke-opacity=".6" stroke-width="1.500"/><path d="M26 141H100" stroke="{DK}" stroke-width="6"/><rect x="31" y="17" width="64" height="36" rx="5" fill="{DK}"/>'
P=[(145+i*34,114,12.1) for i in range(5)]
art=f'<rect width="354" height="150" fill="{NG}"/><path d="M0 0H354V40Q230 54 120 40T0 50Z" fill="{N3}"/><path d="M0 0H354V20Q240 34 130 20T0 28Z" fill="{PK}"/>{hou}<path d="M0 95H354V150H0Z" fill="{DK}"/><path d="M100 99H354M100 131H354" stroke="{N3}" stroke-width="2.400"/>'+''.join(f'<path d="M{x} 133l-5 8h9l4-8Z" fill="#2a3168"/>' for x in range(118,360,15))+f'<path d="M96 117L316 97V131L96 125Z" fill="#fff6d8" fill-opacity=".13"/><path d="M0 6Q170 12 354 4" stroke="{DK}" stroke-width="1.300" fill="none"/><path d="M50 10L63 -1 76 10" stroke="{DK}" stroke-width="2" fill="none"/>{tr}{num(v,63,48,35,AM)}<rect x="122" y="28" width="186" height="60" fill="{NG}"/><path d="M122 28H308V88H122Z" fill="none" stroke="{PK}" stroke-width="1.300"/>{T(131,48,19,"All of a",PK,300)}{tl(300,46,"Paris to Kyoto",CR,"end",8.800)}{T(130,82,39,"Sudden",CR)}{empt(v,P,CR)}<path d="M316 0H354V150H316Z" fill="{PK}"/><path d="M316 8V142" stroke="{DK}" stroke-width="2.100" stroke-dasharray=".1 5.200" stroke-linecap="round"/>{stub(DK,197,318,350)}'
build('all-of-a-sudden',v,RECT,art,P,cut=bites(0,316,1,1))

# Tender Loving Care: the ticket is a plaster; the score is on its soft pad
v=ONE or 4; CO,C2,C3,PA,P2,NV='#f2827a','#dd5a56','#f8a396','#fdeedd','#f0d8c2','#122a52'
pill='M58 3H296A55 72 0 0 1 351 75A55 72 0 0 1 296 147H58A55 72 0 0 1 3 75A55 72 0 0 1 58 3Z'
hol=''.join(f'<circle cx="{x}" cy="{y}" r="1.750"/>' for r_,y in enumerate(range(11,145,8)) for x in [8+k*9+(4.5 if r_%2 else 0) for k in range(39)] if not(20<x<122 and 10<y<140) and not(121<x<313 and 18<y<136) and not(314<x<345 and 28<y<122))
wv=''.join(f'<path d="M26 {y}H116" />' for y in range(22,134,4))+''.join(f'<path d="M{x} 18V132"/>' for x in range(30,116,4))
P=[(147+i*33,113.5,11.9) for i in range(5)]
art=f'<rect width="354" height="150" fill="{CO}"/><path d="M0 0H354V34Q180 14 0 40Z" fill="{C3}" fill-opacity=".45"/><path d="{pill}" fill="none" stroke="{C2}" stroke-width="5"/><g fill="{C2}">{hol}</g><rect x="23" y="17" width="96" height="120" rx="9" fill="{C2}"/><rect x="21" y="14" width="96" height="120" rx="9" fill="{PA}"/><clipPath id="gz"><rect x="21" y="14" width="96" height="120" rx="9"/></clipPath><g clip-path="url(#gz)" stroke="{P2}" stroke-width="1.100">{wv}</g><path d="M69 126C48 110 36 97 36 79 36 62 58 57 69 74 80 57 102 62 102 79 102 97 90 110 69 126Z" fill="{C2}" transform="translate(0 -19)"/>{num(v,69,88,42,PA)}<path d="M27 20H33M105 20H111M27 128H33M105 128H111" stroke="{C2}" stroke-width="2.400" stroke-linecap="round"/>{T(129,43,23,"Tender Loving",NV,300)}{T(127,86.500,47,"Care",NV)}{tl(306,85,"Ealing, London",NV,"end",10.800)}<rect x="125" y="95" width="183" height="37" rx="18.500" fill="{NV}"/>{empt(v,P,PA)}<path d="M314.500 12V138" stroke="{PA}" stroke-width="2.100" stroke-dasharray=".1 5.200" stroke-linecap="round"/>{stub(NV,108,317.500,345,75,.86)}'
build('tender-loving-care',v,f'<path d="{pill}"/>',art,P)

# Fjord: a Norwegian jumper; the score is knitted into its rose
v=ONE or 1.5; WH,RD,TE,T2,DN='#f1f1e8','#b92a2e','#1f6a80','#175265','#0e2b3a'; cw,ch=5.9,6.0; NX,NY=60,25
G=[[TE]*NX for _ in range(NY)]
def put_(x,y,c):
    if 0<=x<NX and 0<=y<NY: G[y][x]=c
for x in range(NX): # the borders of the yoke
    for y in(0,24): put_(x,y,RD)
    for y in(1,23): put_(x,y,WH)
    if x%4 in(0,1): put_(x,2,WH); put_(x,22,WH)
    if x%4==0: put_(x,3,WH); put_(x,21,WH)
for y in range(5,20):
    for x in range(21,NX):
        if (x+(2 if (y//2)%2 else 0))%4==0 and y%2==0 and not(21<=x<=51 and 4<=y<=20): put_(x,y,WH)
ros=["..WW.....WW..","..WWW...WWW..","WWWWW.W.WWWWW","WWWWWWWWWWWWW",".WWWWWWWWWWW.","..WWWWWWWWW..","...WWWWWWW...","..WWWWWWWWW..",".WWWWWWWWWWW.","WWWWWWWWWWWWW","WWWWW.W.WWWWW","..WWW...WWW..","..WW.....WW.."]
ccx,ccy=10,12
for y in range(2,23):
    for x in range(0,21): put_(x,y,TE)
for dy in range(-9,10): # the eight-petalled rose of Selbu
    for dx in range(-9,10):
        a,b=abs(dx),abs(dy)
        if (1<=a<=5 and a<b<=a+4) or (1<=b<=5 and b<a<=b+4): put_(ccx+dx,ccy+dy,WH)
        if (a,b) in((8,8),(7,9),(9,7),(9,9)): put_(ccx+dx,ccy+dy,WH)
for dy in range(-4,5):
    for dx in range(-4,5):
        if abs(dx)+abs(dy)<=6: put_(ccx+dx,ccy+dy,RD)
for y in range(15,21+1-1):
    for x in range(21,52): put_(x,y,DN)
byc={}
for y in range(NY):
    for x in range(NX): byc.setdefault(G[y][x],[]).append((x*cw,y*ch))
L_=lambda x,y: f'M{x+.25:.1f} {y-.9:.1f}C{x+.1:.1f} {y+1.6:.1f} {x+1.2:.1f} {y+4.6:.1f} {x+2.9:.1f} {y+6.3:.1f}L{x+2.9:.1f} {y+2.6:.1f}C{x+2.2:.1f} {y+1.2:.1f} {x+1.6:.1f} {y-.2:.1f} {x+1.5:.1f} {y-1.3:.1f}ZM{x+cw-.25:.1f} {y-.9:.1f}C{x+cw-.1:.1f} {y+1.6:.1f} {x+cw-1.2:.1f} {y+4.6:.1f} {x+cw-2.9:.1f} {y+6.3:.1f}L{x+cw-2.9:.1f} {y+2.6:.1f}C{x+cw-2.2:.1f} {y+1.2:.1f} {x+cw-1.6:.1f} {y-.2:.1f} {x+cw-1.5:.1f} {y-1.3:.1f}Z'
dark={WH:'#c9cdc4',RD:'#7f1a1f',TE:'#124453',T2:'#0f3c4a',DN:'#081d28'}
kn=''.join(f'<path d="{"".join(f"M{x:.1f} {y:.1f}h5.9v6h-5.9Z" for x,y in Q)}" fill="{dark[c]}"/>' for c,Q in byc.items())+''.join(f'<path d="{"".join(L_(x,y) for x,y in Q)}" fill="{c}"/>' for c,Q in byc.items())
ed='M0 3'+''.join(f'Q{x*cw+cw/2:.1f} -2.500 {(x+1)*cw:.1f} 3' for x in range(NX))+'V147'+''.join(f'Q{(x+.5)*cw:.1f} 152.500 {x*cw:.1f} 147' for x in range(NX-1,-1,-1))+'Z'
P=[(147+i*34,108,12.2) for i in range(5)]
art=f'<rect width="354" height="150" fill="#124453"/>{kn}<rect x="124" y="26" width="183" height="60" rx="2" fill="{WH}"/><path d="M127 29H304V83H127Z" fill="none" stroke="{RD}" stroke-width="1.300" stroke-dasharray="5 3"/>{T(133,70.500,47,"Fjord",DN)}{tl(299,45,"from Romania",RD,"end",8.800)}{tl(299,57,"to Norway",RD,"end",8.800)}{num(v,62,90,37,WH)}{empt(v,P,WH)}<path d="M314 18V132" stroke="{WH}" stroke-width="2.100" stroke-dasharray=".1 5.200" stroke-linecap="round"/><rect x="319" y="24" width="30" height="102" rx="2" fill="{RD}"/>{stub(WH,147,319,349,75,.94)}'
build('fjord',v,f'<path d="{ed}"/>',art,P)
write_stars()
