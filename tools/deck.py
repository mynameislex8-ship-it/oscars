"scroll down on a poster: the details page glides up over it inside the same phone; pull down at the top to go back"
FRAME=r'''<script>(function(){
var ROLE='%s',TO='%s',live=false,last=0,acc=0,ok=false,lock=0,swallow=false;
if(window.parent===window)return;
function post(k,y,v){window.parent.postMessage({oscarsDeck:k,y:y||0,v:v||0},'*')}
function box(){return [].slice.call(document.querySelectorAll('div')).filter(function(d){return getComputedStyle(d).overflowY==='auto'})[0]}
function ready(){if(ROLE==='poster')return true;var b=box();return !b||b.scrollTop<=1}
function mine(d){return ROLE==='poster'?d>0:d<0}
window.addEventListener('message',function(e){if(e.source!==window.parent||!e.data)return;
  if(e.data.oscarsDeck==='on')live=true;
  if(e.data.oscarsDeck==='arrived'){lock=performance.now()+650;swallow=true}});
window.addEventListener('wheel',function(e){if(!live||e.ctrlKey)return;
  var n=performance.now(),gap=n-last;last=n;
  if(swallow){if(n<lock||gap<120){e.preventDefault();return}swallow=false}
  if(gap>200){acc=0;ok=ready()}
  if(!ok||!mine(e.deltaY))return;
  e.preventDefault();acc+=Math.abs(e.deltaY);
  if(acc>20){acc=0;ok=false;post('go')}
},{passive:false});
var y0=0,x0=0,yl=0,tl=0,v=0,mode=0;
window.addEventListener('touchstart',function(e){if(!live)return;var t=e.touches[0];mode=e.touches.length>1?2:0;y0=yl=t.screenY;x0=t.screenX;tl=e.timeStamp;v=0;ok=ready()},{passive:true});
window.addEventListener('touchmove',function(e){if(!live||mode===2)return;var t=e.touches[0],d=y0-t.screenY,x=x0-t.screenX;
  if(!mode){if(!ok||Math.abs(x)>Math.abs(d)+4||(Math.abs(d)>6&&!mine(d))){if(Math.abs(d)+Math.abs(x)>6)mode=2;return}
    if(!mine(d)||Math.abs(d)<=2)return;if(e.cancelable)e.preventDefault();if(Math.abs(d)>6)mode=1;else return}
  if(e.cancelable)e.preventDefault();
  var dt=Math.max(1,e.timeStamp-tl);v=.6*v+.4*(yl-t.screenY)/dt;yl=t.screenY;tl=e.timeStamp;
  post('drag',Math.max(0,ROLE==='poster'?d:-d));
},{passive:false});
function up(e){if(mode===1){var d=y0-yl;post('release',ROLE==='poster'?d:-d,e.type==='touchcancel'?-1:ROLE==='poster'?v:-v)}mode=0}
window.addEventListener('touchend',up);window.addEventListener('touchcancel',up);
window.addEventListener('keydown',function(e){if(!live||/TEXTAREA|INPUT/.test(e.target.tagName))return;
  var k=e.key;if(ROLE==='poster'?(k==='ArrowDown'||k==='PageDown'):((k==='ArrowUp'||k==='PageUp')&&ready())||k==='Escape'){e.preventDefault();post('go')}});
window.addEventListener('click',function(e){if(!live)return;var a=e.target.closest&&e.target.closest('a[href$=".dc.html"]');if(!a)return;
  if(a.getAttribute('href')===TO||(ROLE==='detail'&&a.getAttribute('aria-label')==='Back')){e.preventDefault();e.stopImmediatePropagation();post('go')}},true);

// one picture, two states. p runs from 0 (poster) to 1 (details); each part has its own stretch of the way
var AN=[],P=0,raf=0,MAP=__MAP__;
function A(el,k){if(!el)return;var a=el.animate(k,{duration:1000,fill:'both',easing:'linear'});a.pause();a.currentTime=0;AN.push(a)}
function set(p){P=p;for(var i=0;i<AN.length;i++)AN[i].currentTime=p*1000}
function to(t,ms){cancelAnimationFrame(raf);var f=P,s=0;if(!ms||f===t){set(t);return}
  (function step(n){if(!s)s=n;var k=Math.min(1,(n-s)/ms),e=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;set(f+(t-f)*e);if(k<1)raf=requestAnimationFrame(step)})(performance.now())}
function fade(a,b,x,y){return [{opacity:x,offset:0},{opacity:x,offset:a},{opacity:y,offset:b},{opacity:y,offset:1}]}
function find(){var r=[].slice.call(document.querySelectorAll('div')).filter(function(d){return d.style.width==='390px'&&d.style.height==='844px'})[0];return r&&r.querySelector('h1')&&r}
function pic(s,a,b){return 'translate('+(b[0]-a[0]*s)+'px,'+(b[1]-a[1]*s)+'px) scale('+s+')'}
function setup(){var r=find();if(!r)return setTimeout(setup,80);
  var c=[].slice.call(r.children),top=function(n){return c.filter(function(e){return e.style.top===n+'px'})},s=MAP.s,h1=r.querySelector('h1');
  if(ROLE==='poster'){
    var box=c[0],im=box.querySelector('img');im.style.transformOrigin='0 0';
    var ox=im.offsetLeft,oy=im.offsetTop,q=[MAP.a[0]-ox,MAP.a[1]-oy];
    A(im,[{transform:'none'},{transform:'translate('+(MAP.b[0]-q[0]*s-ox)+'px,'+(MAP.b[1]-q[1]*s-oy)+'px) scale('+s+')'}]);
    top(336).concat(top(529)).forEach(function(e){A(e,[{transform:'none'},{transform:'translateY(-289px)'}])});
    var logo=c.filter(function(e){return e.tagName==='IMG'})[0]||(h1.querySelector('img')&&h1);
    top(542).forEach(function(e){A(e,[{transform:'none'},{transform:'translateY(-300px)'}]);A(e,fade(0,.3,1,0))});
    if(logo){logo.style.transformOrigin='50% 50%';A(logo,[{transform:'none'},{transform:'translateY(-329px) scale('+MAP.t+')'}]);A(logo,fade(.38,.6,1,0))}
    top(620).forEach(function(e){A(e,[{transform:'none'},{transform:'translateY(-328px)'}]);A(e,fade(.38,.6,1,0))});
    top(658).concat(top(786),top(790)).forEach(function(e){A(e,[{transform:'none'},{transform:'translateY(-240px)'}]);A(e,fade(.05,.42,1,0))});
    c.filter(function(e){return e.getAttribute('aria-label')==='Back to details'}).forEach(function(e){A(e,fade(.45,.7,1,0))});
    var bk=r.querySelector('button[aria-label*="watchlist"]');A(bk,fade(.45,.7,1,0));
  }else{
    r.style.background=document.body.style.background=document.documentElement.style.background='transparent';
    var hero=[c[0]].concat(c.filter(function(e){return e.tagName==='DIV'&&(e.style.height==='240px'||e.style.height==='137px')}));
    hero.forEach(function(e){var y=parseFloat(e.style.top)||0;e.style.transformOrigin='0 '+(-y)+'px';A(e,[{transform:pic(1/s,MAP.b,MAP.a)},{transform:'none'}]);A(e,fade(MAP.f[0],MAP.f[1],0,1))});
    top(170).forEach(function(e){A(e,[{opacity:0},{opacity:0,offset:.7},{opacity:.09}])});
    h1.style.transformOrigin='50% 50%';A(h1,[{transform:'translateY(329px) scale('+1/MAP.t+')'},{transform:'none'}]);A(h1,fade(.38,.6,0,1));
    top(292).forEach(function(e){A(e,[{transform:'translateY(328px)'},{transform:'none'}]);A(e,fade(.38,.6,0,1))});
    top(313).forEach(function(e){A(e,[{transform:'translateY(300px)'},{transform:'none'}]);A(e,fade(.5,.8,0,1))});
    top(352).forEach(function(e){A(e,[{transform:'translateY(280px)'},{transform:'none'}]);A(e,fade(.45,.85,0,1))});
    c.forEach(function(e){if(e.style.top==='24px'||e.style.top==='36px')A(e,fade(.55,.8,0,1))});
    var w=r.querySelector('button[aria-label*="watchlist"]');if(w)A(w.parentElement===r?w:w,fade(.55,.8,0,1));
  }
  set(P);post('ready')}
window.addEventListener('message',function(e){if(e.source!==window.parent||!e.data)return;var d=e.data;
  if(d.oscarsDeck==='on'&&!AN.length&&!window.__set){window.__set=1;setup()}
  if(d.oscarsDeck==='p'){cancelAnimationFrame(raf);set(d.p)}
  if(d.oscarsDeck==='to')to(d.p,d.ms)});
post('hello');
})()</script>'''
import json
def frame(t,role,to,mp): t.r('</head>\n<body>',FRAME.replace('%s',role,1).replace('%s',to,1).replace('__MAP__',json.dumps(mp))+'\n</head>\n<body>')
CSS='''.deck{position:relative;width:390px;height:844px;border-radius:44px;overflow:hidden;background:#1a0705;isolation:isolate}
.board .deck iframe{position:absolute;left:0;top:0;margin:0;border:0;border-radius:0!important;box-shadow:none;background:transparent}
.board .deck iframe.under{opacity:0;pointer-events:none}.board .deck iframe.under.on{opacity:1}.board .deck.open iframe.under{pointer-events:auto}
'''
JS=r'''
(function(){
var calm=matchMedia('(prefers-reduced-motion: reduce)');
var decks=[].slice.call(document.querySelectorAll('.deck')).map(function(d){var f=d.querySelectorAll('iframe');return{el:d,top:f[0],under:f[1],open:false,name:d.getAttribute('data-screen')}});
function send(k,m){k.top.contentWindow.postMessage(m,'*');k.under.contentWindow.postMessage(m,'*')}
function put(k,p){k.p=Math.max(0,Math.min(1,p));send(k,{oscarsDeck:'p',p:k.p})}
function rest(k,open,quiet){var far=Math.abs((open?1:0)-(k.p||0));k.open=open;k.p=open?1:0;send(k,{oscarsDeck:'to',p:k.p,ms:calm.matches?0:220+Math.round(400*far)});k.el.classList.toggle('open',open);k.top.inert=open;k.under.inert=!open;
  if(quiet)return;var f=open?k.under:k.top;f.focus({preventScroll:true});f.contentWindow.postMessage({oscarsDeck:'arrived'},'*')}
decks.forEach(function(k){rest(k,false,true);[k.top,k.under].forEach(function(f){f.contentWindow.postMessage({oscarsDeck:'on'},'*')})});
window.addEventListener('message',function(e){var d=e.data;if(!d)return;
  if(typeof d.oscarsScreen==='string')decks.forEach(function(k){if(d.oscarsScreen===k.name&&k.open)rest(k,false,true)});
  if(typeof d.oscarsDeck!=='string')return;
  var k=decks.filter(function(q){return q.top.contentWindow===e.source||q.under.contentWindow===e.source})[0];if(!k)return;
  if(d.oscarsDeck==='hello'){e.source.postMessage({oscarsDeck:'on'},'*');return}
  if(d.oscarsDeck==='ready'){if(e.source===k.under.contentWindow)k.under.classList.add('on');return}
  if((e.source===k.under.contentWindow)!==k.open)return;
  var q=Math.max(0,Number(d.y)||0)/329,v=Number(d.v)||0;
  if(d.oscarsDeck==='drag')put(k,k.open?1-q:q,0);
  if(d.oscarsDeck==='go')rest(k,!k.open);
  if(d.oscarsDeck==='release')rest(k,(v>=0&&(q>.22||v>.3))?!k.open:k.open)});
})();
'''
def outer(o,pairs):
    import re
    for poster,detail,name in pairs:
        m=re.search(r'<iframe src="about:blank#%s[^>]*></iframe>'%poster,o.t); f=m[0]
        uid=re.search(r'about:blank#(%s[\w-]*)'%detail,o.t)[1]
        u=re.sub(r'about:blank#[\w-]+','about:blank#'+uid,f); u=re.sub(r'title="[^"]*"','title="Details"',u).replace('<iframe ','<iframe class="under" inert ')
        o.t=o.t.replace(f,f'<div class="deck" data-screen="{name}">{f}{u}</div>')
    i=o.t.index('</style>'); o.t=o.t[:i]+CSS+o.t[i:]
