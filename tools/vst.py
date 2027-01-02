"""Reactions as the stickers of old rental tapes (after the two pictures of spines the user sent): vst/{name}.html"""
import sys,math,random,base64
sys.path.insert(0,'tools'); from react import pol
BK,RD,WH,KR,PR='#211d1e','#d01f2b','#f4f0e4','#c8a977','#4a4a86'
ff=lambda n,f,w: f"@font-face{{font-family:{n};src:url(data:font/woff2;base64,{base64.b64encode(open(f'fonts4/{f}/package/files/{f}-latin-{w}-normal.woff2','rb').read()).decode()})}}"
FX=''.join((ff('Nar','archivo-narrow',500),ff('NarB','archivo-narrow',700),ff('Arc','archivo',900),ff('ArcM','archivo',500),ff('Osw','oswald',500),ff('OswB','oswald',700),ff('Dot','doto',900),ff('Cour','courier-prime',700),ff('Pen','covered-by-your-grace',400),ff('Vcr','vt323',400),ff('Ant','anton',400),ff('Ult','ultra',400),ff('Abr','abril-fatface',400)))
X=lambda s,x,y,z,c,f,a='middle',e='': f'<text x="{x}" y="{y}" font-family="{f}" font-size="{z}" text-anchor="{a}" fill="{c}" {e}>{s}</text>'
J=lambda s,x0,x1,y,z,c,f,e='': f'<text x="{x0}" y="{y}" font-family="{f}" font-size="{z}" fill="{c}" textLength="{x1-x0}" lengthAdjust="spacingAndGlyphs" {e}>{s}</text>' # set to measure, as labels are
R=lambda x,y,w,h,c,r=0,e='': f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {e}/>'
star=lambda x,y,r,k=.382: 'M'+' L'.join('%.1f,%.1f'%pol(x,y,r if i%2==0 else r*k,-90+i*36) for i in range(10))+' Z'
def chorei(): return R(62,36,276,328,WH,24)+J('BE',92,148,92,54,BK,'Nar')+J('KIND',92,202,148,54,BK,'Nar')+J('PLEASE',92,262,204,54,BK,'Nar')+J('REWATCH',88,312,322,112,BK,'OswB')
def duasvezes():
    def lab(c,a,b,k): # price gun: wavy sides, cuts against swapping
        d='M6,0 H274 '+' '.join(f'q{10 if i%2 else -10},7.5 0,15' for i in range(8))+' H6 '+' '.join(f'q{10 if i%2 else -10},-7.5 0,-15' for i in range(8))+' Z'; return f'<g transform="{k}"><path d="{d}" transform="translate(3 5)" opacity=".3"/><path d="{d}" fill="{c}"/>{a}<path d="M62,6 L104,52 M104,6 L62,52 M176,68 L218,114 M218,68 L176,114" stroke="#8d887c" stroke-width="1.8" opacity=".8"/>{b}</g>'
    return lab('#efece2',J('SEEN',22,160,56,60,PR,'Dot'),J('01',190,256,104,60,PR,'Dot'),'translate(34 92) rotate(-7)')+lab('#f8f6ee',J('SEEN',20,170,58,66,PR,'Dot'),J('TWICE',20,182,112,62,PR,'Dot')+J('02',204,262,110,56,PR,'Dot'),'translate(76 184) rotate(4)')
def dormi():
    rn=random.Random(4); y=238; b=''
    while y<352: h=rn.choice((2,2,3,4,6)); b+=R(134,y,132,h,BK); y+=h+rn.choice((2,3,3,5))
    lo=f'<clipPath id="z"><path d="M146,30 H254 Q276,30 276,52 V82 Q276,104 254,104 H146 Q124,104 124,82 V52 Q124,30 146,30 Z"/></clipPath><mask id="q"><rect width="400" height="400" fill="#fff"/>'+J('SLOW',130,270,90,62,'#000','Arc')+f'</mask><g clip-path="url(#z)"><g mask="url(#q)">'+''.join(R(120,30+i*8,160,5.2,BK) for i in range(10))+'</g></g>'
    return R(102,8,196,384,KR,16)+lo+J('SLOW',124,276,164,70,BK,'Dot',f'stroke="{BK}" stroke-width="1.6"')+J('BURN',124,276,212,56,BK,'Dot')+b+J('0 47120 00',134,266,378,24,BK,'Dot')
def oscar(): return f'<path d="{star(200,214,212,.45)}" fill="#8c8c8c"/><g fill="#000">'+X('OSCAR',200,204,58,'#000','Cour')+X('WORTHY',200,256,50,'#000','Cour')+'</g>'
def uau(): return R(14,104,372,192,'#f2d22c')+R(14,104,372,12,BK)+R(14,284,372,12,BK)+R(74,140,252,120,BK)+R(79,145,242,110,RD)+R(85,151,230,98,'none',0,f'stroke="{WH}" stroke-width="5"')+J('CULT',98,302,232,86,WH,'Arc')+f'<path d="M96,218 H304" stroke="{RD}" stroke-width="3.5"/>'
def rialto(): return f'<circle cx="200" cy="200" r="182" fill="{RD}"/>'+J('VERY',112,288,176,86,WH,'Arc')+J('FUNNY',52,348,272,96,WH,'Arc')
def obra():
    n=26; d=''.join(('M' if i==0 else 'L')+'%.1f,%.1f '%pol(200,200,190 if i%2==0 else 172,i*180/n) for i in range(2*n))+'Z'; dots=''.join('<circle cx="%.1f" cy="%.1f" r="4.6" fill="#fff"/>'%pol(200,200,154,a) for a in range(0,360,9)); return f'<path d="{d}" fill="#808080"/>{dots}<circle cx="200" cy="200" r="138" fill="none" stroke="#fff" stroke-width="5"/>'+J('MASTER',82,318,202,62,'#000','Ult')+J('PIECE',94,306,262,62,'#000','Ult')+f'<path d="{star(200,112,24,.42)}" fill="#000"/>'
