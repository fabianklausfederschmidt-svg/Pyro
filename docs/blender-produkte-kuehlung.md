# AUFTRAG AN DICH (Terminal-Agent)

Fülle im Blender-Discounter „SPARFIX“ die **Kühlwand** mit den Abteilungen **Feinkost & Salate**, **Fisch gekühlt & Fleischersatz** und **Molkerei** (Milch, Joghurt, Quark, Dessert, Sahne, Butter, Pflanzendrinks):
1. Gibt es `build_sparfix.py` schon, ergänze eine Funktion `build_dairy_deli()` und rufe sie nach den Möbeln auf. Gibt es das Skript nicht, schreibe `build_dairy_deli.py`, das die Kühlwand-Module aus Abschnitt 2 und alle Waren in eine leere Szene baut.
2. Ausführen mit `blender --background --python <skript>.py`, `.blend` speichern, Kontrollbilder `renders/kuehlung_a.png` (Kamera (6.0, 27.5, 1.5), Blick nach +Y auf Kühlwand 01–04) und `renders/kuehlung_b.png` (Kamera (21.0, 27.0, 1.5), Blick nach +Y auf Kühlwand 07–10). Türen für die Bilder offen (90°) oder Glas ganz durchsichtig.
3. Abnahme in Abschnitt 7 prüfen.

**Regeln:**
- Alle Marken sind **erfundene Nachmache-Marken**. Keine echten Logos, keine echten Markennamen, keine Fotos. Form, Größe, Farben und Aufbau sollen an das Vorbild erinnern.
- 1 Einheit = 1 m, Maße unten in **cm**.
- Jede Ware einmal als Vorlage (Collection `PRODUCT_TEMPLATES`, ausgeblendet), aufstellen als **Linked Duplicates**. Sichtbares in Collection `COOLING`.
- **Flüssige Ansicht:** Modifier (Fase, Subdivision, Displace) nur auf der Vorlage und dort anwenden (Apply); Duplikate tragen keine Modifier. Lange gleiche Reihen (Dosen, Flaschen, Kartons, Palettenlagen) per Geometry Nodes „Instance on Points“. Eine Ware unter 300 Dreiecke, Rundkörper 12 Segmente, Etiketten einer Abteilung in einem gemeinsamen Texture-Atlas.
- Becher als Rotationskörper (Lathe, 12 Segmente, Kegelstumpf, oben breiter), Deckel als flache Scheibe 2 mm mit 3 mm Überstand. Schalen mit Siegelfolie als Box mit 3 mm Fase, Folie als eigene Fläche 1 mm darüber, leicht glänzend. Getränkekartons als Box mit Giebel oder flacher Oberseite und Schraubkappe (Zylinder Ø 3 × 1,5). Butter als Box mit 1 mm Fase und gefalteten Enden (zwei flache Dreiecke an den Stirnseiten).
- Etiketten als im Skript erzeugtes Bild (512 × 256 px), Schrift direkt ins Etikett-Bild malen (keine Text-Objekte auf Waren), kein Text unter 1 cm.

**Hinweis:** Gesichert sind Produkte, Füllmengen, Verpackungsart und grobe Farben nach Fotos. Alle Maße, Farbwerte und die Belegung sind **Schätzungen**.

---

## 1. Lage im Laden
Kühlwand an der Rückwand, Front bei y = 29,6, Türen zeigen nach −Y. Module à 250 cm, Modul n beginnt bei x = 1,0 + 2,5 × (n − 1).

| Modul | x | Abteilung |
|---|---|---|
| COOL_Wall_01–02 | 1,0–6,0 | Feinkost, Salate, Dips |
| COOL_Wall_03–04 | 6,0–11,0 | Fisch gekühlt (03), Fleischersatz (04) |
| COOL_Wall_05–06 | 11,0–16,0 | Fertiggerichte gekühlt (andere Datei, nicht anfassen) |
| COOL_Wall_07–10 | 16,0–26,0 | Molkerei |

Böden innen auf z = 0,30 / 0,65 / 1,00 / 1,35 / 1,70, nutzbare Tiefe 85 cm. Unterster Boden (0,30) ist der Boden für Trays und Großpackungen.

## 2. Möbel
Kühlwand wie in der Einrichtungsdatei (`FX_Cooler_Doors`, 4 Glastüren je Modul). Zusätzlich:
- **Blendentext:** über Modul 01–04 „FEINKOST & FISCH“, über 07–10 „MILCHPRODUKTE“ (3D-Buchstaben wie Einrichtungsdatei).
- **Regalstopper:** an jedem Boden vorne eine durchsichtige Kante 3 cm hoch, mit Preisschiene 4 cm (weiß, schwarze Ziffern).
- Kein Rollcontainer im Gang: Der hintere Quergang (y 26,95–29,6) bleibt frei. Milch steht nur in der Kühlwand.

