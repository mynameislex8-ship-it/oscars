/* A movie on iPad and PC (film, odyssey, debut).
   L, 1024 and wider: the picture stays at the left from top to bottom, number and details scroll at the right.
   M, 700 to 1023: the picture over the full width, number and awards on it, the details below.
   On a phone nothing here runs: the page's own functions are only replaced while the window is wide, and put back when it is narrow. */
(function(){
// the film page empties its body when the movie arrives: the rules for wide windows must stand in the head
[].forEach.call(document.body.querySelectorAll('link[rel=stylesheet]'),function(l){document.head.appendChild(l)});
var mode='',O=null,wp,wd,wh,home=[],calm2=matchMedia('(prefers-reduced-motion: reduce)');
// M: which movies show their wide still instead of the upright poster, and where the face is (share of the height)
var WIDE1='once-upon-a-time-in-the-middle-east la-bola-negra the-bend-in-the-river minotaur naza benimana behemoth you-can-see-everything linda-perry-let-it-die-here fjord one-in-a-million the-dreamed-adventure to-hold-a-mountain steal-this-story-please rose artificial wildwood the-only-living-pickpocket-in-new-york'.split(' '),
 POSTER='obsession queen-at-sea hoppers i-love-boosters the-sheep-detectives iron-boy remake the-hunger-games-sunrise-on-the-reaping'.split(' '),
 SAME='i-love-boosters being-heumann tangles wicker club-kid coward the-devil-wears-prada-2 musk the-further-mis-adventures-of-cliff-booth forgotten-island queen-at-sea remake disclosure-day toy-story-5 spider-man-brand-new-day shaun-the-sheep-the-beast-of-mossy-bottom'.split(' '),
 FY={obsession:.437,'heart-of-the-beast':.12,'maserati-the-brothers':.2,'i-love-boosters':.12,'the-sheep-detectives':.28,'remake':.8,'iron-boy':.72,'queen-at-sea':.9,'the-odyssey':.36,'the-debut':.52};
function kind(){return innerWidth>=1024?'L':innerWidth>=700?'M':''}
function here(){return document.getElementById('scr')}
function q(s,e){return(e||document).querySelector(s)}
function px(e,p){return parseFloat(e.style[p])||0}
function move(e,to){if(!home.some(function(h){return h[0]===e})){var m=document.createComment('');e.parentNode.insertBefore(m,e);home.push([e,m])}to.appendChild(e)}
function build(k){
  var s=here(),f=q('.flow',s);
  if(!wp){wp=document.createElement('div');wp.className='wpi';wd=document.createElement('div');wd.className='wde';wh=document.createElement('div');wh.className='whe'}
  f.appendChild(wp);f.appendChild(wd);
  move(q('.pin:not(.up)',s),wp);move(q('.pin.up',s),wp);if(k==='L')move(q('.lg',s),wp);
  wd.appendChild(wh);if(k==='M')move(q('.lg',s),wh);move(q('.by',s),wh);move(q('.me',s),wh);move(q('.po',s),wh);move(q('.de',s),wd);
}
function undo(){home.forEach(function(h){h[1].parentNode.insertBefore(h[0],h[1]);h[1].remove()});home=[];[wp,wd,wh].forEach(function(e){e&&e.remove()});
  var s=here(),i=q('.pin .im',s);['--pw','--rw','--ph','--ix','--iy','--iw','--ih','--lgw'].forEach(function(v){s.style.removeProperty(v)});i.style.removeProperty('background-image');s.classList.remove('wL','wM','nop','clr','sde','noc','nar','few');[].forEach.call(s.querySelectorAll('.hdp'),function(e){e.remove()})}
// the picture: as large as its place, whole face or subject in sight; printed titles of posters stay under the colour the movie's own lettering stands on
var I0=null;
function picture(k){var s=here(),i=q('.pin .im',s);if(!I0)I0={l:px(i,'left'),t:px(i,'top'),w:px(i,'width'),h:px(i,'height')};
  var W=innerWidth,H=s.clientHeight||innerHeight,own=s.classList.contains('own'),r=I0.h/I0.w,cut=I0.w>413,ph=q('#cast .ph',s),still=ph&&!ph.classList.contains('np')&&!/^the-(odyssey|debut)$/.test(SLUG),pw,hh,w,h,x,y,use=false;
  if(k==='L'){pw=Math.min(W*.45,H*.72);if(W<1300)pw=Math.max(H*.6,Math.min(pw,W*.425));pw=Math.round(pw);hh=H;
    h=Math.max(H,pw*r);if(!own&&cut)h=Math.max(h,H*.74*I0.h/550);w=h/r;x=-(w-pw)*(I0.w>390?-I0.l/(I0.w-390):.5);y=I0.t*h/I0.h;if(SLUG==='the-debut'){h*=1.05;w=h/r;x*=1.05;y=-.105*h}
  }else{pw=W;hh=Math.round(H*.55);use=still&&(own?POSTER.indexOf(SLUG)<0:WIDE1.indexOf(SLUG)>=0);
    if(use){w=Math.max(pw,hh);h=w;x=(pw-w)/2;y=-(h-hh)*.1}
    else{w=pw;h=w*r;x=0;var m=(s.parentNode&&getComputedStyle(s).getPropertyValue('--t1')||'').match(/,\s*(-?[\d.]+)px/),fy=FY[SLUG]!==undefined?FY[SLUG]:m?(95-m[1])/(390*r):.3;y=-Math.min(Math.max(0,fy*h-hh*.42),Math.max(0,h-hh))}}
  if(use)i.style.setProperty('background-image',getComputedStyle(ph).backgroundImage,'important');else i.style.removeProperty('background-image');
  // the closing still is left out where the same photo already stands large on the page
  s.classList.toggle('noc',!q('#cast h2',s));s.classList.toggle('clr',!own&&!cut);s.classList.toggle('nop',!still||SAME.indexOf(SLUG)>=0||(k==='L'?!own&&!cut:use));
  var V={'--pw':pw,'--rw':k==='L'?W-pw:W,'--ph':hh,'--ix':x,'--iy':y,'--iw':w,'--ih':h};for(var v in V)s.style.setProperty(v,V[v].toFixed(1)+'px');document.documentElement.style.setProperty('--opw',pw+'px')}
// a long ticket leaves room under the statue: the cast moves up into it
function beside(){var s=here(),o=q('#oscars',s),c=q('#cast',s),t=q('.big3',o),z=q('.osc',o),h=q('h2',c),l=q('.ca3',c),p=q('.ph',c);s.classList.remove('sde');if(!mode||!h||!l||!o.offsetHeight)return;
  var O=o.getBoundingClientRect(),T=t.getBoundingClientRect(),y=z.offsetTop+z.offsetHeight+44,free=T.bottom-O.top-y,w=T.left-O.left-(mode==='L'?40:32)-28;if(free<250||w<205)return;s.classList.toggle('nar',w<300);
  s.style.setProperty('--ov',(O.height-y).toFixed(1)+'px');s.style.setProperty('--lf',w.toFixed(1)+'px');s.classList.add('sde');var e=l.getBoundingClientRect().bottom-o.getBoundingClientRect().bottom;s.style.setProperty('--up2',Math.max(40,40-e).toFixed(1)+'px')}
// one digit and a short list on L: the number grows, and the ticket stands beside it under the awards
function few(k){var s=here(),a=q('.po>a',s),c=a&&a.children,n,u,d;s.classList.remove('few');if(k!=='L'||!c||c.length<2)return;n=c[0].children[0];if(n.textContent.trim().length>1||c[1].children.length>2)return;
  s.classList.add('few');u=n.getBoundingClientRect().bottom;d=c[1].lastElementChild.getBoundingClientRect().bottom;s.style.setProperty('--up3',Math.max(120,u-d-28).toFixed(1)+'px')}
// ---- sharp pictures: the packed one is there at once, the large file is laid over it when it is ready; what is not in the list is never asked for
var HD='../wide/hd/',LIST=null,got={},seeS=false,io=null;
function real(){var g=1;try{g=frameElement.getBoundingClientRect().width/innerWidth||1}catch(e){}return g*(window.devicePixelRatio||1)}
function file(n){return HD+n+'.webp'+(/^([td]-(os|gg|cc|ba|ac)|statue|strip|beams|glow)$/.test(n)?'':'?v='+LIST[n][2])} // the objects are named without a version in film.css, so they are asked for the same way
function load(n){if(!LIST||!LIST[n])return Promise.reject();return got[n]||(got[n]=new Promise(function(y,z){var i=new Image;i.decoding='sync';i.onload=function(){(i.decode?i.decode():Promise.resolve()).then(function(){y(i)},z)};i.onerror=z;i.src=file(n)}).catch(function(e){delete got[n];throw e}))}
// over: the packed picture's own box. want: how many points the screen really shows across
function lay(over,n,want,have){var o=q('.hdp',over);if(o&&o.dataset.n!==n){o.remove();o=null}if(o||!n||!LIST||!LIST[n]||want<have*1.1||LIST[n][0]<have*1.1)return;
  load(n).then(function(i){if(!mode||over.dataset.w!==n||q('.hdp',over))return;var c=i.cloneNode();c.className='hdp';c.alt='';c.dataset.n=n;c.decoding='sync';c.setAttribute('aria-hidden','true');(c.decode?c.decode().catch(function(){}):Promise.resolve()).then(function(){if(!mode||over.dataset.w!==n||q('.hdp',over))return;over.insertBefore(c,over.firstChild);if(!calm2.matches&&c.animate)c.animate([{opacity:0},{opacity:1}],{duration:260,easing:'ease-out'})})}).catch(function(){})}
function sharp(){var s=here();if(!mode||!s||!LIST)return;var g=real(),i=q('.pin .im',s),w=parseFloat(s.style.getPropertyValue('--iw')),still=!!i.style.getPropertyValue('background-image'),n=SLUG+(still?'-s':'');
  i.dataset.w=n;lay(i,n,w*g,still?800:SLUG==='the-odyssey'?1000:860);
  var p=q('#cast .ph',s);p.dataset.w=SLUG+'-s';if(s.classList.contains('nop')){var o=q('.hdp',p);o&&o.remove()}else if(seeS)lay(p,SLUG+'-s',Math.max(p.offsetWidth,p.offsetHeight)*g,800);
  if(!io&&window.IntersectionObserver){io=new IntersectionObserver(function(e){if(e.some(function(x){return x.isIntersecting})){seeS=true;io.disconnect();sharp()}},{root:s,rootMargin:'900px 0px'});io.observe(p)}}
// trophies, statue, strip and beams come in the quiet moment after the picture
function things(){var s=here();if(!mode||!s||!LIST)return;var g=real(),H=document.documentElement,all=function(c,l){if(H.classList.contains(c)||l.some(function(n){return!LIST[n]}))return;Promise.all(l.map(load)).then(function(){H.classList.add(c)}).catch(function(){})},K=['os','gg','cc','ba','ac'].filter(function(k){return q('.shf .t-'+k,s)});
  all('hdt',K.filter(function(k){return q('.ov .ph3 .t-'+k)}).map(function(k){return't-'+k}));if(g>1.3)all('hds',K.map(function(k){return'd-'+k}));
  if(q('#oscars .osc',s).offsetHeight*g>790)all('hdo',['statue']);if(innerWidth*g>1000&&parseFloat(s.style.getPropertyValue('--rw'))*g>860)all('hdb',['strip','beams','glow'])}
// The Odyssey and The Debut wait ready behind the app: they ask for nothing before they are opened
function live(){try{return/film[.]html/.test(location.pathname)||frameElement.classList.contains('on')}catch(e){return true}}
function wake(){if(!mode||!live())return;if(LIST)sharp(),setTimeout(things,1400);else fetchList()}
function fetchList(){if(LIST!==null||!mode)return;LIST=0;fetch(HD+'list.json').then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){LIST=j;sharp();setTimeout(things,1400)}).catch(function(){LIST=null})}
function letters(k){var s=here(),l=q('.lg',s),im=q('img',l),t=q('.ty',l),room=k==='L'?px1('--pw')-96:(innerWidth-64)*.47;
  function px1(v){return parseFloat(s.style.getPropertyValue(v))||0}
  if(im){var w0=im._w||(im._w=px(im,'width')||312),h0=px(im,'height')||(im.naturalWidth?w0*im.naturalHeight/im.naturalWidth:90);s.style.setProperty('--lgw',Math.min(room,w0*(k==='L'?1.5:1.08),w0*(k==='L'?150:112)/h0).toFixed(1)+'px')}
  if(t){var z=k==='L'?84:60,m=k==='L'?190:130;t.style.fontSize=z+'px';while(z>30&&(t.scrollWidth>t.clientWidth+1||t.offsetHeight>m)){z-=2;t.style.fontSize=z+'px'}}}
