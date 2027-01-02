/* Hors-ligne : seuls les fichiers nouveaux ou modifies sont telecharges. Le deck n'est jamais touche ici. */
const V='19eb960b0f', C='grimoire-fichiers', M='manifeste-'+V;
const lire=async()=>{const r=await (await caches.open(C)).match(M);return r?(await r.json()).fichiers:null};
let F=null;
self.addEventListener('install',e=>e.waitUntil((async()=>{
  const m=await (await fetch('fichiers.json?v='+V,{cache:'no-store'})).json();
  /* Pendant une mise en ligne, la liste peut encore etre celle d'avant : on abandonne, le navigateur reessaiera. */
  if(m.version!==V)throw Error('version');
  const c=await caches.open(C), L=Object.entries(m.fichiers); let i=0;
  const un=async()=>{while(i<L.length){const [p,h]=L[i++],k=p+'?h='+h;if(!(await c.match(k))){const r=await fetch(k,{cache:'no-store'});if(!r.ok)throw Error(p);await c.put(k,r)}}};
  await Promise.all([un(),un(),un(),un()]); await c.put(M,new Response(JSON.stringify(m)));
})()));
self.addEventListener('activate',e=>e.waitUntil((async()=>{
  const c=await caches.open(C); F=await lire(); const ok=new Set(Object.entries(F).map(([p,h])=>new URL(p+'?h='+h,registration.scope).href).concat(new URL(M,registration.scope).href));
  for(const k of await c.keys()) if(!ok.has(k.url)) await c.delete(k);
  await clients.claim();
})()));
self.addEventListener('message',e=>{if(e.data==='maj')skipWaiting()});
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url); if(e.request.method!=='GET'||!u.href.startsWith(registration.scope))return;
  let p=u.pathname.slice(new URL(registration.scope).pathname.length)||'index.html'; if(p==='fichiers.json'||p==='sw.js')return;
  e.respondWith((async()=>{F=F||await lire(); if(F&&F[p]){const r=await (await caches.open(C)).match(p+'?h='+F[p]);if(r)return r} return fetch(e.request)})());
});
