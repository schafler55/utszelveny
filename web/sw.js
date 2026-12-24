const C="utszelveny-v1.6.5.0";
const FILES=["./manifest.webmanifest","./icon-192.png","./icon-512.png","./icon-maskable-512.png"];
// A new version installs in the background and then waits: the app asks the user, and "Frissítés" sends "skip".
// Otherwise it takes over once every ÚtSzelvény tab is closed. Saved data (localStorage) is not part of this cache,
// so an update never touches it.
// The page (8–9 MB, about 3.3 MB compressed) is downloaded once and stored under both addresses the app opens at
// ("./" and "./index.html"). An update comes from the server (cache:"reload"), so the browser's short-term copy
// can't install the old version again. The very first install takes the copy the browser has just loaded (the
// address of the open tab, e.g. ./?pont=…), so a first visit downloads the page only once (user, 2026-12-01).
self.addEventListener("install",e=>{e.waitUntil((async()=>{
  const first=!(await caches.keys()).some(k=>k.startsWith("utszelveny-")),mode=first?"default":"reload";
  let url="./";
  if(first){const w=(await self.clients.matchAll({type:"window",includeUncontrolled:true})).find(w=>w.url.startsWith(self.registration.scope));if(w)url=w.url}
  const r=await fetch(new Request(url,{cache:mode}));
  if(!r.ok)throw new Error("index.html: "+r.status);
  const c=await caches.open(C);
  await c.put("./index.html",r.clone());await c.put("./",r);
  await c.addAll(FILES.map(f=>new Request(f,{cache:mode})));
})())});
self.addEventListener("message",e=>{if(e.data==="skip")self.skipWaiting()});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))));self.clients.claim()});
// only the app's own files are served from the cache; map tiles go straight to the network (browser HTTP cache)
// ?fresh (the update check, the texts overview page reading index.html) always goes to the network
self.addEventListener("fetch",e=>{const u=new URL(e.request.url);if(u.origin!==self.location.origin||u.searchParams.has("fresh"))return;e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request)))});
