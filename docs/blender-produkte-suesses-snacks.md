# AUFTRAG AN DICH (Terminal-Agent)

Fülle im Blender-Discounter „SPARFIX“ die Abteilung **Süßes & Snacks** (Süßwaren, salzige Snacks, Kassenware) mit Produkten:
1. Gibt es `build_sparfix.py` / `sparfix.blend` schon, erweitere das Skript um eine Funktion `build_sweets_snacks()` und rufe sie nach `build_sales_floor()` auf. Gibt es sie nicht, schreibe `build_sweets_snacks.py`, das nur die Regale aus Abschnitt 2 plus alle Produkte in eine leere Szene baut.
2. Ausführen mit `blender --background --python <skript>.py`, `.blend` speichern, drei Kontrollaufnahmen rendern:
   - `renders/suesses_gang_west.png`: Kamera auf (22,0, 15,0, 1,5), Blick nach +X auf Gondel 05 West.
   - `renders/snacks_gang.png`: Kamera auf (25,9, 11,5, 1,6), Blick nach +Y in den Gang zwischen Gondel 05 und 06.
   - `renders/kassenware.png`: Kamera auf (32,5, 9,0, 1,5), Blick nach −Y in den Kassengang 2 auf das Kassenregal.
3. Prüfe die Abnahme in Abschnitt 8.

**Regeln:**
- Alle Produkte sind **erfundene Nachmache-Marken**. Keine echten Logos, keine echten Markennamen, keine Fotos. Man soll am Aussehen (Form, Größe, Farben, Aufbau der Packung) erkennen, welches Produkt gemeint ist, aber Name und Design sind geändert.
- 1 Einheit = 1 m. Maße unten in **cm**, im Skript durch 100 teilen.
- Jedes Produkt einmal als Vorlage bauen (Collection `PRODUCT_TEMPLATES`, ausgeblendet), im Regal nur **Linked Duplicates**. Collection für alles Sichtbare: `SWEETS_SNACKS`.
- **Flüssige Ansicht:** Modifier (Fase, Subdivision, Displace) nur auf der Vorlage und dort anwenden (Apply); Duplikate tragen keine Modifier. Lange gleiche Reihen (Dosen, Flaschen, Kartons, Palettenlagen) per Geometry Nodes „Instance on Points“. Eine Ware unter 300 Dreiecke, Rundkörper 12 Segmente, Etiketten einer Abteilung in einem gemeinsamen Texture-Atlas.
- Etiketten: pro Produkt ein kleines Bild (256 × 256 px) im Skript über `bpy.data.images.new` erzeugen und mit Pixeln füllen: Farbflächen, Bänder und Bilder als einfache Formen (Kreise = Nüsse/Bonbons, Wellenlinie = Chips, Rechtecke = Schokostücke). Schrift direkt ins Etikett-Bild malen (keine Text-Objekte auf Waren, sonst ruckelt die Ansicht). Kein Text kleiner als 1 cm, sonst weglassen.
- Low-Poly: Kartons und Tafeln als Box mit 1–2 mm Fase. **Tüten** (Chips, Fruchtgummi, Nüsse) als „Kissen“: Box mit Subdivision 1 Stufe, Mitte 30 % dicker als die Ränder, oben und unten 1,5 cm flache Siegelnaht mit Zackenrand (Zickzack-Kante aus 12 Zacken). Dosen und Rollen 12 Segmente.
- Folienglanz: Tüten Rough 0.25, Specular 0.6. Pappe Rough 0.7.

**Hinweis:** Alle Maße und **alle Farbwerte sind Schätzungen** nach Produktfotos. Gesichert sind nur Füllmengen und Produktnamen der Vorbilder. Die Regalbelegung ist eine Annahme. Produkte mit **°** konnte ich nicht auf einem deutlichen Foto prüfen: Ihr Design ist aus dem allgemeinen Aussehen der Vorbilder abgeleitet und unsicherer als der Rest.

