// Offline support. Online: load from the network so updates arrive, and keep a copy.
// If the network fails, or the site returns an error (for example 404 if the site is down),
// serve the last good cached copy instead.
const CACHE = 'nakshatra-tara-v1';
const FILES = ['./', './index.html', './manifest.webmanifest', './icon-192.png', './icon-512.png', './apple-touch-icon.png'];
self.addEventListener('install', (e) => { e.waitUntil(caches.open(CACHE).then((c) => c.addAll(FILES))); self.skipWaiting(); });
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== CACHE).map((k) => caches.delete(k)))));
  self.clients.claim();
});
const cached = (req) => caches.match(req, { ignoreSearch: true })
  .then((m) => m || (req.mode === 'navigate' ? caches.match('./index.html') : undefined));
self.addEventListener('fetch', (e) => {
  if (e.request.method !== 'GET') return;
  e.respondWith(
    fetch(e.request).then((r) => {
      if (r.ok) {
        const copy = r.clone();
        caches.open(CACHE).then((c) => c.put(e.request, copy));
        return r;
      }
      return cached(e.request).then((m) => m || r); // site error: keep the last good copy
    }).catch(() => cached(e.request).then((m) => m || Response.error()))
  );
});
