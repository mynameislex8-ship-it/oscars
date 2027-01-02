// Home on iPad and PC: the envelope as wide as the window, the month beside its picture, shelves side by side. On a phone nothing here runs.
(function(){
const wide=()=>innerWidth>699,L=()=>innerWidth>1023,$=i=>document.getElementById(i),all=(q,r)=>[...(r||document).querySelectorAll(q)],H=$('h'),E0=$('e'),app=$('app'),S=$('s'),f1=n=>(+n).toFixed(1),
up=()=>parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--up'))||0;
// ---- the envelope: drawn in the real size of the window, so the fold, the stitching and the rays run from corner to corner
function dress(){if(!wide()||!E0.querySelector('.fp'))return;const W=H.clientWidth,h=H.clientHeight,l=L(),q=E[cur%E.length],c=W/2,two1=!l&&E0.querySelector('.ti').children.length>1,y=Math.round(h*(l?.575:two1?.66:.6)),t=Math.round(h*(l?.8:two1?.8:.765)),k=(t-y)/c,r=l?38:32,
V=(o,R)=>`M0 ${f1(y+o)}L${f1(c-R)} ${f1(t+o-R*k)}Q${c} ${f1(t+o)} ${f1(c+R)} ${f1(t+o-R*k)}L${W} ${f1(y+o)}`,
ray=[...Array(37)].map((_,i)=>{const e=Math.atan(k)+.03,a=e+(Math.PI-2*e)*i/36,R=W+h;return `M${c} ${t-8}L${f1(c-R*Math.cos(a))} ${f1(t-8-R*Math.sin(a))}`}).join(''),
b=(h-t)/c,m=l?60:46,T=t-4,lip=`M0 ${h}L${f1(c-m)} ${f1(T+m*b)}Q${c} ${f1(T-4)} ${f1(c+m)} ${f1(T+m*b)}L${W} ${h}`,fp=E0.querySelector('.fp'),pk=E0.querySelector('.pk');
fp.setAttribute('viewBox',`0 0 ${W} ${h}`);fp.innerHTML=`<path d="${V(0,r)}V0H0z" fill="${q[1]}"/><path d="${ray}" stroke="#fff" stroke-opacity=".2" stroke-width="1.500" fill="none"/><path d="${V(-2,r)}" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="2"/><path d="${V(-23,r)}" fill="none" stroke="#2b0f0a" stroke-opacity=".42" stroke-width="2" stroke-dasharray="10 8" stroke-linecap="round"/>`;
pk.setAttribute('viewBox',`0 0 ${W} ${h}`);pk.setAttribute('preserveAspectRatio','none');pk.innerHTML=`<path d="M0 ${y-4}L${c} ${t-4}L${W} ${y-4}V${h}H0z" fill="${q[0]}"/><path d="M0 ${y-4}L${c+14} ${t+2}L0 ${h}zM${W} ${y-4}L${c-14} ${t+2}L${W} ${h}z" fill="${q[2]}" opacity=".55"/><path d="${lip}z" fill="${q[0]}"/><path d="${lip}" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="2"/>`;
// opened, the pocket lies lower: its mouth ends here
const ps=l?.44:two1?.4:.34,mouth=h-(h-y)*ps,X=(n,v)=>E0.style.setProperty(n,v);X('--ps',ps);X('--tip',t+'px');X('--dn',f1(t+30)+'px');
// the name, as large as it goes on the flap
// (on a wide window in one line from margin to margin, measured by the ink of its letters)
const ti=E0.querySelector('.ti'),sp=[...ti.children],top=up()+(l?100:106),bot=y-(l?52:58),mg=l?48:32;CX.font='100px "Instrument Serif"';ti.style.fontSize='100px';const w=l?sp.reduce((a,x)=>a+x.offsetWidth,0)+(sp.length-1)*20:Math.max(...sp.map(x=>x.offsetWidth)),ink=x=>{const m=CX.measureText(x);return[m.actualBoundingBoxAscent/100,m.actualBoundingBoxDescent/100]},T0=sp.map(x=>x.textContent),I=T0.map(ink),asc=l?Math.max(...I.map(x=>x[0])):I[0][0],desc=Math.max(0,l?Math.max(...I.map(x=>x[1])):I[I.length-1][1]),LH=.86,abl=Math.max(0,...(l?T0.slice(0,1):T0).map(x=>CX.measureText(x).actualBoundingBoxLeft/100)),tall=asc+desc+(l?0:(sp.length-1)*LH),fs=Math.min((W-2*mg)/(w+2.5+abl*100)*100,(bot-top)/tall,l?400:380);
// where the first line's letters really stand in their box
const fm=CX.measureText('H'),base=LH/2+(fm.fontBoundingBoxAscent-fm.fontBoundingBoxDescent)/200;ti.style.fontSize=f1(fs)+'px';ti.style.lineHeight=LH;ti.style.height='auto';ti.style.setProperty('top',f1(top+(bot-top-tall*fs)*.5-(base-asc)*fs)+'px','important');ti.style.setProperty('left',f1(mg-3+abl*fs)+'px','important');
// the card: the first poster, its statue and its name, then the others as pictures with their numbers
const cd=E0.querySelector('.cd'),tt=cd.querySelector('.tt'),o=cd.querySelector('.ten'),n=o.children.length,many=n>4,ct=up()+(l?88:96);cd.classList.toggle('few',!many);X('--ct',ct+'px');X('--cb',f1(h-mouth+(l?8:14))+'px');
if(!o._p){o._p=1;D[cur].p.slice(1).forEach((x,j)=>{const a=o.children[j].firstElementChild;a.insertAdjacentHTML('afterbegin',po(x.f,118,'border-radius:0;box-shadow:none'));a.querySelector('b').after(a.querySelector(':scope>span:last-child'))});}
const full=mouth-ct-(l?34:42),tp=cd.querySelector('.tp'),lw=Math.max(340,Math.min(W*.335,470)),z0=l?Math.min(104,h*.112):92;
// the name in one line while it stays large, else in two
tt.style.whiteSpace='nowrap';tt.style.width='max-content';tt.style.fontSize='100px';const bw=l?lw:W*.84-240,one=bw/tt.offsetWidth*100;let z=Math.min(z0,one);if(l&&one<74){tt.style.whiteSpace='normal';tt.style.width='min-content';z=Math.min(z0,78,bw/tt.offsetWidth*100)}tt.style.width='';tt.style.fontSize=f1(z)+'px';
const free=full-tt.offsetHeight+z*.12-(l?20:18),n1=many&&!l?.44:.5;
if(l){X('--lw',f1(lw)+'px');const g=[...tp.querySelectorAll('.e,.t,.s')].reduce((a,x)=>a+x.offsetHeight,0)+16;X('--ph',f1(Math.max(150,Math.min(free-g,(lw-18)/.9)))+'px')}else X('--ph',f1(Math.min(430,free*n1))+'px');X('--os',f1(l?0:parseFloat(E0.style.getPropertyValue('--ph'))+tt.offsetHeight)+'px');X('--ob',tp.offsetTop+tp.offsetHeight+'px');
const C=many?3:2,rows=Math.ceil(n/C),og=l?full:free-parseFloat(E0.style.getPropertyValue('--ph'))-26;X('--cols',C);const ih=Math.max(84,(og-(rows-1)*(l?22:16))/rows);X('--ih',f1(ih)+'px');X('--iph',f1(l?Math.max(70,ih-10-Math.max(...[...o.querySelectorAll('.lk>span:last-child')].map(x=>x.offsetHeight))):ih)+'px')}
// ---- sharp pictures: the packed one stands first, the large one of the same picture takes its place when it is ready; without it nothing changes
let HDL=null;const hdl=()=>HDL=HDL||fetch('../wide/hd-home/list.json').then(r=>r.ok?r.json():{}).catch(()=>({})),HDG={},grab=u=>HDG[u]=HDG[u]||new Promise((y,n)=>{const i=new Image;i.onerror=n;i.src='../wide/'+u;i.decode().then(()=>y(i),n)}),zoom=()=>{try{return frameElement.getBoundingClientRect().width/innerWidth||1}catch(e){return 1}};
function sharp(i){if(!i||!wide()||i._h)return;const f=i.alt,w=i.offsetWidth*devicePixelRatio*zoom();if(w<i.naturalWidth*1.1)return;hdl().then(l=>{const q=(l.poster||{})[f];if(!q||i._h||q[1]<=i.naturalWidth)return;i._h=1;return grab(q[0]).then(n=>{if(i.isConnected&&i.alt===f){i.decoding='sync';i.src=n.src}},()=>{})})}
function sharpDay(){const n=$('pc').lastElementChild,t=document.querySelector('#day .t5');if(!wide()||!n||n._k||n._h||!t)return;const k=t.textContent.trim();n._h=1;hdl().then(l=>{const q=(l.day||{})[k];return q&&Promise.all([grab(q[0]),new Promise(y=>setTimeout(y,500))]).then(([m])=>{if(n.isConnected)n.style.backgroundImage=`url("${m.src}"),${n.style.backgroundImage}`},()=>{})})}
const near=new IntersectionObserver(l=>l.forEach(x=>{if(x.isIntersecting){near.unobserve(x.target);sharp(x.target)}}),{root:S,rootMargin:'500px 0px'});let ht=0;const sharp1=()=>{clearTimeout(ht);ht=setTimeout(()=>sharp(E0.querySelector('.tp .po img')),500)};
const make0=make;make=function(){make0.apply(this,arguments);dress();if(wide())sharp1()};
// from one envelope to the next: the whole window moves
const go0=go;go=function(i,d){if(!wide())return go0(i,d);if(document.querySelector('.pl.in,.ov.on'))return;d=d||(i<cur?-1:1);const M=D.length,to=(i%M+M)%M;if(still||!E0.innerHTML){cur=to;make();return}
if(go.t)return;cur=to;const w=H.clientWidth+80;E0.style.transition='transform .34s cubic-bezier(.4,0,.7,.6)';E0.style.transform=`translateX(${-d*w}px) rotate(${-d*1.5}deg)`;go.t=setTimeout(()=>{go.t=0;E0.style.transition='none';E0.style.transform=`translateX(${d*w}px) rotate(${d*1.5}deg)`;make();E0.getBoundingClientRect();E0.style.transition='transform .52s cubic-bezier(.16,1,.3,1)';E0.style.transform=''},330)};
addEventListener('dragstart',e=>{if(wide())e.preventDefault()});
// ---- Soon: the trophy stands on the stage beside the day, as large as the picture allows
window.place6=function(){const p=$('pc'),n=p.lastElementChild,t=document.querySelector('#day .t5');if(!n||!n._k||!t)return;const o=p.getBoundingClientRect(),l=L(),k=n._k,en=k==='en',X=(q,v)=>n.style.setProperty(q,v.toFixed(0)+'px'),y=(l?t.getBoundingClientRect().top-24:document.querySelector('#day .bd2').getBoundingClientRect().bottom-8)-o.top,m=up()+(document.querySelector('#day .al5')?l?146:118:l?44:84);X('--y',y-(en&&!l?40:0));X('--th',Math.min(l?640:430,y-m));X('--x',o.width*(l?en?.69:k==='ba'?.66:.68:en?.76:.78));X('--ew',Math.min(o.width*(l?.4:.42),l?440:340))};
// where each picture is cut in a wide window, so that the number stands beside the face: [size, place] for the iPad upright and for the wide window
const CUT0={'Wild Horse Nine':['116% auto','60% 6%','122% auto','56% 0'],Artificial:['141% auto','0 5%','126% auto','0 0'],Rose:['110% auto','0 42%','150% auto','0 17%'],Werwulf:['127% auto','0 13%','106% auto','100% 30%'],Elsinore:['169% auto','78% 100%','min(118%,calc((100dvh - 165px)*1.307)) auto','50% 100%'],Fjord:['80% auto','100% 0','max(78%,62vh) auto','100% 0'],'The Debut':['128% auto','0 58%','154% auto','0 47%'],'La Bola Negra':['100% auto','50% 24%','104% auto','0 24%'],'Club Kid':['112% auto','0 20%','112% auto','0 20%']};
function cut(){const n=$('pc').lastElementChild,t=document.querySelector('#day .t5');if(!n||n._k||!t)return;if(!n._bg)n._bg=[n.style.backgroundSize,n.style.backgroundPosition];const c=CUT0[t.textContent.trim()],o=L()?2:0;n.classList.toggle('side',t.textContent.trim()==='Fjord');n.classList.toggle('shade',t.textContent.trim()==='Wild Horse Nine');n.style.backgroundSize=wide()&&c?c[o]:n._bg[0];n.style.backgroundPosition=wide()&&c?c[o+1]:n._bg[1]}
// the rail (or the menu) takes the colour at the left side of the picture
const LE={};function rail(){const n=$('pc').lastElementChild;if(!n)return;const im=n.querySelector('.st5'),src=im?im.src:(/url\("?(data:[^")]+)/.exec(n.style.backgroundImage)||[])[1],v=document.querySelector('nav').style,set=c=>{v.setProperty('--nb',c);v.setProperty('--ni','#fff1d6')};if(!src||!L()||n.classList.contains('side'))return set('#0c0a0a');const key=src.length+src.slice(-60);if(LE[key])return set(LE[key]);const m=new Image;m.onload=()=>{const c=document.createElement('canvas'),x=c.getContext('2d');c.width=c.height=1;x.imageSmoothingQuality='high';x.drawImage(m,0,0,m.width*.06,m.height*.7,0,0,1,1);const d=x.getImageData(0,0,1,1).data;LE[key]='rgb('+[0,1,2].map(i=>Math.round(d[i]*.42+7))+')';if(S.scrollTop>H.offsetHeight/2)set(LE[key])};m.src=src}
const hue0=window.soonHue;window.soonHue=()=>wide()?rail():hue0&&hue0();new MutationObserver(()=>{if(!wide())return;cut();sharpDay();place6();if(wide()&&S.scrollTop>H.offsetHeight/2)rail()}).observe($('pc'),{childList:true});
// as many posters in a row as fill it
function un(){const g=document.querySelector('#un .g3');if(!g)return;const q=$('un').querySelector('h2'),n=g.children.length,w=g.clientWidth,mx=Math.max(1,Math.floor((w+24)/(L()?190:160)));let c=Math.min(n,mx);for(let k=c;k>=3;k--)if(n%k===0){c=k;break}c=Math.max(3,c);g.style.setProperty('--n',c);if(q){q.style.fontSize='100px';q.style.width='max-content';const z=q.offsetWidth;q.style.width='';q.style.fontSize=f1(Math.min(w/z*100,L()?190:130))+'px'}
g.querySelectorAll('.po img').forEach(x=>near.observe(x))}
new MutationObserver(()=>wide()&&un()).observe($('un'),{childList:true});
// ---- one category: its shelves stand side by side, every tape in the same size
function shelves(){if(!sh.classList.contains('az0'))return;const Z=all('.az',sh).filter(z=>z.querySelector('.rw0')),W=sh.clientWidth,vh=sh.clientHeight,sum=z=>all('.tp',z).reduce((a,b)=>a+(b._w=b._w||parseFloat(b.style.width))+1,0),pad=L()?96:64,min=L()?330:300;
Z.forEach(z=>{const t=z.querySelector('h2');if(!t._l){t._l=t.innerHTML.split('<br>');}sum(z)});
if(!wide()){Z.forEach(z=>{z.style.width='';z.style.height='';const t=z.querySelector('h2');t.innerHTML=t._l.join('<br>');t.style.fontSize=t.dataset.z+'px';all('.tp',z).forEach(b=>b.style.width=b._w+'px')});return}
// one row when the tapes stay large enough, else the first shelf alone and the rest under it
const fit=G=>{let fr=W,ss=0,K=1.7;const s=G.map(sum);for(let t=0;t<4;t++){const small=s.map(x=>x*K+pad<min);fr=W;ss=0;s.forEach((x,i)=>{fr-=small[i]?min:pad;ss+=small[i]?0:x});if(fr<0)return 0;K=ss?Math.min(1.7,fr/ss):1.7}return K};
const least=L()?1.02:.98;let G=[Z];if(Z.length>1&&fit(Z)<least)G=Z.length>2&&fit(Z.slice(0,2))>=least?[Z.slice(0,2),Z.slice(2)]:Z.length>2&&fit(Z.slice(1))>=least?[[Z[0]],Z.slice(1)]:Z.map(z=>[z]);
G.forEach((R,ri)=>{const l=L(),W0=R.reduce((a,z)=>a+sum(z),0),cap=vh*(l?R.length<2?.6:.58:G.length>1?.36:.46)/330;let K=Math.min(fit(R),cap);
// with little room left beside the tapes the drawing needs its place above them
if(l&&R.length>1&&(W-pad*R.length-W0*K)/R.length<190)K=Math.min(K,vh*.52/330);K=Math.max(.8,K);
const th=330*K,w=R.map(z=>Math.max(min,sum(z)*K+pad)),all0=w.reduce((a,b)=>a+b),mg=pad/2;let left=0;
const P=R.map((z,i)=>{const last=i===R.length-1,zw=last?W-left:Math.round(w[i]+(W-all0)*(w[i]/all0)),t=z.querySelector('h2'),rw=zw-mg-sum(z)*K-14,by=rw>(l?168:190),xr=ri===0&&last?66:0,av=zw-pad-xr-(R.length<2&&!by?200:0),tx0=t._l.map(x=>x.replace(/&amp;/g,'&')),high=l?vh*(by?.235:.165):999,size=a=>Math.min(big0(a,l?190:150,av),high/(a.length*.86)),s1=size([tx0.join(' ')]),s2=size(tx0),one=t._l.length<2||s1>=s2*(l?.82:.95)||zw>640&&!by,LL=one?[t._l.join(' ')]:t._l,tx=one?[tx0.join(' ')]:tx0,z0=one?s1:s2;left+=zw;
CX.font='800 100px Fr';return{z,zw,t,LL,xr,z0,rw,by,tb:34+z0*.86*LL.length+z0*.16+34,tw:Math.max(...tx.map(x=>CX.measureText(x).width-x.length*4.5))*z0/100}});
const tb=Math.max(...P.map(p=>p.tb)),hh=Math.round(l&&R.length>1?vh:tb+th+58+(R.length<2||P.every(p=>p.by)?30:236));
P.forEach(p=>{const{z,zw,t}=p,V=(n,v)=>z.style.setProperty(n,f1(v)+'px');z.style.width=zw+'px';z.style.height=hh+'px';V('--th',th);all('.tp',z).forEach(b=>b.style.width=f1(b._w*K)+'px');t.innerHTML=p.LL.join('<br>');t.style.fontSize=f1(p.z0)+'px';V('--cg',p.z0*.16+10);
// the drawing is as large as it goes, its heart always free: beside the tapes (its points run on behind them), above them, or beside the name. H: how much of it is heart, from its top
const star=!!z.querySelector('.dsc'),ros=!star&&!!z.querySelector('.bst circle'),[cw,ch]=star?[.55,.55]:ros?[.7,.76]:[.72,.66],O=[],reg=hh-58-p.tb,c0=zw-pad-p.tw-24-p.xr;
if(p.by){const s=Math.min(p.rw/cw,reg/(star?.9:1.02),l?720:560);O.push([s,58+Math.max(0,(reg-s)*.45),p.rw/2-s/2])}
{let s=Math.min((reg-th+8)/ch,zw*.72,430);const tp0=hh-58-th,ib=34+p.z0*(.86*p.LL.length+.1),cb=p.tb-14,ctw=mg+176;
// its points stay off the letters
if(star)for(;s>120;s-=4){const y=tp0-s*.765,x=zw-mg-s*.775;if(!(y<ib&&x+s*.28<mg+p.tw||y+s*.1<cb&&x+s*.1<ctw&&y+s*.5>cb-24))break}
O.push([s,58+th-s*(1-ch)*(star?.5:1)+2,star?mg-s*(1-cw)/2:mg*.3])}
if(c0>90){const s=Math.min(c0/(star?.72:.84),hh-58-th-12,360);O.push([s,th+62,mg*.5+p.xr])}
const q=O.sort((x,y)=>y[0]-x[0])[0];V('--art',Math.max(100,q[0]));V('--ab',q[1]);V('--ar',q[2])})});
// the race: the name and the trophies at the left, the list beside it
const r=all('.az',sh).pop();if(r.querySelector('.rc0')&&!r.querySelector('.rcs')){const x=document.createElement('div');x.className='rcs';const q=all('.rc0',r);q[0].before(x);x.append(...q);r.classList.add('race')}else if(!r.querySelector('.rc0'))r.classList.add('foot')}
const tapes0=tapes;tapes=function(){tapes0.apply(this,arguments);if(wide()){shelves();sh.dispatchEvent(new Event('scroll'))}};
// ---- all categories: the names of the strips in the size of their strip
function strips(){if(!sh.classList.contains('al0'))return;all('.stp',sh).forEach(b=>{const t=b.querySelector('b'),l=t.innerHTML.split('<br>').map(x=>x.replace(/&amp;/g,'&'));t.style.fontSize=f1(wide()?big0(l,b.clientHeight*.42,b.clientWidth-(L()?48:32)-b.clientHeight*1.12):big0(l,58,198))+'px'})}
const index0=index;index=function(){index0.apply(this,arguments);if(wide())strips()};$('ix').onclick=()=>index();
// ---- the rail takes the colour of an open list; the keys work on what is on top
const ov=$('ov'),pl=$('pl');new MutationObserver(()=>{const o=sh.classList.contains('in');app.classList.toggle('shon',o);if(o){const a=sh.classList.contains('az0')&&all('.az',sh)[0];app.style.setProperty('--shn',a?a.dataset.n:'#fff3e2');app.style.setProperty('--shc',sh.classList.contains('az0')?(all('.az',sh)[0]||{dataset:{}}).dataset.c:sh.dataset.c)}}).observe(sh,{attributes:true,attributeFilter:['class','data-c']});
const layer=()=>pl.classList.contains('in')?pl:ov.classList.contains('on')?ov.querySelector('.sh3'):document.querySelector('.mvc.in>div')||(sh.classList.contains('in')?sh:null);
addEventListener('keydown',e=>{if(!wide()||e.target.closest('input,textarea'))return;const o=layer(),halt=()=>{e.preventDefault();e.stopImmediatePropagation()};
if(e.key==='Escape'){if(o===pl||o&&o!==sh){halt();const b=o.querySelector('.x,.xx')||all('button',o).pop();b&&b.click()}else if(!o&&E0.classList.contains('op')&&S.scrollTop<H.offsetHeight/2){halt();flip(false);const b=$('sl');b&&b.focus({preventScroll:true})}return}
if(e.key==='Tab'&&o){const F=all('button,a[href],[tabindex="0"]',o).filter(x=>x.offsetWidth&&!x.closest('[inert]')&&getComputedStyle(x).visibility!=='hidden'),i=F.indexOf(document.activeElement);if(F.length&&(i<0||(e.shiftKey?i===0:i===F.length-1))){e.preventDefault();F[i<0?0:e.shiftKey?F.length-1:0].focus()}return}
if(/^Arrow(Left|Right)$/.test(e.key)){if(o===pl)return;if(o)return e.stopImmediatePropagation();
// below the envelope the arrows walk through the days that have something, and on into the next month
if(S.scrollTop>H.offsetHeight/2){halt();const d=e.key==='ArrowRight'?1:-1,Q=all('#gd .has'),i=Q.findIndex(x=>x.getAttribute('aria-pressed')==='true'),n=Q[i+d];if(n)return n.click();const M=all('#mo button'),m=M[M.findIndex(x=>x.getAttribute('aria-selected')==='true')+d];if(m){m.click();if(d<0){const q=all('#gd .has').pop();q&&q.click()}}}}},true);
// turning the iPad or pulling the window
let was=wide(),rt=0,sized=()=>{const w=wide();if(w!==was){was=w;const o=E0.classList.contains('op');make();if(o)flip(true)}else if(w)dress();if(sh.classList.contains('in')){shelves();strips()}cut();if(w){un();sharpDay();sharp1();place6();if(S.scrollTop>H.offsetHeight/2)rail()}};
let sec=0,st=0;S.addEventListener('scroll',()=>{if(L()&&S.scrollTop>H.offsetHeight/2)rail();if(!rt)sec=S.scrollTop>H.offsetHeight*.6},{passive:true});addEventListener('resize',()=>{const s=sec;cancelAnimationFrame(rt);rt=requestAnimationFrame(()=>{sized();if(s&&wide()&&S.scrollTop<H.offsetHeight*1.5)S.scrollTop=H.offsetHeight;rt=0})});
if(wide()){un();cut();sharpDay();place6();document.fonts.ready.then(()=>{place6();un()})}
})();
