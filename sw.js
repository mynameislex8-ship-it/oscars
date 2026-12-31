const V='oscars-3b9f1dcab4',L=["./", "apple-touch-icon.png", "favicon.png", "icon-192.png", "icon-512.png", "manifest.webmanifest", "screens/debut.html", "screens/film.html", "screens/home.html", "screens/moods.html", "screens/movies.html", "screens/odyssey.html", "screens/picks.html", "screens/shortlists.html", "screens/soon.html", "screens/watch.html"];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(L.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('oscars-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
// a film is kept on the phone from the first time it is opened, and fetched again only when it changed
if(u.pathname.includes('/films/')){e.respondWith(caches.open('films').then(c=>c.match(e.request).then(r=>r||fetch(e.request).then(n=>{if(n.ok){const k=n.clone();c.delete(e.request,{ignoreSearch:true}).then(()=>c.put(e.request,k))}return n}).catch(x=>c.match(e.request,{ignoreSearch:true}).then(o=>{if(o)return o;throw x})))));return}
e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request)))});
