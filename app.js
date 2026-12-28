const $ = (s, wo = document) => wo.querySelector(s);
const $$ = (s, wo = document) => [...wo.querySelectorAll(s)];
const sicher = s => String(s).replace(/[&<>"]/g, z => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[z]);
const zeichen = (name, klasse = "") => `<svg class="${klasse}"><use href="#i-${name}"/></svg>`;
const TAG = 864e5;

/* ---------- Was sich die App merkt (nur auf diesem Handy) ---------- */
const LEER = { herz: [], merken: [], gesehen: {}, antworten: {}, gemeldet: [], weniger: {}, themenAus: [], muede: false };
let merk = { ...LEER };
try { merk = { ...LEER, ...JSON.parse(localStorage.brainbait || "{}") }; } catch {}
const sichern = () => { try { localStorage.brainbait = JSON.stringify(merk); } catch {} };
const umschalten = (liste, id) => {
  const i = merk[liste].indexOf(id);
  i < 0 ? merk[liste].unshift(id) : merk[liste].splice(i, 1);
  sichern();
  return i < 0;
};

const daten = await fetch("daten/beitraege.json").then(r => r.json());
const themen = Object.fromEntries(daten.themen.map(t => [t.id, t]));
const beitraege = Object.fromEntries(daten.beitraege.map(b => [b.id, b]));

/* ---------- Bilder ---------- */
// Jedes Foto gibt es in mehreren Größen. Klappt eine nicht, kommt die nächste dran.
const bild = (key, groessen, was = "") => {
  const b = daten.bilder[key], [erste, ...ersatz] = [...new Set(groessen.map(g => b[g]))];
  return `<img src="${sicher(erste)}" data-ersatz="${sicher(ersatz.join(" "))}" alt="${sicher(was)}" crossorigin="anonymous" loading="${was ? "eager" : "lazy"}" decoding="async" draggable="false" style="object-position:${b.mitte || "50% 50%"}">`;
};
const foto = key => bild(key, ["mittel", "gross", "kachel", "klein"], daten.bilder[key].was);
const mini = key => bild(key, ["klein", "kachel"]);
const mini2 = key => bild(key, ["kachel", "mittel", "klein"]);
const naechsteGroesse = img => {
  const wege = img.dataset.ersatz ? img.dataset.ersatz.split(" ") : [];
  const jetzt = img.getAttribute("src");
  img.dataset.ersatz = [...wege.slice(1), jetzt].join(" ");
  img.src = wege[0] || jetzt;
};
document.addEventListener("error", e => {
  const img = e.target;
  if (img.tagName !== "IMG") return;
  img.style.visibility = "hidden";
  const mal = +(img.dataset.mal || 0);
  img.dataset.mal = mal + 1;
  // Zu viele Versuche auf einmal würden Wikimedia zum Sperren bringen, darum immer längere Pausen.
  if (mal < 6) setTimeout(naechsteGroesse, [300, 3000, 8000, 15000, 30000, 60000][mal], img);
}, true);
document.addEventListener("load", e => { if (e.target.tagName === "IMG") { e.target.style.visibility = ""; e.target.dataset.mal = 0; } }, true);
window.addEventListener("online", () => $$("img").forEach(b => { if (b.style.visibility === "hidden") { b.dataset.mal = 0; naechsteGroesse(b); } }));

/* ---------- Auswahl und Reihenfolge ---------- */
const passt = b => !merk.themenAus.includes(b.thema) && !gemeldet(b);
const gemeldet = b => merk.gemeldet.some(g => g.id === b.id);
const ABSTAND = [2, 7, 30];
// Beantwortete Fragen kommen nach 2, 7 und 30 Tagen wieder.
const faellig = b => {
  const a = merk.antworten[b.id];
  return !!a && a.mal <= ABSTAND.length && Date.now() - a.am >= ABSTAND[a.mal - 1] * TAG;
};
function reihenfolge(liste) {
  const mag = {};
  for (const id of merk.herz) { const t = beitraege[id]?.thema; if (t) mag[t] = (mag[t] || 0) + 1; }
  for (const [t, n] of Object.entries(merk.weniger)) mag[t] = (mag[t] || 0) - 2 * n;
  const wert = (b, i) => i - 1.5 * Math.max(-6, Math.min(4, mag[b.thema] || 0)) + (faellig(b) ? -1000 : merk.gesehen[b.id] ? 1000 : 0);
  const nach = liste.map((b, i) => [wert(b, i), b]).sort((a, b) => a[0] - b[0]).map(x => x[1]);
  // Jeder fünfte Beitrag ist eine Überraschung von weiter hinten.
  const neu = nach.filter(b => !merk.gesehen[b.id]);
  if (merk.herz.length && neu.length > 6) for (let i = 4; i < neu.length - 1; i += 5) neu.splice(i, 0, neu.pop());
  return [...nach.filter(faellig), ...neu.filter(b => !faellig(b)), ...nach.filter(b => merk.gesehen[b.id] && !faellig(b))];
}

/* ---------- Startseite: ein Beitrag pro Bildschirm, ohne Ende ---------- */
const gedrueckt = (liste, id) => `aria-pressed="${merk[liste].includes(id)}"`;
const link = (url, text) => `<a href="${sicher(url)}" target="_blank" rel="noopener">${sicher(text)}</a>`;

function karteHtml(b) {
  const antwort = b.antworten && !faellig(b) && merk.antworten[b.id];
  return `<article class="karte${b.antworten ? " mitfrage" : ""}" data-id="${b.id}">
    <div class="kbild" data-tat="bild">${foto(b.bild)}</div>
    <div class="ktext">
      <div class="kkopf"><button data-tat="thema">${sicher(themen[b.thema].name)}</button></div>
      <h2>${sicher(b.titel)}</h2>
      ${b.antworten ? `<div class="frage">${frageHtml(b, antwort)}</div>` : `<p>${sicher(b.text)}</p>`}
      <div class="kfuss">${link(b.mehr.url, "Weiter auf " + b.mehr.name)}
        <button data-tat="herz" aria-label="Gefällt mir" ${gedrueckt("herz", b.id)}>${zeichen("herz")}</button>
        <button data-tat="merken" aria-label="Speichern" ${gedrueckt("merken", b.id)}>${zeichen("merken")}</button>
        <button data-tat="senden" aria-label="Teilen">${zeichen("senden")}</button>
        <button data-tat="menue" aria-label="Mehr">${zeichen("mehr")}</button>
      </div>
    </div>
  </article>`;
}
function frageHtml(b, antwort) {
  return `<ul class="antworten">${b.antworten.map((a, i) => {
    if (!antwort) return `<li><button data-tat="antwort" data-nr="${i}">${sicher(a)}</button></li>`;
    if (i !== b.richtig && i !== antwort.nr) return "";
    const art = i === b.richtig ? "richtig" : "falsch";
    return `<li><button disabled class="${art}">${sicher(a)}${zeichen(art === "richtig" ? "haken" : "kreuz")}</button></li>`;
  }).join("")}</ul>${antwort ? `<p>${sicher(b.text)}</p>` : ""}`;
}

const mischen = liste => liste.map(b => [Math.random(), b]).sort((a, b) => a[0] - b[0]).map(x => x[1]);
// Nie zweimal dasselbe Thema und nie zwei Fragen hintereinander, solange noch etwas anderes da ist.
function abwechseln(liste) {
  const rest = [...liste], neu = [];
  while (rest.length) {
    const vor = neu.at(-1), anders = b => b.thema !== vor?.thema;
    let i = rest.findIndex(b => anders(b) && !(b.antworten && vor?.antworten));
    if (i < 0) i = rest.findIndex(anders);
    neu.push(...rest.splice(Math.max(0, i), 1));
  }
  return neu;
}
let nurThema = "", vorrat = [], runde = 0;
const feedListe = () => daten.beitraege.filter(b => !gemeldet(b) && !(merk.muede && b.antworten) && (nurThema ? b.thema === nurThema : passt(b)));

function feedBauen(zuerst) {
  const alle = feedListe();
  // Erst Neues, dann schon Gesehenes.
  const liste = reihenfolge(mischen(alle));
  const alt = liste.filter(b => merk.gesehen[b.id] && !faellig(b));
  vorrat = [...abwechseln(liste.filter(b => !alt.includes(b))), ...abwechseln(alt)];
  // Nicht mit einer Frage anfangen.
  if (vorrat[0]?.antworten) vorrat.splice(3, 0, vorrat.shift());
  if (zuerst) vorrat = [beitraege[zuerst], ...vorrat.filter(b => b.id !== zuerst)];
  runde = 1;
  feedWaechter.disconnect();
  $("#feed").innerHTML = alle.length ? "" : `<p class="leer">Hier ist gerade nichts. Unter Entdecken kannst du Themen wieder einschalten.</p>`;
  $("#feed").scrollTop = 0;
  nachlegen();
  $("#wahl").innerHTML = [{ id: "", name: "Alle" }, ...daten.themen].map(t => `<button data-tat="wahl" data-thema="${t.id}" aria-pressed="${t.id === nurThema}">${sicher(t.name)}</button>`).join("");
}
function nachlegen() {
  let neueRunde = false;
  if (!vorrat.length) {
    const alle = feedListe(), letzter = $("#feed").lastElementChild?.dataset.id;
    if (alle.length < 2) return;
    vorrat = abwechseln(mischen(alle));
    if (vorrat[0].id === letzter) vorrat.push(vorrat.shift());
    runde++;
    neueRunde = runde === 2;
  }
  const vorher = $("#feed").children.length;
  $("#feed").insertAdjacentHTML("beforeend", vorrat.splice(0, 5).map(karteHtml).join(""));
  const neu = [...$("#feed").children].slice(vorher).filter(e => e.matches(".karte"));
  if (neueRunde && neu[0]) neu[0].dataset.vonVorne = 1;
  neu.forEach(e => feedWaechter.observe(e));
}
const feedWaechter = new IntersectionObserver(eintraege => {
  for (const { target: el, isIntersecting } of eintraege) {
    clearTimeout(el.uhr);
    if (!isIntersecting) continue;
    const id = el.dataset.id, img = $(".kbild img", el);
    // Beim Zurückwischen ein aufgegebenes Foto noch einmal versuchen.
    if (img.style.visibility === "hidden" && +img.dataset.mal > 6) { img.dataset.mal = 1; naechsteGroesse(img); }
    el.uhr = setTimeout(() => { merk.gesehen[id] ||= Date.now(); sichern(); }, 1500);
    if (el.dataset.vonVorne) { delete el.dataset.vonVorne; sagen("Du hast hier alles gesehen. Es geht von vorne los."); }
    if (!el.nextElementSibling?.nextElementSibling?.nextElementSibling) nachlegen();
  }
}, { root: $("#feed"), threshold: .6 });
function themaWaehlen(id) {
  nurThema = id;
  feedBauen();
  $("#wahl [aria-pressed=true]").scrollIntoView({ inline: "center", block: "nearest" });
}

/* ---------- Entdecken ---------- */
const kachel = b => `<button data-tat="oeffnen" data-id="${b.id}" aria-label="${sicher(b.titel)}">${mini2(b.bild)}</button>`;
const gitter = liste => `<div class="gitter">${liste.map(kachel).join("")}</div>`;

function entdeckenBauen() {
  $("#entdecken").innerHTML = `<h1 class="titel">Entdecken</h1>
    <label class="suche">${zeichen("entdecken")}<input type="search" placeholder="Suchen" autocomplete="off" autocorrect="off" enterkeyhint="search" aria-label="Suchen"></label>
    <div id="fund" hidden></div>
    <div id="themen"><h2 class="abschnitt">Themen</h2>${daten.themen.map(t => `<div class="thema"><button class="hin" data-tat="thema" data-thema="${t.id}">${mini(t.bild)}${sicher(t.name)}</button>${schalter("thema:" + t.id, !merk.themenAus.includes(t.id), t.name)}</div>`).join("")}<div class="rand"></div></div>`;
  $("#entdecken input").oninput = e => {
    const worte = e.target.value.toLowerCase().split(/\s+/).filter(Boolean);
    $("#themen").hidden = worte.length > 0;
    $("#fund").hidden = !worte.length;
    const treffer = daten.beitraege.filter(b => {
      const alles = [b.titel, b.text, themen[b.thema].name, ...(b.zeilen || []).map(z => z[1])].join(" ").toLowerCase();
      return worte.every(w => alles.includes(w));
    });
    $("#fund").innerHTML = treffer.length ? `<div style="height:14px"></div>${gitter(treffer)}` : `<p class="nichts" style="padding-top:20px">Dazu gibt es noch nichts.</p>`;
  };
}
const schalter = (was, an, name) => `<button class="schalter" role="switch" data-schalter="${was}" aria-checked="${an}" aria-label="${sicher(name)}"></button>`;

/* ---------- Profil ---------- */
function profilBauen() {
  const liste = merk.merken.map(id => beitraege[id]).filter(Boolean);
  $("#profil").innerHTML = `<h1 class="titel">Profil</h1>
    <h2 class="abschnitt" style="padding-top:8px">Gespeichert</h2>
    ${liste.length ? gitter(liste) : `<p class="nichts">Tippe bei einem Beitrag auf das Lesezeichen, dann findest du ihn hier wieder.</p>`}
    <h2 class="abschnitt">Einstellungen</h2>
    <div class="zeile"><span>Müde<small>Keine Fragen auf der Startseite</small></span>${schalter("muede", merk.muede, "Müde")}</div>
    ${merk.gemeldet.length ? `<button class="zeile" data-tat="gemeldet"><span>Gemeldete Beiträge<small>${merk.gemeldet.length} ausgeblendet</small></span></button>` : ""}
    <button class="zeile" data-tat="nachweise"><span>Bildnachweise</span></button>
    <button class="zeile" data-tat="vergessen"><span>Alles zurücksetzen<small>Likes, Gespeichertes und Antworten löschen</small></span></button>
    <div class="rand"></div>`;
}

/* ---------- Einzelansicht ---------- */
function einzelnZeigen(titel, inhalt) {
  $("#einzeln").innerHTML = `<h1 class="titel klein"><button data-tat="zurueck" aria-label="Zurück">${zeichen("zurueck")}</button>${sicher(titel)}</h1>${inhalt}`;
  $("#einzeln").hidden = false;
  $("#einzeln").scrollTop = 0;
  leisteFaerben();
}
function einzelnZu() {
  if ($("#einzeln").hidden) return;
  $("#einzeln").hidden = true;
  leisteFaerben();
}
const themaZeigen = id => einzelnZeigen(themen[id].name, gitter(daten.beitraege.filter(b => b.thema === id)));
function imFeedZeigen(id) {
  nurThema = "";
  wechseln("start");
  feedBauen(id);
}

/* ---------- Blatt von unten ---------- */
const blatt = $("#blatt");
function blattZeigen(html) { blatt.innerHTML = html; if (!blatt.open) blatt.showModal(); blatt.scrollTop = 0; }
blatt.addEventListener("click", e => { if (e.target === blatt) blatt.close(); });
let blattStart = null;
blatt.addEventListener("touchstart", e => { blattStart = blatt.scrollTop <= 0 ? e.touches[0].clientY : null; }, { passive: true });
blatt.addEventListener("touchend", e => { if (blattStart !== null && e.changedTouches[0].clientY - blattStart > 70) blatt.close(); });

const nachweis = key => {
  const b = daten.bilder[key];
  return `<p>${link(b.seite, b.was)}<br><small>${sicher(b.urheber)}, ${b.lizenzUrl ? link(b.lizenzUrl, b.lizenz) : sicher(b.lizenz)}, Wikimedia Commons, Ausschnitt</small></p>`;
};
function quelleZeigen(b) {
  blattZeigen(`<h3>Quelle</h3><p>${link(b.quelle.url, b.quelle.name)}</p><h4>Bild</h4>${nachweis(b.bild)}`);
}
function menueZeigen(b) {
  blattZeigen(`<div data-id="${b.id}">
    <button class="zeile" data-tat="quelle">Quelle</button>
    <button class="zeile" data-tat="weniger">Weniger zu ${sicher(themen[b.thema].name)}</button>
    <button class="zeile" data-tat="falsch" style="color:var(--rot)">Stimmt nicht</button>
    <button class="zeile" data-tat="zu">Abbrechen</button></div>`);
}

/* ---------- Kurzer Hinweis unten ---------- */
let hinweisUhr;
const hinweis = $("#hinweis");
function sagen(text, dauer = 2600) {
  hinweis.textContent = text;
  hinweis.hidden = false;
  clearTimeout(hinweisUhr);
  if (dauer) hinweisUhr = setTimeout(() => { hinweis.hidden = true; }, dauer);
}
hinweis.addEventListener("click", () => { hinweis.hidden = true; });
hinweis.addEventListener("touchmove", () => { hinweis.hidden = true; }, { passive: true });

/* ---------- Tippen ---------- */
async function teilen(b) {
  const url = `${location.origin}${location.pathname}#${b.id}`;
  try {
    if (navigator.share) await navigator.share({ title: "Brainbait", text: b.titel, url });
    else { await navigator.clipboard.writeText(url); sagen("Link kopiert"); }
  } catch {}
}
const knopfStand = (tat, id, an) => $$(`[data-id="${id}"] [data-tat="${tat}"]`).forEach(k => k.setAttribute("aria-pressed", an));
function liken(id, wo) {
  if (!merk.herz.includes(id)) knopfStand("herz", id, umschalten("herz", id));
  wo.insertAdjacentHTML("beforeend", zeichen("herz", "plopp"));
  const herz = wo.lastElementChild;
  herz.addEventListener("animationend", () => herz.remove());
}

const taten = {
  herz: b => knopfStand("herz", b.id, umschalten("herz", b.id)),
  merken: b => knopfStand("merken", b.id, umschalten("merken", b.id)),
  senden: teilen,
  menue: menueZeigen,
  quelle: quelleZeigen,
  wahl: (b, el) => themaWaehlen(el.dataset.thema),
  thema: (b, el) => el.closest(".karte") ? themaWaehlen(b.thema) : themaZeigen(el.dataset.thema || b.thema),
  oeffnen: b => imFeedZeigen(b.id),
  zurueck: einzelnZu,
  zu: () => blatt.close(),
  antwort(b, el) {
    const alt = merk.antworten[b.id];
    merk.antworten[b.id] = { nr: +el.dataset.nr, am: Date.now(), mal: (alt?.mal || 0) + 1 };
    sichern();
    el.closest(".frage").innerHTML = frageHtml(b, merk.antworten[b.id]);
  },
  weniger(b) {
    merk.weniger[b.thema] = (merk.weniger[b.thema] || 0) + 1;
    sichern(); blatt.close();
    sagen(`Beim nächsten Öffnen kommt ${themen[b.thema].name} weiter hinten.`);
  },
  falsch(b) {
    merk.gemeldet.push({ id: b.id, am: Date.now() });
    sichern(); blatt.close();
    $$(`#feed [data-id="${b.id}"]`).forEach(e => e.remove());
    vorrat = vorrat.filter(v => v.id !== b.id);
    einzelnZu();
    sagen("Ausgeblendet. Im Profil findest du die Liste.");
  },
  gemeldet() {
    blattZeigen(`<h3>Gemeldete Beiträge</h3>${merk.gemeldet.map(g => beitraege[g.id]).filter(Boolean).map(b => `<p>${sicher(b.titel)}</p>`).join("")}
      <button class="zeile" data-tat="gemeldetSenden">Liste teilen</button><button class="zeile" data-tat="gemeldetLeeren">Wieder anzeigen</button>`);
  },
  async gemeldetSenden() {
    const text = "Stimmt nicht:\n" + merk.gemeldet.map(g => `${g.id}: ${beitraege[g.id]?.titel}`).join("\n");
    try { navigator.share ? await navigator.share({ text }) : (await navigator.clipboard.writeText(text), sagen("Liste kopiert")); } catch {}
  },
  gemeldetLeeren() { merk.gemeldet = []; sichern(); blatt.close(); feedBauen(); profilBauen(); },
  nachweise: () => blattZeigen(`<h3>Bildnachweise</h3>${Object.keys(daten.bilder).map(nachweis).join("")}<h4>Schrift</h4><p>Schibsted Grotesk</p>`),
  vergessen: () => blattZeigen(`<h3>Alles zurücksetzen?</h3><p>Likes, Gespeichertes und Antworten sind dann weg.</p><button class="zeile" data-tat="wirklich" style="color:var(--rot)">Zurücksetzen</button><button class="zeile" data-tat="zu">Abbrechen</button>`),
  wirklich() { localStorage.removeItem("brainbait"); location.reload(); },
};

let letzterTipp = 0;
document.addEventListener("click", e => {
  const s = e.target.closest("[data-schalter]");
  if (s) return schalterTippen(s);
  const el = e.target.closest("[data-tat]");
  if (!el) return;
  const b = beitraege[el.closest("[data-id]")?.dataset.id];
  if (el.dataset.tat !== "bild") return taten[el.dataset.tat](b, el, e);
  // Zweimal auf das Foto tippen gibt ein Herz.
  const doppelt = Date.now() - letzterTipp < 280;
  letzterTipp = doppelt ? 0 : Date.now();
  if (doppelt) liken(b.id, el);
});

function schalterTippen(s) {
  const an = s.getAttribute("aria-checked") !== "true";
  s.setAttribute("aria-checked", an);
  const [was, id] = s.dataset.schalter.split(":");
  if (was === "thema") { merk.themenAus = merk.themenAus.filter(t => t !== id); if (!an) merk.themenAus.push(id); feedBauen(); }
  if (was === "muede") muedeSetzen(an);
  sichern();
}
function muedeSetzen(an) {
  merk.muede = an;
  sichern();
  $("#muede").setAttribute("aria-pressed", an);
  feedBauen();
}
$("#muede").onclick = () => { muedeSetzen(!merk.muede); sagen(merk.muede ? "Müde: keine Fragen" : "Wieder alles gemischt"); };

/* ---------- Bereiche wechseln ---------- */
function leisteFaerben() {
  const dunkel = !$("#start").hidden && $("#einzeln").hidden;
  $("meta[name=theme-color]").content = dunkel ? "#000000" : "#ffffff";
}
function wechseln(ziel) {
  const jetzt = $("nav [aria-current]").dataset.ziel;
  const warOffen = !$("#einzeln").hidden;
  $("#einzeln").hidden = true;
  if (jetzt === ziel && !warOffen) $(ziel === "start" ? "#feed" : "#" + ziel).scrollTo({ top: 0, behavior: "smooth" });
  for (const n of $$("nav button")) {
    const an = n.dataset.ziel === ziel;
    an ? n.setAttribute("aria-current", "page") : n.removeAttribute("aria-current");
    $("#" + n.dataset.ziel).hidden = !an;
  }
  if (ziel === "profil") profilBauen();
  leisteFaerben();
}
$("nav").addEventListener("click", e => { const k = e.target.closest("button"); if (k) wechseln(k.dataset.ziel); });

/* ---------- Nach 20 Minuten ein kurzer Hinweis ---------- */
let aktiv = 0;
setInterval(() => {
  if (document.hidden) return;
  aktiv += 10;
  if (aktiv === 1200) sagen("Du bist seit 20 Minuten hier.", 0);
}, 10000);

/* ---------- Los ---------- */
$("#muede").setAttribute("aria-pressed", merk.muede);
feedBauen();
entdeckenBauen();
const anker = location.hash.slice(1);
if (beitraege[anker]) { imFeedZeigen(anker); history.replaceState(null, "", location.pathname); }
if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js");
