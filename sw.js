// الأوفلاين اتنقل للبرنامج الواحد: يمسح الكاش القديم ويحوّل الصفحات المفتوحة للينك الجديد
const NEW_URL='https://mohamedhamedyg-alt.github.io/maint-compressors/';
self.addEventListener('install', e=>{ self.skipWaiting(); });
self.addEventListener('activate', e=>{ e.waitUntil(caches.keys().then(ks=>Promise.all(ks.map(k=>caches.delete(k)))).then(()=>self.clients.claim()).then(()=>self.clients.matchAll({type:'window'})).then(cs=>Promise.all(cs.map(c=>c.navigate(NEW_URL).catch(()=>{}))))); });
self.addEventListener('fetch', e=>{ if(e.request.mode==='navigate'){ e.respondWith(Response.redirect(NEW_URL, 302)); } });
