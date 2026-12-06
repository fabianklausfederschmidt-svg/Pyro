# AUFTRAG AN DICH (Terminal-Agent)

Fülle im Blender-Discounter „SPARFIX“ die Abteilung **Frühstück & Backzutaten** (Kaffee, Tee, Kakao, Kaffeesahne, Müsli, Cerealien, Haferflocken, Konfitüre, Nuss-Nougat-Creme, Honig, Backzutaten, Backmischungen):
1. Gibt es `build_sparfix.py` schon, ergänze eine Funktion `build_breakfast()` und rufe sie nach den Möbeln auf. Gibt es das Skript nicht, schreibe `build_breakfast.py`, das die Gondeln aus Abschnitt 2 und alle Waren in eine leere Szene baut.
2. Ausführen mit `blender --background --python <skript>.py`, `.blend` speichern, Kontrollbilder `renders/fruehstueck_a.png` (Kamera (18.7, 16, 1.5), Blick nach −X auf Gondel 03 O) und `renders/fruehstueck_b.png` (Kamera (22.3, 16, 1.5), Blick nach −X auf Gondel 04 O).
3. Abnahme in Abschnitt 7 prüfen.

**Regeln:**
- Alle Marken sind **erfundene Nachmache-Marken**. Keine echten Logos, keine echten Markennamen, keine Fotos. Form, Größe, Farben und Aufbau sollen an das Vorbild erinnern.
- 1 Einheit = 1 m, Maße unten in **cm**.
- Jede Ware einmal als Vorlage (Collection `PRODUCT_TEMPLATES`, ausgeblendet), aufstellen als **Linked Duplicates**. Sichtbares in Collection `BREAKFAST`.
- **Flüssige Ansicht:** Modifier (Fase, Subdivision, Displace) nur auf der Vorlage und dort anwenden (Apply); Duplikate tragen keine Modifier. Lange gleiche Reihen (Dosen, Flaschen, Kartons, Palettenlagen) per Geometry Nodes „Instance on Points“. Eine Ware unter 300 Dreiecke, Rundkörper 12 Segmente, Etiketten einer Abteilung in einem gemeinsamen Texture-Atlas.
- Kartons als Box mit 2 mm Fase. Vakuum-Kaffeepacks als Box mit 4 mm Fase und leicht unebener Oberfläche (Displace-Stärke 1 mm). Beutel als Kissenform (Box mit Subdivision 2, an den Siegelnähten flach gedrückt). Gläser als Rotationskörper aus einem Profil (Lathe), 12 Segmente, Material Glas (Transmission 1, Roughness 0,05) mit Inhalt als innerem Körper 2 mm kleiner.
- Etiketten als im Skript erzeugtes Bild (512 × 256 px), Schrift direkt ins Etikett-Bild malen (keine Text-Objekte auf Waren), kein Text unter 1 cm.

**Hinweis:** Gesichert sind Produkte, Füllmengen und Verpackungsart nach Fotos, dazu die Grundfarben. Alle Maße, Farbwerte und die Belegung sind **Schätzungen**.

---

## 1. Lage im Laden
- **Gondel 03, Ostseite** (Front bei x = 17,4, zeigt nach +X), y 12,6–26,35: Kaffee, Tee, Kakao, Kaffeesahne und Kondensmilch.
- **Gondel 04, Ostseite** (Front bei x = 21,0, zeigt nach +X), y 12,6–26,35: Müsli, Cerealien, Haferflocken, Aufstriche, Honig, Backzutaten, Backmischungen.
- Böden z = 0,12 / 0,45 / 0,80 / 1,15 / 1,50. Je 11 Module à 125 cm, Modul 1 bei y 12,6.
- Zucker und Mehl stehen bei den Grundnahrungsmitteln (Gondel 02 O), nicht hier.

