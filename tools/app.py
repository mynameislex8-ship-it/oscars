"the phone app: one screen at a time, each screen a file of its own"
import os,glob,shutil,base64
shutil.rmtree('app',ignore_errors=True); os.makedirs('app/screens')
one=lambda k:open(glob.glob(f'new/{k}*')[0]).read()
F={'home':open('home/bold3.html').read(),'moods':open('home/mood.html').read(),'picks':open('home/picks.html').read(),'movies':open('home/movies.html').read(),'soon':open('home/soon.html').read(),'odyssey':open('home/one-6505fe2c.html').read(),'debut':open('home/one-501ab8a7.html').read(),'shortlists':one('8cdcae28').replace('height: 844px; position: relative','height: 100vh; position: relative'),'watch':one('d8901c94').replace('height: 844px; position: relative','height: 100vh; position: relative')}
import json,sys; sys.path.insert(0,'tools'); import paint as PT
FM=json.load(open('home/films-map.json')); shutil.copytree('out/films','app/films'); os.rename('app/films/film.html','app/screens/film.html')
for k in('shortlists','watch'): assert 'height: 100vh' in F[k]
for k,h in F.items(): open(f'app/screens/{k}.html','w').write(h)
statue=base64.b64encode(open('home/oscar.webp','rb').read()).decode()
open('app/index.html','w').write('''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Oscars</title>
<meta name="claude:search" content="A phone app for the Oscars race: award categories with a drawn poster each, an awards calendar, film pages with ratings, films by mood, films coming soon and your own ranked predictions. Rich theatre look in gold, sapphire, purple and burgundy. Also: Academy Awards tracker, prediction ballot, film diary.">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Oscars"><meta name="theme-color" content="#2b0f0a">
<style>
html,body{margin:0;height:100%;overflow:hidden;overscroll-behavior:none;background:#2b0f0a}body{transition:background .2s}
.board{position:fixed;inset:0}
.board iframe{position:absolute;top:0;left:0;width:390px;border:0;transform-origin:0 0;visibility:hidden;opacity:0;background:#2b0f0a}
.board iframe.on{visibility:visible;opacity:1;transition:opacity .15s ease-out;z-index:1}
.wide .board iframe{border-radius:32px}
#open{position:fixed;inset:0;z-index:5;display:flex;align-items:center;justify-content:center;background:radial-gradient(60% 45% at 50% 46%,#7a5a1c,#2b0f0a);transition:opacity .3s ease-out}#open i{width:115px;height:360px;background:url(data:image/webp;base64,STATUE) center/contain no-repeat}#open.off{opacity:0;pointer-events:none}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
</style></head><body>
<main class="board" id="b"></main><div id="open" role="status" aria-label="Opening"><i></i></div>
<script>
(function(){
// name of each screen, its title, and the colour around it
var S={home:['Home','#2b0f0a'],moods:['Moods','#3a1017'],movies:['Movies','#0c2f28'],picks:['My predictions','#362551'],soon:['Coming soon','#14223a'],odyssey:['The Odyssey','ODY_'],debut:['The Debut','DEB_'],shortlists:['Shortlists','#2b0f0a'],watch:['Where to watch','#2b0f0a']};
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
function film(s){var m=FB[s],x,d,t,was=now,done=false;if(!m)return;cur=s;if(f.film)f.film.remove();x=f.film=document.createElement('iframe');x.title=m[0];x.tabIndex=-1;x.style.background=m[1];x.dataset.on=1;S.film=[m[0],m[1]];
x._go=function(){if(done||f.film!==x)return;done=true;clearTimeout(t);if(now===was){if(now!=='film')trail.push(now);show('film')}};x.src='screens/film.html'+m[1];b.appendChild(x);size();t=setTimeout(x._go,900);
x._j=data(s)}
addEventListener('message',function(e){var x=f.film,d=e.data;if(!x||!d||e.source!==x.contentWindow)return;if(d.oscarsFilm==='get')x._j.then(function(j){if(f.film===x&&!x._sent){x._sent=1;x.contentWindow.postMessage(j,'*');if(j.oscarsFilm==='none')x._go()}});if(d.oscarsFilm==='shown')x._go()});
function show(k){load(k);if(k===now)return;var old=now;now=k;Object.keys(f).forEach(function(n){f[n].classList.toggle('on',n===k);f[n].tabIndex=n===k?0:-1});document.body.style.background=S[k][1];
// a film always opens on its poster, whatever was left open; only the way back from Where to watch keeps the details
if((k==='odyssey'||k==='debut')&&old!=='watch')f[k].contentWindow.postMessage({oscarsShow:0,now:1},'*')}
addEventListener('message',function(e){var d=e.data;if(!d||typeof d.oscarsScreen!=='string'||!now||f[now].contentWindow!==e.source)return;var z=/^film-([a-z0-9-]+)[.]dc[.]html$/.exec(d.oscarsScreen);if(z){film(z[1]);return}var k=TO[d.oscarsScreen.replace('.dc.html','')];if(!k)return;
if(d.back&&trail.length)k=trail.pop();else if(k==='home')trail=[];else if((k==='odyssey'||k==='debut')&&now!=='watch')trail.push(now);show(k)});
addEventListener('resize',size);size();
f.home.addEventListener('load',function(){document.getElementById('open').classList.add('off');['movies','picks','moods','soon','odyssey','debut','shortlists','watch'].reduce(function(p,k){return p.then(function(){return new Promise(function(r){if(f[k].dataset.on)return r();f[k].addEventListener('load',r,{once:true});load(k);setTimeout(r,8000)})})},Promise.resolve())});
show('home');
})();
'''.replace('ODY_',PT.make(*PT.C['The Odyssey'])['bg']).replace('DEB_',PT.make(*PT.C['The Debut'])['bg']).replace('STATUE',statue).replace('FILMS_',json.dumps({v[0]:[k,v[1],*v[2:]] for k,v in FM.items()},ensure_ascii=False,separators=(',',':')))+open('tools/store.js').read()+'''</script></body></html>''')
print('app MB',round(sum(os.path.getsize(p) for p in glob.glob('app/**/*.*',recursive=True))/1e6,2))
