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
.fdw{background:#e23b1e;padding:calc(14px + var(--ut,0px)) 20px 0}.fd{height:52px;display:flex;align-items:center;gap:10px;border-bottom:3px solid #fff1d6;color:#fff1d6}.fd input{flex:1;min-width:0;height:48px;border:0;background:none;font:400 17px Jost,sans-serif;color:inherit;outline:0;-webkit-appearance:none}.fd input::placeholder{color:#fff1d6;opacity:1}.fd:focus-within{border-color:#f8b93d}.fd button{width:44px;height:44px;display:flex;align-items:center;justify-content:flex-end}.fd [hidden]{display:none}
.ai{position:relative;overflow:hidden;background:var(--b);color:var(--n);padding-top:26px}.sg{position:relative;z-index:1}.sg h2{margin:0 20px;width:max-content;font-family:Fr,serif;font-weight:800;line-height:.86;letter-spacing:-.045em;white-space:nowrap}.sg span{position:absolute;left:20px;top:calc(100% + 10px);font:500 16px/22px Jost,sans-serif}
.pz{position:relative;height:140px}.pz svg{position:absolute;left:0;top:0;width:390px;height:330px;overflow:visible}.pz .q{filter:drop-shadow(3px 4px 0 rgba(0,0,0,.24))}.pz.no{height:56px}
.un{position:relative;z-index:1}.rw{display:flex;align-items:flex-end;gap:1px;height:334px;padding:0 18px;overflow:auto hidden;scrollbar-width:none;-webkit-overflow-scrolling:touch;overscroll-behavior-x:contain}.rw::-webkit-scrollbar{display:none}
.tp{flex:none;display:block;padding:0;height:330px;position:relative;transition:transform .18s ease-out}.tp img{display:block;height:330px;width:100%;box-shadow:6px 0 0 -1px rgba(0,0,0,.26);pointer-events:none}.tp:active{transform:translateY(-7px)}.tp.out img{visibility:hidden}.tp:focus-visible{outline:3px solid var(--n);outline-offset:2px;z-index:2}
.fl[hidden]{display:none}.fl{position:relative;padding:26px 20px 130px;background:#17110f;color:#fff1d6;font:400 16px/24px Jost,sans-serif}
.no0{padding:26px 24px 60px;color:#fff6e2;font-size:16px;line-height:24px}.no0 b{display:block;font:400 30px/34px Fr,serif;margin-bottom:4px}
.pl{position:absolute;inset:0;z-index:8;visibility:hidden;pointer-events:none;overflow:hidden;touch-action:none}.pl.in{visibility:visible;pointer-events:auto}.sl{position:absolute;inset:0;pointer-events:none}.sl>*{position:absolute}.pg{inset:0;will-change:transform}.pg>*{position:absolute}.cl{inset:0;background:var(--a)}.sl:not(.me) .pg{transform:translate3d(120%,0,0)}.cv .me .cl,.cv .x{opacity:var(--o,1)}.cv .me .nm,.cv .me .pi{opacity:var(--t,1)}.lo{position:absolute;left:0;right:0;bottom:0;height:46%;background:var(--e);clip-path:polygon(0 27%,100% 0,100% 100%,0 100%)}
.nm{left:20px;top:calc(58px + var(--ut,0px)*.9);margin:0;color:var(--e);font-family:Fr,serif;font-weight:800;line-height:.84;letter-spacing:-.045em;white-space:nowrap}
.pl .x{position:absolute;right:14px;top:calc(14px + var(--ut,0px));width:44px;height:44px;border-radius:22px;background:#fff1d6;color:#17110f;display:flex;align-items:center;justify-content:center;z-index:9}
.bx0{left:0;right:0;top:var(--bt);height:var(--h);perspective:1500px;display:block;pointer-events:none;-webkit-tap-highlight-color:transparent}.sl.me .bx0,.sl.me .op{pointer-events:auto}.bx{position:absolute;left:50%;top:0;width:calc(var(--h)*.63);height:100%;margin-left:calc(var(--h)*-.63/2 + var(--d)*.36);transform-style:preserve-3d;will-change:transform}.bx>*{position:absolute;top:0;height:100%;backface-visibility:hidden;-webkit-backface-visibility:hidden}.fr{left:0;width:100%;overflow:hidden;border-radius:0 3px 3px 0;transform:translateZ(calc(var(--d)/2));background:var(--bg)}.fr img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .2s}.fr img.ok{opacity:1}.fr:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(255,255,255,.28),rgba(255,255,255,0) 5%,rgba(0,0,0,.12) 6%,transparent 9%),linear-gradient(115deg,transparent 40%,rgba(255,255,255,.13) 50%,transparent 60%);box-shadow:inset 0 0 0 1px rgba(255,255,255,.14)}.si{left:50%;width:var(--d);margin-left:calc(var(--d)/-2);transform:rotateY(-90deg) translateZ(calc(var(--h)*.315))}.si img{display:block;width:100%;height:100%}
.pi{left:20px;right:20px;bottom:calc(26px + var(--sb,0px));display:flex;align-items:flex-end;justify-content:space-between;gap:16px;color:var(--k)}.pi p{margin:0;font:500 16px/23px Jost,sans-serif;min-width:0}.pi .op{flex:none;height:54px;padding:0 24px;background:var(--k);color:var(--e);font:500 17px/54px Jost,sans-serif}
@media (prefers-reduced-motion:reduce){.tp{transition:none!important}}"""
js_=r"""
let cur='',btn=null,busy=0,S3=[];const $=i=>document.getElementById(i),pl=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/’/g,"'").toLowerCase(),calm=matchMedia('(prefers-reduced-motion:reduce)').matches,nom=n=>n+(n==1?' expected nomination':' expected nominations');
const wh=t=>{const a=t.split(' '),b=a.pop();return (a.length?esc(a.join(' '))+' ':'')+'<strong>'+esc(b)+'</strong>'},byF={};L.forEach(x=>byF[x.f]=x);
const tape=f=>{const x=byF[f],w=Math.round(x.w*.75);return `<button class="tp" data-f="${esc(f)}" style="width:${w}px" aria-label="${esc(f)}${x.n?', '+nom(x.n):''}"><img src="${SP[f]}" width="${w}" height="330" alt="" decoding="async"></button>`};
const aisle=(t,fs)=>{const c=SC[t]||{b:'#e23b1e',n:'#fff1d6',h:esc(t),fs:112};return `<section class="ai" data-c="${c.b}" style="--b:${c.b};--n:${c.n}"><div class="sg"><h2 style="font-size:${c.fs}px">${c.h}</h2><span>${fs.length} tape${fs.length==1?'':'s'}</span></div><div class="pz${c.z?'':' no'}">${c.z?`<svg viewBox="0 0 390 330" aria-hidden="true"><g transform="translate(0 ${c.y})">${c.z}</g></svg>`:''}</div><div class="un"><div class="rw">${fs.map(tape).join('')}</div></div></section>`};
// the strip behind the clock (outside this page) takes the colour of the sheet that is at the top, or the dark behind a tape in the hand
const hue=()=>{let c='#e23b1e';if(cur)c=byF[cur].bgc;else for(const a of document.querySelectorAll('.ai,.fl'))if(a.offsetTop<=$('s').scrollTop+24)c=a.dataset.c||'#17110f';document.body.dataset.c=c;let m=document.querySelector('.ai');for(const a of document.querySelectorAll('.ai'))if(a.offsetTop<=$('s').scrollTop+$('s').clientHeight*.56)m=a;const v=document.querySelector('nav').style,q=m?getComputedStyle(m):0;v.setProperty('--nb',q?q.getPropertyValue('--b'):'#17110f');v.setProperty('--ni',q?q.getPropertyValue('--n'):'#fff1d6')};$('s').addEventListener('scroll',()=>hue(),{passive:true});
$('cl').innerHTML=X;const ALL=AIS.map(a=>aisle(a[0],a[1])).join('');$('g').innerHTML=ALL;hue();
$('qq').oninput=()=>{const s=pl($('qq').value.trim());$('cl').hidden=!s;document.querySelector('.fl').hidden=!!s;if(!s){$('g').innerHTML=ALL;hue();return}const l=L.filter(x=>pl(x.f+' '+x.d+' '+x.c.join(' ')+' '+x.q).includes(s)).map(x=>x.f);$('g').innerHTML=l.length?aisle('Found',l):'<div class="no0"><b>Not on the shelves</b>Try a shorter word, or the name of an actor or director.</div>';hue()};
$('cl').onclick=e=>{e.preventDefault();$('qq').value='';$('qq').oninput();$('qq').focus()};$('qq').onkeydown=e=>{if(e.key=='Enter')e.target.blur()};
// the front of a box comes from the film's own pictures, asked for as soon as a finger lands on the tape
const CO={},ask=f=>{if(CO[f]||!PG[f])return;const m=/^film-(.+)$/.exec(PG[f]);if(m&&parent!==window)parent.postMessage({oscarsCover:m[1]},'*')};Object.assign(CO,FRONT);
addEventListener('message',e=>{const d=e.data;if(!d||!d.oscarsCover||!d.img)return;const f=Object.keys(PG).find(k=>PG[k]==='film-'+d.oscarsCover);CO[f]=d.img;front(f)});
const P=$('pl'),front=f=>S3.forEach(o=>{if(!o||o.f!==f||!CO[f])return;const i=o.el.querySelector('.fr img');if(i.src)return;i.src=CO[f];const ok=()=>i.classList.add('ok');i.decode?i.decode().then(ok,ok):i.onload=ok});
const REST='rotateY(27deg) rotateZ(-.6deg)',EA='cubic-bezier(.22,1,.36,1)',GAP=312;
// the name as big as it goes in the space above the box, on one to four lines
const mt=document.createElement('canvas').getContext('2d');
function big(t,W,H){mt.font='800 100px Fr';const w=t.split(' '),wd=l=>mt.measureText(l).width-l.length*4.5;let best=null;const go=(i,l)=>{if(l.length>4)return;if(i===w.length){const z=Math.min(W/Math.max(...l.map(wd))*100,H/(l.length*.84),170);if(!best||z>best.z+.5)best={z,l:l.slice()};return}go(i+1,[...l,w[i]]);if(l.length)go(i+1,[...l.slice(0,-1),l[l.length-1]+' '+w[i]])};if(w.length>9)return{z:34,l:[t]};go(0,[]);return best}
let G={};const size=()=>{const H=P.clientHeight,u=(parseFloat(document.documentElement.style.getPropertyValue('--ut'))||0)*.9,h=Math.min(420,Math.max(280,H-352-u));G={h,bt:H-h-150,nh:H-h-150-58-u+h*.05};P.style.setProperty('--h',h+'px');P.style.setProperty('--bt',G.bt+'px')};
// one movie: its two sheets of paper, its name, its box, its facts
function slide(b){if(!b)return null;const f=b.dataset.f,x=byF[f],href=PG[f]?PG[f]+'.dc.html':'',n=big(f,(P.clientWidth||390)-40,G.nh),el=document.createElement('div'),tag=href?'a':'div';el.className='sl';el.style.cssText=`--a:${x.bgc};--e:${x.acc};--k:${x.ink};--d:${Math.round(x.w*G.h/440)}px`;
el.innerHTML=`<div class="pg"><div class="cl"><i class="lo"></i></div><h2 class="nm" style="font-size:${n.z.toFixed(1)}px">${n.l.map(esc).join('<br>')}</h2><div class="pi"><p>${[x.g,x.t,x.n?nom(x.n):''].filter(Boolean).map(esc).join('<br>')}</p>${href?`<a class="op" href="${href}">Open movie</a>`:''}</div></div><${tag} ${href?'href="'+href+'"':''} class="bx0" tabindex="-1" aria-label="Open ${esc(f)}" draggable="false"><span class="bx" style="--bg:${x.bg}"><span class="fr"><img alt="" draggable="false"></span><span class="si"><img src="${SP[f]}" alt="" draggable="false"></span></span></${tag}>`;ask(f);return{f,b,el,bx:el.querySelector('.bx'),pg:el.querySelector('.pg')}}
// p: how far the finger has carried the row, 1 is one whole movie
let pos=0;const put=p=>{pos=p;S3.forEach((o,i)=>{if(!o)return;const k=i-1+p,a=Math.abs(k),t=Math.max(-1,Math.min(1,k));o.bx.style.transform=`translate3d(${(k*GAP).toFixed(1)}px,0,0) rotateY(${(27-t*16).toFixed(2)}deg) rotateZ(-.6deg)`;o.pg.style.transform=k?`translate3d(${(k*100).toFixed(2)}%,0,0)`:'none'})};
function deal(b){btn=b;cur=b.dataset.f;const old=S3,keep=q=>q&&old.find(o=>o&&o.b===q);S3=[b.previousElementSibling,b,b.nextElementSibling].map(q=>keep(q)||slide(q));old.forEach(o=>{if(o&&!S3.includes(o))o.el.remove()});const x=P.querySelector('.x');S3.forEach((o,i)=>{if(!o)return;o.el.classList.toggle('me',i===1);o.el.style.zIndex=i===1?1:2;o.el.toggleAttribute('inert',i!==1);if(!o.el.parentNode)P.insertBefore(o.el,x);front(o.f)});put(0);hue();P.setAttribute('aria-label',cur)}
// where the tape stands on the shelf, seen from the middle of the box
const slot=(b,bx)=>{const r=b.getBoundingClientRect(),q=bx.parentNode.getBoundingClientRect(),h=q.height,cx=q.left+q.width/2+parseFloat(getComputedStyle(bx).marginLeft)+bx.offsetWidth/2,s=r.height/h;return `translate3d(${(r.left+r.width/2-cx).toFixed(1)}px,${(r.top+r.height/2-q.top-h/2).toFixed(1)}px,0) scale(${s.toFixed(4)}) rotateY(90deg)`};
const CEN='translate3d(0px,0px,0) '+REST;
const PS=s=>{const m=/translate3d\((-?[\d.]+)px, ?(-?[\d.]+)px/.exec(s);return[+m[1],+m[2]]};
function pull(b){if(busy||cur)return;P.innerHTML='<button class="x" aria-label="Put the tape back">'+X+'</button>';const x=P.querySelector('.x');x.onclick=away;P.classList.remove('cv');P.classList.add('in');size();S3=[];deal(b);const o=S3[1],bx=o.bx,from=slot(b,bx);P.setAttribute('aria-hidden','false');b.classList.add('out');x.focus({preventScroll:true});if(calm||!bx.animate)return;busy=1;const end=()=>{busy=0};
o.pg.animate([{opacity:0},{opacity:1}],{duration:170,easing:'ease-out'});o.pg.querySelectorAll('.nm,.pi').forEach(q=>q.animate([{opacity:0,transform:'translateY(14px)'},{opacity:1,transform:'none'}],{duration:300,delay:150,easing:EA,fill:'backwards'}));o.pg.querySelector('.lo').animate([{transform:'translateY(40%)'},{transform:'none'}],{duration:460,easing:EA});x.animate([{opacity:0},{opacity:1}],{duration:200,delay:150,fill:'backwards'});
S3.forEach((n,i)=>{if(n&&i!==1)n.bx.parentNode.animate([{transform:`translateX(${(i-1)*90}px)`},{transform:'none'}],{duration:420,delay:170,easing:EA,fill:'backwards'})});
bx.animate([{transform:from},{transform:CEN}],{duration:520,easing:'cubic-bezier(.3,.7,.2,1)'}).onfinish=end;setTimeout(end,600)}
// how far the tape has been carried: the shelf shows through the sheet, the tape gets a little smaller
let at0=CEN;const carry=(dx,dy)=>{const d=Math.max(dx,dy),q=Math.min(1,d/300),o=S3[1];P.classList.add('cv');P.style.setProperty('--o',(1-Math.max(0,q-.12)*.8).toFixed(3));P.style.setProperty('--t',Math.max(0,1-q*5).toFixed(3));at0=`translate3d(${dx.toFixed(1)}px, ${dy.toFixed(1)}px,0) scale(${(1-q*.22).toFixed(4)}) ${REST}`;o.bx.style.transform=at0;S3.forEach((n,i)=>{if(n&&i!==1)n.bx.parentNode.style.transform=`translateX(${((i-1)*q*90).toFixed(1)}px)`})};
const free=()=>{P.classList.remove('cv');P.style.removeProperty('--o');P.style.removeProperty('--t');at0=CEN;S3.forEach(n=>{if(n)n.bx.parentNode.style.transform=''})};
function back0(){const a=at0,o=S3[1],op=+P.style.getPropertyValue('--o')||1,tx=+(P.style.getPropertyValue('--t')||1),side=S3.map(n=>n&&n.bx.parentNode.style.transform);free();put(0);if(calm||!o.bx.animate||a===CEN)return;o.bx.animate([{transform:a},{transform:`translate3d(0px, 0px,0) scale(1) ${REST}`}],{duration:280,easing:EA});o.pg.querySelector('.cl').animate([{opacity:op},{opacity:1}],{duration:200});o.pg.querySelectorAll('.nm,.pi').forEach(q=>q.animate([{opacity:tx},{opacity:1}],{duration:200}));S3.forEach((n,i)=>{if(n&&i!==1)n.bx.parentNode.animate([{transform:side[i]||'none'},{transform:'none'}],{duration:280,easing:EA})})}
function away(){if(!cur||busy)return;settle();const o=S3[1],bx=o.bx,b=btn,a=at0,op=+P.style.getPropertyValue('--o')||1,tx=+(P.style.getPropertyValue('--t')||1),bx0=bx.style.transform;bx.style.transform='none';const to=slot(b,bx);bx.style.transform=bx0;const done=()=>{if(!busy)return;busy=0;b.classList.remove('out');P.classList.remove('in');free();P.innerHTML='';S3=[];b.focus({preventScroll:true})};busy=1;cur='';hue();P.setAttribute('aria-hidden','true');if(calm||!bx.animate)return done();
const K={duration:360,easing:'cubic-bezier(.3,.1,.2,1)',fill:'forwards'},[ax0,ay0]=PS(a),sc=+(/scale\(([\d.]+)/.exec(a)||[0,1])[1];o.pg.querySelector('.cl').animate([{opacity:op},{opacity:0}],{duration:240,easing:'ease-out',fill:'forwards'});o.pg.querySelectorAll('.nm,.pi').forEach(q=>q.animate([{opacity:tx},{opacity:0}],{duration:80,fill:'forwards'}));P.querySelector('.x').animate([{opacity:op},{opacity:0}],{duration:120,fill:'forwards'});S3.forEach((n,i)=>{if(n&&i!==1)n.bx.parentNode.animate([{transform:n.bx.parentNode.style.transform||'none'},{transform:`translateX(${(i-1)*110}px)`}],{duration:180,easing:'ease-out',fill:'forwards'})});
bx.animate([{transform:`translate3d(${ax0}px,${ay0}px,0) scale(${sc}) rotateZ(-.6deg) rotateY(27deg)`},{transform:to.replace('rotateY','rotateZ(0deg) rotateY')}],K).onfinish=done;setTimeout(done,460)}
// the row follows the finger; letting go carries it to the next movie or back. A new touch finishes the move at once
let fin=null,raf=0;const settle=()=>{if(fin){const k=fin;fin=null;cancelAnimationFrame(raf);k()}};
function slideTo(to){const from=pos,D=to-from,v=calm?0:vx/GAP,ms=calm||!D?0:Math.max(220,Math.min(420,v*D>0?Math.abs(3*D/v):380));fin=()=>{vx=0;if(to){const n=S3[1-to];btn.classList.remove('out');n.b.classList.add('out');n.b.parentNode.scrollLeft=n.b.offsetLeft-n.b.parentNode.clientWidth/2+n.b.offsetWidth/2;deal(n.b)}else put(0);P.classList.remove('mv')};P.classList.add('mv');let t0=0;const st=n=>{if(!fin)return;if(!t0)t0=n-16;const q=ms?Math.min(1,(n-t0)/ms):1,e=1-Math.pow(1-q,3);put(from+D*e);q<1?raf=requestAnimationFrame(st):settle()};st(performance.now())}
const next=s=>{if(busy||!cur)return;settle();if(S3[1+s])slideTo(-s)};
$('g').addEventListener('pointerdown',e=>{const b=e.target.closest('.tp');if(b)ask(b.dataset.f)});$('g').addEventListener('click',e=>{const b=e.target.closest('.tp');if(b)pull(b)});
let y0=0,ax='',dy=0,vy=0,ly=0,x0=null,mv=0,vx=0,lx=0,lt=0;P.addEventListener('pointerdown',e=>{mv=0;if(busy||e.target.closest('.x,.op'))return;settle();x0=lx=e.clientX;y0=ly=e.clientY;ax=e.clientX<40?'e':'';dy=vy=0;lt=e.timeStamp;mv=vx=0;P.classList.add('mv')});addEventListener('pointermove',e=>{if(x0===null)return;const qx=e.clientX-x0,qy=e.clientY-y0;if(ax==='e'){if(qx>8&&qx>qy)ax='b';else if(Math.max(Math.abs(qx),qy)>8)ax='';else return}if(ax==='b'){const t=e.timeStamp-lt;if(t>0){{const g=Math.exp(-t/45);vy=g*vy+(1-g)*(e.clientX-lx)/t}lx=e.clientX;lt=e.timeStamp}dy=Math.max(0,qx);carry(dy,0);return}if(!ax&&qy>9&&qy>Math.abs(qx)*1.2)ax='y';else if(!ax&&Math.abs(qx)>5)ax='x';if(ax==='y'){const t=e.timeStamp-lt;if(t>0){{const g=Math.exp(-t/45);vy=g*vy+(1-g)*(e.clientY-ly)/t}ly=e.clientY;lt=e.timeStamp}dy=Math.max(0,qy);carry(0,dy);return}mv=qx;const d=e.timeStamp-lt;if(d>0){{const g=Math.exp(-d/45);vx=g*vx+(1-g)*(e.clientX-lx)/d}lx=e.clientX;lt=e.timeStamp}let p=mv/GAP;if(p>0&&!S3[0]||p<0&&!S3[2])p*=.22;put(Math.max(-1,Math.min(1,p)))});
// a tap straight after a swipe gets no click from the browser: the buttons answer when the finger lifts
let tb=null,own=0;P.addEventListener('pointerdown',e=>{const t=e.target.closest('.x,.op,.bx0');tb=t&&e.isPrimary?[t,e.clientX,e.clientY]:null},true);P.addEventListener('pointerup',e=>{const t=tb;tb=null;if(!t||Math.hypot(e.clientX-t[1],e.clientY-t[2])>10||!t[0].isConnected)return;setTimeout(()=>{if(!cur)return;mv=0;t[0].click();own=Date.now()})});P.addEventListener('click',e=>{if(e.isTrusted&&e.detail&&Date.now()-own<500){e.preventDefault();e.stopImmediatePropagation()}},true);
const up=()=>{if(x0===null)return;x0=null;if(ax==='y'||ax==='b'){P.classList.remove('mv');mv=99;if(dy>90||dy>24&&vy>.45)away();else back0();return}const s=mv<0?1:-1,go=S3[1+s]&&(Math.abs(mv)>GAP*.28||Math.abs(mv)>16&&Math.abs(vx)>.35&&vx*mv>0);if(Math.abs(mv)<2)return P.classList.remove('mv');slideTo(go?-s:0)};addEventListener('pointerup',up);addEventListener('pointercancel',up);P.addEventListener('click',e=>{if(Math.abs(mv)>10){e.preventDefault();e.stopPropagation();mv=0}},true);P.addEventListener('dragstart',e=>e.preventDefault());addEventListener('resize',()=>{if(cur&&!busy){settle();size();const b=btn;S3.forEach(o=>o&&o.el.remove());S3=[];deal(b)}});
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
    WO={}; [WO.update(json.load(open(f'out/films/words-{i}.json'))) for i in range(8)]
    def lm(h): return sum(k*(int(h[i:i+2],16)/255)**2.2 for k,i in((.2126,1),(.7152,3),(.0722,5)))
    def cr(a,b): a,b=sorted((lm(a),lm(b))); return (b+.05)/(a+.05)
    for x in R:
        w=WO.get(SPI[x['f']]['sl']); a,e={'The Odyssey':('#8a2a12','#f6b562'),'The Debut':('#9c1426','#f7d38f')}.get(x['f']) or (w['bg'],w['root']['am'])
        if cr(a,e)<3: e=max(('#fff1d6','#17110f'),key=lambda c:cr(a,c))
        x.update(bgc=a,acc=e,ink=max(('#17110f','#fff1d6'),key=lambda c:cr(e,c)))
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
