"""The story picture in the look of the movie page: the picture melts into the movie's colour; with and without the tape. → story/p-*.html"""
import sys,json,os,re,base64,io,inspect; sys.path.insert(0,'tools')
import films as F,home as H,motif as MO
from PIL import Image
FM=json.load(open('home/films-map.json')); R='file://'+os.getcwd()+'/'; os.makedirs('story/a',exist_ok=True)
exec(inspect.getsource(F.art).replace('def art','def big').replace('(860,round(860*','(1700,round(1700*').replace('wd*2.5','wd*5').replace('ht*2.5','ht*5'),F.__dict__); big=F.big
def get(f):
    if f=='The Odyssey':
        import newhome as N; Image.open(N.P[f]).convert('RGB').save('story/a/odyssey.jpg',quality=96)
        w='sea'; am='#ffcf8a'; return dict(s='odyssey',bg='#8c370a',am=am,cr='#fef7ee',rgb='140,55,10',tex=MO.tex(w,am),ts='64px 32px',ic=MO.icon(w,am,24,1.5),lw=300,by='A film by Christopher Nolan',day=0)
    v=FM[f]; w=json.load(open(f'out/films/words-{v[3]}.json'))[v[0]]; r=dict(w['root']); p,b,lg,*_=big(f); p.save(f'story/a/{v[0]}.jpg',quality=96); L=F.CACHE[f]['L'] if hasattr(F,'CACHE') else json.load(open('films/cache.json'))[f]['L']; lg=F.letters(f,lg,L); d=dict(s=v[0],**r)
    if lg:
        g=Image.open(io.BytesIO(base64.b64decode(lg[0].split(',')[1]))).convert('RGBA')
        if f=='Dune: Part Three': # the flare leaves crumbs in the E: soften and sharpen the edge again
            from PIL import ImageFilter as IF; a=g.getchannel('A'); w0,h0=g.size; cl=lambda u,k,m:u.resize((u.width*2,u.height*2),Image.LANCZOS).filter(IF.MedianFilter(k)).filter(IF.GaussianBlur(m)).point(lambda q:max(0,min(255,round((q-88)*3.2)))).resize(u.size,Image.LANCZOS); cut=round(h0*.72); t_=cl(a.crop((0,0,w0,cut)),5,2.4); z_=cl(a.crop((0,cut,w0,h0)),3,1.2); a=Image.new('L',(w0,h0)); a.paste(t_,(0,0)); a.paste(z_,(0,cut)); g=Image.new('RGBA',g.size,(45,20,8)); g.putalpha(a)
        g.save(f'story/a/{v[0]}-l.png'); d['lw']=min(300,lg[1]*.92)
    else: d['ty']=F.title(f); d['lw']=300
    m=re.search(r'class="by">(.*?)</p>',json.dumps(w,ensure_ascii=False).replace('\\"','"')); d['by']=m and m[1] or ''; d['day']=L.get('light'); return d
import math
SP=lambda cx,cy,r,i=.47,a=0:' '.join(f'{cx+(r if k%2==0 else r*i)*math.sin(k*math.pi/5+a):.2f},{cy-(r if k%2==0 else r*i)*math.cos(k*math.pi/5+a):.2f}' for k in range(10))
def row(v,w,r,col,empty=1,gap=None):
    "flat stars cut from paper; what is missing stays as a thin line"
    g=gap or (w-2*r)/4; o=f'<svg width="{w}" height="{2*r+4}" viewBox="0 0 {w} {2*r+4}" style="display:block;overflow:visible">'
    for i in range(5):
        x,y=r+i*g,r+3; p=SP(x,y,r)
        if i+1<=v: o+=f'<polygon points="{p}" fill="{col}" stroke="{col}" stroke-width="{r*.10}" stroke-linejoin="round"/>'
        else:
            o+=f'<polygon points="{p}" fill="none" stroke="{col}" stroke-opacity=".5" stroke-width="1.2" stroke-linejoin="round"/>' if empty else ''
            if v>i: o+=f'<clipPath id="h{i}"><rect x="0" y="0" width="{x}" height="200"/></clipPath><polygon clip-path="url(#h{i})" points="{p}" fill="{col}" stroke="{col}" stroke-width="{r*.10}" stroke-linejoin="round"/>'
    return o+'</svg>'
