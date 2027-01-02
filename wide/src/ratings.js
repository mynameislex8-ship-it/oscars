// My ratings on iPad and PC: one long box under the whole window; above it the tape, front and back side by side, and the letter with its name and the review.
// The page's own script (R7) asks RW for every measure; under 700 px it never does.
(function(){var R=window.R7;if(!R)return;
var st=R.st,fr=R.fr,rk=R.rk,row=R.row,nav=document.querySelector('nav'),$=function(q){return document.querySelector(q)},EA=R.EA,calm=R.calm,IMG=new URL('img/',document.currentScript.src).href;
var G={W:0,L:false,fh:0,rh:0,th:0,tw:0,x0:0,bx:0,fx:0,fy:0,cw:0,nh:0},V=function(k,v){st.style.setProperty(k,v)},px=function(n){return Math.round(n)+'px'};
// the long front: its hole and its parcel tape are pieces of their own, so they keep their shape in every width
var fb=$('#fb');['ho7','tr7 a','tr7 b','tr7 c'].forEach(function(c){var i=document.createElement('i');i.className=c;fb.insertBefore(i,fb.firstChild)});
// ---- pictures in full size: the poster for the front, the scene for the back
var ART={},OWN={'the-odyssey':['r-the-odyssey.webp',''],'the-debut':['r-the-debut.webp','r-the-debut-still.webp']};
function pic(k){if(ART[k])return ART[k];if(OWN[k])return ART[k]=Promise.resolve({art:IMG+OWN[k][0],still:OWN[k][1]&&IMG+OWN[k][1]});var v='';try{v=parent.FILMV&&parent.FB[k]?'?v='+parent.FB[k][2]:''}catch(e){}
  return ART[k]=fetch('../films/'+k+'.json'+v).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){if(!j.mini)return{art:j.art||'',still:j.still||''};var u=IMG+'p/'+k+'.webp',i=new Image;return new Promise(function(ok){i.onload=function(){ok({art:u,still:j.still||''})};i.onerror=function(){ok({art:j.mini,still:j.still||''})};i.src=u})}).catch(function(){ART[k]=0;return{}})}
function dec(u){if(!u)return Promise.resolve('');var i=new Image;i.src=u;return(i.decode?i.decode():Promise.resolve()).then(function(){return u},function(){return u})}
function art(k){pic(k).then(function(j){if(j.art)return dec(j.art).then(function(u){R.HI[k]=u;st.querySelectorAll('[data-k="'+k+'"]').forEach(function(t){if(t.querySelector('.fc'))R.sharp(t,u)})});if(parent!==window)parent.postMessage({oscarsCover:k},'*')})}
// ---- measures
function size(){var H=st.clientHeight,W=st.clientWidth,L=innerWidth>=1024,nh=L?0:nav.offsetHeight,B=L?H/2-140:Math.max(280,Math.min(390,(H-nh)*.305)),m=L?48:32,z;B=Math.max(200,B);
  G.L=L;G.W=W;G.nh=nh;G.fh=Math.round(Math.max(84,Math.min(150,B*.42)));G.rh=Math.round(B-G.fh);G.x0=L?104:0;R.H=H;var rt=R.rt=H-nh-G.fh-G.rh;G.th=Math.round(Math.max(230,Math.min(360,G.rh+150)));G.tw=Math.round(G.th*46/240);
  var gap=L?58:56;
  if(L){z=Math.min((rt-46)/198,(W-104-96-Math.max(330,(W-200)*.35)-gap-40)/232);G.bx=W-m-116*z;G.fx=G.bx-gap-116*z;G.fy=28+7*z+(rt-46-198*z)/2;G.nx=104+m;G.cw=G.fx-40-G.nx}
  else{z=Math.min((rt-98-128)/194,(W-2*m-gap-8)/232);var sp=Math.min(gap+40,W-2*m-8-232*z);G.fx=(W-232*z-sp)/2+4;G.bx=G.fx+116*z+sp;G.fy=98+6*z;G.nx=m;G.cw=W-2*m}
  R.z=z;V('--rt',px(rt));V('--nh',nh+'px');V('--fh',G.fh+'px');V('--th',G.th+'px');V('--tw',G.tw+'px');V('--nx',px(G.nx));V('--cr',px(L?W-G.nx-G.cw:m));
  rk.style.top=rt+'px';rk.style.height=G.rh+'px';var i=$('#in');i.style.top=rt-3+'px';i.style.height=G.rh+4+'px';
  nav.querySelectorAll('a').forEach(function(a){var y=a.offsetTop+a.offsetHeight/2;a.classList.toggle('onb',L&&y>rt)})}
