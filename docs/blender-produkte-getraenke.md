# AUFTRAG AN DICH (Terminal-Agent)

Fülle im Blender-Discounter „SPARFIX“ die Abteilung **Getränke** mit Produkten:
1. Gibt es `build_sparfix.py` / `sparfix.blend` schon, erweitere das Skript um eine Funktion `build_drinks()` und rufe sie nach `build_sales_floor()` auf. Gibt es sie nicht, schreibe `build_drinks.py`, das nur die Regale und Paletten aus Abschnitt 2 plus alle Produkte in eine leere Szene baut.
2. Ausführen mit `blender --background --python <skript>.py`, `.blend` speichern, zwei Kontrollaufnahmen rendern:
   - `renders/getraenke_gang.png`: Kamera auf (29,5, 11,5, 1,6), Blick nach +Y in den Gang zwischen Gondel 06 und 07.
   - `renders/getraenke_paletten.png`: Kamera auf (36,0, 15,0, 1,6), Blick nach +X auf die Paletten.
3. Prüfe die Abnahme in Abschnitt 7.

**Regeln:**
- Alle Produkte sind **erfundene Nachmache-Marken**. Keine echten Logos, keine echten Markennamen, keine Fotos. Man soll am Aussehen (Form, Größe, Farben, Aufbau der Packung) erkennen, welches Produkt gemeint ist, aber Name und Design sind geändert.
- 1 Einheit = 1 m. Maße unten in **cm**, im Skript durch 100 teilen.
- Jedes Produkt einmal als Vorlage bauen (Collection `PRODUCT_TEMPLATES`, ausgeblendet), im Regal nur **Linked Duplicates**. Collection für alles Sichtbare: `DRINKS`.
- **Flüssige Ansicht:** Modifier (Fase, Subdivision, Displace) nur auf der Vorlage und dort anwenden (Apply); Duplikate tragen keine Modifier. Lange gleiche Reihen (Dosen, Flaschen, Kartons, Palettenlagen) per Geometry Nodes „Instance on Points“. Eine Ware unter 300 Dreiecke, Rundkörper 12 Segmente, Etiketten einer Abteilung in einem gemeinsamen Texture-Atlas.
- Etiketten: pro Produkt ein kleines Bild (256 × 256 px) im Skript über `bpy.data.images.new` erzeugen und mit Pixeln füllen: Farbflächen, Bänder und Bilder als einfache Formen (Kreis = Orangenscheibe, Ellipse = Frucht, Dreieck = Berg usw.). Schrift direkt ins Etikett-Bild malen (keine Text-Objekte auf Waren, sonst ruckelt die Ansicht). Kein Text kleiner als 1 cm, sonst weglassen.
- Low-Poly: Flaschen und Dosen 12 Segmente, Kartons als Box mit 2 mm Fase.
- Flüssigkeit: Klare Flaschen bekommen innen einen zweiten, 2 mm kleineren Körper bis 90 % Höhe mit der Getränkefarbe (Principled, Transmission 0.8). Glas: `MAT_Glass_Green` #2F5A2A, `MAT_Glass_Brown` #5A3212, `MAT_Glass_Clear` (#FFFFFF, Transmission 1.0, Rough 0.05). PET: `MAT_PET` (#E8F0F2, Transmission 0.95, Rough 0.1).
- Schrumpffolie bei 6er-Packs: eine Box um die 6 Flaschen, 3 mm größer, `MAT_Shrink` (Transmission 0.9, Rough 0.15), oben ein Tragegriff (flacher Bogen 10 × 3 cm).

**Hinweis:** Gesichert sind nur die Normmaße von Dosen, 0,5-l-Bierflaschen und der 1,5-l-PET-Flasche (in Abschnitt 3 mit „Norm“ markiert). Alle anderen Maße und **alle Farbwerte sind Schätzungen** nach Produktfotos. Die Regalbelegung ist eine Annahme. Produkte mit **°** konnte ich nicht auf einem deutlichen Foto prüfen: Ihr Design ist aus dem allgemeinen Aussehen der Vorbilder abgeleitet und unsicherer als der Rest.

---

## 1. Lage im Laden

