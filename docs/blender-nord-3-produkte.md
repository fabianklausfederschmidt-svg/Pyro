# AUFTRAG AN DICH (Terminal-Agent)

Fülle den Blender-Discounter „PREISNORD“ mit **Waren aller Lebensmittel-Abteilungen** (plus Haushalt und Tiernahrung, weil sie im Grundriss stehen). Diese Datei ist **Teil 3 von 3** (1 Außen, 2 Einrichtung, 3 Produkte).
1. Ergänze in `build_preisnord.py` die Funktion `build_products()` und rufe sie nach `build_fixtures()` auf. Baue die Abteilungen einzeln als Unterfunktionen (`build_produce()`, `build_fresh_to_go()`, … in der Reihenfolge der Abschnitte 3–20), damit man einzelne Abteilungen an- und abschalten kann.
2. Ausführen mit `blender --background --python build_preisnord.py`, `.blend` speichern. Kontrollbilder nach `renders/`: `nord_ware_eingang.png` (Kamera (2.7, 5.0, 1.6), Blick nach +Y), `nord_ware_og.png` (Kamera (11.9, 7.5, 1.6), Blick nach −Y auf das O&G-U), `nord_ware_kuehl.png` (Kamera (14, 27.5, 1.6), Blick nach +Y auf Wurst), `nord_ware_tk.png` (Kamera (25.0, 12, 1.6), Blick nach +X).
3. Abnahme in Abschnitt 22 prüfen.

**Regeln:**
- Alle Marken sind **erfundene Nachmache-Marken** (Liste in Abschnitt 1). Keine echten Logos, keine echten Markennamen, keine Fotos. Man soll an Form, Größe, Farben und Aufbau der Packung erkennen, welche Art Discounter-Eigenmarke gemeint ist, aber Name und Design sind geändert.
- 1 Einheit = 1 m. Maße unten in **cm** (B × T × H), im Skript durch 100 teilen.
- Jede Ware einmal als Vorlage (Collection `N_PRODUCT_TEMPLATES`, ausgeblendet), im Regal nur **Linked Duplicates**. Sichtbares je Abteilung in eigener Collection `NP_<ABTEILUNG>`.
- **Flüssige Ansicht:** Modifier nur auf der Vorlage und dort anwenden. Lange gleiche Reihen (Dosen, Flaschen, Kartons, Palettenlagen) per Geometry Nodes „Instance on Points“. Eine Ware unter 300 Dreiecke, Rundkörper 12 Segmente. Etiketten einer Abteilung in **einem Texture-Atlas** (2048 × 2048).
- Etiketten als im Skript gemaltes Bild (256 × 256 px je Ware im Atlas): Farbflächen und Bänder wie beschrieben, Bilder als einfache Formen (Kreis = Teller, Flecken = Essen). Schrift direkt ins Bild malen, keine Text-Objekte auf Waren. Kein Text unter 1 cm.
- **Discounter-Typisch:** Fast alles steht im **offenen Umkarton** (Tray): Karton `MAT_N_Cardboard`, Vorderwand bis auf 3–5 cm abgerissen (gezackte Kante als 6 Zacken), Seitenwände voll. Pro Regalfach ein Tray, Ware darin dicht. Der Tray trägt auf der Seite die Markenfarbe als Band (5 cm).
- Belegung: Ware bis 2 cm hinter der Bodenkante, nach hinten auffüllen. Abstand zwischen Waren 1 cm, zwischen Sorten 3 cm. Füllgrad 85 % (15 % der Plätze vorn leer, dahinter steht eine Ware). Zufalls-Drehung ±3° um Z.

**Hinweis:** Lage der Regale ist aus Teil 2 übernommen. **Alle Maße, Füllmengen, Farbwerte und Designs sind Schätzungen nach allgemeinem Eindruck typischer Discounter-Eigenmarken; keine Packung wurde am Foto geprüft.** Die Belegung je Boden ist eine Annahme. Wenn Fotos vorliegen, Farben dort nachziehen.

Gondelböden (Oberkante) je Seite: z **0,12 / 0,45 / 0,80 / 1,15 / 1,50**, nutzbare Tiefe 47 cm (unten 50). Wandregale gleich. Kühlwand mit Türen: z 0,30 / 0,65 / 1,00 / 1,35 / 1,70, Tiefe 85. Offenes Kühlregal: Sockelauslage z 0,35, Böden z 0,55 / 0,90 / 1,25 / 1,60, Tiefe 70. TK-Schrank: Körbe z 0,30 / 0,70 / 1,10 / 1,50 / 1,85, Tiefe 85. Ein Modul = 1,25 m (Gondel) bzw. 2,50 m (Kühlung).

---

## 1. Fiktive Marken (nur diese verwenden)

