# AUFTRAG AN DICH (Terminal-Agent)

Fülle im Blender-Discounter „SPARFIX“ die Abteilung **Konserven** (Gemüse, Obst, Sauerkonserven, Hülsenfrüchte, Fisch, Wurst):
1. Gibt es `build_sparfix.py` schon, ergänze eine Funktion `build_canned_goods()` und rufe sie nach den Möbeln auf. Gibt es das Skript nicht, schreibe `build_canned_goods.py`, das die Gondel aus Abschnitt 2 und alle Waren in eine leere Szene baut.
2. Ausführen mit `blender --background --python <skript>.py`, `.blend` speichern, Kontrollbild `renders/konserven.png` (Kamera (11.5, 16, 1.5), Blick nach +X auf Gondel 02 W, und ein zweites (11.5, 22, 1.5) nach −X auf Gondel 01 O).
3. Abnahme in Abschnitt 6 prüfen.

**Regeln:**
- Alle Marken sind **erfundene Nachmache-Marken**. Keine echten Logos, keine echten Markennamen, keine Fotos. Form, Größe, Farben und Etikettaufbau sollen an das Vorbild erinnern.
- 1 Einheit = 1 m, Maße unten in **cm**.
- Jede Ware einmal als Vorlage (Collection `PRODUCT_TEMPLATES`, ausgeblendet), im Regal nur **Linked Duplicates**. Sichtbares in Collection `CANNED_GOODS`.
- **Flüssige Ansicht:** Modifier (Fase, Subdivision, Displace) nur auf der Vorlage und dort anwenden (Apply); Duplikate tragen keine Modifier. Lange gleiche Reihen (Dosen, Flaschen, Kartons, Palettenlagen) per Geometry Nodes „Instance on Points“. Eine Ware unter 300 Dreiecke, Rundkörper 12 Segmente, Etiketten einer Abteilung in einem gemeinsamen Texture-Atlas.
- **Dosen**: Zylinder 12 Segmente, Rand oben und unten 3 mm wulstig, Deckel Silber #C8CCD0 (Metallic 1.0, Rough 0.3), Aufreißring wo angegeben. Etikett umlaufend, Höhe = Dosenhöhe − 1 cm.
- **Gläser**: Zylinder mit gerundeter Schulter, Glas (Transmission 1.0), Inhalt als zweiter, leicht kleinerer Körper in der Inhaltsfarbe. Twist-off-Deckel Ø = Glas-Ø − 1 cm, 1,2 cm hoch, Farbe wie angegeben.
- Etiketten als im Skript erzeugtes Bild (512 × 256 px): Farbflächen, Bänder, einfache Formen als „Bild“ der Ware. Schrift direkt ins Etikett-Bild malen (keine Text-Objekte auf Waren), kein Text unter 1 cm.

**Hinweis:** Gesichert sind Füllmengen, Verpackungsart und grobe Farben nach Fotos sowie die Standarddose 850 ml (Ø 9,9 × 11,9 cm). Alle anderen Maße, Farbwerte und die Belegung sind **Schätzungen**.

**Dosengrößen (gelten für alle Tabellen):**
| Kürzel | Inhalt | Maß (cm) |
|---|---|---|
| D850 | 850 ml / 800–820 g | Ø 9,9 × 11,9 (gesichert) |
| D425 | 425 ml / 400 g | Ø 7,3 × 11,0 |
| D580 | 580 ml | Ø 9,9 × 8,5 |
| D212 | 212 ml | Ø 7,3 × 6,0 |
| FL125 | Fischdose flach 125 g | 15,5 × 10 × 2,5, rechteckig mit runden Ecken, Aufreißdeckel |
| OV200 | Fischdose oval 200 g | Oval 16 × 10 × 3, Aufreißdeckel |
| TH185 | Thunfisch rund | Ø 8,5 × 4,5 |
| G720 | Glas 720 ml | Ø 9,0 × 15,5 |
| G370 | Glas 370 ml | Ø 7,0 × 13,0 |
| G550 | Würstchenglas 550 g | Ø 9,0 × 19,0 |

---

## 1. Lage im Laden
- **Gondel 01, Ostseite** (Front bei x = 10,2, zeigt nach +X), y 12,6–26,35: Gemüse-, Obst- und Sauerkonserven.
- **Gondel 02, Westseite** (Front bei x = 12,8, zeigt nach −X), y 12,6–26,35: Tomaten, Hülsenfrüchte, Fisch- und Wurstkonserven.
- Böden z = 0,12 / 0,45 / 0,80 / 1,15 / 1,50. Schwere Dosen und Gläser unten, kleine Dosen oben.

