"""Ten ways to make the reaction stickers, the same three words in each. react10/{style}-{word}.html"""
import sys,math,random,os,base64
sys.path.insert(0,'tools'); import home as H, react as A
from react import RED,CR,BK,TE,YE,IN,PK,RO,WI,SK,NV,P,pol
os.makedirs('react10',exist_ok=True)
ff=lambda n,f,w=400: f"@font-face{{font-family:{n};src:url(data:font/woff2;base64,{base64.b64encode(open(f'fonts4/{f}/package/files/{f}-latin-{w}-normal.woff2','rb').read()).decode()})}}"
FX=''.join((ff('Anton','anton'),ff('Mark','permanent-marker'),ff('Elite','special-elite'),ff('Slab','alfa-slab-one'),ff('Abril','abril-fatface'),ff('Arch','archivo-black'),ff('Ultra','ultra'),ff('Bung','bungee')))
X=lambda s,x,y,z,c,f='Fr',sp=-.045,w=800,e='': f'<text x="{x}" y="{y}" font-family="{f}" font-weight="{w}" font-size="{z}" letter-spacing="{sp*z:.1f}" text-anchor="middle" fill="{c}" {e}>{s}</text>'
DROP="M200,26 C240,104 330,176 330,262 C330,336 272,384 200,384 C128,384 70,336 70,262 C70,176 160,104 200,26 Z"
MOON="M262,40 C176,62 130,140 148,226 C164,304 236,356 318,346 C272,384 204,396 144,368 C60,330 22,236 54,152 C84,72 176,22 262,40 Z"
ML="M200,110 C178,54 112,34 70,66 C22,102 24,172 64,222 C100,268 150,300 196,350 L174,296 L214,250 L168,206 L212,162 Z"; MR="M214,104 C238,54 300,38 340,70 C384,108 378,176 340,222 C306,266 262,300 214,348 L196,300 L238,250 L192,206 L234,160 Z"
def s1(k): return {'cry':A.cry,'sleep':A.sleep,'wreck':A.wreck}[k](A.W['pt'][k])
def s2(k): # day-glow labels of the rental shop
    if k=='cry': n=22; return P('M'+' L'.join('%.1f,%.1f'%pol(200,200,190 if i%2==0 else 158,i*180/n-4) for i in range(2*n))+' Z','#ff6a13')+X('CHOREI',200,234,98,BK,'Anton',.0,400,'transform="rotate(-7 200 200)"')
    if k=='sleep': return '<rect x="14" y="98" width="372" height="204" rx="26" fill="#c6ff1a"/>'+f'<rect x="28" y="112" width="344" height="176" rx="16" fill="none" stroke="{BK}" stroke-width="5"/>'+X('DORMI',200,250,122,BK,'Anton',.01,400)
    return '<circle cx="200" cy="200" r="186" fill="#ff2e7e"/>'+f'<path d="M18,160 H382 M18,262 H382" stroke="{BK}" stroke-width="0"/>'+X('ME',200,148,100,BK,'Anton',.01,400)+X('FIM',200,336,64,BK,'Anton',.01,400)+f'<rect x="16" y="162" width="368" height="100" fill="{BK}"/>'+X('DESTRUIU',200,246,90,'#ff2e7e','Anton',.01,400)
def s3(k): # label maker: the white is raised plastic
    R={'cry':[('CHOREI',200,RED,-5,0)],'sleep':[('DORMI',200,'#1d5bd8',4,0)],'wreck':[('ME',150,BK,-4,-62),('DESTRUIU',222,BK,3,58)]}[k]; s=''
    for w,y,c,r,dx in R: z=62; wd=len(w)*43+44; s+=f'<g transform="rotate({r} 200 {y}) translate({dx if len(w)<3 else 0} 0)"><rect x="{200-wd/2}" y="{y-46}" width="{wd}" height="84" rx="3" fill="{c}"/>'+''.join(f'<text x="{200-wd/2+22+43*(i+.5)}" y="{y+19}" font-family="Jost" font-weight="600" font-size="{z}" text-anchor="middle" fill="#fff">{q}</text>' for i,q in enumerate(w))+'</g>'
    return s