## 2. Möbel
Gondel wie in der Einrichtungsdatei. Zusätzlich:
- **Kaffee-Display** an Gondel 03 O, Modul 1–2 auf z 0,12: offener Karton-Tray 60 × 40 × 15, rot #C8102E bedruckt, 2 Stück nebeneinander.
- **Backzutaten-Hakenleiste** an Gondel 04 O, Modul 10–11, zwischen z 1,15 und 1,50: Lochblech 250 × 30, 3 Reihen Haken à 20 cm Länge, Abstand 10 cm. Daran hängen Beutel mit Euroloch (Loch Ø 0,8 × 2,5 oben mittig).

---

## 3. Kaffee, Tee, Kakao, Kaffeesahne (Gondel 03 O)

Hausmarke Kaffee **BELLAROSA**: goldene geschwungene Schrift auf Vakuumpack, darunter eine Kaffeetasse von schräg oben. Die Sorte bestimmt die Grundfarbe.

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **BELLAROSA Röstkaffee kräftig**, 500 g gemahlen | Kaffee-Eigenmarke | Vakuum-Ziegel 9 × 6 × 16 (stehend) | Rot #C8102E, Wort „KRÄFTIG“ groß weiß in Versalien mittig, goldenes Logo oben, Tasse unten auf dunklem Grund |
| **BELLAROSA Kaffee Gold**, 500 g | dito | Vakuum-Ziegel 9 × 6 × 16 | Gold-gelb #D9B24C mit Glanz (Metallic 0,6), Wort „GOLD“ schwarz in Versalien, schwarzes Band unten, Tasse |
| **BELLAROSA Mild & Fein**, 500 g | dito | Vakuum-Ziegel 9 × 6 × 16 | Hellblau #8EC1E6 °, sonst gleicher Aufbau |
| **BELLAROSA Caffè Crema**, 1 kg ganze Bohne | dito | Standbodenbeutel 14 × 8 × 26 mit Aromaventil (Scheibe Ø 2) | Dunkelbraun #4A2E1F, Schrift „Caffè Crema“ weiß, Bohnen-Abbildung |
| **BELLAROSA Kaffeepads Crema**, 16 Stück | dito | Beutel 17 × 8 × 19 | Braun #6B4A32 mit Tassenbild, Schrift „Caffè Crema“ weiß geschwungen |
| **BELLAROSA Cappuccino Vanille**, 500 g | dito | Dose Ø 10 × 15 mit Kunststoffdeckel | Creme-weiß, Tasse mit Milchschaum, Band vanillegelb |
| **FAIRWELT Bio Hochland-Kaffee löslich**, 100 g | Fairtrade-Eigenmarke | Glas Ø 7,5 × 13, Deckel Ø 7 × 2 | Deckel gelb #F2C500, Etikett dunkelbraun #3C2A1E mit Kaffeepflanze und grünem Bio-Sechseck |
| **DALLMEIER Prodolce**, 500 g | bekannte Röstkaffeemarke | Vakuum-Ziegel 9 × 6 × 16 | Dunkelblau-schwarz #1C2340, goldene Wappen-Linie, Schrift gold ° |
| **NESKAFFE Classic**, 200 g | bekannter löslicher Kaffee | Glas Ø 9 × 14 mit rotem Deckel | Deckel rot #D2232A, Etikett schwarz-rot ° |
| **LORD NEWTON Kamillentee**, 20 Beutel | Tee-Eigenmarke | Schachtel 13 × 6,5 × 7 (liegend) | Weiß-hellgelb #FBF3C4 mit Kamillenblüten, Logo blaues Oval #1F3D8A mit weißer Schrift |
| **LORD NEWTON Schwarzer Tee**, 25 Beutel | dito | Schachtel 13 × 6,5 × 7 | Dunkelrot-braun #7A1F1F °, blaues Oval |
| **LORD NEWTON Grüner Tee**, 20 Beutel | dito | dito | Hellgrün #9CC86B °, blaues Oval |
| **FAIRWELT Bio Earl Grey**, 20 Beutel | Fairtrade-Tee | Schachtel 13 × 6,5 × 7 | Dunkelgrün-schwarz #1E2B24, Teeblatt-Muster, kleines Bio-Sechseck |
| **TEEKESSEL Winterzeit**, 20 Beutel | bekannte Teemarke | Schachtel 13 × 6,5 × 7 | Tiefrot mit Schneeflocken °, Marke weiß |
| **GOODY CHOC Kakaopulver**, 800 g | Kakao-Eigenmarke | Karton 15 × 8 × 21 | Gelb #F7D117, brauner Schriftzug, Tasse Kakao |
| **NESQUIRL Kakao Nachfüllbeutel**, 500 g | bekannte Kakaomarke | Standbodenbeutel 16 × 7 × 24 | Gelb #F6D000 mit eigener Figur (Eichhörnchen mit Strohhalm), Schrift rot ° |
| **MILBELLA Kaffeesahne 10 %**, 20 × 10 g | Molkerei-Eigenmarke | Portionsbecher Ø 3,5 × 2 in Folienträger 5 × 4 Stück = 18 × 14 × 2 | Deckelfolie weiß mit blauem Rand #2A6EBB, Träger durchsichtig |
| **MILBELLA Kaffeesahne-Kännchen 12 %**, 200 g | dito | Kännchen Ø 6 × 9 mit Ausguss | Weiß mit blauem Band |
| **MILBELLA Kondensmilch 7,5 %**, 340 g | dito | Getränkekarton 6 × 5 × 11,5, Schraubkappe Ø 2 | Blau #2A6EBB mit weißer Schrift und Milchkännchen-Bild |
| **MILBELLA Kaffeeweißer**, 250 g | dito | Glas Ø 8 × 12 mit weißem Deckel | Etikett blau-weiß ° |

