exec(open('tools/story_grid_head.py').read())
# team C
# Toy Story 5: what the cowgirl wears: cowhide, denim, yellow stitches, and the sheriff's badge; the score is stamped on the badge
v=ONE or 4; HD,BK,DN,D2,YE,GO,G2,G3,RD,CR,LE='#f6efe0','#221a17','#2f5f93','#244c78','#f3c33c','#eeb53a','#c98720','#8d5713','#c5302c','#fff3df','#7a4423'; cx,cy=67,77; q=random.Random(21)
def blob(x,y,r,sd):
    w=random.Random(sd); P=[(x+r*w.uniform(.62,1.25)*math.cos(a)*1.25,y+r*w.uniform(.62,1.25)*math.sin(a)) for a in [k*pi/4.5 for k in range(9)]]; n=len(P); m=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2); s=m(P[-1],P[0]); d=f'M{s[0]:.1f} {s[1]:.1f}'
    for k in range(n): e=m(P[k],P[(k+1)%n]); d+=f'Q{P[k][0]:.1f} {P[k][1]:.1f} {e[0]:.1f} {e[1]:.1f}'
    return f'<path d="{d}Z" fill="{BK}"/>'
hide=''.join(blob(*b) for b in((8,28,17,1),(30,128,17,2),(118,12,18,3),(124,134,16,4),(4,92,11,5),(190,6,13,6),(176,146,15,7),(300,8,17,8),(262,146,14,9),(312,138,12,10),(240,10,8,11)))
ptS=lambda R,r,rot=0: [(cx+(R if k%2==0 else r)*math.sin(k*pi/5+rot),cy-(R if k%2==0 else r)*math.cos(k*pi/5+rot)) for k in range(10)]
tips=[(cx+66*math.sin(k*2*pi/5),cy-66*math.cos(k*2*pi/5)) for k in range(5)]
pol=lambda P: 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)+'Z'
S5=ptS(66,35); facet=''.join(f'<path d="M{cx} {cy}L{S5[k][0]:.1f} {S5[k][1]:.1f}L{S5[(k+1)%10][0]:.1f} {S5[(k+1)%10][1]:.1f}Z" fill="{("#f9cf62","#dd9d2b")[k%2]}"/>' for k in range(10))
bad=f'<g transform="translate(2.200 3)" opacity=".38"><path d="{pol(S5)}" fill="#000"/>'+''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7"/>' for x,y in tips)+f'</g><path d="{pol(S5)}" fill="{GO}" stroke="{G3}" stroke-width="3" stroke-linejoin="round"/>{facet}'+''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.800" fill="{GO}" stroke="{G3}" stroke-width="1.700"/><circle cx="{x-1.8:.1f}" cy="{y-1.8:.1f}" r="2" fill="{CR}" fill-opacity=".8"/>' for x,y in tips)+f'<circle cx="{cx}" cy="{cy}" r="31" fill="{G2}"/><circle cx="{cx}" cy="{cy}" r="28.500" fill="{GO}" stroke="{G3}" stroke-width="1.200"/><circle cx="{cx}" cy="{cy}" r="25.500" fill="none" stroke="{G3}" stroke-width="1" stroke-dasharray=".1 3.200" stroke-linecap="round"/>{num(v,cx,cy+14,41,"#3b200a")}'
body='M0 11H354V139H0Z'; P=[(153+i*32.5,109.500,11.4) for i in range(5)]
art=f'<rect width="354" height="150" fill="{HD}"/>{hide}<path d="M134 20H310V130H134Z" fill="#000" opacity=".28" transform="translate(2 2.600)"/><clipPath id="dn"><rect x="132" y="18" width="176" height="113" rx="3"/></clipPath><g clip-path="url(#dn)"><rect x="132" y="18" width="176" height="113" fill="{DN}"/>'+''.join(f'<path d="M{132+k*4} 18l-22 113" stroke="{D2}" stroke-opacity=".55" stroke-width="1"/>' for k in range(0,76))+f'</g><rect x="136" y="22" width="168" height="105" rx="2" fill="none" stroke="{YE}" stroke-width="1.700" stroke-dasharray="5 2.600"/>{T(142,42,20,"Toy",CR,300)}{tl(299,41,"ages eight and up",YE,"end",8.600)}{T(141,80,40,"Story 5",CR)}<path d="M136 93H304V126H136Z" fill="{BK}"/><path d="M136 93H304M136 126H304" stroke="{YE}" stroke-width="1.700" stroke-dasharray="5 2.600"/>{empt(v,P,CR)}{bad}'
art+=f'<rect x="316" y="0" width="38" height="150" fill="{RD}"/><path d="M316 16V134" stroke="{CR}" stroke-width="2.100" stroke-dasharray=".1 5.200" stroke-linecap="round"/>{stub(CR,102,318,350)}'
build('toy-story-5',v,f'<path d="{body}"/><path d="{pol(ptS(69,37))}"/>'+''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.700"/>' for x,y in tips),art,P,cut='<circle cx="316" cy="11" r="6"/><circle cx="316" cy="139" r="6"/>')

# Tangles: she draws it all down; the score is on the nib of her pen, and the line it leaves runs through the page
v=ONE or 3.5; PA,IN,I2,VI,V2,V3,CR,G1,G2,G3='#eceae6','#17151b','#322d3a','#9a4fd0','#d3a0ef','#6b36a0','#f7f2fb','#f3f1ee','#c9c5cc','#8b8592'; cx=62; q=random.Random(6)
ray=''.join(f'<path d="M{cx} 131L{cx+230*math.cos(a-w):.1f} {131+230*math.sin(a-w):.1f}L{cx+230*math.cos(a+w):.1f} {131+230*math.sin(a+w):.1f}Z" fill="{c}"/>' for a,w,c in [(-pi*(k+.5+q.uniform(-.2,.2))/17,q.uniform(.020,.058),q.choice((I2,I2,V3))) for k in range(17)])
nib=f'M{cx-37} -4L{cx-37} 26C{cx-37} 40 {cx-47} 48 {cx-46} 64C{cx-44} 84 {cx-10} 104 {cx-1.2} 133H{cx+1.2}C{cx+10} 104 {cx+44} 84 {cx+46} 64C{cx+47} 48 {cx+37} 40 {cx+37} 26V-4Z'
blot=rough([(cx+19*math.cos(a)*1.25*k,135+8.5*math.sin(a)*k) for a,k in [(t*pi/9,q.uniform(.8,1.15)) for t in range(18)]],.5,4,3)
dr=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{VI}"/>' for x,y,r in((33,127,2.2),(26,138,1.4),(95,126,1.7),(101,134,2.6),(20,121,1),(108,122,1)))
line='M62 134C84 143 104 136 128 139.500S176 141 196 138.500 222 130 232 136.500 212 146 208 139.500 250 138 276 140.500 300 137 318 139.500'
dot=''.join(f'<circle cx="{x+(y//5%2)*2.5}" cy="{y}" r="{max(0,1.35-(x-122)*.011):.2f}" fill="{IN}" fill-opacity=".30"/>' for y in range(4,150,5) for x in range(122,240,5) if not(128<x<306 and 16<y<133))
P=[(150+i*33,109.500,12) for i in range(5)]; br=rough([(128,92),(306,91),(307,127),(129,128)],1.1,9,7)
art=f'<rect width="354" height="150" fill="{PA}"/>{dot}<clipPath id="tp"><rect x="0" y="0" width="118" height="150"/></clipPath><g clip-path="url(#tp)"><rect width="118" height="150" fill="{IN}"/>{ray}</g><path d="{blot}Z" fill="{VI}"/>{dr}<path d="{nib}" fill="{G2}" stroke="{IN}" stroke-width="3" stroke-linejoin="round"/><clipPath id="nb"><path d="{nib}"/></clipPath><g clip-path="url(#nb)"><path d="M0 -5H{cx-16}C{cx-20} 40 {cx-30} 60 {cx-20} 84 {cx-10} 104 {cx-4} 118 {cx-2} 140H0Z" fill="{G1}"/><path d="M{cx+24} -5C{cx+22} 40 {cx+34} 56 {cx+26} 80 {cx+14} 100 {cx+4} 118 {cx+1} 140H130V-5Z" fill="{G3}"/><path d="M{cx-37} 17H{cx+37}M{cx-37} 22H{cx+37}" stroke="{IN}" stroke-width="1.300"/></g><path d="M{cx} 88V132" stroke="{IN}" stroke-width="1.700"/><circle cx="{cx}" cy="86" r="5" fill="{IN}"/>{num(v,cx,70,42,IN)}<path d="M118 0V150" stroke="{IN}" stroke-width="3.400"/><path d="{line}" stroke="{VI}" stroke-width="3" fill="none" stroke-linecap="round"/>{T(128,75,50,"Tangles",IN)}{tl(131,29,"my mother, and me",V3,z=9.600)}<path d="{br}" fill="{IN}"/>{empt(v,P,CR)}<path d="M316 0H354V150H316Z" fill="{VI}"/><path d="M316 8V142" stroke="{IN}" stroke-width="2.100" stroke-dasharray=".1 5.200" stroke-linecap="round"/>{stub(IN,102,318,350)}'
build('tangles',v,RECT,art,P,cut=bites(0,316,0,1))

# Iron Boy: brush and water colour, as the movie is painted; the corset stands there alone, the score on its breast pad
v=ONE or 4; SK,S2,S3_,PW,STL,ST2,ST3,LE,L2,L3,IN,WH,RD='#226eb3','#1b5f9f','#8cc3ea','#fbf8ef','#9fb0bb','#d6e0e6','#5d6f7c','#b56d35','#8a4a23','#dca062','#14202c','#f5c04a','#d8523a'; cx=65; q=random.Random(17)
def wob(P,a=.55,sd=3): # a line drawn with a brush: thick and thin
    w=random.Random(sd); n=len(P); up=[];dn=[]
    for k,(x,y) in enumerate(P):
        dx,dy=P[min(k+1,n-1)][0]-P[max(k-1,0)][0],P[min(k+1,n-1)][1]-P[max(k-1,0)][1]; L=math.hypot(dx,dy) or 1; h=(.45+1.25*abs(math.sin(k/n*pi*w.uniform(.9,1.1)+.3)))*a*w.uniform(.8,1.25); up.append((x-dy/L*h,y+dx/L*h)); dn.append((x+dy/L*h,y-dx/L*h))
    return '<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in up+dn[::-1])+f'Z" fill="{IN}"/>'
def qd(a,b,c,n=22): return [((1-t)**2*a[0]+2*t*(1-t)*b[0]+t*t*c[0],(1-t)**2*a[1]+2*t*(1-t)*b[1]+t*t*c[1]) for t in [k/n for k in range(n+1)]]
pth=lambda P: 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)
def cloud(x,y,k,sd):
    w=random.Random(sd); P=[]
    for j in range(64): a=j*2*pi/64; rr=1+.16*math.sin(a*5+sd)+.10*math.sin(a*9+sd*2)+w.uniform(-.05,.05); P.append((x+34*k*rr*math.cos(a)*1.3,y+(15 if math.sin(a)<0 else 7)*k*rr*math.sin(a)))
    return f'<path d="{pth(P)}Z" fill="{PW}"/>'+f'<path d="{pth([(a,b+1.5*k) for a,b in P if b>y+1])}" stroke="{S3_}" stroke-width="{2.2*k:.1f}" fill="none" stroke-linecap="round"/>'