- **Gondel 06 Ostseite** (Mittellinie x = 27,7, Front bei x = 28,2, zeigt nach +X), y 12,6–26,35: Säfte, Nektar, Eistee, Kindergetränke (Kartons).
- **Gondel 07 Westseite** (Mittellinie x = 31,3, Front bei x = 30,8, zeigt nach −X), y 12,6–26,35: Limonade, Cola, Schorle, Energy (PET und Dosen).
- **Gondel 07 Ostseite** (Front bei x = 31,8, zeigt nach +X), y 12,6–26,35: Bier, Wein, Sekt, Spirituosen.
- **Paletten** x 38,6–39,8 (an der Rückseite der Tiefkühl-Reihe West), y 12,6–17,5: Wasser und Cola im 6er-Pack, Bier-Dosen-Trays.
- Gondel 06 O und 07 W bilden zusammen den **Getränke-Gang** (x 28,2–30,8). *Annahme.*
- Schwere Ware unten (6er-Packs, Kästen-Trays), einzelne Flaschen in der Mitte, kleine teure Flaschen oben. Sekt steht am 29.12. in großer Menge, deshalb bekommt er zusätzlich einen ganzen Kopfregal-Aufbau. *Annahme.*

## 2. Möbel (nur bauen, falls noch nicht vorhanden)

**Gondelmodul `FX_Gondola`**: 1,25 breit × 1,0 tief (je Seite 0,5) × 1,80 hoch, 11 Module je Reihe (y 12,6–26,35). Böden Oberkante z = 0,12 / 0,45 / 0,80 / 1,15 / 1,50, je 0,47 tief (unten 0,50), 2 cm dick, 3° nach vorn geneigt. Preisleiste 4 cm mit ESL-Schildern 8 × 4 cm. Holzblende oben z 1,80–2,05.
**Getränke-Variante:** Der Boden z = 0,45 entfällt in Gondel 07 W und 07 O, damit unten 6er-Packs stehen können (Lichte Höhe 0,12–0,80 = 68 cm). *Annahme.*

**Europalette `FX_PalletSpot`**: 120 × 80 × 14,4 (Norm), Holz #C9A97A, 3 Kufen, 5 Deckbretter. 6 Paletten in einer Reihe bei x 38,6–39,8, lange Seite in x, y 12,6–17,5 (je 0,8 + 2 cm Luft).

**Papp-Tray `RM_DrinkTray`**: offene Schale 4 cm hoch, Pappe #B0855A, für 4 × 6 Dosen 0,33 l (28 × 41 cm) oder 6 × 4 Dosen 0,5 l.

**Sekt-Display `RM_SektDisplay`**: Kartonturm 60 × 40 × 140 aus 4 offenen Kartons übereinander, Karton dunkelrot #7A1420 mit goldenem Band #C9A44A und weißer Schrift „Prost Neujahr“. Kommt vor das hintere Kopfregal von Gondel 07 (Front y = 27,35, Mitte x = 30,2).

---

## 3. Grundformen (alle Maße in cm)

| Form | Maß | Status |
|---|---|---|
| Dose 0,33 l | Ø 6,66 × 11,52 | Norm |
| Dose 0,5 l | Ø 6,66 × 16,8 | Norm |
| Dose 0,25 l Slim (Energy) | Ø 5,34 × 13,4 | Norm |
| Dose: Deckel eingezogen auf Ø 5,4, Aufreißlasche 2 × 1,2 × 0,1, Rand Silber #C8CCD0, Metallic 1.0. Etikett = ganze Mantelfläche bedruckt. | | |
| PET 1,5 l | Ø 9,44 × 31,7, Schraubdeckel Ø 3,0 × 1,8 | Norm |
| PET 0,5 l | Ø 6,5 × 21 | Schätzung |
| PET-Flaschenform: unten 5-fach Petaloid-Fuß (5 kleine Beulen), Körper zylindrisch, ab 70 % Höhe kegelig zum Hals. Etikett als Band 9 cm hoch auf 45–75 % Höhe. | | |
| Bierflasche NRW 0,5 l | Ø 6,75 × 26,0, Kronkorken Ø 2,6 | Norm |
| Bierflasche Euro 0,5 l | Ø 7,05 × 22,8 | Norm |
| Bierfass 5 l (Partydose) | Ø 16 × 25, oben Zapfhahn-Kappe | Schätzung |
| Saftkarton 1 l mit Schraubdeckel (Tetra mit schräger Oberseite) | 7,0 × 7,0 × 23, Deckel Ø 3,5 grün | Schätzung |
| Saftkarton 1 l Giebel (Apfel-Direktsaft) | 7,0 × 7,0 × 25, Giebel 4 cm, Deckel Ø 3,5 | Schätzung |
| Saftkarton 1,5 l flach (Eistee) | 9,5 × 6,5 × 24, Deckel Ø 3,5 | Schätzung |
| Trinkpäckchen 0,2 l | 6,3 × 4,0 × 10,5, Strohhalm in Folie seitlich | Schätzung |
| Weinkarton 1,5 l (Tetra) | 9,5 × 9,5 × 22, Schraubdeckel oben | Schätzung |
| Weinflasche 0,75 l Bordeaux | Ø 7,6 × 30,0, Hals Ø 2,9 | Schätzung |
| Sektflasche 0,75 l | Ø 8,8 × 30,0, Folienkapsel 11 cm lang | Schätzung |
| Spirituosenflasche 0,7 l | Ø 8,0 × 28 (rund) oder 9 × 6 × 26 (flach) | Schätzung |
| Spirituosenflasche 0,5 l | Ø 7,0 × 24 | Schätzung |

