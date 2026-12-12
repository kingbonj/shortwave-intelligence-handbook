// The static builder fills in a revision and the assets belonging to this handbook.
const prefix = 'shortwave-handbook:' + self.registration.scope + ':';
const cacheName = prefix + '__REVISION__';
const assets = __ASSETS__;
const root = new URL(self.registration.scope);
const paths = new Set(assets.map(asset => new URL(asset, root).pathname));

self.addEventListener('install', event => {
  event.waitUntil(caches.open(cacheName).then(cache =>
    cache.addAll(assets.map(asset => new Request(new URL(asset, root), {cache: 'reload'})))
  ).then(() => self.skipWaiting()));
});
self.addEventListener('activate', event => {
  event.waitUntil((async () => {
    const names = await caches.keys();
    await Promise.all(names.filter(name => name.startsWith(prefix) && name !== cacheName)
      .map(name => caches.delete(name)));
    await self.clients.claim();
  })());
});
self.addEventListener('fetch', event => {
  if (event.request.method !== 'GET') return;
  const url = new URL(event.request.url);
  if (url.origin !== root.origin) return;
  const path = url.pathname === root.pathname ? root.pathname + 'index.html' : url.pathname;
  if (!paths.has(path)) return;
  event.respondWith((async () => {
    const cache = await caches.open(cacheName);
    // Revalidate the published manual online. The complete precached edition
    // remains available offline, including when a viewer requests a byte range.
    if (path === new URL('shortwave-handbook.pdf', root).pathname) {
      try {
        const response = await fetch(event.request, {cache:'no-cache'});
        if (response.status === 200) {
          event.waitUntil(cache.put(new URL(path, root), response.clone()).catch(() => {}));
        }
        if (response.ok) return response;
      } catch { /* Fall through to the offline copy. */ }
    }
    return await cache.match(new URL(path, root)) || fetch(event.request);
  })());
});