def s4(k): # masking tape and a marker
    R={'cry':[('chorei',200,-4,350,0,92)],'sleep':[('dormi',200,3,318,0,98)],'wreck':[('me',142,-5,190,-70,80),('destruiu',240,2,372,0,82)]}[k]
    return ''.join(f'<g transform="rotate({r} 200 {y}) translate({dx} 0)"><rect x="{200-w/2}" y="{y-58}" width="{w}" height="106" fill="#e8cf97"/>'+X(t,200,y+28,z,'#1b1a22','Mark',-.01,400)+'</g>' for t,y,r,w,dx,z in R)
def s5(k): # pressed gold: grey is height
    b,t='#5a5a5a','#ffffff'; ring=lambda d,c: f'<path d="{d}" fill="{b}"/><path d="{d}" transform="translate(200 {c}) scale(.90) translate(-200 -{c})" fill="none" stroke="#c9c9c9" stroke-width="7"/>'
    if k=='cry': return ring(DROP,240)+X('Chorei',199,294,84,t)+'<path d="M200,92 C216,126 244,152 244,182 C244,206 224,220 200,220 C176,220 156,206 156,182 C156,152 184,126 200,92 Z" fill="#dcdcdc"/>'
    if k=='sleep':
        st='M'+' L'.join('%.1f,%.1f'%pol(200,200,188-(10 if i%2 else 0),i*5) for i in range(72))+' Z'; return f'<path d="{st}" fill="{b}"/><circle cx="200" cy="200" r="164" fill="none" stroke="#c9c9c9" stroke-width="6"/>'+X('Dormi',199,262,108,t)+'<path d="M222,66 C186,76 170,110 184,140 C194,160 220,168 244,158 C224,182 180,180 160,150 C138,114 164,62 222,66 Z" fill="#dcdcdc"/>'+''.join(P('M'+' L'.join('%.1f,%.1f'%pol(x,y,r if i%2==0 else r*.42,-90+i*36) for i in range(10))+' Z','#dcdcdc') for x,y,r in((252,104,17),(284,140,11)))+f'<path d="M110,296 H290" stroke="#c9c9c9" stroke-width="6"/>'
    h="M200,112 C178,48 104,26 56,66 C4,112 14,190 60,240 C100,284 160,320 200,372 C240,320 300,284 340,240 C386,190 396,112 344,66 C296,26 222,48 200,112 Z"; return f'<path d="{h}" fill="{b}"/><path d="{h}" transform="translate(200 200) scale(.90) translate(-200 -200)" fill="none" stroke="#c9c9c9" stroke-width="7"/>'+X('Me',198,164,64,t)+X('destruiu',198,232,80,t)+'<path d="M200,246 L180,272 L214,292 L190,318 L202,346" fill="none" stroke="#000" stroke-width="9"/>'
def s6(k): # black print on holographic foil
    if k=='cry': return P(DROP,'#cccccc')+f'<path d="{DROP}" fill="none" stroke="{BK}" stroke-width="15"/>'+X('Chorei',199,298,80,BK)+f'<path d="M112,250 C112,206 142,170 166,140" stroke="{BK}" stroke-width="9" fill="none" stroke-linecap="round"/>'
    if k=='sleep': return f'<circle cx="200" cy="200" r="182" fill="#ccc"/><circle cx="200" cy="200" r="175" fill="none" stroke="{BK}" stroke-width="14"/><path d="M246,62 C150,58 84,122 92,206 C98,276 158,326 232,318 C286,312 326,276 338,232 C306,262 246,262 214,222 C178,176 192,100 246,62 Z" fill="{BK}"/>'+X('Dormi',222,262,0.1,CR)+f'<g transform="rotate(0)">{X("Dormi",200,246,104,CR,"Fr",-.045,800,f"stroke=\'{BK}\' stroke-width=\'18\' stroke-linejoin=\'round\' paint-order=\'stroke\'")}</g>'
    return ''.join(f'<g transform="translate({dx} 0) rotate({r} 200 200)"><path d="{d}" fill="#ccc" stroke="{BK}" stroke-width="14" stroke-linejoin="round"/></g>' for d,dx,r in((ML,-10,-5),(MR,12,5)))+X('Me',199,160,78,CR,'Fr',-.05,800,f'stroke="{BK}" stroke-width="22" stroke-linejoin="round" paint-order="stroke"')+X('destruiu',199,236,88,CR,'Fr',-.05,800,f'stroke="{BK}" stroke-width="20" stroke-linejoin="round" paint-order="stroke"')
