"the same app for its own web address: gold statue icon, full screen, saves on the phone, works offline"
import os,shutil,hashlib,json,re
from PIL import Image,ImageDraw,ImageFilter
O='site'; shutil.rmtree(O,ignore_errors=True); shutil.copytree('app',O)
# ---- icon: the statue in its light, on the app's dark red-brown
def icon(n,pad=.09):
    N=1024; im=Image.new('RGB',(N,N),'#2b0f0a'); px=Image.new('L',(N,N),0); d=ImageDraw.Draw(px)
    for r in range(620,0,-4): d.ellipse((512-r,440-r,512+r,440+r),fill=int(255*(1-r/620)**1.5))
    im.paste(Image.new('RGB',(N,N),'#a8241f'),(0,0),px)
    ray=Image.new('L',(N,N),0); d=ImageDraw.Draw(ray); import math
    for k in range(0,32,2):
        a,b=[2*math.pi*(k+j)/32+.05 for j in(0,1)]; d.polygon([(512,440),(512+1100*math.cos(a),440+1100*math.sin(a)),(512+1100*math.cos(b),440+1100*math.sin(b))],fill=34)
    im.paste(Image.new('RGB',(N,N),'#ffc545'),(0,0),ray)
    s=Image.open('home/oscar.webp').convert('RGBA'); h=int(N*(1-2*pad)); s=s.resize((int(s.width*h/s.height),h),Image.LANCZOS); x,y=(N-s.width)//2,int(N*pad)
    sh=Image.new('L',(N,N),0); sh.paste(s.getchannel('A').point(lambda v:v*150//255),(x,y+16)); im.paste(Image.new('RGB',(N,N),'#160503'),(0,0),sh.filter(ImageFilter.GaussianBlur(20))); im.paste(s,(x,y),s)
    return im.resize((n,n),Image.LANCZOS)
icon(180).save(O+'/apple-touch-icon.png'); icon(192,.12).save(O+'/icon-192.png'); icon(512,.12).save(O+'/icon-512.png'); icon(64,.04).save(O+'/favicon.png'); icon(512).save('home/icon.png')
# no start_url: the installed app keeps the address it was added from
json.dump({'name':'Oscars','short_name':'Oscars','display':'standalone','orientation':'portrait','background_color':'#2b0f0a','theme_color':'#2b0f0a','icons':[{'src':'icon-192.png','sizes':'192x192','type':'image/png'},{'src':'icon-512.png','sizes':'512x512','type':'image/png'}]},open(O+'/manifest.webmanifest','w'))
h=open(O+'/index.html').read()
T=json.load(open('home/tops.json')); G=lambda k:'linear-gradient(90deg,'+','.join(c for i,c in enumerate(T[k]) if not(k=='picks' and i==6))+')'
SO='linear-gradient(90deg,#14223a 5.9%,'+T['soon'][3]+' 5.9% 94.1%,#14223a 94.1%)'
def r(a,b):
    global h
    assert h.count(a)==1,(h.count(a),a[:70]); h=h.replace(a,b)
r('content="width=device-width,initial-scale=1"','content="width=device-width,initial-scale=1,viewport-fit=cover"')
r('<meta name="theme-color" content="#2b0f0a">','<meta name="theme-color" content="#2b0f0a"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="robots" content="noindex"><link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="apple-touch-icon.png"><link rel="icon" href="favicon.png">')
r('</style></head><body>','#sf{position:fixed;left:0;top:0;height:env(safe-area-inset-top);width:0;visibility:hidden}#top{position:fixed;left:0;right:0;top:0;height:0;z-index:4}</style></head><body><i id="sf"></i><div id="top" aria-hidden="true"></div>')
r('T=!wide&&Math.max(screen.height,screen.width)-innerHeight>60?22*w/390:0,','A=wide?0:document.getElementById("sf").offsetHeight,T=wide?0:A?22*w/390-A:Math.max(screen.height,screen.width)-innerHeight>40?22*w/390:0,')
r("addEventListener('resize',size);size();","""addEventListener('resize',size);size();
// the strip behind the clock takes the colour of the page under it
var C={moods:'M_',movies:'V_',picks:'P_',soon:'S_',odyssey:'#2b0f0a',debut:'#5c0f12',shortlists:'#2b0f0a',watch:'#2b0f0a'};
function strip(){var t=document.getElementById('top'),a=document.getElementById('sf').offsetHeight;t.style.height=(innerWidth>600?0:a)+'px';if(!now)return;var c=now==='film'?S.film[1]:C[now];if(now==='home')try{var h=f.home.contentDocument.getElementById('h');c=h.classList.contains('dk')||h.parentNode.scrollTop>40?'#2b0f0a':getComputedStyle(h).getPropertyValue('--f')||'#2b0f0a'}catch(e){c='#2b0f0a'}t.style.background=c||'#2b0f0a'}
setInterval(strip,250);""".replace('M_',G('moods')).replace('V_',G('movies')).replace('P_',G('picks')).replace('S_',SO))
SHIM='''<script>
// saving on this phone only; nothing is sent anywhere
window.FILMV=1;
(function(){var K='oscars-app',D={};try{D=JSON.parse(localStorage.getItem(K))||{}}catch(e){}
function keep(){localStorage.setItem(K,JSON.stringify(D))}
var m=/[#&]saved=([^&]+)/.exec(location.hash);if(m)try{var b=JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(m[1].replace(/-/g,'+').replace(/_/g,'/')),function(c){return c.charCodeAt(0)}))),n=0;Object.keys(b).forEach(function(k){if(/^[a-z0-9-]{1,80}$/.test(k)&&!D[k]&&b[k]&&typeof b[k]==='object'){D[k]=b[k];n++}});if(n)keep()}catch(e){}
var last=function(p){return p.split('/').pop()};
window.claude={use:async function(n){if(n==='user')return{id:async function(){return'me'}};if(n==='db')return{collection:function(){return{get:async function(){return{metadata:{fromCache:false},docs:Object.keys(D).map(function(k){return{data:function(){return D[k]}}})}}}},doc:function(p){return{set:async function(v){D[last(p)]=v;keep()}}}};return null}};
if(navigator.storage&&navigator.storage.persist)navigator.storage.persist();
// a newer version replaces the app, never what is saved: at once just after opening, otherwise the next time the app is left or opened
if('serviceWorker'in navigator){var W=navigator.serviceWorker,had=!!W.controller,t0=Date.now(),fresh=false,go=function(){if(fresh){fresh=false;location.reload()}};
W.addEventListener('controllerchange',function(){if(!had){had=true;return}fresh=true;if(Date.now()-t0<8000||document.hidden)go()});
W.register('sw.js').then(function(r){document.addEventListener('visibilitychange',function(){if(document.hidden)setTimeout(function(){if(document.hidden)go()},1500);else{t0=Date.now();fresh?go():r.update().catch(function(){})}})})}})();
</script>
<script>
(function(){
// name of each screen'''
r('<script>\n(function(){\n// name of each screen',SHIM)
open(O+'/index.html','w').write(h)
fs=sorted(os.path.relpath(os.path.join(d,x),O) for d,_,l in os.walk(O) for x in l); v=hashlib.sha256(b''.join(open(O+'/'+x,'rb').read() for x in fs)).hexdigest()[:10]
open(O+'/sw.js','w').write("const V='oscars-%s',L=%s;\n"%(v,json.dumps(['./']+[x for x in fs if x!='index.html' and not x.startswith('films/')]))+'''self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(L.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('oscars-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
// a film is kept on the phone from the first time it is opened, and fetched again only when it changed
if(u.pathname.includes('/films/')){e.respondWith(caches.open('films').then(c=>c.match(e.request).then(r=>r||fetch(e.request).then(n=>{if(n.ok){const k=n.clone();c.delete(e.request,{ignoreSearch:true}).then(()=>c.put(e.request,k))}return n}).catch(x=>c.match(e.request,{ignoreSearch:true}).then(o=>{if(o)return o;throw x})))));return}
e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request)))});
''')
open(O+'/.nojekyll','w').close(); print(v,round(sum(os.path.getsize(O+'/'+x) for x in fs)/1e6,2),'MB',len(fs),'files')