---

## 3. Feinkost, Salate, Dips (COOL_Wall_01–02)

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **VITAPRINZ Kartoffelsalat mit Crème fraîche**, 500 g | Feinkostsalat-Eigenmarke | Rechteckschale 15 × 11 × 7 mit Klarsichtdeckel | Etikett oben gelb-weiß #F6E9A8, blaues Oval-Logo #1F3D8A mit weißer Schrift „Vitaprinz“, Bild Kartoffelscheiben mit Schnittlauch |
| **VITAPRINZ Kartoffelsalat Essig & Öl**, 500 g | dito | dito | Etikett grün-gelb ° |
| **VITAPRINZ Fleischsalat Metzgerart**, 400 g | dito | Rundbecher Ø 11 × 7 | Weiß mit rotem Band ° |
| **CHIEF CHOICE Kartoffelsalat Crème fraîche & Schnittlauch**, 500 g | Kühl-Eigenmarke (wie Fertiggerichte) | Rechteckschale 15 × 11 × 7 | Weiß mit grünem Band #3E8E41, dunkles „Chief Choice“-Quadrat |
| **CHIEF CHOICE Delikatess-Fleischsalat**, 400 g | dito | Rundbecher Ø 11 × 7 | Weiß mit rotem Band #C8102E, Bild Fleischsalat |
| **CHIEF CHOICE Eiersalat**, 200 g | dito | Rundbecher Ø 9 × 5 | Weiß mit gelbem Band #F2C300 |
| **CHIEF CHOICE Weißkrautsalat**, 500 g | dito | Rechteckschale 15 × 11 × 7 | Weiß-grün, Kohl-Bild |
| **NAUTIKO Heringssalat Rote Bete**, 400 g | Fisch-Feinkost-Eigenmarke | Rundbecher Ø 11 × 7 | Weiß mit blauem Wellenband #1A4E8C, Inhalt rosa #C9506A |
| **CHIEF CHOICE Hummus Natur**, 200 g ° | Dip | Rundbecher Ø 9 × 5 | Beige mit Kichererbsen-Bild ° |
| **CHIEF CHOICE Tzatziki**, 200 g ° | Dip | Rundbecher Ø 9 × 5 | Weiß-blau mit Gurke ° |

---

## 4. Fisch gekühlt (COOL_Wall_03) und Fleischersatz (COOL_Wall_04)

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **NAUTIKO Norwegischer Räucherlachs**, 200 g | Fisch-Eigenmarke | Flache Vakuumpackung 28 × 15 × 1,5 auf Goldkarton, Sichtfenster | Rahmen blau #1A4E8C, durchsichtiges Feld mit Lachsscheiben #F08A4B mit weißen Streifen, Schrift „Räucherlachs“ weiß |
| **NAUTIKO Räucherlachs**, 90 g | dito | Vakuumpackung 20 × 12 × 1 | dito |
| **NAUTIKO Graved Lachs mit Senf-Dill-Sauce**, 170 g | dito | Vakuumpackung 24 × 14 × 2 | Dunkelblau-schwarz #1A2232, Lachs mit grünem Dillrand |
| **NAUTIKO Regenbogenforellen-Filets**, 125 g | dito | Vakuumpackung im Kartonrahmen 22 × 10 × 2 | Blau mit Fenster, Filets goldbraun #C98A4E |
| **NAUTIKO Heringsfilets in Sahnesauce**, 250 g | dito | Ovalschale 15 × 10 × 5 mit Banderole | Banderole weiß-grün #5A9E4B, Bild Gurke und Apfel |
| **NAUTIKO Matjesfilets Nordische Art**, 200 g | dito | Rechteckschale 16 × 10 × 3 | Blau-weiß ° |
| **CHIEF CHOICE Shrimps in Knoblauchsauce**, 150 g | dito | Rundbecher Ø 10 × 5 | Weiß mit blauem Etikett, Garnelen-Bild |
| **FISCHERSTOLZ Lachsfilet mit Haut**, 300 g | Frischfisch SB (wie Konserven) | Klarsichtschale 22 × 14 × 3, Folie | Durchsichtig, 2 Filets orange #F07A3A, weißes Etikett mit blauem Rand |
| **FISCHERSTOLZ Kabeljau-Rückenfilet**, 250 g | dito | Schale mit Kartonhülle 22 × 13 × 3 | Hülle dunkelblau #142A4C, Schrift „KABELJAU“ weiß groß, Fenster mit weißem Fisch |
| **VEGANDO Vegane Burger Patties**, 2 × 113 g | Vegan-Eigenmarke | Schale mit Kartonhülle 18 × 11 × 4 | Grün #5BAA3C mit weißem Feld, Patties rosa-braun sichtbar |
| **VEGANDO Veganes Hack**, 200 g | dito | Schale 16 × 11 × 4 | Grün-weiß, Inhalt rosa #C26A6A |
| **VEGANDO Vegane Nuggets**, 200 g | dito | Schale mit Hülle 18 × 11 × 4 | Grün, goldene Nuggets |
| **MY GOOD VEGGIE Vegetarisches Hack**, 300 g | zweite Veggie-Eigenmarke | Schale mit Hülle 18 × 12 × 4 | Grün #3A7D2B mit gelbem Schriftzug-Kreis |

