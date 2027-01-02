// Movies on iPad and PC: mouse, wheel and keys for the shelves, and the place of the tape in the hand. Nothing of this acts on a phone
(function(){
var wd=function(){return innerWidth>=700},S=$('s'),P=$('pl'),g=$('g');
/* ---- the tape in the hand: on L it stands left with its words beside it, on M above them */
var cut=document.createElement('canvas').getContext('2d');
// the largest letters with which the name fits into a width, on so many lines
function fitName(t,w,max,min,lines){cut.font='800 100px Fr';var L=t.split(' ').map(function(x){return cut.measureText(x).width-x.length*3.5}),sp=18;for(var z=max;z>min;z-=2){var n=1,x=0,ok=L.every(function(q){q=q*z/100;if(q>w)return false;if(x&&x+sp*z/100+q>w){n++;x=q}else x+=(x?sp*z/100:0)+q;return true});if(ok&&n<=lines)return z}return min}
window.wideG=function(){if(!wd()){GL=GR=GAP;return}
 if(LG()){var H=innerHeight,p=Math.max(40,Math.min(72,H*.07));G={top:p,h:H-2*p,max:Math.min(860,innerWidth*.53)}}
 else G={top:72,max:900}};
window.wideFit=function(o,h,m){if(!wd())return;var W=innerWidth,inf=o.inf[0],tk=o.inf[1],h2=inf.querySelector('h2'),s=o.el.style;
 if(!LG()){GL=GR=Math.round(W*.5+h*.63*.42);return}
 var half=h*.63*.5*1.12,cx=Math.round(W*.07+half+h*.12),dx=Math.round(cx+half+h*.13),pk=Math.round(W*.07),dw=Math.min(W-dx-pk-48,760);
 GL=Math.round((cx-pk)/.926+h*.28);GR=Math.round((W-pk-cx)/.926+h*.345);
 s.setProperty('--cx',cx+'px');s.setProperty('--dx',dx+'px');s.setProperty('--dw',dw+'px');
 h2.style.fontSize=fitName(o.f,dw-4,Math.min(128,innerHeight*.14),44,4)+'px';
 var a=inf.offsetHeight,k=tk.offsetHeight,y=Math.round((innerHeight-a-36-k)/2);s.setProperty('--dy',y+'px');s.setProperty('--ky',y+a+36+'px')};
// on M the name gets its size before the box takes the room that is left
window.wideName=function(o){if(wd()&&!LG())o.inf[0].querySelector('h2').style.fontSize=fitName(o.f,innerWidth-68,Math.min(76,innerHeight*.065),40,o.f.length>24?2:1)+'px'};
/* ---- shelves: drag with the mouse, keys, and a click that ends a drag is no click */
var d=null,stop=0,raf=0;
g.addEventListener('pointerdown',function(e){var r=e.target.closest('.rw');cancelAnimationFrame(raf);if(!wd()||e.pointerType!=='mouse'||e.button||!r)return;d={r:r,x:e.clientX,l:r.scrollLeft,v:0,lx:e.clientX,t:e.timeStamp,on:0}});
addEventListener('pointermove',function(e){if(!d)return;if(!(e.buttons&1)){end();return}var x=e.clientX-d.x;if(!d.on&&Math.abs(x)>6){d.on=1;d.r.classList.add('dr1')}if(!d.on)return;var q=e.timeStamp-d.t;if(q>0){var k=Math.exp(-q/45);d.v=k*d.v+(1-k)*(e.clientX-d.lx)/q}d.lx=e.clientX;d.t=e.timeStamp;d.r.scrollLeft=d.l-x});
function end(e){var q=d;d=null;if(!q||!q.on)return;stop=Date.now();q.r.classList.remove('dr1');if(calm||e&&e.timeStamp-q.t>80||Math.abs(q.v)<.05)return;var v=q.v,t=performance.now();(function f(n){var k=Math.min(40,n-t);t=n;v*=Math.exp(-k/260);q.r.scrollLeft-=v*k;if(Math.abs(v)>.03)raf=requestAnimationFrame(f)})(t)}
addEventListener('pointerup',end);addEventListener('pointercancel',end);
g.addEventListener('click',function(e){if(Date.now()-stop<60){e.stopPropagation();e.preventDefault()}},true);g.addEventListener('dragstart',function(e){e.preventDefault()});
g.addEventListener('wheel',function(){cancelAnimationFrame(raf)},{passive:true});
function side(r,x){r.scrollTo({left:x,behavior:calm?'auto':'smooth'})}
addEventListener('keydown',function(e){if(!wd()||cur||e.altKey||e.ctrlKey||e.metaKey||e.target.matches('input'))return;var k={ArrowRight:1,ArrowLeft:-1}[e.key],a=document.activeElement;if(!k&&e.key!=='Home'&&e.key!=='End')return;
 if(a&&a.classList.contains('tp')){var n=k?(k>0?a.nextElementSibling:a.previousElementSibling):e.key==='Home'?a.parentNode.firstElementChild:a.parentNode.lastElementChild;e.preventDefault();if(n){document.documentElement.classList.add('kb');n.focus({preventScroll:true});var r=n.parentNode;side(r,n.offsetLeft-r.clientWidth/2+n.offsetWidth/2)}return}
 if(!k)return;var b=null,m=innerHeight*.6;document.querySelectorAll('.rw').forEach(function(r){var q=r.getBoundingClientRect(),c=Math.abs((q.top+q.bottom)/2-m);if(!b||c<b[1])b=[r,c]});if(b){e.preventDefault();side(b[0],b[0].scrollLeft+k*b[0].clientWidth*.6)}});
/* ---- a click on the tape that looks in from the side brings it, a click beside everything puts the tape back; the wheel goes on, too */
var wt=0;P.addEventListener('wheel',function(e){if(!wd()||!cur||busy)return;var v=Math.abs(e.deltaX)>Math.abs(e.deltaY)?e.deltaX:e.deltaY,n=Date.now();if(n-wt<520){if(Math.abs(v)>4)wt=Math.max(wt,n-380);return}if(Math.abs(v)<12)return;wt=n;next(v>0?1:-1)},{passive:true});
P.addEventListener('click',function(e){if(!wd()||!cur||busy||Math.abs(mv)>6||e.target.closest('.x,.tkt a,.bx0'))return;for(var i=0;i<3;i+=2){var o=S3[i];if(!o)continue;var hit=[].some.call(o.el.querySelectorAll('.fr,.si'),function(z){var r=z.getBoundingClientRect();return e.clientX>r.left&&e.clientX<r.right&&e.clientY>r.top&&e.clientY<r.bottom});if(hit){vx=0;next(i-1);return}}if(e.target===P||e.target.matches('.dim,.sl')){vy=0;away()}});
// Tab stays with the tape that is in the hand
addEventListener('keydown',function(e){if(e.key!=='Tab'||!cur||!wd())return;var l=[].filter.call(P.querySelectorAll('.sl.me .tkt a,.x'),function(x){return x.getClientRects().length}),i=l.indexOf(document.activeElement);if(!l.length)return;e.preventDefault();l[(i+(e.shiftKey?-1:1)+l.length)%l.length].focus({preventScroll:true})});
/* ---- turning the iPad: the same sheet stays in the window, and the tape in the hand still has its place on the shelf under it */
var at=null,tm=0;function mark(){if(tm)return;var l=document.querySelectorAll('.ai,.fl'),y=S.scrollTop;at=null;l.forEach(function(a){if(a.offsetHeight&&a.offsetTop<=y+2)at={t:a.dataset.t,f:(y-a.offsetTop)/a.offsetHeight,i:y}})}
S.addEventListener('scroll',mark,{passive:true});
addEventListener('resize',function(){if(!wd())return;var b=cur&&btn&&btn.closest('.ai');if(b)S.scrollTop=b.offsetTop+b.offsetHeight-innerHeight+(innerWidth>1023?44:100);else if(at&&at.i>2&&at.t){clearTimeout(tm);tm=setTimeout(function(){tm=0;mark()},250);var a=document.querySelector('.ai[data-t="'+at.t+'"]');if(a)S.scrollTop=a.offsetTop+at.f*a.offsetHeight}
 if(cur&&btn){var r=btn.parentNode;r.scrollLeft=btn.offsetLeft-r.clientWidth/2+btn.offsetWidth/2}if(busy)setTimeout(function(){dispatchEvent(new Event('resize'))},720);hue()},true);
// the page was ready before this style was: what was measured is measured again
hue()})();
