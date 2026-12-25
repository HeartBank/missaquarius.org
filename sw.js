// Minimal service worker for PWA installability + basic offline support.
// Caches the two pages and the icon/manifest at install time; serves from
// cache when available, falls back to network. Bump CACHE on content changes.

const CACHE = "missaquarius-org-v17";
const ASSETS = [
    "/",
    "/bodhisattva.html",
    "/site.js",
    "/scene.js?v=1",
    "/reading.css",
    "/look.css?v=4",
    "/fonts/newsreader-latin-600-normal.woff2",
    "/her-voice.js?v=2",
    "/her-ripple.js?v=1",
    "/km/",
    "/km/bodhisattva.html",
    "/sw-register.js",
    "/manifest.webmanifest",
    "/icon.svg",
    "/icon-maskable.svg",
    "/apple-touch-icon.png"
];

self.addEventListener("install", (event) => {
    event.waitUntil(
        // "reload": past the browser's own ten-minute copy, so a file whose name never changes (reading.css) is taken fresh
        caches.open(CACHE).then((cache) => cache.addAll(ASSETS.map((u) => new Request(u, { cache: "reload" }))))
    );
    // No skipWaiting() here: a new worker stays in "waiting" so sw-register.js
    // can prompt the user to refresh, then activates on SKIP_WAITING.
});

self.addEventListener("message", (event) => {
    if (event.data && event.data.type === "SKIP_WAITING") self.skipWaiting();
});

self.addEventListener("activate", (event) => {
    event.waitUntil(
        caches
            .keys()
            .then((keys) =>
                Promise.all(
                    keys
                        .filter((k) => k !== CACHE)
                        .map((k) => caches.delete(k))
                )
            )
            .then(() => self.clients.claim())
    );
});

self.addEventListener("fetch", (event) => {
    if (event.request.method !== "GET") return;
    // Cache-first for same-origin GETs; network fallback otherwise.
    const url = new URL(event.request.url);
    if (url.origin !== self.location.origin) return;
    // Her recording goes straight to the network: Safari asks for sound in pieces, which a cache cannot answer.
    if (url.pathname.endsWith(".m4a")) return;
    // Her public key is always read from the network: a kept copy could show a key that was since replaced.
    if (/^\/(km\/)?key\//.test(url.pathname)) return;
    event.respondWith(
        caches.match(event.request).then((cached) => {
            if (cached) return cached;
            return fetch(event.request).then((resp) => {
                // Cache successful navigations + assets we ship.
                if (resp.ok && (resp.type === "basic" || resp.type === "default")) {
                    const copy = resp.clone();
                    caches.open(CACHE).then((c) => c.put(event.request, copy));
                }
                return resp;
            });
        })
    );
});
