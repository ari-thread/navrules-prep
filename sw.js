/* Network-first caching keeps deployed content fresh and allows offline study. */
const CACHE = "navrules-v2";
const ASSETS = [
  "./", "./index.html", "./styles.css", "./pt.css", "./config.js", "./questions.js", "./reference.js",
  "./core.js", "./license.js", "./unlock.html", "./unlock.js", "./app.js", "./favicon.svg", "./manifest.webmanifest",
  "./rules-of-the-road-practice-test.html", "./oupv-six-pack-exam-guide.html", "./inland-vs-international-rules.html",
  "./navigation-lights-and-day-shapes.html", "./sound-and-fog-signals.html", "./sources.html"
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
