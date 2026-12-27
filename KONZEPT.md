# Brainbait – Konzept

Stand: 27.12.2026. Gemeinsam mit Ricardo im Chat erarbeitet. Punkte mit **[Vorschlag]** hat Claude ergänzt, Ricardo hat sie noch nicht ausdrücklich bestätigt.

## Worum es geht

Eine Lern-App, die sich wie Instagram bedient und Instagram ersetzt. Ricardo bleibt nach der Arbeit beim Scrollen hängen, weil immer etwas Neues kommt (Streitvideos, Kurzgeschichten, Fakten). Diese Zeit soll wenigstens etwas bringen. Oft ist er zu müde zum Lesen, deshalb stehen kurze Erklärvideos mit Stimme im Mittelpunkt. Inhaltliches Vorbild: Deepstash.

**Gelungen ist die App, wenn** er abends Brainbait statt Instagram öffnet und etwas davon behält.

**Gescheitert ist sie, wenn** sie nach KI aussieht, schnell eintönig wird, falsche Fakten zeigt, Geld kostet oder Pflege von ihm braucht.

## Entschieden

### Inhalt
- Themen, in der App einzeln wählbar: Finanzen, KI, Autos, Technik, Geschichte, Psychologie, Weltall, Allgemeinwissen Welt
- Technik ist allgemein (Kfz, „Wie funktioniert eine Pumpe?“), keine SPS- oder Berufsthemen
- Mischung: 60 % Videos (30–60 Sekunden), 25 % kurze Fakten, 15 % Fragen
- Duelle (zuerst tippen, wer recht hatte, dann Auflösung) nur selten, etwa jeder 25. Beitrag
- 80 % nach Geschmack, 20 % Überraschung
- Sprache Deutsch. Ton: angenehm zum Zuhören und Lernen, starker erster Satz, kein Clickbait
- Jeder Beitrag hat eine antippbare Quelle und eine automatische Gegenprüfung. Unsicheres wird nicht veröffentlicht. Knopf „Stimmt nicht“ im Dreipunkt-Menü
- Fragen zu früher Gesehenem kommen nach 2, 7 und 30 Tagen wieder

### Umfang
- Start mit rund 1.000 Beiträgen, nicht mit einer Handvoll
- Danach füllt sich die App selbstständig auf. Ricardo muss nichts starten und bekommt davon nichts mit
- Neue Funktionen und Themen nur alle paar Monate

### Bedienung
- Vier Bereiche: Startseite (Beiträge untereinander), Videos (Vollbild, hochwischen), Entdecken (Themen und Suche), Profil (Gespeichertes und Einstellungen)
- Keine Storys, keine Statistik über Gelerntes, keine Tagesserie, keine Erinnerungen, keine Kommentare
- Likes ja, sie steuern den Feed und neue Inhalte
- Schalter „Müde“ (Mond auf der Startseite): nur Videos, keine Fragen
- Nach 20 Minuten ein kurzer, wegwischbarer Hinweis
- Nur für Ricardo, keine Konten

### Aussehen
- Muss wie eine echte App-Store-App wirken und natürlich, nicht nach KI
- Echte Fotos und Filmaufnahmen von Rand zu Rand. Die Oberfläche bleibt schwarz-weiß, Farbe kommt aus den Bildern
- Keine Kästchen, Blasen, Verläufe als Deko oder Comicfiguren. Gezeichnet wird nur, was etwas erklärt
- Vertraut wie Instagram, aber mit eigenem Logo und eigenem Stil
- Schrift: Schibsted Grotesk
- Vorlagen: `Entwurf-Feed.png`, `Entwurf-Videos.png`
- Icon: `icon.svg` (weiße Glühbirne, Glühfaden als Angelhaken, Orange #F0641E)

### Stimmen
- Feste Stimme pro Thema
- **[Vorschlag]** Mann: Autos, Technik, Finanzen, Geschichte. Frau: Psychologie, Weltall, KI, Allgemeinwissen

### Kosten
- Ziel 0 €, absolute Obergrenze 10 € im Monat
- **Das Gratislimit der Stimme darf nie aufgebraucht werden**
- **[Vorschlag]** Microsoft Azure Speech, Tarif F0: 500.000 Zeichen im Monat gratis, danach Sperre statt Rechnung. Nie auf S0 umstellen. Eigene harte Bremse bei 400.000 Zeichen (knapp 600 Videos)
- Homescreen-App statt App Store, damit fällt Apples Jahresgebühr weg

## Technische Wege

| Weg | Vorteil | Nachteil |
|---|---|---|
| **A: Web-App auf GitHub Pages, Auffüllen im Hintergrund** (Empfehlung) | gratis, Ricardo kennt es von seinen anderen Apps | Likes brauchen einen kleinen Zusatzspeicher |
| B: Eigener Server mit Datenbank | alles an einem Ort | Kosten und Wartung |
| C: Native iPhone-App | bestes App-Gefühl | Apples Jahresgebühr, mehr Aufwand |

**[Vorschlag]** Weg A:
1. Ein geplanter Claude-Lauf recherchiert, schreibt und prüft neue Beiträge und legt sie im Repo ab. Das zählt zum Claude-Nutzungslimit, kostet aber nichts extra.
2. Eine GitHub Action vertont neue Videos und prüft vor jedem Aufruf den Zeichenzähler.
3. Die App lädt neue Beiträge still nach.
4. Likes, Übersprungenes und Quizantworten liegen am Handy und werden ohne Namen in einem kostenlosen Online-Speicher gesichert. Anbieter vor dem Bau vergleichen.

## Für den Bau wichtig

- **Videos nicht als fertige Filmdateien bauen**, sondern in der App aus Foto oder Clip, Tonspur, Untertiteln und Animation zusammensetzen. Das spart Speicher.
- **Speicher im Auge behalten:** GitHub Pages ist für Seiten bis etwa 1 GB gedacht. Ton komprimieren, Bilder als WebP, Altes später auslagern.
- **iPhone:** Ton startet erst nach einem Tippen. Der erste Tipp schaltet ihn für die Sitzung frei. Sichere Ränder oben und unten beachten.
- **Bilder:** freie Archive wie Wikimedia Commons und NASA. Lizenz und Urheber pro Bild speichern und unter „Quelle“ anzeigen. Zu Psychologie und KI ist gutes Material knapper.
- **Finanzen:** Wissen und Geschichten, keine Kaufempfehlungen.
- **Zugangsschlüssel** nur als GitHub Secret, nie im Code oder Chat. Ricardo trägt sie selbst ein.
- Muss auch offline mit bereits geladenen Beiträgen funktionieren. **[Vorschlag]**

## Reihenfolge

1. **Testversion** mit etwa 20 Beiträgen, nur zum Prüfen von Gefühl, Stimme und Aussehen am iPhone. Das ist noch nicht die fertige App.
2. Rückmeldung von Ricardo einarbeiten.
3. Alle Funktionen fertigstellen und testen.
4. Bestand auf rund 1.000 Beiträge ausbauen, Fakten gegenprüfen.
5. Automatisches Auffüllen samt Kostenbremse einrichten und eine Woche beobachten.
6. Auf den Homescreen legen, Zeitlimit für Instagram am iPhone setzen.
