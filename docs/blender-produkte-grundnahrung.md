# AUFTRAG AN DICH (Terminal-Agent)

Fülle im Blender-Discounter „SPARFIX“ die Abteilung **Grundnahrungsmittel** (Nudeln, Reis, Mehl, Öl, Saucen, Gewürze, Suppen, Fixprodukte):
1. Gibt es `build_sparfix.py` schon, ergänze eine Funktion `build_staples()` und rufe sie nach den Möbeln auf. Gibt es das Skript nicht, schreibe `build_staples.py`, das die Gondeln aus Abschnitt 2 und alle Waren in eine leere Szene baut.
2. Ausführen mit `blender --background --python <skript>.py`, `.blend` speichern, Kontrollbilder `renders/grundnahrung_a.png` (Kamera (15.1, 16, 1.5), Blick nach −X auf Gondel 02 O) und `renders/grundnahrung_b.png` (gleiche Stelle, Blick nach +X auf Gondel 03 W).
3. Abnahme in Abschnitt 7 prüfen.

**Regeln:**
- Alle Marken sind **erfundene Nachmache-Marken**. Keine echten Logos, keine echten Markennamen, keine Fotos. Form, Größe, Farben und Aufbau sollen an das Vorbild erinnern.
- 1 Einheit = 1 m, Maße unten in **cm**.
- Jede Ware einmal als Vorlage (Collection `PRODUCT_TEMPLATES`, ausgeblendet), aufstellen als **Linked Duplicates**. Sichtbares in Collection `STAPLES`.
- **Flüssige Ansicht:** Modifier (Fase, Subdivision, Displace) nur auf der Vorlage und dort anwenden (Apply); Duplikate tragen keine Modifier. Lange gleiche Reihen (Dosen, Flaschen, Kartons, Palettenlagen) per Geometry Nodes „Instance on Points“. Eine Ware unter 300 Dreiecke, Rundkörper 12 Segmente, Etiketten einer Abteilung in einem gemeinsamen Texture-Atlas.
- Kartons als Box mit 2 mm Fase. Beutel als Kissenform (Box mit Subdivision 2, an den Siegelnähten flach gedrückt). Flaschen als Rotationskörper aus einem Profil (Lathe), 12 Segmente.
- Etiketten als im Skript erzeugtes Bild (512 × 256 px), Schrift direkt ins Etikett-Bild malen (keine Text-Objekte auf Waren), kein Text unter 1 cm.

**Hinweis:** Gesichert sind Produkte, Füllmengen und Verpackungsart nach Fotos. Alle Maße, Farbwerte und die Belegung sind **Schätzungen**.

---

## 1. Lage im Laden
- **Gondel 02, Ostseite** (Front bei x = 13,8, zeigt nach +X), y 12,6–26,35: Nudeln, Reis, Mehl, Zucker.
- **Gondel 03, Westseite** (Front bei x = 16,4, zeigt nach −X), y 12,6–26,35: Öl, Essig, Saucen, Ketchup, Mayonnaise, Gewürze.
- **Gondel 04, Westseite**, y 17,6–26,35 (hinter den Fertiggerichten): Suppen, Brühen, Fixprodukte.
- Böden z = 0,12 / 0,45 / 0,80 / 1,15 / 1,50.

## 2. Möbel
Gondel wie in der Einrichtungsdatei. Für Gewürze an Gondel 03 W in Modul 10–11 auf z 1,15 und 1,50 je ein **Gewürz-Einsatz**: Stufenboden 125 × 30 mit 3 Stufen à 4 cm.

---

## 3. Nudeln, Reis, Mehl, Zucker (Gondel 02 O)