---

## 1. Lage im Laden

- **Gondel 05 Westseite** (Mittellinie x = 24,1, Front bei x = 23,6, zeigt nach −X), y 12,6–26,35: Schokolade (Tafeln), Pralinen, Riegel.
- **Gondel 05 Ostseite** (Front bei x = 24,6, zeigt nach +X): Kekse, Waffeln, Schaumküsse, Fruchtgummi, Bonbons.
- **Gondel 06 Westseite** (Mittellinie x = 27,7, Front bei x = 27,2, zeigt nach −X): salzige Snacks (Chips, Stapelchips, Flips, Salzstangen, Nüsse, Popcorn).
- **Kassenregale** (`FX_Checkout_Rack`, 4 Stück, je an der Ostseite eines Kassengangs, y 5,6–6,85, Front nach −X): Kassenware (Kaugummi, Riegel, kleine Spirituosen, Batterien). Das frühere Wandregal bei y = 10 entfällt.
- Schokolade liegt in offenen Pappdisplays (Tafeln stehen hochkant hintereinander), Chips-Tüten stehen aufrecht dicht an dicht und lehnen nach hinten. *Annahme nach Regalfotos.*

## 2. Möbel (nur bauen, falls noch nicht vorhanden)

**Gondelmodul `FX_Gondola`**: 1,25 breit × 1,0 tief (je Seite 0,5) × 1,80 hoch, 11 Module je Reihe. Böden Oberkante z = 0,12 / 0,45 / 0,80 / 1,15 / 1,50, je 0,47 tief (unten 0,50), 2 cm dick, 3° nach vorn geneigt. Preisleiste 4 cm mit ESL-Schildern 8 × 4 cm. Holzblende oben z 1,80–2,05.

**Kassenregal `FX_Checkout_Rack`**: einseitig, 1,25 lang × 0,40 tief × 1,60 hoch, Böden auf z = 0,12 / 0,45 / 0,78 / 1,11 / 1,44 (*Annahme*), Lochblech-Rückwand.

**Schoko-Display `RM_ChocoTray`**: offene Pappschale 18 × 40 × 6, vorne Klappe 6 cm hoch mit Aufdruck in der Produktfarbe. Darin stehen 10–14 Tafeln hochkant hintereinander, Front zur Gangseite.

**Kaugummi-Ständer `RM_GumRack`**: Drahtgestell 40 × 12 × 50 mit 4 schrägen Fächern (je 8 cm tief), schwarzer Draht #222222, Rough 0.4. Steht im Kassenregal und auf jedem Kassentisch neben dem Band (1 Stück pro Kasse). *Annahme.*

---

## 3. Produkte – Schokolade und Riegel (Gondel 05 W)

