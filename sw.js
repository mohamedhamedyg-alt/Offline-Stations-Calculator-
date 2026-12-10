const CACHE='canal-app-v27';
self.addEventListener('install',e=>{ self.skipWaiting(); e.waitUntil(caches.open(CACHE).then(c=>c.addAll(['./','./index.html']).catch(()=>{}))); });
self.addEventListener('activate',e=>{ e.waitUntil((async()=>{ const ks=await caches.keys(); await Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k))); await self.clients.claim(); const cls=await self.clients.matchAll({type:'window'}); for(const c of cls){ try{ if('navigate' in c) await c.navigate(c.url); }catch(e){} } })()); });
self.addEventListener('fetch',e=>{
  const req=e.request; if(req.method!=='GET') return;
  const u=new URL(req.url);
  if(u.origin===location.origin){
    e.respondWith(fetch(req).then(r=>{ const c=r.clone(); caches.open(CACHE).then(ca=>ca.put(req,c)).catch(()=>{}); return r; }).catch(()=>caches.match(req).then(m=>m||caches.match('./index.html'))));
  } else {
    e.respondWith(caches.match(req).then(m=>m||fetch(req).then(r=>{ const c=r.clone(); caches.open(CACHE).then(ca=>ca.put(req,c)).catch(()=>{}); return r; }).catch(()=>m)));
  }
});
