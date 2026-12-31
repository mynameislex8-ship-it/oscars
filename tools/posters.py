"24 small film posters, one per award category, cut-paper style. 100 wide, 140 high (wide ones 210 by 140)"
import math,json
S,N,G,Y,C,R,E,A,K='#2b4a78','#14223a','#bda15b','#e6cb7e','#f5ecd8','#7c2430','#c23b3b','#4b2f72','#11131b'
P=lambda pts,f,x='':f'<polygon points="{pts}" fill="{f}" {x}/>'
D=lambda d,f='none',x='':f'<path d="{d}" fill="{f}" {x}/>'
O=lambda x,y,r,f,e='':f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}" {e}/>'
def bg(c,w=100): return f'<path d="M0 0h{w}v140H0z" fill="{c}"/>'
def rays(cx,cy,n,r,f,w=.5,o=0,x=''):
    d=''
    for i in range(n):
        a=2*math.pi*i/n+o; b=a+2*math.pi/n*w; d+=f'M{cx} {cy}L{cx+r*math.cos(a):.1f} {cy+r*math.sin(a):.1f}L{cx+r*math.cos(b):.1f} {cy+r*math.sin(b):.1f}z'
    return D(d,f,x)
def star(cx,cy,n,R1,r1,f,o=-math.pi/2,j=(1,)):
    return P(' '.join(f'{cx+(R1*j[i//2%len(j)] if i%2==0 else r1)*math.cos(o+math.pi*i/n):.1f},{cy+(R1*j[i//2%len(j)] if i%2==0 else r1)*math.sin(o+math.pi*i/n):.1f}' for i in range(2*n)),f)
def man(x,y,s,f,hat=''): # head and shoulders
    return f'<g transform="translate({x} {y}) scale({s})">'+D('M-9 -34C-10 -46 10 -46 9 -34C9 -26 6 -21 4 -19V-14C12 -11 24 -9 27 2L30 30H-30L-27 2C-24 -9 -12 -11 -4 -14V-19C-6 -21 -9 -26 -9 -34z',f)+(D('M-17 -39C-8 -43 8 -43 17 -39L16 -36C8 -39 -8 -39 -16 -36zM-10 -41L-11 -60C-6 -62 6 -62 11 -60L10 -41C4 -43 -4 -43 -10 -41z',hat) if hat else '')+'</g>'