def shade(c,k): return '#%02x%02x%02x'%tuple(max(0,min(255,round(int(c[i:i+2],16)*k))) for i in(1,3,5))
DUNE='<svg viewBox="0 0 300 62" width="300" style="display:block;margin-top:14px" fill="none" stroke="#2d1408" stroke-width="3.3"><path d="M4 4h10a15 15 0 0 1 0 30H4M96 4v15a15 15 0 0 0 30 0V4M176 36V19a15 15 0 0 1 30 0v17M296 4h-12a15 15 0 0 0 0 30h12M277 19h19"/><text x="150" y="59" text-anchor="middle" fill="#2d1408" stroke="none" style="font:500 11px Jost;letter-spacing:.42em">PART THREE</text></svg>'
def paperstars(v,w,r,col,line):
    "stars cut out of paper, lying on the page with one hard shadow; a half is torn"
    g=(w-2*r)/4; h=2*r+10; o=f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display:block;overflow:visible"><defs><filter id="pp" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" seed="4" result="n"/><feDiffuseLighting in="n" lighting-color="#fff" surfaceScale=".55" result="l"><feDistantLight azimuth="235" elevation="62"/></feDiffuseLighting><feComposite in="l" in2="SourceGraphic" operator="in" result="t"/><feBlend in="SourceGraphic" in2="t" mode="multiply"/></filter></defs>'
    for i in range(5):
        x,y=r+i*g,r+4; a=(-.06,.05,-.03,.07,-.05)[i]; p=SP(x,y,r,.5,a); full=i+1<=v; half=not full and v>i; J=f'stroke-width="{r*.13}" stroke-linejoin="round"'
        if not full: o+=f'<polygon points="{p}" fill="none" stroke="{line}" stroke-opacity=".62" stroke-width="1.4" stroke-linejoin="round" stroke-dasharray="1 4.2" stroke-linecap="round"/>'
        if full or half:
            z=' '.join(f'L{x+(1.6 if k%2 else -1.4)+.6*math.sin(k*2.3):.1f} {k*r*.16:.1f}' for k in range(1,17)); cp=f'<clipPath id="c{i}"><path d="M-20 -9H{x}{z}V200H-20Z"/></clipPath>' if half else ''; cl=f'clip-path="url(#c{i})"' if half else ''
            o+=f'{cp}<g {cl}><polygon points="{p}" transform="translate(2.2 3)" fill="#000" stroke="#000" {J} opacity=".26"/></g><g {cl}><g filter="url(#pp)"><polygon points="{p}" fill="{col}" stroke="{col}" {J}/></g></g>'
    return o+'</svg>'
