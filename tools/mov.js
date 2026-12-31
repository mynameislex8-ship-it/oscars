// the motion, frame by frame, in the real app: tab change, sheet opening and closing
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');(async()=>{
const T={'.html':'text/html','.json':'application/json','.js':'text/javascript'};const sv=http.createServer((q,r)=>{const f=path.join('app',decodeURI(q.url.split('?')[0]).replace(/\/$/,'/index.html'));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':T[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(0);
const b=await chromium.launch(),p=await b.newPage({viewport:{width:393,height:852},hasTouch:true,isMobile:true});const er=[];p.on('pageerror',e=>er.push(String(e)));await p.goto('http://localhost:'+sv.address().port+'/');await p.waitForTimeout(6000);
const F=k=>p.frames().find(f=>f.url().includes('/'+k+'.html'));
const seq=async(n,go,ts)=>{await go();for(const [i,t] of ts.entries()){await p.evaluate(()=>0);await p.screenshot({path:`tr/mv-${n}${i}.png`})}};
// slow everything so the pictures catch the middle
const c=await p.context().newCDPSession(p);await c.send('Animation.enable');const slow=async r=>{await c.send('Animation.setPlaybackRate',{playbackRate:r})};
await p.screenshot({path:'tr/mv-h.png'});await slow(.12);
await seq('t',()=>F('home').evaluate(()=>[...document.querySelectorAll('nav a')][1].click()),[1,2,3,4,5]);await slow(1);await p.waitForTimeout(800);await p.screenshot({path:'tr/mv-m.png'});
const s=await p.evaluate(()=>{const o=[];return new Promise(r=>{const f=document.querySelector('iframe.on').contentWindow;let t0=performance.now(),l=t0,m=0;[...f.document.querySelectorAll('nav a')][0].click();(function k(n){m=Math.max(m,n-l);o.push(+(n-l).toFixed(0));l=n;n-t0<700?requestAnimationFrame(k):r([m.toFixed(0),o.length])})(l)})});
console.log('tab: longest gap ms / frames',s,'errors',er);await b.close();sv.close()})()
