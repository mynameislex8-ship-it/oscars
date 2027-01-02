"the same app for its own web address: envelope icon, full screen, saves on the phone, works offline"
import os,shutil,hashlib,json,re
from PIL import Image,ImageDraw,ImageFilter
O='site'; shutil.rmtree(O,ignore_errors=True); shutil.copytree('app',O)
# ---- icon: the envelope with the statue in the wax (tools/icons.py draws it, home/sealed.png is the finished picture)
def icon(n,pad=0): return Image.open('home/sealed.png').convert('RGB').resize((n,n),Image.LANCZOS)
icon(180).save(O+'/apple-touch-icon.png'); icon(192,.12).save(O+'/icon-192.png'); icon(512,.12).save(O+'/icon-512.png'); icon(64,.04).save(O+'/favicon.png'); icon(512).save('home/icon.png')
# no start_url: the installed app keeps the address it was added from
json.dump({'name':'Sealed','short_name':'Sealed','display':'standalone','orientation':'portrait','background_color':'#2b0f0a','theme_color':'#2b0f0a','icons':[{'src':'icon-192.png','sizes':'192x192','type':'image/png'},{'src':'icon-512.png','sizes':'512x512','type':'image/png'}]},open(O+'/manifest.webmanifest','w'))
h=open(O+'/index.html').read()
T=json.load(open('home/tops.json')); G=lambda k:'linear-gradient(90deg,'+','.join(c for i,c in enumerate(T[k]) if not(k=='picks' and i==6))+')'
SO='#f5a8a4'
def r(a,b):
    global h
    assert h.count(a)==1,(h.count(a),a[:70]); h=h.replace(a,b)
