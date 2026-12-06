# AUFTRAG AN DICH (Terminal-Agent)

Fülle im Blender-Discounter „SPARFIX“ die Abteilungen **Frischfleisch** (Fleisch-Kühlmöbel) und **Wurst & Käse** (Kühlwand 14–17):
1. Gibt es `build_sparfix.py` schon, ergänze eine Funktion `build_meat_cheese()` und rufe sie nach den Möbeln auf. Gibt es das Skript nicht, schreibe `build_meat_cheese.py`, das die Kühlmöbel aus Abschnitt 2 und alle Waren in eine leere Szene baut.
2. Ausführen mit `blender --background --python <skript>.py`, `.blend` speichern, Kontrollbilder `renders/fleisch_a.png` (Kamera (29.75, 27.3, 1.5), Blick nach +Y auf das Fleisch-Kühlmöbel) und `renders/fleisch_b.png` (Kamera (38.5, 27.0, 1.5), Blick nach +Y auf Kühlwand 14–17). Türen für die Bilder offen oder Glas ganz durchsichtig.
3. Abnahme in Abschnitt 7 prüfen.

**Regeln:**
- Alle Marken sind **erfundene Nachmache-Marken**. Keine echten Logos, keine echten Markennamen, keine Fotos. Form, Größe, Farben und Aufbau sollen an das Vorbild erinnern.
- 1 Einheit = 1 m, Maße unten in **cm**.
- Jede Ware einmal als Vorlage (Collection `PRODUCT_TEMPLATES`, ausgeblendet), aufstellen als **Linked Duplicates**. Sichtbares in Collection `MEAT_CHEESE`.
- **Flüssige Ansicht:** Modifier (Fase, Subdivision, Displace) nur auf der Vorlage und dort anwenden (Apply); Duplikate tragen keine Modifier. Lange gleiche Reihen (Dosen, Flaschen, Kartons, Palettenlagen) per Geometry Nodes „Instance on Points“. Eine Ware unter 300 Dreiecke, Rundkörper 12 Segmente, Etiketten einer Abteilung in einem gemeinsamen Texture-Atlas.
- **Fleischschalen:** Box mit 5 mm Fase, Wände 3 mm nach außen geneigt (Taper 5 %), Material Kunststoff klar oder schwarz. Oben Siegelfolie (glänzend, leicht nach oben gewölbt, 5 mm). Inhalt als eigener Körper: Hack als unregelmäßige Fläche (Noise-Displace 4 mm, Farbe #B8424A mit hellen Punkten #E8B4B0), Filets als abgeflachte Ellipsoide, Würste als Kapseln.
- **Wurst- und Käse-Aufschnitt:** flache Packung (Box 2 mm Fase), oberer Teil klar, darunter Scheiben als gestapelte Kreise oder Rechtecke 2 mm dick, leicht versetzt. Etikett als Banderole oder Aufkleber oben.
- Etiketten als im Skript erzeugtes Bild (512 × 256 px), Schrift direkt ins Etikett-Bild malen (keine Text-Objekte auf Waren), kein Text unter 1 cm.

**Hinweis:** Gesichert sind Produkte, Füllmengen, Verpackungsart und grobe Farben nach Fotos. Alle Maße, Farbwerte und die Belegung sind **Schätzungen**.

---

## 1. Lage im Laden
- **Fleisch-Kühlmöbel** mit gebogenen Schiebetüren (Einrichtungsdatei 3.2): 3 Module, x 26,0–33,5, Rückseite an y = 30,6, Front bei y ≈ 29,55, zeigt nach −Y.
- **Kühlwand 14–15** (x 33,5–38,5): Wurst und Wurstersatz.
- **Kühlwand 16–17** (x 38,5–43,5): Käse.
- Kühlwand-Böden z = 0,30 / 0,65 / 1,00 / 1,35 / 1,70.

## 2. Möbel
- **Fleisch-Kühlmöbel innen:** 4 Böden auf z = 0,35 / 0,70 / 1,05 / 1,40, je 10° nach vorn geneigt, Tiefe 75 cm, vorn Stopper 4 cm. Oberhalb 1,50 kein Boden (gebogenes Glas). Innenlicht leicht rosa wie in der Einrichtungsdatei.
- **Blendentext:** über dem Fleisch-Kühlmöbel „FLEISCH“, über Kühlwand 14–17 „WURST & KÄSE“.
- **Grill-Aufsteller** (nur Deko, im Winter leer): weglassen.

---

## 3. Frischfleisch (Fleisch-Kühlmöbel)

Zwei Eigenmarken: **OLDENMARSCHER** (Rind/Schwein, weißes Etikett mit blauer Schrift #1F3D8A, auf der Folie der Schriftzug „Deutsches Qualitätsfleisch“ in Schreibschrift) und **FLEISCHERFRISCH** (Geflügel, gelbe Schale oder gelbes Etikett #F2C300 mit grünem Feld). Bio-Fleisch: **LANDKNAPPE Bio** (grünes Etikett #3E8E41).

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **OLDENMARSCHER Hackfleisch gemischt**, 500 g | Fleisch-Eigenmarke | Klarsichtschale 19 × 14 × 4 | Hack rot-rosa, weißes Etikett vorn rechts, Schriftzug auf der Folie weiß |
| **OLDENMARSCHER Hackfleisch gemischt**, 1 kg | dito | Schale 25 × 17 × 5 | dito |
| **OLDENMARSCHER Rindergulasch**, 500 g | dito | Klarsichtschale 19 × 14 × 4 | Würfel dunkelrot #8E2A2A, oranges Sorten-Etikett #E8641E „RINDERGULASCH“, gelbes Siegel-Rund |
| **OLDENMARSCHER Grobe Bratwurst**, 5 × 80 g | dito | Klarsichtschale 22 × 14 × 3,5 | 5 helle Würste #E8C9B0 nebeneinander, weißes Etikett |
| **OLDENMARSCHER Schweineschnitzel**, 500 g ° | dito | Schale 22 × 15 × 3 | 4 Scheiben hellrosa #E2A3A0 |
| **OLDENMARSCHER Geschnetzeltes Gyros-Art**, 500 g | dito | Schale 19 × 14 × 4 | Streifen rot-braun gewürzt #9A4A2E |
| **FLEISCHERFRISCH Hähnchenbrustfilet**, 600 g | Geflügel-Eigenmarke | Gelbe Schale 22 × 16 × 4 | 3 Filets hellrosa #F1C9C0, gelbes Etikett mit grünem Feld |
| **FLEISCHERFRISCH Hähnchen-Minutenschnitzel**, 400 g | dito | Gelbe Schale 22 × 15 × 3 | Dünne Scheiben, gelbes Etikett |
| **FLEISCHERFRISCH Hähnchen-Innenfilets**, 400 g | dito | Gelbe Schale 19 × 14 × 3,5 | dito |
| **FLEISCHERFRISCH Bayerischer Leberkäse für den Ofen**, 500 g | dito | Alu-Form 18 × 10 × 6 mit Folie | Rosa Masse #E2A0A0, weiß-blaues Rauten-Etikett |
| **LANDKNAPPE Bio Hackfleisch gemischt**, 400 g | Bio-Fleisch | Schale 19 × 14 × 4 | Grünes Etikett, Bio-Sechseck |
| **LANDKNAPPE Putenrollbraten gefüllt**, 1 kg | Geflügel | Schale 25 × 17 × 8, Braten im Netz | Netz weiß, Fleisch hellrosa, grünes Etikett |
| **GUSTOLINO Pulled Pork**, 500 g | vorgegartes Fleisch | Kartonhülle 20 × 14 × 5 | Schwarz-rot ° mit Foto-artigem Burger-Bild |
| **GUSTOLINO Sauerbraten in Bratensauce**, 600 g | dito | Schale mit Hülle 20 × 14 × 5 | Dunkelbraun mit gelber Schrift ° |

---

## 4. Wurst (Kühlwand 14–15)

Hausmarke **DULINO** (wie bei den Konserven): rotes Banner #D2232A oben mit weißer Schrift, darunter weißes Feld.

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **DULINO Delikatess Wiener Würstchen**, 400 g | Wurst-Eigenmarke | Vakuumpack 24 × 14 × 3, Würste längs | Klar mit Würsten #D58B5E, Banderole weiß-blau ° mit rotem Banner |
| **DULINO Geflügel-Wiener**, 300 g | dito | Vakuumpack 22 × 12 × 3 | Banderole gelb ° |
| **DULINO Schinkenfleischwurst**, 650 g | dito | Wurstring Ø 18, Querschnitt Ø 5, orange Pelle #E36A1E, Clip-Ende | Rundes Etikett weiß-rot |
| **DULINO Bierschinken**, 150 g | dito | Flachpack 18 × 14 × 1,5 | Rotes Banner oben, Scheiben rosa mit Einlage, weißer Grund |
| **DULINO Bacon-Streifen**, 2 × 125 g | dito | Doppelpack 22 × 14 × 1,5 | Rot-weiß, Bacon rot-weiß gestreift |
| **DULINO Bayerischer Leberkäse**, 2 × 200 g | dito | 2 Schalen 12 × 9 × 2,5 nebeneinander | Weiß-blaue Rauten |
| **DULINO Prosciutto Cotto**, 200 g | dito | Flachpack 22 × 15 × 1 | Weiß mit grün-weiß-rotem Streifen |
| **FLEISCHERFRISCH Kochhinterschinken**, 200 g | Wurst-Eigenmarke | Flachpack 22 × 15 × 1 | Klar, rot-weißes Etikett, Scheiben #E7A9A0 |
| **SALUMIO Salami Spianata Romana**, 80 g | Italien-Wurst | Flachpack 18 × 12 × 1 | Schwarz #1A1A1A mit roter Schrift, Scheiben dunkelrot #8A2430 mit Fettpunkten |
| **KABANUS Klassik**, 150 g | bekannte Kabanos | Beutel 24 × 10 × 2 | Rot-weiß-schwarz ° |
| **VEGANDO Veganer Aufschnitt Mortadella-Art**, 80 g | Vegan-Eigenmarke | Flachpack 15 × 11 × 1 | Grün #5BAA3C, Scheiben rosa |
| **VEGANDO Vegane Leberwurst**, 150 g | dito | Becher Ø 8 × 5 | Grün ° |
| **MY GOOD VEGGIE Aufschnitt mit Paprika**, 80 g | Veggie-Eigenmarke | Flachpack 15 × 11 × 1 | Grün mit gelbem Kreis |

---

## 5. Käse (Kühlwand 16–17)

Hausmarke **MILBELLA** (wie Molkerei): rotes Oval-Logo. Käse-Packungen nach Sorte gefärbt.

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **MILBELLA Gouda jung Scheiben**, 400 g | Käse-Eigenmarke | Flachpack 20 × 12 × 2,5, wiederverschließbar | Grün #3E8E41 mit gelbem Fenster (Käsescheiben #F4D35E) |
| **MILBELLA Gouda jung am Stück**, 450 g | dito | Keil-artiger Block 16 × 8 × 5 in Folie | Gelb-grün, weiße Schrift „Gouda“ |
| **MILBELLA Emmentaler Scheiben**, 250 g | dito | Flachpack 18 × 11 × 1,5 | Gelb #F6D24B, rotes Logo oben, Schrift „EMMENTALER“ grün, Lochkäse-Bild |
| **MILBELLA Butterkäse Scheiben**, 400 g | dito | Flachpack 20 × 12 × 2,5 | Weiß mit oranger Schrift „BUTTERKÄSE“ #E8851E |
| **MILBELLA Schmelzkäse-Scheiben Toast**, 200 g | dito | Flachpack 13 × 12 × 2 | Orange-gelb #F2A51E, rotes Logo, Toast-Bild |
| **MILBELLA Tilsiter Scheiben**, 400 g | dito | Flachpack 20 × 12 × 2,5 | Rot-braun ° |
| **MILBELLA Bergkäse Heumilch**, 400 g | dito | Flachpack 20 × 12 × 2 | Dunkelgrün mit Bergen ° |
| **MILBELLA Körniger Frischkäse**, 200 g | dito | Becher Ø 9 × 6 | Weiß-blau ° |
| **LOVITALIA Grana Padano gerieben**, 100 g | Italien-Eigenmarke | Beutel 15 × 4 × 20 | Blau #1F4E9A mit roter Schrift, Käseraspel-Bild |
| **ERIMENOS Feta in Salzlake**, 200 g | Griechen-Eigenmarke | Becher eckig 11 × 9 × 6, blauer Deckel #1E5BB8 | Weiß mit blauem Band |
| **DE LUXO Englischer Cheddar**, 200 g | Premium-Eigenmarke | Block 10 × 6 × 3 in Folie | Schwarz-gold, Käse orange #E8A030 |
| **ALPENHAINER Camembert-Creme**, 125 g | bekannte Käsemarke | Rundschachtel Ø 11 × 3 | Weiß-grün ° |

°: Farbe nicht am Foto geprüft.

---

## 6. Belegung (Böden von oben nach unten)

**Fleisch-Kühlmöbel** (3 Module à 250 cm):

| Boden (z) | Modul 1 (x 26–28,5) | Modul 2 (x 28,5–31) | Modul 3 (x 31–33,5) |
|---|---|---|---|
| 1,40 | GUSTOLINO Pulled Pork, Sauerbraten | OLDENMARSCHER Gyros | LANDKNAPPE Putenrollbraten |
| 1,05 | OLDENMARSCHER Rindergulasch | OLDENMARSCHER Schweineschnitzel | FLEISCHERFRISCH Minutenschnitzel |
| 0,70 | OLDENMARSCHER Hack 500 g (2 hoch) | OLDENMARSCHER Bratwurst | FLEISCHERFRISCH Hähnchenbrustfilet |
| 0,35 | OLDENMARSCHER Hack 1 kg, LANDKNAPPE Bio Hack | Leberkäse für den Ofen | FLEISCHERFRISCH Innenfilets |

**Kühlwand 14–15 (Wurst):**

| Boden (z) | 14 links | 14 rechts | 15 links | 15 rechts |
|---|---|---|---|---|
| 1,70 | SALUMIO Salami | KABANUS | VEGANDO Aufschnitt | MY GOOD VEGGIE Aufschnitt |
| 1,35 | DULINO Bierschinken | DULINO Prosciutto Cotto | FLEISCHERFRISCH Kochhinterschinken | VEGANDO Leberwurst |
| 1,00 | DULINO Bacon | DULINO Leberkäse 2 × 200 g | DULINO Geflügel-Wiener | DULINO Wiener |
| 0,65 | DULINO Wiener (stehend in Reihen) | DULINO Wiener | DULINO Schinkenfleischwurst (Ringe flach, 2 hoch) | dito |
| 0,30 | Umkartons Wurst | Umkartons | Umkartons | Umkartons |

**Kühlwand 16–17 (Käse):**

| Boden (z) | 16 links | 16 rechts | 17 links | 17 rechts |
|---|---|---|---|---|
| 1,70 | DE LUXO Cheddar | ALPENHAINER Camembert-Creme | LOVITALIA Grana Padano (hängend an Haken) | Körniger Frischkäse |
| 1,35 | Bergkäse | Tilsiter | ERIMENOS Feta | Schmelzkäse-Scheiben |
| 1,00 | Emmentaler Scheiben | Butterkäse Scheiben | Gouda am Stück | Gouda am Stück |
| 0,65 | Gouda jung Scheiben (stehend, 3 Reihen) | Gouda jung Scheiben | Emmentaler | Butterkäse |
| 0,30 | Umkartons Käse | Umkartons | Umkartons | Umkartons |

Abstand zwischen Waren 1 cm, zwischen Sorten 3 cm. Aufschnitt steht senkrecht hintereinander in Kunststoff-Steckleisten (Breite = Packungsbreite + 1 cm). Füllgrad 85 %, Hackfleisch 60 % (am 29.12. stark gefragt). *Annahme.*

---

## 7. Abnahme
- [ ] Skript läuft fehlerfrei. Alle Waren sind Linked Duplicates.
- [ ] Keine echten Markennamen oder Logos, nur die Namen aus dieser Datei.
- [ ] Fleisch in Klarsichtschalen mit sichtbarem Inhalt, Geflügel in gelben Schalen, Fleischwurst als orange Ringe, Käse-Scheibenpacks grün, gelb und weiß-orange.
- [ ] Polygonzahl der Abteilung unter 350.000.