| Name im Spiel | Bereich | Hausfarben (Grundidee) |
|---|---|---|
| **GRÜNGUT Bio** | Bio-Linie, alle Abteilungen | Weiß, Hellgrün #7DBA3C, Schrift dunkelgrün #2E5E1E |
| **SNACK O'CLOCK** | Sandwiches, Wraps, Salatbecher | Weiß, Orange #F07D00, Uhr-Symbol |
| **WONNEBERG** | Feinkostsalate, Dips | Dunkelrot #8E1B2B, Gold #C9A24A |
| **MEIN GRÜNER TAG** | vegetarisch/vegan | Grün #3F9A3A, Weiß |
| **GOLDHALM** | Brot, Toast, Brötchen zum Aufbacken | Creme #F3E6C4, Goldgelb #E2A925, Ähren-Symbol |
| **KUCHENZEIT** | Kuchen, Gebäck | Rosa #E8A4B8, Braun #6B3E26 |
| **BARISTELLO** | Kaffee | Schwarz #151515, Sortenband farbig |
| **NOUGATI** | Nuss-Nougat-Creme | Braun #5A3320, Weiß |
| **KNUSPERLINO** | Müsli, Cornflakes | Gelb #F4C21B, Rot #D52B1E |
| **KONFIHOF** | Konfitüre, Honig | Weiß-rot kariert Deckel, Creme-Etikett |
| **KENSINGWELL** | Tee | Dunkelgrün #1F4A35, Gold |
| **CHOCAMOUR** | Tafelschokolade, Pralinen | Je Sorte Farbe, weiße Schreibschrift |
| **MOSBERG ROT** | Premium-Schokolade | Dunkelrot #6E1020, Gold #C9A24A |
| **BISCOTELLO** | Kekse | Blau #1F4E9E, Gelb |
| **FRUCHTIX** | Fruchtgummi | Bunt, Gummibär-Symbol |
| **WINTERZAUBEREI** | Weihnachtsgebäck (Restposten) | Dunkelblau #1B2C5A, Gold, Sterne |
| **CUCINELLA** | Nudeln, Pastasaucen, Tomaten | Weiß, Grün-Weiß-Rot-Band |
| **REISPERLE** | Reis | Weiß, Blau #1F5AA6 |
| **MAHLGUT** | Mehl, Grieß | Weiß-blau Papiertüte |
| **SÜSSGUT** | Zucker | Weiß, Blau |
| **GUSTARIA** | Gewürze, Würzmischungen | Schwarz, Gold |
| **OLIVELLA** | Öl, Essig | Grün #3E6B2A, Gold |
| **ERNTEKORB** | Gemüsekonserven | Grün #2F7D32, Gelb |
| **KESSELHOF** | Eintöpfe | Braun #7A3E1C, Creme |
| **GOLDEN MAREA** | Fisch (Konserve, gekühlt, TK) | Dunkelblau #0F2E5C, Gold #D4A830 |
| **SUNNY CRUNCH** | Chips, Flips, Salzgebäck | Gelb #FFCC00 mit Sorte farbig |
| **NUSSPIRAT** | Nüsse, Studentenfutter | Dunkelblau, Orange |
| **QUELLGRUND** | Mineralwasser | Weiß, Blau #1C63B7 (Sorte: Grün/Hellblau/Rot) |
| **STREAM** | Cola, Limo | Rot #C8102E (Cola), Orange, Gelb |
| **RIO D'ARGENTO** | Säfte | Weiß, Silber #B9BEC3, Fruchtbild |
| **KRONENKARL** | Bier | Weiß, Rot #B01E23, Krone |
| **PERLWERK** | Sekt | Schwarz, Gold |
| **SOLANERO / RIVA BIANCA / RHEINSTUFE** | Wein (Rot / Weiß / Riesling) | Kartondruck |
| **MÖWENKLIFF** | Matjes, Heringe | Weiß, Blau, Möwe |
| **MEIN FLEISCHERHOF** | Frischfleisch | Weiß, Rot #C8102E, Metzger-Schild |
| **HOFGEFLÜGEL** | Geflügel | Gelb #F2C200, Weiß |
| **GUT VIER LINDEN** | Wurst, Schinken, Eier | Grün #2F5E2B, Weiß, vier Bäume |
| **MILVANO** | Milch, Joghurt, Quark, Butter, Sahne | Weiß, Blau #1F5FB0, Kuh-Silhouette |
| **KÄSEGLOCKE** | Käse | Gelb #F7C948, Dunkelblau |
| **ALL YEARS** | TK-Gemüse, Pommes | Hellblau #6CB4E4, Weiß |
| **PIZZORRO** | TK-Pizza | Schwarz, Rot, Holzofen-Bild |
| **MUCCINO** | Eis | Rosa, Hellblau |
| **TANDEX** | Waschen, Putzen | Blau #1F5AA6, Grün |
| **SOFTIVO** | Toilettenpapier, Küchenrolle | Weiß, Hellblau |
| **MIAUZO / WUFFIO** | Katzen- / Hundefutter | Lila / Braun |

Geprüft: Keiner dieser Namen steht in der Eigenmarken-Liste von Aldi Nord, Aldi Süd und Lidl (Stand 2022), und keiner kollidiert mit den SPARFIX-Namen im Projekt. Eine Websuche nach QUELLGRUND, MILVANO, GOLDHALM, CHOCAMOUR, BARISTELLO und SUNNY CRUNCH fand keine Marke dieses Namens. Eine Markenregister-Prüfung ist das nicht.

---

## 2. Gemeinsame Bauteile
- **Tray** `NP_Tray`: Karton 40 × 30 × H (H je Ware 3–12 cm), Vorderwand gezackt abgerissen. Varianten 30 × 20, 60 × 40.
- **Preisschild** an der Preisleiste: weiß 8 × 4 cm, schwarze Ziffern. Aktionsware: rot `MAT_N_PriceRail_Promo` mit weißer Schrift.
- **Dose** 850 ml: Ø 9,9 × 11,9 (Standarddose 800 g). Dose 425 ml: Ø 7,3 × 11,0. Dose 212 ml: Ø 7,3 × 5,8. Rand silber Metallic 1.0, Aufreißring als Torus Ø 3.
- **Becher**: Kegelstumpf, 12 Segmente, Deckel 2 mm mit 3 mm Überstand.
- **Flaschen**: Rotationskörper 12 Segmente, Etikett als eigener Ring.

---

## 3. Obst & Gemüse

