# AUFTRAG AN DICH (Terminal-Agent)

Fülle im Blender-Discounter „SPARFIX“ die Abteilung **Drogerie** mit Produkten:
1. Gibt es `build_sparfix.py` / `sparfix.blend` schon, erweitere das Skript um eine Funktion `build_drugstore()` und rufe sie nach `build_sales_floor()` auf. Gibt es sie nicht, schreibe `build_drugstore.py`, das nur das Regal aus Abschnitt 2 plus alle Produkte in eine leere Szene baut.
2. Ausführen mit `blender --background --python <skript>.py`, `.blend` speichern, eine Kontrollaufnahme `renders/drogerie.png` rendern (Kamera auf (33,1, 15,5, 1,5), Blick nach +X auf Gondel 08 West).
3. Prüfe die Abnahme in Abschnitt 6.

**Regeln:**
- Alle Produkte sind **erfundene Nachmache-Marken**. Keine echten Logos, keine echten Markennamen, keine Fotos. Man soll am Aussehen (Form, Größe, Farben, Aufbau der Packung) erkennen, welches Produkt gemeint ist, aber Name und Design sind geändert.
- 1 Einheit = 1 m. Maße unten in **cm**, im Skript durch 100 teilen.
- Jedes Produkt einmal als Vorlage bauen (Collection `PRODUCT_TEMPLATES`, ausgeblendet), im Regal nur **Linked Duplicates**. Collection für alles Sichtbare: `DRUGSTORE`.
- **Flüssige Ansicht:** Modifier (Fase, Subdivision, Displace) nur auf der Vorlage und dort anwenden (Apply); Duplikate tragen keine Modifier. Lange gleiche Reihen (Dosen, Flaschen, Kartons, Palettenlagen) per Geometry Nodes „Instance on Points“. Eine Ware unter 300 Dreiecke, Rundkörper 12 Segmente, Etiketten einer Abteilung in einem gemeinsamen Texture-Atlas.
- Etiketten: pro Produkt ein kleines Bild (256 × 256 px) im Skript über `bpy.data.images.new` erzeugen und mit Pixeln füllen: Farbflächen, Bänder und Bilder als einfache Formen (Blatt = grüne Ellipse, Tropfen, Welle). Schrift direkt ins Etikett-Bild malen (keine Text-Objekte auf Waren, sonst ruckelt die Ansicht). Kein Text kleiner als 1 cm, sonst weglassen.
- Low-Poly: Flaschen 12 Segmente, im Querschnitt oval = Zylinder in X um 0,6 gestaucht. Tuben als Zylinder, ein Ende flach gedrückt (Scale Y 0,1 auf den letzten 2 cm). Kartons als Box mit 2 mm Fase.
- Kunststoff: `MAT_Plastic` Rough 0.35. Durchscheinende Flaschen (Shampoo, Mundspülung): Transmission 0.6 in der Flaschenfarbe.

**Hinweis:** Alle Maße und **alle Farbwerte sind Schätzungen** nach Produktfotos. Gesichert sind nur Füllmengen und Produktnamen der Vorbilder. Die Regalbelegung ist eine Annahme. Produkte mit **°** konnte ich nicht auf einem deutlichen Foto prüfen: Ihr Design ist aus dem allgemeinen Aussehen der Vorbilder abgeleitet und unsicherer als der Rest.

---

## 1. Lage im Laden

- **Gondel 08 Westseite** (Mittellinie x = 34,9, Front bei x = 34,4, zeigt nach −X), y 12,6–26,35 (11 Module à 1,25 m).
- Reihenfolge von vorn (y 12,6) nach hinten: Mundpflege → Haare → Duschen/Seife → Deo/Rasur → Damenhygiene/Watte → Taschentücher → Baby (Windeln, hinten, weil groß). *Annahme.*
- Drogerie-Variante des Regals: weiße Böden statt dunkler, damit die Abteilung heller wirkt. *Annahme.*

## 2. Möbel (nur bauen, falls noch nicht vorhanden)

**Gondelmodul `FX_Gondola`**: 1,25 breit × 1,0 tief (je Seite 0,5) × 1,80 hoch. Böden Oberkante z = 0,12 / 0,45 / 0,80 / 1,15 / 1,50, je 0,47 tief (unten 0,50), 2 cm dick, 3° nach vorn geneigt. Preisleiste 4 cm mit ESL-Schildern 8 × 4 cm. Holzblende oben z 1,80–2,05.
**Drogerie-Variante:** Böden weiß #F2F2F2 (Rough 0.4), unter jeder Bodenkante eine LED-Linie (`MAT_LED`, Stärke 2).

**Papp-Tray `RM_Tray_Drug`**: offene Schale 4 cm hoch, weiß mit dunkelblauem Rand #1A3A7A (Eigenmarken-Tray), für 2 × 4 Flaschen. Viele Eigenmarken-Produkte stehen in solchen Trays. *Nach Regalfoto.*

---