---

## 5. Molkerei (COOL_Wall_07–10)

Hausmarke **MILBELLA**: rotes Oval-Logo #D2232A mit weißer Schreibschrift. Die Grundfarbe hängt vom Fettgehalt ab.

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **MILBELLA Frische Weidemilch 3,8 %**, 1 l | Milch-Eigenmarke | Flasche (PET, weiß opak) Ø 8 × 25 mit grünem Deckel | Weiß, Schrift „WEIDE-MILCH“ grün #3E8E41 groß, rotes Logo oben, Wiesenstreifen unten |
| **MILBELLA H-Vollmilch 3,5 %**, 1 l | dito | Karton 7 × 7 × 19,5, Schraubkappe oben | Dunkelblau #1E3F8F, Schrift „H-VOLLMILCH“ weiß, rotes Logo |
| **MILBELLA H-Milch fettarm 1,5 %**, 1 l | dito | dito | Hellblau #79B4E3, weiße Schrift |
| **MILBELLA H-Milch laktosefrei**, 1 l | dito | dito | Weiß mit lila Band ° |
| **MILBELLA Schoko-Drink**, 0,5 l | dito | Flasche Ø 6,5 × 18 | Braun-weiß, Kakaobohnen |
| **BELLAROSA Latte Macchiato**, 250 ml | Kaffee-Eigenmarke (wie Frühstück) | Becher Ø 7 × 12 mit Foliendeckel | Dunkelbraun-schwarz, Milchschaum-Bild |
| **VEGANDO Bio Haferdrink**, 1 l | Vegan-Eigenmarke | Karton 7 × 7 × 19,5 | Beige-grün #DCD3B5, Haferähre |
| **MILBELLA Joghurt mild 3,5 %**, 500 g | Joghurt-Eigenmarke | Becher Ø 11 × 9 mit Deckel | Weiß, Deckel blau #2A6EBB |
| **MILBELLA Joghurt mild**, 4 × 150 g | dito | 4 Becher Ø 7 × 7 im Papp-Kranz 15 × 15 × 7 | Weiß-blau |
| **MILBELLA Joghurt griechischer Art**, 500 g | dito | Becher Ø 11 × 9 | Weiß mit blau-orangem Band ° |
| **LINEXA Fruchtjoghurt Pfirsich 0,1 %**, 500 g | Light-Eigenmarke | Becher Ø 11 × 9 | Weiß, blaues Logo #1F4E9A, Pfirsiche orange |
| **MILBELLA Speisequark Magerstufe**, 500 g | dito | Rechteckbecher 13 × 9 × 7 | Weiß mit grünem Band ° |
| **MILBELLA Kräuterquark**, 300 g | dito | Rundbecher Ø 10 × 6 | Blau #1E3F8F, Schrift „Quark“ weiß, Kräuter grün |
| **MILBELLA Sahnepudding**, 4 × 125 g | Dessert-Eigenmarke | 4 Becher Ø 6 × 7 im Kranz 13 × 13 × 7 | Braun #5A3A28 (Schoko) und Gelb #F2D36B (Vanille) |
| **MILBELLA Grießpudding mit Erdbeeren**, 150 g | dito | Becher Ø 8 × 6 | Weiß mit rot-blauem Etikett, Erdbeersoße |
| **DE LUXO Premium Tiramisu**, 500 g | Premium-Eigenmarke | Schale mit Kartonhülle 20 × 15 × 6 | Schwarz #151515 mit goldener Schrift, Tiramisu-Bild |
| **MILBELLA Schlagsahne 30 %**, 200 g | dito | Karton 6 × 4 × 10,5 | Weiß-blau |
| **MILBELLA Sprühsahne**, 250 g | dito | Dose Ø 5 × 20 mit Sprühkopf | Weiß mit blauem Band, Sahnehaube |
| **MILBELLA Saure Sahne**, 200 g | dito | Becher Ø 8 × 6 | Weiß, Deckel grün #6AB04C, rotes Logo |
| **MILBELLA Crème fraîche**, 200 g | dito | Becher Ø 8 × 6 | Weiß, Deckel dunkelblau |
| **MILBELLA Deutsche Markenbutter**, 250 g | Butter-Eigenmarke | Butterpaket 11 × 7 × 3,5 | Goldfolie mit blauem Feld #1E3F8F °, weiße Schrift „Markenbutter“ |
| **GOLDEN MEADOWS Irische Butter**, 250 g | dito | dito | Gold #D4AF37 mit grünem Feld #2E6B35, Wiese |
| **KERRYGLEN Irische Butter**, 250 g | bekannte irische Butter | dito | Gold mit grüner Schrift, eigener Kleeblatt-freier Bogen |
| **MILBELLA Butterschmalz**, 500 g | dito | Rundschale Ø 11 × 6 | Gelb #F6C800 mit blauem Deckelrand |
| **DELI FORM Margarine**, 450 g | bekannte Margarinemarke | Schale 14 × 10 × 6 | Blau #1E4FA0 mit weißer Schrift |

