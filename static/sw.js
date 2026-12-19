// I&M Informática — service worker seguro
// Regra: NUNCA cachear Pix, pedidos, login, dados do aluno ou APIs.
// Só cacheia a casca do app (página do app, offline, ícones, manifesto).
const CACHE='im-app-v1';
const SHELL=['/im-informatica/app/','/im-informatica/offline.html','/im-informatica/manifest.webmanifest','/im-informatica/icons/icon.svg','/im-informatica/icons/icon.svg'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(SHELL)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const url=new URL(e.request.url);
  // Só GET do próprio domínio; resto (Pix, Mercado Pago, WhatsApp, e-mail, APIs) vai direto à rede
  if(e.request.method!=='GET'||url.origin!==location.origin) return;
  const sensivel=/pix|pedido|login|conta|certificado|api/i.test(url.pathname+url.search);
  if(sensivel) return; // rede sempre, sem cache
  if(e.request.mode==='navigate'){
    e.respondWith(fetch(e.request).catch(()=>caches.match('/im-informatica/offline.html')));
    return;
  }
  if(SHELL.includes(url.pathname)){
    e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request)));
  }
  // demais arquivos: rede (site/cursos sempre atualizados)
});