Hausmarke Nudeln **COMBELLO** (gleiche Marke wie bei den Fertiggerichten): dunkelblau #1B2F6B mit gelbem Schriftzug-Schild und rotem Rand.

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **COMBELLO Spaghetti**, 500 g | Nudel-Eigenmarke | Schmaler Karton 27 × 7 × 3,5 bzw. Folienbeutel 28 × 9 × 3 | Dunkelblau, gelbes Schild „COMBELLO“, Sichtfenster 15 × 3 mit Spaghetti #EBCB7A, Schrift „Spaghetti“ weiß |
| **COMBELLO Penne Rigate**, 500 g | Nudel-Eigenmarke | Kissenbeutel 18 × 7 × 26 (stehend) | Dunkelblau mit großem Sichtfenster (Penne sichtbar), gelbes Schild |
| **COMBELLO Fusilli**, 500 g | dito | Kissenbeutel 18 × 7 × 26 | dito, Fenster mit Spiralnudeln |
| **COMBELLO Tortiglioni**, 1 kg | dito | Kissenbeutel 22 × 9 × 30 | dito |
| **BARONI Spaghetti n.5**, 1 kg | bekannte italienische Nudelmarke | Karton 27 × 11 × 4,5 | Blau #1A4FA0, oben rotes Oval-Schild #D52B1E mit weißer Schrift „BARONI“, Fenster unten |
| **BIOLAND-FRISCH Vollkorn-Farfalle**, 500 g | Bio-Nudeln | Kissenbeutel 18 × 7 × 26 | Braun-beige #C9A46A, grünes Bio-Sechseck |
| **SONNENGOLD Langkornreis im Kochbeutel**, 8 × 125 g | Reis-Eigenmarke | Karton 19 × 7 × 23 | Weiß-hellgrün #DDEFD2, Bild Schale mit Reis, gelbe Sonne oben links |
| **SONNENGOLD Parboiled-Reis**, 1 kg | dito | Kissenbeutel 15 × 8 × 25 | Weiß mit grünem Band |
| **SONNENGOLD Milchreis**, 500 g | dito | Beutel 13 × 6 × 20 | Weiß-blau, Bild Milchreis mit Zimt |
| **ORYZO Basmati-Reis**, 1 kg | bekannte Reismarke | Karton 17 × 7 × 22 | Rot #C8102E mit goldenem Rand, Schrift „ORYZO“ weiß in Ellipse |
| **BELBACK Weizenmehl Type 405**, 1 kg | Mehl-Eigenmarke | Papiertüte 11 × 7 × 21, oben gefaltet | Weiß #F4F4F2 mit blauem Band #1F4E9A, Ährenbild gelb, Schrift „Weizenmehl 405“ |
| **BELBACK Dinkelmehl 630**, 1 kg | dito | dito | Weiß mit braunem Band #8A6A45 |
| **BELBACK Paniermehl**, 1 kg | dito | Karton 13 × 7 × 22 | Gelb-orange #F2A51E |
| **SÜSSWERK Zucker**, 1 kg | Zucker | Papierpaket 11 × 7 × 17 | Überwiegend Rot #D2232A mit weißem Feld und weißer Schrift „SÜSSWERK“ |

## 4. Öl, Saucen, Gewürze (Gondel 03 W)