**Lage:** B1 (beide Reihen, 8 Stufenregale), U-Front (3), U-Rechts (1), C1-O Module 1–2 (Gondel). Jede Stufe 3 Kisten (60 × 40 × 18).

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| Bananen (lose) | Bananen | Staude aus 5 gebogenen Zylindern (je Ø 3,5 × 19, gebogen), Stiel braun | Gelb #F2D13A, Spitzen braun, kleiner blauer Aufkleber oval 2 × 1,3 |
| Äpfel 1-kg-Schale | Äpfel im Beutel/Schale | Kartonschale 20 × 15 × 7 mit 6 Kugeln Ø 7,5, Folie oben | Äpfel rot-gelb Verlauf #B8202A→#E6B800. Schale braun mit weißem Etikett „ÄPFEL 1 kg“ |
| Clementinen 1 kg (Netz) | Zitrusnetz | Netz-Beutel 18 × 12 × 22 mit 9 Kugeln Ø 6, Netz als Alpha-Textur | Orange #F28C1E, Netz rot #C8102E, oben Papp-Banderole weiß-grün |
| Kartoffeln 2,5 kg | Kartoffeln im Sack | Sack 28 × 12 × 40, oben gefaltet, unten bauchig | Papier braun #B48A5A mit Sichtfenster (Gitter-Alpha), Aufdruck grün „Kartoffeln festkochend“ |
| Zwiebeln 1 kg (Netz) | Zwiebeln | Netz 16 × 12 × 22, 8 Kugeln Ø 6 | Zwiebel #C58A3A, Netz gelb #F2C200 |
| Gurke | Salatgurke | Zylinder Ø 5 × 32, Enden gerundet, Folie glänzend | Dunkelgrün #2E6B2E |
| Paprika Mix 500 g | Paprika-Trio | Beutel 20 × 10 × 18 mit 3 Kugeln Ø 8 (rot, gelb, grün) | Durchsichtige Folie, Banderole weiß |
| Tomaten Rispe | Rispentomaten | Kartonschale 20 × 13 × 8, 6 Kugeln Ø 6 mit grünem Stielzweig | Rot #D2281E |
| Salat-Mix 200 g | Salattüte | Kissenbeutel 18 × 6 × 26 | Durchsichtig mit grünem Inhalt, oben grünes Band, weiße Schrift „SALAT-MIX“ |
| Champignons 400 g | Pilze in Schale | Schale 18 × 12 × 7, 10 Halbkugeln Ø 4, Folie | Weiß-beige #EDE5D6 |
| **GRÜNGUT Bio** Möhren 1 kg | Bio-Möhren | Beutel 18 × 6 × 30 mit 10 Kegeln (Ø 3 × 18) | Folie mit weißem Feld oben, hellgrünes Bio-Band, Möhren orange #EB7A1E |

**Belegung:**
- B1 Westreihe: Äpfel (Stufe 1), Clementinen (Stufe 2, Saison, viel), Birnen-Variante der Äpfel-Schale (grün-gelb) (Stufe 3). Ostreihe: Bananen (2 Stufenregale), Tomaten, Gurken, Paprika.
- U-Front: Salat-Mix, Champignons, GRÜNGUT-Ecke (Möhren, Äpfel-Bio).
- U-Rechts: Zitronen (kleinere gelbe Kugeln Ø 6), Avocados (grün-schwarz Ø 7 × 10), Ananas (Zylinder Ø 12 × 22 + Blattkrone).
- C1-O Mod. 1–2 (Gondel): Kartoffeln unten (z 0,12 und 0,45) in 2er-Stapeln, Zwiebeln und Knoblauch (Netz 8 × 6 × 12) oben.

---

## 4. Frisch & Fertig („To Go“)

**Lage:** offenes Kühlregal Wand links y 4,8–7,3 (vorn) und y 23,4–25,9 (hinten).

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **SNACK O'CLOCK** Sandwich | Dreieck-Sandwich | Dreiecks-Klarsichtbox 13 × 7 × 13 (rechtwinklig) | Weiß-transparent, oranges Band oben mit Uhr-Symbol, Brot hell #E9D3A3 mit Salat sichtbar |
| **SNACK O'CLOCK** Wrap | Wrap-Hälften | Schale 15 × 6 × 6, zwei Rollen Ø 5 | Oranges Etikett-Band |
| **SNACK O'CLOCK** Salatbecher | Salat to go | Becher mit Kuppeldeckel Ø 14 × 9 | Inhalt grün/rot/gelb sichtbar, Gabel im Deckel |
| **WONNEBERG** Kartoffelsalat 1 kg | Feinkostsalat | Eimerbecher Ø 15 × 10 mit Henkel-Kante | Dunkelrotes Etikett, goldene Schrift, Bild: Kartoffelsalat hellgelb |
| **WONNEBERG** Kräuterquark-Dip | Dip | Becher Ø 9 × 6 | Weiß mit grünen Kräuter-Punkten |
| **MEIN GRÜNER TAG** Falafel | Veggie-Snack | Schale 18 × 12 × 4, Folie | Grünes Etikett, Bild braune Kugeln |
| Smoothie 250 ml | Smoothie-Flasche | Flasche Ø 6 × 16 | Farbe je Sorte (grün, rot, gelb), weißes Etikett-Band „SNACK O'CLOCK“ |

**Belegung:** vorn: Sockelauslage Salatbecher; z 0,55 Sandwiches; 0,90 Wraps; 1,25 Smoothies; 1,60 Dips. Hinten: z 0,35 Kartoffelsalat (für Silvester viel, 2-fach gestapelt), 0,55–0,90 weitere WONNEBERG-Salate (Nudelsalat gelb-rot, Fleischsalat rosa), 1,25 MEIN GRÜNER TAG, 1,60 Dips.

---

## 5. Frische Backwaren (Backstation)

**Lage:** `NX_Bakery` Wand links y 7,3–10,9, 20 Fächer (4 Spalten × 5 Reihen), Fach 80 × 50 × 35.

