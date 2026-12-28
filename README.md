# Brainbait

Lern-App fürs iPhone, die sich wie Instagram bedient. Idee und Regeln stehen in [KONZEPT.md](KONZEPT.md).
Die Startseite ist ein Foto-Strom ohne Ende: ein Foto pro Bildschirm, darunter ein ganzer Absatz und ein Link zum Weiterlesen.
Derzeit sind es 230 Beiträge.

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
| `werkzeug/beitraege.py` | hier werden Beiträge geschrieben |
| `werkzeug/bilder.json` | Fotos mit Urheber und Lizenz |
| `werkzeug/bauen.py` | prüft alles und erzeugt die Daten |
| `werkzeug/nachschlagen.py` | sucht Artikel und freie Fotos für neue Beiträge |
| `.claude/` | sorgt dafür, dass Claude bei jeder neuen Sitzung mindestens 20 Beiträge ergänzt |

Fotos kommen direkt von Wikimedia Commons und liegen nicht in diesem Projekt.

## Beiträge ändern

`werkzeug/beitraege.py` bearbeiten, dann:

```bash
python werkzeug/bauen.py
```

Schrift: Schibsted Grotesk, Lizenz in `fonts/OFL.txt`.