Hausmarke **KANJA** (Saucen, Ketchup, Gewürze; Vorbild ist die Lidl-Marke für Saucen und Gewürze): rotes Feld #C8102E mit weißer Schreibschrift „Kanja“ auf grünem Unterstrich #2E7D32.

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **VITA D'ORO Rapsöl**, 1 l | Öl-Eigenmarke | PET-Flasche, rechteckig mit runden Ecken 8 × 6 × 28, Griffmulde, gelber Deckel | Inhalt gelb #E8C43A durchscheinend, Etikett gelb-grün mit Raps-Blüten |
| **VITA D'ORO Sonnenblumenöl**, 1 l | dito | dito | Etikett mit Sonnenblume |
| **PRIMADONNA Olivenöl extra nativ**, 750 ml | Olivenöl-Eigenmarke | Glasflasche eckig 6,5 × 6,5 × 30, dunkelgrün #1E3B20, Ausgießer | Etikett creme mit Olivenzweig, schwarze Schrift „PRIMADONNA“ |
| **PRIMADONNA Balsamico**, 500 ml | Essig | Glasflasche rund Ø 6 × 26, dunkel #2A1A14 | Etikett schwarz-gold |
| **KANJA Tomaten-Ketchup**, 500 ml | Ketchup-Eigenmarke | Kopfsteh-Squeezeflasche 7 × 5 × 19, Deckel unten weiß | Inhalt rot #B8141A, Etikett weiß mit Kanja-Feld und Tomatenbild |
| **KANJA Curry-Ketchup**, 400 ml | dito | dito, etwas kleiner 6,5 × 4,5 × 18 | Etikett gelb-orange |
| **HEINRICHS Tomato Ketchup**, 875 ml | bekannte Ketchupmarke | Squeezeflasche 9 × 6 × 23, Deckel weiß | Inhalt rot, schmales weißes Etikett mit Tomate, Schrift „HEINRICHS“ |
| **KANJA Delikatess-Mayonnaise**, 500 ml | Mayonnaise-Eigenmarke | Squeezeflasche 8 × 5,5 × 20, Deckel weiß | Inhalt creme #F2EBD0, Etikett blau-weiß mit Kanja-Feld |
| **MIRAKEL WHIP Classic**, 500 ml | bekannte Salatcreme | Glas Ø 9 × 12, Deckel blau #1A4FA0 | Etikett weiß-blau, Schrift „MIRAKEL WHIP“ rot |
| **COMBELLO Pasta-Sauce Toskana**, 350 g | Nudelsauce im Glas | Glas Ø 7,5 × 11, Deckel rot | Inhalt rot-orange, Etikett dunkelblau mit gelbem Schild |
| **KANJA Ajvar mild**, 370 ml | Ajvar | Glas Ø 7 × 11, Deckel gold | Inhalt rot-orange #C84A1E, Etikett rot |
| **KANJA Gewürze** (Paprika, Pfeffer, Zimt, Curry, Oregano) | Gewürzstreuer | Kunststoff-Streuer Ø 5 × 10, Klappdeckel | Deckel rot, Etikett weiß mit Kanja-Feld, Inhalt sichtbar: Paprika #C8361E, Pfeffer #3A3A3A, Zimt #8A5A2A, Curry #E8B23A, Oregano #5A6B2A |
| **KANJA Pfeffermühle**, 35 g | Gewürzmühle | Glas Ø 5 × 11 mit Mahlkopf schwarz | Inhalt schwarz-grau |

## 5. Suppen, Brühen, Fix (Gondel 04 W, y 17,6–26,35)

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **COQUILLE Erbsensuppe mit Würstchen**, 800 g | Suppen-Eigenmarke | Dose Ø 9,9 × 11,9 | Grün-blau #2E6B6B, Bild Teller Erbsensuppe, weiße Schreibschrift |
| **COQUILLE Linsensuppe**, 800 g | dito | dito | Braun-orange |
| **COQUILLE Tomatencremesuppe**, 400 g | dito | Dose Ø 7,3 × 11,0 | Rot |
| **KNOLL Fix Spaghetti Bolognese**, 46 g | bekannte Fix-Beutel | Flachbeutel 13 × 1 × 18 | Grün #2E8B3A mit gelbem Band #F2C200, Bild Teller Bolognese, weiße Schrift „KNOLL Fix“ |
| **KNOLL Fix Gulasch**, 54 g | dito | dito | dito, Bild Gulasch |
| **MAGGO fix & frisch Paprika-Schnitzel**, 35 g | zweite bekannte Fix-Marke | Flachbeutel 13 × 1 × 18 | Rot #D2001F mit gelbem Rand, Bild Schnitzel |
| **KNOLL activ Tomatencremesuppe**, 3 Beutel | Instant-Suppe | Karton 12 × 4 × 16 | Hellgrün, Bild Suppentasse rot |
| **KANJA Backerbsen**, 200 g | Suppeneinlage | Beutel 15 × 5 × 22 | Blau mit Fenster (gelbe Kugeln Ø 0,6) |
| **KANJA Gemüsebrühe**, 250 g | Brühe | Glas Ø 8 × 11, Deckel grün | Inhalt goldgelbes Pulver |