def sempal(): return R(40,52,320,296,'#f0aebe',6)+''.join(f'<circle cx="{40+4+i*7+(j%2)*3.5}" cy="{52+4+j*6}" r="1.5" fill="#e27f98" opacity=".55"/>' for i in range(45) for j in range(49))+J('Hi-Fi Stereo',86,314,98,36,BK,'ArcM')+f'<path d="M150,116 H250 V192 H214 L190,216 V192 H150 Z M166,132 V176 H234 V132 Z" fill="{BK}" fill-rule="evenodd"/>'+X('®',270,136,26,BK,'ArcM')+J('NO',128,272,262,50,BK,'Arc')+J('WORDS',74,326,318,58,BK,'Arc')
def destruiu(): return f'<clipPath id="k"><rect x="4" y="84" width="392" height="232" rx="12"/></clipPath><g clip-path="url(#k)">'+R(4,84,392,232,WH)+R(4,84,392,14,'#d8312a')+R(4,98,392,11,'#ee7d23')+R(4,109,392,9,'#f4bd2e')+X('T-120',24,147,26,BK,'Arc','start')+X('HI-FI STEREO',376,147,20,BK,'Arc','end')+f'<path d="M24,216 H376 M24,262 H376" stroke="{BK}" stroke-width="2"/>'+X('devastating',200,211,78,'#2a3fa8','Pen','middle','transform="rotate(-1.4 200 211)"')+X('DO NOT ERASE',24,298,25,BK,'OswB','start')+X('VHS',376,299,32,BK,'Arc','end')+'</g>'
def pulei():
    st=''.join(f'<path d="M{x},42 h32 l-26,44 h-32 Z" fill="{BK}"/>' for x in range(10,440,58)); sb=st.replace(',42 h32',',314 h32'); return f'<clipPath id="y"><rect x="18" y="42" width="364" height="316" rx="10"/></clipPath><g clip-path="url(#y)">'+R(18,42,364,316,'#f6cf1f')+st+sb+R(18,86,364,5,BK)+R(18,309,364,5,BK)+J('WARNING',42,358,176,82,BK,'OswB')+J('INTENSE',42,358,282,88,RD,'Arc')+'</g>'
def supere(): return f'<clipPath id="o"><rect x="18" y="84" width="364" height="232" rx="18"/></clipPath><g clip-path="url(#o)">'+R(18,84,364,232,'#ff6d1c')+J('OVER',42,358,190,106,BK,'Ant')+R(18,206,364,110,BK)+J('RATED',42,358,302,100,'#ff6d1c','Ant')+'</g>'
def nada():
    T=J('WEIRD',52,348,262,190,'#fff','Vcr'); rows=[(0,148,0),(148,176,0),(176,188,14),(188,214,0),(214,226,-20),(226,236,11),(236,400,0)]; rn=random.Random(3)
    return f'<clipPath id="tv"><path d="M44,56 Q200,38 356,56 Q378,58 380,84 Q392,200 380,316 Q378,342 356,344 Q200,362 44,344 Q22,342 20,316 Q8,200 20,84 Q22,58 44,56 Z"/></clipPath><g clip-path="url(#tv)">'+R(0,0,400,400,'#2335c4')+''.join(f'<clipPath id="r{i}"><rect x="-40" y="{a}" width="480" height="{b-a}"/></clipPath><g clip-path="url(#r{i})"><g transform="translate({d} 0)">{T}</g></g>' for i,(a,b,d) in enumerate(rows))+''.join(R(rn.uniform(0,380),rn.choice((181,186,252,257,330))+rn.uniform(-3,6),rn.uniform(6,44),2.6,'#fff',0,f'opacity="{rn.uniform(.4,.95):.2f}"') for _ in range(64))+X('PLAY ►',56,98,40,'#fff','Vcr','start')+X('00:47:12',346,98,40,'#fff','Vcr','end')+''.join(R(0,y,400,1.4,'#0c1670',0,'opacity=".35"') for y in range(40,360,5))+'</g>'
N=dict(chorei=chorei,destruiu=destruiu,dormi=dormi,oscar=oscar,uau=uau,duasvezes=duasvezes,rialto=rialto,obra=obra,sempal=sempal,pulei=pulei,supere=supere,nada=nada)
if __name__=='__main__':
    for k,f in N.items(): open(f'vst/{k}.html','w').write(f'<!doctype html><meta charset="utf8"><style>{FX}body{{margin:0;background:transparent}}svg{{display:block}}</style><svg width="440" height="440" viewBox="-20 -20 440 440">{f()}</svg>')