°: Farbe nicht am Foto geprüft.

---

## 4. Müsli, Cerealien, Aufstriche, Honig (Gondel 04 O, Modul 1–8)

Hausmarke Cerealien **CROWNVALE**: blaues Schild #1D3F8F mit weißer Schrift und kleiner goldener Krone über dem „W“.

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **CROWNVALE Cornflakes**, 375 g | Cerealien-Eigenmarke | Karton 19 × 7 × 28 | Weiß #F7F7F2 mit grün-gelber Maiskolben-Grafik, Schrift „CORN FLAKES“ grün #2E7D32 groß, Schale mit Flakes |
| **CROWNVALE Choco Planets**, 375 g | dito | Karton 19 × 7 × 28 | Gelb #F6C800, Schale mit braunen Kugeln, Schrift braun, blaues Schild |
| **CROWNVALE Golden Puffs Honig**, 400 g | dito | Karton 19 × 7 × 28 | Orange-gelb, Honiglöffel ° |
| **CROWNVALE Haferflocken kernig**, 500 g | dito | Beutel 15 × 6 × 22 | Gelb #F2C300 mit blauem Querband #1D3F8F, Schale mit Flocken |
| **CROWNVALE Knusper-Müsli Schoko**, 750 g | dito | Standbodenbeutel 20 × 8 × 30 | Dunkelbraun #3A2A20, Schrift „KNUSPER“ weiß, Sichtfenster 6 × 10 |
| **CROWNVALE Premium-Müsli Früchte & Kerne**, 750 g | dito | Standbodenbeutel 20 × 8 × 30 | Schwarz-dunkelblau #1B1F2B, Schale mit Beeren, Sichtfenster |
| **MASTER CRUNCH Schoko-Knusper**, 500 g | Premium-Müsli-Eigenmarke | Standbodenbeutel 18 × 8 × 28 | Schwarz mit goldener Schrift ° |
| **KÖHLER Zarte Haferflocken**, 500 g | bekannte Haferflockenmarke | Karton 15 × 6 × 22 | Blau #1E4FA0 mit grünem Band, Wappen-artiges Oval ° |
| **MARILOU Konfitüre Extra Erdbeere**, 450 g | Konfitüre-Eigenmarke | Glas Ø 7,5 × 11, Twist-off-Deckel Ø 7 × 1,5 | Deckel mit Karomuster rot-weiß °, Etikett weiß mit Erdbeeren, Inhalt #B3122E |
| **MARILOU Konfitüre Extra Himbeere / Sauerkirsche / Waldfrucht**, je 450 g | dito | dito | Gleiches Glas, Inhalt #A0153E / #6E0F23 / #4A1530, Etikett mit Früchten |
| **MARILOU Süße Orange Marmelade**, 450 g | dito | Glas Ø 7,5 × 11 | Deckel gold-orange #E2A13A, Etikett hellgrün mit Orangen, Inhalt #E8891E durchscheinend |
| **CHOCO NUSSINA Nuss-Nougat-Creme**, 400 g | Aufstrich-Eigenmarke | Glas Ø 8 × 10,5, Deckel Ø 7,5 × 2 | Deckel rotbraun #7A2A1E, Etikett dunkelbraun #4A2C1E mit Schrift „Choco Nussina“ weiß-rot, Haselnüsse, Inhalt #5A3220 |
| **NUSSELLA Nuss-Nougat-Creme**, 450 g | bekannte Nuss-Nougat-Creme | Glas Ø 8,5 × 11 mit weißem Deckel | Etikett weiß, Schrift schwarz mit rotem Anfangsbuchstaben, Brot mit Creme. **Kein** Original-Schriftzug |
| **MARILOU Blütenhonig flüssig**, 500 g | Honig-Eigenmarke | Spenderflasche kopfstehend 7 × 5 × 17, Klappdeckel unten | Honigfarben durchscheinend #C98A1B, Etikett weiß-gold mit Biene |
| **MARILOU Cremiger Blütenhonig**, 500 g | dito | Glas Ø 8 × 10, Deckel gold #C9A13B | Inhalt hellgelb-opak #E8C76A, Etikett weiß mit Blüten |
| **MARILOU Waldhonig**, 500 g | dito | Glas Ø 8 × 10 | Inhalt dunkel #6A3A12, Etikett grün ° |
| **LANGWIESE Bergblüten-Honig**, 500 g | bekannte Honigmarke | Glas Ø 8 × 10, Deckel gelb | Etikett mit Berglandschaft ° |