| Name | Form / Maß | Design |
|---|---|---|
| Brötchen | Ellipsoid 10 × 7 × 5, oben ein Schnitt | Goldbraun #C98A3E, Oberseite #B5762F |
| Körnerbrötchen | wie Brötchen | dunkler #8E5E30, helle Körnerpunkte |
| Brezel | Torus-Schleife aus 3 Bögen, Ø 15 | Dunkelbraun glänzend #6E3B1A, weiße Salzpunkte |
| Laugenstange | Zylinder Ø 3 × 22, Enden spitz | wie Brezel |
| Croissant | gebogener Kegel aus 5 Segmenten, 15 × 7 × 5 | Goldgelb #D89A3B |
| Baguette | Zylinder Ø 6 × 55, Kerben | Hell #D8A55A |
| Berliner (Silvester!) | Halbkugel Ø 9 × 5 | Goldbraun mit weißem Zuckerrand, kleiner roter Punkt (Marmelade) |
| Schokocroissant | wie Croissant, kürzer | mit dunklen Streifen #3B2416 |

**Belegung:** Spalten von links: 1 Brötchen/Körnerbrötchen, 2 Brezeln/Laugenstangen, 3 Croissants/Schokocroissants, 4 Berliner (ganze Spalte, 29.12.). Baguettes stehen senkrecht in einem Drahtkorb (Ø 40 × 50) unten. Pro Fach 8–15 Stück locker gehäuft. Regal „VOM VORTAG“: 2 Papiertüten-Stapel und 4 Brote.

---

## 6. Backwaren abgepackt

**Lage:** Wandregal links y 10,9–14,65 (3 Module).

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **GOLDHALM** Buttertoast 500 g | Toastbrot | Beutel 11 × 11 × 26, liegend, Knoten-Ende | Transparente Folie mit cremefarbenem Feld, goldgelbe Ähren, rote Schrift „Buttertoast“ |
| **GOLDHALM** Vollkorntoast | Toast | wie oben | Braunes Feld #8E5E30 |
| **GOLDHALM** Mehrkornbrot 500 g | Schnittbrot | Beutel 10 × 9 × 22 | Folie mit dunklem Brot, grünes Etikett |
| **GOLDHALM** Aufbackbrötchen 6 St. | Aufback-Brötchen | Beutel 25 × 10 × 18 | Klarsicht, gelbes Etikett |
| **KUCHENZEIT** Marmorkuchen | Kastenkuchen | Box 25 × 9 × 8 | Rosa-braunes Etikett, Bild Kuchenscheibe marmoriert |
| **KUCHENZEIT** Donuts 4 St. | Donuts | Klarsichtschale 22 × 11 × 5 | Rosa Glasur, bunte Streusel |
| Pumpernickel 500 g | Schwarzbrot | Pack 13 × 8 × 9 | Schwarz-goldene Folie |

**Belegung (z):** 1,50 Donuts, Kuchen · 1,15 Aufbackbrötchen · 0,80 Mehrkorn, Pumpernickel · 0,45 Vollkorntoast · 0,12 Buttertoast im Tray, 2-fach.

---

## 7. Frühstück

**Lage:** Wandregal links y 14,65–18,4 (3 Mod.) und Gondel A1 beide Seiten (je 4 Mod.).

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **BARISTELLO** Kaffee gemahlen 500 g | Vakuum-Kaffeepack | Ziegel 9 × 6 × 17 | Schwarz glänzend, Sortenband quer (Rot „Klassisch“, Gold „Crema“, Blau „Mild“), weiße Kaffeebohne |
| **BARISTELLO** Ganze Bohne 1 kg | Bohnenbeutel | Standbeutel 13 × 8 × 26 mit Ventil (Kreis Ø 2) | Schwarz, goldene Schrift |
| **BARISTELLO** Kapseln 16 St. | Kapselbox | Box 11 × 6 × 11 | Schwarz mit Farbfeld je Sorte |
| **NOUGATI** Nuss-Nougat 750 g | Nuss-Nougat-Creme | Glas Ø 10 × 14, weißer Deckel | Etikett braun mit Haselnüssen, weiße Schrift |
| **KNUSPERLINO** Cornflakes 750 g | Cornflakes | Karton 28 × 8 × 35 | Gelb, rote Schrift, Schale mit Flakes |
| **KNUSPERLINO** Schoko-Müsli 750 g | Müsli | Karton 20 × 7 × 30 | Braun #6B3E26 mit gelbem Band |
| **KONFIHOF** Erdbeer-Konfitüre 450 g | Konfitüre | Glas Ø 7,5 × 11, Deckel rot-weiß kariert | Cremefarbenes Etikett, rote Erdbeere |
| **KONFIHOF** Blütenhonig 500 g | Honig | Glas Ø 8 × 11, goldener Deckel | Honig #D99A1E, weißes Etikett |
| **KENSINGWELL** Schwarztee 25 Btl. | Teebox | Box 14 × 7 × 7 | Dunkelgrün mit Gold, Teetasse |
| Kakao-Pulver 800 g | Kakao | Dose Ø 12 × 15 | Gelb-braun, Bild einer Tasse Kakao |

**Belegung:**
- Wand: 1,50 Tee · 1,15 Honig · 0,80 Konfitüre (3 Sorten: Erdbeer, Kirsche dunkelrot, Aprikose orange) · 0,45 Nuss-Nougat · 0,12 Kakao im Tray.
- A1-W: Kaffee (alle 5 Böden, Packs stehend in Trays, Ganze Bohne unten).
- A1-O: Cornflakes und Müsli (Kartons hoch, 0,80–1,50), unten Haferflocken (Papiertüte 15 × 7 × 24, blau-weiß).
- Kopfregal A1: Kapseln.

---

## 8. Süßwaren