function rest(){return'translate('+G.fx.toFixed(1)+'px,'+G.fy.toFixed(1)+'px) rotate(1.2deg)'}
function from(k){var q=R.X0()[k],z=R.z,cx=G.x0+q[0]-rk.scrollLeft+q[1]/2-58*z,s=G.th/(184*z);return['translate('+cx+'px,'+(R.rt+18+G.th/2-92*z)+'px) scale('+s+')','translate('+cx+'px,'+(R.rt-G.th*.29-92*z)+'px) scale('+s*1.06+')']}
// ---- the box from edge to edge: a card for every score, the tapes of that score behind it. What is left over makes the cards wider; a handful of tapes shows its covers
function build(){var L=R.L,RA=R.RA,rw=rk.clientWidth,tw=G.tw,th=G.th,x=20,h='',X={},N=L.length,sc=function(k){return Math.floor(RA[k])||'½'},got={},few=N>1&&N<5;L.forEach(function(k){(got[sc(k)]=got[sc(k)]||[]).push(k)});
  var sq=1,w=function(k){var t=R.TPF[R.SL[k]];return Math.round((t?t.w:48)*th/440*sq)},fw=Math.round(th*116/184),S=[5,4,3,2,1],sum=L.reduce(function(n,k){return n+w(k)+3},0),n5=5+(got['½']?1:0);
  if(few&&N*(fw+10)+n5*(tw+30)<=rw-40)sum=N*(fw+10);else few=false;
  if(got['½'])S.push('½');if(sum+n5*(tw+4)>rw-40)S=S.filter(function(s){return got[s]});
  var fr0=rw-40-S.length*(tw+4);if(!few&&sum>fr0&&sum*.9<=fr0)sq=(fr0-N*4)/sum,sum=L.reduce(function(n,k){return n+w(k)+3},0);/* a little too many: they stand closer */
  var ex=Math.max(0,(rw-40-sum-S.length*(tw+4))/S.length);
  S.forEach(function(s,i){var v=+s||1,c='',two=ex<158,q=two?Math.min(46,(ex-18)/2,(G.rh-82)/2.1):Math.min(54,(ex-22)/4),r=Math.min(50,q*1.12);
    if(ex>70)for(var j=0;j<v-1&&s!=='½';j++)c+='<img src="'+R.STK[(j*2+v)%6]+'" alt="" style="left:'+(tw+(two?4+q*(j%2):6+q*j)).toFixed(1)+'px;top:'+(two?44+(j>>1)*q*.96+(j%2?-3:4):[52,43,55,46][j]).toFixed(1)+'px;width:'+r.toFixed(1)+'px;height:'+r.toFixed(1)+'px;transform:rotate('+[-9,7,-5,11][j]+'deg)">';
    if(ex>6)h+='<i class="ce7" style="left:'+(x+5)+'px;width:'+(tw+ex-9).toFixed(1)+'px">'+c+'</i>';
    h+='<span class="cd7" style="left:'+x+'px;background-image:url('+R.BX.card+');transform:rotate('+(i%2?.5:-.4)+'deg)"><img src="'+R.STK[[0,2,3][v%3]]+'" alt=""><b>'+s+'</b></span>';x+=tw+ex+4;
    (got[s]||[]).forEach(function(k){var f=R.SL[k],i=L.indexOf(k),q=few?fw:w(k),y=[16,24,12,20,15,26][i%6]+6;X[k]=[x,q];h+='<i class="gp7" style="left:'+x+'px;width:'+q+'px"></i><button data-k="'+k+'" class="'+(few?'fa7':'')+'" style="left:'+x+'px;width:'+q+'px;--y:'+y+'px" aria-label="'+R.esc(f)+', '+RA[k]+' of 5 stars">'+(few?'<span class="fc" style="--z:'+(th/184).toFixed(4)+'">'+R.box3(f)+'</span>':'<img src="'+(R.TPS[f]||'')+'" alt="">')+'</button>';x+=q+(few?10:3)})});
  R.X=X;row.style.width=Math.max(x+20,0)+'px';row.innerHTML=h;rk.classList.toggle('fits',row.offsetWidth<=rw+1);if(few)L.forEach(function(k){if(R.HI[k])R.sharp(row.querySelector('[data-k="'+k+'"]'),R.HI[k]);else art(k)});
  if(!N){var p=R.PTN[R.WO['La Bola Negra']],t=$('.ptn');st.classList.add('lt');t.style.backgroundImage=p[0];t.style.backgroundSize=p[1];nav.style.setProperty('--n7','#2b0a10');st.style.color=''}
  var a=L.reduce(function(n,k){return n+RA[k]},0)/(N||1);$('.ink').innerHTML=N?N+' '+(N>1?'tapes':'tape')+'<small>'+a.toFixed(1).replace('.0','')+' on average</small>':''}
