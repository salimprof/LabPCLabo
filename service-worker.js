const CACHE_NAME = "physicslab-circuit-v1";

self.addEventListener("install", (event) => {
  self.skipWaiting();
});

self.addEventListener("activate", (event) => {
  event.waitUntil(self.clients.claim());
});

self.addEventListener("message", (event) => {
  if (!event.data || event.data.type !== "SAVE_LAB") return;

  const pageUrl = new URL(event.data.url, self.location.href);

  // لا نقبل إلا صفحات تنتمي إلى المستودع نفسه.
  if (
    pageUrl.origin !== self.location.origin ||
    !pageUrl.pathname.startsWith("/LabPCLabo/")
  ) {
    event.ports[0]?.postMessage({
      ok: false,
      message: "Adresse du laboratoire invalide."
    });
    return;
  }

  pageUrl.hash = "";

  event.waitUntil(
    (async () => {
      try {
        const response = await fetch(pageUrl.href, {
          cache: "no-store"
        });

        if (!response.ok) {
          throw new Error("Impossible de télécharger le laboratoire.");
        }

        const cache = await caches.open(CACHE_NAME);
        await cache.put(pageUrl.href, response);

        event.ports[0]?.postMessage({
          ok: true,
          message: "Laboratoire prêt pour une utilisation hors connexion."
        });
      } catch (error) {
        event.ports[0]?.postMessage({
          ok: false,
          message: "Échec du téléchargement. Vérifie la connexion et réessaie."
        });
      }
    })()
  );
});

self.addEventListener("fetch", (event) => {
  if (event.request.method !== "GET") return;

  const url = new URL(event.request.url);

  if (
    url.origin !== self.location.origin ||
    !url.pathname.startsWith("/LabPCLabo/")
  ) return;

  event.respondWith(
    caches.match(event.request).then((cached) => {
      return cached || fetch(event.request);
    })
  );
});
