# AUFTRAG AN DICH (Terminal-Agent)

Mach die Waren im Blender-Discounter „PREISNORD“ **realistischer**. Diese Datei ergänzt Teil 3 (`build_products()` aus `docs/blender-nord-3-produkte.md`). Sie ändert keine Lage im Laden, nur Aussehen, Form und Aufbau der Ware.
1. Ergänze in `build_preisnord.py` eine Funktion `refine_products()` und rufe sie direkt nach `build_products()` auf. Sie ändert nur die **Vorlagen** in `N_PRODUCT_TEMPLATES` (alle Duplikate ändern sich dadurch mit) und die Trays, Preisschilder und Belegung.
2. Wo diese Datei einer Angabe in Teil 3 widerspricht, gilt **diese Datei**.
3. Ausführen mit `blender --background --python build_preisnord.py`, `.blend` speichern. Kontrollbilder wie in Teil 3, zusätzlich 4 Nahaufnahmen (Brennweite 50 mm, 0,8 m vor dem Regal, Augenhöhe 1,6): `nord_nah_milch.png` (rechte Wand Modul K&M 1), `nord_nah_chips.png` (D1-O Mod. 5), `nord_nah_wurst.png` (Rückwand Wurst Mod. 1), `nord_nah_getraenke.png` (Palettenblock E, W-Seite).
4. Abnahme in Abschnitt 9 prüfen.

**Regeln (wie bisher):**
- Nur die erfundenen Namen aus Teil 3 Abschnitt 1. Keine echten Logos, keine echten Markennamen, keine Fotos als Textur. Die Packungen sollen dem Vorbild in **Form, Farbaufteilung und Bildaufbau** ähneln, nicht im Logo.
- **Leistung bleibt Pflicht:** eine Ware höchstens 300 Dreiecke (Ausnahme Flaschen und Beutel: 500), Modifier nur auf der Vorlage anwenden, Duplikate ohne Modifier, Etiketten im Texture-Atlas. Details kommen über **Texturen** (Normal-, Roughness-Map), nicht über Polygone.

**Hinweis:** Abschnitt 4 beruht auf Produktfotos aus Aldi-Nord-Filialen (36 Produkte angesehen, Zeile mit ✓). Zeilen mit ° sind weiterhin **nicht am Foto geprüft** und nur aus dem allgemeinen Bild abgeleitet. Alle Maße und Hex-Werte sind **geschätzt** (Fotos ohne Maßstab, Farben vom Licht verfälscht).

---

## 1. Was Ware im Spiel unecht aussehen lässt (und die Abhilfe)

| Problem | Abhilfe in Blender |
|---|---|
| Kanten messerscharf | Auf jeder Vorlage **Bevel** (Kartons 2 mm, 1 Segment; Becher-Rand 1,5 mm; Dosen-Falz 2 mm, 2 Segmente), dann Apply. Zusätzlich im Material `Bevel`-Node (Radius 0,002) in den Normal-Eingang, das kostet keine Dreiecke |
| Alles gleich glänzend | Roughness je Material: Karton matt 0,85, Papier-Etikett 0,6, bedruckter Karton lackiert 0,45, Folie 0,15, PET 0,05, Glas 0,02, Dose Metall 0,25 (Metallic 1), Kunststoffbecher 0,35. **Roughness-Map** mit leichtem Rauschen (Noise Texture, Scale 80, Stärke ±0,05) |
| Folien wirken wie Pappe | Folie als eigene Hülle 1 mm über der Ware: Principled, Transmission 0,9, Roughness 0,12, IOR 1,5, Normal-Map mit Falten (Musgrave/Wave, Stärke 0,15). Im Viewport Alpha Blend |
| Beutel sind Kisten | Beutel aus Würfel mit 2× Subdivision, dann **Cast** (Sphere, 0,35) und **Displace** (Cloud-Textur, Stärke 4 mm), oben und unten eine flache **Siegelnaht** 1 cm mit Zick-Zack-Rand (Alpha), Apply, danach Decimate auf ≤ 500 Dreiecke |
| Etiketten kleben exakt | Etikett auf Flaschen und Dosen als eigener Ring 0,3 mm über dem Körper, Naht hinten sichtbar (2 mm Überlappung). Auf Beuteln Etikett-Textur mit dem Beutel verformen (UV vor dem Displace setzen) |
| Regale wie aus dem Katalog | **Unordnung:** Drehung ±3° (Z), Versatz ±1 cm nach vorn/hinten, in 15 % der Spalten die erste Ware fehlt, in 5 % liegt eine Ware umgekippt oder steht verkehrt herum. Beutel und Tüten zusätzlich ±4° um X |
| Farben zu satt | Etikett-Farben im Atlas um 10 % entsättigen, Weiß nie reines #FFFFFF, sondern #F4F2EE. Szene in **AgX** (Color Management, Look „Medium Contrast“) |
| Texte unlesbar oder zu scharf | Etikett-Auflösung: 256 × 256 px normal, **512 × 512 px** für Waren in Augenhöhe (Böden 1,15 und 1,50) und für alles in Abschnitt 4 mit ✓. Mipmaps an |

