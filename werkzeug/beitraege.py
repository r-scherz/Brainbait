"""Alle Beiträge.

Jeder Beitrag erscheint auf der Startseite als Foto mit Titel und einem ganzen
Absatz. "text" muss für sich allein verständlich sein und darf höchstens etwa
400 Zeichen lang sein, damit er auf den Bildschirm passt. "mehr" ist der Link darunter.

In den Videotexten trennt | die Untertitel. [gezeigt](gesprochen) hilft der
Stimme bei Zahlen und fremden Namen. Jede Szene ist (Bild, [Sätze]).
"""

from urllib.parse import quote

THEMEN = [
    # id, Name, Stimme, Bild
    ("finanzen", "Finanzen", "thorsten", "muenzen"),
    ("ki", "KI", "kerstin", "tuerke"),
    ("autos", "Autos", "thorsten", "motorwagen"),
    ("technik", "Technik", "thorsten", "espresso"),
    ("geschichte", "Geschichte", "thorsten", "palast"),
    ("psychologie", "Psychologie", "kerstin", "hans"),
    ("weltall", "Weltall", "kerstin", "rakete"),
    ("welt", "Allgemeinwissen", "kerstin", "venedig"),
]



def wiki(artikel):
    return {"name": "Wikipedia", "url": "https://de.wikipedia.org/wiki/" + quote(artikel.replace(" ", "_"), safe="(),")}


def fakt(id, thema, bild, titel, text, artikel):
    mehr = wiki(artikel)
    return dict(id=id, typ="fakt", thema=thema, bild=bild, titel=titel, text=text, mehr=mehr,
                quelle=(f"Wikipedia: {artikel}", mehr["url"]))