def spiral(cx,cy,t,r,w,f):
    pts=[(cx+r*k/90*math.cos(k/90*t*2*math.pi),cy+r*k/90*math.sin(k/90*t*2*math.pi)) for k in range(91)]
    return D('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in pts),'none',f'stroke="{f}" stroke-width="{w}" stroke-linecap="round"')
X={}
# name: (art, title colour, title lines, size, x, y of last line, anchor)
X['Picture']=(bg('#1d3359',210)+rays(160,76,22,190,S,.5)+rays(160,76,22,74,G,.5,.14)+O(160,76,46,R)+O(160,76,42,Y)+D('M0 126L210 121V140H0z',R),C,['Best','Picture'],37,12,98,'start')
X['Director']=(bg(R,210)+P('210,-14 210,112 40,66 46,46',Y)+P('210,14 210,84 40,62 45,50',C)+P('16,46 48,40 40,70 13,62',K)+P('6,50 15,47 13,63 5,61',K)+D('M20 64L17 90 29 93 31 67z',K)+'<g transform="translate(92 -6) scale(1.12)">'+D('M50 108l4-34 3 0-1 14h26l1-14h3l3 34h-3l-2-14-14 9 0 0 13 5v2l-16-5-16 5v-2l13-5-14-9-2 14z',K)+'</g>',C,['Director'],37,12,126,'start')
X['Actor']=(bg(K)+P('50,140 14,0 86,0',C)+D('M50 58V140',None or 'none',f'stroke="{G}" stroke-width=".8"')+P('0,0 14,0 47,140 22,140 26,92 12,84 22,70 2,20 0,20',S)+P('100,0 86,0 53,140 78,140 74,92 88,84 78,70 98,20 100,20',S)+P('50,26 22,10 24,46',E)+P('50,26 78,10 76,46',E)+P('45,20 55,20 56,33 44,33','#8d2329')+O(50,62,2.6,K)+O(50,82,2.6,K)+O(50,102,2.6,K),Y,['Actor'],22,5,134,'start')
X['Actress']=(bg(A)+O(66,40,30,Y)+D('M50 48C44 44 43 32 50 26C57 20 68 24 68 34C68 40 65 44 62 47L62 54C68 56 74 58 75 64L70 82C66 92 82 108 100 116V140H4C22 118 46 104 48 84L42 66C44 58 48 56 53 54z',E)+D('M50 48C44 44 43 32 50 26C57 20 68 24 68 34C68 40 65 44 62 47L62 54C68 56 74 58 75 64L74 67C66 72 52 72 43 68L42 66C44 58 48 56 53 54z',C)+D('M46 40C38 30 46 16 60 18C74 18 78 34 70 44C70 32 60 28 54 30C50 32 49 36 50 46z',K)+D('M52 92C44 112 34 124 22 140M62 92C60 112 56 126 52 140M68 92C74 114 80 126 86 140','none',f'stroke="{R}" stroke-width="2"'),C,['Actress'],25,8,133,'start')
X['Supporting Actor']=(bg(C)+man(64,112,1.4,S)+man(32,124,.98,K,K)+P('32,116 26,112 26,120',G)+P('32,116 38,112 38,120',G),K,['Supporting','Actor'],20,7,37,'start')
X['Supporting Actress']=(bg(R)+D('M36 0C36 22 38 34 30 44C22 52 6 54 0 58V140H100V58C94 54 78 52 70 44C62 34 64 22 64 0z','#e9b996')+D('M0 100C16 88 32 90 50 104C68 90 84 88 100 100V140H0z',K)+''.join(O(50+38*math.cos(t),46+34*math.sin(t),2.9,C) for t in [math.pi*(k+.6)/14.2 for k in range(14)])+P('50,80 59,88 50,104 41,88',Y)+P('50,80 50,104 41,88',G),C,['Supporting','Actress'],20,7,133,'start')
X['Original Screenplay']=(bg(Y)+P('34,0 66,0 76,38 50,92 24,38',K)+P('50,0 66,0 76,38 50,92','#2a2f3f')+O(50,42,5.500,Y)+D('M50 46V92','none',f'stroke="{Y}" stroke-width="1.6"')+D('M50 92C50 101 66 93 76 96C86 99 94 96 104 90','none',f'stroke="{K}" stroke-width="2.200" stroke-linecap="round"'),K,['Original','Screenplay'],20,7,133,'start')
def strip(d,w,f,h): return D(d,'none',f'stroke="{f}" stroke-width="{w}"')+D(d,'none',f'stroke="{h}" stroke-width="{w*.62}" stroke-dasharray="{w*.72} 2"')
X['Adapted Screenplay']=(bg(S)+'<g transform="translate(0 -17)">'+strip('M50 92C20 70 88 58 60 34C44 20 70 8 92 -4',22,K,Y)+P('50,96 8,82 8,102 50,114',C)+P('50,96 92,82 92,102 50,114','#d9cba9')+D('M50 96V114','none',f'stroke="{K}" stroke-width="1.200"')+D('M14 90l28 9M14 95l28 9M86 90l-28 9M86 95l-28 9','none','stroke="#8d8264" stroke-width="1"')+'</g>',C,['Adapted','Screenplay'],20,7,133,'start')
X['Animated Feature']=(bg(E)+D('M0 104h100v36H0z',R)+D('M-4 60C10 20 22 50 30 100C38 30 62 24 70 100C76 58 90 52 104 60','none',f'stroke="{C}" stroke-width="1.200" stroke-dasharray="3 3"')+O(6,42,9,Y,'opacity=".35"')+'<ellipse cx="30" cy="98" rx="15" ry="7" fill="%s" opacity=".55"/>'%Y+O(50,42,13,Y)+O(46,40,1.7,K)+O(54,40,1.7,K)+D('M44 46Q50 52 56 46','none',f'stroke="{K}" stroke-width="1.700" stroke-linecap="round"')+'<ellipse cx="70" cy="98" rx="15" ry="7" fill="%s" opacity=".55"/>'%Y,C,['Animated','Feature'],19,7,134,'start')
def globe(cx,cy,r):
    o=O(cx,cy,r,C); cs=[S,G,E,C,S,G]
    for i,q in enumerate((1,.72,.36)): o+=f'<ellipse cx="{cx}" cy="{cy}" rx="{r*q:.1f}" ry="{r}" fill="{[N,Y,E][i]}"/>'
    return o+D(f'M{cx-r} {cy}H{cx+r}M{cx-r*.86:.1f} {cy-r*.5}H{cx+r*.86:.1f}M{cx-r*.86:.1f} {cy+r*.5}H{cx+r*.86:.1f}','none',f'stroke="{N}" stroke-width="2"')
X['International Feature']=(bg(S)+globe(64,42,46),C,['International','Feature'],19,7,133,'start')
X['Documentary Feature']=(bg(G)+P('0,46 50,10 100,46 50,86',C)+O(50,47,21,N)+O(50,47,16,S)+O(50,47,9,K)+O(56,41,4,C)+D('M50 47L66 47A16 16 0 0 1 58 60.900z',Y)+D('M8 26L-2 14M26 14L20 0M50 8V-4M74 14L80 0M92 26L102 14','none',f'stroke="{K}" stroke-width="3"'),K,['Documentary','Feature'],19,7,133,'start')
X['Casting']=(bg(C)+''.join(man(18+32*(k%3),26+35*(k//3),.46,E if k==4 else N) for k in range(9)).replace('','')+D('M34 40C30 74 40 81 52 79C70 77 72 38 52 35C42 34 34 40 35 56','none',f'stroke="{E}" stroke-width="2.200" stroke-linecap="round"'),K,['Casting'],22,7,134,'start')
def blades(cx,cy,r,q):
    o=''; cs=[S,'#223a60',G,'#1b2d4b',S,'#a58a48']
    for i in range(6):
        a=i*math.pi/3; f=lambda t,z:(cx+z*math.cos(t),cy+z*math.sin(t)); p1=f(a,q); p2=f(a+math.pi/3,q); dx,dy=p2[0]-p1[0],p2[1]-p1[1]; l=math.hypot(dx,dy); p3=(p1[0]+dx/l*r,p1[1]+dy/l*r); b=a-math.pi/3; p0=f(b,q); ex,ey=p1[0]-p0[0],p1[1]-p0[1]; p4=(p0[0]+ex/l*r,p0[1]+ey/l*r)
        o+=P(f'{p1[0]:.1f},{p1[1]:.1f} {p3[0]:.1f},{p3[1]:.1f} {cx+2*r*math.cos(a+.2):.1f},{cy+2*r*math.sin(a+.2):.1f} {p4[0]:.1f},{p4[1]:.1f}',cs[i],f'stroke="{N}" stroke-width="1"')
    return o
X['Cinematography']=(bg(C,210)+man(136,104,.7,K)+'<g transform="translate(-10 4)">'+D('M160 62h22v13h-22zM182 66l9-4v13l-9-4zM166 58a5 5 0 1 1 .1 0M177 58a4 4 0 1 1 .1 0M170 75l-7 22M172 75l7 22','none' if 0 else K,f'stroke="{K}" stroke-width="1.500"')+'</g>'+blades(150,62,230,36),C,['Cinematography'],27,12,128,'start')
def film(x,y,w,h,f,g): return D(f'M{x} {y}h{w}v{h}h-{w}z',f)+''.join(D(f'M{x+3} {y+4+k*9}h4v5h-4zM{x+w-7} {y+4+k*9}h4v5h-4z',C) for k in range(int(h/9)))+''.join(D(f'M{x+10} {y+3+k*23}h{w-20}v19h-{w-20}z',g) for k in range(int(h/23)))
X['Film Editing']=(bg(E)+'<g transform="translate(23 0) rotate(12 50 60)"><g transform="translate(-10 0)">'+film(34,-24,44,70,K,Y)+'</g><g transform="translate(9 6)">'+film(34,46,44,70,K,Y)+'</g></g>'+P('-4,62 104,40 104,44 -4,68',C),C,['Film','Editing'],21,7,133,'start')
X['Production Design']=(bg(R)+'<g transform="scale(1 .9)">'+P('0,0 100,0 74,22 26,22',S)+P('0,0 26,22 26,82 0,112','#1e3558')+P('100,0 74,22 74,82 100,112','#3b5f95')+P('26,22 74,22 74,82 26,82',G)+P('26,82 74,82 100,112 0,112',R)+P('42,40 60,40 60,82 42,82',C)+P('42,82 60,82 76,112 22,112',Y,'opacity=".8"')+man(51,77,.36,K)+D('M6 34L20 40V62L6 64z',Y)+D('M94 34L80 40V62L94 64z',Y)+'</g>',C,['Production','Design'],20,7,134,'start')
X['Costume Design']=(bg(C)+'<g transform="translate(5 -2) scale(.86)">'+D('M36 18C42 24 58 24 64 18L72 26C68 40 64 48 66 58L84 108C62 116 38 116 16 108L34 58C36 48 32 40 28 26z',A)+D('M50 23V113M42 60L30 111M58 60L70 111','none','stroke="#6d4b9c" stroke-width="1.400"')+D('M34 55C44 60 56 60 66 55V60C56 65 44 65 34 60z',Y)+D('M92 6L64 52','none',f'stroke="{K}" stroke-width="2.200" stroke-linecap="round"')+D('M91 8C100 22 84 30 88 46C92 66 74 70 80 92C82 100 90 100 96 96','none',f'stroke="{E}" stroke-width="1.500"')+'</g>',K,['Costume','Design'],20,7,133,'start')
X['Makeup & Hairstyling']=(bg('#efc7b0')+D('M6 58C22 36 38 26 50 38C62 26 78 36 94 58C78 88 62 94 50 94C38 94 22 88 6 58z',E)+D('M6 58C28 54 40 58 50 60C60 58 72 54 94 58C74 66 62 70 50 70C38 70 26 66 6 58z',K)+D('M24 58.500C36 57 44 59.500 50 61C56 59.500 64 57 76 58.500C64 63 58 64 50 64C42 64 36 63 24 58.500z',C)+D('M28 78C38 86 46 87 54 87','none','stroke="#ef8f83" stroke-width="3" stroke-linecap="round"')+D('M0 0H100C82 16 52 8 30 16C16 21 6 30 0 44z',K),K,['Makeup &','Hairstyling'],20,7,133,'start')
fh='c0 0 3-9 8-8s5 8 0 9c5 9-9 24-5 36 3 9 9 6 9 3-2-5-7-3-6 1-6-2-8-9-6-18 2-10 8-16 5-23z'
X['Original Score']=(bg(R,210)+D('M210 -10C176 -14 150 2 146 24C142 42 122 36 112 22C98 2 74 -8 40 -20H210z','none')+D('M70 -10C60 20 78 34 92 46C104 56 104 84 92 94C78 106 60 120 70 150H230V-10z','#c98a3a')+D('M76 -10C66 20 84 32 98 44C112 56 112 84 98 96C84 108 66 120 76 150','none',f'stroke="{K}" stroke-width="1.500"')+D('M0 62H120V78H0z',K)+''.join(D(f'M0 {63+k*4.6}H210','none',f'stroke="{C}" stroke-width="{1.5-.25*k}"') for k in range(4))+D('M136 52V88L142 84V56z',Y)+D('M156 36C160 26 170 28 168 36C166 42 160 40 161 36M168 35C168 42 184 44 188 36M188 36C192 42 200 38 197 32C194 28 189 30 190 34','none',f'stroke="{K}" stroke-width="4" stroke-linecap="round"')+D('M156 104C160 114 170 112 168 104C166 98 160 100 161 104M168 105C168 98 184 96 188 104M188 104C192 98 200 102 197 108C194 112 189 110 190 106','none',f'stroke="{K}" stroke-width="4" stroke-linecap="round"'),C,['Original','Score'],20,10,42,'start')
X['Original Song']=(bg(A)+rays(52,44,16,120,'#5f3f8d',.5)+D('M47 78h10l3 62H44z',K)+D('M28 26C28 4 76 4 76 26V58C76 82 28 82 28 58z',Y)+D('M28 38H76M28 48H76M30 28H74M29 58H75','none',f'stroke="{K}" stroke-width="3.400"')+D('M52 9V76','none',f'stroke="{Y}" stroke-width="6"')+D('M22 42V60C22 92 82 92 82 60V42','none',f'stroke="{K}" stroke-width="3.500"'),C,['Original','Song'],20,7,133,'start')
X['Sound']=(bg(Y)+''.join(O(50,58,r,f) for r,f in ((62,G),(50,Y),(39,E),(29,C),(19,N),(8,Y))),K,['Sound'],24,7,134,'start')
X['Visual Effects']=(bg(S)+star(54,46,13,66,28,E,.1,(1,.72,1.1,.8))+star(54,46,11,42,20,Y,.4,(1,.76,1.15))+star(54,46,9,22,10,C,.2,(1,.8))+D('M10 84l16-6M4 20l12 8M96 96l-12-10','none',f'stroke="{Y}" stroke-width="2.500" stroke-linecap="round"'),C,['Visual','Effects'],20,7,134,'start')
X['Animated Short']=(bg(C)+spiral(40,54,3.2,34,3.4,S)+'<g transform="translate(74 54) rotate(38)">'+P('0,0 -6,-14 6,-14','#e9b996')+P('0,0 -2.400,-5.600 2.400,-5.600',K)+D('M-6 -14h12v-54h-12z',Y)+D('M-2 -14h4v-54h-4z',G)+D('M-6 -68h12v-8h-12z',E)+'</g>',K,['Animated','Short'],20,7,133,'start')
X['Documentary Short']=(bg(E)+D('M12 8L78 2 86 96 20 102z',C)+D('M20 18L70 13.500 71 24 21 28.500z',K)+D('M22 38l22-2M23 46l22-2M24 54l22-2M25 62l22-2M26 70l22-2M27 78l22-2','none','stroke="#8d8264" stroke-width="2.200"')+O(64,58,22,K)+O(64,58,17,'#cfe0ee')+D('M53 52l22-2M54 60l22-2M55 68l18-1.600','none',f'stroke="{K}" stroke-width="4"')+D('M79 74L96 96','none',f'stroke="{K}" stroke-width="7" stroke-linecap="round"'),C,['Documentary','Short'],19,7,133,'start')
X['Live Action Short']=(bg(S)+D('M0 62H100V140H0z',K)+'<g transform="rotate(-13 0 60)">'+D('M-4 34H112V56H-4z',C)+''.join(P(f'{k*24-6},56 {k*24+6},56 {k*24+18},34 {k*24+6},34',K) for k in range(5))+'</g>'+D('M0 62H100V78H0z',C)+''.join(P(f'{k*24-8},62 {k*24+4},62 {k*24+16},78 {k*24+4},78',K) for k in range(5))+D('M8 90H92','none','stroke="#4a5062" stroke-width="1"')+O(5,59,3,Y),C,['Live','Action Short'],20,7,133,'start')
def svg(n):
    a,f,L,z,x,y,an=X[n]; w=210 if n in('Picture','Director','Cinematography','Original Score') else 100
    t=''.join(f'<text x="{x}" y="{y-(len(L)-1-i)*z*.92:.1f}" text-anchor="{an}" font-size="{z}" fill="{f}">{l.replace("&","&amp;")}</text>' for i,l in enumerate(L))
    return f'<svg viewBox="0 0 {w} 140" aria-hidden="true">{a}{t}</svg>'
JS='const PO='+json.dumps({k:svg(k) for k in X},ensure_ascii=False)+';\n'
if __name__=='__main__':
    open('home/posters.html','w').write('<style>'+__import__('sys').modules.setdefault('home',__import__('home')).FONTS+"body{margin:10px;display:flex;flex-wrap:wrap;gap:10px;background:#111}svg{height:330px}text{font-family:'Instrument Serif';letter-spacing:-.02em}</style>"+''.join(svg(k) for k in X))