---

## 4. Produkte – alkoholfrei

Spalten: **Name im Spiel** | erkennbares Vorbild (nur zur Orientierung, nicht ins Modell schreiben) | Form | Design.

### 4.1 Säfte, Nektar, Eistee (Gondel 06 O)
| Name | Vorbild-Typ | Form | Design |
|---|---|---|---|
| **SOLAVIDA Orange**, 1 l | Discounter-Eigenmarke Orangensaft | Saftkarton 1 l mit Schraubdeckel, Deckel grün #2E8B3A | Grundfarbe Gelb-Orange #F7B500, oben gelb #FFD400. Oben links grünes Blatt-Logo #3C9A2F mit weißer Schreibschrift „Solavida“. Große orange Schrift „Orange“ #EE7300 mit weißem Rand. Unten zwei halbierte Orangenscheiben (Kreis #F39200 mit hellen Segmenten #FFD27A). Unterkante grünes Band #2E8B3A 2 cm. |
| **SOLAVIDA Premium Apfel naturtrüb**, 1 l | Discounter-Eigenmarke Apfel-Direktsaft | Giebelkarton 1 l, Deckel grün | Hellgrün #CFE38A, oben weiß. Grünes Blatt-Logo „Solavida“, darunter dunkelgrüne Schreibschrift #2E6B2A „Premium Direktsaft“. Bild: zwei rote Äpfel (#C8262C) mit hellem Glanzpunkt und Blatt. Gelbes rundes Siegel „naturtrüb“. |
| **SOLAVIDA Multi-Vitamin**, 14 × 0,2 l Kinder | Discounter-Eigenmarke Multivitamin-Trinkpäckchen im Karton | Trinkpäckchen; Umkarton 30 × 13 × 11 | Päckchen bunt: Verlauf Gelb #FFD400 → Orange #F28C00, viele Fruchtkreise (rot, grün, gelb), Comic-Löwe als gelber Kreis mit oranger Mähne. Schrift „Multi-Vitamin“ in bunten Buchstaben. Umkarton im selben Design mit rotem Sticker „14 Stück“. |
| **VITAFIX Orangensaft**, 1 l | Discounter-Eigenmarke, günstige Linie | Saftkarton 1 l | Weiß #FFFFFF und Blau #0057A8 waagerecht geteilt (oben blau), dazwischen gelbe Welle #FFD200. Blaue Schrift „Vitafix“, große orange Orange (Kreis) mittig. |
| **PATAYO Eistee Pfirsich**, 1,5 l | Discounter-Eigenmarke Eistee | Saftkarton 1,5 l flach | Grundfarbe Orange #F59A1B, oben blauer Kopf #1D4F9C mit weißer Schrift „PATAYO“ in einem grünen Blatt-Rahmen. Große weiße Schrift „Eistee“ mit blauem Schatten. Bild: zwei Pfirsiche (#F3A25B mit rotem Fleck #D9452B) und grüne Blätter. Sorten: Zitrone (gelb #FFD400), Mango (orange-gelb), Erdbeere (rot #D8232A). |
| **SOLAVIDA Nektar Sauerkirsch / Johannisbeere / Mango** °, 1 l | Discounter-Eigenmarke Nektar | Saftkarton 1 l mit Schraubdeckel | Gleicher Aufbau wie SOLAVIDA Orange, Grundfarbe je Sorte: Sauerkirsch Dunkelrot #8E1B2A, Johannisbeere Violett #4B1E4F, Mango Gelb-Orange #F6A800. Frucht als einfache Formen. |