r('content="width=device-width,initial-scale=1"','content="width=device-width,initial-scale=1,viewport-fit=cover"')
r('<meta name="theme-color" content="#2b0f0a">','<meta name="theme-color" content="#2b0f0a"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="robots" content="noindex"><link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="apple-touch-icon.png"><link rel="icon" href="favicon.png">')
r('</style></head><body>','html,body{height:var(--full,100%)}.board,#open{position:absolute;inset:0 0 auto;height:var(--full,100%)}#sf{position:fixed;left:0;top:0;height:env(safe-area-inset-top);width:0;visibility:hidden}#top{position:fixed;left:0;right:0;top:0;height:0;z-index:4;pointer-events:none}</style></head><body><i id="sf"></i><i id="px"></i><div id="top" aria-hidden="true"></div>')
r('T=!wide&&Math.max(screen.height,screen.width)-innerHeight>60?22*w/390:0,','A=wide?0:SAFE(),T=wide?0:A?22*w/390-A:Math.max(screen.height,screen.width)-innerHeight>40?22*w/390:0,')
# opened from the home screen, the phone reports a screen that is too short by the clock area: the real screen counts
r('h=innerHeight+T,s,H;','IH=A&&!wide&&(navigator.standalone||window.STAND)&&innerHeight>innerWidth?Math.max(innerHeight,screen.height,screen.width):innerHeight,h=IH+T,s,H;document.documentElement.style.setProperty("--full",IH+"px");')
# the home page reaches up behind the clock itself, so an open envelope's lining runs on to the top of the phone
r("+(wide?(h-H*s)/2:-T)+'px) scale('+s+')'})","+(wide?(h-H*s)/2:-T)+'px) scale('+s+')'});UP=A&&T<0?-T/s:0;window.UPV=UP;if(UP)Object.keys(f).forEach(function(k){if(OLD[k])return;f[k].style.height=H+UP+'px';f[k].style.transform='translate('+(w-390*s)/2+'px,0px) scale('+s+')'});up()")
r("function size(){","// right after starting, an iPhone says for some seconds that its clock area is zero: until it knows better, the height of last time counts, and the very first time the height of this model\nfunction SAFE(){var a=document.getElementById('sf').offsetHeight,K='sealed-top',m;if(a){if(SAFE.v!==a){SAFE.v=a;try{localStorage.setItem(K,a+'x'+Math.max(screen.width,screen.height))}catch(e){}}return a}if(!(navigator.standalone||window.STAND)||innerWidth>innerHeight||innerWidth>600)return 0;if(SAFE.v)return SAFE.v;var H=Math.max(screen.width,screen.height);try{m=/^(\\d+)x(\\d+)$/.exec(localStorage.getItem(K)||'')}catch(e){}return SAFE.v0=m&&+m[2]===H?+m[1]:{812:47,844:47,852:59,874:62,896:47,912:68,926:47,932:59,956:62}[H]||(H<812?20:59)}\nvar UP=0,OLD={watch:1};function up1(k){if(OLD[k])return;try{var d=f[k].contentWindow,q=d.document.documentElement.style;if(!UP||q.getPropertyValue('--up')===UP+'px')return;q.setProperty('--up',UP+'px');q.setProperty('--ut',UP+16+'px');q.setProperty('--uf','58px');d.dispatchEvent(new d.Event('resize'))}catch(e){}}function up(){Object.keys(f).forEach(up1)}\nfunction size(){")
r("addEventListener('resize',size);size();","""addEventListener('resize',size);size();
addEventListener('load',function(e){if(e.target.tagName==='IFRAME')up()},true);
var MID={moods:'MO_',movies:'MV_',picks:'MP_'};
// the strip behind the clock takes the colour of the page under it
var C={moods:'M_',movies:'V_',picks:'P_',ratings:'S_',odyssey:S.odyssey[1],debut:S.debut[1],watch:'#2b0f0a'};
function strip(){if(UP)up();var t=document.getElementById('top'),a=SAFE();if(strip.a!==undefined&&strip.a!==a)size();strip.a=a;t.style.height=(innerWidth>600?0:a)+'px';if(!now)return;if(now!==strip.k||cur!==strip.c){if(strip.k&&t.animate&&!matchMedia('(prefers-reduced-motion:reduce)').matches)t.animate([{opacity:0},{opacity:1}],{duration:240,easing:'ease-out'});strip.k=now;strip.c=cur}else if(now!=='home'&&now!=='movies'&&now!=='picks'&&now!=='ratings'&&strip.w===innerWidth)return;strip.w=innerWidth;var OP=false,HS='';var c=now==='film'?S.film[1]:C[now];if(now==='movies')try{c=f.movies.contentDocument.body.dataset.c||S.movies[1]}catch(e){c=S.movies[1]}if(now==='ratings')try{c=f.ratings.contentDocument.body.dataset.c||S.ratings[1]}catch(e){c=S.ratings[1]}if(now==='picks')try{var pb=f.picks.contentDocument.body.dataset.c;if(pb)c=pb==='#2c1330'?'linear-gradient(90deg,#231638 50%,#3a0d16 50%)':pb}catch(e){}if(now==='home')try{var h=f.home.contentDocument.getElementById('h');var so=h.parentNode.scrollTop-h.offsetHeight;c=so>-70?(so<330&&f.home.contentWindow.soonTop||'#0c0a0a'):h.classList.contains('dk')?h.dataset.ln:getComputedStyle(h).getPropertyValue('--f')||'#2b0f0a';OP=h.classList.contains('dk')&&c===h.dataset.ln;if(!h.classList.contains('dk')&&h.parentNode.scrollTop<=h.offsetHeight-70&&!h.ownerDocument.querySelector('.sheet.in'))HS=getComputedStyle(h).getPropertyValue('--d').trim();var sh=h.ownerDocument.querySelector('.sheet.in');if(sh){OP=false;c=sh.classList.contains('lst')?sh.dataset.c:'#2b0f0a'}}catch(e){c='#2b0f0a'}c=c||'#2b0f0a';
// the phone shades the clock area with the page's own colour, so that colour is always the one on screen
var m=/^linear/.test(c)?now==='picks'&&pb||MID[now]:c;// on a light page the clock is white, so the colour behind it is a deeper, still warm shade of it, on Home the envelope's own fold; a poster melts into it without an edge
var d=document.getElementById('px');d.style.color=m;var q=getComputedStyle(d).color.match(/\d+/g).map(Number),l=.2126*Math.pow(q[0]/255,2.2)+.7152*Math.pow(q[1]/255,2.2)+.0722*Math.pow(q[2]/255,2.2);if(HS)m=HS;else if(l>.3)m='rgb('+q.slice(0,3).map(function(v){return Math.round(Math.pow(v/255,1.6)*236)}).join()+')';
t.style.background=UP&&!OLD[now]?'none':c;
document.documentElement.style.backgroundColor=document.body.style.backgroundColor=m;if(scrollY)scrollTo(0,0)}
setInterval(strip,60);""".replace('MO_',T['moods'][6]).replace('MV_',T['movies'][6]).replace('MP_',T['picks'][5]).replace('M_',G('moods')).replace('V_',G('movies')).replace('P_',G('picks')).replace('S_','#14223a'))
SHIM='''<script>
// saving on this phone only; nothing is sent anywhere
window.FILMV=1;
(function(){var K='oscars-app',D=read(),DB=null;
function read(){try{var o=JSON.parse(localStorage.getItem(K));return o&&typeof o==='object'?o:{}}catch(e){try{localStorage.setItem(K+'-broken-'+Date.now(),localStorage.getItem(K))}catch(x){}return{}}}
// two saved states become one: the newer entry wins, and a written review never gives way to an empty one unless the person emptied it (gone)
function text(v){return v&&v.mine&&v.mine.t||''}
function join(b){var n=0;Object.keys(b||{}).forEach(function(k){var x=b[k],y=D[k];if(!/^[a-z0-9-]{1,80}$/.test(k)||!x||typeof x!=='object')return;if(!y){D[k]=x;n++;return}var w=(x.at||0)>(y.at||0)?x:y,l=w===x?y:x;if(text(l)&&!text(w)&&w.mine&&!w.gone){w.mine.t=text(l);if(w===y)n++}if(w===x){D[k]=x;n++}});return n}
function second(){if(!DB)return Promise.resolve();return new Promise(function(r){try{var t=DB.transaction('k','readwrite'),o=t.objectStore('k'),c=JSON.parse(JSON.stringify(D)),g;o.put(c,'all');if(Object.keys(c).length){o.put(c,'day-'+new Date().toISOString().slice(0,10));g=o.getAllKeys();g.onsuccess=function(){g.result.filter(function(k){return/^day-/.test(k)}).sort().slice(0,-4).forEach(function(k){o.delete(k)})}}t.oncomplete=t.onerror=t.onabort=r}catch(e){r()}})}
function keep(){var s=JSON.stringify(D);localStorage.setItem(K,s);if(localStorage.getItem(K)!==s)throw new Error('not saved')}
var ready=new Promise(function(r){var z=setTimeout(r,2500);function end(){clearTimeout(z);r()}try{var q=indexedDB.open('sealed-copy',1);q.onupgradeneeded=function(){q.result.createObjectStore('k')};q.onerror=end;q.onsuccess=function(){DB=q.result;var g=DB.transaction('k').objectStore('k').get('all');g.onerror=end;g.onsuccess=function(){try{if(join(g.result))keep()}catch(e){}second();end()}}}catch(e){end()}});
var m=/[#&]saved=([^&]+)/.exec(location.hash);if(m||!localStorage.getItem(K))localStorage.setItem('sealed','1');
window.MOVE=function(){return location.href.split('#')[0]+'#saved='+btoa(Array.from(new TextEncoder().encode(JSON.stringify(D)),function(c){return String.fromCharCode(c)}).join('')).replace(/\\+/g,'-').replace(/\\//g,'_').replace(/=+$/,'')};
if(m)try{if(join(JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(m[1].replace(/-/g,'+').replace(/_/g,'/')),function(c){return c.charCodeAt(0)})))))keep()}catch(e){}
var last=function(p){return p.split('/').pop()};
window.claude={use:async function(n){if(n==='user')return{id:async function(){return'me'}};if(n==='db')return{collection:function(){return{get:async function(){await ready;return{metadata:{fromCache:false},docs:Object.keys(D).map(function(k){return{data:function(){return D[k]}}})}}}},doc:function(p){return{set:async function(v){join(read());var o=D[last(p)],x=Object.assign({},v,{at:Date.now()});if(x.mine&&!text(x)&&(text(o)||o&&o.gone))x.gone=1;D[last(p)]=x;keep();second()}}}};return null}};
if(navigator.storage&&navigator.storage.persist)navigator.storage.persist();
// Letterboxd, one way: a job on GitHub reads the person's public feed every hour and leaves the movies that are in here in a small file.
// Stars given in Sealed win: something from Letterboxd is only taken where nothing was given here, or where what stands here is still what came from Letterboxd
var LBM=LBM_,LBN=LBN_,LBU='https://raw.githubusercontent.com/mynameislex8-ship-it/oscars/letterboxd/letterboxd.json',lbT=0;
function lbIn(j){var out=[],now=Date.now(),F=j&&j.films||{};Object.keys(F).forEach(function(k){var x=F[k],s=LBM[k]||LBN[String(x&&x.n||'').toLowerCase()+'|'+(x&&x.y||'')];if(!s||!x||typeof x!=='object')return;
var L=(D['lb-'+s]||{}).lb,R=D['rating-'+s],M=D['mine-'+s],r=typeof x.r==='number'&&x.r>=.5&&x.r<=5?Math.round(x.r*2)/2:0,t=String(x.t||'').slice(0,2000),l=!!x.l,cur=R&&R.rating||0,m=Object.assign({w:false,l:false,b:false,t:''},M&&M.mine),o={film:s},ch=0;
if(r&&r!==cur&&(L?cur===(L.r||0)&&r!==L.r:!cur)){D['rating-'+s]={film:s,rating:r,at:now};o.rating=r;ch=1}
var was=JSON.stringify(m);if(!L&&!m.w)m.w=true;if(L?l!==!!L.l&&m.l===!!L.l:l)m.l=l;if(t&&(L?t!==L.t&&m.t===(L.t||''):!m.t&&!(M&&M.gone)))m.t=t;if(JSON.stringify(m)!==was){D['mine-'+s]={film:s,mine:m,at:now};o.mine=m;ch=1}
if(!L||L.r!==r||!!L.l!==l||L.t!==t)D['lb-'+s]={film:s,lb:{r:r,l:l,t:t},at:now},ch=ch||2;if(ch===1)out.push(o);lbIn.ch=lbIn.ch||ch});return out}
function lbGet(){if(!window.LBURL&&!/github\\.io$/.test(location.hostname)||!navigator.onLine||Date.now()-lbT<240000)return;lbT=Date.now();ready.then(function(){return fetch(window.LBURL||LBU,{cache:'no-store'})}).then(function(q){if(!q.ok)throw 0;return q.json()}).then(function(j){join(read());lbIn.ch=0;var n=lbIn(j);if(lbIn.ch){keep();second()}if(n.length&&window.LBNEW)LBNEW(n)}).catch(function(){})}
setTimeout(lbGet,1200);document.addEventListener('visibilitychange',function(){if(!document.hidden)lbGet()});
// a newer version replaces the app, never what is saved: at once just after opening, otherwise the next time the app is left or opened
if('serviceWorker'in navigator){var W=navigator.serviceWorker,had=!!W.controller,t0=Date.now(),fresh=false,go=function(){if(fresh){fresh=false;location.reload()}};
W.addEventListener('controllerchange',function(){if(!had){had=true;return}fresh=true;if(Date.now()-t0<8000||document.hidden)go()});
W.register('sw.js').then(function(r){document.addEventListener('visibilitychange',function(){if(document.hidden)setTimeout(function(){if(document.hidden)go()},1500);else{t0=Date.now();fresh?go():r.update().catch(function(){})}})})}})();
</script>
<script>
(function(){
// name of each screen'''
_fm=json.load(open('home/films-map.json')); _sc=json.load(open('films/scores.json')); _sl={f:v[0] for f,v in _fm.items()}|{'The Odyssey':'the-odyssey','The Debut':'the-debut'}
LBM={_sc[f]['lbs']:s for f,s in _sl.items() if (_sc.get(f) or {}).get('lbs')}; LBN={f'{f.lower()}|{y}':s for f,s in _sl.items() if s not in LBM.values() for y in(2025,2026)}
assert len(LBM)>70 and len(set(LBM.values()))==len(LBM); SHIM=SHIM.replace('LBM_',json.dumps(LBM,separators=(',',':'))).replace('LBN_',json.dumps(LBN,ensure_ascii=False,separators=(',',':')))
os.makedirs(O+'/.github/letterboxd',exist_ok=True); json.dump({'slugs':sorted(LBM),'names':sorted(LBN)},open(O+'/.github/letterboxd/films.json','w'),ensure_ascii=False,indent=0)
shutil.copy('tools/letterboxd/read.py',O+'/.github/letterboxd/read.py'); shutil.copy('tools/letterboxd/profile.txt',O+'/.github/letterboxd/profile.txt'); os.makedirs(O+'/.github/workflows',exist_ok=True); shutil.copy('tools/letterboxd/letterboxd.yml',O+'/.github/workflows/letterboxd.yml')
r('<script>\n(function(){\n// name of each screen',SHIM)
# a tapped notification opens the page it is about
r("show('home');\n})();","function told(k){if(k==='soon'){if(now!=='home'){trail=[];show('home')}f.home.contentWindow.postMessage({oscarsSoon:1},'*');return}if(f[k]&&now&&k!==now){trail=[];show(k)}}if('serviceWorker'in navigator)navigator.serviceWorker.addEventListener('message',function(e){if(e.data&&e.data.go)told(e.data.go)});show('home');var gm=/[#&]go=(soon|ratings|picks|movies|moods)/.exec(location.hash);if(gm){history.replaceState(null,'',location.pathname);setTimeout(function(){told(gm[1])},900)}\n})();")
open(O+'/index.html','w').write(h)
# every page knows the clock area before it draws its first line, not only when it has finished loading
for x in sorted(os.listdir(O+'/screens')):
    if x=='watch.html': continue
    t=open(f'{O}/screens/{x}').read(); i=re.search(r'<head[^>]*>',t,re.I).end(); open(f'{O}/screens/{x}','w').write(t[:i]+"<script>try{var u=parent!==window&&parent.UPV;if(u){var q=document.documentElement.style;q.setProperty('--up',u+'px');q.setProperty('--ut',u+16+'px');q.setProperty('--uf','58px')}}catch(e){}</script>"+t[i:])
