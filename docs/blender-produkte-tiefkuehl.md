# AUFTRAG AN DICH (Terminal-Agent)

Fülle im Blender-Discounter „SPARFIX“ die Abteilung **Tiefkühl** (Eis, Torten, Pizza, Pommes, Gemüse, Fisch, Fleisch, Geflügel, Fertiggerichte, Backwaren):
1. Gibt es `build_sparfix.py` schon, ergänze eine Funktion `build_frozen()` und rufe sie nach den Möbeln auf. Gibt es das Skript nicht, schreibe `build_frozen.py`, das die Tiefkühl-Hochschränke aus Abschnitt 2 und alle Waren in eine leere Szene baut.
2. Ausführen mit `blender --background --python <skript>.py`, `.blend` speichern, Kontrollbilder `renders/tiefkuehl_a.png` (Kamera (42.25, 10.5, 1.6), Blick nach +Y in die Gasse) und `renders/tiefkuehl_b.png` (Kamera (42.6, 19.0, 1.5), Blick nach −X auf die West-Reihe). Glastüren für die Bilder ganz durchsichtig, leicht beschlagen am unteren Rand (Rauheit 0,4 auf den unteren 15 cm).
3. Abnahme in Abschnitt 5 prüfen.

**Regeln:**
- Alle Marken sind **erfundene Nachmache-Marken**. Keine echten Logos, keine echten Markennamen, keine Fotos. Form, Größe, Farben und Aufbau sollen an das Vorbild erinnern.
- 1 Einheit = 1 m, Maße unten in **cm**.
- Jede Ware einmal als Vorlage (Collection `PRODUCT_TEMPLATES`, ausgeblendet), aufstellen als **Linked Duplicates**. Sichtbares in Collection `FROZEN`.
- **Flüssige Ansicht:** Modifier (Fase, Subdivision, Displace) nur auf der Vorlage und dort anwenden (Apply); Duplikate tragen keine Modifier. Lange gleiche Reihen (Dosen, Flaschen, Kartons, Palettenlagen) per Geometry Nodes „Instance on Points“. Eine Ware unter 300 Dreiecke, Rundkörper 12 Segmente, Etiketten einer Abteilung in einem gemeinsamen Texture-Atlas.
- Kartons als Box mit 2 mm Fase. Beutel als Kissenform (Box mit Subdivision 2, Siegelnähte flach), in Körben **liegend und leicht durcheinander** (Drehung ±15° um Z, ±5° um X/Y). Pizzen in Schrumpffolie als flacher Zylinder mit Folien-Material (Transmission 0,6, Roughness 0,2) über einem bedruckten Karton-Kreis.
- Eis-Schalen als Box mit 8 mm Fase (abgerundete Ecken), Deckel 1 cm mit Überstand.
- Leichter Raureif auf allen Waren: Material-Overlay weiß, Stärke 0,08, nur oben.
- Etiketten als im Skript erzeugtes Bild (512 × 256 px), Schrift direkt ins Etikett-Bild malen (keine Text-Objekte auf Waren), kein Text unter 1 cm.

**Hinweis:** Gesichert sind Produkte, Füllmengen, Verpackungsart und grobe Farben nach Fotos. Alle Maße, Farbwerte und die Belegung sind **Schätzungen**.

---

## 1. Lage im Laden
Tiefkühl-Hochschränke als Gasse vor den Kassen (Einrichtungsdatei 3.3):
- **Reihe West:** Rückseite x = 39,8, Front x = 40,75, Türen nach +X.
- **Reihe Ost:** Rückseite x = 44,7 (an der Wand), Front x = 43,75, Türen nach −X. Gasse 3,0 m.
- Je 18 Module à 80 cm, Modul m von y = 11,8 + 0,8 × (m − 1) bis + 0,8. Modul 1 liegt kassennah (y 11,8), Modul 18 endet bei y 26,2 am hinteren Quergang.
- **Keine Truhen:** In der 3,0-m-Gasse ist dafür kein Platz (Einrichtungsdatei 3.4).