**Lage:** Wandregal links y 18,4–23,4 (4 Mod.), Gondel A3-W (4 Mod.), Quengelfach an jeder Kasse.

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **CHOCAMOUR** Alpenmilch 100 g | Tafelschokolade | Tafel 16 × 1 × 7,5 (liegend im Tray, stehend im Display) | Hellblau #8EC6E8 (Vollmilch), Lila (Nuss), Rot (Zartbitter); weiße Schreibschrift „Chocamour“, Schokostück-Bild |
| **MOSBERG ROT** Edel-Zartbitter 125 g | Premium-Tafel | Box 18 × 1,2 × 8 | Dunkelrot mit Goldrand, schmale Goldschrift |
| **MOSBERG ROT** Pralinen 200 g | Pralinenschachtel | Box 20 × 13 × 3 | Dunkelrot, goldene Schleife |
| **BISCOTELLO** Butterkekse 200 g | Butterkeks | Pack 20 × 6 × 4,5 | Blau, gelbes Feld, Keks mit Zackenrand |
| **BISCOTELLO** Doppelkeks Kakao | Doppelkekse | Rolle Ø 6 × 17 (als Box mit runden Enden) | Dunkelblau, braune Kekse |
| **FRUCHTIX** Fruchtgummi 300 g | Fruchtgummi-Tüte | Beutel 16 × 5 × 24 | Weiß, Regenbogenbogen, bunte Bärchen-Formen |
| **WINTERZAUBEREI** Lebkuchen 500 g | Weihnachtsgebäck reduziert | Beutel 20 × 6 × 28 | Dunkelblau mit Goldsternen; **rote Reduziert-Aufkleber** (Kreis Ø 5 „-30 %“) |
| Schokoriegel 5er | Riegel-Multipack | Pack 15 × 9 × 3 | Je Sorte Farbe |
| Kaugummi-Dose | Kaugummi | Dose Ø 7 × 6 | Weiß-blau |

**Belegung:**
- Wand: 1,50 Pralinen · 1,15 MOSBERG ROT · 0,80 CHOCAMOUR (6 Sorten nebeneinander) · 0,45 Kekse · 0,12 Fruchtgummi im Tray.
- A3-W: Mod. 1–2 WINTERZAUBEREI-Restposten (Lebkuchen, Spekulatius = brauner Beutel), Mod. 3–4 Riegel und Fruchtgummi.
- Quengelfach Kasse: Riegel, Kaugummi, kleine CHOCAMOUR-Tafeln 40 g.

---

## 9. Trockene Lebensmittel

**Lage:** Gondel A3-O (4 Mod.).

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **CUCINELLA** Spaghetti 500 g | Nudeln | Pack 7 × 3 × 27 (flach) | Weiß, Band grün-weiß-rot, Sichtfenster |
| **CUCINELLA** Fusilli 500 g | Nudeln | Beutel 14 × 6 × 22 | Wie oben, Sichtfenster mit Spiralen |
| **CUCINELLA** Tomatensauce 400 g | Pastasauce | Glas Ø 7,5 × 12 | Rotes Etikett, grüner Deckel |
| **REISPERLE** Langkornreis 1 kg | Reis | Pack 13 × 6 × 20 | Weiß, blaues Band, Reiskörner |
| **MAHLGUT** Mehl 1 kg Type 405 | Mehl | Papiertüte 11 × 7 × 19 | Weiß mit blauem Feld, Ähre |
| **SÜSSGUT** Zucker 1 kg | Zucker | Papierpack 11 × 7 × 16 | Weiß, blaue Schrift |
| **OLIVELLA** Sonnenblumenöl 1 l | Öl | PET-Flasche Ø 8 × 28 | Goldgelbes Öl, grünes Etikett |
| **GUSTARIA** Pfeffer-Mühle | Gewürzmühle | Ø 5 × 12, Mahlwerk oben | Schwarz-gold |
| Raclette-/Fondue-Gewürz (Silvester) | Würzmischung | Beutel 10 × 2 × 14 | **GUSTARIA** schwarz, Bild Pfännchen |

**Belegung (z):** 1,50 Gewürze · 1,15 Öl, Saucen · 0,80 Nudeln · 0,45 Reis · 0,12 Mehl und Zucker in Trays, 2-fach.

---

## 10. Konserven

**Lage:** Gondel C1-W (8 Mod.).

| Name | Vorbild-Typ | Größe | Etikett-Design |
|---|---|---|---|
| **ERNTEKORB** Mais 285 g | Mais | Dose 425 ml | Grün, gelbe Maiskolben |
| **ERNTEKORB** Erbsen & Möhren | Gemüsemix | Dose 850 ml | Grün, Bild grün/orange |
| **ERNTEKORB** Kidneybohnen | Bohnen | Dose 425 ml | Grün, dunkelrote Bohnen |
| **CUCINELLA** Tomaten gehackt 400 g | Tomaten | Dose 425 ml | Rot #C8102E, Tomaten, Band grün-weiß-rot |
| **KESSELHOF** Erbseneintopf 800 g | Eintopf | Dose 850 ml | Braun-creme, Teller grüne Suppe |
| **KESSELHOF** Ravioli 800 g | Ravioli | Dose 850 ml | Gelb #F2C200 mit braunem Band, Ravioli in Sauce |
| **GOLDEN MAREA** Thunfisch 185 g | Thunfisch | Dose 212 ml (flach) | Dunkelblau, goldene Welle |
| Würstchen im Glas 6 St. | Würstchen | Glas Ø 8 × 18 | Würstchen sichtbar, **GUT VIER LINDEN**-Etikett grün |
| Gewürzgurken 720 ml | Gurkenglas | Glas Ø 9 × 16, Deckel gold | Etikett grün-gelb, Gurken sichtbar |

