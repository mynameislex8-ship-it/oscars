"""Tickets after the first eight. Each ticket IS a thing out of its movie: own shape, own edge, own ground. Only the order stays: score left, name, five stars, stub. → story/tk-*-own.html"""
_g=open('tools/story_grid.py').read(); exec(_g[:_g.index('# The Odyssey: the ship')])
HA='<clipPath id="in"><path d="{0}"/></clipPath>'
def stub(ink,mins,a=316,b=354,y=75,k=1):
    """both lines in the middle of the free strip a..b: letter heights are measured, not guessed"""
    z,z2,g=15*k,7.4*k,4.6*k; h1,h2=.80*z,.70*z2; x0=(a+b)/2-(h1+g+h2)/2
    return f'<g class="stub" data-a="{a}" data-b="{b}" transform="translate({x0+h2+g:.2f} {y}) rotate(90)" text-anchor="middle" fill="{ink}"><text style="font:800 {z:.2f}px Fr,serif">Admit one</text><text y="{g+h2:.2f}" style="font:500 {z2:.2f}px Jost;letter-spacing:.08em">{mins} min</text></g>'


def write_stars(): # many teams write here: one at a time
    import fcntl
    with open('s3/t/stars.lock','w') as k:
        fcntl.flock(k,fcntl.LOCK_EX); s_=json.load(open('s3/t/stars.json')); s_|=ST; json.dump(s_,open('s3/t/stars.json.tmp','w')); os.replace('s3/t/stars.json.tmp','s3/t/stars.json')

# the first versions the user liked too: Wild Horse Nine with the stone heads, Hail Mary with the friend
# Wild Horse Nine: a postcard from Easter Island; somebody has it in his sights
v=ONE or 4; PA,SK,S2,CL,G1,G2,G3,ST1,ST2,DK,OR='#f6efdc','#5b9fc4','#4f95bf','#f8f2e0','#949c2c','#7f8f2a','#4f631c','#63584b','#463d33','#211b15','#d4491c'; q=random.Random(4)
dk='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in [(a,2.6+1.9*abs(math.sin(a*.42))) for a in range(3,352,2)]+[(351.4-1.9*abs(math.sin(b*.42)),b) for b in range(4,147,2)]+[(a,147.400-1.9*abs(math.sin(a*.42))) for a in range(351,2,-2)]+[(2.6+1.9*abs(math.sin(b*.42)),b) for b in range(146,3,-2)])+'Z'
mo=lambda x,y,k,f=1,c=ST1,d=ST2: f'<g transform="translate({x} {y}) scale({k*f} {k})"><path d="M-17 0C-19-12-15-19-14-27-20-32-19-40-18-50-18-66-15-84-10-92-4-97 6-97 12-92 18-84 20-67 20-52 20-40 21-33 16-28 15-19 21-12 19 0Z" fill="{c}"/><path d="M4-97C8-97 10-94 12-92 18-84 20-67 20-52 20-40 21-33 16-28 15-19 21-12 19 0H8C12-20 11-30 13-50 14-70 12-88 4-97Z" fill="{d}"/><path d="M-18-66Q0-76 20-66L19-59Q10-64 5-60L8-41Q1-35-6-41L-3-60Q-9-64-17-58Z" fill="{d}"/><path d="M-12-31Q0-35 13-31" stroke="{DK}" stroke-width="2.200" fill="none"/></g>'
cl=lambda x,y,k: f'<path transform="translate({x} {y}) scale({k})" d="M0 0C-9 0-12-9-4-12-5-21 8-24 12-17 17-25 31-23 31-13 41-15 45-3 36 0Z" fill="{CL}"/>'
P=col(140,302,12,112)
# the postcard is the island; the score is the value of its stamp
stmp=''.join(f'<circle cx="{x}" cy="{y}" r="2.500" fill="{SK}"/>' for x,y in [(22+a*7.1,16) for a in range(12)]+[(22+a*7.1,136) for a in range(12)]+[(22,16+b*7.06) for b in range(18)]+[(100.1,16+b*7.06) for b in range(18)])
art=f'<rect width="354" height="150" fill="{PA}"/><clipPath id="pc"><rect x="9" y="9" width="302" height="132"/></clipPath><g clip-path="url(#pc)"><rect width="354" height="150" fill="{SK}"/><path d="M0 0H320V22Q210 38 110 22T0 28Z" fill="{S2}"/>{cl(150,30,.62)}{cl(268,24,.5)}<path d="M0 84Q80 58 170 64T320 52V150H0Z" fill="{G1}"/>{"".join(mo(x,y,k,f) for x,y,k,f in((226,66,.34,1),(244,64.800,.37,1),(262,63,.35,1),(281,61,.40,1),(300,58.500,.36,1)))}<path d="M0 112Q90 86 180 94T320 86V150H0Z" fill="{G2}"/><path d="M0 134Q60 120 130 125T320 120V150H0Z" fill="{G3}"/>'+''.join(f'<path d="M{x:.0f} {y:.0f}l{q.uniform(-2,2):.1f}-{q.uniform(3,6):.1f}" stroke="{G1}" stroke-width="1"/>' for _ in range(60) for x,y in [(q.uniform(110,310),q.uniform(130,142))])+'</g>'
art+=f'<g transform="rotate(-4 61 76)"><rect x="24" y="19" width="78" height="120" fill="#000" opacity=".22"/><rect x="22" y="16" width="78" height="120" fill="{PA}"/><g fill="{SK}"></g><rect x="27.500" y="21.500" width="67" height="109" fill="{OR}"/><clipPath id="sp"><rect x="27.500" y="21.500" width="67" height="109"/></clipPath><g clip-path="url(#sp)"><path d="M20 112Q60 100 100 110V140H20Z" fill="#8f2c10"/>{mo(61,136,.66,1,"#7c2810","#5d1c0a")}</g>{num(v,61,66,54,PA)}<text x="61" y="127" text-anchor="middle" fill="{PA}" style="font:600 7.400px Jost;letter-spacing:.14em">CHILE 1973</text></g>'
art+=f'<g stroke="{DK}" stroke-opacity=".62" fill="none" stroke-width="1.500"><circle cx="99" cy="98" r="15"/><circle cx="99" cy="98" r="10.500"/>'+''.join(f'<path d="M114 {86+i*4}q3-2 6 0"/>' for i in range(4))+f'</g>{T(127,44,23,"Wild Horse",DK,300)}{T(126,87,52,"Nine",PA)}{tl(302,82,"Easter Island",DK,"end",9)}<rect x="125" y="95" width="178" height="34" rx="1.500" fill="{DK}"/>{empt(v,[(144+i*35,112,11.6) for i in range(5)],PA)}'
art+=f'<rect x="318" y="9" width="27" height="132" fill="{G3}"/>{stub(PA,117,318,345,75,.92)}'
build('wild-horse-nine-b',v,f'<path d="{dk}"/>',art,[(144+i*35,112,11.6) for i in range(5)])