def ticket(v,w,c,ink):
    "a cinema ticket with its stub: every star is punched out, the page shows through; the stub carries the number"
    h=106; sw=78; mw=w-sw; r=21.5; g=(mw-26-2*r)/4; x0=15+r; y=h/2; te=''.join(f'<circle cx="{4+i*8}" cy="{q}" r="2.8"/>' for i in range(int(w/8)+1) for q in(0,h)); cut='';dot=''
    for i in range(5):
        x=x0+i*g; p=SP(x,y+1.5,r)
        if i+1<=v: cut+=f'<polygon points="{p}" stroke="#000" stroke-width="2.4" stroke-linejoin="round"/>'
        else:
            dot+=f'<polygon points="{p}" fill="none" stroke="{ink}" stroke-opacity=".6" stroke-width="1.4" stroke-dasharray=".1 3.6" stroke-linecap="round" stroke-linejoin="round"/>'
            if v>i: cut+=f'<clipPath id="t{i}"><rect width="{x}" height="{h}"/></clipPath><polygon clip-path="url(#t{i})" points="{p}" stroke="#000" stroke-width="2.4" stroke-linejoin="round"/>'
    n=str(int(v)) if v>=1 else ''; nn=f'<text x="{mw+sw/2+1}" y="{h/2+(22 if v%1 else 26)}" text-anchor="middle" fill="{ink}" style="font:400 {64 if v%1 else 78}px \'Instrument Serif\';letter-spacing:-.04em">{n}'+(f'<tspan style="font-size:31px" dy="-18">½</tspan>' if v%1 else '')+'</text>'
    return f'''<svg class="tk" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs><mask id="m"><rect width="{w}" height="{h}" fill="#fff"/><g fill="#000">{te}<circle cx="0" cy="{y}" r="10"/><circle cx="{w}" cy="{y}" r="10"/><circle cx="{mw}" cy="0" r="7"/><circle cx="{mw}" cy="{h}" r="7"/>{cut}</g></mask><filter id="g" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="4" seed="7" result="n"/><feDiffuseLighting in="n" lighting-color="#fff" surfaceScale=".42"><feDistantLight azimuth="235" elevation="62"/></feDiffuseLighting></filter><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".16"/></linearGradient></defs><g style="filter:drop-shadow(0 1px 1px rgba(20,5,0,.35)) drop-shadow(0 10px 12px rgba(20,5,0,.42))"><g mask="url(#m)"><rect width="{w}" height="{h}" fill="{c}"/><rect width="{w}" height="{h}" filter="url(#g)" style="mix-blend-mode:multiply" opacity=".8"/><rect width="{w}" height="{h}" fill="url(#lg)"/><rect x="7" y="9" width="{mw-14}" height="{h-18}" fill="none" stroke="{ink}" stroke-opacity=".35"/><rect x="{mw+7}" y="9" width="{sw-14}" height="{h-18}" fill="none" stroke="{ink}" stroke-opacity=".35"/>{nn}</g></g><path d="M{mw} 11V{h-10}" stroke="{ink}" stroke-opacity=".75" stroke-width="1.8" stroke-dasharray=".1 5" stroke-linecap="round"/>{dot}</svg>'''
