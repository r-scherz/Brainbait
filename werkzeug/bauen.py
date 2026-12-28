"""Baut daten/beitraege.json aus beitraege.py und bilder.json.

Aufruf: python werkzeug/bauen.py
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

from beitraege import BEITRAEGE, THEMEN

WURZEL = Path(__file__).resolve().parent.parent


def gemischt(beitraege):
    """Verteilt jedes Thema gleichmäßig über die ganze Liste, damit sich die Themen abwechseln."""
    wieviele, bisher, platz = Counter(b["thema"] for b in beitraege), Counter(), {}
    versatz = {t[0]: i / len(THEMEN) for i, t in enumerate(THEMEN)}
    for b in beitraege:
        platz[b["id"]] = (bisher[b["thema"]] + versatz[b["thema"]]) / wieviele[b["thema"]]
        bisher[b["thema"]] += 1
    return sorted(beitraege, key=lambda b: platz[b["id"]])


def main():
    bilder = json.loads((WURZEL / "werkzeug" / "bilder.json").read_text())
    benutzt = {t[2] for t in THEMEN} | {b["bild"] for b in BEITRAEGE}
    fehlt = benutzt - bilder.keys()
    if fehlt:
        sys.exit(f"Bilder fehlen: {sorted(fehlt)}")
    anzahl = Counter(b["id"] for b in BEITRAEGE)
    proThema = Counter(b["thema"] for b in BEITRAEGE)
    fehler = [f"{i}: Kennung doppelt" for i, n in anzahl.items() if n > 1]
    fehler += [f"{b['id']}: Text hat {len(b['text'])} Zeichen" for b in BEITRAEGE if len(b["text"]) > 400]
    fehler += [f"{b['id']}: Thema {b['thema']} gibt es nicht" for b in BEITRAEGE if b["thema"] not in {t[0] for t in THEMEN}]
    for b in BEITRAEGE:
        if "antworten" in b and not (2 <= len(set(b["antworten"])) == len(b["antworten"]) <= 4 and 0 <= b["richtig"] < len(b["antworten"])):
            fehler.append(f"{b['id']}: Fragen brauchen 2 bis 4 verschiedene Antworten, und richtig zählt ab 0")
    if fehler:
        sys.exit("\n".join(fehler))
    daten = {
        "themen": [{"id": i, "name": n, "bild": b} for i, n, b in THEMEN],
        "bilder": {k: bilder[k] for k in sorted(benutzt)},
        "beitraege": [{**b, "quelle": {"name": b["quelle"][0], "url": b["quelle"][1]}} for b in gemischt(BEITRAEGE)],
    }
    ziel = WURZEL / "daten" / "beitraege.json"
    ziel.write_text(json.dumps(daten, ensure_ascii=False, indent=1) + "\n")
    lies = WURZEL / "README.md"
    lies.write_text(re.sub(r"Derzeit sind es \d+ Beiträge", f"Derzeit sind es {len(BEITRAEGE)} Beiträge", lies.read_text()))
    print(sum("antworten" in b for b in BEITRAEGE), "davon sind Fragen")
    print(len(BEITRAEGE), "Beiträge:", ", ".join(f"{n} {proThema[i]}" for i, n, _ in THEMEN))


if __name__ == "__main__":
    main()
