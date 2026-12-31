"Movies: a video rental shop. Shelves of tapes by genre, a tapped tape comes off the shelf and turns to show its front"
import sys,json,os,hashlib,math,colorsys; sys.path.insert(0,'tools')
import home as H,newhome as N,extra as E,motif as MO,details as DT
G=json.load(open('home/genres.json'))
SH=lambda c:c.endswith('Short')
F={}
for c in N.D:
    for k in 'pro':
        for i,x in enumerate(c[k]):
            f=F.setdefault(x['f'],{'p':[],'r':[],'o':[]}); f[k].append(['Best Picture' if c['c']=='Picture' else c['c'],x.get('n') or '',1 if x.get('w') else 0])
def kind(f,v):
    g=G.get(f,'').lower(); cs=[c for c,*_ in v['p']+v['r']+v['o']]
    if any(SH(c) for c in cs+[c for c,*_ in v['o']]): return ['Shorts']
    o=[]
    if 'Animated Feature' in cs or 'animated' in g: o.append('Animated')
    if 'Documentary Feature' in cs or 'documentary' in g: o.append('Documentary')
    for w,n in (('comedy','Comedy'),('drama','Drama'),('thriller','Thriller'),('horror','Horror'),('science','Sci-fi and epic'),('epic','Sci-fi and epic'),('monster','Sci-fi and epic'),('fantasy','Sci-fi and epic'),('roman','Romance')):
        if w in g and n not in o: o.append(n)
    return o
rel={x[2]:x for x in E.HOM}; rel.update({x[2]:x for x in E.CIN}); mood={}
for m,v in E.M.items():
    for f,w in v['films']: mood.setdefault(f,[w,[]])[1].append(m)
MON={'Jan':'January','Feb':'February','Mar':'March'}
def look(f,g,cs):
    w=MO.world([G.get(f) or ('Animated' if 'Anim' in ' '.join(cs) else 'Documentary' if 'Docu' in ' '.join(cs) else 'Drama')])
    if f=='The Odyssey': w='sea'
    if f=='The Debut': w='stage'
    p=N.P.get(f) or 'posters/'+hashlib.md5(f.encode()).hexdigest()[:10]; h_=int(hashlib.md5(f.encode()).hexdigest()[:4],16)/65535; bg,am='#3a1210','#ffc97a'
    hx=lambda h,l,s:'#%02x%02x%02x'%tuple(round(v*255) for v in colorsys.hls_to_rgb(h,l,s))
    if os.path.exists(p):
        k=[colorsys.rgb_to_hls(*[int(x[i:i+2],16)/255 for i in(1,3,5)]) for x in MO.swatches(p,6)]; h_,l_,s_=max(k,key=lambda a:a[2]*(1-abs(2*a[1]-1))); bg=hx(h_,.17,min(.62,max(.32,s_))); am=hx(h_ if .03<h_<.2 else .11,.72,.9)
    else: bg=hx(h_,.17,.4)
    t=MO.W[w]['tex']; return [bg,am,MO.tex(w,am),'%dpx %dpx'%(t[0],t[1])]
NE={DT.F[k]['t']:int(DT.F[k]['ne']) for k in 'od'} if not H.NW.NOM else {}
L=[]
for f,v in F.items():
    d=rel.get(f); m=mood.get(f); when=''
    if d: when=(('Early ' if d[0]=='early' else (d[0][0].upper()+d[0][1:]+' ') if d[0] and not d[0].isdigit() else '')+MON[d[1]]+(' '+d[0] if d[0].isdigit() else '')) 
    L.append({'f':f,'g':G.get(f,''),'k':kind(f,v),'p':v['p'],'r':v['r'],'o':v['o'],'n':NE.get(f,len(v['p'])),'d':[when,d[3]] if d else 0,'m':m or 0,'l':0})
L.sort(key=lambda x:(-x['n'],-len(x['r']),x['f']))