STILL={'Dune: Part Three':.635,'Tangles':.545}; FR={'The Odyssey':(1.17,-56)}
def page(n,f,v,kind,tape):
    d=get(f) if f not in G else G[f]; s=d['s']; am=d['am']
    if f in STILL and f not in G: b=Image.open(f'films/b/{F.ID[f]}').convert('RGB'); w=round(b.height*.72); x=min(max(0,round(b.width*STILL[f]-w/2)),b.width-w); b.crop((x,0,x+w,b.height)).save(f'story/a/{s}.jpg',quality=96)
    G[f]=d; ph,py=FR.get(f,(1,0)); im=Image.open(f'story/a/{s}.jpg'); PW=360*ph; H_=PW*im.height/im.width; day=d.get('day'); pc='#fbd795' if s=='odyssey' else '#fff1d6' if not day else am; ink=shade(d['bg'],.72) if not day else d['bg']; f0=(405 if kind=='n' else 395) if not tape else (385 if kind=='n' else 360); f0-=50 if day and not tape else 0
    lg=DUNE if f.startswith('Dune') else f'<img class="lg" src="{R}story/a/{s}-l.{"svg" if s=="odyssey" else "png"}" style="width:{d["lw"]}px">' if 'ty' not in d else f'<div class="ty">{d["ty"]}</div>'
    b=f'''<div class="im" style="background-image:url({R}story/a/{s}.jpg);background-size:{PW}px auto;background-position:50% {py}px;height:{H_+py:.0f}px"></div><div class="fd"></div><div class="tx"></div>'''
    orn=f'<div class="or"><i></i><span></span><i></i></div>'; st=paperstars(v,312,29,pc if not day else am,am)
    if tape: b+=f'<img class="vh" src="{R}s3/v-{s}-{kind}.png">'+(f'<div class="sr">{st}</div>' if kind=='n' else f'<div class="tt rot">{ticket(v,316,pc,ink)}</div>')
    else: b+=f'<div class="co"><p class="by">{d["by"]}</p>{lg}{orn}'+(f'<div class="sx">{st}</div>' if kind=='n' else f'<div class="tx2">{ticket(v,312,pc,ink)}</div>')+'</div>'
    css=H.FONTS+f'''*{{box-sizing:border-box;margin:0}}body{{width:360px;height:640px;overflow:hidden;position:relative;background:{d["bg"]};color:{d["cr"]};font-family:Jost,sans-serif;-webkit-font-smoothing:antialiased}}.im{{position:absolute;left:0;top:0;width:360px;background-repeat:no-repeat;{"filter:blur(1.6px) brightness(.86);transform:scale(1.03)" if tape else ""}}}
.fd{{position:absolute;inset:0;background:linear-gradient(180deg,transparent {f0-190}px,rgba({d["rgb"]},.10) {f0-130}px,rgba({d["rgb"]},.38) {f0-70}px,rgba({d["rgb"]},.78) {f0-15}px,rgba({d["rgb"]},.97) {f0+35}px,rgb({d["rgb"]}) {f0+60}px)}}.tx{{position:absolute;inset:0;background-image:{d["tex"]};background-size:{d["ts"]};opacity:.2;-webkit-mask:linear-gradient(transparent {f0-40}px,#000 {f0+70}px)}}
.co{{position:absolute;left:0;right:0;bottom:{96 if kind=='n' else 74}px;text-align:center;display:flex;flex-direction:column;align-items:center}}.by{{font:400 12.5px/18px Jost;letter-spacing:.14em;text-transform:uppercase}}.lg{{margin-top:12px;display:block}}.ty{{font:300 44px/44px Fr,serif;letter-spacing:-.04em;margin-top:8px;padding:0 24px;text-wrap:balance}}.ty strong{{font-weight:800}}.ty small{{display:block;font-size:24px;line-height:28px}}
.or{{display:flex;align-items:center;gap:14px;width:312px;margin-top:20px}}.or i{{flex:1;height:1px;background:{am};opacity:.5}}.or span{{width:25px;height:25px;background:{d["ic"]} center/25px no-repeat}}.sx{{margin-top:20px}}.tx2{{margin-top:18px}}.tk{{display:block;overflow:visible}}
.vh{{position:absolute;left:0;top:{-8 if kind=='n' else -30}px;width:360px;height:640px;{"filter:drop-shadow(0 18px 20px rgba(12,3,0,.5))" if kind=='t' else ""}}}.sr{{position:absolute;left:24px;bottom:78px}}.rot{{position:absolute;left:22px;bottom:84px;transform:rotate(-4deg)}}
.gr{{position:absolute;inset:0;pointer-events:none;mix-blend-mode:overlay;opacity:.2;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='240' height='240'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 1.100 -.2'/%3E%3C/filter%3E%3Crect width='240' height='240' filter='url(%23n)'/%3E%3C/svg%3E")}}'''
    open(f'story/{n}.html','w').write(f'<!DOCTYPE html><meta charset="utf-8"><style>{css}</style><body>{b}<div class="gr"></div></body>')
G={}
if __name__=='__main__':
    page('p1','The Odyssey',4,'n',0); page('p2','The Odyssey',4,'t',0); page('p3','The Odyssey',4,'n',1); page('p4','The Odyssey',4,'t',1)
    page('p5','You Can See Everything',4.5,'n',0); page('p6','Dune: Part Three',3,'t',0); page('p7','NAZA',5,'n',1); page('p8','Tangles',3.5,'t',1)
