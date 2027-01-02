// My picks on iPad and PC: a theatre as wide as the window, full rows of arches, and a category with both lists side by side
(function(){
var wide=matchMedia('(min-width:700px)'),L=matchMedia('(min-width:1024px)'),shown=function(){return sh.classList.contains('in')};
// how the arches share a row: every row is full
window.wideWd=function(i,l,k){var n=l.length,o=i<2||n%2&&!k;return !wide.matches?o:o||n===2||n===6&&k<2||!L.matches&&n===4};
// twenty-four seats in three arcs round the stage, one size larger the nearer they are
function stage(){var W=s.clientWidth,h=innerHeight-(L.matches?0:88),H=L.matches?Math.max(620,Math.min(820,h-136)):Math.max(560,Math.min(W*.82,h*.66)),yb=Math.round(H*.585),q=s.style;
q.setProperty('--thh',H+'px');q.setProperty('--yb',yb+'px');q.setProperty('--oh',yb-(L.matches?180:170)+'px');return{W:W,H:H,yb:yb}}
window.wideHall=function(){var g=stage(),W=g.W,H=g.H,f=H/750,yc=g.yb-74*f,size=Math.min(W*.098,138*Math.max(f,.8)),all=[],k=0,tier='';
[[7,.25,146],[8,.345,234],[9,.437,326]].forEach(function(r,row){var n=r[0],rx=W*r[1],ry=r[2]*f,A=[1.46,1.5,1.52][row],P=[],len=0,N=240,i;tier='<ellipse class="qt'+row+'" cx="'+W/2+'" cy="'+(yc+size*.2).toFixed(1)+'" rx="'+(rx+size*[.5,.56,.62][row]).toFixed(1)+'" ry="'+(ry+size*.22).toFixed(1)+'"/>'+tier;
for(i=0;i<=N;i++){var a=-A+2*A*i/N,x=rx*Math.sin(a),y=ry*Math.cos(a);if(i)len+=Math.hypot(x-P[i-1][0],y-P[i-1][1]);P.push([x,y,len,a])}
for(i=0;i<n;i++){var t=len*i/(n-1),p=P.find(function(e){return e[2]>=t-.01})||P[N];all.push([W/2+p[0],yc+p[1],p[3],mine(D[k],mode).length===need(D[k])]);k++}});
all.sort(function(a,b){return a[1]-b[1]});
var o=all.map(function(p){var z=size*(.68+.3*(p[1]-yc)/(326*f));return '<use href="#sw" class="'+(p[3]?'y':'')+'" transform="translate('+p[0].toFixed(1)+' '+p[1].toFixed(1)+') rotate('+(-Math.sin(p[2])*20).toFixed(1)+') scale('+(z/100).toFixed(3)+') translate(-50 -50)"/>'}).join('');
return '<svg class="hall" width="'+W+'" height="'+H+'" viewBox="0 0 '+W+' '+H+'" aria-hidden="true"><defs><g id="sw"><path class="qs3" d="M8 92h84v5q0 3-4 3H12q-4 0-4-3z" opacity=".35"/><path class="qs1" d="M13 66V30Q13 3 50 3t37 27v36z"/><path class="qs4" d="M21 62V32Q21 11 50 11t29 21v30" fill="none" stroke-width="1.6"/><path class="qs4" d="M38 62Q34 36 40 13M62 62Q66 36 60 13" fill="none" stroke-width="1.2" opacity=".6"/><path class="qs3" d="M15 58h70v12H15z"/><path class="qs2" d="M15 72q0-9 9-9h52q9 0 9 9v9q0 8-8 8H23q-8 0-8-8z"/><path class="qs4" d="M23 69q27-5 54 0" fill="none" stroke-width="1.4"/><path class="qs1" d="M1 51q0-7 7.500-7T16 51v38q0 6-7.500 6T1 89zM84 51q0-7 7.500-7T99 51v38q0 6-7.500 6T84 89z"/><path class="qs4" d="M4 51q1-3.500 4.500-3.500T13 51M87 51q1-3.500 4.500-3.500T96 51" fill="none" stroke-width="1.4"/></g><linearGradient id="qf" x1="0" y1="0" x2="0" y2="1"><stop offset=".36" stop-color="#000"/><stop offset=".62" stop-color="#fff"/></linearGradient><radialGradient id="qg" class="qp"><stop offset="0" stop-opacity=".62"/><stop offset="1" stop-opacity="0"/></radialGradient><mask id="qm" maskUnits="userSpaceOnUse" x="0" y="0" width="'+W+'" height="'+H+'"><path d="M0 0H'+W+'V'+H+'H0z" fill="url(#qf)"/></mask></defs><g mask="url(#qm)">'+tier+'</g><ellipse style="stroke:none" fill="url(#qg)" cx="'+W/2+'" cy="'+g.yb+'" rx="'+Math.min(300,W*.3)+'" ry="'+48*Math.max(f,.8)+'"/>'+o+'</svg>'};
// a category: the list at the left, the movies to choose from at the right, both stay in view
window.wideTop=function(){return shown()&&L.matches?148:0};
window.wideScr=function(){var c=sh.querySelector('.cl');return wide.matches&&c?-c.getBoundingClientRect().top:sh.scrollTop};
window.wideEdit=function(c){if(!wide.matches)return;var e=[].slice.call(sh.children),a=document.createElement('div'),b=document.createElement('div'),at=a;a.className='cl';b.className='cr';
e.slice(2).forEach(function(n){if(n.matches('h3')&&at.children.length)at=b;at.appendChild(n)});var n=ALL(c).length-need(c);b.style.setProperty('--n',n<3?2:n<9?3:4);b.style.setProperty('--m',n<2?1:2);if(need(c)<6)a.classList.add('five');
// the movies stand beside the list here, not under it
a.querySelectorAll('.sl>.tx.s').forEach(function(x){x.textContent=x.textContent.replace(/ below$/,' on the right')});sh.append(a,b)};
function again(k){var y=s.scrollTop;list();s.scrollTop=y;if(shown())edit(cx,1);else if(k)tint()}
// a new window size: the theatre is set up again, an open category stays open
var W0=innerWidth,H0=innerHeight,tm=0;addEventListener('resize',function(){clearTimeout(tm);tm=setTimeout(function(){if(innerWidth===W0&&(innerHeight===H0||innerWidth<700))return;var b=Math.max(W0,innerWidth)>=700;W0=innerWidth;H0=innerHeight;if(b&&!dg&&!tk)again()},120)});
// a tap anywhere on a movie at the right chooses it
sh.addEventListener('click',function(e){if(!wide.matches||e.target.closest('button'))return;var r=e.target.closest('.cr .sl'),b=r&&r.querySelector('[data-a]');if(b&&!b.disabled)b.click()});
// keyboard: the place stays after a choice, arrows change the three views, Tab stays in the open category
sh.addEventListener('click',function(e){if(!wide.matches||e.detail)return;var b=e.target.closest('[data-a],[data-d],[data-x]');if(!b)return;var w=b.dataset.a?'[data-a]:not(:disabled)':'[data-d]',i=[].indexOf.call(sh.querySelectorAll(w),b);setTimeout(function(){var l=sh.querySelectorAll(w);if(!l.length)l=sh.querySelectorAll('[data-d],.x');(l[Math.min(Math.max(i,0),l.length-1)]||sh.querySelector('.x')).focus()},0)},true);
s.addEventListener('keydown',function(e){var t=e.target.closest('[role=tab]');if(!wide.matches||!t||!/^Arrow(Left|Right)$/.test(e.key))return;e.preventDefault();var l=[].slice.call(t.parentNode.children);l[(l.indexOf(t)+(e.key==='ArrowRight'?1:2))%3].click()});
addEventListener('keydown',function(e){if(!wide.matches||e.key!=='Tab'||!shown())return;var l=[].slice.call(sh.querySelectorAll('button:not(:disabled)')).concat([].slice.call(tray.querySelectorAll('button'))),i=l.indexOf(document.activeElement);if(e.shiftKey?i<=0:i<0||i===l.length-1){e.preventDefault();l[e.shiftKey?l.length-1:0].focus()}});
new MutationObserver(function(){if(shown()===was)return;was=shown();if(was&&wide.matches)sh.querySelector('.x').focus({preventScroll:true})}).observe(sh,{attributes:true,attributeFilter:['class']});var was=false;
if(wide.matches)again();
})();
