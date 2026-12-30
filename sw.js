/* Network-first caching keeps deployed content fresh and allows offline study. */
const CACHE = "part107-v7";
const ASSETS = [
  "./", "./index.html", "./styles.css", "./pt.css", "./seo.css", "./config.js", "./questions.js", "./reference.js", "./core.js", "./license.js", "./unlock.html", "./unlock.js", "./app.js", "./favicon.svg", "./manifest.webmanifest", "./quiz.js", "./metar-decoder.js", "./density-altitude.js", "./404.html", "./part-107-practice-test.html", "./part-107-study-guide.html", "./part-107-airspace.html", "./part-107-airspace-practice-questions.html", "./how-to-read-a-sectional-chart.html", "./sectional-chart-latitude-longitude.html", "./metar-taf-decoder-guide.html", "./metar-taf-practice-questions.html", "./metar-decoder.html", "./part-107-weather-minimums.html", "./part-107-density-altitude.html", "./density-altitude-calculator.html", "./part-107-load-factor.html", "./part-107-night-operations.html", "./remote-id-rules.html", "./part-107-recurrent-training.html", "./part-107-printable-study-sheet.html", "./sources.html"
];
self.addEventListener("install", event => {
  event.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", event => {
  event.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", event => {
  const req = event.request;
  const url = new URL(req.url);
  if (req.method !== "GET" || url.origin !== self.location.origin) return;
  event.respondWith(
    fetch(req).then(res => {
      if (res.ok && !url.searchParams.has("session_id")) {
        const copy = res.clone();
        caches.open(CACHE).then(c => c.put(req, copy));
      }
      return res;
    }).catch(() => caches.match(req, { ignoreSearch: req.mode === "navigate" }).then(hit => hit || (req.mode === "navigate" ? caches.match("./index.html") : Response.error())))
  );
});