wash=''.join(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{a:.0f}" ry="{b:.0f}" fill="{c}" fill-opacity="{o*.7:.2f}"/>' for x,y,a,b,c,o in [(q.uniform(110,330),q.uniform(6,86),q.uniform(20,60),q.uniform(8,22),q.choice((S2,S2,S3_)),q.uniform(.12,.30)) for _ in range(26)])
def strap(y,x0,x1,s_,w=12):
    A,B=qd((x0,y),(cx,y+s_),(x1,y)),qd((x0,y+w),(cx,y+w+s_),(x1,y+w))
    return f'<path d="{pth(A+B[::-1])}Z" fill="{LE}"/><path d="{pth([(a,b-2.6) for a,b in B])}" stroke="{L2}" stroke-width="4" fill="none"/><path d="{pth([(a,b+2.6) for a,b in A])}" stroke="{L3}" stroke-width="1.100" stroke-dasharray="3 2.400" fill="none"/>{wob(A,.9,int(y))}{wob(B,1.3,int(y)+1)}'
buck=lambda x,y,a: f'<g transform="translate({x} {y}) rotate({a})"><rect x="-6.500" y="-8.500" width="13" height="17" rx="2.500" fill="none" stroke="{IN}" stroke-width="5"/><rect x="-6.500" y="-8.500" width="13" height="17" rx="2.500" fill="none" stroke="{ST2}" stroke-width="2.700"/><path d="M-6 0H7" stroke="{ST2}" stroke-width="1.900" stroke-linecap="round"/></g>'
# the corset: shoulders, breast, a narrow waist, hips; above it the ring for the neck
half=lambda y: float(np_i(y,[30,40,60,92,116,140],[25,35,37,26.5,37,45]))
def np_i(y,X,Y_):
    for a,b,c,d in zip(X,X[1:],Y_,Y_[1:]):
        if a<=y<=b: t=(y-a)/(b-a); t=t*t*(3-2*t); return c+(d-c)*t
    return Y_[0] if y<X[0] else Y_[-1]
YS=[30+k*2 for k in range(56)]; sideL=[(cx-half(y),y) for y in YS]; sideR=[(cx+half(y),y) for y in YS]
rib=lambda f,w=5.4: f'<path d="{pth([(cx+half(y)*f,y) for y in YS])}" stroke="{IN}" stroke-width="{w+2.6}" fill="none"/><path d="{pth([(cx+half(y)*f,y) for y in YS])}" stroke="{STL}" stroke-width="{w}" fill="none"/><path d="{pth([(cx+half(y)*f-1.3,y) for y in YS])}" stroke="{ST2}" stroke-width="1.700" fill="none"/>'+''.join(f'<circle cx="{cx+half(y)*f:.1f}" cy="{y}" r="1.500" fill="{IN}"/>' for y in(36,82,108,134))
cors=f'<path d="{pth(sideL+sideR[::-1])}Z" fill="{PW}"/><path d="{pth([(cx+half(y)*.45,y) for y in YS]+sideR[::-1])}Z" fill="#dce4e6"/>'+wob([(cx-half(y),y) for y in YS],1,1)+wob([(cx+half(y),y) for y in YS],1.3,2)+wob(qd((cx-25,30),(cx,46),(cx+25,30)),1.1,3)+rib(-.80)+rib(.80)+rib(-.34,4.4)+rib(.34,4.4)
neck=''.join(f'<path d="M{cx+s_*20} 33C{cx+s_*21} 27 {cx+s_*22} 22 {cx+s_*21} 15" stroke="{IN}" stroke-width="7" fill="none"/><path d="M{cx+s_*20} 33C{cx+s_*21} 27 {cx+s_*22} 22 {cx+s_*21} 15" stroke="{STL}" stroke-width="4" fill="none"/>' for s_ in(-1,1))+f'<ellipse cx="{cx}" cy="13" rx="22" ry="8.500" fill="none" stroke="{IN}" stroke-width="9"/><ellipse cx="{cx}" cy="13" rx="22" ry="8.500" fill="none" stroke="{STL}" stroke-width="6"/><path d="M{cx-22} 11.500A22 8.500 0 0 1 {cx+14} 6.200" stroke="{ST2}" stroke-width="2" fill="none"/>'
plt=f'<ellipse cx="{cx}" cy="62" rx="27" ry="25" fill="{IN}"/><ellipse cx="{cx}" cy="62" rx="25" ry="23" fill="none" stroke="{STL}" stroke-width="3.200"/>{num(v,cx,75,38,WH)}'
pad=cors+strap(86,cx-30,cx+30,5,11)+strap(117,cx-40,cx+40,6,12)+buck(cx,96.5,0)+buck(cx,129,0)+neck+plt
e_=random.Random(5); edg='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in [(x,11+2.6*math.sin(x*.11)+1.8*math.sin(x*.31+1)+e_.uniform(-.7,.7)) for x in range(3,318,4)]+[(318,9),(354,9),(354,141),(318,141)]+[(x,139+2.4*math.sin(x*.09+2)+1.6*math.sin(x*.27)+e_.uniform(-.7,.7)) for x in range(316,2,-4)]+[(3.2+1.6*math.sin(y*.2)+e_.uniform(-.5,.5),y) for y in range(136,12,-4)])+'Z'
P=[(152+i*32.5,108,11.4) for i in range(5)]; br=rough([(130,90.5),(307,89),(308,125.5),(131,127)],1.2,23,6)
whe=''.join(f'<path d="M{x:.1f} 150q{q.uniform(-2,2):.1f}-{h*.6:.1f} {q.uniform(-4,5):.1f}-{h:.1f}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round"/>' for x,h,w,c in [(q.uniform(0,318),q.uniform(6,18),q.uniform(1.2,2.6),q.choice(('#eeb94a','#e8a53a','#f7d98c','#c8802c'))) for _ in range(230)])
art=f'<rect width="354" height="150" fill="{SK}"/>{wash}{cloud(20,40,1.0,2)}{cloud(118,112,.95,4)}{cloud(262,20,.62,7)}<path d="M0 138Q90 132 180 137T320 135V150H0Z" fill="#efc565"/>{whe}{pad}{T(131,75,44,"Iron Boy",PW)}{tl(134,33,"worn day and night",PW,z=9.200)}<path d="{br}" fill="{IN}"/>{empt(v,P,PW)}<path d="M316 0H354V150H316Z" fill="{IN}"/><path d="M316 14V136" stroke="{WH}" stroke-width="2.100" stroke-dasharray=".1 5.200" stroke-linecap="round"/>{stub(WH,90,318,350)}'
build('iron-boy',v,f'<path d="{edg}"/><path d="M{cx-27} 20C{cx-27} 4 {cx-14} 0 {cx} 0S{cx+27} 4 {cx+27} 20Z"/>',art,P,cut=bites(0,316,0,1))
write_stars()