BEITRAEGE = [
    dict(
        id="sommerpalast", typ="fakt", thema="geschichte", bild="palast",
        titel="Das Geld war für Kriegsschiffe gedacht. Gebaut wurde ein Palast.",
        text="Kaiserin Cixi ließ ab den 1880ern den Sommerpalast in Peking herrichten. Bezahlt hat "
             "zum Teil die Marine, deren Geld dafür umgeleitet wurde. Wie viel es war, ist bis heute umstritten. "
             "1894 kam der Krieg gegen Japan, und Chinas wichtigste Flotte ging dabei unter. "
             "Im Park liegt noch immer ein Schiff: Es ist aus Stein und kann nicht fahren.",
        mehr=wiki("Neuer Sommerpalast (Peking)"),
        quelle=("Wikipedia: Marble Boat", "https://en.wikipedia.org/wiki/Marble_Boat"),
    ),
    dict(
        id="espresso", typ="fakt", thema="technik", bild="espresso",
        titel="In der Espressomaschine herrscht ein Druck wie 90 Meter unter Wasser.",
        text="Rund 9 bar pressen das heiße Wasser durch das Kaffeemehl. Alle zehn Meter Wassertiefe "
             "bringen etwa ein bar dazu, daher die 90 Meter. Die frühen Maschinen arbeiteten mit Dampf und "
             "schafften nur etwa 1,5 bar. Erst der Hebel von Achille Gaggia brachte ab 1948 genug Druck für die "
             "Schaumschicht, die heute jeder erwartet: die Crema.",
        mehr=wiki("Espressomaschine"),
        quelle=("Gaggia: Firmengeschichte", "https://www.gaggia.com/our-history/"),
    ),
    dict(
        id="raketen-osten", typ="video", thema="weltall", bild="rakete",
        titel="Warum Raketen meistens Richtung Osten starten",
        text="Am Äquator dreht sich der Boden mit rund 1.670 Stundenkilometern nach Osten. Eine Rakete, die in diese Richtung startet, bekommt dieses Tempo geschenkt. Deshalb startet Europa in Südamerika, fast genau am Äquator. Israel macht es umgekehrt und schießt nach Westen aufs Meer hinaus, damit nichts auf die Nachbarländer fällt.",
        mehr=wiki("Weltraumbahnhof"),
        quelle=("Aerospaceweb: Launch Speeds and Earth Rotation", "https://aerospaceweb.org/question/spacecraft/q0115b.shtml"),
        szenen=[
            ("rakete", ["Die Erde schiebt sie | schon vor dem Start an.",
                        "Eine Rakete auf der Rampe | sieht aus, als würde sie stillstehen.",
                        "In Wahrheit fährt sie längst mit."]),
            ("erde", ["Am Äquator dreht sich der Boden | mit rund [1.670](tausendsechshundertsiebzig) Stundenkilometern | nach Osten.",
                      "Wer in diese Richtung startet, | bekommt dieses Tempo geschenkt."]),
            ("start", ["Für eine Umlaufbahn braucht eine Rakete | etwa [28.000](achtundzwanzigtausend) Stundenkilometer. | "
                       "Da hilft alles, | was keinen Treibstoff kostet."]),
            ("kourou", ["Deshalb startet Europa | in Südamerika, in Französisch-Guayana. | Das liegt fast am Äquator."]),
            ("rakete", ["Israel macht es umgekehrt. | Dort fliegen Raketen nach Westen, | hinaus aufs Mittelmeer, | "
                        "damit nichts auf die Nachbarländer fällt.",
                        "Dafür müssen sie | gegen die Drehung der Erde ankämpfen."]),
        ],
    ),
    dict(
        id="diomedes", typ="fakt", thema="welt", bild="diomedes",
        titel="Von dieser Insel aus sieht man morgen.",
        text="In der Beringstraße liegen zwei Inseln, knapp vier Kilometer voneinander entfernt. Die kleine gehört zu den USA, "
             "die große zu Russland. Dazwischen verläuft die Datumsgrenze. Wenn auf der kleinen Insel Samstagmittag ist, "
             "ist es drüben schon Sonntagmorgen. Der Unterschied beträgt je nach Jahreszeit 20 oder 21 Stunden.",
        mehr=wiki("Diomedes-Inseln"),
        quelle=("NASA Earth Observatory: Yesterday and Tomorrow Islands", "https://science.nasa.gov/earth/earth-observatory/yesterday-and-tomorrow-islands-91638/"),
    ),
    dict(
        id="vasa", typ="video", thema="geschichte", bild="vasa",
        titel="Das Kriegsschiff, das im Hafen unterging",
        text="1628 legte das stolzeste Kriegsschiff Schwedens in Stockholm ab und kam ungefähr 1.300 Meter weit. Ein Windstoß drückte es auf die Seite, Wasser lief durch die offenen Kanonenluken, und es sank noch im Hafen. Dabei hatte es bei einem Test vorher schon so geschwankt, dass der Admiral abbrechen ließ. Verurteilt wurde niemand.",
        mehr=wiki("Vasa"),
        quelle=("Vasa-Museum: The Inquiry", "https://www.vasamuseet.se/en/vasa-history/inquest"),
        szenen=[
            ("vasa", ["Das stolzeste Kriegsschiff Schwedens | kam ungefähr [1.300](tausenddreihundert) Meter weit.",
                      "Am 10. August [1628](sechzehnhundertachtundzwanzig) | legte die [Vasa](Wasa) in Stockholm | zur ersten Fahrt ab."]),
            ("vasa_heck", ["Ein Windstoß drückte sie auf die Seite. | Wasser lief durch die offenen Kanonenluken, | und sie sank noch im Hafen."]),
            ("vasa_deck", ["Dabei hatte es eine Warnung gegeben.",
                           "Bei einem Test liefen 30 Männer | quer über das Deck, | hin und her. | "
                           "Das Schiff schwankte so stark, | dass der Admiral abbrechen ließ.",
                           "Losgefahren ist man trotzdem."]),
            ("vasa_modell", ["Gebaut war sie zu schmal | und oben zu schwer. | Verurteilt wurde dafür niemand."]),
            ("vasa", ["[1961](neunzehnhunderteinundsechzig) hat man sie gehoben. | Heute steht sie fast vollständig | in einem Museum in Stockholm."]),
        ],
    ),
    dict(
        id="kreiselpumpe", typ="video", thema="technik", bild="pumpe",
        titel="Wie eine Kreiselpumpe funktioniert",
        text="Innen dreht sich ein Rad mit gebogenen Schaufeln und schleudert das Wasser nach außen. In der Mitte fehlt es dann, und genau dadurch strömt neues nach. Nur Luft mag die Pumpe nicht: Die ist zu leicht zum Schleudern. Darum müssen die meisten dieser Pumpen vor dem Start mit Wasser gefüllt sein.",
        mehr=wiki("Kreiselpumpe"),
        quelle=("KSB Kreiselpumpenlexikon: Self-priming pump", "https://www.ksb.com/en-global/centrifugal-pump-lexicon/article/self-priming-pump-1118358"),
        szenen=[
            ("pumpe", ["Diese Pumpe hat keinen Kolben. | Sie schleudert das Wasser einfach hinaus."]),
            ("zeichnung:pumpe", ["Innen dreht sich ein Rad | mit gebogenen Schaufeln. | Das Wasser kommt in der Mitte an, | "
                       "wird mitgerissen | und nach außen geschleudert.",
                       "In der Mitte fehlt es dann. | Dort entsteht ein Unterdruck, | und neues Wasser strömt nach.",
                       "Rundherum sitzt ein Gehäuse, | das wie ein Schneckenhaus | immer weiter wird. | "
                       "Darin wird das Wasser langsamer, | und aus Tempo wird Druck."]),
            ("laufrad", ["Einen Schwachpunkt gibt es: Luft. | Sie ist zu leicht zum Schleudern.",
                         "Darum müssen die meisten dieser Pumpen | vor dem Start mit Wasser gefüllt sein."]),
            ("pumpe", ["Nach demselben Prinzip läuft das Wasser | durch Heizungen | und durch die Kühlung vieler Autos."]),
        ],
    ),
    dict(
        id="venustag", typ="frage", thema="weltall", bild="venus",
        titel="Auf welchem Planeten dauert eine Drehung länger als ein ganzes Jahr?",
        antworten=["Merkur", "Venus", "Mars", "Jupiter"], richtig=1,
        text="Die Venus braucht 243 Erdtage für eine Drehung um sich selbst, aber nur 225 für eine Runde um die Sonne. "
             "Sie dreht sich außerdem verkehrt herum. Die Sonne geht dort im Westen auf.",
        mehr=wiki("Venus (Planet)"),
        quelle=("NASA Space Place: All About Venus", "https://spaceplace.nasa.gov/all-about-venus/"),
    ),
    dict(
        id="dreipunktgurt", typ="video", thema="autos", bild="gurt",
        titel="Volvo hat dieses Patent einfach freigegeben",
        text="Nils Bohlin arbeitete an Schleudersitzen für Flugzeuge, bevor er zu Volvo kam. Dort erfand er den Gurt, der über Brust und Becken läuft und sich mit einer Hand schließen lässt. 1959 kam er in die ersten Volvos, und das Patent durfte jeder Hersteller nutzen. Beliebt war er trotzdem lange nicht: Ein Bußgeld fürs Nichtanschnallen gab es in Westdeutschland erst 1984.",
        mehr=wiki("Nils Bohlin"),
        quelle=("Deutsches Patentamt: Der Dreipunktgurt", "https://www.dpma.de/entdecken/meilensteine/erfindungen-die-geschichten-schrieben/dreipunktgurt"),
        szenen=[
            ("gurt", ["Ein Teil in deinem Auto | hat Volvo der Konkurrenz | einfach überlassen.",
                      "Der Ingenieur [Nils Bohlin](Nils Bulin) | kam [1958](neunzehnhundertachtundfünfzig) zu Volvo. | "
                      "Vorher hatte er bei [Saab](Saab) | an Schleudersitzen für Flugzeuge gearbeitet."]),
            ("bohlin", ["Ein Gurt nur über dem Bauch | war ihm zu wenig.",
                        "Also führte er ein Band | über Brust und Becken | und machte es unten neben dem Sitz fest. | "
                        "Schließen kann man es mit einer Hand."]),
            ("amazon", ["[1959](neunzehnhundertneunundfünfzig) kam der Gurt | in die ersten Volvos. | "
                       "Das Patent durfte jeder Hersteller nutzen."]),
            ("gurt", ["Beliebt war er trotzdem lange nicht. | In Westdeutschland wurde Anschnallen vorne | "
                      "erst [1976](neunzehnhundertsechsundsiebzig) Pflicht. | Ein Bußgeld gab es | ab [1984](neunzehnhundertvierundachtzig)."]),
        ],
    ),
    dict(
        id="kluger-hans", typ="video", thema="psychologie", bild="hans",
        titel="Das Pferd, das angeblich rechnen konnte",
        text="Um 1904 klopfte der Hengst Hans in Berlin die Lösungen von Rechenaufgaben mit dem Huf. Ein Psychologe sah genauer hin: Kannte der Fragesteller die Antwort selbst nicht, lag Hans fast immer falsch. Das Pferd las die Menschen. Bei der richtigen Zahl bewegten sie ganz leicht den Kopf, und nicht einmal sein Besitzer wusste davon.",
        mehr=wiki("Kluger Hans"),
        quelle=("Oskar Pfungst: Clever Hans (Buch von 1911, frei lesbar)", "https://www.gutenberg.org/ebooks/33936"),
        szenen=[
            ("hans", ["Dieses Pferd konnte rechnen. | Zumindest glaubte das | halb Berlin.",
                      "Um [1904](neunzehnhundertvier) führte Wilhelm von Osten | seinen Hengst Hans vor. | "
                      "Man stellte eine Aufgabe, | und Hans klopfte die Antwort | mit dem Huf."]),
            ("hans2", ["Der Psychologe Oskar Pfungst | sah genauer hin.",
                       "Kannte der Fragesteller | die Lösung selbst nicht, | lag Hans fast immer falsch."]),
            ("hans3", ["Das Pferd las die Menschen. | Bei der richtigen Zahl | bewegten sie ganz leicht den Kopf. | "
                      "Dann hörte Hans auf zu klopfen."]),
            ("hans", ["Absicht war das keine. | Nicht einmal sein Besitzer | wusste davon.",
                       "Darum lässt man bei guten Versuchen | oft auch die Prüfer im Dunkeln, | was herauskommen soll."]),
        ],
    ),
    dict(
        id="eliza", typ="fakt", thema="ki", bild="weizenbaum",
        titel="Der erste Chatbot war von 1966. Schon damals wollten Leute mit ihm allein sein.",
        text="Joseph Weizenbaum schrieb am MIT ein Programm namens ELIZA. Es verstand nichts und drehte Sätze nur in Fragen um, wie ein geduldiger Therapeut. Er erzählte später, seine Sekretärin habe ihn nach ein paar Sätzen gebeten, den Raum zu verlassen. Ihn hat das so erschreckt, dass er zu einem der schärfsten Kritiker seines Fachs wurde.",
        mehr=wiki("ELIZA"),
        quelle=("IEEE Spectrum: ELIZA", "https://spectrum.ieee.org/why-people-demanded-privacy-to-confide-in-the-worlds-first-chatbot"),
    ),
    dict(
        id="bertha-benz", typ="video", thema="autos", bild="motorwagen",
        titel="Die erste lange Autofahrt war nicht abgesprochen",
        text="Im August 1888 nahm Bertha Benz den Motorwagen ihres Mannes und fuhr mit ihren zwei Söhnen rund 100 Kilometer von Mannheim nach Pforzheim. Carl Benz wusste nichts davon. Unterwegs ging der Treibstoff aus, und sie kaufte Reinigungsmittel in einer Apotheke. Die Apotheke in Wiesloch gilt seither als erste Tankstelle der Welt.",
        mehr=wiki("Bertha Benz"),
        quelle=("Deutsches Patentamt: Bertha Benz", "https://dpma.de/dpma/veroeffentlichungen/patentefrauen/berthabenz/index.html"),
        szenen=[
            ("motorwagen", ["Die erste Tankstelle der Welt | war eine Apotheke.",
                            "Im August [1888](achtzehnhundertachtundachtzig) nahm Bertha Benz | den Motorwagen ihres Mannes | "
                            "und fuhr mit ihren zwei Söhnen los. | Carl Benz wusste nichts davon."]),
            ("bertha", ["Von Mannheim nach Pforzheim | sind es rund 100 Kilometer. | So weit war noch niemand | mit einem Auto gefahren."]),
            ("apotheke", ["Unterwegs wurde der Treibstoff knapp. | In Wiesloch kaufte sie in der Apotheke | [Ligroin](Ligroïn), "
                          "ein Reinigungsmittel. | Damit lief der Motor weiter."]),
            ("motor", ["Eine verstopfte Leitung | soll sie mit einer Hutnadel | frei gemacht haben."]),
            ("motorwagen", ["Danach war klar: | Mit diesem Ding | kann man wirklich reisen."]),
        ],
    ),
    dict(
        id="kleopatra", typ="frage", thema="geschichte", bild="pyramide",
        titel="Kleopatra starb 30 vor Christus. Was liegt zeitlich näher bei ihr?",
        antworten=["Der Bau der Cheops-Pyramide", "Die Mondlandung"], richtig=1,
        text="Die Mondlandung war rund 2.000 Jahre nach ihrem Tod. Die Cheops-Pyramide stand damals schon etwa 2.500 Jahre. "
             "Für Kleopatra war sie älter, als es Kleopatra heute für uns ist.",
        mehr=wiki("Kleopatra VII."),
        quelle=("WorldAtlas: Cleopatra and the Pyramids", "https://www.worldatlas.com/articles/so-cleopatra-lived-closer-in-time-to-the-first-lunar-landing-than-the-great-pyramids.html"),
    ),
    dict(
        id="schwerelos", typ="video", thema="weltall", bild="iss",
        titel="Warum man auf der Raumstation schwebt",
        text="400 Kilometer über uns zieht die Erde noch mit etwa 90 Prozent ihrer Kraft. Trotzdem schwebt auf der Raumstation alles. Der Grund: Die ganze Station fällt. Sie ist dabei mit rund 28.000 Stundenkilometern so schnell, dass sie ständig an der Erde vorbeifällt, und alles darin fällt gleich schnell mit.",
        mehr=wiki("Schwerelosigkeit"),
        quelle=("NASA: What Is Microgravity?", "https://www.nasa.gov/learning-resources/for-kids-and-students/what-is-microgravity-grades-5-8/"),
        szenen=[
            ("iss", ["Auf der Raumstation | gibt es fast so viel Schwerkraft | wie bei dir daheim.",
                     "Rund 400 Kilometer über uns | zieht die Erde noch | mit etwa 90 Prozent ihrer Kraft."]),
            ("astronaut", ["Trotzdem schweben dort Menschen, | Schrauben und Zahnbürsten."]),
            ("iss2", ["Der Grund: | Die ganze Station fällt.",
                      "Sie ist dabei so schnell, | rund [28.000](achtundzwanzigtausend) Stundenkilometer, | "
                      "dass sie ständig | an der Erde vorbeifällt."]),
            ("astronaut", ["Und weil alles gleich schnell fällt, | drückt niemand auf den Boden.",
                           "Im Aufzug kennst du das. | Fährt er nach unten an, | bist du kurz etwas leichter. | "
                           "Dort oben | hört dieser Moment nicht auf."]),
        ],
    ),
    dict(
        id="tulpen", typ="video", thema="finanzen", bild="tulpe",
        titel="Die Tulpenblase, und was wirklich davon stimmt",
        text="Im Winter 1637 kosteten die teuersten Tulpenzwiebeln in den Niederlanden so viel wie ein Haus. Gehandelt wurde oft nur auf Papier, während die Zwiebel noch in der Erde steckte. Im Februar brachen die Preise ein. Dass das ganze Land daran pleiteging, stimmt aber nicht: Eine Historikerin suchte in den Archiven und fand niemanden, den es ruiniert hat.",
        mehr=wiki("Tulpenmanie"),
        quelle=("Smithsonian Magazine: There Never Was a Real Tulip Fever", "https://www.smithsonianmag.com/history/there-never-was-real-tulip-fever-180964915/"),
        szenen=[
            ("tulpe", ["Für eine einzige Blumenzwiebel | zahlte man so viel | wie für ein Haus.",
                       "Das war in den Niederlanden, | im Winter [1637](sechzehnhundertsiebenunddreißig). | "
                       "Die teuersten Tulpen | kosteten [5.000](fünftausend) Gulden."]),
            ("tulpen_feld", ["Gehandelt wurde oft nur auf Papier. | Die Zwiebel steckte | noch in der Erde.",
                             "Im Februar blieben die Käufer aus, | und die Preise brachen ein."]),
            ("tulpen_satire", ["Bis heute heißt es, | das habe das ganze Land ruiniert.",
                               "Die Historikerin [Anne Goldgar](Anne Goldgar) | hat in den Archiven nachgesehen. | "
                               "Sie fand niemanden, | der deswegen pleiteging."]),
            ("tulpen_wagen", ["Viele der wilden Geschichten | stammen aus Spottschriften von damals."]),
            ("tulpe", ["Die Blase gab es also. | Der große Zusammenbruch danach | ist vor allem eine gute Geschichte."]),
        ],
    ),
    dict(
        id="eiffelturm", typ="fakt", thema="psychologie", bild="eiffel",
        titel="Paris wollte den Eiffelturm erst nicht. Dann sah man ihn jeden Tag.",
        text="1887 protestierten bekannte Künstler in der Zeitung gegen den „unnützen und monströsen“ Turm. Heute ist er das Wahrzeichen der Stadt. Zum Teil steckt vielleicht ein Effekt dahinter, den der Psychologe Robert Zajonc 1968 beschrieb: Was wir oft sehen, mögen wir mit der Zeit lieber, auch ohne neuen Grund. Das klappt mit Liedern, Gesichtern und Logos.",
        mehr=wiki("Eiffelturm"),
        quelle=("Offizielle Seite des Eiffelturms: Der Künstlerprotest", "https://www.toureiffel.paris/en/news/130-years/artists-who-protested-eiffel-tower"),
    ),
    dict(
        id="schachtuerke", typ="video", thema="ki", bild="tuerke",
        titel="Der Schachcomputer von 1770",
        text="Ab 1770 spielte eine Holzfigur mit Turban Schach und gewann fast immer, 1809 sogar gegen Napoleon. Vor jeder Partie wurden die Türen geöffnet, damit alle die Zahnräder sehen konnten. Dahinter versteckte sich ein guter Schachspieler. Amazon hat später einen Dienst nach der Figur benannt, bei dem Menschen Aufgaben für Computer erledigen.",
        mehr=wiki("Schachtürke"),
        quelle=("History: How a Phony 18th-Century Chess Robot Fooled the World", "https://www.history.com/articles/how-a-phony-18th-century-chess-robot-fooled-the-world"),
        szenen=[
            ("tuerke", ["[1770](siebzehnhundertsiebzig) spielte in Wien | eine Maschine Schach. | Und sie gewann.",
                        "Eine Holzfigur mit Turban | saß an einem Kasten voller Zahnräder. | "
                        "Wolfgang von [Kempelen](Kémpelen) | hatte sie für den Hof | von Maria Theresia gebaut."]),
            ("tuerke_offen", ["Vor jeder Partie öffnete er die Türen, | damit alle hineinsehen konnten.",
                              "[1809](achtzehnhundertneun) spielte sogar Napoleon dagegen | und verlor."]),
            ("tuerke_innen", ["Das Geheimnis: | Im Kasten saß ein Mensch. | Ein guter Schachspieler, | gut versteckt hinter den Zahnrädern."]),
            ("tuerke", ["[1854](achtzehnhundertvierundfünfzig) verbrannte die Figur | in Philadelphia.",
                       "Amazon hat später | einen Dienst nach ihr benannt. | Dort erledigen Menschen Aufgaben, | die Computer schlecht können."]),
        ],
    ),
    dict(
        id="venedig", typ="video", thema="welt", bild="venedig",
        titel="Warum Venedig auf Holz steht und nicht verfault",
        text="Der Boden der Lagune ist weicher Schlamm. Also rammte man Baumstämme hinein, dicht an dicht, und baute darauf die Häuser. Pilze, die Holz zersetzen, brauchen Sauerstoff, und den gibt es im nassen Schlamm kaum. Gefährlich wird es nur dort, wo das Holz immer wieder trocken wird.",
        mehr=wiki("Venedig"),
        quelle=("idealista: How Venice was built", "https://www.idealista.it/en/news/lifestyle-in-italy/2025/03/25/214370-how-venice-was-built-the-italian-masterpiece-of-lagoon-engineering"),
        szenen=[
            ("venedig", ["Venedig steht auf Baumstämmen. | Seit Jahrhunderten.",
                         "Der Boden der Lagune ist weicher Schlamm. | Also rammte man Pfähle hinein, | "
                         "aus Eiche, Lärche und Erle, | dicht an dicht."]),
            ("venedig_kanal", ["Darauf kamen Bretter, | dann Stein, | dann die Häuser."]),
            ("rialto", ["Allein unter der Rialtobrücke | sollen es rund [12.000](zwölftausend) sein."]),
            ("venedig_kanal", ["Und warum verfault das nicht? | Pilze, die Holz zersetzen, | brauchen Sauerstoff. | "
                         "Im nassen Schlamm | fehlt er fast ganz.",
                         "Bakterien nagen zwar daran, | aber sehr langsam."]),
            ("venedig", ["Gefährlich wird es nur dort, | wo das Holz immer wieder trocken wird. | Solange es nass bleibt, | hält es."]),
        ],
    ),
    dict(
        id="hammer-feder", typ="duell", thema="weltall", bild="apollo15",
        titel="Fallen schwere Dinge schneller als leichte? Wer hatte recht?",
        antworten=["Aristoteles: Ja, je schwerer, desto schneller", "Galilei: Nein, nur die Luft bremst"], richtig=1,
        text="Galilei. 1971 ließ der Astronaut David Scott am Mond einen Hammer und eine Falkenfeder gleichzeitig fallen. "
             "Dort gibt es keine Luft, und beide kamen zugleich an. Auf der Erde wirkt es oft anders, "
             "weil die Luft eine Feder viel stärker bremst als einen Hammer.",
        mehr=wiki("Apollo 15"),
        quelle=("NASA: The Apollo 15 Hammer-Feather Drop", "https://nssdc.gsfc.nasa.gov/planetary/lunar/apollo_15_feather_drop.html"),
    ),
    dict(
        id="muenzrand", typ="video", thema="finanzen", bild="muenzen",
        titel="Wozu Münzen Rillen am Rand haben",
        text="Früher war eine Silbermünze so viel wert wie das Silber darin. Also schnitten Leute am Rand ein bisschen ab und schmolzen die Späne ein. Bei einem glatten Rand fiel das kaum auf, bei einem gerillten sofort. In England jagte ab 1696 sogar Isaac Newton die Münzfälscher. Heute helfen die Rillen blinden Menschen beim Ertasten.",
        mehr=wiki("Münzrand"),
        quelle=("Royal Mint: The Milled Edge Motif", "https://886.royalmint.com/blogs/the-journal/the-milled-edge-motif"),
        szenen=[
            ("muenzen", ["Die Rillen am Münzrand | sind eine alte Diebstahlsicherung.",
                         "Früher war eine Silbermünze | so viel wert | wie das Silber darin."]),
            ("beschnitten", ["Also schnitten Leute | am Rand ein bisschen ab, | gaben die Münze zum vollen Wert weiter | "
                             "und schmolzen die Späne ein."]),
            ("muenzen", ["Bei einem glatten Rand | fiel das kaum auf. | Bei einem gerillten sofort."]),
            ("newton", ["In England kümmerte sich | ab [1696](sechzehnhundertsechsundneunzig) sogar Isaac Newton darum, | "
                        "als Aufseher der königlichen Münze. | Er ließ Fälscher jagen. | "
                        "Einer von ihnen wurde [1699](sechzehnhundertneunundneunzig) gehängt."]),
            ("muenzen", ["Silber steckt heute | in normalen Münzen keines mehr. | Die Rillen sind geblieben. | "
                         "Blinde Menschen können damit | die Münzen ertasten."]),
        ],
    ),
    dict(
        id="aufzug", typ="video", thema="technik", bild="otis",
        titel="Der Mann, der sein eigenes Seil kappen ließ",
        text="1854 stand Elisha Otis in New York auf einer offenen Aufzugplattform, hoch über dem Publikum, und ließ das Seil kappen. Die Plattform sackte ein paar Zentimeter ab und blieb stehen. Der Trick war eine Feder: Reißt das Seil, drückt sie Haken in die Schienen. Erst damit wurden hohe Häuser sinnvoll, denn vorher musste man zu Fuß hinauf.",
        mehr=wiki("Elisha Graves Otis"),
        quelle=("Guinness World Records: First safety elevator", "https://www.guinnessworldrecords.com/world-records/72451-first-safety-elevator-lift"),
        szenen=[
            ("otis", ["[1854](achtzehnhundertvierundfünfzig) ließ sich ein Mann | hoch über dem Publikum | das Seil durchschneiden.",
                      "[Elisha Otis](Elaischa Otis) stand in New York | auf einer offenen Aufzugplattform. | Ein Helfer kappte das Seil.",
                      "Die Plattform sackte | ein paar Zentimeter ab | und blieb stehen."]),
            ("otis_patent", ["Der Trick war eine Feder. | Solange das Seil zieht, | ist sie gespannt. | "
                             "Reißt es, | springt sie auf | und drückt Haken in die Schienen."]),
            ("haughwout", ["[1857](achtzehnhundertsiebenundfünfzig) bekam ein Kaufhaus am Broadway | den ersten sicheren Aufzug für Personen."]),
            ("newyork", ["Vorher wollte kaum jemand | weit oben wohnen, | denn man musste zu Fuß hinauf. | "
                         "Erst mit dem Aufzug | wurden hohe Häuser sinnvoll."]),
        ],
    ),
    fakt("suedsee", "finanzen", "suedsee",
         "Selbst Isaac Newton verlor an der Börse ein Vermögen.",
         "1720 stieg die Aktie der englischen Südsee-Kompanie in wenigen Monaten von etwa 120 auf 950 Pfund. Im Dezember war sie wieder bei rund 100. Newton soll dabei 20.000 Pfund verloren haben. Der Satz, der ihm dazu zugeschrieben wird: Er könne die Bewegung von Körpern messen, aber nicht die Dummheit der Menschen.",
         "Südseeblase"),
    fakt("inflation", "finanzen", "inflation",
         "1923 klebte man sich Geldscheine als Tapete an die Wand.",
         "Papiergeld war in Deutschland so wenig wert, dass es als Tapete taugte. Im November 1923 kostete ein einziger Dollar 4,2 Billionen Mark. Dann kam die Rentenmark und strich zwölf Nullen: Eine Billion alte Mark war genau eine neue. Schuldner waren ihre Schulden los, Sparer ihr Erspartes.",
         "Deutsche Inflation 1914 bis 1923"),
    fakt("ponzi", "finanzen", "ponzi",
         "50 Prozent Gewinn in 45 Tagen. Tausende glaubten ihm.",
         "Charles Ponzi versprach 1920, mit Antwortscheinen der Post reich zu machen. Das Geld stapelte sich bei ihm in Schubladen und Papierkörben. Für die Summe hätte er 160 Millionen Scheine kaufen müssen, im Umlauf waren aber nur 27.000. In Wahrheit bezahlte er alte Anleger mit dem Geld der neuen. So ein Betrug heißt auf Englisch bis heute „Ponzi scheme“.",
         "Charles Ponzi"),
    fakt("lustig", "finanzen", "lustig",
         "Dieser Mann verkaufte den Eiffelturm. Als Schrott.",
         "1925 gab sich Victor Lustig in Paris als hoher Beamter aus und lud sechs Schrotthändler in ein Luxushotel ein. Der Turm werde abgerissen, sagte er, und das müsse geheim bleiben. Einer zahlte, sogar mit Schmiergeld obendrauf. Der Mann schämte sich danach so sehr, dass er nicht zur Polizei ging. Einen Monat später versuchte es Lustig gleich noch einmal.",
         "Victor Lustig"),
    fakt("steingeld", "finanzen", "steingeld",
         "Auf dieser Insel liegt das Geld am Wegrand, und keiner nimmt es mit.",
         "Die Steinscheiben auf der Pazifikinsel Yap können vier Meter groß sein und über fünf Tonnen wiegen. Wer damit bezahlt, lässt den Stein einfach liegen, und alle merken sich den neuen Besitzer. Sogar Steine, die beim Transport vor der Küste versanken, galten weiter als Geld.",
         "Rai (Währung)"),
    fakt("deepblue", "ki", "deepblue",
         "Er schlug den Schachweltmeister. Danach wurde er zerlegt.",
         "1997 verlor Garri Kasparow einen ganzen Wettkampf gegen den IBM-Computer Deep Blue. Die Maschine prüfte im Schnitt 126 Millionen Stellungen pro Sekunde. Kasparow vermutete, dass Menschen geholfen hatten, und wollte eine Revanche. IBM lehnte ab und nahm den Computer auseinander. Teile davon stehen heute im Museum.",
         "Deep Blue"),
    fakt("alphago", "ki", "alphago",
         "Vier zu eins gegen einen der besten Go-Spieler der Welt.",
         "Beim Brettspiel Go gibt es so viele Möglichkeiten, dass bloßes Durchrechnen nicht reicht. 2016 verlor der Südkoreaner Lee Sedol trotzdem mit 1:4 gegen das Programm AlphaGo. Es hatte aus menschlichen Partien gelernt. Der Nachfolger übte nur gegen sich selbst, war nach drei Tagen stärker und gewann gegen diese Version 100:0.",
         "AlphaGo"),
    fakt("ada", "ki", "ada",
         "Sie schrieb ein Computerprogramm, bevor es Computer gab.",
         "Ada Lovelace war die Tochter des Dichters Lord Byron. 1843 übersetzte sie einen Artikel über eine Rechenmaschine, die nie fertig gebaut wurde, und schrieb Notizen dazu, die doppelt so lang waren wie der Text. Darin steht ein Ablauf, der oft als erstes Programm der Welt gilt. Sie ahnte auch schon, dass so eine Maschine einmal Musik komponieren könnte.",
         "Ada Lovelace"),
    fakt("perzeptron", "ki", "perzeptron",
         "Der Urahn der heutigen KI sah mit 400 Fotozellen.",
         "1957 stellte Frank Rosenblatt das Perzeptron vor, ein künstliches Nervennetz. Gebaut wurde es als echte Maschine, mit 400 lichtempfindlichen Zellen als Auge in einem Raster von 20 mal 20. Sie sollte Bilder unterscheiden lernen, statt feste Regeln zu befolgen. Nach diesem Grundgedanken lernen neuronale Netze bis heute.",
         "Perzeptron"),
    fakt("jamais", "autos", "jamais",
         "Das erste Auto über 100 km/h fuhr elektrisch. 1899.",
         "Der Belgier Camille Jenatzy lieferte sich mit einem französischen Grafen ein Duell um den Rekord, und beide fuhren Elektroautos. Am 29. April 1899 schaffte Jenatzy bei Paris fast 106 Stundenkilometer. Sein Wagen sah aus wie ein Torpedo auf Rädern und hieß „La Jamais Contente“, die nie Zufriedene.",
         "La Jamais Contente"),
    fakt("lohner", "autos", "lohner",
         "Ferdinand Porsche baute um 1900 ein Elektroauto in Wien.",
         "Die Motoren saßen direkt in den Rädern. Gezeigt wurde der Wagen 1900 auf der Weltausstellung in Paris. Ludwig Lohner, der Chef der Wiener Fabrik, wollte Elektromotoren, weil Benziner die Luft „erbarmungslos“ verderben würden. Die Batterien waren das Problem, also baute Porsche noch im selben Jahr ein Hybridauto.",
         "Lohner-Porsche"),
    fakt("scheibenwischer", "autos", "anderson",
         "Den Scheibenwischer wollte ihr niemand abkaufen.",
         "Mary Anderson fuhr im Winter 1902 in New York mit der Straßenbahn. Der Fahrer musste die Scheibe öffnen, um im Eisregen etwas zu sehen. 1903 bekam sie das Patent auf einen Wischer mit Hebel. Eine Firma lehnte ab, weil sie darin kein Geschäft sah. Als das Patent 1920 abgelaufen war, bauten ihn die Autohersteller in Serie ein.",
         "Mary Anderson (Erfinderin)"),
    fakt("modelt", "autos", "modelt",
         "Beim berühmtesten schwarzen Auto gab es zuerst alles außer Schwarz.",
         "„Jede Farbe, solange sie schwarz ist“, soll Henry Ford über das Modell T gesagt haben. In den ersten Jahren stand Schwarz aber gar nicht auf der Liste. Erst ab dem Modelljahr 1914 waren alle Wagen schwarz, weil der Lack billig und haltbar war und eine einzige Lackierstraße reichte. Am Ende wurden es 15 Millionen Stück.",
         "Ford Modell T"),
    fakt("trabant", "autos", "trabant",
         "Die Außenhaut des Trabis bestand zum Teil aus Baumwolle.",
         "Blech war in der DDR knapp. Also presste man Baumwollfasern mit Kunstharz zu Platten und befestigte sie auf einem Stahlgerippe. Das war leicht und rostete nicht. Auf einen neuen Trabant wartete man so lange, dass sich ein mehrere Jahre alter Wagen noch zum Neupreis verkaufen ließ.",
         "Trabant (Pkw)"),
    fakt("klett", "technik", "klett",
         "Diese Erfindung klebte zuerst im Hundefell.",
         "Der Schweizer Ingenieur George de Mestral ging oft mit seinen Hunden spazieren und musste danach Kletten aus dem Fell zupfen. Unter dem Mikroskop sah er winzige elastische Häkchen, die nicht abbrechen. Das baute er nach und meldete 1951 den Klettverschluss zum Patent an. Der Markenname Velcro kommt von Velours und Crochet, also Samt und Haken.",
         "Klettverschluss"),
    fakt("falkirk", "technik", "falkirk",
         "Dieses Riesenrad hebt Schiffe und braucht dafür kaum Strom.",
         "Das Falkirk Wheel in Schottland hebt Boote 24 Meter hoch, samt dem Wasser, in dem sie schwimmen. Pro Dreh braucht es nur etwa 1,5 Kilowattstunden, ungefähr so viel wie ein Föhn in einer Stunde. Beide Gondeln sind nämlich immer gleich schwer: Fährt ein Boot hinein, verdrängt es genau so viel Wasser, wie es selbst wiegt.",
         "Falkirk Wheel"),
    fakt("mikrowelle", "technik", "mikrowelle",
         "Die Mikrowelle verdanken wir einem geschmolzenen Schokoriegel.",
         "Percy Spencer arbeitete 1945 an einem Radargerät, als die Schokolade in seiner Tasche weich wurde. Er verstand sofort, warum, und testete es mit Popcorn. Der zweite Versuch war ein Ei, und das explodierte. Sein erster Mikrowellenherd war fast 1,80 Meter hoch und wog 340 Kilo. Die Schule hatte Spencer nach der siebten Klasse verlassen.",
         "Mikrowellenherd"),
    fakt("antikythera", "technik", "antikythera",
         "Ein Rechner aus Zahnrädern, über 2.000 Jahre alt.",
         "1900 fanden Schwammtaucher vor der griechischen Insel Antikythera ein antikes Schiffswrack. Darin lag ein Klumpen Bronze voller Zahnräder. Das Gerät zeigte den Stand von Sonne und Mond, sagte Finsternisse voraus und kannte sogar die Termine der großen Sportspiele. Das Schiff war zwischen 70 und 60 vor Christus gesunken.",
         "Mechanismus von Antikythera"),
    fakt("concorde", "technik", "concorde",
         "Dieses Flugzeug wurde im Flug 14 Zentimeter länger.",
         "Die Concorde flog so schnell, dass ihr Rumpf heiß wurde und sich ausdehnte. Im Cockpit entstand dabei ein fingerbreiter Spalt, der nach der Landung wieder weg war. Von Paris oder London nach New York brauchte sie rund dreieinhalb Stunden, etwa halb so lang wie heute. Manche feierten damit zweimal Silvester: erst in Paris, dann in New York.",
         "Concorde"),
    fakt("emus", "geschichte", "emus",
         "Australien schickte Soldaten mit Maschinengewehren gegen Vögel.",
         "1932 zertrampelten rund 20.000 Emus die Weizenfelder im Westen Australiens. Die Armee rückte an, verschoss am Anfang sehr viel Munition und traf wenig. Bald schienen einzelne Vögel Wache zu halten und die anderen zu warnen. Am Ende meldete der Major 986 erlegte Emus. Jahre später baute man dann doch lieber einen Zaun.",
         "Emu War"),
    fakt("sansibar", "geschichte", "sansibar",
         "Der kürzeste Krieg der Geschichte dauerte 38 Minuten.",
         "Am 27. August 1896 um 9 Uhr begannen britische Kriegsschiffe, den Palast des Sultans von Sansibar zu beschießen. Um 9:38 Uhr war alles vorbei. Auf der Seite Sansibars gab es rund 300 Tote, bei den Briten einen Verletzten. Der Sultan flüchtete ins deutsche Konsulat. Er war erst zwei Tage davor an die Macht gekommen.",
         "Britisch-Sansibarischer Krieg"),
    fakt("melasse", "geschichte", "melasse",
         "1919 rollte eine neun Meter hohe Welle aus Sirup durch Boston.",
         "In einem Tank lagerten rund neun Millionen Liter Melasse, ein zäher Zuckersirup. Er hatte Baumängel und platzte. Die Welle schoss mit bis zu 50 Stundenkilometern in die Stadt, riss Häuser von den Fundamenten und beschädigte sogar die Hochbahn. 21 Menschen starben, 150 wurden verletzt.",
         "Melassekatastrophe von Boston"),
    fakt("terrakotta", "geschichte", "terrakotta",
         "Bauern wollten einen Brunnen graben und fanden eine Armee.",
         "1974 stießen Bauern in China in vier Metern Tiefe auf Tonscherben. Darunter lag die Terrakotta-Armee, geschätzt knapp 8.000 Figuren, die den ersten Kaiser im Tod bewachen sollten. Sie waren einmal bunt bemalt. Die Grabkammer selbst ist bis heute zu. Im Hügel wurde viel Quecksilber gemessen, und alte Texte erzählen von Flüssen daraus.",
         "Mausoleum Qin Shihuangdis"),
    fakt("oxford", "geschichte", "oxford",
         "Die Uni Oxford ist älter als die Hauptstadt der Azteken.",
         "In Oxford wurde schon um 1096 unterrichtet. Tenochtitlan, die Hauptstadt der Azteken, entstand der Überlieferung nach erst 1325. Als dort die ersten Tempel gebaut wurden, stritten in Oxford also schon seit mehr als 200 Jahren Studenten mit ihren Lehrern. Wir stellen uns das meistens genau umgekehrt vor.",
         "University of Oxford"),
    fakt("tanzwut", "geschichte", "tanzwut",
         "1518 tanzten Menschen in Straßburg, bis sie umfielen.",
         "Ganze Gruppen tanzten wie willenlos, bis sie erschöpft oder verletzt zusammenbrachen. Es war nicht das erste Mal: Große Ausbrüche gab es auch 1374 am Rhein und 1463 in der Eifel. Heute vermuten viele Forscher eine Massenhysterie. Ganz geklärt ist es nicht.",
         "Tanzwut"),
    fakt("gage", "psychologie", "gage",
         "Eine Eisenstange flog durch seinen Kopf. Er konnte davon erzählen.",
         "1848 ging bei Phineas Gage eine Sprengung schief. Eine über einen Meter lange Stange schoss unter dem Wangenknochen hinein und oben wieder hinaus. Er blieb bei Bewusstsein und lebte noch elf Jahre. Danach soll er aber ein anderer Mensch gewesen sein. Für die Forschung war das ein früher Hinweis, dass Persönlichkeit im Gehirn sitzt.",
         "Phineas Gage"),
    fakt("pawlow", "psychologie", "pawlow",
         "Diese Hunde sabberten beim Klang einer Glocke.",
         "Iwan Pawlow erforschte eigentlich die Verdauung. Dabei fiel ihm auf, dass seinen Hunden schon bei den Schritten ihres Besitzers das Wasser im Maul zusammenlief, ganz ohne Futter. Also ließ er vor dem Füttern immer einen Ton erklingen, und bald reichte der Ton allein. Fachleute nennen das klassische Konditionierung.",
         "Pawlowscher Hund"),
    fakt("gesichter", "psychologie", "stecker",
         "Du siehst hier Gesichter. Es sind aber nur Stecker und Dosen.",
         "Unser Gehirn sucht ständig nach Gesichtern und findet sie auch dort, wo keine sind: in Wolken, Autos und Steckdosen. Der Fachbegriff heißt Pareidolie. Anders als eine Halluzination verschwindet das Gesicht nicht, wenn du genau weißt, dass es keines ist. Schau noch einmal hin.",
         "Pareidolie"),
    fakt("gesichtsblind", "psychologie", "kreuzung",
         "Manche Menschen erkennen niemanden am Gesicht.",
         "Sie sehen Augen, Nase und Mund ganz normal, können das Gesicht aber keiner Person zuordnen. Das heißt Gesichtsblindheit und ist meistens angeboren. In einer Untersuchung in Münster traf es 17 von 689 Schülern und Studenten. Viele helfen sich mit Stimme, Gang und Kleidung.",
         "Prosopagnosie"),
    fakt("olympus", "weltall", "olympus",
         "Der höchste Berg im Sonnensystem steht auf dem Mars.",
         "Olympus Mons ist rund zweieinhalb Mal so hoch wie der Mount Everest und fast 600 Kilometer breit. Oben wärst du trotzdem enttäuscht: Der Vulkan steigt so flach an, dass du kaum merken würdest, dass du auf einem Berg stehst. 1971 ragte er aus einem Staubsturm heraus, der den ganzen Planeten verhüllte.",
         "Olympus Mons"),
    fakt("goldplatte", "weltall", "goldplatte",
         "Weit hinter Pluto fliegt eine Schallplatte mit Chuck Berry.",
         "1977 schickte die NASA zwei Raumsonden los, jede mit einer vergoldeten Platte an Bord. Darauf sind Grüße in 55 Sprachen und 90 Minuten Musik, von Mozart bis Chuck Berry. Auf der Hülle steht eine Anleitung zum Abspielen, falls sie jemand findet. Halten sollen die Platten rund 500 Millionen Jahre.",
         "Voyager Golden Record"),
    fakt("pluto", "weltall", "pluto",
         "Den Namen Pluto hat sich ein elfjähriges Mädchen ausgedacht.",
         "Venetia Burney aus Oxford mochte alte Sagen und schlug 1930 den Gott der Unterwelt vor. Für eine Runde um die Sonne braucht Pluto fast 248 Jahre. Seit seiner Entdeckung hat er also noch keine einzige geschafft. Ein Planet war er dabei nur 76 Jahre lang, seit 2006 gilt er als Zwergplanet.",
         "Pluto"),
    fakt("saturn", "weltall", "saturn",
         "Saturn ist leichter als Wasser.",
         "Er ist nach Jupiter der zweitgrößte Planet und wiegt so viel wie 95 Erden. Trotzdem bringt ein Liter Saturn im Durchschnitt nur rund 700 Gramm auf die Waage, ein Liter Wasser dagegen ein Kilo. Er besteht nämlich vor allem aus Wasserstoff und Helium. Kein anderer Planet im Sonnensystem ist so locker gebaut.",
         "Saturn (Planet)"),
    fakt("fleck", "weltall", "jupiter",
         "Dieser Sturm tobt seit mindestens 1878. Er ist größer als die Erde.",
         "Der Große Rote Fleck auf dem Jupiter ist etwa eineinhalb Mal so breit wie die Erde. An seinem Rand bläst es mit bis zu 680 Stundenkilometern, in der Mitte ist es fast windstill. Einen Fleck sah man dort schon im 17. Jahrhundert. Ob das derselbe Sturm war, ist umstritten.",
         "Großer Roter Fleck"),
    fakt("enceladus", "weltall", "enceladus",
         "Dieser Mond spuckt Wasser ins All.",
         "Enceladus kreist um den Saturn und ist von Eis bedeckt. Er wirft 99 Prozent des Sonnenlichts zurück, mehr als frischer Schnee. Am Südpol schießen riesige Fontänen aus Eiskristallen heraus, denn unter der Kruste liegt ein Meer. Darin könnte es heiße Quellen geben, ähnlich wie am Grund unserer Ozeane. Darum sucht man dort nach Leben.",
         "Enceladus (Mond)"),
    fakt("axolotl", "welt", "axolotl",
         "Verliert er ein Bein, wächst ihm einfach ein neues.",
         "Der Axolotl kann Beine, Organe und sogar Teile von Gehirn und Herz nachwachsen lassen, meist ohne Fehler. Und er wird nie richtig erwachsen: Er bleibt sein Leben lang eine Larve mit Kiemen und bekommt trotzdem Junge. In freier Natur gibt es ihn nur bei Mexiko-Stadt, und dort ist er fast verschwunden.",
         "Axolotl"),
    fakt("pando", "welt", "pando",
         "Dieser Wald ist ein einziger Baum.",
         "In Utah stehen etwa 47.000 Stämme, die alle an derselben Wurzel hängen. Das Ganze heißt Pando, lateinisch für „ich breite mich aus“, und wiegt geschätzt 6.000 Tonnen. Ein einzelner Stamm wird selten älter als 130 Jahre. Der Baum als Ganzes ist viele tausend Jahre alt, wie viele genau, ist umstritten.",
         "Pando (Baum)"),
    fakt("totesmeer", "welt", "totesmeer",
         "Im Toten Meer kannst du liegen und Zeitung lesen.",
         "Das Wasser hat im Schnitt 28 Prozent Salz, das Mittelmeer nicht einmal vier. Dadurch ist es so schwer, dass es dich trägt. Kein See der Erde liegt tiefer: mehr als 400 Meter unter dem Meeresspiegel. Und er schrumpft. Der Wasserstand sinkt jedes Jahr um etwa einen Meter, weil der Jordan vorher schon angezapft wird.",
         "Totes Meer"),
    fakt("uyuni", "welt", "uyuni",
         "Diese Fläche ist fast so groß wie Oberösterreich und besteht aus Salz.",
         "Der Salar de Uyuni in Bolivien ist der Rest eines Sees, der vor mehr als 10.000 Jahren austrocknete. Mit über 10.000 Quadratkilometern ist er die größte Salzpfanne der Erde. In der Regenzeit steht stellenweise Wasser darauf, und Flamingos kommen zum Brüten. Darunter liegt einer der größten Lithiumvorräte der Welt, der Stoff für unsere Akkus.",
         "Salar de Uyuni"),
    fakt("baarle", "welt", "baarle",
         "Hier läuft die Staatsgrenze mitten durch den Ort.",
         "In Baarle liegen Stücke von Belgien in den Niederlanden, und in manchen davon liegen wieder Stücke der Niederlande. Darum gibt es fast alles doppelt: zwei Bürgermeister, zwei Polizeiwachen, zwei Stromnetze. Nur die Feuerwehr hat man 2008 zusammengelegt. 1995 wurde die Grenze auf den Zentimeter genau neu vermessen.",
         "Baarle"),
    fakt("sokotra", "welt", "sokotra",
         "Aus diesem Baum fließt Drachenblut.",
         "So heißt das Harz der Drachenbäume auf der Insel Sokotra, die zum Jemen gehört. Verwendet wird es für Naturheilmittel und Weihrauch. Die Insel ist so abgelegen, dass sich dort viele Tiere und Pflanzen entwickelt haben, die es sonst nirgends gibt. Die Baumart gilt als Überbleibsel aus der Zeit der Dinosaurier.",
         "Sokotra"),
    fakt("kaenguru", "welt", "kaenguru",
         "Ein Känguru kann drei Kinder gleichzeitig haben, jedes in einem anderen Alter.",
         "Eines hüpft schon neben ihr her, eines sitzt im Beutel, und eines wartet als winziger Embryo im Bauch. Dieser macht einfach Pause, bis der Beutel frei wird. Rote Riesenkängurus springen bis zu neun Meter weit und schaffen über 60 Stundenkilometer. Der Schwanz hält sie dabei im Gleichgewicht.",
         "Rotes Riesenkänguru"),
    fakt("nauru", "welt", "nauru",
         "Diese Insel war steinreich, und dann war der Boden weg.",
         "Nauru im Pazifik war fast ganz von Phosphat bedeckt, einem begehrten Dünger. Nach 1970 war das Land pro Kopf das zweitreichste der Welt. Der Staat kaufte eine Fluglinie und bezahlte sogar ein Musical in London, das sofort durchfiel. Als das Phosphat weniger wurde, war auch das Geld weg. Geblieben sind Felszacken im Inselinneren.",
         "Nauru"),
]