def s7(k): # letters only, and they do what they say
    if k=='cry': return X('Chorei',200,216,136,SK)
    if k=='sleep': return ''.join(f'<text font-family="Fr" font-weight="800" font-size="126" fill="{IN}" transform="translate({x} {y}) rotate({r})">{c}</text>' for c,x,y,r in(('D',4,262,-3),('o',86,264,6),('r',143,259,13),('m',184,250,22),('i',302,229,82)))+f'<path d="M8,276 H396" stroke="{RO}" stroke-width="13" stroke-linecap="round"/>'
    z="M-20,212 L70,204 L118,216 L200,202 L262,214 L330,201 L420,208"; t=X('Me',200,140,112,RED)+X('destruiu',199,246,118,RED); return f'<clipPath id="u"><path d="{z} L420,-20 H-20 Z"/></clipPath><clipPath id="d"><path d="{z} L420,420 H-20 Z"/></clipPath><g clip-path="url(#u)" transform="rotate(-2 200 200)">{t}</g><g transform="translate(-13 13) rotate(-1.6 200 240)"><g clip-path="url(#d)">{t}</g></g>'
def s8(k): # padded: drawing prints on soft vinyl
    if k=='cry': return P(DROP,'#58aefc')+X('Chorei',199,294,84,'#fff')
    if k=='sleep': return '<g fill="#ffc933">'+''.join(f'<circle cx="{x}" cy="{y}" r="{q}"/>' for x,y,q in((92,222,78),(168,150,92),(262,160,86),(318,232,70),(210,232,92),(140,256,62),(270,256,62)))+'</g>'+X('Dormi',203,222,112,IN)+''.join(f'<path d="M{x},252 q22,20 44,0" stroke="{IN}" stroke-width="8" fill="none" stroke-linecap="round"/>' for x in(130,232))
    return P(ML,'#f2304a')+P(MR,'#f2304a','transform="translate(16 6) rotate(7 210 340)"')+X('Me',112,150,50,'#fff')+X('des-',108,196,50,'#fff')+X('truiu',318,152,50,'#fff','Fr',-.045,800,'transform="rotate(7 318 152)"')
def s9(k): # stamps: two inks, engraved with lines
    c,bg={'cry':(TE,'#f7ead0'),'sleep':(IN,'#f3e6d6'),'wreck':('#a8232a','#f7ead0')}[k]; w,h=300,372; x0,y0=50,14; r=7.2; n,m=15,19; d=''
    hol=''.join(f'<circle cx="{x0+w*i/n}" cy="{y}" r="{r}"/>' for i in range(n+1) for y in(y0,y0+h))+''.join(f'<circle cx="{x}" cy="{y0+h*i/m}" r="{r}"/>' for i in range(m+1) for x in(x0,x0+w))
    sh={'cry':f'<g transform="translate(200 152) scale(.56) translate(-200 -205)"><path d="{DROP}"/></g>','sleep':f'<g transform="translate(200 152) scale(.56) translate(-180 -208)"><path d="{MOON}"/></g>','wreck':f'<g transform="translate(200 156) scale(.56) translate(-204 -200)"><path d="{ML}"/><path d="{MR}" transform="translate(14 0)"/></g>'}[k]
    L=''.join(f'<path d="M70,{y} H330" stroke="{c}" stroke-width="1.5"/>' for y in range(38,272,5)); D=''.join(f'<path d="M70,{y:.1f} q32.5,-9 65,0 t65,0 t65,0 t65,0" fill="none" stroke="{bg}" stroke-width="{1.2+2.6*max(0,(y-60)/210):.2f}"/>' for y in [44+6.4*i for i in range(37)])
    t=X('Me destruiu',199,330,52,c) if k=='wreck' else X({'cry':'Chorei','sleep':'Dormi'}[k],199,340,76,c)
    pm=f'<g fill="none" stroke="#1b1a22" stroke-width="3.6" opacity=".72" transform="translate(-4 -196) rotate(-10 300 300)"><circle cx="306" cy="300" r="52"/><circle cx="306" cy="300" r="38" stroke-width="2.4"/>'+''.join(f'<path d="M{150},{270+i*15} q14,-8 28,0 t28,0 t28,0 t20,0"/>' for i in range(5))+'</g>'
    return f'<mask id="h"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#fff"/><g fill="#000">{hol}</g></mask><clipPath id="s">{sh}</clipPath><g mask="url(#h)"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{bg}"/>{L}<g fill="{c}">{sh}</g><g clip-path="url(#s)">{D}</g><rect x="70" y="35" width="260" height="238" fill="none" stroke="{c}" stroke-width="4"/>{t}{pm}</g>'
