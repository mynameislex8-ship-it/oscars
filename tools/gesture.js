// fingers: a sheet is pulled down or swiped to the right to close; a movie, Shortlists and Where to watch are swiped to the right to go back,
// and a movie's poster, Shortlists and Where to watch can also be pulled down. The iPhone's own rubber band is off, or it takes the pull. The page follows the finger with the page before it underneath
// an iPhone gives the finger to its own scrolling unless the very first small move is claimed, so that happens before the direction is final;
// the left edge works on every page: also from one tab back to the tab before it
(function(){var ST=document.createElement('style');ST.textContent='.sheet,.car,#dc-root{touch-action:pan-y}html,body,.scr,.sheet,#scr,.sr,.cd ol,.cd .ten,#dc-root,#dc-root [style*="overflow"]{overscroll-behavior-y:none!important}';document.head.appendChild(ST);[600,2000,5000].forEach(function(t){setTimeout(function(){document.querySelectorAll('#dc-root *').forEach(function(e){if(/auto|scroll/.test(getComputedStyle(e).overflowY))e.style.overscrollBehaviorY='none'})},t)});var EDGE=40,st=null,peek=false,busy=false,EA='cubic-bezier(.22,1,.36,1)',calm=matchMedia('(prefers-reduced-motion:reduce)'),say=function(m){parent!==window&&parent.postMessage(m,'*')};
function page(){var s=document.getElementById('scr');var a=document.getElementById('app');return s&&!a?s:document.getElementById('dc-root')||a}
function sideways(t){for(;t&&t.nodeType===1&&t!==document.body;t=t.parentElement)if(t.scrollWidth>t.clientWidth+4&&/auto|scroll/.test(getComputedStyle(t).overflowX))return true;return false}
// at its very top? Only then a pull down belongs to the sheet and not to the list in it
function atTop(t){for(;t&&t.nodeType===1&&t!==document.body;t=t.parentElement)if(t.scrollTop>2&&/auto|scroll/.test(getComputedStyle(t).overflowY))return false;return true}
function shutter(el){var b=el.querySelectorAll('button');return el.querySelector('.x,.xx')||b[b.length-1]}
function start(e){if(st&&e.touches.length>1){finish(true);return}if(busy||st||e.touches.length!==1)return;var t=e.touches[0],g=e.target;if(g.closest('input,textarea,.tok,.gp,.pl.in,.dr'))return;
var ov=document.querySelector('.ov.on'),sh=ov?ov.querySelector('.sh3'):document.querySelector('.mvc.in>div')||document.querySelector('.sheet.in'),p=sh?null:page();if(!sh&&!p)return;try{if(p&&typeof run!=='undefined'&&run)return}catch(x){}
var ed=t.clientX<EDGE,tab=p&&p.id==='app';if((ov||tab)&&!ed||tab&&document.getElementById('h'))return;var side=ed||!sideways(g),down=tab||ov?false:sh?atTop(g):p.id==='dc-root'?atTop(g):p.id==='scr'&&!p.classList.contains('at')&&!!document.querySelector('.pin');
if(side||down)st={el:sh||p,sheet:!!sh,side:side,down:down,x:t.clientX,y:t.clientY,ax:'',d:0,vx:0,vy:0,lx:t.clientX,ly:t.clientY,lt:e.timeStamp}}
function draw(){var s=st,d=Math.max(0,s.d);s.el.style.transform=s.ax==='x'?'translateX('+d+'px)':s.sheet?'translateY('+d+'px)':'translateY('+d+'px) scale('+(1-Math.min(.12,d/2600))+')'}
function move(e){var s=st;if(!s)return;var t=e.touches[0],dx=t.clientX-s.x,dy=t.clientY-s.y;
if(!s.ax){var m=Math.max(Math.abs(dx),Math.abs(dy));if(m<1)return;if(e.cancelable&&(s.side&&dx>0&&dx>=Math.abs(dy)||s.down&&dy>0&&dy>Math.abs(dx)))e.preventDefault();if(m<8)return;if(s.side&&dx>0&&dx>Math.abs(dy)*1.6)s.ax='x';else if(s.down&&dy>0&&dy>Math.abs(dx)*1.2)s.ax='y';
if(!s.ax||s.ax==='y'&&!e.cancelable&&!s.sheet&&s.el.id!=='dc-root'||document.querySelector('.dr')){st=null;return}
s.off=s.ax==='x'?dx:dy;s.el.style.transition='none';s.el.style.willChange='transform';if(!s.sheet){s.bg=getComputedStyle(document.body).backgroundColor;s.own=s.el.style.background;if(s.el.id==='dc-root')s.el.style.background='#2b0f0a';s.el.style.borderRadius='28px';s.el.style.overflow='hidden';s.el.style.boxShadow='0 0 40px rgba(0,0,0,.5)';document.body.style.background='transparent';say({oscarsPeek:1})}}
if(e.cancelable)e.preventDefault();e.stopPropagation();var d=e.timeStamp-s.lt;if(d>0){s.vx=.5*s.vx+.5*(t.clientX-s.lx)/d;s.vy=.5*s.vy+.5*(t.clientY-s.ly)/d;s.lx=t.clientX;s.ly=t.clientY;s.lt=e.timeStamp}s.d=(s.ax==='x'?dx:dy)-s.off;draw()}
function clean(s){var q=s.el.style;q.transform=q.transition=q.willChange='';if(!s.sheet){q.borderRadius=q.overflow=q.boxShadow='';q.background=s.own;document.body.style.background=''}busy=false}
function finish(no){var s=st;st=null;if(!s||!s.ax)return;var x=s.ax==='x',v=x?s.vx:s.vy,go=no!==true&&v>-.15&&(s.d>(x?125:120)||s.d>24&&v>.45),q=s.el.style,ms=calm.matches?0:go?240:300;busy=true;
if(go&&s.sheet&&!x){q.transition='';void s.el.offsetWidth;q.transform='';q.willChange='';busy=false;shutter(s.el).click();return}
q.transition='transform '+ms+'ms '+EA;q.transform=!go?'':x?'translateX(106%)':'translateY(106%)';
setTimeout(function(){if(!go){if(!s.sheet)say({oscarsPeek:0});clean(s);return}
if(s.sheet){q.transition='none';shutter(s.el).click();q.transform='';void s.el.offsetWidth;setTimeout(function(){clean(s)},60);return}
if(peek)say({oscarsPeek:2});else{var b=s.el.id==='dc-root'&&s.el.querySelector('a[href$=".dc.html"]');say({oscarsScreen:b?b.getAttribute('href'):'Main.dc.html',back:1})}setTimeout(function(){clean(s)},140)},ms+20)}
addEventListener('touchstart',start,{passive:true,capture:true});addEventListener('touchmove',move,{passive:false,capture:true});addEventListener('touchend',function(){finish()},true);addEventListener('touchcancel',function(){finish(true)},true);
addEventListener('message',function(e){if(e.source===parent&&e.data&&e.data.oscarsPeek==='ok')peek=true})})()