# the app got a new name and icon: whoever has the old icon on the phone gets one card that hands over a link with everything saved
im=__import__('io').BytesIO(); icon(168).save(im,'WEBP',quality=88); im=__import__('base64').b64encode(im.getvalue()).decode()
BK=open('tools/bell/public.txt').read().split()
CARD="""<style>.mvc{position:absolute;inset:0;z-index:20;display:flex;align-items:flex-end;background:rgba(23,8,5,.62);opacity:0;transition:opacity .25s}.mvc.in{opacity:1}.mvc>div{width:100%;background:#fff1d6;color:#2b0f0a;padding:28px 24px 36px;transform:translateY(100%);transition:transform .36s cubic-bezier(.2,.8,.2,1)}.mvc.in>div{transform:none}.mvc header{display:flex;gap:18px;align-items:center}.mvc img{width:84px;height:84px;border-radius:19px;flex:none}.mvc h2{font:300 34px/34px Fr,serif;margin:0;letter-spacing:-.01em}.mvc h2 strong{font-weight:800}.mvc p{font-size:16px;line-height:23px;margin:18px 0 0}.mvc ol{list-style:none;margin:16px 0 0;padding:0;border-top:1px solid rgba(43,15,10,.3)}.mvc li{display:flex;gap:14px;font-size:16px;line-height:22px;padding:11px 0;border-bottom:1px solid rgba(43,15,10,.3)}.mvc li b{font:700 22px/22px Fr,serif;width:14px;color:#c01a2b}.mvc button{display:block;text-align:center;justify-content:center;padding:0;width:100%;height:52px;margin-top:20px;background:#c01a2b;color:#fff8ea;font:500 17px/52px Jost,sans-serif;border:0;border-radius:26px}.mvc button+button{margin-top:4px;background:none;color:#2b0f0a;height:44px;line-height:44px;margin-bottom:-12px}</style><script>(function(){var W=parent,L;try{L=W.localStorage;if(W===window||!W.MOVE||L.getItem('sealed')||!(W.STAND||W.navigator.standalone||W.matchMedia('(display-mode: standalone)').matches))return;var a=JSON.parse(L.getItem('sealed-later')||'[]'),day=new Date().toDateString();if(a.length>2||a.indexOf(day)>=0)return}catch(e){return}
setTimeout(function(){var c=document.createElement('div');c.className='mvc';c.setAttribute('role','dialog');c.setAttribute('aria-label','New name and icon');c.innerHTML='<div><header><img alt="" src="data:image/webp;base64,IMG_"><h2>The app is now called <strong>Sealed</strong></h2></header><p>To get the new icon, add the app to your phone again. This link brings your picks, scores and reviews with it.</p><ol><li><b>1</b>Copy your link and paste it in Safari</li><li><b>2</b>Tap Share, then Add to Home Screen</li><li><b>3</b>Check your picks, then delete the old icon</li></ol><button>Copy my link</button><button>Not now</button></div>';document.getElementById('app').appendChild(c);c.offsetWidth;c.classList.add('in');var b=c.querySelectorAll('button');
b[0].onclick=function(){var u=W.MOVE(),ok=function(){b[0].textContent='Copied, now paste it in Safari';b[1].textContent='Close'},old=function(){var t=document.createElement('textarea');t.value=u;c.appendChild(t);t.select();document.execCommand('copy');t.remove();ok()};try{W.navigator.clipboard.writeText(u).then(ok,old)}catch(e){old()}};
b[1].onclick=function(){a.push(day);L.setItem('sealed-later',JSON.stringify(a));c.classList.remove('in');setTimeout(function(){c.remove()},380)}},1600)})()</script>""".replace('IMG_',im)
q=open(O+'/screens/home.html').read(); i=q.rindex('</body>'); open(O+'/screens/home.html','w').write(q[:i]+CARD+open('tools/bell/card.html').read().replace('PUB_',BK[0]).replace('BOX_',BK[1]).replace('TOPIC_',BK[2])+q[i:])
# iPad and PC (tools/wide.py): only once tools/wide.on exists
WIDE=os.path.exists('tools/wide.on')
if WIDE:
    import sys; sys.path.insert(0,'tools'); import wide; wide.apply(O)
    mf=json.load(open(O+'/manifest.webmanifest')); mf.pop('orientation',None); json.dump(mf,open(O+'/manifest.webmanifest','w'))
