// Motion of the things on a page. Every page sets its own stage: the seal is pressed on, tapes slide along the shelf, the mask turns and the cards deal, the light finds the statue, the days pop up.
// Rules: only translate, scale, rotate and opacity (never the element's own transform); nothing is hidden when this does not run; one soft curve; a whole entrance is over in 0.7 s; the reduced motion setting switches it off.
(function(){if(!Element.prototype.animate||!CSS.supports('translate','1px'))return;
var calm=matchMedia('(prefers-reduced-motion:reduce)'),E='cubic-bezier(.16,1,.3,1)',run=new Set(),WAIT=0,film=/(film|odyssey|debut)[.]html/.test(location.pathname);
function all(q,r){return[].slice.call((r||document).querySelectorAll(q))}
function seen(e){var r=e.getBoundingClientRect();return r.width&&r.bottom>0&&r.top<innerHeight&&r.right>0&&r.left<innerWidth}
function kill(){run.forEach(function(a){a.cancel()});run.clear()}
// m: x, y, s (scale), r (degrees), o (0 = fades in), d duration, w wait, p pseudo element
// everything is one single transform: that is what a phone hands over to its graphics chip, so it stays smooth even while the page is busy
function go(e,m){if(!e)return;var k={},z={},b=getComputedStyle(e,m.p||null).transform;b=b&&b!=='none'?b:'';if(m.x||m.y||m.s||m.r||m.k){k.transform='translate3d('+(m.x||0)+'px,'+(m.y||0)+'px,0)'+(m.r?' rotate('+m.r+'deg)':'')+(m.k?' skewX('+m.k+'deg)':'')+(m.s?' scale('+m.s+')':'')+(b?' '+b:'');z.transform=b||'none'}if(m.o===0)k.opacity=0;
var a=e.animate([k,z],{duration:m.d||460,delay:(m.w||0)+WAIT,easing:E,fill:'backwards',pseudoElement:m.p});run.add(a);a.onfinish=function(){run.delete(a)}}
function each(l,f,step,w){l.filter(seen).slice(0,14).forEach(function(e,i){var m=f(e,i);m.w=(w||0)+Math.min(i*step,260);go(e,m)})}
// the tapes of a shelf slide in together, leaning, and straighten up as they stop: one piece for the phone to move instead of seven
function tapes(l,w){l.filter(seen).slice(0,3).forEach(function(e,i){go(e.parentNode,{x:150,k:-7,d:680,w:(w||0)+i*60})})}
// the days of the month pop up from left to right
function days(w){all('#gd .has').forEach(function(e){if(!seen(e))return;var q=e.getBoundingClientRect();go(e,{s:.72,o:0,d:420,w:(w||0)+Math.round(q.left/50)*26})})}
var STAGE={
'#sl':function(x){each(all('.hd>*'),function(){return{o:0,d:300}},0);each(all('#h .ti>span'),function(){return{x:x,y:34,o:0,d:560}},60,30);go(document.getElementById('sl'),{s:1.42,r:-9,o:0,d:520,w:130})},
'.aisles':function(x){each(all('.fd'),function(){return{y:-10,o:0}},0);each(all('.sg h2,.sg>span'),function(){return{x:x,y:26,o:0,d:560}},50,30);each(all('.pz>svg'),function(){return{x:x*2,y:34,o:0,d:620}},0,60);tapes(all('.rw'),40)},
'#mk':function(x){each(all('#mk svg'),function(){return{x:x,s:.88,r:-9,o:0,d:640}},0);each(all('.top h1'),function(){return{y:18,o:0}},0,90);each(all('#g .c'),function(){return{y:40,o:0,d:520}},45,70);
all('#g .fan').filter(seen).forEach(function(f,i){all('.po',f).forEach(function(p,j){if(j<2)go(p,{x:j?-30:30,d:560,w:150+i*45})})})},
'.th':function(x){go(document.querySelector('.th'),{p:'::before',o:0,d:700});each(all('.th h1,.th .sw'),function(){return{y:-10,o:0}},40);each(all('.th .osc'),function(){return{y:26,o:0,d:640}},0,90);each(all('.th .fl'),function(){return{s:.6,o:0,d:640}},0,90);each(all('.th>svg'),function(){return{y:22,o:0,d:560}},0,130);each(all('.ct,.st,.gr,.gd>*'),function(){return{y:22,o:0}},40,170)},
'.vote':function(x){each(all('.t7,.c7n'),function(){return{y:-10,o:0}},40,0);window.rackIn&&rackIn();each(all('.no7'),function(){return{y:24,o:0}},0,60)}};
var K=Object.keys(STAGE).filter(function(q){return document.querySelector(q)})[0];
// called by the app at the moment the page appears; d: from which side
window.sealedEnter=function(d){if(calm.matches)return;kill();if(film){details();if(document.getElementById('scr').classList.contains('on0'))each(all('.po .hr,.po a>div'),function(){return{y:14,o:0,d:480}},45,200);return}
if(!K||document.querySelector('.sheet.in,.ov.on,.pl.in'))return;WAIT=60;STAGE[K](12*(d||0));WAIT=0};
if(calm.matches)return;
// lists: what comes into view while scrolling arrives once, in its own way
var first=true,io=window.IntersectionObserver&&new IntersectionObserver(function(l){l=l.filter(function(x){return x.isIntersecting});l.forEach(function(x){io.unobserve(x.target)});if(first){first=false;return}
l.sort(function(a,b){return a.boundingClientRect.top-b.boundingClientRect.top||a.boundingClientRect.left-b.boundingClientRect.left}).forEach(function(x,i){var e=x.target,w=Math.min(i*40,200);
if(e.matches('.rw'))tapes([e]);else if(e.matches('#gd'))days(0);else if(e.matches('.shf')){all('b,i',e).length;all(':scope>button',e).forEach(function(b,j){go(b,{y:34,o:0,d:540,w:j*50})})}else if(e.matches('.osc'))go(e,{y:30,o:0,d:700});else if(e.matches('.sg h2'))go(e,{y:26,o:0,d:520,w:w});else go(e,{y:20,o:0,d:440,w:w})})});
function watch(q){if(io)all(q).forEach(function(e){io.observe(e)})}
window.watchMore=function(x){if(io)all('.rw,.sg h2',x).forEach(function(e){io.observe(e)})};
// a film page is filled in after it was opened, so its details are found when they are there
function details(){var c=document.getElementById('scr'),open=false;if(!c||c._en||!io||!document.querySelector('.de'))return;c._en=1;new MutationObserver(function(){var n=!c.classList.contains('on0');if(n===open)return;open=n;kill();io.disconnect();if(n)setTimeout(function(){if(open){first=true;watch('.shf,#you .bd>*,#oscars .osc,#oscars .hd3>*,#oscars .big3>.sg,#cast h2,.ca3>li')}},520)}).observe(c,{attributes:true,attributeFilter:['class']})}
if(film)details();else watch('.rw,.sg h2,#g .c,.gr,.gd>.it,#gd,.un .g3>*');
// a list or pop-up that opens: what is in it follows, from the top down
var up=new WeakMap();function fill(s){var o=[],k=s.matches('.ov')&&s.querySelector('.sh3')||s,z=k.getBoundingClientRect().top-(k===s?0:k.offsetTop),lim=innerHeight-20;(function w(e,n){[].forEach.call(e.children,function(c){var r=c.getBoundingClientRect(),t=r.top-z,b=getComputedStyle(c);if(!r.width||t>lim||/^(svg|IMG|STYLE|SCRIPT)$/i.test(c.tagName)||b.position==='absolute'||c.matches('.x,.xx,nav'))return;
// a coloured surface stays where it is, only what lies on it moves
var bg=(b.backgroundImage!=='none'||b.backgroundColor!=='rgba(0, 0, 0, 0)')&&r.width>innerWidth*.9;if(c.children.length&&n<4&&(bg&&!c.matches('a,button')||r.height>250&&c.children.length>1||c.children.length===1&&r.height>300))w(c,n+1);else o.push(c)})})(k,0);
o.slice(0,10).forEach(function(e,i){go(e,{y:26,o:0,d:480,w:20+i*30})})}
if(!film)new MutationObserver(function(l){l.forEach(function(m){var e=m.target;if(!e.matches||!e.matches('.sheet,.ov'))return;var n=e.classList.contains('in')||e.classList.contains('on');if(n===!!up.get(e))return;up.set(e,n);if(n)fill(e);else kill()})}).observe(document.body,{attributes:true,attributeFilter:['class'],subtree:true});
// another month: its days pop up; another day: what happens on it slides in
var gd=document.querySelector('.mcal #gd');if(gd){new MutationObserver(function(){days(0)}).observe(gd,{childList:true});var dy=document.getElementById('day');if(dy)new MutationObserver(function(){each([].slice.call(dy.children),function(){return{y:14,o:0,d:380}},40)}).observe(dy,{childList:true})}
})();
