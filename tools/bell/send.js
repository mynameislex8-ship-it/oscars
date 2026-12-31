// a notification from Sealed itself: node tools/bell/send.js "Title" "Text" [page: home soon picks movies moods] ...more of three
// needs /home/user/.sealed/sender.json (this app's sending key) and phone.json (the phone's address). Neither is ever printed or put in a repository
const fs=require('fs'),D='/home/user/.sealed/',wp=require(process.cwd()+'/pushtest/node_modules/web-push'),a=process.argv.slice(2);(async()=>{
const k=JSON.parse(fs.readFileSync(D+'sender.json')),P=JSON.parse(fs.readFileSync(D+'phone.json')),gone=new Set;
wp.setVapidDetails('https://mynameislex8-ship-it.github.io/oscars/',k.pub,k.key);let bad=0;
for(const to of P.list)for(let i=0;i+1<a.length;i+=3)try{const r=await wp.sendNotification(to,JSON.stringify({title:a[i],body:a[i+1],go:a[i+2]||'home'}),{TTL:86400,urgency:'high',proxy:process.env.HTTPS_PROXY});console.log('Apple took it, answer',r.statusCode)}catch(e){bad=1;if(e.statusCode===404||e.statusCode===410)gone.add(to.endpoint);console.log('not sent, answer',e.statusCode||e.message.slice(0,120))}if(gone.size){P.list=P.list.filter(x=>!gone.has(x.endpoint));fs.writeFileSync(D+'phone.json',JSON.stringify(P))}process.exitCode=bad})()
