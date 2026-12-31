"the phone app: one screen at a time, each screen a file of its own"
import os,glob,shutil,base64
shutil.rmtree('app',ignore_errors=True); os.makedirs('app/screens')
one=lambda k:open(glob.glob(f'new/{k}*')[0]).read()
F={'home':open('home/bold3.html').read(),'moods':open('home/mood.html').read(),'picks':open('home/picks.html').read(),'movies':open('home/movies.html').read(),'soon':open('home/soon.html').read(),'odyssey':open('home/one-6505fe2c.html').read(),'debut':open('home/one-501ab8a7.html').read(),'shortlists':one('8cdcae28').replace('height: 844px; position: relative','height: 100vh; position: relative'),'watch':one('d8901c94').replace('height: 844px; position: relative','height: 100vh; position: relative')}
import json,sys; sys.path.insert(0,'tools'); import paint as PT
FM=json.load(open('home/films-map.json')); shutil.copytree('out/films','app/films'); os.rename('app/films/film.html','app/screens/film.html')
for k in('shortlists','watch'): assert 'height: 100vh' in F[k]
TOUCH='''<script>(function(){var P=function(m){parent!==window&&parent.postMessage(m,'*')},dn=0,up=function(){if(dn){dn.style.scale='';dn=0}};
addEventListener('pointerdown',function(e){var a=e.target.closest&&e.target.closest('a[href$=".dc.html"]:not(nav a)');if(!a)return;var i=a.querySelector('img,[style*=background],.i')||a,r=i.getBoundingClientRect(),m=/^film-([a-z0-9-]+)[.]/.exec(a.getAttribute('href'));P({oscarsTap:[r.left+r.width/2,r.top+r.height/2],film:m?m[1]:''});dn=a;a.style.transition='scale .16s ease-out';a.style.scale='.97'},{passive:true});['pointerup','pointercancel'].forEach(function(t){addEventListener(t,up,{passive:true})});
addEventListener('message',function(e){var d=e.data;if(e.source!==parent||!d||!d.oscarsIn)return;[].forEach.call(document.getElementById('app').children,function(x){if(x.tagName!=='NAV'&&x.offsetWidth&&getComputedStyle(x).transform==='none')x.animate([{transform:'translateX('+32*d.oscarsIn+'px)'},{transform:'none'}],{duration:340,easing:'cubic-bezier(.22,1,.36,1)'})})})})()</script>'''
# the menu reaches a little past the edge, so that no line of the page shows under it on odd screen sizes
TOUCH+='<style>nav:after{content:"";position:absolute;left:0;right:0;top:calc(100% - 1px);height:6px;background:var(--nb,#2b0f0a)}</style>'
for k in('home','movies','moods','picks','soon'): assert F[k].count('</body>')==1; F[k]=F[k].replace('</body>',TOUCH+'</body>')
TOP={'moods':'.top{height:calc(392px + var(--ut,0px));background:radial-gradient(230px 230px at 50% calc(128px + var(--ut,0px)),#b8434a,#7c2430 58%,#5b1722)}.top>:not(.ln){translate:0 var(--ut,0px)}.sheet .x{top:calc(12px + var(--ut,0px));margin-top:calc(12px + var(--ut,0px))}.sheet .hd3{padding-top:calc(24px + var(--ut,0px))}nav{--nb:#3a1017;--ni:#fff0d8}',
'picks':'.th{height:calc(500px + var(--ut,0px))}.dn{height:calc(438px + var(--ut,0px))}.th>*,.dn>:not(.hf),.dn>.hf>*{translate:0 var(--ut,0px)}.th:before{height:calc(300px + var(--ut,0px))}.dn:after{margin-top:var(--ut,0px)}.sheet{padding-top:calc(28px + var(--ut,0px))}.sheet .x{top:0}nav{--nb:#362551;--ni:#f6ead8}.rose nav{--nb:#5b1722}.duo nav{--nb:#2c1330}',
'soon':'.led{height:calc(492px + var(--uf,0px));background:radial-gradient(330px 330px at 50% calc(262px + var(--uf,0px)),#fff6df,#ecdcb6 62%,#cdb786)}.led:before{margin-top:var(--uf,0px)}.led>*{translate:0 var(--uf,0px)}.led:after{content:"";position:absolute;left:0;right:0;top:0;height:var(--uf,0px);background:url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' width=\'390\' height=\'29\'%3E%3Cpath d=\'M0 0h23v29H0zM367 0h23v29h-23z\' fill=\'%2314223a\'/%3E%3Cg fill=\'%23f3e6c5\'%3E%3Crect x=\'6\' y=\'8\' width=\'11\' height=\'16\' rx=\'3\'/%3E%3Crect x=\'373\' y=\'8\' width=\'11\' height=\'16\' rx=\'3\'/%3E%3C/g%3E%3C/svg%3E")}nav{--nb:#14223a;--ni:#f3e6c5}',
'home':'.sheet{padding-top:calc(28px + var(--ut,0px))}.sheet .x{top:0}.sheet.bl{padding:0}.sheet.bl .x{top:calc(12px + var(--ut,0px));margin-top:calc(12px + var(--ut,0px))}.sheet.bl .mq{height:calc(340px + var(--ut,0px));margin-top:calc(-56px - var(--ut,0px))}.sheet.bl .mq svg{height:100%;width:100%}.sheet.bl .mq h2{margin-top:var(--ut,0px)!important}'}
for k,c in TOP.items(): assert F[k].count('</head>')>=1; F[k]=F[k].replace('</head>','<style>'+c+'</style></head>',1)
F['home']=F['home'].replace('viewBox="0 0 390 340" width="390" height="340" aria-hidden="true"><defs>','viewBox="0 0 390 340" preserveAspectRatio="none" width="390" height="340" aria-hidden="true"><defs>')
GES='<script>'+open('tools/gesture.js').read()+'</script>'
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
var S={home:['Home','#2b0f0a'],moods:['Moods','#3a1017'],movies:['Movies','#e23b1e'],picks:['My predictions','#362551'],soon:['Coming soon','#14223a'],odyssey:['The Odyssey','ODY_'],debut:['The Debut','DEB_'],shortlists:['Shortlists','#2b0f0a'],watch:['Where to watch','#2b0f0a']};
var TO={Main:'home',Mood:'moods',Movies:'movies',Picks:'picks',Soon:'soon',Results:'shortlists',Film:'odyssey',Poster:'odyssey',Debut:'debut',DebutPoster:'debut',Watch:'watch'};
// every other film: name, colour and version; the page itself is one, filled in with the film that was tapped
var FB=FILMS_,cur='';
var b=document.getElementById('b'),f={},now='',trail=[];
Object.keys(S).forEach(function(k){var x=document.createElement('iframe');x.title=S[k][0];x.tabIndex=-1;f[k]=x;b.appendChild(x)});
function load(k){if(f[k].dataset.on)return;f[k].dataset.on=1;f[k].src='screens/'+k+'.html'}
// inside a viewer with its own top bar the room kept for the clock is not needed
function size(){var w=innerWidth,wide=w>600,T=!wide&&Math.max(screen.height,screen.width)-innerHeight>60?22*w/390:0,h=innerHeight+T,s,H;if(wide){s=Math.min(1.35,(h-32)/844);H=844}else{s=w/390;H=h/s;if(H<654){H=654;s=h/H}}
document.documentElement.classList.toggle('wide',wide);Object.keys(f).forEach(function(k){f[k].style.height=H+'px';f[k].style.transform='translate('+(w-390*s)/2+'px,'+(wide?(h-H*s)/2:-T)+'px) scale('+s+')'})}
// the words of a film and its pictures come separately: only the words change with the news
var PK={};function get(u,v){return fetch('films/'+u+'.json'+(window.FILMV?'?v='+v:'')).then(function(r){if(!r.ok)throw 0;return r.json()})}
function data(s){var m=FB[s],k='words-'+m[3];PK[k]=PK[k]||get(k,m[4]).catch(function(){PK[k]=0;throw 0});return Promise.all([PK[k],get(s,m[2])]).then(function(r){return Object.assign({oscarsFilm:'data'},r[0][s],r[1])}).catch(function(){return{oscarsFilm:'none'}})}
// one empty film page always stands ready, so a tapped film only has to be filled in
function spare(){if(f.spare||!FB)return;var x=document.createElement('iframe');x.title='Film';x.tabIndex=-1;x.dataset.on=1;x.src='screens/film.html';f.spare=x;b.appendChild(x);size()}
function film(s){var m=FB[s],x,d,t,was=now,done=false;if(!m)return;cur=s;if(f.film)f.film.remove();x=f.spare||document.createElement('iframe');delete f.spare;f.film=x;x.title=m[0];x.tabIndex=-1;x.style.background=m[1];x.dataset.on=1;S.film=[m[0],m[1]];
x._go=function(){if(done||f.film!==x)return;done=true;clearTimeout(t);if(now===was){if(now!=='film')trail.push(now);show('film')}};x._j=warm===s&&warmed||data(s);if(!x.isConnected){x.src='screens/film.html'+m[1];b.appendChild(x)}size();t=setTimeout(x._go,900);if(x._ready)fill(x)}
var warm='',warmed=0;function fill(x){x._j.then(function(j){if(f.film===x&&!x._sent){x._sent=1;x.contentWindow.postMessage(j,'*');if(j.oscarsFilm==='none')x._go()}})}
addEventListener('message',function(e){var x=f.film,d=e.data;if(d&&d.oscarsFilm==='get'&&f.spare&&e.source===f.spare.contentWindow){f.spare._ready=1;return}if(!x||!d||e.source!==x.contentWindow)return;if(d.oscarsFilm==='get')fill(x);if(d.oscarsFilm==='shown')x._go()});
// going somewhere: a film grows out of the poster that was tapped and shrinks back into it; the five tabs slide the way they lie in the bar
var TABS=['home','movies','moods','picks','soon'],TAP=null,AN=[],calm=matchMedia('(prefers-reduced-motion:reduce)'),EA='cubic-bezier(.22,1,.36,1)';
function move(old,k,back){var a=f[old],z=f[k],i=TABS.indexOf(old),j=TABS.indexOf(k),end=function(){a.classList.remove('was','up')};AN.forEach(function(x){x.finish()});AN=[];if(SK||calm.matches||!z.animate)return;
a.classList.add('was');var w=innerWidth,h=innerHeight,o=TAP||[w/2,h*.45],at=function(s){return{scale:String(s),translate:(o[0]*(1-s)).toFixed(1)+'px '+(o[1]*(1-s)).toFixed(1)+'px'}},put=function(x,q,t,e){var m=x.animate(q,{duration:t,easing:e||EA,fill:'both'});m.onfinish=function(){m.cancel()};AN.push(m);return m},last;
if(i>=0&&j>=0){z.contentWindow.postMessage({oscarsIn:j>i?1:-1},'*');last=put(z,[{opacity:0},{opacity:1}],200,'ease-out')}
else if(back){a.classList.add('up');last=put(a,[at(1),at(.86)],240,'cubic-bezier(.3,0,.8,.15)');put(a,[{opacity:1},{opacity:1,offset:.25},{opacity:0}],240,'linear');put(z,[at(1.03),at(1)],320)}
else{last=put(z,[at(.84),at(1)],380);put(z,[{opacity:0},{opacity:1}],130,'linear');put(a,[at(1),at(1.03)],380)}
last.addEventListener('finish',end);last.addEventListener('cancel',end)}
function show(k,back){load(k);if(k===now)return;var old=now;now=k;if(k==='home')TB=[];else if(old&&!back&&TABS.indexOf(old)>=0&&TABS.indexOf(k)>=0)TB.push(old);Object.keys(f).forEach(function(n){f[n].classList.toggle('on',n===k);f[n].tabIndex=n===k?0:-1});if(old)move(old,k,back);if(k==='film')setTimeout(spare,900);document.body.style.background=S[k][1];
// a film always opens on its poster, whatever was left open; only the way back from Where to watch keeps the details
if((k==='odyssey'||k==='debut')&&old!=='watch')f[k].contentWindow.postMessage({oscarsShow:0,now:1},'*')}
addEventListener('message',function(e){var d=e.data;if(!d||typeof d.oscarsScreen!=='string'||!now||f[now].contentWindow!==e.source)return;var z=/^film-([a-z0-9-]+)[.]dc[.]html$/.exec(d.oscarsScreen);if(z){film(z[1]);return}var k=TO[d.oscarsScreen.replace('.dc.html','')];if(!k)return;
var bk=!!d.back;if(d.back&&trail.length)k=trail.pop();else if(k==='home')trail=[];else if((k==='odyssey'||k==='debut')&&now!=='watch')trail.push(now);show(k,bk)});
// a page being swiped away: the page before it waits underneath, and takes over without a second move
var SK=0,under='',TB=[];addEventListener('message',function(e){var p=e.data&&e.data.oscarsPeek,x=now&&f[now],n;if(p===undefined||p==='ok'||!x||x.contentWindow!==e.source)return;
n=now==='watch'?'odyssey':now==='shortlists'?'home':TABS.indexOf(now)>=0?TB[TB.length-1]||'home':trail[trail.length-1]||'home';if(p===1){AN.forEach(function(q){q.finish()});load(n);under=n;f[n].classList.add('was');x._bg=x.style.background;x.style.background='transparent';e.source.postMessage({oscarsPeek:'ok'},'*')}
else if(under){n=under;under='';x.style.background=x._bg||'';if(p===2){if(now!=='watch'&&TABS.indexOf(now)<0)trail.pop();if(n==='home')trail=[];if(TABS.indexOf(now)>=0)TB.pop();SK=1;show(n,true);SK=0;x.style.background='transparent';setTimeout(function(){x.style.background=x._bg||''},200)}f[n].classList.remove('was')}});
// where the finger landed, and a head start on that film's pictures
addEventListener('message',function(e){var d=e.data,r;if(!d||!d.oscarsTap||!now||f[now].contentWindow!==e.source)return;r=f[now].getBoundingClientRect();TAP=[r.left+d.oscarsTap[0]*r.width/390,r.top+d.oscarsTap[1]*r.width/390];if(d.film&&FB[d.film]&&warm!==d.film){warm=d.film;warmed=data(warm)}});
// a tape coming off the shelf in the shop asks for the front of its box
addEventListener('message',function(e){var s=e.data&&e.data.oscarsCover;if(!s||!FB[s]||!f.movies||e.source!==f.movies.contentWindow)return;if(warm!==s){warm=s;warmed=data(s)}warmed.then(function(j){if(j.art)e.source.postMessage({oscarsCover:s,img:j.mini||j.art},'*')})});
addEventListener('resize',size);size();
f.home.addEventListener('load',function(){document.getElementById('open').classList.add('off');['movies','picks','moods','soon','odyssey','debut','shortlists','watch'].reduce(function(p,k){return p.then(function(){return new Promise(function(r){if(f[k].dataset.on)return r();f[k].addEventListener('load',r,{once:true});load(k);setTimeout(r,8000)})})},Promise.resolve()).then(spare)});
show('home');
})();
'''.replace('ODY_',PT.make(*PT.C['The Odyssey'])['bg']).replace('DEB_',PT.make(*PT.C['The Debut'])['bg']).replace('STATUE',statue).replace('FILMS_',json.dumps({v[0]:[k,v[1],*v[2:]] for k,v in FM.items()},ensure_ascii=False,separators=(',',':')))+open('tools/store.js').read()+'''</script></body></html>''')
print('app MB',round(sum(os.path.getsize(p) for p in glob.glob('app/**/*.*',recursive=True))/1e6,2))