function back(){say({oscarsScreen:'Main.dc.html',back:1})}
function to(i){var e=SC[i];if(!e)return;var y=i?S.scrollTop+e.getBoundingClientRect().top-24:0;S.scrollTo({top:Math.max(0,y),behavior:calm2.matches?'auto':'smooth'})}
// the page's own way from poster to details is switched off: both are on the page at once
function take(){if(O)return;O={draw:draw,glide:glide,rest:rest,stage:stage,side:side,mark:mark,letter:window.letter};if(O.letter)window.letter=function(){if(!mode)return O.letter();letters(mode)};
  window.draw=function(){if(!mode)return O.draw();clean()};
  window.glide=function(t,v){if(!mode)return O.glide(t,v);if(t>0)to(2)};
  window.rest=function(a){if(!mode)return O.rest(a);at=true;S.scrollTop=0;open();wake()};
  window.side=function(i){if(!mode)return O.side(i);to(i)};
  window.mark=function(){if(!mode)return O.mark()};
  window.stage=function(){if(!mode)return O.stage();var h=S.clientHeight,t=stS.getBoundingClientRect().top;if(t>h||t<-1400)return;var v=Math.min(1,Math.max(0,(h-t)/(h*.6)));st.style.opacity=.25+.75*v*v*(3-2*v);st.style.transform=''}}