fs=sorted(os.path.relpath(os.path.join(d,x),O) for d,_,l in os.walk(O) if '.github' not in d for x in l); v=hashlib.sha256(b''.join(open(O+'/'+x,'rb').read() for x in fs)).hexdigest()[:10]
hs=lambda x:hashlib.sha256(open(O+'/'+x,'rb').read()).hexdigest()[:12]
open(O+'/sw.js','w').write("const V='oscars-%s',L=%s;\n"%(v,json.dumps({('./' if x=='index.html' else x):hs(x) for x in fs if not x.startswith(('films/','stories/','wide/'))}))+'''// an update only fetches the pages that changed; the others are taken over from the version before
self.addEventListener('install',e=>e.waitUntil((async()=>{const c=await caches.open(V),K=(await caches.keys()).filter(k=>k.startsWith('oscars-')&&k!==V);let o=null,M={};for(const k of K.reverse()){const q=await caches.open(k),m=await q.match('__list');if(m){o=q;M=await m.json();break}}
for(const u in L){if(o&&M[u]===L[u]){const r=await o.match(u);if(r){await c.put(u,r);continue}}await c.add(new Request(u,{cache:'reload'}))}await c.put('__list',new Response(JSON.stringify(L)));await self.skipWaiting()})()));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('oscars-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
// a film is kept on the phone from the first time it is opened, and fetched again only when it changed
if(u.pathname.includes('/films/')){e.respondWith(caches.open('films').then(c=>c.match(e.request).then(r=>r||fetch(e.request).then(n=>{if(n.ok){const k=n.clone();c.delete(e.request,{ignoreSearch:true}).then(()=>c.put(e.request,k))}return n}).catch(x=>c.match(e.request,{ignoreSearch:true}).then(o=>{if(o)return o;throw x})))));return}
e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request)))});
// the app's own notifications
self.addEventListener('push',e=>{let d={};try{d=e.data.json()}catch(x){}e.waitUntil(self.registration.showNotification(d.title||'Sealed',{body:d.body||'There is something new in the app.',icon:'icon-192.png',badge:'icon-192.png',data:{go:d.go||'home'}}))});
self.addEventListener('notificationclick',e=>{e.notification.close();const go=e.notification.data&&e.notification.data.go||'home';e.waitUntil(clients.matchAll({type:'window',includeUncontrolled:true}).then(l=>{if(l.length){l[0].postMessage({go});return l[0].focus()}return clients.openWindow('./'+(go==='home'?'':'#go='+go))}))});
''')
if WIDE: # the wide pages are kept from the first time a large window uses them, never fetched by a phone: styles and scripts carry their version, pictures are asked for anew and kept for when there is no connection
    t=open(O+'/sw.js').read(); k="if(u.pathname.includes('/films/')){"; assert t.count(k)==1
    t=t.replace(k,"if(u.pathname.includes('/wide/')&&!u.search){e.respondWith(caches.open('films').then(c=>fetch(e.request).then(n=>{if(n.ok)c.put(e.request,n.clone());return n}).catch(x=>c.match(e.request).then(o=>{if(o)return o;throw x}))));return}\nif(u.pathname.includes('/films/')||u.pathname.includes('/wide/')){"); open(O+'/sw.js','w').write(t)
open(O+'/.nojekyll','w').close(); print(v,round(sum(os.path.getsize(O+'/'+x) for x in fs)/1e6,2),'MB',len(fs),'files')