# Project Hail Mary: Rocky holds on to the ticket; his legs reach over its edge
v=ONE or 4.5; BK,R1,R2,R3,CR,AM,RK='#22060a','#5a080c','#b4160f','#f0431f','#ffe6d2','#ff9d5c','#31211c'; cx,cy=66,77; q=random.Random(9)
RT,RM,RL='#1d0f0c','#4a3027','#7a5645'
def seg(ax,ay,bx,by,wa,wb): # one piece of leg: dark side, light side
    L=math.hypot(bx-ax,by-ay); nx,ny=-(by-ay)/L,(bx-ax)/L; nx,ny=(nx,ny) if nx*-.6+ny*-.8>0 else (-nx,-ny); mx,my=ax+(bx-ax)*.38,ay+(by-ay)*.38; w=max(wa,wb)*1.14
    return f'<path d="M{ax+nx*wa:.1f} {ay+ny*wa:.1f}L{mx+nx*w:.1f} {my+ny*w:.1f}L{bx+nx*wb:.1f} {by+ny*wb:.1f}L{bx-nx*wb:.1f} {by-ny*wb:.1f}L{mx-nx*w:.1f} {my-ny*w:.1f}L{ax-nx*wa:.1f} {ay-ny*wa:.1f}Z" fill="{RM}"/><path d="M{ax+nx*wa:.1f} {ay+ny*wa:.1f}L{mx+nx*w:.1f} {my+ny*w:.1f}L{bx+nx*wb:.1f} {by+ny*wb:.1f}L{bx:.1f} {by:.1f}L{mx+nx*1:.1f} {my+ny*1:.1f}L{ax:.1f} {ay:.1f}Z" fill="{RL}"/>'