### 4.2 Limo, Cola, Schorle (Gondel 07 W)
| Name | Vorbild-Typ | Form | Design |
|---|---|---|---|
| **FREEWAVE Cola**, 1,5 l ° | Discounter-Eigenmarke Cola | PET 1,5 l, Inhalt braunschwarz #2A1208, Deckel rot | Etikettband Rot #D71920, weiße geschwungene Schrift „FREEWAVE“, darunter weiß „Cola“. Weißer Wellenstrich durch das Band. *Etikett geschätzt, Foto zeigt nur die Dosen.* |
| **FREEWAVE Cola Zero**, 0,33 l Dose | Discounter-Eigenmarke Cola Zero | Dose 0,33 l | Mattschwarz #111111, rote Schrift „FREEWAVE“ #D71920, weiß „ZERO“. In Trays mit roter Banderole. |
| **FREEWAVE Cola light**, 1,5 l | Discounter-Eigenmarke Cola light | PET 1,5 l, Inhalt braunschwarz | Etikett Silber-Weiß #E9ECEF mit roter Schreibschrift „Cola“ #D71920 groß, kleiner Schriftzug „FREEWAVE light“ oben. |
| **FREEWAVE Orange**, 1,5 l | Discounter-Eigenmarke Orangenlimonade | PET 1,5 l, Inhalt gelb-orange #F7B733, Deckel blau | Etikett transparent mit blauem Band #1E5AA8, weiße schräge Schrift „FREEWAVE“, oranges Wort „Orange“ #F28C00 in einem weißen Feld. |
| **FREEWAVE Lemon**, 1,5 l | Discounter-Eigenmarke Zitronenlimonade | PET 1,5 l, PET grün eingefärbt #4CAF2A, Deckel gelb | Etikett gelb #FFE000 mit blauem „FREEWAVE“, grünes Wort „Lemon“. |
| **FREEWAVE Grüne Brause Waldmeister**, 1 l | Discounter-Eigenmarke Brause | PET 1 l Ø 8 × 28 (*Schätzung*), PET grün #1E7A2E, Inhalt grün | Etikett Creme #F2EBD3 mit dunkelgrüner Groß-Schrift #1E5B2A „GRÜNE“ und Schreibschrift „Brause“, dünner grüner Rahmen, kleines Wappen oben. Variante „Rote Brause Himbeer“: Etikett gleich, Schrift rot #B5172B, PET klar, Inhalt rot. |
| **FREEWAVE Apfelschorle**, 6 × 1,5 l | Discounter-Eigenmarke Schorle | PET 1,5 l, Inhalt goldgelb #E6A93A, im 6er-Pack | Etikett Blau #1F7AC9 mit gelber Schrift „FREEWAVE“ #FFD400, Bild: grüner und roter Apfel, Wasserspritzer weiß. |
| **KOKO-KOLA Klassik** °, 1,5 l und 0,33 l Dose | bekannte Cola-Marke | PET 1,5 l / Dose 0,33 l | Rot #E41E2B, weiße geschwungene Schreibschrift „Koko-Kola“, darunter weißes Wellenband. Dose rot mit weißem Wellenband. |
| **MAXXED UP Energy**, 0,5 l Dose | Discounter-Eigenmarke Energy | Dose 0,5 l | Schwarz #121212, neongelbe Strahlen #D7F000 von der Mitte aus. Mitte rotes Schild #D2232A mit weißer Schrift „MAXXED UP“, darunter gelb „energy drink“. Im 4er-Tray mit schwarz-gelbem Karton. |
| **GONG STRONG Energy**, 0,5 l Dose | Discounter-Eigenmarke Energy (Gorilla-Motiv) | Dose 0,5 l | Orange #F07D1A mit schwarzem Affenkopf-Umriss (aus Dreiecken), senkrechte schwarze Groß-Schrift „GONG“. Oben gelbes Band „URBAN CLASSIC“. Sorte Sugarfree: silber #C8CCD0 mit schwarzem Kopf. |
| **ROTER STIER Energy** °, 0,25 l Slim | bekannte Energy-Marke | Dose 0,25 l Slim | Zwei Felder: Blau #1B2A5E und Silber #C8CCD0 im Rautenmuster, Mitte gelber Kreis #FFC20E mit zwei roten Stier-Silhouetten #D2232A. Schrift „Roter Stier“ rot. |

