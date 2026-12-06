# AUFTRAG AN DICH (Terminal-Agent)

Fülle im Blender-Discounter „SPARFIX“ die Abteilung **Fertiggerichte** mit Produkten:
1. Gibt es `build_sparfix.py` / `sparfix.blend` schon, erweitere das Skript um eine Funktion `build_ready_meals()` und rufe sie nach `build_sales_floor()` auf. Gibt es sie nicht, schreibe `build_ready_meals.py`, das nur das Regal und die Kühlmodule aus Abschnitt 2 plus alle Produkte in eine leere Szene baut.
2. Ausführen mit `blender --background --python <skript>.py`, `.blend` speichern, eine Kontrollaufnahme `renders/fertiggerichte.png` rendern (Kamera auf (17.6, 15.1, 1.5), Blick nach +X auf das Regal).
3. Prüfe die Abnahme in Abschnitt 6.

**Regeln:**
- Alle Produkte sind **erfundene Nachmache-Marken**. Keine echten Logos, keine echten Markennamen, keine Fotos. Man soll am Aussehen (Form, Größe, Farben, Aufbau der Packung) erkennen, welches Produkt gemeint ist, aber Name und Design sind geändert.
- 1 Einheit = 1 m. Maße unten in **cm**, im Skript durch 100 teilen.
- Jedes Produkt einmal als Vorlage bauen (Collection `PRODUCT_TEMPLATES`, ausgeblendet), im Regal nur **Linked Duplicates**. Collection für alles Sichtbare: `READY_MEALS`.
- **Flüssige Ansicht:** Modifier (Fase, Subdivision, Displace) nur auf der Vorlage und dort anwenden (Apply); Duplikate tragen keine Modifier. Lange gleiche Reihen (Dosen, Flaschen, Kartons, Palettenlagen) per Geometry Nodes „Instance on Points“. Eine Ware unter 300 Dreiecke, Rundkörper 12 Segmente, Etiketten einer Abteilung in einem gemeinsamen Texture-Atlas.
- Etiketten: pro Produkt ein kleines Bild (256 × 256 px) im Skript über `bpy.data.images.new` erzeugen und mit Pixeln füllen: Farbflächen und Bänder wie beschrieben, das „Essensbild“ als einfache Formen (Kreis = Teller, kleine Flecken = Essen). Schrift direkt ins Etikett-Bild malen (keine Text-Objekte auf Waren, sonst ruckelt die Ansicht). Kein Text kleiner als 1 cm, sonst weglassen.
- Low-Poly: Dosen 12 Segmente, Becher 12 Segmente, Kartons als Box mit 2 mm Fase.

**Hinweis:** Fast alle Maße und alle Farbwerte sind **Schätzungen** nach Fotos. Gesichert sind nur die Füllmengen und die Standarddose für 800 g (Ø 9,9 × 11,9 cm). Die genaue Regalbelegung ist eine Annahme.

---

## 1. Lage im Laden

- **Trockene Fertiggerichte und Konserven:** Längsregal `AIS_Gondola_04` (x = 20,5 m, y 12,6–26,35), Westseite (Regalfront zeigt nach −X, Front bei x = 20,0). Abschnitt **y 12,6–17,6** (5 m, Modul 1–4). *Annahme.*
- **Gekühlte Fertiggerichte:** Kühlwand an der Rückwand, Module `COOL_Wall_05` und `_06` (x 11–16, y 29,6–30,6). *Annahme.*
- Dosen stehen unten in offenen Papp-Trays, Kartons und Beutel weiter oben, Becher in Augenhöhe.

## 2. Möbel (nur bauen, falls noch nicht vorhanden)