## 3. Produkte

Spalten: **Name im Spiel** | erkennbares Vorbild (nur zur Orientierung, nicht ins Modell schreiben) | Form und Maß (B × T × H in cm) | Design.

### 3.1 Mundpflege
| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **DENTALIX Complex 3 Mint Fresh**, 125 ml | Discounter-Eigenmarke Zahncreme | Faltschachtel 20 × 4,5 × 4 liegend; Tube darin | Weiß #FFFFFF, links blaue Großschrift „dentalix“ #1D4F9C, rechts grünes Minzblatt #3BA34A, dünner grüner Streifen oben. Sorte Kräuter: grünes Band mit Kräutern. Sorte Sensitive: hellblaues Band #7FB8E6. |
| **DENTALIX Mundspülung Mint**, 500 ml | Discounter-Eigenmarke Mundwasser | Flasche 8 × 5,5 × 22, oben Messbecher-Deckel weiß Ø 4 × 3; durchscheinend grün #2FA36B | Etikett weiß mit blauem „dentalix“ und grünem Kreis-Logo (Zahn-Umriss). Sorte X-tra Mint: blau #2B6FD6. |
| **DENTALIX Kids Zahncreme**, 50 ml ° | Discounter-Eigenmarke | Stehtube 4 × 3 × 14, Deckel unten | Bunt: orange #F28C00 (Orange), lila (Waldbeeren), grün (Dschungel), Comic-Tier als Kreis. |

### 3.2 Haare
| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **CIENNA Tag für Tag Shampoo Frucht & Vitamin**, 300 ml | Discounter-Eigenmarke Shampoo | ovale Flasche 7,5 × 4,5 × 21, Klappdeckel unten weiß; durchscheinend goldgelb #F2B42A | Oben dunkelblaues Feld #1A3A7A mit weißer Schrift „Cienna“. Darunter kleine orange Schrift „Frucht & Vitamin“, Bild: Orange, Kiwi, Pfirsich (Kreise). Sorte 7 Kräuter: grün #6FAE3A. Anti-Schuppen: blau #3A78C9. Men: dunkelgrau #3A3D40. |
| **GARNISCH Fructa Shampoo** ° | bekannte grüne Shampoo-Marke | Flasche 7 × 4 × 20, Klappdeckel | Knallgrün #7AC143, schwarze Schrift „Fructa“. |
| **SCHAUMIA Shampoo 7 Kräuter** ° | bekanntes Familien-Shampoo | Flasche 7,5 × 4,5 × 21 | Weiß mit grünem Band #4C8C2B und dunkelblauer Schrift „Schaumia“. |

