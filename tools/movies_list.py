"Movies: a cinema marquee over a wall of posters; every film opens on its own ticket"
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
bulb=lambda x,y:f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4"/>'
def ring(x0,y0,x1,y1,n1,n2):
    o=''
    for i in range(n1+1): o+=bulb(x0+(x1-x0)*i/n1,y0)+bulb(x0+(x1-x0)*i/n1,y1)
    for i in range(1,n2): o+=bulb(x0,y0+(y1-y0)*i/n2)+bulb(x1,y0+(y1-y0)*i/n2)
    return o
fan=''.join(f'<path d="M195 124L{195+190*math.cos(math.pi*(1+k/22)):.1f} {124+190*math.sin(math.pi*(1+k/22)):.1f}L{195+190*math.cos(math.pi*(1+(k+1)/22)):.1f} {124+190*math.sin(math.pi*(1+(k+1)/22)):.1f}z" fill="{"#d9b45c" if k%2 else "#174c40"}"/>' for k in range(22))
sign=f'''<svg class="sg" viewBox="0 0 390 312" width="390" height="312" aria-hidden="true"><defs><clipPath id="fc"><path d="M82 124a113 100 0 0 1 226 0z"/></clipPath><radialGradient id="gl"><stop stop-color="#ffe6a1" stop-opacity=".55"/><stop offset="1" stop-color="#ffe6a1" stop-opacity="0"/></radialGradient><linearGradient id="bd" x1="0" x2="0" y1="0" y2="1"><stop stop-color="#fffaf0"/><stop offset="1" stop-color="#f3e3bd"/></linearGradient></defs>
<g clip-path="url(#fc)"><path d="M0 0h390v124H0z" fill="#174c40"/>{fan}</g><path d="M82 124a113 100 0 0 1 226 0" fill="none" stroke="#f0d58c" stroke-width="3"/><path d="M92 124a103 91 0 0 1 206 0" fill="none" stroke="#0c2f28" stroke-opacity=".5" stroke-width="1.5"/><path d="M160 124a35 32 0 0 1 70 0z" fill="#0c2f28"/>
<ellipse cx="195" cy="256" rx="195" ry="54" fill="url(#gl)"/><path d="M12 124h366v118l-16 14H28l-16-14z" fill="#8f1f2b"/><path d="M12 242h366l-16 14H28z" fill="#5c0f19"/><path d="M12 124h366v118H12z" fill="none" stroke="#f0d58c" stroke-width="2"/><rect x="32" y="144" width="326" height="78" fill="url(#bd)"/><path d="M32 183h326" stroke="#2b1410" stroke-opacity="0"/><rect x="32" y="144" width="326" height="78" fill="none" stroke="#3a0a12" stroke-width="2"/><g fill="#ffe9ae" style="filter:drop-shadow(0 0 4px rgba(255,214,110,.95))">{ring(22,134,368,232,20,6)}</g></svg>'''
css='''#app{background:#0c2f28;--nv:#2b0f0a}.scr{position:absolute;inset:0;overflow:hidden auto;padding:0 0 116px}
.mq{position:relative;height:300px;background:radial-gradient(300px 260px at 50% 130px,#2d7a66,#174c40 58%,#0c2f28)}.sg{position:absolute;left:0;top:22px}.mq .osc{position:absolute;--h:84px;left:50%;top:60px;transform:translateX(-50%);filter:drop-shadow(0 4px 5px rgba(0,0,0,.45))}
.mq h1{position:absolute;left:32px;width:326px;top:166px;height:78px;display:flex;align-items:center;justify-content:center;font-size:62px;line-height:62px;letter-spacing:-.02em;color:#1d120c;gap:.2em}
.br{position:sticky;top:0;z-index:4;padding:16px 0 12px;background:#0c2f28}.br:after{content:"";position:absolute;left:0;right:0;top:100%;height:14px;background:linear-gradient(#0c2f28,rgba(12,47,40,0));pointer-events:none}.fd [hidden]{display:none}.fd{margin:0 16px 12px;height:48px;display:flex;align-items:center;gap:10px;border-radius:24px;background:#f5ecd8;color:#14302a;padding:0 8px 0 16px}.fd input{flex:1;min-width:0;height:48px;border:0;background:none;font:400 16px Jost,sans-serif;color:inherit;outline:0;-webkit-appearance:none}.fd input::placeholder{color:#4e625b;opacity:1}.fd:focus-within{box-shadow:0 0 0 2px #0c2f28,0 0 0 4px #f0d58c}.fd button{width:40px;height:44px;display:flex;align-items:center;justify-content:center}
.ch{display:flex;gap:8px;overflow-x:auto;padding:0 16px}.ch button{flex:none;height:44px;padding:0 17px;border-radius:22px;border:1px solid rgba(240,213,140,.45);font-size:15px;font-weight:500;color:#f5ecd8;transition:background .15s,color .15s}.ch [aria-pressed=true]{background:#f0d58c;border-color:#f0d58c;color:#14302a}
.ct{margin:8px 16px 16px;font-size:15px;line-height:20px;color:#bcd6cc}
.gd{display:grid;grid-template-columns:1fr 1fr;gap:28px 14px;padding:4px 16px 24px}.f{display:block;align-self:start;min-width:0;text-align:left;transition:transform .15s}.f:active{transform:scale(.98)}
.fr{position:relative;display:block;padding:6px;background:linear-gradient(150deg,#f0d58c,#a9803a 45%,#e2c274);box-shadow:0 14px 22px -10px rgba(0,0,0,.65),inset 0 0 0 1px rgba(60,35,5,.35)}.fr .po{width:100%;height:auto;aspect-ratio:1/1.48;border-radius:0;box-shadow:inset 0 0 0 1px rgba(0,0,0,.4)}
.nm{position:absolute;right:6px;top:-3px;min-width:46px;height:58px;padding:9px 8px 0;text-align:center;background:#a51c2c;color:#fff3dc;font:700 30px/32px Fr,serif;-webkit-clip-path:polygon(0 0,100% 0,100% 100%,50% 82%,0 100%);clip-path:polygon(0 0,100% 0,100% 100%,50% 82%,0 100%)}
.f .t{display:block;margin-top:11px;font:400 24px/25px Fr,serif;letter-spacing:-.01em;color:#fff6e2;text-wrap:balance}.f .q{display:block;margin-top:3px;font-size:14px;line-height:19px;color:#bcd6cc}
.f.one{align-self:auto;grid-column:span 2;display:grid;grid-template-columns:186px 1fr;gap:18px;align-items:end}.f.one .t{font-size:38px;line-height:37px;margin:0}.f.one .q{font-size:15px;line-height:20px;margin-top:6px}.f.one .bg{display:block;font:800 92px/72px Fr,serif;color:#f0d58c;margin-bottom:10px;letter-spacing:-.02em}.f.one .bg small{display:block;font:400 15px/20px Jost,sans-serif;letter-spacing:0;color:#fff6e2;margin-top:10px}
.no0{grid-column:span 2;padding:30px 20px 60px;text-align:center;font-size:16px;line-height:24px;color:#d6e7e0}.no0 b{display:block;font:400 32px/36px Fr,serif;color:#fff6e2;margin-bottom:6px}
.sheet{background:var(--bg);color:#fff6e2;padding:0;overflow-x:hidden}.sheet .x{position:absolute;float:none;right:14px;top:32px;margin:0;background:#fff6e2;color:#1d120c;z-index:6}.sheet:before{content:"";position:absolute;left:0;right:0;top:0;height:100%;min-height:900px;background-image:var(--tx);background-size:var(--ts);opacity:.13;-webkit-mask-image:linear-gradient(#000 40%,transparent);mask-image:linear-gradient(#000 40%,transparent);pointer-events:none}
.hd{position:relative;padding:48px 24px 0;text-align:center}.hd:before{content:"";position:absolute;left:0;right:0;top:0;height:380px;background:radial-gradient(240px 220px at 50% 180px,color-mix(in srgb,var(--am) 42%,transparent),transparent)}.hd .fr{width:196px;margin:0 auto;padding:7px}.sheet .hd h2{position:relative;font-size:46px;line-height:45px;letter-spacing:-.02em;margin:22px 0 0;padding:0;border:0;color:#fff6e2}.hd p{position:relative}.hd .q{font:italic 400 21px/26px 'Instrument Serif',serif;color:var(--am);margin-top:6px}.hd .w{font-size:16px;line-height:23px;margin-top:10px;text-wrap:balance;font-family:Jost,sans-serif!important}
.tk{position:relative;margin:24px 24px 0;color:var(--bg);filter:drop-shadow(0 12px 16px rgba(0,0,0,.38))}.tk>div{position:relative;padding:16px 20px 18px;background:linear-gradient(180deg,color-mix(in srgb,var(--am) 88%,#fff),var(--am));--n:radial-gradient(circle 11px at 0 0,#0000 97%,#000) 0 0/51% 51% no-repeat,radial-gradient(circle 11px at 100% 0,#0000 97%,#000) 100% 0/51% 51% no-repeat;--m:radial-gradient(circle 11px at 0 100%,#0000 97%,#000) 0 100%/51% 51% no-repeat,radial-gradient(circle 11px at 100% 100%,#0000 97%,#000) 100% 100%/51% 51% no-repeat;--u:radial-gradient(circle 2.6px at 50% 0,#0000 92%,#000) 0 0/8px 51% round no-repeat;--v:radial-gradient(circle 2.6px at 50% 100%,#0000 92%,#000) 0 100%/8px 51% round no-repeat;-webkit-mask:var(--n),var(--m);mask:var(--n),var(--m)}.tk>div+div{margin-top:-1px}.tk>div:first-child{-webkit-mask:var(--u),var(--m);mask:var(--u),var(--m)}.tk>div:last-child{-webkit-mask:var(--n),var(--v);mask:var(--n),var(--v)}.tk>div:first-child:last-child{-webkit-mask:var(--u),var(--v);mask:var(--u),var(--v)}
.tk>div:not(:first-child):before{content:"";position:absolute;left:17px;right:17px;top:-1px;border-top:2px dotted color-mix(in srgb,var(--bg) 78%,transparent)}
.cn{display:flex;align-items:flex-end;gap:16px}.cn b{font:800 72px/60px Fr,serif;letter-spacing:-.02em}.cn b i{font-style:normal;font-weight:300}.cn span{font:300 27px/28px Fr,serif;padding-bottom:1px}.cn strong{font-weight:800}.tk h3{font:500 15px/20px Jost,sans-serif;margin:0 0 4px}.tk li{display:flex;justify-content:space-between;align-items:baseline;gap:14px;padding:8px 0}.tk ul{list-style:none;margin:0;padding:0}.tk li+li{border-top:1px solid color-mix(in srgb,var(--bg) 28%,transparent)}.tk li b{flex:none;max-width:62%;font:400 21px/25px Fr,serif}.tk li span{font-size:14px;line-height:18px;text-align:right}.tk .wh{font:300 26px/29px Fr,serif}.tk .wh strong{font-weight:800}.tk .wh small{display:block;font:400 14px/19px Jost,sans-serif;margin-top:2px}
.src{position:relative;margin:18px 24px 48px;font-size:14px;line-height:20px;opacity:.86}'''
n0=sum('Shorts' not in x['k'] for x in L)
body='<div class="scr" id="s"><header class="mq">'+sign+'<i class="osc"></i><h1><span>All</span> <strong>movies</strong></h1></header><div class="br"><label class="fd"><svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="10.500" cy="10.500" r="6.500"/><path d="M15.500 15.500L21 21"/></svg><input id="qq" type="text" inputmode="search" enterkeyhint="search" autocomplete="off" autocorrect="off" spellcheck="false" placeholder="Find a movie or a person" aria-label="Find a movie or a person"><button id="cl" aria-label="Clear" hidden></button></label><div class="ch" id="ch" role="group" aria-label="Kind of movie"></div></div><p class="ct" id="ct" role="status"></p><div class="gd" id="g"></div></div>'+H.nav('Movies')
js='const L=%s;'%json.dumps(L,ensure_ascii=False)+r'''
const $=i=>document.getElementById(i),K=['All','Drama','Comedy','Animated','Documentary','Thriller','Sci-fi and epic','Horror','Romance','Shorts'],pl=(s)=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/’/g,"'").toLowerCase();let k='All',q='';
$('cl').innerHTML=X;$('ch').innerHTML=K.map(x=>`<button aria-pressed="${x==k}">${x}</button>`).join('');
const why=x=>x.g||(x.p[0]?x.p[0][0]:x.r[0]?'In the running for '+x.r[0][0]:'On the shortlist for '+x.o[0][0]),nom=n=>n+(n==1?' expected nomination':' expected nominations');
const wh=t=>{const a=t.split(' '),b=a.pop();return (a.length?esc(a.join(' '))+' ':'')+'<strong>'+esc(b)+'</strong>'};
function draw(){const s=pl(q.trim()),l=L.filter(x=>s?pl(x.f+' '+x.p.concat(x.r,x.o).map(y=>y[1]).join(' ')).includes(s):k=='All'?!x.k.includes('Shorts'):x.k.includes(k));
$('ct').textContent=l.length?l.length+(l.length==1?' movie':' movies')+(s?' found':', most expected nominations first'):'';
$('g').innerHTML=l.map((x,i)=>{const o=go_(x.f),big=!i&&!s&&x.n>1,[a,z]=PG[x.f]?o:['button type="button" data-i="'+L.indexOf(x)+'"','button'];
return `<${a} class="f${big?' one':''}"${x.n?` aria-label="${esc(x.f)}, ${nom(x.n)}"`:''}><span class="fr">${po(x.f,big?174:160)}${x.n&&!big?`<span class="nm">${x.n}</span>`:''}</span><span>${big?`<span class="bg">${x.n}<small>expected<br>nominations</small></span>`:''}<span class="t">${esc(x.f)}</span><span class="q">${esc(why(x))}</span></span></${z}>`}).join('')||`<div class="no0"><b>Nothing by that name</b>Try a shorter word, or the name of an actor or director.</div>`}
$('ch').onclick=e=>{const b=e.target.closest('button');if(!b)return;k=b.textContent;q=$('qq').value='';$('cl').hidden=true;[...$('ch').children].forEach(c=>c.setAttribute('aria-pressed',c==b));b.scrollIntoView({block:'nearest',inline:'center'});draw();up()};
const up=()=>{const t=document.querySelector('.br').offsetTop,m=document.querySelector('.mq').offsetHeight;if($('s').scrollTop>m)$('s').scrollTop=m};
$('qq').oninput=()=>{q=$('qq').value;$('cl').hidden=!q;if(q.trim()&&k!='All'){k='All';$('ch').scrollLeft=0;[...$('ch').children].forEach((c,i)=>c.setAttribute('aria-pressed',!i))}draw();up()};$('cl').onclick=e=>{e.preventDefault();q=$('qq').value='';$('cl').hidden=true;draw();$('qq').focus()};$('qq').onkeydown=e=>{if(e.key=='Enter')e.target.blur()};
draw();'''
if __name__=='__main__':
    p=H.page(css,body,js,'Movies',{x['f'] for x in L})
    if 'display:block;flex:none;height:var(--h)' not in p: p=p.replace('</style>',H.OSC+'</style>',1)
    open('home/movies.html','w').write(p); print(len(L),'films',n0,'features',[ (k,sum(k in x['k'] for x in L)) for k in ('Drama','Comedy','Animated','Documentary','Thriller','Sci-fi and epic','Horror','Romance','Shorts')],round(len(p)/1e6,2),'MB')