import base64,io
from PIL import Image
AIS=[('Most expected','new'),('Drama','Drama'),('Comedy','Comedy'),('Thriller and horror','Thriller'),('Sci-fi and epic','Sci-fi and epic'),('Animated','Animated'),('Documentary','Documentary'),('Shorts','Shorts')]
PRI=['Shorts','Animated','Documentary','Horror','Sci-fi and epic','Romance','Thriller','Comedy','Drama']
b64=lambda p,t='webp':f'data:image/{t};base64,'+base64.b64encode(open(p,'rb').read()).decode()
SC=json.load(open('vhs/scenes.json'))  # the cut-paper scene, colours and lettering size of every shelf
css="""#app,.scr{background:#17110f}#app{--nv:#17110f}.scr{position:absolute;inset:0;overflow:hidden auto;padding:0}.wall{position:relative}.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);margin:0}
.fdw{background:#e23b1e;padding:14px 20px 0}.fd{height:52px;display:flex;align-items:center;gap:10px;border-bottom:3px solid #fff1d6;color:#fff1d6}.fd input{flex:1;min-width:0;height:48px;border:0;background:none;font:400 17px Jost,sans-serif;color:inherit;outline:0;-webkit-appearance:none}.fd input::placeholder{color:#fff1d6;opacity:1}.fd:focus-within{border-color:#f8b93d}.fd button{width:44px;height:44px;display:flex;align-items:center;justify-content:flex-end}.fd [hidden]{display:none}
.ai{position:relative;overflow:hidden;background:var(--b);color:var(--n);padding-top:26px}.sg{position:relative;z-index:1}.sg h2{margin:0 20px;width:max-content;font-family:Fr,serif;font-weight:800;line-height:.86;letter-spacing:-.045em;white-space:nowrap}.sg span{position:absolute;left:20px;top:calc(100% + 10px);font:500 16px/22px Jost,sans-serif}
.pz{position:relative;height:140px}.pz svg{position:absolute;left:0;top:0;width:390px;height:330px;overflow:visible}.pz .q{filter:drop-shadow(3px 4px 0 rgba(0,0,0,.24))}.pz.no{height:56px}
.un{position:relative;z-index:1}.rw{display:flex;align-items:flex-end;gap:1px;height:334px;padding:0 18px;overflow:auto hidden;scrollbar-width:none;-webkit-overflow-scrolling:touch;overscroll-behavior-x:contain}.rw::-webkit-scrollbar{display:none}
.tp{flex:none;display:block;padding:0;height:330px;position:relative;transition:transform .18s ease-out}.tp img{display:block;height:330px;width:100%;box-shadow:6px 0 0 -1px rgba(0,0,0,.26);pointer-events:none}.tp:active{transform:translateY(-7px)}.tp.out img{visibility:hidden}.tp:focus-visible{outline:3px solid var(--n);outline-offset:2px;z-index:2}
.fl[hidden]{display:none}.fl{position:relative;padding:26px 20px 130px;background:#17110f;color:#fff1d6;font:400 16px/24px Jost,sans-serif}
.no0{padding:26px 24px 60px;color:#fff6e2;font-size:16px;line-height:24px}.no0 b{display:block;font:400 30px/34px Fr,serif;margin-bottom:4px}
.pl{position:absolute;inset:0;z-index:8;visibility:hidden;pointer-events:none}.pl.in{visibility:visible;pointer-events:auto}.dim{position:absolute;inset:0;background:rgba(23,17,15,.94);opacity:0;transition:opacity .28s}.pl.in.go .dim{opacity:1}.pl .x{position:absolute;right:16px;top:36px;width:44px;height:44px;border-radius:22px;background:#fff1d6;color:#17110f;display:flex;align-items:center;justify-content:center;z-index:3}
.bx0{position:absolute;left:0;right:0;top:calc(50% - 88px - var(--h)/2);height:var(--h);perspective:1500px;display:block;touch-action:none}.bx{position:absolute;left:50%;top:0;width:calc(var(--h)*.63);height:100%;margin-left:calc(var(--h)*-.63/2 + var(--d)*.36);transform-style:preserve-3d;will-change:transform}.bx>*{position:absolute;top:0;height:100%;backface-visibility:hidden;-webkit-backface-visibility:hidden}.fr{left:0;width:100%;overflow:hidden;border-radius:0 3px 3px 0;transform:translateZ(calc(var(--d)/2));background:var(--bg)}.fr img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .2s}.fr img.ok{opacity:1}.fr:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(255,255,255,.28),rgba(255,255,255,0) 5%,rgba(0,0,0,.12) 6%,transparent 9%),linear-gradient(115deg,transparent 40%,rgba(255,255,255,.13) 50%,transparent 60%);box-shadow:inset 0 0 0 1px rgba(255,255,255,.14)}.si{left:50%;width:var(--d);margin-left:calc(var(--d)/-2);transform:rotateY(-90deg) translateZ(calc(var(--h)*.315))}.si img{display:block;width:100%;height:100%}
.sd0{position:absolute;left:22%;right:14%;bottom:-26px;height:34px;background:radial-gradient(closest-side,rgba(0,0,0,.75),transparent)}
.pi{position:absolute;left:24px;right:24px;top:calc(50% - 88px + var(--h)/2 + 30px);color:#fff6e2;opacity:0;transform:translateY(14px);transition:opacity .2s,transform .3s cubic-bezier(.22,1,.36,1)}.pl.go .pi{opacity:1;transform:none}.pi h2{margin:0;font:300 34px/36px Fr,serif;letter-spacing:-.02em;text-wrap:balance}.pi h2 strong{font-weight:800}.pi p{margin:4px 0 0;font:400 16px/22px Jost,sans-serif;color:#fff1d6}.pi .op{display:flex;align-items:center;justify-content:center;height:52px;margin-top:16px;border-radius:0;background:#f8b93d;color:#17110f;font:500 17px/52px Jost,sans-serif}
@media (prefers-reduced-motion:reduce){.dim,.pi,.tp{transition:none}}"""
js_=r"""
let cur='',btn=null,busy=0;const $=i=>document.getElementById(i),pl=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/’/g,"'").toLowerCase(),calm=matchMedia('(prefers-reduced-motion:reduce)').matches,nom=n=>n+(n==1?' expected nomination':' expected nominations');
const wh=t=>{const a=t.split(' '),b=a.pop();return (a.length?esc(a.join(' '))+' ':'')+'<strong>'+esc(b)+'</strong>'},byF={};L.forEach(x=>byF[x.f]=x);
const tape=f=>{const x=byF[f],w=Math.round(x.w*.75);return `<button class="tp" data-f="${esc(f)}" style="width:${w}px" aria-label="${esc(f)}${x.n?', '+nom(x.n):''}"><img src="${SP[f]}" width="${w}" height="330" alt="" decoding="async"></button>`};
const aisle=(t,fs)=>{const c=SC[t]||{b:'#e23b1e',n:'#fff1d6',h:esc(t),fs:112};return `<section class="ai" data-c="${c.b}" style="--b:${c.b};--n:${c.n}"><div class="sg"><h2 style="font-size:${c.fs}px">${c.h}</h2><span>${fs.length} tape${fs.length==1?'':'s'}</span></div><div class="pz${c.z?'':' no'}">${c.z?`<svg viewBox="0 0 390 330" aria-hidden="true"><g transform="translate(0 ${c.y})">${c.z}</g></svg>`:''}</div><div class="un"><div class="rw">${fs.map(tape).join('')}</div></div></section>`};
// the strip behind the clock (outside this page) takes the colour of the sheet that is at the top, or the dark behind a tape in the hand
const hue=()=>{let c='#e23b1e';if(cur)c='#17110f';else for(const a of document.querySelectorAll('.ai,.fl'))if(a.offsetTop<=$('s').scrollTop+24)c=a.dataset.c||'#17110f';document.body.dataset.c=c};$('s').addEventListener('scroll',()=>hue(),{passive:true});
$('cl').innerHTML=X;const ALL=AIS.map(a=>aisle(a[0],a[1])).join('');$('g').innerHTML=ALL;hue();
$('qq').oninput=()=>{const s=pl($('qq').value.trim());$('cl').hidden=!s;document.querySelector('.fl').hidden=!!s;if(!s){$('g').innerHTML=ALL;hue();return}const l=L.filter(x=>pl(x.f+' '+x.d+' '+x.c.join(' ')+' '+x.q).includes(s)).map(x=>x.f);$('g').innerHTML=l.length?aisle('Found',l):'<div class="no0"><b>Not on the shelves</b>Try a shorter word, or the name of an actor or director.</div>';hue()};
$('cl').onclick=e=>{e.preventDefault();$('qq').value='';$('qq').oninput();$('qq').focus()};$('qq').onkeydown=e=>{if(e.key=='Enter')e.target.blur()};
// the front of a box comes from the film's own pictures, asked for as soon as a finger lands on the tape
const CO={},ask=f=>{if(CO[f]||!PG[f])return;const m=/^film-(.+)$/.exec(PG[f]);if(m&&parent!==window)parent.postMessage({oscarsCover:m[1]},'*')};Object.assign(CO,FRONT);
addEventListener('message',e=>{const d=e.data;if(!d||!d.oscarsCover||!d.img)return;const f=Object.keys(PG).find(k=>PG[k]==='film-'+d.oscarsCover);CO[f]=d.img;if(cur===f)front(f)});
const P=$('pl'),front=f=>{const i=P.querySelector('.fr img');if(!i||!CO[f]||i.src)return;i.src=CO[f];const ok=()=>i.classList.add('ok');i.decode?i.decode().then(ok,ok):i.onload=ok};
const REST='rotateY(27deg) rotateZ(-.6deg)',EA='cubic-bezier(.22,1,.36,1)';
function build(f){const x=byF[f],h=Math.min(410,Math.max(300,P.clientHeight-390)),d=Math.round(x.w*h/440),href=PG[f]?PG[f]+'.dc.html':'';cur=f;P.style.setProperty('--h',h+'px');P.style.setProperty('--d',d+'px');
P.innerHTML=`<div class="dim"></div><${href?'a href="'+href+'"':'div'} class="bx0" aria-label="Open ${esc(f)}" draggable="false"><span class="bx" style="--bg:${x.bg}"><span class="fr"><img alt="" draggable="false"></span><span class="si"><img src="${SP[f]}" alt="" draggable="false"></span></span></${href?'a':'div'}><div class="pi"><h2>${wh(f)}</h2><p>${[x.g,x.t].filter(Boolean).map(esc).join(', ')}${x.n?'<br>'+nom(x.n):''}</p>${href?`<a class="op" href="${href}">Open movie</a>`:''}</div><button class="x" aria-label="Put the tape back">${X}</button>`;ask(f);front(f);P.querySelector('.x').onclick=away;P.querySelector('.dim').onclick=away;return P.querySelector('.bx')}
// where the tape stands on the shelf, seen from the middle of the box
const slot=(b,bx)=>{const r=b.getBoundingClientRect(),q=bx.parentNode.getBoundingClientRect(),h=q.height,cx=q.left+q.width/2+parseFloat(getComputedStyle(bx).marginLeft)+bx.offsetWidth/2,s=r.height/h;return `translate3d(${(r.left+r.width/2-cx).toFixed(1)}px,${(r.top+r.height/2-q.top-h/2).toFixed(1)}px,0) scale(${s.toFixed(4)}) rotateY(90deg)`};
function pull(b){if(busy||cur)return;btn=b;const bx=build(b.dataset.f);P.classList.add('in');P.setAttribute('aria-hidden','false');hue();bx.style.transform=REST;const from=slot(b,bx);P.getBoundingClientRect();P.classList.add('go');b.classList.add('out');P.querySelector('.x').focus({preventScroll:true});if(calm||!bx.animate)return;busy=1;const end=()=>{busy=0};bx.animate([{transform:from,easing:'cubic-bezier(.4,0,.5,1)'},{transform:from.replace(/translate3d\(([^,]+),([^,]+)px/,(m,x,y)=>`translate3d(${x},${(+y-26).toFixed(1)}px`),offset:.2,easing:EA},{transform:REST}],{duration:680}).onfinish=end;setTimeout(end,760)}
function away(){if(!cur||busy)return;const bx=P.querySelector('.bx'),b=btn,done=()=>{if(!busy)return;busy=0;b.classList.remove('out');P.classList.remove('in');P.innerHTML='';cur='';b.focus({preventScroll:true})};busy=1;P.classList.remove('go');P.setAttribute('aria-hidden','true');{const k=cur;cur='';hue();cur=k}if(calm||!bx.animate)return done();bx.animate([{transform:REST},{transform:slot(b,bx)}],{duration:360,easing:'cubic-bezier(.4,0,.2,1)',fill:'forwards'}).onfinish=done;setTimeout(done,460)}
// a swipe on the tape in the hand takes the next one from the same shelf
function next(s){const n=s>0?btn.nextElementSibling:btn.previousElementSibling;if(busy||!n)return;busy=1;const o=P.querySelector('.bx'),w=n.offsetLeft-n.parentNode.clientWidth/2+n.offsetWidth/2;const sw=()=>{btn.classList.remove('out');btn=n;n.classList.add('out');n.parentNode.scrollLeft=w;const bx=build(n.dataset.f);bx.style.transform=REST;const end=()=>{busy=0};if(calm||!bx.animate)return end();bx.animate([{transform:`translate3d(${s*330}px,0,0) rotateY(${s>0?70:-20}deg)`},{transform:REST}],{duration:380,easing:EA}).onfinish=end;setTimeout(end,440)};if(calm||!o.animate)return sw();o.animate([{transform:REST},{transform:`translate3d(${-s*330}px,0,0) rotateY(${s>0?-20:70}deg)`}],{duration:170,easing:'cubic-bezier(.5,0,1,.6)',fill:'forwards'}).onfinish=sw}
$('g').addEventListener('pointerdown',e=>{const b=e.target.closest('.tp');if(b)ask(b.dataset.f)});$('g').addEventListener('click',e=>{const b=e.target.closest('.tp');if(b)pull(b)});
let x0=null,mv=0;P.addEventListener('pointerdown',e=>{x0=e.clientX;mv=0});P.addEventListener('pointermove',e=>{if(x0!==null&&Math.abs(e.clientX-x0)>14)mv=e.clientX-x0});addEventListener('pointerup',()=>{if(x0!==null&&Math.abs(mv)>34)next(mv<0?1:-1);x0=null});P.addEventListener('pointercancel',()=>{x0=null});P.addEventListener('click',e=>{if(Math.abs(mv)>14&&e.target.closest('a')){e.preventDefault();e.stopPropagation();mv=0}},true);P.addEventListener('dragstart',e=>e.preventDefault());
addEventListener('keydown',e=>{if(!cur)return;if(e.key==='Escape')away();if(e.key==='ArrowRight')next(1);if(e.key==='ArrowLeft')next(-1)});
"""
if __name__=='__main__':
    SPI=json.load(open('vhs/sp.json')); META=json.load(open('films/meta.json')); SHO=json.load(open('films/shorts.json')); import re
    def tm(f):
        m=(META.get(f) or {}).get('runtime') or (SHO.get(f) or {}).get('min') or ''; n=int(re.sub(r'\D','',str(m)) or 0); return '' if not n else f'{n//60}h {n%60}m'.replace(' 0m','') if n>=60 else f'{n} minutes'
    R=[]
    for x in L:
        s=SPI.get(x['f']); assert s,('no tape for',x['f']); m=META.get(x['f']) or {}
        R.append(dict(f=x['f'],g=x['g'] or ('Short film' if 'Shorts' in x['k'] else ''),n=x['n'],k=x['k'],w=s['w'],bg=s['bg'],t=tm(x['f']),d=', '.join(m.get('director') or [(SHO.get(x['f']) or {}).get('dir','')]),c=(m.get('cast') or [])[:6],q=' '.join(y[1] for y in x['p']+x['r']+x['o'])))
    one=lambda x:{'Horror':'Thriller','Romance':'Drama'}.get(next((p for p in PRI if p in x['k']),'Drama'),next((p for p in PRI if p in x['k']),'Drama'))
    A=[]
    for t,k in AIS:
        l=[x['f'] for x in R if (x['n']>1 if k=='new' else one(x)==k)]
        if l: A.append([t,l])
    assert {f for t,l in A[1:] for f in l}=={x['f'] for x in R}
    SP={x['f']:b64(f"vhs/sp/{SPI[x['f']]['sl']}.webp") for x in R}; FRONT={f:b64('vhs/front-'+SPI[f]['sl']+'.webp') for f in('The Odyssey','The Debut')}
    ns=sum('Shorts' in x['k'] for x in R)
    body='<div class="scr aisles" id="s"><div class="wall"><h1 class="vh">All movies</h1><div class="fdw"><label class="fd"><svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="10.500" cy="10.500" r="6.500"/><path d="M15.500 15.500L21 21"/></svg><input id="qq" type="text" inputmode="search" enterkeyhint="search" autocomplete="off" autocorrect="off" spellcheck="false" placeholder="Find a movie or a person" aria-label="Find a movie or a person"><button id="cl" aria-label="Clear" hidden></button></label></div><div id="g"></div><div class="fl">'+f'{len(R)-ns} movies and {ns} shorts'+'</div></div></div>'+H.nav('Movies')+'<div class="pl" id="pl" role="dialog" aria-hidden="true" aria-label="Tape"></div>'
    for x in R: x['k']=0
    js='const L=%s,AIS=%s,SP=%s,FRONT=%s,SC=%s;'%tuple(json.dumps(v,ensure_ascii=False) for v in(R,A,SP,FRONT,SC))+js_
    p=H.page(css,body,js,'Movies',{x['f'] for x in L}); k=dict(H.IMG); i=p.index(',IMG=')+5; q,e=json.JSONDecoder().raw_decode(p[i:]); p=p[:i]+'{}'+p[i+e:]
    open('home/movies.html','w').write(p); print([(t,len(l)) for t,l in A],round(len(p)/1e6,2),'MB')
