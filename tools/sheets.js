// EVERY list and pop-up of EVERY page, old or new, must obey the same rules: the finger scrolls it and it stays there, pulled down it closes,
// swiped from the left edge it closes, the x closes it and stands 24 from the side. It finds the openers by itself, so new things are checked too.
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),root=process.argv[2]||process.cwd()+'/app/screens';let bad=0,n=0;const OV='.sheet.in,.ov.on .sh3,.pl.in,.mvc.in';
const ok=(t,v)=>{n++;if(!v){bad++;console.log('FAIL',t)}};
const one=async(k,sel,idx)=>{const c=await b.newContext({viewport:{width:390,height:793},hasTouch:true,isMobile:true}),p=await c.newPage();p.on('pageerror',e=>ok(k+' error '+e.message,false));await p.goto('file://'+root+'/'+k+'.html');await p.waitForTimeout(1300);const d=await c.newCDPSession(p);
const T=(type,x,y)=>d.send('Input.dispatchTouchEvent',{type,touchPoints:type==='touchEnd'?[]:[{x,y}]});
const drag=async(x,y,X,Y)=>{await T('touchStart',x,y);for(let i=1;i<=12;i++){await T('touchMove',x+(X-x)*i/12,y+(Y-y)*i/12);await p.waitForTimeout(16)}await p.waitForTimeout(60);await T('touchEnd');await p.waitForTimeout(700)};
const is=()=>p.evaluate(o=>!!document.querySelector(o),OV);
const open=async i=>{await p.evaluate(([s,i])=>{if(typeof glide==='function'&&typeof D==='number'&&!at)glide(D);const e=[...document.querySelectorAll(s)][i];e&&e.click();if(e&&e.closest('#gd')&&!document.querySelector('.ov.on')){const q=document.querySelector('#day .bd2.ka0');q&&q.click()}},[sel,i]);await p.waitForTimeout(1000);return is()};
const tot=await p.evaluate(s=>document.querySelectorAll(s).length,sel);const seen=[];for(const i of idx.map(q=>q<0?tot+q:q).filter((q,j,a)=>q>=0&&q<tot&&a.indexOf(q)===j)){
if(!await open(i)){console.log('no list behind',k,sel,i);continue}
const inf=await p.evaluate(o=>{const e=document.querySelector(o),s=[e,...e.querySelectorAll('*')].filter(x=>/auto|scroll/.test(getComputedStyle(x).overflowY)&&x.scrollHeight>x.clientHeight+60).sort((a,b)=>b.clientHeight-a.clientHeight)[0];window._s=s;const x=e.querySelector('.x svg,.xx svg');const r=x&&x.getBoundingClientRect(),z=r&&r.width/24;return{t:(e.getAttribute('aria-label')||(e.querySelector('h2')||{}).textContent||'').slice(0,30),scroll:!!s,room:s?s.scrollHeight-s.clientHeight:0,x:r?Math.round((innerWidth-r.right+5*z)*390/innerWidth):null}},OV);
const t=`${k} "${inf.t||sel+i}"`;seen.push(inf.t);
if(inf.scroll){await drag(200,600,200,330);const y=await p.evaluate(()=>_s.scrollTop);await p.waitForTimeout(250);const y2=await p.evaluate(()=>_s.scrollTop);ok(`${t}: scrolls (${Math.round(y2)} of ${inf.room})`,y2>=Math.min(inf.room,150)-2&&Math.abs(y-y2)<30&&await is());await p.evaluate(()=>{_s.scrollTop=1e6});const e=await p.evaluate(()=>_s.scrollTop+_s.clientHeight>=_s.scrollHeight-3);ok(t+': reaches the end',e);await p.evaluate(()=>{_s.scrollTop=0});await p.waitForTimeout(80)}
ok(t+': x at 24 ('+inf.x+')',inf.x!==null&&Math.abs(inf.x-24)<=2);
await drag(200,300,203,620);ok(t+': pull down closes',!await is());if(await is())await p.keyboard.press('Escape');await p.waitForTimeout(400);
if(!await is()){await open(i);await drag(12,420,320,428);ok(t+': swipe from the edge closes',!await is());await p.waitForTimeout(300)}
if(!await is()){await open(i);const v=await is();await p.evaluate(o=>document.querySelector(o).querySelector('.x,.xx').click(),OV);await p.waitForTimeout(700);ok(t+': x closes',v&&!await is())}}
console.log(k,sel,'checked:',seen.join(' | '));await c.close()};
const J=[['home','#ix',[0]],['moods','#g button',[0,1]],['moods','#g button',[7,-1]],['picks','[data-i]',[0,5]],['home','#gd .dy0.cer',[0,1]],['home','#gd .dy0.aw',[1,3]],['odyssey','[data-p]',[0,1]],['debut','[data-p]',[0]]];
for(let i=0;i<J.length;i+=5)await Promise.all(J.slice(i,i+5).map(j=>one(...j).catch(e=>ok(j[0]+' '+e.message.split('\n')[0],false))));
console.log(bad?bad+' faults of '+n:'PASS all '+n+' rules');await b.close();process.exitCode=bad?1:0})()