**Belegung:** Mod. 1–3 Gemüse (Dosen unten in Trays, 2-fach), Mod. 4–5 Tomaten und Ravioli, Mod. 6 Eintöpfe, Mod. 7 Fisch, Mod. 8 Gläser (Würstchen, Gurken, Rotkohl violett). Je Modul: Gläser oben (1,15–1,50), kleine Dosen Mitte, große Dosen unten.

---

## 11. Salzige Snacks

**Lage:** Gondel D1-O Module 4–8.

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **SUNNY CRUNCH** Chips Paprika 200 g | Chips-Tüte | Kissenbeutel 22 × 8 × 30 (aufgebläht, Subdivision auf Vorlage anwenden) | Gelb mit rotem Feld, Chips-Bild |
| **SUNNY CRUNCH** Chips gesalzen | Chips | wie oben | Gelb mit blauem Feld |
| **SUNNY CRUNCH** Erdnussflips 200 g | Flips | Beutel 20 × 8 × 28 | Gelb-orange, Flips |
| **SUNNY CRUNCH** Salzstangen 250 g | Salzstangen | Box 8 × 6 × 26 | Weiß-blau, Stangen |
| **SUNNY CRUNCH** Tortilla-Chips | Nachos | Beutel 20 × 8 × 28 | Schwarz mit Gelb |
| **NUSSPIRAT** Erdnüsse geröstet 500 g | Erdnüsse | Dose Ø 10 × 13 | Dunkelblau, oranges Band |
| **NUSSPIRAT** Studentenfutter 200 g | Nussmix | Standbeutel 14 × 6 × 20 | Dunkelblau mit Sichtfenster |
| Salsa-Dip 300 ml | Dip im Glas | Glas Ø 8 × 9 | Rot, Chili-Symbol |

**Belegung:** Chips oben (1,15 und 1,50, viele Tüten, Silvester-Menge), Flips/Tortilla 0,80, Salzstangen und Dips 0,45, Nüsse 0,12 in Trays.

---

## 12. Getränke

**Lage:** Gondel D1-O Module 1–3 (Säfte, Sirup) und Palettenblock E (34 Paletten, Seiten W und O).

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **QUELLGRUND** Mineralwasser 6 × 1,5 l | Wasser-Sixpack in Folie | Flasche Ø 9 × 32, 6er-Block 27 × 18 × 32 mit Folie (glänzend) und Griffloch | Weißes Etikett, blaue Welle; Kappe: Grün (still), Hellblau (medium), Rot (classic) |
| **STREAM** Cola 1,5 l | Cola | PET Ø 9 × 32, 6er-Folie | Rotes Etikett, weiße Welle-Schrift „STREAM“ |
| **STREAM** Orange-Limo 1,5 l | Limo | wie oben | Oranges Etikett |
| **STREAM** Cola Dose 0,33 l (24er-Tray) | Dosen-Tray | Dose Ø 6,6 × 11,5, Tray 40 × 27 × 12 + Folie | Rot |
| **RIO D'ARGENTO** Orangensaft 1 l | Saft | Karton 7 × 7 × 21 mit Schraubkappe | Weiß-silber, Orange-Bild |
| **RIO D'ARGENTO** Multivitamin 1 l | Saft | wie oben | Bunte Früchte |
| **KRONENKARL** Pils 0,5 l Dose | Bierdose | Dose Ø 6,6 × 16,8, 24er-Tray | Weiß, rote Krone |
| **KRONENKARL** Pils 20 × 0,5 l Kasten | Bierkasten | Kasten 40 × 30 × 27, 20 braune Flaschen (Ø 6,6 × 25) | Kasten rot #B01E23, weiße Krone |
| **PERLWERK** Sekt trocken 0,75 l | Sekt | Flasche Ø 8,5 × 30, Folie am Hals | Schwarz, Gold, Etikett schwarz-gold |
| Energy-Drink 0,25 l | Energy-Dose | Dose Ø 5,3 × 13,4, 4er | Silber-blau, Blitz |

**Belegung:**
- D1-O Mod. 1–3: Säfte (0,80–1,50), Energy (0,45), Sirup (0,12).
- Palettenblock E (pro Palette 1 Ware, Höhe der Ladung 1,0–1,2 m, Folie um die Ladung):
  - W-Reihe (zum Gang D–E): QUELLGRUND still/medium/classic (je 3 Paletten), STREAM Cola und Limo (4), KRONENKARL Dosen (2), KRONENKARL Kästen (2 Paletten, 4 Lagen).
  - O-Reihe (zum Tiefkühl-Gang): **PERLWERK Sekt** in Kartons à 6 (4 Paletten, Silvester!), Sekt alkoholfrei (1), Cola-Dosen (2), Säfte (3), restliche Wasser (7).

---

## 13. Wein

**Lage:** D3-W, 3 × `NX_WineRack`. **Wein nur in Kartons.**

| Name | Form / Maß | Design |
|---|---|---|
| **SOLANERO** Tinto 0,75 l | Karton à 6 Flaschen 25 × 17 × 31, oben offen, Flaschen Ø 7,5 × 30 sichtbar (dunkelgrün, rote Kapsel) | Kartondruck groß: „SPANIEN – ROTWEIN“ in Dunkelrot auf Kraftpapier |
| **RIVA BIANCA** 0,75 l | wie oben, Flaschen hellgrün, weiße Kapsel | „ITALIEN – WEISSWEIN“ in Grün |
| **RHEINSTUFE** Riesling 0,75 l | Schlegelflasche Ø 7,5 × 33, braun | „DEUTSCHLAND – RIESLING“ in Blau |
| Glühwein 1 l (Restposten) | Flasche Ø 8 × 28 | Dunkelrot, Sterne, roter Reduziert-Punkt |

**Belegung:** je Rack eine Sorte, 4 Ebenen × 3 Kartons.

---

## 14. Fisch

