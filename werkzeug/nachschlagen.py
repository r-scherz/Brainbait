"""Schlägt Artikel und Fotos für neue Beiträge nach.

python3 werkzeug/nachschlagen.py artikel "Hachikō" "Ötzi"
    Text der deutschen Wikipedia-Artikel, dazu der Dateiname des Titelfotos

python3 werkzeug/nachschlagen.py suche "Hachiko statue" "Ötzi reconstruction"
    freie Fotos auf Wikimedia Commons, mit Größe und Lizenz

python3 werkzeug/nachschlagen.py foto liste.txt
    trägt Fotos in bilder.json ein. Jede Zeile: schlüssel|Dateiname|Beschreibung|Bildmitte
    Die Bildmitte (z. B. "50% 20%") darf fehlen.

Es werden nur Angaben geholt, nie Bilddateien. Wenn Wikimedia um Geduld bittet, wartet das Werkzeug.
"""
import hashlib
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BILDER = Path(__file__).resolve().parent / "bilder.json"
KENNUNG = {"User-Agent": "BrainbaitImageLookup/0.1 (+https://github.com/r-scherz/Brainbait)"}
ANGABEN = dict(prop="imageinfo", iiprop="size|url|extmetadata", iiextmetadatafilter="LicenseShortName|LicenseUrl|Artist")
FREI = re.compile(r"^(CC0|CC BY(-SA)? \d|Public domain|No restrictions|Attribution|Copyrighted free use|FAL|GFDL)", re.I)
NAMEN = {"Public domain": "gemeinfrei", "No restrictions": "gemeinfrei",
         "Attribution": "freie Nutzung mit Namensnennung", "Copyrighted free use": "freie Nutzung"}


def frage(wo, **p):
    p.update(action="query", format="json", formatversion=2)
    anfrage = urllib.request.Request(f"https://{wo}/w/api.php", urllib.parse.urlencode(p).encode(), KENNUNG)
    for _ in range(15):
        try:
            antwort = json.load(urllib.request.urlopen(anfrage, timeout=40))
            if "error" not in antwort:
                time.sleep(2)
                return antwort.get("query", {}).get("pages", [])
            pause = 10
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            pause = float(e.headers.get("Retry-After") or 30)
        time.sleep(pause + 2)
    sys.exit("Wikimedia lehnt gerade ab, bitte später noch einmal versuchen.")


def artikel(titel):
    for i in range(0, len(titel), 15):
        for s in frage("de.wikipedia.org", titles="|".join(titel[i:i + 15]), redirects=1, prop="revisions|pageimages",
                       rvprop="content", rvslots="main", piprop="name", pilimit=50, pilicense="free"):
            if s.get("missing"):
                print(f"\n# {s['title']}: gibt es nicht")
                continue
            t = s["revisions"][0]["slots"]["main"]["content"]
            t = re.sub(r"<!--.*?-->|<ref[^>/]*/>|<ref.*?</ref>", "", t, flags=re.S)
            for _ in range(4):
                t = re.sub(r"\{\{[^{}]*\}\}|\{\|.*?\|\}", "", t, flags=re.S)
            t = re.sub(r"\[\[(?:Datei|File|Bild):.*?\]\]\n", "", t)
            t = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", t).replace("'''", "").replace("''", "")
            print(f"\n# {s['title']} | Titelfoto: {s.get('pageimage')}\n{re.sub(chr(10) + '{2,}', chr(10), t).strip()}")


def angabe(info, name):
    wert = str(info["extmetadata"].get(name, {}).get("value", ""))
    return re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", " ", wert))).strip()


def suche(worte):
    for w in worte:
        print(f"\n# {w}")
        treffer = frage("commons.wikimedia.org", generator="search", gsrsearch=w + " filetype:bitmap",
                        gsrnamespace=6, gsrlimit=10, **ANGABEN)
        for s in sorted(treffer, key=lambda s: s["index"]):
            for i in s.get("imageinfo", []):
                print(f"  {s['title'][5:]} | {i['width']}x{i['height']} | {angabe(i, 'LicenseShortName')}")


def adresse(datei, breite):
    n = datei.replace(" ", "_")
    n = n[0].upper() + n[1:]
    h = hashlib.md5(n.encode()).hexdigest()
    q = urllib.parse.quote(n, safe="(),'!*:;@")
    tif = n.lower().endswith((".tif", ".tiff"))
    return (f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/"
            f"{'lossy-page1-' if tif else ''}{breite}px-{q}{'.jpg' if tif else ''}")


def eintrag(datei, was, mitte, info):
    b, h, original = info["width"], info["height"], info["url"].split("?")[0]

    # Wikimedia liefert nur bestimmte Breiten, und nie größer als das Original.
    def stufe(minb, minh):
        for s in (250, 330, 500, 960, 1280, 1920):
            if s < b and s >= minb and s * h / b >= minh:
                return adresse(datei, s)
        # Riesige Originale sind am Handy zu schwer, dann lieber die größte Stufe.
        return original if b < 1300 else adresse(datei, 1280 if b <= 1920 else 1920)

    lizenz = angabe(info, "LicenseShortName")
    urheber = re.sub(r"^(Unknown author|Unknown artist|Unknown$).*", "unbekannt", angabe(info, "Artist"))
    if urheber in ("", "unbekannt") and lizenz.startswith("CC BY"):
        urheber = "siehe Wikimedia Commons"
    return dict(datei=datei, was=was, mitte=mitte or "50% 50%", urheber=urheber or "unbekannt",
                lizenz=NAMEN.get(lizenz, lizenz), lizenzUrl=angabe(info, "LicenseUrl").replace("http://", "https://"),
                seite="https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(datei.replace(" ", "_"), safe="(),!*:;@"),
                klein=adresse(datei, 120) if b > 120 else original,
                kachel=stufe(330, 400), mittel=stufe(960, 900), gross=stufe(960, 1250))


def foto(liste):
    zeilen = [(z.split("|") + [""])[:4] for z in Path(liste).read_text().splitlines() if z.strip()]
    bilder = json.loads(BILDER.read_text())
    schlecht = False
    for i in range(0, len(zeilen), 40):
        teil = zeilen[i:i + 40]
        da = {s["title"][5:]: s["imageinfo"][0] for s in
              frage("commons.wikimedia.org", titles="|".join("File:" + z[1] for z in teil), **ANGABEN) if "imageinfo" in s}
        for key, datei, was, mitte in teil:
            info = da.get(datei.replace("_", " "))
            grund = ("gibt es nicht" if not info else
                     f"Lizenz {angabe(info, 'LicenseShortName')}" if not FREI.match(angabe(info, "LicenseShortName")) else
                     f"zu klein ({info['width']}x{info['height']})" if info["width"] * info["height"] < 150_000 else "")
            if grund:
                schlecht = True
                print(f"NICHT eingetragen: {key} | {datei}: {grund}")
            else:
                bilder[key] = eintrag(datei.replace("_", " "), was, mitte, info)
    BILDER.write_text(json.dumps(bilder, ensure_ascii=False, indent=1))
    sys.exit(schlecht)


if __name__ == "__main__":
    befehle = dict(artikel=artikel, suche=suche, foto=lambda a: foto(a[0]))
    if len(sys.argv) < 3 or sys.argv[1] not in befehle:
        sys.exit(__doc__)
    befehle[sys.argv[1]](sys.argv[2:])