function clean(){if(run)return;look0().forEach(function(e){e.style.transform=e.style.opacity=''})}
function look0(){return[im,fd,txE,meE,deE,byE,lgE,strip,nm].concat(PARTS)}
function open(){S.classList.add('at');S.classList.remove('on0','pz');strip.inert=false;deE.inert=false;q('.hud').inert=true;q('.bk').setAttribute('aria-label','Back');clean();grow();stage()}
var tries=0;
function apply(){var s=here(),k=kind();if(!s||typeof glide!=='function')return;
  if(!k&&!mode)return;take();
  if(!k){mode='';undo();deE.inert=false;letter0();fit();O.rest(false);return}
  var was=mode;if(was&&was!==k){undo()}
  if(was!==k){if(typeof run==='object'&&run)document.getAnimations&&document.getAnimations().forEach(function(a){try{a.finish()}catch(e){}});run=0;mode=k;build(k);s.classList.add('w'+k);at=true}
  picture(k);letters(k);open();late2();few(k);beside();wake()}
function letter0(){try{O.letter&&O.letter()}catch(e){}}
function late2(){try{late()}catch(e){}}
addEventListener('resize',apply);apply();document.fonts&&document.fonts.ready.then(function(){if(mode){letters(mode);few(mode);beside()}});
addEventListener('load',function(){if(mode){letters(mode);few(mode);beside()}});
// in a wide window a pull or the wheel at the top changes nothing: the way back is the arrow, a swipe to the right, or the keys
addEventListener('wheel',function(e){var s=mode&&here();if(s&&s.contains(e.target))e.stopPropagation()},{passive:true,capture:true});
addEventListener('click',function(e){if(!mode||!e.target.closest)return;if(e.target.closest('.bk')){e.stopImmediatePropagation();e.preventDefault();back()}},true);
addEventListener('keydown',function(e){if(!mode||e.defaultPrevented&&e.key!=='Escape'||e.ctrlKey||e.metaKey||e.altKey)return;var a=document.activeElement,k=e.key;if(q('.ov.on'))return;
  if(/TEXTAREA|INPUT/.test(a.tagName)){if(k==='Escape')a.blur();return}
  // the stars: left and right go from half star to half star
  if(a.matches('[data-r]')&&/^Arrow(Left|Right)$/.test(k)){var L=[].slice.call(document.querySelectorAll('[data-r]')),n=L[L.indexOf(a)+(k==='ArrowRight'?1:-1)];if(n)n.focus();e.preventDefault();return}
  if(k==='Escape'||k==='ArrowLeft'){e.preventDefault();back()}
  else if(k==='Home'||k==='End'){e.preventDefault();S.scrollTo({top:k==='End'?S.scrollHeight:0,behavior:calm2.matches?'auto':'smooth'})}
  else if(k===' '&&!/BUTTON|A/.test(a.tagName)){e.preventDefault();S.scrollBy({top:S.clientHeight*.8*(e.shiftKey?-1:1),behavior:calm2.matches?'auto':'smooth'})}});
})();