def s10(k): # letters cut from magazines
    rn=random.Random({'cry':5,'sleep':11,'wreck':21}[k]); rows={'cry':['CHO','REI'],'sleep':['DOR','MI'],'wreck':['ME','DES','TRUIU']}[k]; s=''; Fs=['Abril','Anton','Slab','Arch','Elite','Ultra','Bung','Fr']; Cs=[(RED,CR),(CR,BK),(BK,YE),(YE,BK),(TE,CR),('#fff','#d8242f'),(PK,WI),(SK,NV),(NV,PK),('#e9e2d4',IN)]; rn.shuffle(Fs); rn.shuffle(Cs); j=0
    hh={2:168,3:128}[len(rows)]; y=200-hh*len(rows)/2
    for row in rows:
        ws=[rn.uniform(.82,1.12)*(0.62 if q=='I' else 1)*min(hh*.94,372/len(row)) for q in row]; x=200-sum(ws)/2+6
        for q,w in zip(row,ws):
            f=Fs[j%8]; b,c=Cs[j%10]; j+=1; a=rn.uniform(-8,8); H_=hh*rn.uniform(.90,1.05); pts=[(x-3+rn.uniform(-5,4),y+rn.uniform(-3,8)),(x+w+rn.uniform(-3,6),y+rn.uniform(-5,7)),(x+w+rn.uniform(-4,5),y+H_+rn.uniform(-7,4)),(x-3+rn.uniform(-4,5),y+H_+rn.uniform(-6,5))]; cx,cy=x+w/2,y+H_/2; d='M'+' L'.join('%.1f,%.1f'%p for p in pts)+' Z'; z=(.78 if q=='M' else 1)*min(H_*.92,w*(1.12 if f not in('Ultra','Bung','Arch') else .96)*(1.5 if q=='I' else 1)); low=rn.random()<.35 and q not in 'IM'
            s+=f'<g transform="rotate({a:.1f} {cx:.1f} {cy:.1f})"><path d="{d}" transform="translate(3 5)" fill="#000" opacity=".30"/>{P(d,b)}'+(f'<clipPath id="c{j}"><path d="{d}"/></clipPath><g clip-path="url(#c{j})">'+''.join(f'<circle cx="{x-5+u*9+(v%2)*4.5:.1f}" cy="{y-5+v*8:.1f}" r="{1+2.3*v/20:.1f}" fill="{c}" opacity=".28"/>' for u in range(int(w/9)+3) for v in range(int(H_/8)+3))+'</g>' if j%3==0 else '')+X(q.lower() if low else q,round(cx,1),round(cy+z*(.36 if not low else .30),1),round(z,1),c,f,0,800 if f=='Fr' else 400)+'</g>'; x+=w
        y+=hh
    return s
S=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10]
if __name__=='__main__':
    for i,f in enumerate(S):
        for k in('cry','sleep','wreck'): open(f'react10/{i+1:02d}-{k}.html','w').write(f'<!doctype html><meta charset="utf8"><style>{H.FONTS}{FX}body{{margin:0;background:transparent}}svg{{display:block}}</style><svg width="440" height="440" viewBox="-20 -20 440 440">{f(k)}</svg>')
