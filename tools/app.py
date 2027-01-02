"the phone app: one screen at a time, each screen a file of its own"
import os,glob,shutil,base64
shutil.rmtree('app',ignore_errors=True); os.makedirs('app/screens')
one=lambda k:open(glob.glob(f'new/{k}*')[0]).read()
F={'home':open('home/bold3.html').read(),'moods':open('home/mood.html').read(),'picks':open('home/picks.html').read(),'movies':open('home/movies.html').read(),'ratings':open('home/ratings.html').read(),'odyssey':open('home/one-6505fe2c.html').read(),'debut':open('home/one-501ab8a7.html').read(),'watch':one('d8901c94').replace('height: 844px; position: relative','height: 100vh; position: relative')}
import json,sys; sys.path.insert(0,'tools'); import paint as PT
FM=json.load(open('home/films-map.json')); shutil.copytree('out/films','app/films'); os.rename('app/films/film.html','app/screens/film.html'); shutil.copytree('home/stories','app/stories',dirs_exist_ok=True)
assert 'height: 100vh' in F['watch']
TOUCH='''<script>(function(){var P=function(m){parent!==window&&parent.postMessage(m,'*')},dn=0,up=function(){if(dn){dn.style.scale='';dn=0}};
addEventListener('pointerdown',function(e){var a=e.target.closest&&e.target.closest('a[href$=".dc.html"]:not(nav a)');if(!a)return;var i=a,z=0,sl=a.closest('.sl');[].forEach.call((sl||a).querySelectorAll(sl?'.bx':'img,[style*=background],.i'),function(x){var q=x.getBoundingClientRect();if(q.width*q.height>z){z=q.width*q.height;i=x}});var r=i.getBoundingClientRect(),h=r.height/r.width,m=/^film-([a-z0-9-]+)[.]/.exec(a.getAttribute('href'));P({oscarsTap:[r.left+r.width/2,r.top+r.height/2],box:h>1.2&&h<2&&r.width>34?[r.left,r.top,r.width,r.height]:0,film:m?m[1]:''});dn=a;a.style.transition='scale .16s ease-out';a.style.scale='.97'},{passive:true});['pointerup','pointercancel'].forEach(function(t){addEventListener(t,up,{passive:true})});
addEventListener('message',function(e){var d=e.data;if(e.source!==parent||!d||!d.oscarsIn)return;if(d.go&&window.sealedEnter)sealedEnter(d.oscarsIn);var n=document.querySelectorAll('nav a'),o=document.querySelector('nav a.on');if(o&&n[d.from]&&o.animate)o.animate([{transform:'translateX('+(n[d.from].offsetLeft-o.offsetLeft)+'px)'},{transform:'none'}],{duration:460,easing:'cubic-bezier(.32,.72,0,1)',pseudoElement:'::before'});if(o&&o.animate)o.querySelector('svg').animate([{scale:'.8'},{scale:'1'}],{duration:420,easing:'cubic-bezier(.16,1,.3,1)'})})})()</script><style>nav a svg{transition:scale .16s ease-out}nav a:active svg{scale:.86}@media (prefers-reduced-motion:reduce){nav a:active svg{scale:none}}</style>'''
# the menu reaches a little past the edge, so that no line of the page shows under it on odd screen sizes
TOUCH+='<style>nav:after{content:"";position:absolute;left:0;right:0;top:calc(100% - 1px);height:6px;background:var(--nb,#2b0f0a)}</style>'
for k in('home','movies','moods','picks','ratings'): assert F[k].count('</body>')==1; F[k]=F[k].replace('</body>',TOUCH+'</body>')
TOP={'moods':'.top{height:calc(392px + var(--ut,0px));background:radial-gradient(230px 230px at 50% calc(128px + var(--ut,0px)),#b8434a,#7c2430 58%,#5b1722)}.top>:not(.ln){translate:0 var(--ut,0px)}.sheet .x{top:calc(30px + var(--ut,0px));margin-top:calc(30px + var(--ut,0px))}.sheet .hd3{padding-top:calc(24px + var(--ut,0px))}nav{--nb:#3a1017;--ni:#fff0d8}',
'picks':'.th{height:calc(500px + var(--ut,0px))}.dn{height:calc(438px + var(--ut,0px))}.th>*,.dn>:not(.hf),.dn>.hf>*{translate:0 var(--ut,0px)}.th:before{height:calc(300px + var(--ut,0px))}.dn:after{margin-top:var(--ut,0px)}.sheet{padding-top:calc(28px + var(--ut,0px))}nav{--nb:#362551;--ni:#f6ead8}.rose nav{--nb:#5b1722}.duo nav{--nb:#2c1330}',
'home':'.sheet{padding-top:calc(28px + var(--ut,0px))}.sheet.bl{padding:0}.sheet.bl .x{top:calc(30px + var(--ut,0px));margin-top:calc(30px + var(--ut,0px))}.sheet.bl .mq{height:calc(340px + var(--ut,0px));margin-top:calc(-56px - var(--ut,0px))}.sheet.bl .mq svg{height:100%;width:100%}.sheet.bl .mq h2{margin-top:var(--ut,0px)!important}'}
for k,c in TOP.items(): assert F[k].count('</head>')>=1; F[k]=F[k].replace('</head>','<style>'+c+'</style></head>',1)
F['home']=F['home'].replace('viewBox="0 0 390 340" width="390" height="340" aria-hidden="true"><defs>','viewBox="0 0 390 340" preserveAspectRatio="none" width="390" height="340" aria-hidden="true"><defs>')
GES='<script>'+open('tools/gesture.js').read()+'</script><script>'+open('tools/enter.js').read()+'</script>'
for k in F:
    i=F[k].rindex('</body>'); F[k]=F[k][:i]+GES+F[k][i:]
