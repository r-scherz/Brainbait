# Brainbait

Lern-App fürs iPhone, die sich wie Instagram bedient. Idee und Regeln stehen in [KONZEPT.md](KONZEPT.md).
Die Startseite ist ein Foto-Strom ohne Ende: ein Foto pro Bildschirm, darunter ein ganzer Absatz und ein Link zum Weiterlesen.
Derzeit sind es 63 Beiträge, 12 davon gibt es auch als Video.

## Aufs iPhone bringen

1. `https://r-scherz.github.io/Brainbait/` in Safari öffnen
2. Unten auf „Teilen“ tippen
3. „Zum Home-Bildschirm“ wählen

## Was wo liegt

| Ordner oder Datei | Inhalt |
|---|---|
| `index.html`, `app.css`, `app.js` | die App |
| `sw.js` | merkt sich Gesehenes, damit es ohne Internet läuft |
| `daten/beitraege.json` | fertige Beiträge, wird erzeugt |
| `ton/` | Stimmen zu den Videos, werden erzeugt |
| `werkzeug/beitraege.py` | hier werden Beiträge geschrieben |
| `werkzeug/bilder.json` | Fotos mit Urheber und Lizenz |
| `werkzeug/bauen.py` | erzeugt Daten und Stimmen |

Fotos kommen direkt von Wikimedia Commons und liegen nicht in diesem Projekt.

## Beiträge ändern

`werkzeug/beitraege.py` bearbeiten, dann:

```bash
pip install piper-tts
python werkzeug/bauen.py <Ordner mit den Stimmen>
```

Die Stimmen `de_DE-thorsten-high` und `de_DE-kerstin-low` gibt es kostenlos bei
[Piper](https://huggingface.co/rhasspy/piper-voices/tree/main/de/de_DE). Alles läuft ohne Konto und ohne Kosten.

Schrift: Schibsted Grotesk, Lizenz in `fonts/OFL.txt`.