### 4.3 Wasser (Paletten und Gondel 07 W unten)
| Name | Vorbild-Typ | Form | Design |
|---|---|---|---|
| **SASKINA Mineralwasser Classic / Medium / Still**, 6 × 1,5 l | Discounter-Eigenmarke Mineralwasser | PET 1,5 l mit leicht blauem PET #DCEBF5, im 6er-Pack mit Schrumpffolie | Etikett Dunkelblau #0B3C7D mit weißer Schrift „SASKINA“ und weißer Bergsilhouette. Sorten durch Deckel und Etikettstreifen: Classic blau #1565C0, Medium grün #43A047, Still rosa #E7457A. Folie mit blauem Aufdruck „6 × 1,5 L“. |

---

## 5. Produkte – alkoholhaltig (Gondel 07 O)

| Name | Vorbild-Typ | Form | Design |
|---|---|---|---|
| **PERLENSTEINER Pilsener**, 6 × 0,5 l | Discounter-Eigenmarke Pils | Bierflasche NRW 0,5 l braun, im 6er-Pack mit grüner Folie #1F5E2C und goldenem Streifen #C9A44A | Bauchetikett oval grün #1F5E2C mit Goldrand, weiße Schreibschrift „Perlensteiner“, gold „Pils“. Halsetikett gold. Kronkorken grün. |
| **PERLENSTEINER Hefe-Weißbier** °, 6 × 0,5 l | Discounter-Eigenmarke Weißbier | Bierflasche Euro 0,5 l braun, 6er-Pack Folie weiß-blau | Etikett Weiß mit blauem Rautenband #2D6CB5 unten, goldene Ähre. |
| **PERLENSTEINER Radler alkoholfrei** °, 6 × 0,5 l | Discounter-Eigenmarke Radler | Bierflasche NRW 0,5 l grün | Etikett Gelb #FFD400 mit grüner Zitrone und Schrift „Radler 0,0 %“. |
| **GRAFENTALER Pils**, 6 × 0,5 l | Discounter-Eigenmarke Pils, Preiseinstieg | Bierflasche Euro 0,5 l braun, klare Folie | Etikett Weiß mit grünem Oval #1E6B34, Schrift „GRAFENTALER“ grün, rotes Band „Pils“. |
| **GRAFENTALER Pils Partydose**, 5 l | Discounter-Eigenmarke 5-l-Fass | Bierfass 5 l | Silber #C0C4C8 mit grünem Oval-Etikett #1E6B34 und weißer Schrift „GRAFENTALER PILS“, oben schwarze Zapfkappe. Steht unten auf gelbem Papp-Tray. |
| **GRAFENTALER Pils Dose** °, 0,5 l | Discounter-Eigenmarke Dosenbier | Dose 0,5 l | Weiß mit grünem Band und grünem Oval-Logo. In 24er-Trays auf den Paletten. |
| **SPARFIX Tafelwein Rot / Weiß / Rosé lieblich** °, 1,5 l | Discounter-Eigenmarke Wein im Tetra | Weinkarton 1,5 l | Rot #B3122E (Rot), hellgelb #EFE3A1 (Weiß), rosa #E9A1B3 (Rosé). Oben weißes Feld mit dunkler Schrift „Tafelwein“, Weintrauben-Bild als Kreise. |
| **CIMARONA Shiraz**, 0,75 l | Discounter-Eigenmarke Australien-Rotwein | Weinflasche, Glas fast schwarz #1A1A1A, Kapsel schwarz | Etikett creme #F1EADB, schwarze Schrift „CIMARONA“, darüber Windrose (8-zackiger Stern) schwarz, unten „SHIRAZ“. |
| **BURG SCHÖNFELS Sekt halbtrocken**, 0,75 l | Discounter-Eigenmarke Sekt | Sektflasche, Glas grün #2F5A2A, Kapsel gold #C9A44A | Etikett weiß mit goldenem Rand, Burg-Silhouette in Dunkelrot #7A1420, Schrift „Burg Schönfels“. Halsetikett rot. Steht in offenen 6er-Kartons im Regal und im Sekt-Display. Sorte „trocken“: Halsetikett blau #1F3A93. |
| **ROTKÄPPI Sekt halbtrocken** °, 0,75 l | bekannte ostdeutsche Sektmarke | Sektflasche, Glas grün, Kapsel **rot** #C8102E | Etikett weiß, rote Schrift, kleines rotes Käppchen-Symbol. |
| **ALLINO Prosecco**, 0,75 l | Discounter-Eigenmarke Prosecco | Sektflasche, Glas dunkel #1F2A1F, Kapsel gold | Etikett schwarz mit goldener Schrift „ALLINO“ und goldenen Ranken, weiß „Prosecco DOC“. |
| **GOLD ADVOKAT Eierlikör** °, 0,7 l | Discounter-Eigenmarke Eierlikör | Spirituosenflasche rund, Inhalt gelb #F3D25C, Glas klar | Etikett Schwarz #141414 mit goldener Schrift „Gold Advokat“ und Goldrand. Schraubdeckel gold. |
| **GRASSOVA Wodka**, 0,5 l | Discounter-Eigenmarke Büffelgras-Wodka | Spirituosenflasche 0,5 l, Inhalt leicht gelbgrün #E8EDB0 | Etikett Weiß, grüner Büffelkopf als dunkelgrüne Silhouette #1E4D2B, Schrift „GRASSOVA“ dunkelgrün. Drinnen ein grüner Halm (Zylinder Ø 0,3 × 22). |
| **KOROLEV Wodka** °, 0,5 l | Discounter-Eigenmarke Wodka | Spirituosenflasche 0,5 l, klar | Etikett weiß mit rotem Band #C8102E und goldener Krone, Schrift „KOROLEV“. |
| **QUEEN MARGRET Scotch Whisky** °, 0,7 l | Discounter-Eigenmarke Whisky | Spirituosenflasche flach, Inhalt bernstein #B5651D | Etikett creme mit schwarzem Rahmen, Schrift „Queen Margret“, kleines rotes Wappen. Deckel schwarz. |
| **JAMES COAST Rum 40 %** °, 0,7 l | Discounter-Eigenmarke Rum | Spirituosenflasche rund, Inhalt dunkelbraun #5A2A0C | Etikett gelb-braun #D8A64A mit Segelschiff (Dreiecke) dunkelbraun, Schrift „James Coast“. |
| **CASTELBRY London Dry Gin**, 0,7 l | Discounter-Eigenmarke Gin | Spirituosenflasche rund, klar, Deckel blau #1F3A93 | Rundes Etikett weiß mit violetten Beeren #5B3A8C und grünen Blättern, blaue Schrift „CASTELBRY“, darunter „London Dry Gin“. |
| **WINZERGLÜHWEIN rot**, 1 l | Discounter-Eigenmarke Glühwein (Restbestand) | Glasflasche Ø 8 × 30, Glas grün | Etikett dunkelrot #7A1420 mit goldenen Sternen. Nur 1 Regalplatz, halb leer. |
| **WESTERN GOLDIE Bourbon & Cola** °, 0,33 l Dose | Discounter-Eigenmarke Mischgetränk | Dose 0,33 l | Schwarz mit goldenem Schild #C9A44A und roter Schrift „Bourbon & Cola“. |