## 2. Möbel
Gondel wie in der Einrichtungsdatei (Modul 1,25 × 0,5 je Seite × 1,80, Holzblende oben, Preisleiste mit ESL-Schildern). Zusätzlich: **Papp-Trays** 3 cm hoch für Dosen (6er: 30 × 20, 12er: 40 × 30), Pappe #B0855A, und offene **Schrumpf-Trays** mit Klarfolie für Gläser.

---

## 3. Gemüse, Obst, Sauerkonserven (Gondel 01 O)

Hausmarke Gemüse **FRISCHONA**: Etikett hellgrün #8CC63F mit weißem Feld, oben rotes Band #D52B1E mit weißer Schrift „FRISCHONA“ in einer gewellten Schleife. Hausmarke Obst **HARVEST-HOF**: Etikett dunkelblau #1F2F6B, rotes Schleifen-Band mit weißer Schrift „HARVEST-HOF“.

| Name im Spiel | Vorbild-Typ | Größe | Design |
|---|---|---|---|
| **FRISCHONA Erbsen mit Möhrchen** | Gemüsedose Eigenmarke | D850 | Grün-Weiß, Bild: Haufen Erbsen (#5A9B2A Punkte) und Möhrenwürfel (#E8701E) |
| **FRISCHONA Sonnenmais** | Mais-Dose | D425 | Grün, großes gelbes Bild Maiskörner #F2C83A, Schrift „Sonnenmais“ dunkelgrün |
| **FRISCHONA Brechbohnen** | Bohnen im Glas | G720, Deckel grün | Inhalt grün #6B9B3A, Etikett grün-weiß |
| **FRISCHONA Spargel** | Spargel im Glas | G370, Deckel gold | Inhalt weiß-gelb #EDE3B5 (stehende Stangen), Etikett grün mit goldenem Rand |
| **FRISCHONA Gewürzgurken** | Gurken im Glas | G720, Deckel gold #C9A13A | Inhalt dunkelgrün #3E5A23 mit Gewürzen, Etikett grün mit Gurkenbild |
| **FRISCHONA Cornichons** | Cornichons | G370, Deckel gold | Inhalt kleine Gurken, Etikett grün mit gelbem Abzeichen |
| **FRISCHONA Weinsauerkraut** | Sauerkraut-Dose | D850 | Etikett creme #EFE6C6 mit grünem Band, Bild Sauerkraut (hellgelbe Fäden) |
| **FRISCHONA Bio-Apfelmus** | Apfelmus im Glas | G370, Deckel grün | Inhalt hellgelb #E8D58A, Etikett weiß-grün, grünes Bio-Sechseck |
| **HARVEST-HOF Pfirsich-Hälften** | Obstkonserve Eigenmarke | D850 | Dunkelblau, rotes Band, Bild: 3 Pfirsichhälften orange #F2A13A |
| **HARVEST-HOF Fruchtcocktail** | Obstkonserve | D850 | Dunkelblau, Bild: bunte Fruchtstücke |
| **HARVEST-HOF Ananas-Scheiben** | Ananas-Dose | D580 | Dunkelblau, Bild: gelbe Ringe #F2D24A |
| **HARVEST-HOF Sauerkirschen** | Kirschen im Glas | G720, Deckel rot | Inhalt dunkelrot #6E0F1E, Etikett rot #C8102E mit rotem Banner |
| **SPREEGRUND Gürkchen** | Marken-Gurken aus dem Spreewald | G720, Deckel grün | Etikett hellgrün mit Holzkahn-Silhouette, Schrift „SPREEGRUND“ |

## 4. Tomaten, Hülsenfrüchte, Fisch, Wurst (Gondel 02 W)

| Name im Spiel | Vorbild-Typ | Größe | Design |
|---|---|---|---|
| **NOSTRA Geschälte Tomaten** | Tomatendose Eigenmarke | D425 | Rot #D52B1E mit weißer Schrift „Nostra“ in Schreibschrift, Bild ganze Tomaten mit Basilikum |
| **NOSTRA Gehackte Tomaten** | Tomatendose | D425 | wie oben, unten grünes Band „gehackt“ |
| **NOSTRA Passierte Tomaten** | Tomaten im Getränkekarton | Karton 7 × 5 × 17 mit Schraubdeckel rot | Rot-blau: oben dunkelblau #1F3A93 mit „Nostra“, unten rot mit Tomatenbild |
| **CAMPO VERDE Kidney-Bohnen** | Hülsenfrüchte Eigenmarke | D425 | Rot #C8102E mit gelbem Streifen, Bild rote Bohnen #7A1F1E |
| **HATHERFIELD Baked Beans** | Bohnen in Tomatensauce | D425 | Hellblau #6FA8DC, Bild Bohnen in Sauce orange |
| **NIXEN Thunfisch in eigenem Saft** | Thunfisch Eigenmarke | TH185, Aufreißring | Blau #1F5FA8, Welle weiß, Bild Thunfischstück |
| **NIXEN Thunfisch in Öl** | Thunfisch | TH185 | wie oben mit gelbem Band |
| **NIXEN Sardinen in Öl** | Sardinen | FL125 | Blau-weiß, Bild Sardinen silber |
| **SØBY Makrelenfilets** | Makrelen aus Dänemark (Marke) | FL125 | Dunkelgrün #1E3B20 mit goldener Schrift „SØBY“, Bild Makrele |
| **FISCHERSTOLZ Heringsfilets in Tomatensauce** | Heringsdose | OV200, Aufreißring | Weiß mit rotem Rand #C8102E, Bild Heringsfilet in roter Sauce |
| **PETRUS Brathering** | Brathering-Dose | Rechteckdose 18 × 11 × 4 | Gelb-orange #F2A51E, Bild gebratene Fische |
| **DULINO Bockwurst** | Würstchen im Glas Eigenmarke | G550, Deckel rot | Inhalt: 6 Würstchen stehend, Ø 2,6 × 17, rötlich-braun #B85A3A, Etikett rot-weiß |
| **DULINO Frühstücksfleisch** | Frühstücksfleisch-Dose | Rechteckdose 10 × 6 × 8, Aufreißschlüssel | Rot #C8102E mit weißem Feld, Bild Fleischscheibe rosa |
| **REHMANN Hausmacher Leberwurst** | Dosenwurst aus Schwaben (Marke) | D212 | Creme mit grünem Band, Fachwerkhaus-Strichzeichnung |

---

## 5. Belegung

**Gondel 01 O** (y 12,6–26,35, 11 Module à 1,25 m, Modul 1 vorne):

| Boden (z) | Modul 1–3 | Modul 4–6 | Modul 7–9 | Modul 10–11 |
|---|---|---|---|---|
| 1,50 | FRISCHONA Spargel, Bio-Apfelmus | FRISCHONA Cornichons | HARVEST-HOF Ananas | SPREEGRUND Gürkchen |
| 1,15 | FRISCHONA Sonnenmais | FRISCHONA Brechbohnen | HARVEST-HOF Fruchtcocktail | HARVEST-HOF Sauerkirschen |
| 0,80 | FRISCHONA Erbsen mit Möhrchen | FRISCHONA Gewürzgurken | HARVEST-HOF Pfirsich | FRISCHONA Weinsauerkraut |
| 0,45 | FRISCHONA Erbsen (12er-Tray) | FRISCHONA Gewürzgurken (Schrumpf-Tray) | HARVEST-HOF Pfirsich (Tray) | Weinsauerkraut (Tray) |
| 0,12 | Trays 2-fach gestapelt (Nachschub) | dito | dito | dito |

**Gondel 02 W:**

| Boden (z) | Modul 1–3 | Modul 4–6 | Modul 7–9 | Modul 10–11 |
|---|---|---|---|---|
| 1,50 | NIXEN Sardinen, SØBY Makrelen (flach gestapelt, 4 hoch) | FISCHERSTOLZ Hering, PETRUS Brathering | NIXEN Thunfisch (Saft + Öl, 3 hoch) | REHMANN Leberwurst |
| 1,15 | NOSTRA Passierte Tomaten | CAMPO VERDE Kidney-Bohnen | HATHERFIELD Baked Beans | DULINO Frühstücksfleisch |
| 0,80 | NOSTRA Geschälte Tomaten | NOSTRA Gehackte Tomaten | Weiße Riesenbohnen (FRISCHONA, D425, Etikett grün-weiß, Bild weiße Bohnen in Tomatensauce) | DULINO Bockwurst |
| 0,45 | NOSTRA Tomaten im 12er-Tray | CAMPO VERDE im Tray | HATHERFIELD im Tray | DULINO Bockwurst im Schrumpf-Tray |
| 0,12 | Trays 2-fach gestapelt | dito | dito | dito |

Abstand zwischen Waren 0,5 cm, zwischen Sorten 3 cm. Reihen nach hinten auffüllen. Füllgrad 85 %, einzelne Lücken vorne. Unter jeder Sorte ein ESL-Schild.

---

## 6. Abnahme
- [ ] Skript läuft fehlerfrei. Alle Waren sind Linked Duplicates.
- [ ] Keine echten Markennamen oder Logos, nur die Namen aus dieser Datei.
- [ ] Dosen in vier erkennbaren Größen, Fischdosen flach, Gläser durchsichtig mit sichtbarem Inhalt.
- [ ] FRISCHONA-Ware grün mit rotem Band, HARVEST-HOF dunkelblau mit rotem Band, NOSTRA rot.
- [ ] Polygonzahl der Abteilung unter 300.000.