---

## 5. Backzutaten, Backmischungen (Gondel 04 O, Modul 9–11)

Hausmarke Backen **BELBACK** (gleich wie beim Mehl): blaues Logo-Feld #1F4E9A mit weißer Schrift.

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **BELBACK Backpulver**, 10 × 15 g | Backzutat-Eigenmarke | Briefchen-Streifen in Hülle 15 × 9 × 2 | Orange-gelb #F5A623, blaues Logo |
| **BELBACK Vanillinzucker**, 15 × 8 g | dito | Hülle 15 × 9 × 2,5 | Gelb #F7D23A mit Vanilleschote |
| **BELBACK Haselnüsse gemahlen**, 200 g | dito | Beutel 14 × 5 × 21, Euroloch | Grün #2F6B3A mit goldenem Rand, Haselnuss-Bild |
| **BELBACK Mandeln gemahlen**, 200 g | dito | dito | Hellbraun-beige °, Mandeln |
| **BELBACK Raspelschokolade Zartbitter**, 100 g | dito | Beutel 12 × 4 × 18, Euroloch | Rot-orange #D9541E, Schokoraspel-Bild |
| **BELBACK Kuvertüre weiß**, 200 g | dito | Beutel 12 × 4 × 18 | Blau #1F4E9A mit weißer Schokolade ° |
| **BELBACK Kuchenglasur Vollmilch**, 125 g | dito | Schale 12 × 9 × 3 im Karton | Braun mit Glasur-Bild ° |
| **BELBACK Zuckerdekor**, 80 g | dito | Streudose Ø 5 × 10 | Bunt, durchsichtig mit farbigen Streuseln |
| **BELBACK Kuchenteig in Aluschale Marmor**, 400 g | dito | Karton 26 × 12 × 8 | Weiß-blau mit Foto Marmorkuchen-Scheiben, blaues Logo |
| **BELBACK Brotbackmischung Bauernbrot**, 1 kg | dito | Papierbeutel 12 × 8 × 24, oben gefaltet | Beige-braun #C9A877 mit Brotlaib-Bild, Schrift dunkelbraun |
| **GRAFENBRÜCK Backmischung Vollkornbrot**, 1 kg | Bäckerei-Marke (wie Brot-Abteilung) | Papierbeutel 12 × 8 × 24 | Gelbes Banner #F2C200 oben, Brotbild |
| **SÜSSWERK Würfelzucker**, 1 kg | bekannter Markenzucker | Karton 18 × 11 × 9 | Weiß mit rotem Feld #D2232A, zwei Kaffeetassen-Bilder, Schrift „Würfel“ |
| **DR. OTTKER Tortenguss rot**, 3 × 12 g | bekannte Backzutatenmarke | Hülle 13 × 9 × 1,5 | Weiß mit rotem Feld und eigenem ovalen Logo ° |