---

## 6. Regalbelegung

Module zählen von y = 12,6 an (Modul 1 = y 12,6–13,85, Modul 11 = y 25,1–26,35). Produkte bis 2 cm hinter der Bodenkante, Reihen nach hinten auffüllen. Abstand zwischen Produkten 1 cm, zwischen Sorten 3 cm.

**Gondel 06 O (Säfte):**
| Boden (z) | Module 1–3 | Module 4–6 | Module 7–9 | Module 10–11 |
|---|---|---|---|---|
| 1,50 | SOLAVIDA Nektar (3 Sorten) | SOLAVIDA Premium Apfel | VITAFIX Orangensaft | SOLAVIDA Multi-Vitamin Umkartons |
| 1,15 | SOLAVIDA Orange | SOLAVIDA Orange | PATAYO Zitrone, Mango | PATAYO Erdbeere |
| 0,80 | PATAYO Pfirsich | PATAYO Pfirsich | VITAFIX Orangensaft | SOLAVIDA Premium Apfel |
| 0,45 | SOLAVIDA Orange in Trays (12er) | PATAYO Pfirsich in Trays | VITAFIX in Trays | Multi-Vitamin Umkartons gestapelt |
| 0,12 | Umkartons Saft 2-fach gestapelt | Umkartons PATAYO | Umkartons VITAFIX | Umkartons Nektar |

