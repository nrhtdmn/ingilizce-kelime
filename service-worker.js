// YDS Kelime: uygulama olarak yüklenebilmesi ve internetsiz açılması için.
// Önce ağdan dener (güncel sürüm gelsin), ağ yoksa son kaydedilen kopyayı verir.
// Eski sürüm (en-v2) önbellekten çalışıyordu; bu sürüm onu siler.
const CACHE = 'en-v3';
const CORE = ['./', 'index.html', 'manifest.json', 'kelimeler.json', 'gramer.json', 'icons/icon-192.png', 'icons/icon-512.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).catch(() => {}));
  self.skipWaiting();
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))));
  self.clients.claim();
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  e.respondWith(
    fetch(req).then(res => {
      if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); }
      return res;
    }).catch(() => caches.match(req, { ignoreSearch: true }).then(r => r || caches.match('index.html')))
  );
});