## 2. Umkarton und Tray (prägt das Bild bei diesem Discounter)
- Auf den Fotos steht fast jede Ware im **offenen Pappkarton** direkt im Regal oder auf dem Boden des Regals; Kartons sind oft **rot oder blau bedruckt** mit dem Produktnamen in großen weißen Buchstaben (Chips, Spaghetti, Eintopf).
- `NP_Tray` neu: Wellpappe-Textur (Kanten mit sichtbarer Welle: Normal-Map, 3 mm Wellen), Oberseite der Seitenwände leicht ausgefranst (Alpha-Zacken 2 mm). Vorderwand **schräg abgerissen** (Höhe links 6 cm, rechts 3 cm).
- **Display-Karton** `NP_Tray_Print` (neu): wie Tray, aber Vorderwand 10 cm hoch und bedruckt: rote (#C8102E) oder blaue (#1F4E9E) Fläche mit dem Warennamen in Weiß. Einsetzen bei Chips/Stapelchips (rot), Spaghetti (blau), Eintopf-Dosen (rot), Kekse (blau).
- **Hohe Lage auf dem Regalboden:** Kartons wie Cornflakes und Kaffee stehen im Tray **bis zu 2 Lagen hoch** übereinander, oben 1 Lage halb leer.

## 3. Preisschilder und Regalkante
- Auf den Fotos sind Preisschilder **weiß** mit schwarzer Schrift und großem Preis (z. B. „3.59“) **und** in anderen Filialen/Fotos **gelb** (#F7D417) mit schwarzer Schrift. Lösung: normale Ware weiß, **Preissenkungen und Aktion gelb**. Welche Farbe heute Standard ist, ist **nicht geklärt**.
- Schild 10 × 4 cm, oben ein kleiner Produktname (Graufläche), rechts groß der Preis. Ein Schild je Sorte, nicht je Ware.
- Über Aktionsware ein **rotes Schild** über die ganze Fachbreite (z. B. „WIENER WÜRSTCHEN 2.49“ in Weiß auf Rot), 3 cm hoch an der Oberkante des Fachs.
- Regalkante: Teil 2 sagt blau. Auf den Produktfotos sind die Leisten teils **dunkelgrau/schwarz**. Blau bleibt (Fabians Referenzbild), aber 30 % der Gondeln dürfen dunkelgraue Leisten (#2E3033) haben, falls Fabian das will: im Skript als Schalter `PRICE_RAIL_COLOR`.

---

## 4. Ware nach Foto korrigieren (ersetzt Design-Spalte in Teil 3)

Zeichen: **✓** = Vorbild am Foto angesehen. **°** = nicht am Foto geprüft.

### 4.1 Käse & Milch
| Ware (Teil 3) | Neu: Form / Maß | Neu: Design |
|---|---|---|
| ✓ **MILVANO** Frische Vollmilch 1 l | Giebelkarton 7 × 7 × 23, Schraubkappe oben auf dem Giebel (Ø 3,5, blau) | **Weiß**, unten breite **grüne Wiese** (#6FA63A) mit 3 schwarz-weißen Kühen, oben ein **rotes Rechteck-Logo** (#D3121C, weiße Schrift „MILVANO“), darunter blaue Schreibschrift „Frische Vollmilch“. Fettarm: gleiche Form, Schrift hellblau |
| ✓ **MILVANO** H-Milch 1 l | Quaderkarton 7 × 7 × 19,5, flache Oberseite, Kappe Ø 3 an der Ecke | **Ganz blau** (#1F5FB0), rotes Rechteck-Logo oben, große weiße Schrift „Vollmilch“, kleines Glas-Bild. Fettarm hellblau |
| ✓ **MILVANO** Butter 250 g | Box 12 × 6,5 × 3,5, gefaltete Enden | **Hellblau** (#9CCBEA) mit weißem Mittelfeld, rotes Rechteck-Logo, dunkelblaue Schrift „Butter“, Bild gelber Butterlocken |
| ✓ **MILVANO** Schlagsahne 500 g | **PET-Flasche** Ø 7 × 22 mit weißer Kappe (ersetzt den Becher) | Inhalt weiß-creme, **dunkelblaues Etikett** (#1B2C5A) mit weißer Schrift, rotes Logo |
| ✓ **MILVANO** Crème fraîche 200 g (neu) | Becher Ø 8 × 7, Deckel weiß | Weiß-blau, **dunkelblaues Band** mit weißer Schrift. Stehen in einem dunkelblauen Display-Karton mit weißer Aufschrift |
| ✓ **GRÜNGUT Bio** Landmilch 1 l (neu) | Giebelkarton wie Milch | **Weiß-hellgrün**, oben grünes Quadrat-Logo, große hellgrüne Schrift „Land Milch“ über 2 Zeilen, unten grüne Halme |
| ✓ **GRÜNGUT Bio** Fruchtjoghurt (neu) | Becher Ø 9 × 7, 4er-Träger aus grünem Karton | Becher weiß, Fruchtbild groß, grünes Band |
| ° **KÄSEGLOCKE** Gouda, Raclette, Camembert | wie Teil 3 | wie Teil 3 |
| ✓ Brie-Spitze (neu, Name **VAL DE BRIE**) | Keil-Schachtel 18 × 9 × 4 | Weiß-blau mit rotem Rand, Brie-Bild. Steht in einem **gelben Display-Karton** mit rotem Querbalken |
| ✓ Eier 10 St. | Karton aus **grauem Eierpappe-Guss** 24 × 11 × 7 mit Höckern (Normal-Map), Banderole oben | Banderole **orange-rot** (#E85A1E) mit weißer Schrift, Bodenhaltung; Freiland grün. Stehen in einem Karton-Tray |

### 4.2 Wurst und Fleisch
| Ware | Neu: Form / Maß | Neu: Design |
|---|---|---|
| ✓ **GUT VIER LINDEN** Wiener Würstchen 8 × 50 g | Folienpack 22 × 11 × 3, Würstchen als 8 Zylinder (Ø 2,2 × 20) im Sichtfenster | **Grün-hellgrün** (#2F7D32 / #A6CE39), große helle Schrift, Würstchen orange-braun. Steht im **grünen Display-Karton**, darüber rotes Aktionsschild |
| ✓ **GRÜNGUT Bio** Lyoner/Schinken (neu) | Flachpack 20 × 14 × 1,2, **durchsichtig**, Scheiben rosa (#E7A3A0) mit Glanz | Kleines weißes Etikett oben links, **hellgrünes Feld** mit grünem Quadrat-Logo und schwarzer Handschrift-Schrift |
| ✓ **GRÜNGUT Bio** Hackfleisch (neu) | Schale 19 × 13 × 4, Siegelfolie glänzend | Hack rot (#B83A3A) mit Displace-Struktur, weiß-grünes Etikett oben. Liegt in einem **Drahtkorb-Einsatz** im Kühlregal |
| ° **MEIN FLEISCHERHOF**, **HOFGEFLÜGEL**, Fondue-/Raclette-Platten | wie Teil 3 | wie Teil 3 |

### 4.3 Fisch und Feinkost
| Ware | Neu: Form / Maß | Neu: Design |
|---|---|---|
| ✓ **GOLDEN MAREA** Lachsfilet 2 St. | **Skin-Pack**: schwarzer Karton 20 × 14 × 0,5, Fisch darauf als flache Form 15 × 9 × 2,5, Folie eng darüber (Shrinkwrap-Modifier, Apply) | Lachs orange (#F08A4B) mit weißen Linien, Kartonrand **dunkelblau** mit goldenem Schriftzug |
| ✓ **WONNEBERG** Kartoffelsalat | **Runder Becher** Ø 13 × 9 mit **gelbem Deckel** (Ø 13,5, #F2C200), Becher durchsichtig, Inhalt sichtbar (hellgelb mit grünen Punkten) | Etikett auf dem Deckel weiß-gelb, Bildchen Schüssel. Nudelsalat gleiche Form, Deckel gelb, Inhalt gelb mit roten Punkten |
| ✓ **WONNEBERG** Fleischsalat | Runder Becher Ø 11 × 8, Deckel durchsichtig | **Rotes Etikett** (#C8202A) mit weißer Schrift auf dem Deckel, Inhalt rosa-weiß |
| ° **MÖWENKLIFF** Matjes, Heringssalat | wie Teil 3 | wie Teil 3 |

### 4.4 Tiefkühl
| Ware | Neu: Form / Maß | Neu: Design |
|---|---|---|
| ✓ **ALL YEARS** Pfannengemüse 750 g | Beutel 24 × 6 × 32, Beutel-Regeln aus Abschnitt 1, **Raureif**: Normal-Map mit feinen Körnern, leicht weißlich (Mix 10 % Weiß) | Oben **grünes Feld** mit weißer Schrift, unten großes Foto-artiges Gemüsebild (rot, gelb, grün), weißer Rand |
| ✓ **PIZZORRO** Steinofen-Pizza **2er-Pack** | Karton **30 × 30 × 7** (2 Pizzen) | **Creme-weiß** (#F1E9DA), oben roter Schriftzug „PIZZA STEINOFEN“ in Serifen, darunter rotes Band „SPECIALE“, große Pizza im Bild über 70 % der Fläche. (Teil 3 sagte Schwarz: falsch) |
| ✓ **GOLDEN MAREA** Seelachs-Filets in Knusperpanade | Beutel 22 × 5 × 30 | **Weiß-blau**, dunkelblaue Schrift, Fischstücke goldgelb panniert im Bild |
| ✓ **MUCCINO** Premium-Eis 1 l | **Rechteckige Schale** 18 × 12 × 9 mit klarem Deckel | Deckel creme-weiß mit **rotem Rundlogo**, Seiten dunkelbraun-rot bedruckt, Eis sichtbar (creme mit Stücken) |
| ° Party-Snacks, Kräuterbaguette, Pommes | wie Teil 3 | wie Teil 3 |

### 4.5 Süßwaren und Snacks
| Ware | Neu: Form / Maß | Neu: Design |
|---|---|---|
| ✓ **CHOCAMOUR** Alpenmilch 100 g | Tafel 17 × 1 × 8 | **Hellblau-dunkelblau** (Blau-Verlauf #2B5FB0→#9CCBEA), weiße Schreibschrift über die ganze Breite „Alpenmilch“, kleine Marke oben links, Bergsilhouette weiß, Schokostücke + Milchglas. Andere Sorten: Haselnuss = dunkelbraun-gold, Rahm-Mandel 200 g = 21 × 1,5 × 10 rot |
| ✓ **MOSBERG ROT** Edel-Bitter 125 g | Box 18 × 1,3 × 8 | **Schwarz**, Name in **goldener Antiqua senkrecht** rechts, links ein Feld **rot** mit Schokostück, goldene Kante |
| ✓ **MOSBERG ROT** Pralinen | **Achteckige Schachtel** Ø 21 × 5 (8 Segmente) | **Rot** (#B01E23) mit goldenem Rand und goldener Schrift, Pralinen-Bild |
| ✓ **BISCOTELLO** Schoko-Duo 125 g | Pack 20 × 6 × 5 | **Blau** (#1F4E9E), weißes Mittelband, **rotes ovales Logo-Feld**, Bild Kekse halb Schoko + Milchkanne |
| ✓ **SUNNY CRUNCH** Stapelchips (neu) | **Röhre** Ø 7,5 × 23, Metall-Deckel, Kunststoffkappe oben | Sour Cream = **grün** (#3E8E3A), Paprika = **rot**; Marke oben in kleinem gelb-roten Sonnen-Logo, groß „chips“ in weißer Schreibschrift. Stehen in einem **roten Display-Karton** „STAPEL-CHIPS“ |
| ✓ **SUNNY CRUNCH** Kartoffel-Ringe 100 g (neu) | Röhre Ø 7,5 × 16 | **Rot-orange**, gelbe Schrift „KARTOFFEL-RINGE“, roter Display-Karton |
| ° Chips-Tüten, Flips, Fruchtgummi, Lebkuchen | wie Teil 3 | wie Teil 3 |

### 4.6 Frühstück
| Ware | Neu: Form / Maß | Neu: Design |
|---|---|---|
| ✓ **KNUSPERLINO** Cornflakes | Karton 19 × 7 × 28 | **Gelb** (#F4C21B) mit **blauem** Band und weißer Schrift, Schale mit Flakes. Stehen als **Kartonturm im Tray auf dem untersten Boden** (3 Reihen hoch) |
| ✓ **BARISTELLO** Kaffee 500 g | **Karton-Box** 12 × 8 × 18 statt Vakuumziegel (Vorbild-Sorte „Gold“ ist eine Faltschachtel) | **Gold-orange Verlauf** (#E6A33A→#C9781E), Kaffeetasse mit Bohnen im Bild, Marke in dunkelbraunem Balken unten. Die schwarze Variante aus Teil 3 bleibt als zweite Sorte („Crema“) |
| ✓ **KONFIHOF** Erdbeer-Konfitüre 450 g | Glas Ø 8 × 11,5, **Deckel rot mit goldener Kante** (statt kariert) | Etikett **rot** rundum, weißes geschwungenes Band mit „ERDBEER“, Erdbeeren im Bild, Glas zeigt dunkelrote Füllung |
| ✓ **KENSINGWELL** Tee (Kräuter) | Box 14 × 7 × 7 | **Weiß-hellblau Verlauf**, Blüten-Bild (Kamille gelb-weiß), Schrift blau. Schwarztee bleibt grün-gold ° |
| ° **NOUGATI**, Honig, Kakao | wie Teil 3 | wie Teil 3 |

### 4.7 Backwaren
| Ware | Neu: Form / Maß | Neu: Design |
|---|---|---|
| ✓ **GOLDHALM** Sandwich-Toast 750 g | Beutel 12 × 12 × 34 liegend, Knoten mit Clip | Durchsichtig, Brot sichtbar (braun, Scheiben als Linien-Normal-Map), **weiß-gelbes Banner** quer mit **blauer** Schrift „SANDWICH TOAST“ und grünem Vollkorn-Feld |
| ✓ Berliner 6 St. (abgepackt, neu) | **Klarsicht-Schale** 26 × 17 × 7 mit 6 Kugeln Ø 8 | Puderzucker weiß (Roughness 0,9, leichter Displace), rundes Etikett oben weiß-blau. Steht im Holz-Steigen-Tray (helle Holzleisten) |
| ° Brötchen der Backstation | wie Teil 3 | wie Teil 3 |

### 4.8 Trockene Lebensmittel und Konserven
| Ware | Neu: Form / Maß | Neu: Design |
|---|---|---|
| ✓ **CUCINELLA** Spaghetti 500 g | Hohe Faltschachtel 7 × 4 × 27 | **Dunkelblau** (#1F3F8F), weiße senkrechte Schrift „SPAGHETTI“, unten Sichtfenster mit gelben Nudeln. Im blauen Display-Karton (Abschnitt 2) |
| ✓ **KESSELHOF** Eintöpfe | Dose 850 ml **mit Papier-Etikett** | Rot-weiß mit Teller-Bild, im **bedruckten Display-Karton** (oben Schild „FLEISCHBÄLLCHENTOPF“). Dosen zu 3 Lagen gestapelt |
| ° Reis, Mehl, Zucker, Öl, ERNTEKORB-Gemüse | wie Teil 3 | wie Teil 3 |

### 4.9 Getränke
| Ware | Neu: Form / Maß | Neu: Design |
|---|---|---|
| ✓ **STREAM** Cola 1,5 l | PET Ø 9 × 33, **Taille** (Einschnürung bei 60 % Höhe), Kappe rot | Etikett **rot**, untere Hälfte **schwarz**, „STREAM“ in weißer Schreibschrift **schräg nach oben** über das Etikett, Cola dunkelbraun durchscheinend (Transmission, Farbe #2A1208) |
| ✓ **STREAM** Orange 1,5 l | PET wie Cola | Limo **gelb-orange** durchscheinend (#F5B21B), Etikett **weiß** mit blauer Schreibschrift, Orangenscheibe, grünes Eck |
| ✓ **RIO D'ARGENTO** Orangensaft 1 l Direktsaft | Karton 7 × 7 × 21, flache Oberseite, Kappe an der Ecke | **Creme-weiß**, große **Orangenscheiben** im Bild, Schrift schwarz, kleines rotes Marken-Feld oben links, senkrechtes gelbes Band „Direktsaft Premium“ an der Seite |
| ✓ **RIO D'ARGENTO** Orangennektar 1,5 l | PET Ø 9 × 31, Inhalt orange (#F29A1E) | Etikett weiß mit Orange-Bild und dunkelblauer Schrift |
| ✓ **KRONENKARL** Pils **6 × 0,5 l PET** (neu, ersetzt Kasten) | **Braune PET-Flasche** Ø 6,6 × 24, 6er in Folie mit Griff | **Weiß-blaues Oval-Etikett** mit Krone, Halsschleife blau. Kästen aus Teil 3 entfallen (beim Vorbild in PET, nicht im Kasten) |
| ° **QUELLGRUND**, **PERLWERK**, Energy | wie Teil 3 | wie Teil 3 |

---

## 5. Material-Rezepte (einmal anlegen, überall nutzen)
| Material | Aufbau |
|---|---|
| `MAT_P_Cardboard` | Basis #B0855A, Roughness 0,85, Noise-Bump (Scale 200, Stärke 0,05), Kantenaufhellung über `Pointiness`/AO um 10 % |
| `MAT_P_PrintCard` | Atlas-Textur, Roughness 0,45, Specular 0,4, Kantenabrieb weiß (Bevel-Node-Maske, 1 mm) |
| `MAT_P_Foil` | Transmission 0,9, Roughness 0,12, IOR 1,5, Falten-Normal 0,15. Für bedruckte Folien: Atlas als Base Color, Alpha aus Atlas |
| `MAT_P_PET` | Transmission 1,0, Roughness 0,05, IOR 1,57, Base Color = Getränkefarbe, Volume Absorption Dichte 2 (gibt Tiefe) |
| `MAT_P_Glass` | Transmission 1,0, Roughness 0,02, IOR 1,5. Inhalt als eigener Körper 2 mm kleiner |
| `MAT_P_Can` | Metallic 1,0, Roughness 0,25, Anisotropie 0,4 (gebürstet) für Deckel und Boden |
| `MAT_P_Meat` | Base #B83A3A, Subsurface 0,15 (Radius rot), Roughness 0,35, Displace-Struktur nur in der Vorlage |
| `MAT_P_Frost` | wie Folie, plus 10 % Weiß-Mix und Korn-Normal (Voronoi, Scale 400) für TK-Ware |
| `MAT_P_Sugar` | Weiß #F4F2EE, Roughness 0,9, Noise-Displace 1 mm (Puderzucker) |

## 6. Kühlung und Licht an der Ware
- In Kühlmöbeln liegt die Ware im **kühlweißen Licht** (6000 K) der LED-Linien: deshalb Weißabgleich der Szene auf 4000 K lassen, dann wirken Kühlregale leicht bläulich wie auf den Fotos.
- TK-Türen: Glas mit leichtem **Beschlag** an den unteren 10 cm (Roughness 0,4 im Glas-Material über eine Verlauf-Maske).
- Wurst: warmweiße Regalbeleuchtung (Teil 2) macht die rosa Scheiben wärmer: keine Extra-Farbe nötig.

## 7. Belegung ändern
- Teil 3, Abschnitt 12: **KRONENKARL-Kästen fallen weg**, dafür 2 Paletten KRONENKARL 6er-PET.
- Teil 3, Abschnitt 11: in D1-O Mod. 4 zuerst die **Stapelchips** und **Kartoffel-Ringe** im roten Display-Karton auf z 0,80 und 1,15.
- Teil 3, Abschnitt 17: **Crème fraîche** und **GRÜNGUT Landmilch** dazu: Milch-Modul 1 je Boden ⅓ GRÜNGUT. Crème fraîche in Modul 2, z 1,35.
- Teil 3, Abschnitt 6: **Berliner 6 St.** im Holz-Tray auf z 0,45 (zusätzlich zu den losen in der Backstation).

## 8. Leistung prüfen
- Nach `refine_products()` Dreiecke zählen: Waren gesamt weiterhin unter 1,2 Mio. Liegt es darüber: Beutel auf 300 Dreiecke dezimieren, PET-Taille streichen.
- Texture-Atlanten: höchstens 8 Atlanten à 2048 × 2048. Die 512-px-Etiketten aus Abschnitt 1 teilen sich einen eigenen Atlas `ATLAS_EYE_LEVEL`.

## 9. Abnahme
- [ ] Skript läuft fehlerfrei, nur Vorlagen geändert, Duplikate ohne Modifier.
- [ ] Nur erfundene Namen, keine echten Logos, keine Fotos als Textur.
- [ ] Alle ✓-Waren aus Abschnitt 4 haben die neue Form und Farbaufteilung und sind auf den Nahaufnahmen erkennbar.
- [ ] Ware steht in Trays und bedruckten Display-Kartons, wirkt leicht unordentlich (Drehung, Lücken, umgekippte Einzelstücke).
- [ ] Folien, PET und Glas sind durchscheinend, Karton matt, Dosen metallisch.
- [ ] Preisschilder weiß, Aktion gelb, rote Aktionsschilder über ganzen Fächern.
- [ ] 4 Nahaufnahmen liegen vor, Dreiecke unter Budget.
