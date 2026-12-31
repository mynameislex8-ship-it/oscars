import re
s=open('tools/one.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# ---- layout
r("padding-top:676px","height:calc(DDpx + 100vh);height:calc(DDpx + 100dvh)")
r(".pin{position:absolute;left:0;top:0;width:390px;height:973px",".pin{position:absolute;left:0;top:min(0px,var(--d,0px));width:390px;height:calc(973px + 2*max(0px,-1*var(--d,0px)))")
r(".s0{top:min(0px,var(--d,0px));",".s0{top:min(0px,var(--d,0px));")
r("@media (prefers-reduced-motion:reduce){.tk svg{transition:none}}\n","""/* scenes: one full picture per part, moved sideways */
.de{position:absolute!important;left:0;top:DDpx;width:390px;height:100vh;height:100dvh}.car{display:flex;height:100%;overflow:auto hidden;scroll-snap-type:x mandatory;overscroll-behavior-x:contain}.lock{overflow:hidden!important}
.de .car>section{flex:none;width:390px;height:100%;margin:0!important;border-radius:0!important;padding:0!important;overflow:hidden auto!important;scroll-snap-align:start;scroll-snap-stop:always;background:var(--bg)!important;color:var(--cr)!important;position:relative}.de .car>section:before{display:none!important}.lock .car>section{overscroll-behavior-y:contain}.de .car>#story{background:none!important}.rest .de .car>#story{background:var(--bg)!important}
.cl{position:absolute;inset:0;min-height:100%;visibility:hidden;pointer-events:none}.rest .cl{visibility:visible}.rest .pin:not(.up),.rest .flow>.by,.rest .flow>.lg,.rest .flow>.me,.rest .flow>.tx{visibility:hidden}.cl .shot{position:absolute;top:0;height:610px}.cl .im{animation:none;transform:var(--t1)}.cl .fd{animation:none;top:47px}.cl .tx{top:157px}.cl .by{top:213px}.cl .me{top:291px}
.pic{position:absolute;left:0;right:0;top:0;height:470px;background:var(--art) no-repeat}.pic:after{content:"";position:absolute;inset:0 0 -1px;background:linear-gradient(180deg,rgba(var(--rgb),.6),rgba(var(--rgb),.12) 22%,rgba(var(--rgb),.1) 42%,rgba(var(--rgb),.78) 70%,var(--bg) 92%)}.pat{position:absolute;left:0;right:0;top:300px;bottom:0;min-height:calc(100% - 300px);opacity:.17;background-image:var(--tex);background-size:var(--ts);-webkit-mask-image:linear-gradient(180deg,transparent,#000 170px);mask-image:linear-gradient(180deg,transparent,#000 170px);pointer-events:none}
.bd{position:relative;padding:0 24px 28px}.bd h2,.bd .h3{display:block!important;font:400 58px/52px 'Instrument Serif',serif;letter-spacing:-.035em;margin:0 0 20px;text-wrap:balance}.bd .h3{font-size:34px;line-height:36px;letter-spacing:-.02em;margin:34px 0 8px}.bd h2:after,.bd .h3:after{display:none!important}
#story .bd{padding-top:313px}#story .ge{margin-bottom:16px}#story .st{text-align:center;text-wrap:balance;font-size:26px;line-height:32px}#story .sc{margin:20px 0 10px}
.sc a,.jan li{background:rgba(var(--rgb),.5);box-shadow:inset 0 0 0 1px rgba(var(--amr),.3)}#story .sc a{background:rgba(0,0,0,.2)}
.go{display:flex;align-items:center;justify-content:space-between;width:100%;min-height:52px;margin-top:14px;font:400 23px/26px 'Instrument Serif',serif;color:var(--cr);border-top:1px solid var(--li)}.go svg{color:var(--am)}
.hud{position:absolute;inset:0 0 auto;height:104px;z-index:5;pointer-events:none}.hud:before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,var(--bg) 30%,rgba(var(--rgb),.8) 62%,rgba(var(--rgb),0));opacity:0;transition:opacity .2s}.hud.sh:before{opacity:1}.ix{position:absolute!important;left:14px;right:14px;top:0;height:30px!important;margin:0!important;padding:0!important;gap:5px;background:none!important;box-shadow:none!important;display:flex}.ix button{pointer-events:auto;flex:1;height:30px!important;padding:0!important;background:none!important;border-radius:4px!important}.ix button:before{content:"";position:absolute;left:0;right:0;top:14px;height:4px;border-radius:2px;background:var(--cr);opacity:.32;transition:opacity .2s,background .2s}.ix .dn:before{background:var(--am);opacity:1}
.nm{position:absolute;left:70px;right:70px;top:30px;height:44px;display:flex;align-items:center;justify-content:center;font-size:17px;font-weight:500;color:var(--cr)}
#you .bd{padding-top:300px}#you .ac button,#you .rr{background:rgba(0,0,0,.22);box-shadow:inset 0 0 0 1px rgba(var(--amr),.3);color:var(--cr)}#you .ac [aria-pressed=true],#you .ac [aria-expanded=true]{background:var(--am);color:var(--bg)}#you .rr{margin:0 0 8px}#you .rr .l i{color:var(--am)}.stars{color:var(--am)}.stars[style*=color]{color:var(--am)!important}#you textarea{background:rgba(0,0,0,.28);color:var(--cr);box-shadow:inset 0 0 0 1px rgba(var(--amr),.45)}#you textarea::placeholder{color:var(--mu)}#you :focus-visible{outline-color:var(--am)}
#oscars .pic{filter:brightness(.7)}#oscars .pic+.glow{position:absolute;left:0;right:0;top:0;height:500px;background:radial-gradient(200px 250px at 285px 230px,rgba(var(--amr),.62),rgba(var(--amr),.3) 45%,rgba(var(--amr),0))}#oscars .osc{--h:322px;position:absolute;left:228px;top:84px;filter:drop-shadow(0 14px 14px rgba(0,0,0,.55))}#oscars .bd{padding-top:104px}#oscars .big{display:block!important;font:400 206px/150px 'Instrument Serif',serif;letter-spacing:-.06em;color:var(--am);margin:0 0 30px -9px}#oscars .big:after{display:none!important}#oscars h2{font-size:38px;line-height:36px;width:200px;margin-bottom:8px;letter-spacing:-.02em}#oscars .sh2{color:var(--cr);font-size:16px;line-height:21px;width:190px;min-height:44px}
.rl{margin-top:22px}.rl li{display:flex;align-items:center;gap:14px;min-height:54px;padding:8px 0;border-top:1px solid rgba(var(--amr),.28)}.rl .g{flex:none;width:28px;height:28px;color:var(--am)}.rl .g svg{width:28px;height:28px;fill:none;stroke:currentColor;stroke-width:1.500;stroke-linecap:round;stroke-linejoin:round}.rl .g .f{fill:currentColor;stroke:none}.rl b{font:400 25px/27px 'Instrument Serif',serif;letter-spacing:-.01em}.rl em{font:italic 400 19px/22px 'Instrument Serif',serif;color:var(--am)}.rl li>span:last-child{display:flex;flex-wrap:wrap;align-items:baseline;gap:0 9px}.rl li>span.g{display:block}.bd .sm{margin:18px 0 0;font-size:15px;line-height:21px}
#more .bd{padding-top:236px}#more .jan li{background:rgba(0,0,0,.24)}#more .jan .f{background:var(--am)}#cast .bd{padding-top:322px}#cast .rl{margin-top:0}
.de .tk .bo{background:var(--p2)}.de .in{background:var(--p2)}
@media (prefers-reduced-motion:reduce){.tk svg{transition:none}}
""")
# ---- behaviour
a=s.index("function mark(){"); b=s.index("function glide(to)")
s=s[:a]+r"""const car=$('.car'),SC=[...car.children],NAMES=['Story','You','Oscars','Awards','Cast'];let ci=0;
function mark(){const y=S.scrollTop;ci=Math.max(0,Math.min(SC.length-1,Math.round(car.scrollLeft/390)));S.classList.toggle('rest',Math.abs(y-D)<1);S.classList.toggle('lock',ci>0&&Math.abs(y-D)<1);$('.nm').textContent=NAMES[ci];$('.hud').classList.toggle('sh',SC[ci].scrollTop>24);$$('.ix button').forEach((b,i)=>{b.setAttribute('aria-current',i===ci);b.classList.toggle('dn',i<=ci)});SC.forEach((x,i)=>{x.inert=i!==ci})}
function side(i){i=Math.max(0,Math.min(SC.length-1,i));SC[i].scrollTop=0;car.scrollTo({left:i*390,behavior:calm.matches?'auto':'smooth'});if(S.scrollTop<D-1)glide(D)}
car.addEventListener('scroll',mark,{passive:true});SC.forEach(x=>x.addEventListener('scroll',mark,{passive:true}));
"""+s[b:]
r("const end=()=>{S.scrollTop=to;S.style.scrollSnapType='';gl=0}","S.classList.remove('lock');const end=()=>{S.scrollTop=to;S.style.scrollSnapType='';gl=0;if(!to)car.scrollLeft=0;where()}")
r("  if(gap>200)ok=y<=D+1;\n","  const sc=SC[ci],turn=Math.abs(e.deltaX)>Math.abs(d);if(gap>200)ok=!ci&&sc.scrollTop<=0;if(y>=D-1&&(turn||ci||d>0||sc.scrollTop>0))return;\n")
r("  else if(d<0&&y>0&&y+d<=D){e.preventDefault();S.scrollTop=D}\n","")
r("else if(y>0&&(k==='Escape'||y<=D+1&&(k==='ArrowUp'||k==='PageUp')))","else if(y>=D-1&&(k==='ArrowRight'||k==='ArrowLeft')){e.preventDefault();side(ci+(k==='ArrowRight'?1:-1))}else if(y>0&&(k==='Escape'||!ci&&SC[0].scrollTop<=0&&(k==='ArrowUp'||k==='PageUp')))")
r("{force=a.dataset.g;mark();glide($('#'+a.dataset.g).offsetTop+$('.de').offsetTop-56)}","side(SC.findIndex(x=>x.id===a.dataset.g))")
r("i=$('.im'),l=","i=$('.pin .im'),t=Math.max(0,-d/60)*.1,l=")
r("`translate(${-l*f}px,${-10*f}px) scale(${1-(1-390/w)*f})`","`translate(${-l*f-w*t/2}px,${-10*f}px) scale(${1-(1-390/w)*f+t})`")
r("if(was!==D&&S.scrollTop>=was-2)S.scrollTop+=D-was;","if(was!==D&&S.scrollTop>=Math.min(was,D)-2)S.scrollTop=D;")
# ---- content
a=s.index('<div class="de"><div class="ge">'); b=s.index("</div></div></main><script>const SLUG")
new='''<div class="de"><div class="car">
<section id="story" aria-label="Story"><div class="cl" aria-hidden="true"><div class="shot"><div class="im" style="{imst}"></div><div class="sd"></div><div class="fd"></div></div><div class="tx"></div><p class="by">{esc(line('byline'))}</p><p class="lg" style="top:{245 if k=='o' else 238}px"><img src="{logo}" alt="" style="width:{342 if k=='o' else 220}px"></p><p class="me">{esc(line('meta'))}</p></div>
<div class="bd"><div class="ge"><i></i><span>{f['genre']}</span><i></i></div><p class="st">{esc(f['story'])}</p><div class="sc">{''.join(f'<a href="{x["url"]}" target="_blank" rel="noopener"><b>{x["value"]}<small>/{MX[x["label"]]}</small></b>{x["label"]}<i style="--v:{100*float(x["value"])/MX[x["label"]]:.0f}%"></i></a>' for x in f['scores'])}</div><div class="wt"><span><b>{esc(f['watch'])}</b>{f'<span class="sm">{esc(f["note"])}</span>' if f['note'] else ''}</span><a href="https://web.stremio.com/#/detail/movie/{({'o':'tt33764258','d':'tt34718200'}[k])}" target="_blank" rel="noopener">Stremio {ic('M7 17L17 7M8.500 7H17v8.500',17)}</a></div>{go('you','What did you think?')}</div></section>
<section id="you" aria-label="You">{pic('you')}<div class="bd"><h2>What did you think?</h2><div class="rr"><span class="l">Your rating<i>Tap a star</i></span><div class="stars"></div></div><div class="ac"><button data-t="w">{ic(EYE)}<span>Watch</span></button><button data-t="l" class="hr2">{ic(HRT)}<span>Like</span></button><button data-w>{ic(PEN)}<span>Review</span></button></div><textarea hidden maxlength="2000" aria-label="Your review" placeholder="Write your review"></textarea>{go('oscars','Oscars')}</div></section>
<section id="oscars" aria-label="Oscars">{pic('oscars','<div class="glow"></div>')}<i class="osc" aria-hidden="true"></i><div class="bd"><b class="big">{f['ne']}</b><h2>expected nominations</h2><p class="sh2">{f['ns']} already on the official shortlists</p>{roles(f['rows'],f['t'])}{craft2(f['rows'])}<p class="sm">Expected nominations are predictions, December 2026. Official nominations come out January 21.</p>{go('more','Awards')}</div></section>
<section id="more" aria-label="Awards">{pic('more')}<div class="bd"><h2>January awards</h2>{january(f)}<h3 class="h3">Nominations so far</h3>{''.join(ticket(i,x,f['t']) for i,x in enumerate(f['shows']))}{go('cast','Cast')}</div></section>
<section id="cast" aria-label="Cast">{pic('cast')}<div class="bd"><h2>Cast</h2><ul class="rl">{''.join(f'<li><span><b>{esc(c[1])}</b><em>{esc(c[0])}</em></span></li>' for c in f['cast'])}</ul></div></section></div>
<div class="hud"><div class="ix">{''.join(f'<button data-g="{x}" aria-label="{y}"></button>' for x,y in (('story','Story'),('you','You'),('oscars','Oscars'),('more','Awards'),('cast','Cast')))}</div><span class="nm" aria-hidden="true">Story</span></div>'''
s=s[:a]+new+s[b:]
im='''left:{a[1]}px;top:{a[2]}px;width:{a[0]}px;height:{a[0]*AR[k]:.1f}px{';filter:saturate(1.1)' if k=='o' else ''}'''
r('style="'+im+'"','style="{imst}"')
r("    ps=lambda x:x.split(' · ')\n","    imst=f'''"+im+"'''\n    pic=lambda n,x='':f'<div class=\"pic\" style=\"background-size:{SH[k][n][0]}px auto;background-position:{SH[k][n][1]}px {SH[k][n][2]}px\"></div>{x}<div class=\"pat\"></div>'\n")
r("def make(k,t,start):","""# where each scene looks into the poster: width, left, top
SH={'o':{'you':(980,-317,-643),'oscars':(900,-420,-300),'more':(800,-214,-94),'cast':(760,-202,-461)},'d':{'you':(700,-152,-398),'oscars':(760,-250,-118),'more':(760,-185,-118),'cast':(560,-82,-241)}}
go=lambda g,t:f'<button class="go" data-g="{g}"><span>{t}</span>{ic("M5 12h14M13 6l6 6-6 6",22)}</button>'
def roles(rows,title):
    top,ppl,_=split(rows,title); L=[(title,c.lower() if c!='Best Picture' else 'best picture',c) for c in top]+[(n,', '.join(c).lower(),c[0]) for n,c in ppl.items()]
    return '<ul class="rl">'+''.join(f'<li>{cic(c)}<span><b>{esc(a)}</b><em>{esc(b)}</em></span></li>' for a,b,c in L)+'</ul>'
def craft2(rows):
    rest=split(rows,'')[2]; row=lambda L:'<ul class="rl" style="margin-top:0">'+''.join(f'<li>{cic(c)}<span><b>{esc(c)}</b>'+(f'<em>{esc(n)}</em>' if n else '')+('' if e else '<em>shortlisted only</em>')+'</span></li>' for c,n,e,_ in L)+'</ul>'
    return ''.join(f'<h3 class="h3">{h}</h3>{row(L)}' for h,L in (('Already on the shortlist',[x for x in rest if x[3]]),('Also expected',[x for x in rest if not x[3]])) if L)
def make(k,t,start):""")
r("'.nm').textContent=","'.nm').textContent=")
open('tools/one.py','w').write(s)