### 3.3 Duschen, Seife, Pflege
| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **CIENNA Duschgel**, 300 ml | Discounter-Eigenmarke Duschgel | Flasche 7 × 4 × 19, Klappdeckel unten | Im Tray: viele Sorten nebeneinander, Flasche weiß bis pastell (Pfirsich #F7C69A, Mint #A8DCC8, Lila #C9B3DE, Gelb #F6E27A, Blau #9CC7EA). Oben dunkelblaues „Cienna“-Feld. |
| **CIENNA Cremeseife Milch & Honig**, 500 ml | Discounter-Eigenmarke Flüssigseife | Pumpflasche Ø-oval 8 × 5 × 18, Pumpkopf weiß 4 cm | Flasche cremegelb #F3E2A6, dunkelblaues Etikett-Feld oben, Bild: Honigtropfen und Milch. Sorte Aloe: weiß-grün. Wasserlilie: blau #3A6EB5. Nachfüllbeutel 500 ml: Standbeutel 14 × 4 × 22 im selben Design. |
| **CIENNA Deoroller Lotus**, 50 ml | Discounter-Eigenmarke Deo | Roller Ø 4,5 × 11, Kugelkappe Ø 4,5 × 4 | Weiß, hellblau #8FC6E8 und gelb #F6D64E (je Sorte), schmales blaues „Cienna“-Feld. Stehen im dunkelblauen Display-Tray #1A3A7A mit weißer Schrift „Cienna“. |
| **NIVELLA Deo Roll-on** ° | bekannte blaue Pflegemarke | Roller Ø 4,5 × 11 | Dunkelblau #1F2F6B mit weißer Schrift „Nivella“. |
| **G. BELLONI Rasierschaum**, 300 ml ° | Discounter-Eigenmarke Herren | Spraydose Ø 5,3 × 19 | Silber #C0C4C8 mit blauem Band #1F4F9E und weißer Schrift „G. Belloni“. |
| **G. BELLONI 5-Klingen-Rasierer** ° | Discounter-Eigenmarke | Blister 12 × 3 × 20 am Haken | Schwarz-Silber, Rasierer im Klarsichtfenster. |

### 3.4 Hygiene, Watte, Taschentücher
| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **SIEMPRA Tampons Normal**, 32 Stück | Discounter-Eigenmarke Damenhygiene | Schachtel 9 × 5 × 8 | Rosa-Pink #E7457A, weißes Logo „Siempra“ in Schreibschrift, Frauen-Silhouette. Steht im rosa Display. |
| **SIEMPRA Slipeinlagen** ° | Discounter-Eigenmarke | Packung 10 × 7 × 15 | Hellblau-rosa Verlauf, weißes Logo. |
| **ISERI Wattepads**, 120 Stück ° | Discounter-Eigenmarke | Folienbeutel 8 × 8 × 14 | Weiß mit rosa Band und Watte-Kreisen. |
| **FLORALIS Taschentücher soft**, 30 × 10 | Discounter-Eigenmarke Taschentücher | Folien-Großpack 30 × 11 × 20 (*Schätzung*), darin 30 Päckchen 11 × 2,5 × 5 | Dunkelblau #1A3A7A, weiße Schreibschrift „Floralis“ in hellblauem Bogen, große gelbe Schrift „soft“ #FFD200, unten weiß „30 × 10 TASCHENTÜCHER“, rechts unten Ziffer „4“ (4-lagig). |

### 3.5 Baby
| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **TOUJOURA Windeln Maxi Gr. 4** | Discounter-Eigenmarke Windeln | Folienpack 25 × 12 × 38 (*Schätzung*) | Weiß und Rot #D52B1E diagonal geteilt, blaue Schreibschrift „toujoura“ #1F4F9E senkrecht, Baby-Foto ersetzt durch hellen Kreis mit rosa Wange. Große Ziffer der Größe auf rotem Feld. Sorte Gr. 3: grün statt rot, Gr. 5: blau. |
| **TOUJOURA Pants Gr. 5** ° | Discounter-Eigenmarke | Folienpack 22 × 12 × 30 | Gleiches Design, Lila-Band #7A3FA0. |

---

## 4. Regalbelegung

Gondel 08 W, Front bei x = 34,4. Module zählen von y = 12,6 an (Modul 1 = y 12,6–13,85). Produkte bis 2 cm hinter der Bodenkante, Reihen nach hinten auffüllen. Abstand zwischen Produkten 1 cm, zwischen Sorten 3 cm.

| Boden (z) | Mod. 1–2 | Mod. 3–4 | Mod. 5–6 | Mod. 7 | Mod. 8 | Mod. 9 | Mod. 10–11 |
|---|---|---|---|---|---|---|---|
| 1,50 | DENTALIX Kids | GARNISCH, SCHAUMIA | CIENNA Cremeseife Nachfüller | G. BELLONI Rasierer (Haken) | ISERI Wattepads | SIEMPRA Slipeinlagen | TOUJOURA Pants |
| 1,15 | DENTALIX Zahncreme (3 Sorten) | CIENNA Shampoo (4 Sorten) | CIENNA Duschgel in Trays | NIVELLA, CIENNA Deo | G. BELLONI Rasierschaum | SIEMPRA Tampons | TOUJOURA Gr. 3 |
| 0,80 | DENTALIX Zahncreme | CIENNA Shampoo | CIENNA Cremeseife | CIENNA Deo im Display | CIENNA Deo | SIEMPRA Tampons | TOUJOURA Gr. 4 |
| 0,45 | DENTALIX Mundspülung (2 Sorten) | CIENNA Shampoo in Trays | CIENNA Duschgel in Trays | Umkarton | Umkarton | FLORALIS Taschentücher | TOUJOURA Gr. 4 |
| 0,12 | Umkartons DENTALIX | Umkartons CIENNA | Umkartons CIENNA | Umkarton | Umkarton | FLORALIS Taschentücher 2-fach | TOUJOURA Gr. 5 |

Füllgrad: 90 % voll, 10 % zufällig leer. Zufalls-Drehung ±2° um Z.

---

## 5. Material-Kurzliste

| Material | Farbe | Hinweis |
|---|---|---|
| `MAT_Drug_EigenBlue` | #1A3A7A | Eigenmarken-Feld „Cienna“, Trays |
| `MAT_Bottle_White` | #F5F5F5 | Rough 0.35 |
| `MAT_Bottle_Translucent_*` | je Sorte | Transmission 0.6, Rough 0.2 |
| `MAT_Tube` | #FFFFFF | Rough 0.3, Kappe Rough 0.5 |
| `MAT_Foil_Pack` | je Produkt | Rough 0.25, Specular 0.6 (Windeln, Taschentücher, Watte) |

---

## 6. Abnahme
- [ ] Skript läuft fehlerfrei, alle Produkte sind Linked Duplicates ihrer Vorlage.
- [ ] Kein echter Markenname, kein echtes Logo, keine Fotos. Nur die Namen aus dieser Datei.
- [ ] Weiße Böden mit LED-Linien, Eigenmarken-Trays dunkelblau.
- [ ] Reihenfolge Mundpflege vorn → Windeln hinten stimmt, Windeln unten und groß.
- [ ] Polygonzahl der Abteilung unter 200.000.