**Regalabschnitt `RM_Shelf`** (je Modul 1,25 m breit, 4 Module = 5 m), Tiefe pro Seite 0,9 m, Höhe 1,8 m, `MAT_Shelf_DarkMetal` (#3A3D40, Metallic 0.6, Rough 0.45), Rückwand `MAT_Shelf_WoodBack` (#C9B08A).
Böden (Oberkante) auf z = 0,12 / 0,45 / 0,80 / 1,15 / 1,50 m, je 0,85 m tief, 3 cm dick. An jeder Bodenkante eine weiße Preisleiste 4 cm hoch mit elektronischen Preisschildern (8 × 4 cm, weiß mit dunklem Feld) unter jedem Produkt.

**Kühlmodul `RM_Cooler`** (2,5 × 1,0 × 2,2 m), weiß #E8E8E8, 2 Glastüren, 5 Böden auf z = 0,3 / 0,7 / 1,1 / 1,5 / 1,9 m, Innenlicht als Emission (kühlweiß, Stärke 3).

**Papp-Tray `RM_Tray`**: offene Schale 3 cm hoch, Pappe #B0855A, passend für 2 × 3 Dosen bzw. 3 Kartons.

---

## 3. Produkte – trockenes Regal

Spalten: **Name im Spiel** | erkennbares Vorbild (nur zur Orientierung, nicht ins Modell schreiben) | Form und Maß (B × T × H in cm) | Design.

### 3.1 Nudelgerichte im Karton
| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **COMBELLO Spaghetti mit Tomatensauce**, 397 g | Discounter-Eigenmarke „Spaghetti-Fertiggericht“ | Stehender Karton 10 × 6 × 26,5 | Grundfarbe Gelb #F2C200. Oben rotes Band #D52B1E (5 cm) mit weißem Schriftzug „COMBELLO“ in einem gelb umrandeten Schild. Darunter groß rot „SPAGHETTI“. Mitte: runder weißer Teller mit Spaghetti (hellgelb #F3D27A) und roter Sauce (#C1281C), Basilikumblatt grün. Unten links grünes Abzeichen „2–3 Portionen“. Seiten gelb. |
| **MIRABELLI Spaghetti Klassiker**, 5 Portionen 610 g | bekannter Spaghetti-Klassiker im Karton | Stehender Karton 13 × 7 × 28 | Grundfarbe Hellgelb #F6E27A. Oben grüner Schriftzug „Mirabelli“ #2E8B3A mit kleinem Akzent über dem a. Darunter rotes Banner „Klassiker“. Mitte großer Teller Spaghetti mit Tomatensauce. Unten grünes Band #2E8B3A mit weißer Schrift „5 Portionen“. |

### 3.2 Beutel (Standbeutel mit Bodenfalte)
| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **KANTIA Pasta al gusto Bolognese**, 167,5 g | Discounter-Eigenmarke Nudel-Snack im Beutel | Standbeutel 16 × 6 × 22, oben 2 cm Siegelnaht | Creme #F4E9C8. Oben links rotes Feld #C8102E mit weißer Schreibschrift „Kantia“ auf grünem Unterstrich #2E7D32. Rote Schrift „Pasta Bolognese“ links. Rechts unten Haufen Spiralnudeln (#E9B85C) mit roter Sauce. Roter Kreis-Sticker oben rechts „NEU“. |
| **VITASIO Gebratene Nudeln Sweet & Sour**, 125 g | Discounter-Eigenmarke Asia-Nudeln | Standbeutel 15 × 5 × 21 | Schwarz #141414 mit dunkelgrauem Bambusmuster. Oben gelb-orange gebogenes Band #F5A300 mit roter Schrift „VITASIO“. Weiß groß „Gebratene Nudeln“, darunter rotes Schild #D32F2F „Sweet & Sour“. Unten dunkle Schale mit Nudeln und Gemüsestücken (orange, grün). |
| **MOGGI Mystic Asia Gebratene Nudeln**, 124 g | bekannte Asia-Nudeln im Beutel | Standbeutel 15 × 5 × 21 | Schwarz #101010, Hintergrund mit Nudeln (gelb #E8B24A) und Stäbchen. Mitte rotes Oval #D2001F mit gelbem Rand #FFD200 und gelber Schrift „MOGGI“, darunter goldene Schrift „MYSTIC ASIA“. Oben rechts gelb „Gebratene Nudeln“. |

### 3.3 Becher (Instant)
| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **KANTIA Fix-Terrine Rahm-Nudeltopf**, 45 g | Discounter-Eigenmarke 5-Minuten-Becher | Kegelstumpf-Becher Ø oben 11, Ø unten 8, Höhe 9; Deckel als Folie | Becher gelb #F4C400, Deckel gelb mit rotem „Kantia“-Feld und Bild einer Schale Nudeln in heller Sauce. Sorten-Variante: gleiche Form, Bild mit Brokkoli (grün), Spaghetti (rot), Hühner-Nudeln (hellgelb). |
| **McKENLEY Noodles Cheese & Herbs** | Discounter-Eigenmarke „American Style“ Becher | Becher Ø oben 11, Ø unten 8, Höhe 9 | Graublau #5A6B7D mit weißer Freiheitsstatue-Silhouette als Strichzeichnung, oranges Band oben #E8711A mit weißer Schrift „McKENLEY AMERICAN WAY“. Gelbe Schrift „Cheese & Herbs“. |

### 3.4 Menüschalen im Karton (Mikrowelle)
| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **VITASIO Thai Chicken Panong mit Jasminreis**, 400 g | Discounter-Eigenmarke Asia-Menü | Liegender Karton 19 × 14 × 5, im Regal stehend mit großer Seite nach vorn | Schwarz #151515. Oben rotes Band #C8102E mit gelbem Bogen „VITASIO“ und gelber Schrift „Thai“. Oranges Etikett #F08A00 „Chicken Panong“. Bild: weißer Reis links, Hähnchen in Currysauce (#C76A1E) rechts. Kleine Flagge rot-weiß-blau links. |
| **KANTIA Asia-Menü Huhn süß-sauer**, 375 g | Discounter-Eigenmarke Asia-Menüschale | Karton 19 × 14 × 5, stehend | Gelb-orange Verlauf #F6B200→#F7D35A mit feinem asiatischem Linienmuster. Kleines „Kantia“-Logo oben rechts. Rotes Band „HUHN SÜSS-SAUER“. Bild: Reis und Hähnchen mit Paprikastücken. Variante „Huhn Curry“: gelbes Band. |
| **SOMMER WASSERMANN Meine Königsberger Klöße**, 450 g | bekannte Marke, Mikrowellen-Menü | Karton 20 × 15 × 5, stehend | Creme-Gelb #F3E7B0. Oben links rotes Logo-Feld #C8102E mit weißer Schrift „Sommer Wassermann“. Groß dunkelgrüne Schreibschrift #1F5130 „Meine Königsberger Klöße“. Bild: weiße Fleischklöße in heller Sauce mit Kapern, Reis daneben. |

### 3.5 Dosen
Dose 800 g: **Ø 9,9 × 11,9 cm** (Standarddose). Dose 400 g: Ø 7,3 × 11,0 cm (*Schätzung*). Deckel mit Aufreißring (Torus Ø 3 cm), Rand Silber #C8CCD0 Metallic 1.0. Etikett umlaufend, Höhe = Dosenhöhe minus 1 cm.

| Name | Vorbild-Typ | Größe | Etikett-Design |
|---|---|---|---|
| **COMBELLO Ravioli in Tomatensauce**, 800 g | Discounter-Eigenmarke Ravioli | Dose 800 g | Gelb #F2C200, oben rotes Band #D52B1E mit „COMBELLO“, rote Schrift „Ravioli“, Bild: Schüssel mit Ravioli (#E9A04A) in roter Sauce. |
| **MOGGI Ravioli in Tomatensauce**, 800 g | bekannte Ravioli-Dose | Dose 800 g | Gelb #FFCC00, oben rotes Oval-Logo #D2001F mit gelber Schrift „MOGGI“, darunter rot „Ravioli“, Bild: viele Ravioli in roter Sauce über die halbe Etikettbreite. |
| **KANTIA Erbseneintopf**, 800 g | Discounter-Eigenmarke Eintopf | Dose 800 g | Creme #EFE6C6 mit grünem Band unten #4C8C2B, rotes „Kantia“-Feld oben, grüne Schrift „Erbseneintopf“, Bild: Teller mit grüner Erbsensuppe und Wurstscheiben. Variante „Chili con Carne“: rot-weißes Etikett. |
| **EROSKO Hühner-Nudel-Pott**, 800 g | bekannte Eintopf-Marke | Dose 800 g | Gelbgrün #C9D63A, dunkelgrüne Schrift #1E4D2B „Hühner-Nudel-Pott“, rotes liegendes Oval-Logo #D52B1E mit weißer Schrift „Erosko“, Bild: Suppenteller mit Nudeln, Möhren (orange), Erbsen (grün). |
| **VIERSTERN Kesselgulasch**, 400 g | bekannte Fleischkonserven-Marke (Original hat 3 Sterne) | Dose 400 g | Dunkelgrün #1E3B20 mit Gemüse-Hintergrund. Oben rotes Schild #C8102E mit **vier** weißen Sternen und weißer Schrift „VIERSTERN“. Weiß groß „Kesselgulasch“, darunter „mit Kartoffeln und Paprika“. Bild unten: Gulasch-Stücke (#7A2E12), Paprika rot/grün. |

---

## 4. Produkte – Kühlwand

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **CHIEF CHOICE Lasagne Bolognese**, 1 kg | Discounter-Eigenmarke Kühl-Lasagne | Schale mit Kartonhülle 25 × 19 × 6, **liegend** | Dunkelblau #1B2F6B. Weiße Großschrift „LASAGNE BOLOGNESE“ links. Bild rechts: Lasagne-Stück (Schichten hellgelb/rot, Käse goldbraun #D9A441) auf Gabel. Kleines dunkles Quadrat-Logo „Chief Choice“ oben links. Farbiger Nährwert-Balken (5 Felder grün→rot) unten rechts. |
| **CHIEF CHOICE Hähnchen-Geschnetzeltes**, 400 g | Discounter-Eigenmarke Kühl-Menü | Schale mit Kartonhülle 22 × 16 × 4,5, **stehend**, leicht nach hinten gelehnt (10°) | Goldbeige #D8B26A. Oben schwarzes Etikett #151515 mit weißer Schrift „Hähnchen-Geschnetzeltes“. Bild: dunkler Teller mit Nudeln und heller Rahmsauce, Champignons (weißlich). Dunkles „Chief Choice“-Quadrat oben links. Nährwert-Balken unten. |

---

## 5. Regalbelegung

Regal `AIS_Gondola_04`, Westseite, y 12,6–17,6 (y wächst nach rechts, wenn man vor dem Regal steht). Front bei x = 20,0. Produkte stehen bis 2 cm hinter der Bodenkante, Reihen nach hinten auffüllen (Tiefe 0,85 m). Abstand zwischen Produkten 1 cm, zwischen Sorten 3 cm.

| Boden (z) | y 12,6–13,85 | y 13,85–15,1 | y 15,1–16,35 | y 16,35–17,6 |
|---|---|---|---|---|
| 1,50 | MIRABELLI Spaghetti | COMBELLO Spaghetti | KANTIA Pasta al gusto (Bolognese + 2 Varianten) | MOGGI Mystic Asia, VITASIO Gebratene Nudeln |
| 1,15 | KANTIA Fix-Terrine (4 Sorten, je 2 Reihen gestapelt) | McKENLEY Noodles | VITASIO Thai Chicken Panong | KANTIA Asia-Menü (2 Sorten) |
| 0,80 | SOMMER WASSERMANN Königsberger Klöße | VIERSTERN Kesselgulasch (2-fach gestapelt) | EROSKO Hühner-Nudel-Pott | KANTIA Chili-Variante |
| 0,45 | COMBELLO Ravioli in Trays | MOGGI Ravioli | KANTIA Erbseneintopf in Trays | KANTIA Erbseneintopf in Trays |
| 0,12 | Umkarton-Stapel: COMBELLO Spaghetti im offenen blauen Display-Karton (#1F3A93, 40 × 30 × 25) | COMBELLO Ravioli in Trays, 2-fach gestapelt | EROSKO in Trays | KANTIA Erbseneintopf, 2-fach gestapelt |

Kühlwand `COOL_Wall_05` (x 11–13,5): Böden 0,7–1,5 mit CHIEF CHOICE Lasagne liegend, 2-fach gestapelt. `COOL_Wall_06` (x 13,5–16): Böden 0,7–1,5 mit CHIEF CHOICE Geschnetzeltes stehend.

Füllgrad: 85 % der Plätze voll, 15 % zufällig leer (vorne fehlt ein Produkt, dahinter steht eins). Zufalls-Drehung ±3° um Z.

---

## 6. Abnahme
- [ ] Skript läuft fehlerfrei, alle Produkte sind Linked Duplicates ihrer Vorlage.
- [ ] Kein echter Markenname, kein echtes Logo, keine Fotos. Nur die Namen aus dieser Datei.
- [ ] Jedes Produkt hat die angegebene Form, Größe und Hauptfarbe und ist auf der Kontrollaufnahme unterscheidbar.
- [ ] Dosen unten, Kartons und Beutel oben, Kühlprodukte in der Kühlwand.
- [ ] Polygonzahl der Abteilung unter 200.000.