LG=[[(-6,-24),(-27,-42),(-20,-57),(-33,-70)],[(22,-18),(49,-31),(47,-54),(63,-69)],[(22,20),(50,31),(48,53),(63,68)],[(-10,25),(-27,44),(-14,58),(-26,70)],[(-28,0),(-48,-8),(-50,13),(-62,22)]]
legs='';sil=''
for L in LG:
    Q=[(cx+x,cy+y) for x,y in L]; a=math.atan2(Q[3][1]-Q[2][1],Q[3][0]-Q[2][0])
    for t in(-.62,0,.62): legs+=seg(Q[3][0],Q[3][1],Q[3][0]+9*math.cos(a+t),Q[3][1]+9*math.sin(a+t),1.9,.7)
    for (p0,p1),(w0,w1) in zip(zip(Q,Q[1:]),((5.6,4.2),(4.4,3.5),(3.7,2.6))): legs+=seg(*p0,*p1,w0,w1)
    sil+='<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in Q)+f'" fill="none" stroke="#fff" stroke-width="15" stroke-linejoin="round" stroke-linecap="round"/><circle cx="{Q[3][0]+4*math.cos(a):.1f}" cy="{Q[3][1]+4*math.sin(a):.1f}" r="10"/>'
V_=[(cx+r_*math.cos(a),cy+r_*math.sin(a)*.96) for r_,a in((34,-1.62),(36,-.95),(33,-.22),(36,.48),(33,1.12),(35,1.80),(33,2.45),(36,3.10),(33,3.72),(35,4.22))]; I_=[(cx+(x-cx)*.70-1.5,cy+(y-cy)*.70-1.5) for x,y in V_]; bd='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in V_)+'Z'
fac=''.join(f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}L{d[0]:.1f} {d[1]:.1f}L{c[0]:.1f} {c[1]:.1f}Z" fill="{"#8d6552" if k in(7,8,9) else RL if k in(0,6) else RM if k in(1,5) else "#33201a"}"/>' for k in range(10) for a,b,c,d in [(V_[k],V_[(k+1)%10],I_[k],I_[(k+1)%10])])+'<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in I_)+f'Z" fill="{RT}"/>'
rays=''.join(f'<path d="M{cx+38*math.cos(a):.1f} {cy+38*math.sin(a):.1f}L{cx+360*math.cos(a-w):.1f} {cy+360*math.sin(a-w):.1f}L{cx+360*math.cos(a+w):.1f} {cy+360*math.sin(a+w):.1f}Z" fill="{R3}" fill-opacity="{q.uniform(.08,.34):.2f}"/>' for _ in range(58) for a,w in [(q.uniform(0,2*pi),q.uniform(.006,.030))])
dust=''.join(f'<path d="M{cx+d*math.cos(a):.1f} {cy+d*math.sin(a):.1f}l{l*math.cos(a):.1f} {l*math.sin(a):.1f}" stroke="{q.choice([AM,CR,R3])}" stroke-width="{.5+d/330:.2f}" stroke-linecap="round" stroke-opacity="{q.uniform(.5,1):.2f}"/>' for _ in range(210) for a,d in [(q.uniform(0,2*pi),q.uniform(44,300))] for l in [d*.018+.2] if not(132<cx+d*math.cos(a)<304 and 26<cy+d*math.sin(a)<134))
body='M20 14H354V136H20L4 104V46Z'; P=[(152+i*33,113,12.2) for i in range(5)]
art=f'<rect width="354" height="150" fill="{R1}"/><radialGradient id="ph" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="190"><stop offset="0" stop-color="{R3}"/><stop offset=".3" stop-color="{R2}"/><stop offset="1" stop-color="{R1}"/></radialGradient><rect width="354" height="150" fill="url(#ph)"/>{rays}{dust}{legs}{fac}{num(v,cx-1,cy+12,38,CR)}{T(137,42.400,21,"Project",CR,300)}{T(136,82,41.5,"Hail Mary",CR)}<path d="M134 93H300L306 99V127L300 133H134L128 127V99Z" fill="{BK}"/><path d="M136 96H298L303 101V125L298 130H136L131 125V101Z" fill="none" stroke="{AM}" stroke-opacity=".6" stroke-width=".9"/>{empt(v,P,CR)}'
art+=f'<path d="M316 14H354V136H316Z" fill="{BK}"/><path d="M316 20V132" stroke="{AM}" stroke-width="2.100" stroke-dasharray=".1 5.200" stroke-linecap="round"/>{stub(CR,157,318.500,344,75,.78)}'+''.join(f'<path d="M{346+j*2.1:.1f} 24V126" stroke="{AM}" stroke-width=".6"/>' for j in range(3))+''.join(f'<circle cx="{x}" cy="{y}" r="1.700" fill="{AM}"/>' for x,y in((347,34),(350,42),(346,54),(349,70),(347,82),(350,96),(346,106),(349,117)))
build('project-hail-mary-b',v,f'<path d="{body}"/>{sil}',art,P)


write_stars()
