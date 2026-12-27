"""Baut daten/beitraege.json und vertont die Videos mit Piper.

Aufruf:  python werkzeug/bauen.py <Ordner mit den Piper-Stimmen>
Braucht: pip install piper-tts, dazu ffmpeg. Läuft lokal und kostet nichts.
"""
import hashlib, json, os, re, subprocess, sys, tempfile, wave
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from piper_tts import PiperVoice, SynthesisConfig

from beitraege import BEITRAEGE, THEMEN

WURZEL = Path(__file__).resolve().parent.parent
STIMMEN = Path(sys.argv[1])
# Datei, Tempo (größer = langsamer), Pausen in Sekunden
EINSTELLUNG = {
    "thorsten": ("de_DE-thorsten-high.onnx", 1.04, 0.34),
    "kerstin": ("de_DE-kerstin-low.onnx", 1.06, 0.36),
}
SZENENPAUSE = 0.25
AUSKLANG = 0.9
HILFE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")

geladen = {}


def stimme(name):
    if name not in geladen:
        geladen[name] = PiperVoice.load(STIMMEN / EINSTELLUNG[name][0])
        # Bei Kerstin warnt Piper vor einem fehlenden Lautzeichen. Das ist richtig so:
        # Die Stimme wurde ohne dieses Zeichen trainiert, "ich" klingt nur dann sauber.
    return geladen[name]


def beschneiden(ton, rate):
    """Stille an beiden Enden weg, damit die Pausen überall gleich sind."""
    laut = np.flatnonzero(np.abs(ton) > 0.012)
    if not len(laut):
        return ton
    rand = int(rate * 0.03)
    return ton[max(0, laut[0] - rand): laut[-1] + rand * 2]


def vertonen(beitrag, name, marke):
    v = stimme(name)
    _, tempo, pause = EINSTELLUNG[name]
    rate = v.config.sample_rate
    cfg = SynthesisConfig(length_scale=tempo, normalize_audio=True)
    teile, szenen, zeilen, t = [], [], [], 0.0
    for bild, saetze in beitrag["szenen"]:
        szenen.append({"bild": bild, "ab": round(t, 2)})
        for satz in saetze:
            stuecke = [s.strip() for s in satz.split("|")]
            gesprochen = [HILFE.sub(r"\2", s) for s in stuecke]
            ton = np.concatenate([c.audio_float_array for c in v.synthesize(" ".join(gesprochen), cfg)])
            ton = beschneiden(ton, rate)
            dauer = len(ton) / rate
            # Untertitel nach Lautanzahl verteilen, Satzzeichen zählen als Pause
            gewicht = [sum(len(p) for p in v.phonemize(g)) + 5 * len(re.findall(r"[.:?!,]", g)) for g in gesprochen]
            start = t
            for s, g in zip(stuecke, gewicht):
                zeilen.append([round(start, 2), HILFE.sub(r"\1", s)])
                start += dauer * g / sum(gewicht)
            stille = np.zeros(int(rate * pause), dtype=np.float32)
            teile += [ton, stille]
            t += dauer + len(stille) / rate
        stille = np.zeros(int(rate * SZENENPAUSE), dtype=np.float32)
        teile.append(stille)
        t += len(stille) / rate
    teile.append(np.zeros(int(rate * AUSKLANG), dtype=np.float32))
    ton = np.concatenate(teile)
    with tempfile.TemporaryDirectory() as tmp:
        roh = Path(tmp) / "roh.wav"
        with wave.open(str(roh), "wb") as w:
            w.setnchannels(1), w.setsampwidth(2), w.setframerate(rate)
            w.writeframes((np.clip(ton, -1, 1) * 32767).astype("<i2").tobytes())
        fertig = Path(tmp) / "fertig.m4a"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", roh, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                        "-ar", "44100", "-ac", "1", "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart",
                        "-map_metadata", "-1", fertig], check=True)
        daten = fertig.read_bytes()
    datei = f"{beitrag['id']}-{marke}.m4a"
    (WURZEL / "ton" / datei).write_bytes(daten)
    return {"ton": f"ton/{datei}", "dauer": round(len(ton) / rate, 2), "szenen": szenen, "zeilen": zeilen}


def main():
    bilder = json.loads((WURZEL / "werkzeug" / "bilder.json").read_text())
    ziel = WURZEL / "daten" / "beitraege.json"
    alt = {b["id"]: b for b in json.loads(ziel.read_text())["beitraege"]} if ziel.exists() else {}
    stimmen = {t[0]: t[2] for t in THEMEN}
    werkzeug = Path(__file__).read_bytes()

    # Nur vertonen, was sich geändert hat: Die Marke im Dateinamen hängt an Text und Stimme.
    offen, tonspur = {}, {}
    with ProcessPoolExecutor(min(3, os.cpu_count() or 1)) as pool:
        for b in BEITRAEGE:
            if b["typ"] != "video":
                continue
            stimme_ = stimmen[b["thema"]]
            texte = [s for _, s in b["szenen"]]
            marke = hashlib.sha1(werkzeug + repr((stimme_, texte)).encode()).hexdigest()[:8]
            datei = f"ton/{b['id']}-{marke}.m4a"
            vorher = alt.get(b["id"], {})
            if vorher.get("ton") == datei and (WURZEL / datei).exists():
                szenen = [{"bild": bild, "ab": s["ab"]} for (bild, _), s in zip(b["szenen"], vorher["szenen"])]
                tonspur[b["id"]] = {**{k: vorher[k] for k in ("ton", "dauer", "zeilen")}, "szenen": szenen}
            else:
                offen[b["id"]] = pool.submit(vertonen, b, stimme_, marke)
        for i, auftrag in offen.items():
            tonspur[i] = auftrag.result()
            print(f"{i:16} {tonspur[i]['dauer']:5.1f} s", flush=True)

    fertig, benutzt = [], {t[3] for t in THEMEN}
    for b in BEITRAEGE:
        neu = {k: v for k, v in b.items() if k != "szenen"}
        neu["quelle"] = {"name": b["quelle"][0], "url": b["quelle"][1]}
        neu.update(tonspur.get(b["id"], {}))
        benutzt |= {b["bild"]} | {s["bild"] for s in neu.get("szenen", []) if not s["bild"].startswith("zeichnung:")}
        fertig.append(neu)
    fehlt = benutzt - bilder.keys()
    if fehlt:
        sys.exit(f"Bilder fehlen: {sorted(fehlt)}")
    daten = {
        "themen": [{"id": i, "name": n, "bild": b} for i, n, _, b in THEMEN],
        "bilder": {k: bilder[k] for k in sorted(benutzt)},
        "beitraege": fertig,
    }
    ziel.write_text(json.dumps(daten, ensure_ascii=False, indent=1) + "\n")
    behalten = {Path(t["ton"]).name for t in tonspur.values()}
    for datei in (WURZEL / "ton").glob("*.m4a"):
        if datei.name not in behalten:
            datei.unlink()


if __name__ == "__main__":
    main()