fi=open('app/screens/film.html').read(); i=fi.rindex('</body>') if '</body>' in fi else len(fi); open('app/screens/film.html','w').write(fi[:i]+GES+fi[i:])
for k,h in F.items(): open(f'app/screens/{k}.html','w').write(h)
statue=base64.b64encode(open('home/oscar.webp','rb').read()).decode()
open('app/index.html','w').write('''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Sealed</title>
<meta name="claude:search" content="A phone app for the Oscars race: award categories with a drawn poster each, an awards calendar, film pages with ratings, films by mood, films coming soon and your own ranked predictions. Rich theatre look in gold, sapphire, purple and burgundy. Also: Academy Awards tracker, prediction ballot, film diary.">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Sealed"><meta name="theme-color" content="#2b0f0a">
<style>
html,body{margin:0;height:100%;overflow:hidden;overscroll-behavior:none;background:#2b0f0a}body{transition:background .2s}
.board{position:fixed;inset:0}
.board iframe{position:absolute;top:0;left:0;width:390px;border:0;transform-origin:0 0;visibility:hidden;opacity:0;background:#2b0f0a}
.board iframe.on{visibility:visible;opacity:1;z-index:1}.board iframe.was{visibility:visible;opacity:1;z-index:0}.board iframe.was.up{z-index:2}
.wide .board iframe{border-radius:32px}
#open{position:fixed;inset:0;z-index:5;display:flex;align-items:center;justify-content:center;background:radial-gradient(60% 45% at 50% 46%,#7a5a1c,#2b0f0a);transition:opacity .3s ease-out}#open i{width:115px;height:360px;background:url(data:image/webp;base64,STATUE) center/contain no-repeat}#open.off{opacity:0;pointer-events:none}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
</style></head><body>
<main class="board" id="b"></main><div id="open" role="status" aria-label="Opening"><i></i></div>
<script>
(function(){
// name of each screen, its title, and the colour around it
var S={home:['Home','#2b0f0a'],moods:['Moods','#3a1017'],movies:['Movies','#e23b1e'],picks:['My predictions','#362551'],ratings:['My ratings','#f5a8a4'],odyssey:['The Odyssey','ODY_'],debut:['The Debut','DEB_'],watch:['Where to watch','#2b0f0a']};
var TO={Main:'home',Mood:'moods',Movies:'movies',Picks:'picks',Soon:'home',Ratings:'ratings',Film:'odyssey',Poster:'odyssey',Debut:'debut',DebutPoster:'debut',Watch:'watch'};
// every other film: name, colour and version; the page itself is one, filled in with the film that was tapped
var FB=FILMS_,cur='';
var b=document.getElementById('b'),f={},now='',trail=[];
Object.keys(S).forEach(function(k){var x=document.createElement('iframe');x.title=S[k][0];x.tabIndex=-1;f[k]=x;b.appendChild(x)});
function load(k){if(f[k].dataset.on)return;f[k].dataset.on=1;f[k].src='screens/'+k+'.html'}
// inside a viewer with its own top bar the room kept for the clock is not needed
function size(){var w=innerWidth,wide=w>600,T=!wide&&Math.max(screen.height,screen.width)-innerHeight>60?22*w/390:0,h=innerHeight+T,s,H;if(wide){s=Math.min(1.35,(h-32)/844);H=844}else{s=w/390;H=Math.ceil(h/s);if(H<654){H=654;s=h/H}}
document.documentElement.classList.toggle('wide',wide);Object.keys(f).forEach(function(k){f[k].style.height=H+'px';f[k].style.transform='translate('+(w-390*s)/2+'px,'+(wide?(h-H*s)/2:-T)+'px) scale('+s+')'})}
// the words of a film and its pictures come separately: only the words change with the news
var PK={};function get(u,v){return fetch('films/'+u+'.json'+(window.FILMV?'?v='+v:'')).then(function(r){if(!r.ok)throw 0;return r.json()})}
function data(s){var m=FB[s],k='words-'+m[3];PK[k]=PK[k]||get(k,m[4]).catch(function(){PK[k]=0;throw 0});return Promise.all([PK[k],get(s,m[2])]).then(function(r){return Object.assign({oscarsFilm:'data'},r[0][s],r[1])}).catch(function(){return{oscarsFilm:'none'}})}
// one empty film page always stands ready, so a tapped film only has to be filled in
function spare(){if(f.spare||!FB)return;var x=document.createElement('iframe');x.title='Film';x.tabIndex=-1;x.dataset.on=1;x.src='screens/film.html';f.spare=x;b.appendChild(x);size()}
function film(s){var m=FB[s],x,d,t,was=now,done=false;if(!m)return;cur=s;if(f.film)f.film.remove();x=f.spare||document.createElement('iframe');delete f.spare;f.film=x;x.title=m[0];x.tabIndex=-1;x.style.background=m[1];x.dataset.on=1;S.film=[m[0],m[1]];
x._go=function(){if(done||f.film!==x)return;done=true;clearTimeout(t);if(now===was){x.classList.add('was');requestAnimationFrame(function(){requestAnimationFrame(function(){x.classList.remove('was');if(now!==was||f.film!==x)return;if(now!=='film')trail.push(now);show('film')})})}};x._j=warm===s&&warmed||data(s);if(!x.isConnected){x.src='screens/film.html'+m[1];b.appendChild(x)}size();t=setTimeout(x._go,900);if(x._ready)fill(x)}
var warm='',warmed=0;function fill(x){x._j.then(function(j){if(f.film===x&&!x._sent){x._sent=1;x.contentWindow.postMessage(j,'*');if(j.oscarsFilm==='none')x._go()}})}
addEventListener('message',function(e){var x=f.film,d=e.data;if(d&&d.oscarsFilm==='get'&&f.spare&&e.source===f.spare.contentWindow){f.spare._ready=1;return}if(!x||!d||e.source!==x.contentWindow)return;if(d.oscarsFilm==='get')fill(x);if(d.oscarsFilm==='shown')x._go()});
// going somewhere: a film grows out of the poster that was tapped and shrinks back into it; the five tabs slide the way they lie in the bar
var TABS=['home','movies','moods','picks','ratings'],TAP=null,AN=[],calm=matchMedia('(prefers-reduced-motion:reduce)'),EA='cubic-bezier(.22,1,.36,1)';
function enter(z,d){try{z.contentWindow.sealedEnter(d);return true}catch(e){return false}}
var BOX=null,RS={};function into(x,full,r){if(full)return{scale:'1',translate:'0px 0px',clipPath:'inset(0px 0px 0px 0px round 0px)'};var g=innerWidth/390,q=r[2]/innerWidth,H=parseFloat(x.style.height);return{scale:String(q),translate:r[0].toFixed(1)+'px '+r[1].toFixed(1)+'px',clipPath:'inset(0px 0px '+Math.max(0,H-r[3]/q/g).toFixed(1)+'px 0px round '+(6/q/g).toFixed(1)+'px)'}}
function move(old,k,back){var a=f[old],z=f[k],i=TABS.indexOf(old),j=TABS.indexOf(k),end=function(){a.classList.remove('was','up')};AN.forEach(function(x){x.finish()});AN=[];if(TABS.indexOf(old)>=0&&!back)delete RS[k];if(SK||calm.matches||!z.animate)return;
a.classList.add('was');var w=innerWidth,h=innerHeight,o=TAP||[w/2,h*.45],at=function(s){return{scale:String(s),translate:(o[0]*(1-s)).toFixed(1)+'px '+(o[1]*(1-s)).toFixed(1)+'px'}},put=function(x,q,t,e){var O={duration:t,easing:e||EA,fill:'both'},c=q[0].clipPath&&x.animate(q.map(function(v){return{clipPath:v.clipPath}}),O),b=x.style.transform||'';/* moving and growing is one transform, apart from the cutting: so the phone's graphics chip can do it alone */if(q[0].scale!==undefined)q=q.map(function(v){return{transform:'translate3d('+v.translate.replace(' ',',')+',0) scale('+v.scale+') '+b}});var m=x.animate(q,O);m.onfinish=function(){m.cancel();c&&c.cancel()};AN.push(m);c&&AN.push(c);return m},last;
if(i>=0&&j>=0){var dir=j>i?1:-1,did=enter(z,dir);z.contentWindow.postMessage({oscarsIn:dir,from:i,go:!did},'*');last=put(z,[{opacity:0},{opacity:1}],140,'ease-out')}
else if(back&&RS[old]&&RS[old].from===k&&w<=600){a.classList.add('up');last=put(a,[into(a,1),into(a,0,RS[old].r)],380,'cubic-bezier(.32,.72,0,1)');put(a,[{opacity:1},{opacity:1,offset:.45},{opacity:0,offset:.9},{opacity:0}],380,'linear');put(z,[at(1.03),at(1)],420,'cubic-bezier(.32,.72,0,1)')}
else if(!back&&BOX&&w<=600){RS[k]={from:old,r:BOX};last=put(z,[into(z,0,BOX),into(z,1)],500,'cubic-bezier(.32,.72,0,1)');put(z,[{opacity:0},{opacity:1}],110,'linear');put(a,[at(1),at(1.03)],500,'cubic-bezier(.32,.72,0,1)');enter(z,0)}
else if(back){a.classList.add('up');last=put(a,[at(1),at(.86)],320,'cubic-bezier(.32,.72,0,1)');put(a,[{opacity:1},{opacity:1,offset:.12},{opacity:0,offset:.7},{opacity:0}],320,'linear');put(z,[at(1.03),at(1)],420,'cubic-bezier(.32,.72,0,1)')}
else{last=put(z,[at(.84),at(1)],460,'cubic-bezier(.32,.72,0,1)');put(z,[{opacity:0},{opacity:1}],160,'linear');put(a,[at(1),at(1.03)],460,'cubic-bezier(.32,.72,0,1)')}
if(!back&&!(i>=0&&j>=0)&&!RS[k])enter(z,0);BOX=null;last.addEventListener('finish',end);last.addEventListener('cancel',end)}
// a tab is painted underneath first, for two frames: its pictures are unpacked before anything moves
var HOT=null;function show(k,back){load(k);if(k===now)return;if(!back&&!SK&&now&&!calm.matches&&!document.hidden&&TABS.indexOf(now)>=0&&TABS.indexOf(k)>=0){if(HOT)HOT.classList.remove('was');var z=HOT=f[k],go=function(){if(HOT!==z||!go)return;go=0;HOT=null;z.classList.remove('was');show1(k,back)};z.classList.add('was');requestAnimationFrame(function(){var I=[];try{var w=z.contentWindow;I=[].filter.call(w.document.images,function(i){if(!i.decode||!i.src)return 0;var r=i.getBoundingClientRect();return r.width&&r.top<w.innerHeight&&r.bottom>0&&r.left<w.innerWidth&&r.right>0}).slice(0,24)}catch(e){}Promise.all(I.map(function(i){return i.decode().catch(function(){})})).then(function(){requestAnimationFrame(function(){go&&go()})})});setTimeout(function(){go&&go()},260);return}if(HOT){HOT.classList.remove('was');HOT=null}show1(k,back)}
function show1(k,back){if(k===now)return;var old=now;now=k;if(k==='home')TB=[];else if(old&&!back&&TABS.indexOf(old)>=0&&TABS.indexOf(k)>=0)TB.push(old);Object.keys(f).forEach(function(n){f[n].classList.toggle('on',n===k);f[n].tabIndex=n===k?0:-1});if(old)move(old,k,back);if(k==='film')setTimeout(spare,900);document.body.style.background=S[k][1];
// a film always opens on its poster, whatever was left open; only the way back from Where to watch keeps the details
if((k==='odyssey'||k==='debut')&&old!=='watch')f[k].contentWindow.postMessage({oscarsShow:0,now:1},'*')}
addEventListener('message',function(e){var d=e.data;if(!d||typeof d.oscarsScreen!=='string'||!now||f[now].contentWindow!==e.source)return;var z=/^film-([a-z0-9-]+)[.]dc[.]html$/.exec(d.oscarsScreen);if(z){film(z[1]);return}var k=TO[d.oscarsScreen.replace('.dc.html','')];if(!k)return;
var bk=!!d.back;if(d.back&&trail.length)k=trail.pop();else if(k==='home')trail=[];else if((k==='odyssey'||k==='debut')&&now!=='watch')trail.push(now);show(k,bk)});
// a page being swiped away: the page before it waits underneath, and takes over without a second move
var SK=0,under='',TB=[];addEventListener('message',function(e){var p=e.data&&e.data.oscarsPeek,x=now&&f[now],n;if(p===undefined||p==='ok'||!x||x.contentWindow!==e.source)return;
n=now==='watch'?'odyssey':TABS.indexOf(now)>=0?TB[TB.length-1]||'home':trail[trail.length-1]||'home';if(p===1){AN.forEach(function(q){q.finish()});load(n);under=n;f[n].classList.add('was');x._bg=x.style.background;x.style.background='transparent';e.source.postMessage({oscarsPeek:'ok'},'*')}
else if(under){n=under;under='';x.style.background=x._bg||'';if(p===2){if(now!=='watch'&&TABS.indexOf(now)<0)trail.pop();if(n==='home')trail=[];if(TABS.indexOf(now)>=0)TB.pop();SK=1;show(n,true);SK=0;x.style.background='transparent';setTimeout(function(){x.style.background=x._bg||''},200)}f[n].classList.remove('was')}});
// where the finger landed, and a head start on that film's pictures
addEventListener('message',function(e){var d=e.data,r;if(!d||!d.oscarsTap||!now||f[now].contentWindow!==e.source)return;r=f[now].getBoundingClientRect();var g=r.width/390;TAP=[r.left+d.oscarsTap[0]*g,r.top+d.oscarsTap[1]*g];BOX=d.box?[r.left+d.box[0]*g,r.top+d.box[1]*g,d.box[2]*g,d.box[3]*g]:null;if(d.film&&FB[d.film]&&warm!==d.film){warm=d.film;warmed=data(warm)}});
// a tape coming off the shelf in the shop asks for the front of its box
addEventListener('message',function(e){var s=e.data&&e.data.oscarsCover;if(!s||!FB[s]||!['movies','home','ratings'].some(function(k){return f[k]&&e.source===f[k].contentWindow}))return;if(warm!==s){warm=s;warmed=data(s)}warmed.then(function(j){if(j.art)e.source.postMessage({oscarsCover:s,img:j.mini||j.art},'*')})});
addEventListener('resize',size);size();
f.home.addEventListener('load',function(){document.getElementById('open').classList.add('off');if(now==='home')enter(f.home,0);// the other pages get ready one by one, only while nothing moves and no finger is on the screen; a tab that is asked for earlier comes at once
var Q=['movies','picks','moods','ratings','odyssey','debut','watch'],idle=window.requestIdleCallback?function(g){requestIdleCallback(g,{timeout:1500})}:function(g){setTimeout(g,60)},hand=Date.now();
function feel(x){try{['touchstart','touchmove','scroll','pointerdown'].forEach(function(t){x.contentWindow.addEventListener(t,function(){hand=Date.now()},{passive:true,capture:true})})}catch(e){}}feel(f.home);Object.keys(f).forEach(function(k){if(k!=='home')f[k].addEventListener('load',function(){feel(f[k])})});
(function next(){if(Date.now()-hand<700||AN.length&&AN.some(function(a){return a.playState==='running'}))return setTimeout(next,180);idle(function(){var k=Q.shift();if(!k){spare();return}if(f[k].dataset.on)return next();f[k].addEventListener('load',function(){setTimeout(next,160)},{once:true});load(k)})})()});
show('home');
})();
'''.replace('ODY_',PT.make(*PT.C['The Odyssey'])['bg']).replace('DEB_',PT.make(*PT.C['The Debut'])['bg']).replace('STATUE',statue).replace('FILMS_',json.dumps({v[0]:[k,v[1],*v[2:]] for k,v in FM.items()},ensure_ascii=False,separators=(',',':')))+open('tools/store.js').read()+'''</script></body></html>''')
print('app MB',round(sum(os.path.getsize(p) for p in glob.glob('app/**/*.*',recursive=True))/1e6,2))