---

## 6. Belegung

**Gondel 02 O** (11 Module, Modul 1 bei y 12,6):

| Boden (z) | Modul 1–3 | Modul 4–6 | Modul 7–9 | Modul 10–11 |
|---|---|---|---|---|
| 1,50 | BIOLAND-FRISCH Farfalle, BARONI Spaghetti | COMBELLO Fusilli | SONNENGOLD Milchreis | SÜSSWERK Zucker |
| 1,15 | COMBELLO Spaghetti | COMBELLO Penne | ORYZO Basmati | BELBACK Paniermehl |
| 0,80 | COMBELLO Spaghetti | COMBELLO Tortiglioni | SONNENGOLD Kochbeutel-Reis | BELBACK Dinkelmehl |
| 0,45 | COMBELLO Penne im blauen Display-Karton 40 × 30 × 25 | COMBELLO Fusilli im Display-Karton | SONNENGOLD Parboiled | BELBACK Weizenmehl |
| 0,12 | Umkartons Nudeln | Umkartons | Reis im Umkarton | Mehl im Umkarton (10 Tüten) |

**Gondel 03 W:**

| Boden (z) | Modul 1–3 | Modul 4–6 | Modul 7–9 | Modul 10–11 |
|---|---|---|---|---|
| 1,50 | PRIMADONNA Balsamico | KANJA Curry-Ketchup | COMBELLO Pasta-Sauce | KANJA Gewürze (Einsatz) |
| 1,15 | PRIMADONNA Olivenöl | KANJA Ketchup, HEINRICHS Ketchup | KANJA Ajvar | KANJA Gewürze, Pfeffermühlen (Einsatz) |
| 0,80 | VITA D'ORO Sonnenblumenöl | KANJA Mayonnaise | MIRAKEL WHIP | Senf (KANJA, Glas Ø 7 × 10, gelber Inhalt) |
| 0,45 | VITA D'ORO Rapsöl | KANJA Mayonnaise (Tray) | COMBELLO Pasta-Sauce (Tray) | Senf (Tray) |
| 0,12 | Öl im Umkarton (6 Flaschen, 25 × 17 × 29) | Ketchup im Umkarton | Umkartons | Umkartons |

**Gondel 04 W, y 17,6–26,35 (7 Module):**

| Boden (z) | Modul 1–3 | Modul 4–5 | Modul 6–7 |
|---|---|---|---|
| 1,50 | KNOLL Fix (alle Sorten, je 2 Reihen) | MAGGO fix & frisch | KANJA Backerbsen |
| 1,15 | KNOLL activ Suppen | KANJA Gemüsebrühe | KNOLL Fix |
| 0,80 | COQUILLE Tomatencremesuppe | COQUILLE Linsensuppe | COQUILLE Erbsensuppe |
| 0,45 | COQUILLE Erbsensuppe (Tray) | COQUILLE Linsensuppe (Tray) | Tray |
| 0,12 | Trays 2-fach | dito | dito |

Abstand zwischen Waren 1 cm, zwischen Sorten 3 cm. Flachbeutel stehen hintereinander in einer Schütte (Kunststoffbox 13 × 30 × 10, transparent). Füllgrad 85 %.

---

## 7. Abnahme
- [ ] Skript läuft fehlerfrei. Alle Waren sind Linked Duplicates.
- [ ] Keine echten Markennamen oder Logos, nur die Namen aus dieser Datei.
- [ ] Nudeln dunkelblau mit Sichtfenster, Mehl als Papiertüten, Öl in Flaschen mit durchscheinendem Inhalt, Gewürze auf Stufeneinsätzen.
- [ ] Polygonzahl der Abteilung unter 300.000.