Spalten: **Name im Spiel** | erkennbares Vorbild (nur zur Orientierung, nicht ins Modell schreiben) | Form und Maß (B × T × H in cm) | Design.

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **FEIN CARREAU Alpenmilch**, 100 g | Discounter-Eigenmarke Tafelschokolade | Tafel 8 × 1,2 × 16,5, im Display hochkant | Grundfarbe Blau #1C4E9A, oben rotes Quadrat-Logo #D0021B mit weißer Schrift „fein carreau“. Bild unten: Schokostücke (#5A2D14) und Milchspritzer (weiß). Weiße Schrift „Alpenmilch“. |
| **FEIN CARREAU Haselnuss**, 100 g | Discounter-Eigenmarke | Tafel 8 × 1,2 × 16,5 | Grün #3D8B2F, rotes Logo-Quadrat, Bild: Haselnüsse (Kreise #A8662A) und Schokostücke. Weiße Schrift „Haselnuss“. |
| **FEIN CARREAU Nussknacker dunkle Voll-Nuss**, 100 g | Discounter-Eigenmarke Nussschokolade | Tafel 8 × 1,8 × 16,5 | Dunkelbraun #3A1E10 mit rotem Band #C8102E unten, große goldene Schrift „NUSS“ #D9A441, ganze Nüsse im Bild. |
| **FEIN CARREAU Bubble Luftschokolade**, 100 g | Discounter-Eigenmarke Luftschokolade | Tafel 9 × 1,5 × 16 | Hellblau #9CC7EA mit weißen Blasen-Kreisen, rotes Logo-Quadrat oben, dunkelbraune Schreibschrift „Bubble“ #3A1E10, Bild: aufgebrochene Tafel mit Löchern. |
| **FEIN CARREAU Zartbitter**, 100 g | Discounter-Eigenmarke | Tafel 8 × 1,2 × 16,5 | Dunkelrot #7A1420, rotes Logo-Quadrat, Schokostücke dunkel #3A1E10. |
| **VIOLA Alpenmilch extra**, 100 g ° | bekannte lila Milchschokolade | Tafel 8,5 × 1,2 × 18 | Lila #8E6BB5 mit weißer geschwungener Schrift „Viola“, Kuh-Silhouette weiß mit lila Flecken, Bergkette weiß oben. |
| **REITER SPORT Alpenmilch**, 100 g ° | bekannte quadratische Schokolade | Quadrat 9,5 × 1,8 × 9,5, liegend in Display | Hellblau #6CC4E6, oben weißes Rechteck-Logo mit roter Schrift „Reiter Sport“, Bild: Milchkännchen und Schokostück. Sorte Marzipan: rot #C8102E, Voll-Nuss: dunkelgrün #1E5B2A. |
| **BELLACOR Edel-Herbe-Nuss**, 100 g | Discounter-Eigenmarke Premium | Tafel 8 × 1,5 × 17 | Oben weiß, unten grün #2E6B3A. Rote Schreibschrift „Bellacor“ #C8102E mit goldener Krone darüber. Dunkle Schrift „Edel-Herbe-Nuss“. Bild unten rechts: Haselnuss und Schokostück. |
| **FAIRWELT Bitterschokolade 70 %**, 100 g | Discounter-Eigenmarke Fairtrade | Tafel 8 × 1,2 × 16,5 | Braun-Kupfer #8A4B20 mit dunklem Feld, weiße Großschrift „BITTER-SCHOKOLADE“, grünes rundes Siegel unten (nur grüner Kreis). |
| **TWEX Riegel**, 6er | bekannter Karamell-Keks-Riegel | Multipack-Beutel 18 × 5 × 14 | Gold #E3A92B mit roter Schrift „TWEX“ #C8102E, weißer Rand, Bild: zwei Riegel. Großer roter Sticker „6+1“. |
| **SNACKERS Riegel**, 10er | bekannter Erdnuss-Riegel | Multipack-Beutel 26 × 5 × 12 | Dunkelbraun #3A1E10 mit blauer Schrift „SNACKERS“ #1F4F9E in weißem Rand. |
| **KINDLE Schokolade**, 100 g | bekannte Kinder-Milchschokolade | Riegel-Karton 20 × 2 × 9,5 | Weiß mit oranger Fläche #F28C00, schwarz-rote Schrift „kindle“, Kinderkopf als heller Kreis mit braunem Haar. |
| **JD GROSSO Pralinen-Selektion**, 400 g | Discounter-Eigenmarke Pralinen | flache Box 30 × 20 × 4 mit Klarsichtdeckel | Schwarz #141414 mit goldenen Rändern, Pralinen im Fenster (Kreise braun/weiß/gold). |

---