## 2. Möbel
- **Körbe innen:** 5 Gitterkörbe je Modul, Unterkante z = 0,10 / 0,50 / 0,90 / 1,30 / 1,70, Korb 76 × 80 × 30, vorn 15 cm niedriger (Schrägschnitt), damit die Ware sichtbar ist.
- **Türschilder:** an jeder Tür oben ein Sortenstreifen 76 × 6, Farbe nach Gruppe (Eis hellblau #8EC9F0, Pizza rot #D2232A, Gemüse grün #4CAF50, Fisch dunkelblau #1F3D8A, Fleisch braun #8A4B2A, Backwaren beige #D8B98A), weiße Schrift.

---

## 3. Waren

**Eis**

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **GELATINI Bourbon-Vanille**, 1000 ml | Eis-Eigenmarke | Schale 18 × 12 × 9 mit Deckel | Weiß, Deckel mit großem rotem Rechteck-Feld #D2232A und weißer Schrift „BOURBON VANILLE“, Kugel mit Vanilleschote |
| **GELATINI Schoko-Crisp**, 6 × 120 ml | dito | Karton 20 × 14 × 7 | Dunkelbraun #3A2418, Eis am Stiel mit Schoko-Bruch |
| **GELATINI Raketen-Eis**, 12 × 50 ml | dito | Karton 22 × 15 × 6 | Blau #1E5BB8 mit dreifarbigem Raketen-Eis (rot-gelb-grün) |
| **GELATINI Spaghetti-Eis**, 3 × 170 ml | dito | Karton 24 × 9 × 9 | Weiß-rot ° |
| **CREMISSIMA Tiramisu**, 900 ml | bekannte Eismarke | Schale 19 × 12 × 9 | Creme-braun, eigenes geschwungenes Logo ° |

**Torten und Kuchen**

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **DE LUXO Eierlikör-Sahne-Torte**, 1,1 kg | Premium-Eigenmarke | Karton 27 × 27 × 9 | Weiß-creme, schwarzes Schild „De Luxo“ oben links, Tortenbild |
| **CONFISERIA FIORENZA Schoko-Sahne-Torte**, 1,2 kg | Kuchen-Eigenmarke (wie Brot) | Karton 27 × 27 × 9 | Weiß mit Foto-artigem Tortenstück, dunkelbraun |
| **CONFISERIA FIORENZA Apfelstreuselkuchen**, 1,4 kg | dito | Karton 34 × 24 × 6 | Grün #4C8B3A mit Kuchenblech-Bild |

**Pizza**

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **TRATTORIA ALBERTO Steinofen-Pizza Margherita**, 3 × 300 g | Pizza-Eigenmarke | 3 Pizzen gestapelt in Schrumpffolie, Ø 26 × 6 | Folie mit rotem Schriftbogen „STEINOFEN“, gelbes Feld, Pizza sichtbar |
| **TRATTORIA ALBERTO Die Knusprige Peperoni-Salami**, 350 g | dito | Karton 27 × 27 × 4 | Dunkelgrün-schwarz #1E2A22 mit rotem Schild, Pizzastück |
| **TRATTORIA ALBERTO Selection Salame**, 400 g | Premium-Linie | Einzelpizza Ø 30 × 2,5 in Folie, mit Bauchbinde 30 × 8 | Bauchbinde schwarz mit großer weißer Schrift „salame“, grün-weiß-rote Linie |
| **DR. OTTKER RISTORANO Tonno**, 355 g | bekannte Pizzamarke | Karton 27 × 27 × 3 | Blau ° mit Pizza von oben |

**Kartoffelprodukte**

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **ERNTEKORB Backofen-Pommes super fein**, 1 kg | Kartoffel-Eigenmarke | Beutel 25 × 7 × 38 (liegend) | Rot #D52B1E mit goldgelben Pommes, weiße Schrift |
| **ERNTEKORB Wellenschnitt**, 1 kg | dito | Beutel 25 × 7 × 38 | Rot-orange ° |
| **ERNTEKORB Kartoffelpuffer**, 10 Stück | dito | Karton 24 × 14 × 6 | Orange-rot #E2541E, Puffer mit Apfelmus |

**Gemüse und Obst**

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **FRISCHONA Rahmspinat**, 450 g | Gemüse-Eigenmarke (wie Konserven) | Karton 17 × 11 × 4 | Weiß mit grünem Band, Spinatbild |
| **FRISCHONA Himbeeren**, 300 g | dito | Beutel 18 × 4 × 26, teils transparent | Rot #C2185B, Beeren sichtbar |
| **GREEN GARDENERS Broccoli**, 750 g | zweite Gemüse-Eigenmarke | Beutel klar 22 × 6 × 30 | Durchsichtig mit grünen Röschen, kleines grünes Etikett |
| **GREEN GARDENERS Gemüsepfanne Italienische Art**, 750 g | dito | Beutel 22 × 6 × 30 | Grün-bunt mit Gemüsebild |

**Fisch**

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **OCEAN BAY Schlemmerfilet Bordelaise**, 400 g | Fisch-Eigenmarke | Karton 20 × 13 × 4 | Blau #1F4E9A mit Filet goldbraun überbacken |
| **OCEAN TRAVELLER Fischstäbchen**, 15 Stück | dito | Karton 24 × 13 × 4 | Hellblau-weiß #CFE6F7, orange Stäbchen #E8912E, Wellen-Linie |
| **TRAWLINO Alaska-Seelachsfilet**, 1 kg | dito | Beutel 25 × 6 × 35 | Dunkelblau #142A4C mit weißen Filets |

**Fleisch, Geflügel, Fertiggerichte, Backwaren**

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **CULINARA Hähnchen-Nuggets**, 750 g | TK-Eigenmarke | Karton 24 × 16 × 6 | Grün #2E7D32 mit goldenen Nuggets |
| **CULINARA Knusper-Ente**, 1 kg | dito | Karton 28 × 18 × 8 | Grün mit gebratener Ente |
| **CULINARA Hühnerfrikassee**, 450 g | dito | Karton 18 × 13 × 4 | Grün-weiß, Teller mit Reis |
| **CULINARA Cevapcici**, 500 g | dito | Beutel 22 × 5 × 30 | Grün ° |
| **GRAFENBRÜCK Junge Ente**, ca. 2,4 kg | Geflügel | Ganzer Vogel im Schrumpfbeutel 32 × 20 × 12 (Ellipsoid, abgeflacht) | Beutel klar, Haut hell #EAD7C0, Etikett weiß mit rotem Bogen „ENTE“ |
| **COMBELLO Penne Gorgonzola**, 500 g | Nudel-Eigenmarke (wie Grundnahrung) | Beutel 22 × 6 × 30 | Grün #2E7D32 mit rotem COMBELLO-Schild ° |
| **VITASIO Chicken Dippers**, 400 g | Asia-Eigenmarke (wie Fertiggerichte) | Beutel 22 × 6 × 30 | Dunkelrot-schwarz mit Dip-Schälchen |
| **GRAFENBRÜCK Croissants zum Aufbacken**, 6 Stück ° | Backwaren | Karton 28 × 14 × 9 | Beige #D8B98A ° |

°: Farbe nicht am Foto geprüft.

---

## 4. Belegung

**Reihe West** (Türen nach +X):

| Module | Gruppe | Korb 1,70 | Korb 1,30 | Korb 0,90 | Korb 0,50 | Korb 0,10 |
|---|---|---|---|---|---|---|
| 1–3 | Eis | Spaghetti-Eis | Raketen-Eis | Schoko-Crisp | GELATINI Vanille | CREMISSIMA, Vanille |
| 4–6 | Torten & Kuchen | DE LUXO Eierlikör | FIORENZA Schoko | FIORENZA Schoko | Apfelstreusel | Apfelstreusel |
| 7–9 | Kartoffel | Kartoffelpuffer | Kartoffelpuffer | Wellenschnitt | Pommes super fein | Pommes super fein |
| 10–12 | Gemüse & Obst | Himbeeren | Rahmspinat | Gemüsepfanne | Broccoli | Broccoli |
| 13–15 | Fisch | Schlemmerfilet | Schlemmerfilet | Fischstäbchen | Fischstäbchen | Seelachsfilet |
| 16–18 | Fleisch | Cevapcici | Cevapcici | Nuggets | Nuggets | Nuggets |

**Reihe Ost** (Türen nach −X):

| Module | Gruppe | Korb 1,70 | Korb 1,30 | Korb 0,90 | Korb 0,50 | Korb 0,10 |
|---|---|---|---|---|---|---|
| 1–4 | Pizza | RISTORANO Tonno | Knusprige Peperoni-Salami | Selection Salame (stehend) | Steinofen 3er | Steinofen 3er |
| 5–7 | Fertiggerichte | Hühnerfrikassee | Penne Gorgonzola | Chicken Dippers | Penne Gorgonzola | Hühnerfrikassee |
| 8–10 | Geflügel | Knusper-Ente | Knusper-Ente | Junge Ente | Junge Ente | Junge Ente |
| 11–13 | Backwaren | Croissants | Croissants | Brötchen (Beutel wie Brot-Datei) | Brötchen | Brötchen |
| 14–18 | Leer-/Reserve | Mischung aus allen Gruppen, Füllgrad 50 % | | | | |

Füllgrad 80 %, Eis und Pizza 70 % (am 29.12. stark gefragt). *Annahme.*

---

## 5. Abnahme
- [ ] Skript läuft fehlerfrei. Alle Waren sind Linked Duplicates.
- [ ] Keine echten Markennamen oder Logos, nur die Namen aus dieser Datei.
- [ ] Ware liegt in schrägen Gitterkörben, Beutel durcheinander, Kartons ordentlich. Leichter Raureif.
- [ ] Türstreifen in Gruppenfarben gut sichtbar.
- [ ] Polygonzahl der Abteilung unter 350.000.
