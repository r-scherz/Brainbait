// Hält die App und alles bereits Gesehene am Handy vor, damit sie auch ohne Netz läuft.
const APP = "app-2", MEDIEN = "medien-1";
const GRUND = ["./", "app.css", "app.js", "daten/beitraege.json", "fonts/schibsted.woff2", "manifest.webmanifest", "icon.svg", "icon-180.png"];

self.addEventListener("install", e => {
  self.skipWaiting();
  e.waitUntil(caches.open(APP).then(c => c.addAll(GRUND.map(u => new Request(u, { cache: "reload" })))));
});

self.addEventListener("activate", e => e.waitUntil((async () => {
  for (const name of await caches.keys()) if (name !== APP && name !== MEDIEN) await caches.delete(name);
  await self.clients.claim();
})()));

self.addEventListener("fetch", e => {
  const { request } = e, url = new URL(request.url);
  if (request.method !== "GET") return;
  if (url.pathname.endsWith(".m4a") && url.origin === location.origin) e.respondWith(ton(request, url));
  else if (url.hostname === "upload.wikimedia.org") e.respondWith(ausSpeicher(request));
  else if (url.origin === location.origin) e.respondWith(frisch(request));
});

async function ausSpeicher(request) {
  const c = await caches.open(MEDIEN);
  const da = await c.match(request.url);
  if (da) return da;
  const neu = await fetch(request);
  if (neu.status === 200) c.put(request.url, neu.clone()).catch(() => {});
  return neu;
}

// Das iPhone holt Ton in Stücken. Gespeichert wird die ganze Datei, geliefert das verlangte Stück.
async function ton(request, url) {
  const ganz = await ausSpeicher(new Request(url.href));
  const m = /bytes=(\d+)-(\d*)/.exec(request.headers.get("range") || "");
  if (!m || ganz.status !== 200) return ganz;
  const daten = await ganz.arrayBuffer();
  const von = +m[1], bis = Math.min(m[2] ? +m[2] : Infinity, daten.byteLength - 1);
  if (von > bis) return new Response(null, { status: 416, headers: { "Content-Range": `bytes */${daten.byteLength}` } });
  return new Response(daten.slice(von, bis + 1), {
    status: 206,
    headers: {
      "Content-Type": "audio/mp4",
      "Accept-Ranges": "bytes",
      "Content-Length": bis - von + 1,
      "Content-Range": `bytes ${von}-${bis}/${daten.byteLength}`,
    },
  });
}

// Eigene Dateien immer frisch, ohne Netz oder bei zu langsamem Netz aus dem Speicher.
async function frisch(request) {
  const c = await caches.open(APP);
  const schluessel = request.mode === "navigate" ? "./" : request.url;
  const holen = fetch(request, { cache: "no-cache" }).then(r => {
    if (r.ok) c.put(schluessel, r.clone()).catch(() => {});
    return r;
  });
  holen.catch(() => {});
  const da = await c.match(schluessel);
  if (!da) return holen;
  return Promise.race([holen.catch(() => da), new Promise(r => setTimeout(r, 2500, da))]);
}
