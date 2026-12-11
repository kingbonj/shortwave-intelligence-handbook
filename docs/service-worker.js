// The static builder fills in a revision and the assets belonging to this handbook.
const prefix = 'shortwave-handbook:' + self.registration.scope + ':';
const cacheName = prefix + '3f49f52f0014c808';
const assets = ["00-first.html", "01-hardware.html", "02-linux.html", "03-operation.html", "04-reception.html", "05-signals.html", "06-logging.html", "07-troubleshooting.html", "08-reference.html", "09-lab.html", "10-workbook.html", "11-portable.html", "12-paths.html", "13-passband.html", "14-recordings.html", "15-time.html", "16-reports.html", "17-debian.html", "18-cases.html", "19-waveform.html", "20-archives.html", "assets/loop-maskable-192.png", "assets/loop-maskable-512.png", "assets/loop-round-192.png", "assets/loop-round-512.png", "assets/radio-192.png", "assets/radio-512.png", "assets/reader.js", "assets/search.js", "assets/style.css", "assets/two-tone-spectrum.png", "index.html", "manifest.webmanifest", "search.html"];
const root = new URL(self.registration.scope);
const paths = new Set(assets.map(asset => new URL(asset, root).pathname));

self.addEventListener('install', event => {
  event.waitUntil(caches.open(cacheName).then(cache =>
    cache.addAll(assets.map(asset => new Request(new URL(asset, root), {cache: 'reload'})))
  ));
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
    return await cache.match(new URL(path, root)) || fetch(event.request);
  })());
});
