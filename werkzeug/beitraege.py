"""Alle Beiträge der Testversion.

In den Videotexten trennt | die Untertitel. [gezeigt](gesprochen) hilft der
Stimme bei Zahlen und fremden Namen. Jede Szene ist (Bild, [Sätze]).
"""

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

W = "https://de.wikipedia.org/wiki/"

BEITRAEGE = [
    dict(
        id="sommerpalast", typ="fakt", thema="geschichte", bild="palast",
        titel="Das Geld war für Kriegsschiffe gedacht. Gebaut wurde ein Palast.",
        text="Kaiserin Cixi ließ ab den 1880ern den Sommerpalast in Peking herrichten. Bezahlt hat "
             "zum Teil die Marine, deren Geld dafür umgeleitet wurde. Wie viel es war, ist bis heute umstritten. "
             "1894 kam der Krieg gegen Japan, und Chinas wichtigste Flotte ging dabei unter. "
             "Im Park liegt noch immer ein Schiff: Es ist aus Stein und kann nicht fahren.",
        quelle=("Wikipedia: Marble Boat", "https://en.wikipedia.org/wiki/Marble_Boat"),
    ),
    dict(
        id="espresso", typ="fakt", thema="technik", bild="espresso",
        titel="In der Espressomaschine herrscht ein Druck wie 90 Meter unter Wasser.",
        text="Rund 9 bar pressen das heiße Wasser durch das Kaffeemehl. Alle zehn Meter Wassertiefe "
             "bringen etwa ein bar dazu, daher die 90 Meter. Die frühen Maschinen arbeiteten mit Dampf und "
             "schafften nur etwa 1,5 bar. Erst der Hebel von Achille Gaggia brachte ab 1948 genug Druck für die "
             "Schaumschicht, die heute jeder erwartet: die Crema.",
        quelle=("Gaggia: Firmengeschichte", "https://www.gaggia.com/our-history/"),
    ),
    dict(
        id="raketen-osten", typ="video", thema="weltall", bild="rakete",
        titel="Warum Raketen meistens Richtung Osten starten",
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
        quelle=("NASA Earth Observatory: Yesterday and Tomorrow Islands", "https://science.nasa.gov/earth/earth-observatory/yesterday-and-tomorrow-islands-91638/"),
    ),
    dict(
        id="vasa", typ="video", thema="geschichte", bild="vasa",
        titel="Das Kriegsschiff, das im Hafen unterging",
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
        quelle=("NASA Space Place: All About Venus", "https://spaceplace.nasa.gov/all-about-venus/"),
    ),
    dict(
        id="dreipunktgurt", typ="video", thema="autos", bild="gurt",
        titel="Volvo hat dieses Patent einfach freigegeben",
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
        text="Joseph Weizenbaum schrieb am MIT ein Programm namens ELIZA. Es verstand nichts und drehte Sätze nur in Fragen um, "
             "so wie ein geduldiger Therapeut. Weizenbaum erzählte später, seine Sekretärin habe ihn nach ein paar Sätzen gebeten, "
             "den Raum zu verlassen. Dabei hatte sie monatelang zugesehen, wie das Programm entstand. "
             "Ihn hat das so erschreckt, dass er zu einem der schärfsten Kritiker seines Fachs wurde.",
        quelle=("IEEE Spectrum: ELIZA", "https://spectrum.ieee.org/why-people-demanded-privacy-to-confide-in-the-worlds-first-chatbot"),
    ),
    dict(
        id="bertha-benz", typ="video", thema="autos", bild="motorwagen",
        titel="Die erste lange Autofahrt war nicht abgesprochen",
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
        quelle=("WorldAtlas: Cleopatra and the Pyramids", "https://www.worldatlas.com/articles/so-cleopatra-lived-closer-in-time-to-the-first-lunar-landing-than-the-great-pyramids.html"),
    ),
    dict(
        id="schwerelos", typ="video", thema="weltall", bild="iss",
        titel="Warum man auf der Raumstation schwebt",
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
            ("tulpen_satire", ["Viele der wilden Geschichten | stammen aus Spottschriften von damals."]),
            ("tulpe", ["Die Blase gab es also. | Der große Zusammenbruch danach | ist vor allem eine gute Geschichte."]),
        ],
    ),
    dict(
        id="eiffelturm", typ="fakt", thema="psychologie", bild="eiffel",
        titel="Paris wollte den Eiffelturm erst nicht. Dann sah man ihn jeden Tag.",
        text="1887 protestierten bekannte Künstler in der Zeitung gegen den „unnützen und monströsen“ Turm. Heute ist er das Wahrzeichen der Stadt. "
             "Ein Teil davon lässt sich vielleicht mit einem Effekt erklären, den der Psychologe Robert Zajonc 1968 beschrieb: "
             "Was wir oft sehen, mögen wir mit der Zeit lieber, auch ohne neuen Grund. Das klappt mit Liedern, Gesichtern und Logos. "
             "Wer etwas von Anfang an gar nicht ausstehen kann, gewöhnt sich aber nicht unbedingt daran.",
        quelle=("Offizielle Seite des Eiffelturms: Der Künstlerprotest", "https://www.toureiffel.paris/en/news/130-years/artists-who-protested-eiffel-tower"),
    ),
    dict(
        id="schachtuerke", typ="video", thema="ki", bild="tuerke",
        titel="Der Schachcomputer von 1770",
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
        quelle=("NASA: The Apollo 15 Hammer-Feather Drop", "https://nssdc.gsfc.nasa.gov/planetary/lunar/apollo_15_feather_drop.html"),
    ),
    dict(
        id="muenzrand", typ="video", thema="finanzen", bild="muenzen",
        titel="Wozu Münzen Rillen am Rand haben",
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
]