## 4. Produkte – Kekse, Süßes, Fruchtgummi (Gondel 05 O)

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **SONDAY Butterkeks**, 2 × 200 g | Discounter-Eigenmarke Butterkeks | Packung 12 × 6 × 19 | Gelb #FFD400 mit blauem Feld #1F4F9E oben, rotes Logo-Rechteck #C8102E mit weißer Schreibschrift „Sonday“, Bild: zwei Butterkekse (#E6B35A, gezackter Rand). |
| **SONDAY Soft Cake Himbeer**, 300 g | Discounter-Eigenmarke Jaffa-Kuchen | Schachtel 23 × 6 × 16, liegend | Weiß mit buntem Konfetti-Rand, rotes Logo „Sonday“, blaue Schreibschrift „Soft Cake“ #1F6FC0, rotes Wort „Himbeer“, Bild: runder Kuchen mit Schokodeckel. Sorte Kirsche: dunkelrot, Orange: orange. |
| **SONDAY Doppelkeks Rolle** | Discounter-Eigenmarke Doppelkeks | Rolle Ø 6 × 24 (*Schätzung*) | Rot-Orange #E8431B, gelbe geschwungene Schrift „Doppelkeks Rolle“ #FFD200, unten Prinzessin mit blondem Haar (heller Kreis + gelbe Fläche). Rotes Logo oben. |
| **SONDAY Cookies American Style** ° | Discounter-Eigenmarke Cookies | Beutel 20 × 5 × 18 | Dunkelblau mit großen Cookie-Kreisen (#C6873E mit dunklen Punkten). |
| **SONDAY Neapolitaner Waffeln**, 3 × 65 g ° | Discounter-Eigenmarke Waffeln | Folienpackung 15 × 9 × 6 | Hellrosa #F6D7DF mit braunen Waffelstreifen. |
| **MISTER CHOCK Schokoküsse**, 12 Stück | Discounter-Eigenmarke Schaumküsse | Schachtel 27 × 18 × 6, liegend, Deckel mit großem Sichtfenster | Weiß #FFFFFF, Fenster mit 12 Schaumküssen (Halbkugel Ø 4,5, dunkelbraun #3A1E10, Unterseite Waffel hell). Rote Schrift „SCHOKO KÜSSE“ #C8102E oben. Grün-weißes Siegel „12 ×“ rechts. |
| **MISTER CHOCK Toffee & Nuts**, 125 g | Discounter-Eigenmarke Karamellbonbons | Beutel 14 × 4 × 20 | Orange #F07D1A mit roter Kopfzone, braune Schreibschrift „Toffee & Nuts“, Bild: Toffees (Quadrat #8A4B20) und Haselnüsse. Im Regal in einem orangen Display-Karton. |
| **ZUCKERLAND Gummibärchen**, 200 g | Discounter-Eigenmarke Fruchtgummi | Beutel 15 × 4 × 22 | Gelb #FFE14D, oben grünes Palmen-Logo #3A9A2F mit gelber Schrift „Zuckerland“. Grüne Schrift „GUMMIBÄRCHEN“. Durchsichtiges Fenster mit bunten Bären (rot, gelb, grün, orange). |
| **ZUCKERLAND Mega Bär**, 1 kg | Discounter-Eigenmarke Großbeutel | Beutel 25 × 7 × 33 | Orange #F28C00, grünes Palmen-Logo, große Schrift „MEGA BÄR“, viele bunte Bären. |
| **HARIBRAUN Goldbärchen**, 200 g | bekannte Goldbären | Beutel 15 × 4 × 22 | Gelb-Gold #F8C21C, rote Schrift „HARIBRAUN“ #C8102E oben, darunter roter Schriftzug „Goldbärchen“, rechts ein großer gelber Bär mit roter Schleife. |
| **FRUTT Kaubonbons**, 4er | Discounter-Marke Kaustreifen | Stange 13 × 2 × 2,2 | Je Sorte: Orange #F28C00, Zitrone #FFD400, Erdbeere #D8232A, weiße Schrift „Frutt“. |

---

## 5. Produkte – Salzige Snacks (Gondel 06 W)

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **SNACKY DAY Chips Paprika**, 200 g | Discounter-Eigenmarke Chips | Tüte 23 × 8 × 33 | Rot #D52B1E, oben weiße Schreibschrift „Snacky Day“ mit gelber Sonne (Halbkreis mit Strahlen), große gelbe Schrift „CHIPS“ #FFD200. Unten Chips-Haufen (Wellen #F2C14E) und rote Paprika. Sorte Salz: blau #1F4F9E. Sorte Crinkel: grün #2E7D32. |
| **SNACKY DAY Kessel Chips Sweet Chili**, 150 g | Discounter-Eigenmarke Kesselchips | Tüte 20 × 7 × 29 | Weinrot #6E1A2A, weiße Schreibschrift „Snacky Day“ mit Sonne, gelbe Großschrift „KESSEL CHIPS“ im Bogen, ein dicker Chip groß in der Mitte. Sorte Salt & Vinegar: dunkelblau #1E2F5C. |
| **SNACKY DAY Stapelchips Original**, 185 g | Discounter-Eigenmarke Stapelchips | Rolle Ø 7,5 × 23, Kunststoffdeckel | Rot #D52B1E, weiße Schreibschrift „Snacky Day“, weiße Großschrift senkrecht „ORIGINAL“. Deckel rot transparent. Sorte Sour Cream: grün #4CAF50. Paprika: orange. |
| **PRANGLES Original**, 165 g | bekannte Stapelchips | Rolle Ø 7,5 × 25 | Rot #C8102E, Gesicht mit Schnurrbart (weißer Kreis, schwarzer Schnurrbart), weiße Schrift „Prangles“. Sorte Sour Cream: grün. |
| **CRUNCHIES Paprika**, 175 g | bekannte Paprikachips | Tüte 22 × 8 × 32 | Rot #D52B1E, große weiße geschwungene Schrift „Crunchies“, grünes Band schräg unten #2E7D32 mit „Paprika“, Chips und rote Paprika im Bild. Kleines rotes Logo oben links. |
| **LORANZ Saltlitts Sticks**, 250 g | bekannte Salzstangen | Tüte 18 × 6 × 34, schmal | Orange-Rot #E8431B mit gelbem Kopf, weiße Schrift „Saltlitts“, Bild: viele Salzstangen (dünne Zylinder #C68A3E) schräg. |
| **SNACKY DAY Popcorn Toffee**, 120 g | Discounter-Eigenmarke Popcorn | Tüte 20 × 7 × 30 | Blau #1F5FB0, große weiße Schrift „POPCORN“ senkrecht, weiße Schreibschrift „Toffee“, Popcorn-Haufen (Kreise #E8B860) unten. |
| **ALESTA Cashew-Erdnuss-Mix Honig-Salz**, 200 g | Discounter-Eigenmarke Nüsse | Standbeutel 15 × 5 × 22 | Hellblau #4A9BD8, oben rotes Banner #C8102E mit weißer Schrift „ALESTA“, braune Schrift „Cashew Erdnuss Mix“, Bild: Nüsse (Halbmonde #E3B672) in Schale. Sorte Hot Chili: rotes Feld unten. |
| **ALESTA Studentenfutter**, 200 g ° | Discounter-Eigenmarke | Standbeutel 15 × 5 × 22 | Hellblau, rotes Banner, Bild: Nüsse und Rosinen (dunkle Kreise). |
| **SNACKY DAY Cracks**, 150 g ° | Discounter-Eigenmarke Cracker | Schachtel 18 × 6 × 20 | Gelb mit roten Crackern (Quadrate #E3A85A). |

---

## 6. Kassenware (Kassenregale und Kassentische)

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **XTRA Peppermint**, 3er-Pack | bekannter Kaugummi in Streifen | Pack 8 × 2 × 13 | Weiß-Blau Verlauf #1F6FC0 → #FFFFFF, große weiße Schrift „Xtra“ mit blauem Rand, schräges Schild „3 PACK“. Im Kaugummi-Ständer. |
| **XTRA Professional White**, Dose 46 Stück | bekannter Kaugummi in Dose | Dose Ø 7 × 9, Klappdeckel | Weiß, blauer Schriftzug „Xtra Professional“, silberner Deckelrand. |
| **ORBITO Peppermint** 5er ° | bekannter Kaugummi | Pack 7 × 2 × 9 | Grün #2E8B3A mit weißer Schrift. |
| **Riegel einzeln** (TWEX, SNACKERS, KINDLE-Riegel) | wie in Abschnitt 3 | Einzelriegel 13 × 2,5 × 3 | wie in Abschnitt 3. In offenen Kartons 20 × 15 × 8 im Kassenregal und am Kassentisch. |
| **ÜBERRASCHUNGS-EI** ° | bekanntes Schokoladen-Ei | Ei 4,5 × 6,5 (Ellipsoid) | Weiße Folie mit oranger und roter Fläche. In Displaykarton 24 Stück. |
| **Kleine Spirituosen 0,02 l** („Kurze“) | Schnapsfläschchen im 25er-Karton | Fläschchen Ø 2,2 × 9,5; Karton 12 × 10 × 10 | Grün (Kräuter, #1E5B2A), braun (Rum, #5A2A0C), klar (Korn). Kein Name nötig, nur farbige Etiketten-Bänder. |
| **POWERCELL Batterien AA / AAA**, 8er ° | Discounter-Eigenmarke Batterien | Blister 10 × 2 × 16 | Schwarz #111111 mit gelbem Band #FFD200, weiße Schrift „POWERCELL“, Batterien sichtbar (Zylinder silber/gold). Am Haken des Kassenregals. |
| **Feuerzeuge**, 5er ° | Einwegfeuerzeuge | Blister 10 × 2 × 14 | Bunte Feuerzeuge (rot, blau, grün, gelb, orange) im Klarsicht-Blister. |

---

## 7. Regalbelegung

Module zählen von y = 12,6 an (Modul 1 = y 12,6–13,85, Modul 11 = y 25,1–26,35). Produkte bis 2 cm hinter der Bodenkante, Reihen nach hinten auffüllen. Abstand zwischen Produkten 1 cm, zwischen Sorten 3 cm.

**Gondel 05 W (Schokolade):**
| Boden (z) | Module 1–3 | Module 4–6 | Module 7–9 | Module 10–11 |
|---|---|---|---|---|
| 1,50 | JD GROSSO Pralinen | BELLACOR, FAIRWELT | REITER SPORT (3 Sorten) | KINDLE Schokolade |
| 1,15 | FEIN CARREAU Alpenmilch + Haselnuss in Displays | FEIN CARREAU Zartbitter + Nussknacker | FEIN CARREAU Bubble | VIOLA |
| 0,80 | FEIN CARREAU Alpenmilch in Displays | FEIN CARREAU Haselnuss | VIOLA | TWEX 6er |
| 0,45 | TWEX 6er | SNACKERS 10er | KINDLE | JD GROSSO |
| 0,12 | Umkartons FEIN CARREAU 2-fach | Umkartons Riegel | Umkartons VIOLA | leer (Lücke) |

**Gondel 05 O (Kekse, Fruchtgummi):**
| Boden (z) | Module 1–3 | Module 4–6 | Module 7–9 | Module 10–11 |
|---|---|---|---|---|
| 1,50 | SONDAY Doppelkeks Rolle | SONDAY Cookies | FRUTT Kaubonbons | MISTER CHOCK Toffee & Nuts |
| 1,15 | SONDAY Butterkeks | SONDAY Soft Cake (3 Sorten) | ZUCKERLAND Gummibärchen | HARIBRAUN Goldbärchen |
| 0,80 | SONDAY Neapolitaner | MISTER CHOCK Schokoküsse | ZUCKERLAND Gummibärchen | HARIBRAUN Goldbärchen |
| 0,45 | MISTER CHOCK Schokoküsse 2-fach gestapelt | SONDAY Butterkeks | ZUCKERLAND Mega Bär | MISTER CHOCK Toffee-Display |
| 0,12 | Umkartons Kekse | Umkartons Schokoküsse | ZUCKERLAND Mega Bär | Umkartons Fruchtgummi |

**Gondel 06 W (Salzig):**
| Boden (z) | Module 1–3 | Module 4–6 | Module 7–9 | Module 10–11 |
|---|---|---|---|---|
| 1,50 | ALESTA Nüsse (2 Sorten) + Studentenfutter | SNACKY DAY Popcorn | SNACKY DAY Cracks | LORANZ Saltlitts |
| 1,15 | SNACKY DAY Stapelchips (3 Sorten) | PRANGLES | SNACKY DAY Kessel Chips (2 Sorten) | ALESTA Nüsse |
| 0,80 | SNACKY DAY Chips Paprika | SNACKY DAY Chips Salz | CRUNCHIES Paprika | SNACKY DAY Crinkel |
| 0,45 | SNACKY DAY Chips Paprika (2. Reihe hoch) | SNACKY DAY Chips Salz | CRUNCHIES | LORANZ Saltlitts |
| 0,12 | Kartons Chips (offen, 40 × 30 × 35, braun mit rotem Druck) | Kartons Chips | Kartons CRUNCHIES | Kartons Saltlitts |

Chips-Tüten stehen aufrecht, 2 Reihen übereinander zwischen zwei Böden ist erlaubt (die obere lehnt sich schräg an).

**Kassenregale (Kassenware), je eins an der Ostseite jedes Kassengangs, y 5,6–6,85, Front nach −X:** K1-Regal x 31,1–31,5, K2 x 34,1–34,5, K3 x 37,1–37,5, K4 x 40,1–40,5.
| Boden (z) | Regal K1 | Regal K2 | Regal K3 | Regal K4 |
|---|---|---|---|---|
| 1,44 | Kurze (grün, braun) | Kurze (klar), GOLD ADVOKAT 0,7 l * | CASTELBRY Gin *, QUEEN MARGRET * | Kurze (grün, braun) |
| 1,11 | XTRA Dosen, XTRA 3er im Ständer | ORBITO, ÜBERRASCHUNGS-EI | TWEX einzeln, SNACKERS einzeln | KINDLE-Riegel, XTRA 3er im Ständer |
| 0,78 | Batterien AA und AAA (Haken) | Feuerzeuge (Haken) | Batterien AA (Haken), FEIN CARREAU Alpenmilch | VIOLA, ZUCKERLAND Gummibärchen |
| 0,45 | TWEX 6er | SNACKERS 10er | ZUCKERLAND Gummibärchen | Kurze im Karton |
| 0,12 | Umkartons | Umkartons | Umkartons | Umkartons |

\* Vorlagen aus `blender-produkte-getraenke.md` wiederverwenden (Linked Duplicate), wenn vorhanden.

**Kassentische:** je Kasse ein Kaugummi-Ständer mit XTRA, ORBITO und Einzelriegeln. *Annahme.*

Füllgrad: 85 % voll, 15 % zufällig leer. Zufalls-Drehung ±3° um Z, Tüten zusätzlich ±5° nach hinten gekippt.

---

## 8. Abnahme
- [ ] Skript läuft fehlerfrei, alle Produkte sind Linked Duplicates ihrer Vorlage.
- [ ] Kein echter Markenname, kein echtes Logo, keine Fotos. Nur die Namen aus dieser Datei.
- [ ] Tafeln stehen hochkant in Displays, Tüten als Kissen mit Zackennaht, Rollen rund.
- [ ] Schokolade in 05 W, Kekse/Fruchtgummi in 05 O, Salziges in 06 W, Kassenware in den 4 Kassenregalen.
- [ ] Jedes Produkt hat Form, Größe und Hauptfarbe wie angegeben und ist auf den Kontrollaufnahmen unterscheidbar.
- [ ] Polygonzahl der Abteilung unter 300.000.