**Gondel 07 W (Limo, Cola, Energy):**
| Boden (z) | Module 1–3 | Module 4–6 | Module 7–9 | Module 10–11 |
|---|---|---|---|---|
| 1,50 | ROTER STIER Slim (4er-Packs) | GONG STRONG Dosen | MAXXED UP Dosen | FREEWAVE Cola Zero Dosen |
| 1,15 | FREEWAVE Grüne / Rote Brause | FREEWAVE Lemon | FREEWAVE Orange | KOKO-KOLA 1,5 l |
| 0,80 | FREEWAVE Cola 1,5 l | FREEWAVE Cola light | FREEWAVE Apfelschorle einzeln | KOKO-KOLA Dosen im Tray |
| 0,12 | FREEWAVE Cola 6er-Packs, 2-fach | FREEWAVE Orange 6er-Packs | FREEWAVE Apfelschorle 6er-Packs | SASKINA Still 6er-Packs |

**Gondel 07 O (Alkohol):**
| Boden (z) | Module 1–3 | Module 4–6 | Module 7–9 | Module 10–11 |
|---|---|---|---|---|
| 1,50 | QUEEN MARGRET, JAMES COAST | GRASSOVA, KOROLEV | CASTELBRY, GOLD ADVOKAT | WESTERN GOLDIE Dosen, WINZERGLÜHWEIN |
| 1,15 | CIMARONA Shiraz | SPARFIX Tafelwein (3 Sorten) | ALLINO Prosecco | ROTKÄPPI Sekt |
| 0,80 | BURG SCHÖNFELS halbtrocken in 6er-Kartons | BURG SCHÖNFELS trocken | SPARFIX Tafelwein Rot | GRAFENTALER Partydosen 5 l |
| 0,12 | PERLENSTEINER Pils 6er-Packs, 2-fach | PERLENSTEINER Hefe + Radler 6er | GRAFENTALER Pils 6er | GRAFENTALER Dosen-Trays |

**Paletten (x 38,6–39,8, von y 12,6 aufwärts):** 1 SASKINA Classic, 2 SASKINA Medium, 3 SASKINA Still (je 6er-Packs, 4 Lagen à 8 Packs, Höhe ca. 1,30 m, oben 2 Packs fehlen), 4 FREEWAVE Cola 6er-Packs, 5 GRAFENTALER Dosen-Trays (6 Lagen), 6 BURG SCHÖNFELS in 6er-Kartons (Karton 27 × 18 × 31, dunkelrot mit Burg-Druck, 5 Lagen).

**Sekt-Display** vor Kopfregal hinten an Gondel 07, gefüllt mit BURG SCHÖNFELS und ALLINO.

Füllgrad: 80 % voll, 20 % zufällig leer (am 29.12. fehlen vor allem Sekt und Bier vorn, dahinter steht noch eins). Zufalls-Drehung ±3° um Z. Flaschen ohne Etikett nach hinten gedreht: 5 %.

---

## 7. Abnahme
- [ ] Skript läuft fehlerfrei, alle Produkte sind Linked Duplicates ihrer Vorlage.
- [ ] Kein echter Markenname, kein echtes Logo, keine Fotos. Nur die Namen aus dieser Datei.
- [ ] Normmaße aus Abschnitt 3 genau eingehalten (Dosen, 0,5-l-Bierflaschen, 1,5-l-PET).
- [ ] Säfte in Gondel 06 O, Limo/Cola/Energy in 07 W, Alkohol in 07 O, Wasser auf Paletten.
- [ ] 6er-Packs unten, Spirituosen oben. Sekt-Display steht und ist auf der Kontrollaufnahme zu sehen.
- [ ] Polygonzahl der Abteilung unter 300.000 (Flaschen mit 16 Segmenten, Instanzen statt Kopien).