°: Farbe nicht am Foto geprüft.

---

## 6. Belegung (Böden von oben nach unten)

**COOL_Wall_01–02 (Feinkost):**

| Boden (z) | 01 links | 01 rechts | 02 links | 02 rechts |
|---|---|---|---|---|
| 1,70 | Hummus, Tzatziki | CHIEF CHOICE Eiersalat | NAUTIKO Heringssalat | VITAPRINZ Fleischsalat |
| 1,35 | VITAPRINZ Kartoffelsalat Crème fraîche | VITAPRINZ Kartoffelsalat Essig & Öl | CHIEF CHOICE Fleischsalat | CHIEF CHOICE Weißkraut |
| 1,00 | CHIEF CHOICE Kartoffelsalat (3 hoch) | dito | VITAPRINZ Kartoffelsalat (2 hoch) | CHIEF CHOICE Fleischsalat |
| 0,65 | Kartoffelsalat 1 kg (Schale 20 × 14 × 9, gleiche Designs) | dito | Fleischsalat 1 kg | Krautsalat 1 kg |
| 0,30 | Trays (6 Schalen, Pappe offen) | Trays | Trays | Trays |

**COOL_Wall_03 (Fisch) und 04 (Fleischersatz):**

| Boden (z) | 03 links | 03 rechts | 04 links | 04 rechts |
|---|---|---|---|---|
| 1,70 | Shrimps in Knoblauch | Matjesfilets | VEGANDO Nuggets | MY GOOD VEGGIE Hack |
| 1,35 | NAUTIKO Räucherlachs 90 g (stehend in Steckleiste) | NAUTIKO Graved Lachs | VEGANDO Burger Patties | VEGANDO Hack |
| 1,00 | NAUTIKO Räucherlachs 200 g, leicht schräg (15°) | Forellen-Filets | VEGANDO Burger Patties | VEGANDO Hack |
| 0,65 | Heringsfilets in Sahnesauce | Heringsfilets | MY GOOD VEGGIE Hack | VEGANDO Nuggets |
| 0,30 | FISCHERSTOLZ Lachsfilet | FISCHERSTOLZ Kabeljau | Trays | Trays |

**COOL_Wall_07–10 (Molkerei):**

| Boden (z) | 07 | 08 | 09 | 10 |
|---|---|---|---|---|
| 1,70 | Sprühsahne, Schlagsahne | MILBELLA Joghurt 4er | LINEXA Fruchtjoghurt | DE LUXO Tiramisu, Grießpudding |
| 1,35 | Saure Sahne, Crème fraîche | MILBELLA Joghurt mild 500 g | Joghurt griechischer Art | Sahnepudding 4er |
| 1,00 | Schoko-Drink, BELLAROSA Latte Macchiato | Kräuterquark | Speisequark Magerstufe (2 hoch) | Butter (MILBELLA, GOLDEN MEADOWS, KERRYGLEN) |
| 0,65 | Weidemilch (Flaschen, 3 Reihen) | Haferdrink | Speisequark | Margarine, Butterschmalz |
| 0,30 | H-Vollmilch im Tray (6 Kartons, Folie) | H-Milch fettarm im Tray | laktosefrei im Tray | Butter im Karton 20 Stück |

Abstand zwischen Waren 1 cm, zwischen Sorten 3 cm. Füllgrad 85 %, Milch 90 %.

---

## 7. Abnahme
- [ ] Skript läuft fehlerfrei. Alle Waren sind Linked Duplicates.
- [ ] Keine echten Markennamen oder Logos, nur die Namen aus dieser Datei.
- [ ] Module 05–06 (Fertiggerichte) bleiben unverändert.
- [ ] Milch als blaue Kartons gut sichtbar, Joghurt-Becher weiß mit farbigen Deckeln, Räucherlachs mit orangem Sichtfenster, Butter als goldene Pakete.
- [ ] Polygonzahl der Abteilung unter 350.000.
