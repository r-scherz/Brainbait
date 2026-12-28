const $ = (s, wo = document) => wo.querySelector(s);
const $$ = (s, wo = document) => [...wo.querySelectorAll(s)];
const sicher = s => String(s).replace(/[&<>"]/g, z => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[z]);
const zeichen = (name, klasse = "") => `<svg class="${klasse}"><use href="#i-${name}"/></svg>`;
const TAG = 864e5;

/* ---------- Was sich die App merkt (nur auf diesem Handy) ---------- */
const LEER = { herz: [], merken: [], gesehen: {}, antworten: {}, gemeldet: [], weniger: {}, themenAus: [], muede: false, stumm: false };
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
const foto = (key, gross = false) => {
  const b = daten.bilder[key];
  return `<img src="${sicher(gross ? b.gross : b.mittel)}" alt="${sicher(b.was)}" crossorigin="anonymous" loading="${gross ? "eager" : "lazy"}" decoding="async" draggable="false" style="object-position:${b.mitte || "50% 50%"};--ziel:${b.mitte || "50% 50%"}">`;
};
const mini = key => {
  const b = daten.bilder[key];
  return `<img src="${sicher(b.klein)}" alt="" crossorigin="anonymous" loading="lazy" decoding="async" draggable="false" style="object-position:${b.mitte || "50% 50%"}">`;
};
// Lädt ein Foto nicht, still noch dreimal versuchen. Bis dahin bleibt die Fläche leer.
document.addEventListener("error", e => {
  const bild = e.target;
  if (bild.tagName !== "IMG") return;
  bild.style.visibility = "hidden";
  const mal = +(bild.dataset.mal || 0);
  if (mal < 3) setTimeout(() => { bild.dataset.mal = mal + 1; bild.src = bild.src; }, 4000 * (mal + 1));
}, true);
document.addEventListener("load", e => { if (e.target.tagName === "IMG") e.target.style.visibility = ""; }, true);
window.addEventListener("online", () => $$("img").forEach(b => { if (b.style.visibility === "hidden") { b.dataset.mal = 0; b.src = b.src; } }));

const pumpe = () => {
  const schaufeln = [0, 60, 120, 180, 240, 300].map(w =>
    `<g transform="rotate(${w} 195 270)"><path d="M195 238C222 226 238 206 232 176" stroke="#fff" stroke-width="5"/><path class="fliesst" d="M203 236C240 226 258 204 256 172" stroke="#6cc4ff" stroke-width="5"/></g>`).join("");
  return `<svg class="zeichnung" viewBox="0 0 390 766" preserveAspectRatio="xMidYMid slice">
    <path d="M195 160A110 110 0 0 0 85 270 118 118 0 0 0 203 388 128 128 0 0 0 331 260V96M277 96V205A104 104 0 0 0 195 160" stroke="#fff" stroke-width="5"/>
    <path class="fliesst" d="M195 370A104 104 0 0 1 100 270M195 370A118 118 0 0 0 305 262V100" stroke="#6cc4ff" stroke-width="7"/>
    <g class="dreht">${schaufeln}</g>
    <circle cx="195" cy="270" r="28" stroke="#fff" stroke-width="5"/>
    <circle cx="195" cy="270" r="11" fill="#6cc4ff" stroke="none"/>
    <g fill="#fff" stroke="none" font-family="Schibsted Grotesk" font-weight="600" font-size="16"><text x="304" y="84" text-anchor="middle">hinaus</text><text x="195" y="428" text-anchor="middle">Zulauf in der Mitte</text></g>
  </svg>`;
};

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
const minuten = s => `${Math.floor(s / 60)}:${String(Math.round(s % 60)).padStart(2, "0")}`;
const link = (url, text) => `<a href="${sicher(url)}" target="_blank" rel="noopener">${sicher(text)}</a>`;

function karteHtml(b) {
  const antwort = b.antworten && !faellig(b) && merk.antworten[b.id];
  return `<article class="karte" data-id="${b.id}">
    <div class="kbild" data-tat="bild">${foto(b.bild)}</div>
    <div class="ktext">
      <div class="kkopf"><button data-tat="thema">${sicher(themen[b.thema].name)}</button>${b.typ === "video" ? `<button data-tat="video">${zeichen("videos")}Als Video, ${minuten(b.dauer)}</button>` : ""}</div>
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
// Nie zweimal dasselbe Thema hintereinander, solange noch ein anderes da ist.
function abwechseln(liste) {
  const rest = [...liste], neu = [];
  while (rest.length) {
    const i = rest.findIndex(b => b.thema !== neu.at(-1)?.thema);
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
    const id = el.dataset.id;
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

/* ---------- Videos ---------- */
const ton = new Audio();
ton.loop = true;
ton.preload = "auto";
ton.muted = merk.stumm;
let film = null;      // sichtbares Video
let rollenliste = "";

function filmHtml(b) {
  const szenen = b.szenen.map((s, i) => {
    const dauer = (b.szenen[i + 1]?.ab ?? b.dauer) - s.ab + .8;
    return `<div class="szene${i ? "" : " an"}" style="--dauer:${dauer.toFixed(1)}s" data-bild="${s.bild}"></div>`;
  }).join("");
  return `<article class="film steht" data-id="${b.id}">
    ${szenen}
    <div class="untertitel">${sicher(b.zeilen[0][1])}</div>
    ${zeichen("videos", "pausiert")}
    <div class="vfuss"><button class="name" data-tat="thema">${mini(themen[b.thema].bild)}${sicher(themen[b.thema].name)}</button><p>${sicher(b.titel)}</p></div>
    <div class="vknoepfe">
      <button data-tat="herz" aria-label="Gefällt mir" ${gedrueckt("herz", b.id)}>${zeichen("herz")}</button>
      <button data-tat="merken" aria-label="Speichern" ${gedrueckt("merken", b.id)}>${zeichen("merken")}</button>
      <button data-tat="senden" aria-label="Teilen">${zeichen("senden")}</button>
      <button data-tat="menue" aria-label="Mehr">${zeichen("mehr")}</button>
    </div>
    <div class="balken"><i></i></div>
  </article>`;
}
function bilderLaden(el, alle) {
  if (!el) return;
  $$(".szene", el).slice(0, alle ? undefined : 1).forEach(s => {
    if (!s.firstChild) s.innerHTML = s.dataset.bild === "zeichnung:pumpe" ? pumpe() : foto(s.dataset.bild, true);
  });
}
function rolleBauen(zuerst) {
  let liste = reihenfolge(daten.beitraege.filter(b => b.typ === "video" && (passt(b) || b.id === zuerst)));
  const schluessel = liste.map(b => b.id).sort().join();
  if (schluessel === rollenliste) return;
  rollenliste = schluessel;
  filmAus();
  $("#rolle").innerHTML = liste.map(filmHtml).join("") || `<p class="leer">Keine Videos zu deinen Themen.</p>`;
  $$(".film").forEach(f => filmWaechter.observe(f));
}
const filmWaechter = new IntersectionObserver(eintraege => {
  for (const e of eintraege) if (e.isIntersecting && !$("#videos").hidden) filmAn(e.target);
}, { root: $("#rolle"), threshold: .6 });

function filmAn(el) {
  if (film === el) return;
  filmAus();
  film = el;
  const b = beitraege[el.dataset.id];
  bilderLaden(el, true);
  bilderLaden(el.nextElementSibling, false);
  bilderLaden(el.previousElementSibling, false);
  ton.src = b.ton;
  abspielen();
  if ("mediaSession" in navigator && window.MediaMetadata)
    navigator.mediaSession.metadata = new MediaMetadata({ title: b.titel, artist: "Brainbait", artwork: [{ src: "icon-512.png", sizes: "512x512", type: "image/png" }] });
  const naechster = el.nextElementSibling && beitraege[el.nextElementSibling.dataset.id];
  if (naechster) setTimeout(() => fetch(naechster.ton).catch(() => {}), 1500);
  merk.gesehen[b.id] ||= Date.now();
  sichern();
}
function filmAus() {
  ton.pause();
  film?.classList.add("steht");
  film?.classList.remove("wartet");
  film = null;
}
function abspielen() {
  const el = film;
  ton.play().then(() => el === film && el?.classList.remove("wartet"), fehler => {
    // Abgebrochen heißt nur: schon weitergewischt. Alles andere braucht ein Tippen.
    if (fehler.name !== "AbortError" && el === film) el?.classList.add("wartet", "steht");
  });
}
ton.addEventListener("playing", () => { film?.classList.remove("steht", "wartet"); requestAnimationFrame(takt); });
ton.addEventListener("waiting", () => film?.classList.add("steht"));
ton.addEventListener("pause", () => film?.classList.add("steht"));

function takt() {
  if (!film) return;
  const b = beitraege[film.dataset.id], t = ton.currentTime;
  const zeile = b.zeilen.findLast(z => z[0] <= t + .05) || b.zeilen[0];
  const feld = $(".untertitel", film);
  if (feld.textContent !== zeile[1]) feld.textContent = zeile[1];
  const nr = b.szenen.findLastIndex(s => s.ab <= t + .05);
  $$(".szene", film).forEach((s, i) => s.classList.toggle("an", i === Math.max(0, nr)));
  $(".balken i", film).style.transform = `scaleX(${Math.min(1, t / b.dauer)})`;
  if (!ton.paused) requestAnimationFrame(takt);
}
function tonZeigen() {
  ton.muted = merk.stumm;
  $("#lautsprecher use").setAttribute("href", merk.stumm ? "#i-stumm" : "#i-ton");
  $("#lautsprecher").setAttribute("aria-label", merk.stumm ? "Ton einschalten" : "Ton ausschalten");
}
$("#lautsprecher").onclick = () => { merk.stumm = !merk.stumm; sichern(); tonZeigen(); if (ton.paused && film) abspielen(); };
document.addEventListener("visibilitychange", () => {
  if (document.hidden) { ton.pause(); film?.classList.add("wartet"); }
});

/* ---------- Entdecken ---------- */
const kachel = b => `<button data-tat="oeffnen" data-id="${b.id}" aria-label="${sicher(b.titel)}">${mini2(b.bild)}${b.typ === "video" ? zeichen("videos") : ""}</button>`;
const mini2 = key => mini(key).replace(daten.bilder[key].klein, daten.bilder[key].kachel);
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
    <div class="zeile"><span>Ton bei Videos</span>${schalter("ton", !merk.stumm, "Ton bei Videos")}</div>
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
  filmAus();
  leisteFaerben();
}
function einzelnZu() {
  if ($("#einzeln").hidden) return;
  $("#einzeln").hidden = true;
  if (!$("#videos").hidden) filmSichtbarStarten();
  leisteFaerben();
}
const themaZeigen = id => einzelnZeigen(themen[id].name, gitter(daten.beitraege.filter(b => b.thema === id)));
function oeffnen(id) {
  const b = beitraege[id];
  if (b.typ === "video") wechseln("videos", id);
  else imFeedZeigen(id);
}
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
  const bilder = [...new Set([b.bild, ...(b.szenen || []).map(s => s.bild)])].filter(k => daten.bilder[k]);
  blattZeigen(`<h3>Quelle</h3><p>${link(b.quelle.url, b.quelle.name)}</p><h4>${bilder.length > 1 ? "Bilder" : "Bild"}</h4>${bilder.map(nachweis).join("")}`);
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
  video: b => wechseln("videos", b.id),
  wahl: (b, el) => themaWaehlen(el.dataset.thema),
  thema: (b, el) => el.closest(".karte") ? themaWaehlen(b.thema) : themaZeigen(el.dataset.thema || b.thema),
  oeffnen: b => oeffnen(b.id),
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
    const f = $(`.film[data-id="${b.id}"]`);
    if (f) { if (f === film) filmAus(); f.remove(); rollenliste = ""; }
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
  nachweise: () => blattZeigen(`<h3>Bildnachweise</h3>${Object.keys(daten.bilder).map(nachweis).join("")}<h4>Stimmen und Schrift</h4><p>Stimmen: Piper mit Thorsten und Kerstin. Schrift: Schibsted Grotesk.</p>`),
  vergessen: () => blattZeigen(`<h3>Alles zurücksetzen?</h3><p>Likes, Gespeichertes und Antworten sind dann weg.</p><button class="zeile" data-tat="wirklich" style="color:var(--rot)">Zurücksetzen</button><button class="zeile" data-tat="zu">Abbrechen</button>`),
  wirklich() { localStorage.removeItem("brainbait"); location.reload(); },
};

let letzterTipp = 0, tippUhr;
document.addEventListener("click", e => {
  const s = e.target.closest("[data-schalter]");
  if (s) return schalterTippen(s);
  const el = e.target.closest("[data-tat]");
  const film_ = e.target.closest(".film");
  const b = beitraege[e.target.closest("[data-id]")?.dataset.id];
  if (el && el.dataset.tat !== "bild") return taten[el.dataset.tat](b, el, e);
  if (!el && !film_) return;
  // Bild oder Video: zweimal tippen gibt ein Herz, einmal tippen spielt oder hält an.
  const flaeche = el || film_, doppelt = Date.now() - letzterTipp < 280;
  letzterTipp = doppelt ? 0 : Date.now();
  clearTimeout(tippUhr);
  if (doppelt) return liken(b.id, flaeche);
  if (film_) {
    // Steht das Video, sofort starten: Das iPhone erlaubt Ton nur direkt beim Tippen.
    if (ton.paused) return abspielen();
    tippUhr = setTimeout(() => { ton.pause(); film?.classList.add("wartet"); }, 280);
  }
});
function schalterTippen(s) {
  const an = s.getAttribute("aria-checked") !== "true";
  s.setAttribute("aria-checked", an);
  const [was, id] = s.dataset.schalter.split(":");
  if (was === "thema") { merk.themenAus = merk.themenAus.filter(t => t !== id); if (!an) merk.themenAus.push(id); feedBauen(); }
  if (was === "muede") muedeSetzen(an);
  if (was === "ton") { merk.stumm = !an; tonZeigen(); }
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
  const dunkel = (!$("#videos").hidden || !$("#start").hidden) && $("#einzeln").hidden;
  $("meta[name=theme-color]").content = dunkel ? "#000000" : "#ffffff";
}
function filmSichtbarStarten() {
  const r = $("#rolle"), f = $$(".film")[Math.round(r.scrollTop / (r.clientHeight || 1))];
  if (f) filmAn(f);
}
function wechseln(ziel, id) {
  const jetzt = $("nav [aria-current]").dataset.ziel;
  const warOffen = !$("#einzeln").hidden;
  $("#einzeln").hidden = true;
  if (jetzt === ziel && !id && ziel !== "videos" && !warOffen) $(ziel === "start" ? "#feed" : "#" + ziel).scrollTo({ top: 0, behavior: "smooth" });
  for (const n of $$("nav button")) {
    const an = n.dataset.ziel === ziel;
    an ? n.setAttribute("aria-current", "page") : n.removeAttribute("aria-current");
    $("#" + n.dataset.ziel).hidden = !an;
  }
  if (ziel === "videos") {
    rolleBauen(id);
    const f = id && $(`.film[data-id="${id}"]`);
    if (f) $("#rolle").scrollTop = f.offsetTop;
    filmSichtbarStarten();
  } else filmAus();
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
tonZeigen();
feedBauen();
entdeckenBauen();
const anker = location.hash.slice(1);
if (beitraege[anker]) { imFeedZeigen(anker); history.replaceState(null, "", location.pathname); }
if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js");