**Lage:** Kühlwand links y 25,9–28,4 (1 Modul).

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **GOLDEN MAREA** Räucherlachs 200 g | Räucherlachs | Flachpack 25 × 16 × 1,5 mit goldenem Karton-Rücken | Lachs orange #F08A4B mit weißen Fettlinien, dunkelblaues Band |
| **GOLDEN MAREA** Lachsfilet 2 St. | Frischfisch | Schale 20 × 14 × 4, Folie | Rosa Filets |
| **MÖWENKLIFF** Matjesfilets 300 g | Matjes | Becher eckig 15 × 11 × 5 | Weiß-blau, Möwe |
| **MÖWENKLIFF** Heringssalat 500 g | Heringssalat | Becher Ø 11 × 8 | Rosa-roter Salat, blaues Etikett |
| Garnelen 150 g | Garnelen | Schale 16 × 11 × 3 | Orange-rosa Garnelen |

**Belegung (z):** 1,70 Garnelen · 1,35 Heringssalat · 1,00 Matjes · 0,65 Lachsfilet · 0,30 Räucherlachs (viel, Silvester).

---

## 15. Fleisch

**Lage:** Rückwand x 0,3–10,3 (4 Module).

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **MEIN FLEISCHERHOF** Hackfleisch gemischt 500 g | Hack in Schale | Schale 20 × 14 × 4, Folie, Etikett oben | Hack rosa-rot #C45A5A (Displace-Bump), weißes Etikett mit rotem Metzger-Schild |
| **MEIN FLEISCHERHOF** Schweineschnitzel 4 St. | Schnitzel | Schale 24 × 17 × 3 | Rosa #E3A1A1 |
| **MEIN FLEISCHERHOF** Rinderhüftsteak 2 St. | Steak | Vakuumpack 20 × 14 × 3 auf schwarzem Karton | Dunkelrot #8E2B2B |
| **MEIN FLEISCHERHOF** Fondue-Fleisch-Platte 600 g | Fondue-Platte (Silvester) | Schale 30 × 22 × 4, 4 Fächer | Würfel rot, rosa, hell (Geflügel), Petersilie grün |
| **MEIN FLEISCHERHOF** Raclette-Platte 600 g | Raclette-Platte (Silvester) | Schale 30 × 22 × 4, dünne Scheiben gefächert | Rosa und rot, schwarzes Etikett „RACLETTE“ |
| **HOFGEFLÜGEL** Hähnchenbrustfilet 1 kg | Geflügel | Schale 26 × 18 × 5 | Hellrosa #F0C6B6, gelbes Etikett |
| **MEIN GRÜNER TAG** Veggie-Hack | Fleischersatz | Schale 18 × 12 × 4 | Grünes Etikett, braunes Hack |

**Belegung:** Modul 1 Geflügel, Modul 2 Hack und Schnitzel, Modul 3 **Fondue/Raclette** (alle 5 Böden, 29.12.), Modul 4 Steaks und Veggie. Schalen liegen, 2-fach gestapelt, Etikett nach vorn.

---

## 16. Wurst

**Lage:** Rückwand x 10,3–25,3 (6 Module, warmweiße Regalbeleuchtung).

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **GUT VIER LINDEN** Salami 200 g | Aufschnitt | Flachpack 20 × 13 × 1,5, Sichtfenster | Rote Scheiben mit weißen Punkten, grünes Etikett, 4 Bäume |
| **GUT VIER LINDEN** Kochschinken 200 g | Schinken | wie oben | Rosa Scheiben |
| **GUT VIER LINDEN** Wiener Würstchen 400 g | Würstchen | Vakuum 22 × 10 × 3, 8 Würstchen | Orange-braun #C46A3A |
| **GUT VIER LINDEN** Leberwurst 125 g | Streichwurst | Becher eckig 9 × 7 × 4 | Hellbeige |
| Fleischwurst-Ring 400 g | Fleischwurst | Torus Ø 14, Dicke 4, rote Pelle | Rot #B01E23, Clip |
| Antipasti-Platte 150 g | Antipasti | Schale 22 × 15 × 2 | Rot und dunkelrot gefächert, schwarzes Etikett |
| Mini-Salamis 10 St. | Snackwurst | Beutel 15 × 4 × 20 | Rot-weiß |

**Belegung:** Module 1–2 Aufschnitt (Salami, Schinken, je 5 Böden), Modul 3 Würstchen, Modul 4 Streichwurst, Modul 5 Fleischwurst und Snacks, Modul 6 Antipasti und Partyplatten.

---

## 17. Käse & Milch

**Lage:** rechte Wand y 20,5–28,0 (3 Module mit Türen) und D3-O (offenes Kühlregal, Premium-Käse).

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **MILVANO** Frische Vollmilch 1 l | Milch | Karton 7 × 7 × 20, Giebel mit Schraubkappe | Weiß, blaue Kuh-Silhouette, blaues Band (fettarm: hellblau) |
| **MILVANO** Joghurt 500 g | Joghurt | Becher Ø 10 × 9 | Weiß-blau, Fruchtfarbe je Sorte |
| **MILVANO** Speisequark 500 g | Quark | Becher Ø 11 × 7 | Weiß mit blauem Deckel |
| **MILVANO** Deutsche Markenbutter 250 g | Butter | Box 12 × 6 × 3,5 | Gold-gelb #F2C94C, blaue Schrift |
| **MILVANO** Schlagsahne 200 g | Sahne | Becher eckig 7 × 5 × 9 | Weiß, rote Schrift |
| **KÄSEGLOCKE** Gouda Scheiben 400 g | Käse-Scheiben | Pack 18 × 12 × 2 | Gelb, dunkelblaues Band |
| **KÄSEGLOCKE** Raclette-Käse 400 g | Raclette (Silvester) | Pack 18 × 12 × 2 | Orange-gelb, Pfännchen-Bild |
| **KÄSEGLOCKE** Camembert 125 g | Weichkäse | Rundschachtel Ø 11 × 3 | Weiß-grün |
| Premium-Käse am Stück | Hartkäse | Keil 12 × 7 × 5, schwarze Folie | Goldenes Etikett, schlicht (Premium-Regal minimalistisch) |
| Eier 10 St. **GUT VIER LINDEN** | Eier | Karton 24 × 11 × 7 | Grauer Pappkarton, grünes Etikett |

