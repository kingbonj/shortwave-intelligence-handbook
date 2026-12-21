// The static builder fills in a revision and the assets belonging to this handbook.
const prefix = 'shortwave-handbook:' + self.registration.scope + ':';
const cacheName = prefix + '1aa0c7e30f80e046';
const assets = ["00-first.html", "01-hardware.html", "02-linux.html", "03-operation.html", "04-reception.html", "05-signals.html", "06-logging.html", "07-troubleshooting.html", "08-reference.html", "09-lab.html", "10-workbook.html", "11-portable.html", "12-paths.html", "13-passband.html", "14-recordings.html", "15-time.html", "16-reports.html", "17-debian.html", "18-cases.html", "19-waveform.html", "20-archives.html", "21-timetable.html", "22-software.html", "23-audiodesk.html", "24-iqdesk.html", "25-sid.html", "26-frequency.html", "assets/00-first.svg", "assets/01-hardware.svg", "assets/02-linux.svg", "assets/03-operation.svg", "assets/04-reception.svg", "assets/05-signals.svg", "assets/06-logging.svg", "assets/07-troubleshooting.svg", "assets/08-reference.svg", "assets/09-lab.svg", "assets/10-workbook.svg", "assets/11-portable.svg", "assets/12-paths.svg", "assets/13-passband.svg", "assets/14-recordings.svg", "assets/15-time.svg", "assets/16-reports.svg", "assets/17-debian.svg", "assets/18-cases.svg", "assets/19-waveform.svg", "assets/20-archives.svg", "assets/alder-beacon-audio.wav", "assets/alder-beacon-iq.wav", "assets/am-envelope.svg", "assets/book-index.js", "assets/broadcast-planner.js", "assets/channel-iq-route.svg", "assets/connector-key.svg", "assets/decoder-audio-route.svg", "assets/first-am-dial.svg", "assets/fonts/faces.css", "assets/fonts/googlesans-italic.woff2", "assets/fonts/googlesans-normal.woff2", "assets/fonts/googlesans-OFL.txt", "assets/fonts/inter-italic.woff2", "assets/fonts/inter-normal.woff2", "assets/fonts/inter-OFL.txt", "assets/fonts/montserrat-italic.woff2", "assets/fonts/montserrat-normal.woff2", "assets/fonts/montserrat-OFL.txt", "assets/fonts/opensans-italic.woff2", "assets/fonts/opensans-normal.woff2", "assets/fonts/opensans-OFL.txt", "assets/fonts/roboto-italic.woff2", "assets/fonts/roboto-normal.woff2", "assets/fonts/roboto-OFL.txt", "assets/hardware-signal-path.svg", "assets/iq-plane.svg", "assets/listen-comb.wav", "assets/listen-fade.wav", "assets/listen-neighbour.wav", "assets/listen-reference.wav", "assets/listen-tuning.wav", "assets/listening-strips.svg", "assets/logbook.js", "assets/loop-maskable-192.png", "assets/loop-maskable-512.png", "assets/loop-round-192.png", "assets/loop-round-512.png", "assets/mirror-offset.svg", "assets/monitoring/broadcasts.csv", "assets/monitoring/broadcasts.json", "assets/monitoring/calendar.csv", "assets/monitoring/changes.csv", "assets/monitoring/edition.json", "assets/monitoring/frequencies.csv", "assets/monitoring/programmes.csv", "assets/monitoring/stations.csv", "assets/noise-control-path.svg", "assets/operator-log.csv", "assets/palettes.js", "assets/pdf/field.json", "assets/pdf/fonts/DejaVu-LICENSE.txt", "assets/pdf/fonts/DejaVuSansMono.ttf", "assets/pdf/fonts/DejaVuSerif-Bold.ttf", "assets/pdf/fonts/DejaVuSerif-BoldItalic.ttf", "assets/pdf/fonts/DejaVuSerif-Italic.ttf", "assets/pdf/fonts/DejaVuSerif.ttf", "assets/pdf/fonts/googlesans-italic-400.ttf", "assets/pdf/fonts/googlesans-italic-700.ttf", "assets/pdf/fonts/googlesans-normal-400.ttf", "assets/pdf/fonts/googlesans-normal-700.ttf", "assets/pdf/fonts/inter-italic-400.ttf", "assets/pdf/fonts/inter-italic-700.ttf", "assets/pdf/fonts/inter-normal-400.ttf", "assets/pdf/fonts/inter-normal-700.ttf", "assets/pdf/fonts/montserrat-italic-400.ttf", "assets/pdf/fonts/montserrat-italic-700.ttf", "assets/pdf/fonts/montserrat-normal-400.ttf", "assets/pdf/fonts/montserrat-normal-700.ttf", "assets/pdf/fonts/opensans-italic-400.ttf", "assets/pdf/fonts/opensans-italic-700.ttf", "assets/pdf/fonts/opensans-normal-400.ttf", "assets/pdf/fonts/opensans-normal-700.ttf", "assets/pdf/fonts/roboto-italic-400.ttf", "assets/pdf/fonts/roboto-italic-700.ttf", "assets/pdf/fonts/roboto-normal-400.ttf", "assets/pdf/fonts/roboto-normal-700.ttf", "assets/pdf/manual.json", "assets/pdf/pdf-lib-LICENSE.md", "assets/pdf/pdf-lib.min.js", "assets/pdf/pdfmake-LICENSE.txt", "assets/pdf/pdfmake.min.js", "assets/pdf/supplement.json", "assets/pdf-options.js", "assets/pdf-worker.js", "assets/practice.js", "assets/radio-192.png", "assets/radio-512.png", "assets/reader.js", "assets/register.js", "assets/sdrconnect-map.svg", "assets/search.js", "assets/station-badge.svg", "assets/station-mark.svg", "assets/station-maskable-192.png", "assets/station-maskable-512.png", "assets/station-print.png", "assets/station-round-192.png", "assets/station-round-512.png", "assets/style.css", "assets/test-rtty-audio.wav", "assets/theme.js", "assets/two-carrier-spectrum.svg", "assets/two-carriers-iq.wav", "assets/two-tone-spectrum.png", "desk-card.html", "desk-index.html", "index.html", "manifest.webmanifest", "operator-log.html", "pdf.html", "practice.html", "search.html", "shortwave-field-manual.pdf", "shortwave-frequency-supplement.pdf", "shortwave-handbook.pdf"];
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
    if (path.endsWith('.pdf')) {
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