---

## 6. Belegung

**Gondel 03 O** (11 Module):

| Boden (z) | Modul 1–3 | Modul 4–6 | Modul 7–9 | Modul 10–11 |
|---|---|---|---|---|
| 1,50 | FAIRWELT löslich, NESKAFFE | BELLAROSA Cappuccino | LORD NEWTON Tee (alle) | TEEKESSEL Winterzeit, FAIRWELT Earl Grey |
| 1,15 | BELLAROSA Mild & Fein | BELLAROSA Kaffeepads | LORD NEWTON Kamille | GOODY CHOC, NESQUIRL |
| 0,80 | BELLAROSA Kaffee Gold | BELLAROSA Caffè Crema | DALLMEIER Prodolce | MILBELLA Kondensmilch, Kaffeeweißer |
| 0,45 | BELLAROSA Röstkaffee kräftig (3 Reihen hoch) | BELLAROSA Gold (Tray) | BELLAROSA Caffè Crema (Tray) | MILBELLA Kaffeesahne 20er, Kännchen |
| 0,12 | Kaffee-Display (Abschnitt 2), dahinter Umkartons | Umkartons Kaffee 12 Packs 28 × 19 × 17 | Umkartons | Umkartons |

**Gondel 04 O** (11 Module):

| Boden (z) | Modul 1–2 | Modul 3–4 | Modul 5–6 | Modul 7–8 | Modul 9–11 |
|---|---|---|---|---|---|
| 1,50 | CROWNVALE Golden Puffs | MASTER CRUNCH | NUSSELLA | LANGWIESE Honig | Hakenleiste: Nüsse, Raspelschokolade, Kuvertüre |
| 1,15 | CROWNVALE Choco Planets | CROWNVALE Premium-Müsli | CHOCO NUSSINA | MARILOU Waldhonig | Hakenleiste (2. und 3. Reihe) |
| 0,80 | CROWNVALE Cornflakes | CROWNVALE Knusper-Müsli | MARILOU Konfitüren (4 Sorten nebeneinander) | MARILOU Cremiger Blütenhonig | Backpulver, Vanillinzucker, Tortenguss in Schütten; Zuckerdekor |
| 0,45 | CROWNVALE Cornflakes (2 Reihen hoch) | KÖHLER Haferflocken | MARILOU Orange Marmelade | MARILOU Honig flüssig (kopfstehend) | Kuchenteig Aluschale, SÜSSWERK Würfelzucker |
| 0,12 | CROWNVALE Haferflocken im Umkarton (Deckel ab) | Umkartons | Konfitüre im Tray 6 Gläser | Honig im Tray | BELBACK und GRAFENBRÜCK Brotbackmischungen |

Abstand zwischen Waren 1 cm, zwischen Sorten 3 cm. Briefchen-Hüllen stehen in Schütten (Kunststoffbox 16 × 30 × 10, transparent). Füllgrad 85 %, bei Kaffee 70 % (gut verkauft).

---

## 7. Abnahme
- [ ] Skript läuft fehlerfrei. Alle Waren sind Linked Duplicates.
- [ ] Keine echten Markennamen oder Logos, nur die Namen aus dieser Datei.
- [ ] Kaffee als Vakuum-Ziegel in Rot und Gold gut sichtbar, Gläser mit durchscheinendem Inhalt, Honigflaschen stehen auf dem Kopf, Backbeutel hängen an Haken.
- [ ] Polygonzahl der Abteilung unter 300.000.