**Belegung:**
- Rechte Wand Modul 1 (y 20,5–23,0): Milch (alle Böden, 2-fach). Modul 2: Joghurt, Quark, Sahne. Modul 3: Butter (0,30), Gouda, **Raclette-Käse** (1,00–1,70, viel), Camembert.
- D3-O: Premium-Käse (Böden 0,90–1,60), Eier in der Sockelauslage.

---

## 18. Tiefkühl

**Lage:** rechte Wand y 8,0–20,5 (5 Module).

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **ALL YEARS** Erbsen 1 kg | TK-Gemüse | Beutel 20 × 6 × 30 | Hellblau, Erbsen grün, Eiskristall-Ecke |
| **ALL YEARS** Pommes Frites 2,5 kg | Pommes | Beutel 30 × 9 × 40 | Hellblau-gelb, Pommes |
| **PIZZORRO** Holzofen-Pizza Salami | TK-Pizza | Karton 30 × 30 × 4 | Schwarz, rote Schrift, Pizza-Bild |
| **GOLDEN MAREA** Fischstäbchen 15 St. | Fischstäbchen | Karton 22 × 13 × 5 | Dunkelblau, goldene Stäbchen |
| Party-Snacks 40 St. | Mini-Frühlingsrollen/Partysnacks (Silvester) | Karton 30 × 20 × 6 | Schwarz mit Goldsternen, Snack-Bild |
| **MUCCINO** Vanille-Eis 2 l | Eis | Schale 20 × 14 × 10 | Rosa-hellblau, Eiskugel |
| **MUCCINO** Eis am Stiel 6 St. | Stieleis | Karton 18 × 12 × 5 | Hellblau |
| Kräuterbaguette 2 St. | TK-Baguette | Karton 32 × 10 × 5 | Grün-weiß, Baguette |

**Belegung:** Modul 1 Pizza (Kartons stehend in Körben), Modul 2 **Party-Snacks und Kräuterbaguette** (Silvester), Modul 3 Gemüse und Pommes, Modul 4 Fisch, Modul 5 Eis. Körbe randvoll, Ware liegt.

---

## 19. Haushalt (Non-Food, steht im Grundriss)

**Lage:** Gondel C1-O Module 5–8 und D1-W (8 Mod.).

| Name | Form / Maß | Design |
|---|---|---|
| **SOFTIVO** Toilettenpapier 10 Rollen | Pack 40 × 20 × 25 (10 Zylinder Ø 11 × 10 in Folie) | Weiß, hellblaues Folienfeld |
| **SOFTIVO** Küchenrolle 4 St. | Pack 22 × 22 × 24 | Weiß, blaue Punkte |
| **TANDEX** Waschmittel 20 WL | Karton 20 × 9 × 26 mit Griff | Blau-grün |
| **TANDEX** Spülmittel 500 ml | Flasche 7 × 4 × 22 | Grün durchscheinend |
| **TANDEX** Allzweckreiniger 1 l | Flasche 10 × 6 × 26 | Blau |
| Müllbeutel 35 l | Rolle im Karton 12 × 7 × 12 | Schwarz-gelb |
| Alufolie 30 m | Box 30 × 5 × 5 | Silber-blau |

**Belegung:** D1-W: Mod. 1–3 Toilettenpapier (unten 2-fach) und Küchenrolle, Mod. 4–6 Waschmittel, Mod. 7–8 Reiniger, Spülmittel. C1-O Mod. 5–8: Folien, Müllbeutel, Tücher.

## 20. Tiernahrung

**Lage:** Gondel C1-O Module 3–4.

| Name | Form / Maß | Design |
|---|---|---|
| **MIAUZO** Katzenfutter 4 × 100 g | Schälchen 10 × 7 × 3 im 4er-Karton | Lila, Katzenkopf |
| **MIAUZO** Trockenfutter 2 kg | Beutel 22 × 9 × 32 | Lila |
| **WUFFIO** Hundefutter Dose 800 g | Dose 850 ml | Braun, Hundekopf |
| **WUFFIO** Kauknochen | Beutel 15 × 3 × 25 | Braun-orange |

---

## 21. Kasse
- Quengelfach jeder Kasse: Abschnitt 8.
- Kassen-Aufsatz über dem Band: Fächer mit Geschenkkarten (Karten 8,5 × 5,4 an Haken, bunt), Tabak nur als neutrale graue Schachteln ohne Marke.

---

## 22. Abnahme
- [ ] Skript läuft fehlerfrei, alle Waren sind Linked Duplicates ihrer Vorlage, Reihen per Geometry Nodes.
- [ ] Nur die Namen aus Abschnitt 1, kein echter Markenname, kein echtes Logo, keine Fotos.
- [ ] Jede Abteilung steht am Ort aus Teil 2; jede Ware hat Form, Größe und Hauptfarbe wie beschrieben und ist auf den Kontrollbildern unterscheidbar.
- [ ] Ware steht in offenen Umkartons, Wein nur in Kartons, Getränke auf Paletten.
- [ ] Silvester-Bezug sichtbar: Sekt-Paletten, Raclette/Fondue, Party-Snacks, Berliner, Kartoffelsalat.
- [ ] Dreiecke gezählt: Waren gesamt unter 1,2 Mio.