// ---- the back of the box: the scene, what it is about, kind and length, as on the tape in Movies
var ICG='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9.500h16V19H4zM4 9.500l15-4.500 1 3.300-11.500 1.200M8 8.300l2.500 1.200M12.500 7l2.500 2"/></svg>',ICT='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.500"/><path d="M12 7.500V12l3 2"/></svg>';
function back(k,d){fr.querySelectorAll('.bk7').forEach(function(o){if(d<0||calm)return o.remove();o.classList.add('off');o.animate([{opacity:1,transform:at(0)},{opacity:0,transform:at(-70)}],{duration:240,easing:'ease-in',fill:'forwards'}).onfinish=function(){o.remove()}});
  var f=R.SL[k],x=R.TPF[f]||{},z=R.z,p=R.PTN[R.WO[f]],e=document.createElement('div');e.className='bk7';e.dataset.b=k;e.style.cssText='width:'+116*z+'px;height:'+184*z+'px;--z:'+z+';--bg:'+(x.bg||'#253b5c')+';--bi:'+(x.bi||'#fff1d6')+';transform:'+at(0);
  e.innerHTML='<span class="pt7" style="background-image:'+p[0].replace(/"/g,"'")+';background-size:'+p[1]+'"></span><span class="st8"></span><span class="tx7">'+(x.ds?'<span class="ds7">'+R.esc(x.ds)+'</span>':'')+'<span class="mt7">'+(x.g?'<span>'+ICG+R.esc(x.g)+'</span>':'')+(x.t?'<span>'+ICT+R.esc(x.t)+'</span>':'')+'</span></span><span class="wr w'+(([].reduce.call(f,function(a,c){return a*31+c.charCodeAt(0)|0},7)>>>0)+1)%3+'"></span>';
  fr.insertBefore(e,fr.firstChild);pic(k).then(function(j){if(!j.still){e.classList.add('nos7');fit();return}dec(j.still).then(function(u){var s=e.querySelector('.st8');s.style.backgroundImage='url("'+u+'")';if(!calm)s.animate([{opacity:0},{opacity:1}],{duration:260})})});
  function fit(){var t=e.querySelector('.ds7');if(!t)return;var big=e.classList.contains('nos7'),s=z*(big?13.5:8.6),b=e.querySelector('.tx7');do{t.style.fontSize=s+'px';t.style.lineHeight=Math.round(s*1.16)+'px';s-=.5}while(b.scrollHeight>b.clientHeight+1&&s>15)}
  fit();if(d>=0&&!calm)e.animate([{opacity:0,transform:at(-(G.bx-G.fx)*.72)},{opacity:1,offset:.25},{opacity:1,transform:at(0)}],{duration:560,delay:Math.max(0,d-150),easing:EA,fill:'backwards'})}
function at(dx){return'translate('+(G.bx+dx).toFixed(1)+'px,'+G.fy.toFixed(1)+'px) rotate(-.9deg)'}
// ---- the letter: the name, giant, and the whole review as far as the sheet reaches
function note(k,d){back(k,d);fr.querySelectorAll('.nt7').forEach(function(o){if(d<0||calm||o.dataset.off)return o.remove();o.dataset.off=1;o.animate([{opacity:1},{opacity:0,transform:'translate(-22px,8px) rotate(-4deg)'}],{duration:200,easing:'ease-in',fill:'forwards'}).onfinish=function(){o.remove()}});
  var f=R.SL[k],m=R.MI[k],t=m&&m.t&&m.t.trim().replace(/\s+/g,' ')||'',n=document.createElement('div');n.className='nt7 wd'+(t?' rv7':'');n.innerHTML='<b>'+R.nm(f)+'</b>'+(t?'<i></i>':'');fr.append(n);var b=n.firstChild,i=n.lastChild,mx,s;
  if(G.L){n.style.width=px(G.cw);mx=R.rt-124-28;s=Math.min(t?92:128,G.cw/3.5);
    do{b.style.fontSize=s+'px';s-=2}while((b.scrollWidth>b.clientWidth+1||b.offsetHeight>mx*(t?(t.length>170?.33:.5):.78))&&s>34);if(t)words(i,t,[26,22,19],function(){return n.offsetHeight<=mx});
    n.style.top=px(118+Math.max(0,(mx-n.offsetHeight)*.42))}
  else{/* the sheet lies over the foot of the tape, never over the words on its back */var lim=Math.max(104,R.rt+4-(G.fy+175*R.z+6));n.style.maxWidth=px(G.cw);if(t)n.style.width=px(G.cw);s=t?60:72;do{b.style.fontSize=s+'px';s-=2}while((b.scrollWidth>b.clientWidth+1||n.offsetHeight>lim)&&s>30);
    if(t)words(i,t,[22,20,18],function(){return n.offsetHeight<=lim&&i.offsetHeight<=96});else{var g=document.createRange();g.selectNodeContents(b);n.style.width=Math.ceil(g.getBoundingClientRect().width)+86+'px'}n.style.bottom=px(R.H-R.rt-10)}
  var c=getComputedStyle(st).color;nav.style.setProperty('--n7',st.style.color||c);row.querySelectorAll('button').forEach(function(q){q.tabIndex=q.dataset.k===k?-1:0});if(row.contains(document.activeElement)){var tp=fr.querySelector('a.tp7[data-k="'+k+'"]');tp&&tp.focus({preventScroll:true})}
  if(d>=0&&!calm)n.animate([{opacity:0,transform:'translate(-26px,14px) rotate(-6deg)'},{opacity:1,transform:'rotate(-1.400deg)'}],{duration:420,delay:d,easing:EA,fill:'backwards'})}
function words(i,t,Z,ok){for(var q=0;q<Z.length;q++){i.style.fontSize=Z[q]+'px';i.style.lineHeight=Math.round(Z[q]*1.27)+'px';i.textContent=t;if(ok())return}
  var a=0,b=t.length,c;while(b-a>1){c=(a+b)>>1;i.textContent=t.slice(0,c)+'…';if(ok())a=c;else b=c}c=t.slice(0,a);b=Math.max(c.lastIndexOf('. '),c.lastIndexOf('! '),c.lastIndexOf('? '));i.textContent=b>a*.7?c.slice(0,b+1):c.slice(0,c.lastIndexOf(' '))+'…'}
window.RW={size:size,rest:rest,from:from,build:build,note:note,art:art};
// ---- going through the tapes: wheel, keys, the mouse that holds the box
var on=function(){return innerWidth>=700&&R.L.length},want=0;
function go(d,to){var L=R.L,i=to===undefined?L.indexOf(want||R.cur)+d:to,k=L[Math.max(0,Math.min(L.length-1,i))];if(!k||k===(want||R.cur))return;want=k;step()}
function step(){if(!want)return;if(R.lock){setTimeout(step,40);return}var k=want;want=0;if(k!==R.cur&&R.L.indexOf(k)>=0)R.show(k)}
addEventListener('keydown',function(e){if(!on()||e.metaKey||e.ctrlKey||e.altKey)return;var k=e.key;if(k==='ArrowRight'||k==='ArrowLeft'){e.preventDefault();go(k==='ArrowRight'?1:-1)}else if(k==='Home'||k==='End'){e.preventDefault();go(0,k==='Home'?0:R.L.length-1)}else if(k==='Enter'&&(document.activeElement===document.body||!document.activeElement)){var t=fr.querySelector('a.tp7[data-k="'+R.cur+'"]');if(t){fr.dispatchEvent(new PointerEvent('pointerdown',{clientX:0}));/* a swipe before this no longer counts */t.click()}}});
var acc=0,last=0,rest0=0;st.addEventListener('wheel',function(e){if(!on()||e.ctrlKey)return;e.preventDefault();var d=Math.abs(e.deltaX)>Math.abs(e.deltaY)?e.deltaX:e.deltaY;if(e.deltaMode===1)d*=30;
  if(rk.contains(e.target)&&!rk.classList.contains('fits')){rk.scrollLeft+=d;return}
  var t=e.timeStamp;if(t-last>160)acc=rest0=0;last=t;if(t<rest0)return;acc+=d;if(Math.abs(acc)>50){go(acc>0?1:-1);acc=0;rest0=t+420}},{passive:false});
var D=null,moved=0;rk.addEventListener('pointerdown',function(e){moved=0;if(!on()||(e.pointerType!=='mouse'&&!rk.classList.contains('fits'))||e.button)return;D={x:e.clientX,s:rk.scrollLeft,d:0,fit:rk.classList.contains('fits')}});
addEventListener('pointermove',function(e){if(D){D.d=e.clientX-D.x;if(Math.abs(D.d)>6)moved=1;if(!D.fit)rk.scrollLeft=D.s-D.d}else if(innerWidth>=700&&R.g&&R.g.on){var b=fr.querySelector('.bk7:not(.off)');if(b)b.style.translate=(R.g.d||0)*.3+'px 0'}},{passive:true});
function up(){if(D){var q=D;D=null;if(q.fit&&moved&&Math.abs(q.d)>46)go(q.d<0?1:-1)}if(innerWidth<700)return;var b=fr.querySelector('.bk7:not(.off)');if(b&&b.style.translate){var t=b.style.translate;b.style.translate='';if(!calm)b.animate([{translate:t},{translate:'0px 0'}],{duration:320,easing:EA})}}
addEventListener('pointerup',up);addEventListener('pointercancel',up);
rk.addEventListener('click',function(e){if(moved){e.stopPropagation();e.preventDefault();moved=0}},true);
// the keys belong to this page as soon as it is the one in front
function mine(){try{if(innerWidth>=700&&window.frameElement&&frameElement.classList.contains('on')&&!/^(INPUT|TEXTAREA)$/.test(parent.document.activeElement.tagName))window.focus()}catch(e){}}
addEventListener('message',function(e){if(e.source===parent&&e.data&&e.data.oscarsIn)setTimeout(mine,60)});setTimeout(mine,400);setTimeout(mine,1500);
// letters arrive late: what was measured is measured again
function again(){if(innerWidth>=700)R.draw()}again();if(document.fonts&&document.fonts.ready)document.fonts.ready.then(again);
// across the 700 line the page draws itself again with the other measures
var w0=innerWidth>=700;addEventListener('resize',function(){var w=innerWidth>=700;if(w!==w0){w0=w;nav.querySelectorAll('.onb').forEach(function(a){a.classList.remove('onb')});fr.querySelectorAll('.bk7').forEach(function(b){b.remove()});R.draw()}});
})();
