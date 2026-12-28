"""Baut daten/beitraege.json aus beitraege.py und bilder.json.

Aufruf: python werkzeug/bauen.py
"""
import json
import sys
from pathlib import Path

from beitraege import BEITRAEGE, THEMEN

WURZEL = Path(__file__).resolve().parent.parent


def main():
    bilder = json.loads((WURZEL / "werkzeug" / "bilder.json").read_text())
    benutzt = {t[2] for t in THEMEN} | {b["bild"] for b in BEITRAEGE}
    fehlt = benutzt - bilder.keys()
    if fehlt:
        sys.exit(f"Bilder fehlen: {sorted(fehlt)}")
    daten = {
        "themen": [{"id": i, "name": n, "bild": b} for i, n, b in THEMEN],
        "bilder": {k: bilder[k] for k in sorted(benutzt)},
        "beitraege": [{**b, "quelle": {"name": b["quelle"][0], "url": b["quelle"][1]}} for b in BEITRAEGE],
    }
    ziel = WURZEL / "daten" / "beitraege.json"
    ziel.write_text(json.dumps(daten, ensure_ascii=False, indent=1) + "\n")


if __name__ == "__main__":
    main()
