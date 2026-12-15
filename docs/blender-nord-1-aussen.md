# AUFTRAG AN DICH (Terminal-Agent)

Baue in Blender die **Außenhülle** des zweiten Discounters „PREISNORD“ (Vorbild: neuer Aldi-Nord-Markt, Render von Fabian). Diese Datei ist **Teil 1 von 3** (1 Außen, 2 Einrichtung, 3 Produkte). Sie ist unabhängig von SPARFIX: eigenes Skript, eigene Datei.
1. Schreibe `build_preisnord.py` (bpy) mit der Funktion `build_exterior()`. Das Skript legt eine leere Szene an und baut alles aus dieser Datei. Teil 2 und 3 hängen später `build_fixtures()` und `build_products()` an dasselbe Skript an.
2. Ausführen mit `blender --background --python build_preisnord.py`, `preisnord.blend` speichern, 3 Kontrollbilder nach `renders/`: `nord_aussen_front.png` (Kamera (−12, −32, 1.7), Blick auf die Gebäudeecke links vorn wie im Render), `nord_aussen_eingang.png` (Kamera (8, −9, 1.7), Blick nach +Y unter das Vordach), `nord_top.png` (orthografisch von oben).
3. Abnahme in Abschnitt 9 prüfen.
Ist Blender nicht installiert oder nicht im PATH, sag das und frag nach dem Pfad.

**Regeln:**
- Kein echter Markenname, kein echtes Logo. Alle Schilder zeigen den fiktiven Namen „PREISNORD“ mit dem Logo aus Abschnitt 5. Das Logo erinnert nur über Form und Farben (weißes Quadrat, roter Rand, blaues Zeichen) an das Vorbild.
- 1 Einheit = 1 m, Z oben. Ursprung = vordere linke Außenecke des Gebäudes. Die Front mit dem Eingang liegt bei y = 0 und zeigt nach −Y. Wandstärke 0,3.
- `loc` = Mittelpunkt (x, y, z), `dim` = Größe (x, y, z), in m.
- Low-Poly: Boxen und Zylinder (12 Segmente). Gleiche Teile als Linked Duplicates. Nur Principled BSDF. Meshes über `bpy.data`, nicht über viele `bpy.ops`.
- Fassadenrippen **nicht** als Einzelobjekte bauen, sondern als Textur (Normal- oder Bump-Map aus einem im Skript gemalten Streifenbild). Parkplatzlinien als Textur auf der Pflasterfläche oder als ein einziges zusammengefügtes Mesh.
- Collections: `N_ARCH`, `N_FACADE`, `N_ENTRANCE`, `N_SIGNS`, `N_EXTERIOR`, `N_CARS`, `N_LIGHTS`.

**Hinweis:** Gebäudemaße, Fensterteilung, Farben und Parkplatz sind **Annahmen** nach dem Render von Fabian (eine Illustration, kein vermessenes Foto) und passen zur Anordnung in Teil 2. Gesichert ist nur: neue Märkte dieser Kette werden überwiegend aus Holz gebaut, haben Photovoltaik auf dem Dach, LED-Licht, ein Vordach und z. B. 78 Parkplätze (ein Markt in Mecklenburg). Annahmen darfst du anpassen.

---

## 1. Eckdaten
- Gebäude **44,0 × 30,6 m** (x × y), Flachdach mit umlaufender Attika, Oberkante Attika **z 6,0**.
- Verkaufsraum innen **x 0,3–27,7, y 0,3–30,3** (27,4 × 30,0 m, ca. 820 m²). Raumhöhe innen 4,5 (Decke kommt in Teil 2).
- Lager, Backraum und Personalräume rechts daneben: innen x 28,0–43,7, y 0,3–30,3. Trennwand Verkauf/Lager x 27,7–28,0.
- **Front (y = 0):** links Wandscheibe, dann Glasfront unter dem Vordach mit Eingang, eine Stütze, dann Glasfront ohne Vordach, rechts geschlossene Lager-Fassade mit Fensterband.

## 2. Ansicht von vorn (Blick nach +Y)
```
 z=8,2           ┌──┐                     ┌──┐
                 │P │                     │P │   (2 Logo-Schilder auf der Attika)
 z=6,0 ┌─────────┴──┴─────────────────────┴──┴─────────────────────────────┐
       │ dunkle Rippenfassade (Attika-Band z 3,6–6,0)                       │
 z=3,6 │▓│░░░░░░░░ Vordach-Unterseite ░░░░│                                 │
       │▓│ Glas │ Glas │ TÜR │ Glas │ Glas ┃ Glas │ Glas │ Glas │▓▓ □□□□ □□□□ ▓│
 z=0   └─┴──────────────────────────────────┴─────────────────────┴─────────────┘
       x=0 1,5                      Stütze x 16    x 28 (Ende Verkauf)       x=44
       └── Vordach x 0–16, 3 m tief ─┘
```

## 3. Hülle
| Name | loc | dim | Material |
|---|---|---|---|
| N_Slab | (22.0, 15.3, −0.1) | (44.0, 30.6, 0.2) | Concrete |
| N_Floor_Sales | (14.0, 15.3, 0.005) | (27.4, 30.0, 0.01) | Floor_Sales (kommt in Teil 2, hier nur Fläche) |
| N_Floor_Back | (35.85, 15.3, 0.005) | (15.7, 30.0, 0.01) | Concrete |
| N_Wall_Left | (0.15, 15.3, 3.0) | (0.3, 30.6, 6.0) | Facade_Rib |
| N_Wall_Right | (43.85, 15.3, 3.0) | (0.3, 30.6, 6.0) | Facade_Rib |
| N_Wall_Back | (22.0, 30.45, 3.0) | (44.0, 0.3, 6.0) | Facade_Rib |
| N_Wall_Front_Store | (36.0, 0.15, 3.0) | (16.0, 0.3, 6.0) | Facade_Rib (Lagerteil der Front, x 28–44) |
| N_Wall_Front_Pier | (0.75, 0.15, 1.8) | (1.5, 0.3, 3.6) | Facade_Rib (Wandscheibe links unter dem Vordach) |
| N_Fascia_Front | (14.0, 0.15, 4.8) | (28.0, 0.3, 2.4) | Facade_Rib (Attika-Band über der Glasfront, z 3,6–6,0) |
| N_Wall_Inner | (27.85, 15.3, 2.25) | (0.3, 30.0, 4.5) | Plaster (Trennwand Verkauf/Lager) |
| N_Roof | (22.0, 15.3, 5.5) | (43.4, 30.0, 0.3) | Roof_Dark (Flachdach, Oberkante 5,65; Attika ragt 0,35 darüber) |
| N_Attika_Cap | umlaufend auf allen Außenwänden, Oberkante z 6,0 | Breite 0,35, Höhe 0,06 | Frame_Dark (Abdeckblech) |
| N_PV_## | Reihen auf dem Dach, x 2–42, y 3–28, 10° nach Süden geneigt, Reihenabstand 1,6 | Modul (1.7, 1.0, 0.04) | PV |
| N_Rooftop_Unit | (36.0, 25.0, 6.4) | (3.0, 2.0, 1.5) | Alu (Kälte-/Lüftungsanlage auf dem Lagerdach) |
| N_Back_Door | Rückseite Lager, (38.0, 30.6, 1.1) | (1.2, 0.05, 2.2) | Frame_Dark |
| N_Loading_Gate | Rückseite Lager, (32.0, 30.6, 1.75) | (3.0, 0.05, 3.5) | Alu (Rolltor Anlieferung) |

## 4. Fassade und Glas

### 4.1 Rippenfassade
- Alle geschlossenen Außenflächen in **dunklem Anthrazit mit waagerechten Rippen** (wie Trapez- oder Wellblech quer): Rippenabstand 0,20, Rippe 0,04 hoch. Als Material `MAT_Facade_Rib`: Grundfarbe #3A3E44, Metallic 0.6, Rough 0.45, Normal-Map aus Streifenbild (512 × 512 px, 10 helle Streifen 20 % breit) mit UV so skaliert, dass 1 Wiederholung = 0,20 m Höhe.
- Leichter Farbwechsel nur durch Licht. Keine Fugen, keine sichtbaren Schrauben.

### 4.2 Glasfront Verkaufsraum
| Name | loc | dim | Material |
|---|---|---|---|
| N_Glass_Front | (14.75, 0.15, 1.8) | (26.5, 0.04, 3.6) | Glass (x 1,5–28,0, z 0–3,6) |
| N_Mullion_## | senkrecht alle 1,25 m ab x 1,5 bis 28,0 | (0.06, 0.15, 3.6) | Frame_Dark |
| N_Transom_Bottom | (14.75, 0.15, 0.05) | (26.5, 0.15, 0.1) | Frame_Dark (Sockelprofil) |
| N_Transom_Top | (14.75, 0.15, 3.55) | (26.5, 0.15, 0.1) | Frame_Dark |
| N_Poster_01..03 | innen hinter dem Glas, y 0,35, z 1,6, bei x 9 / 13 / 24 | (2.0, 0.02, 1.4) | Poster (fiktive Angebotsplakate, rot-weiß „WOCHEN-ANGEBOT“) |
- Hinter dem Glas sieht man von außen die Ware (Obst, Kassen). Glas daher in Eevee mit „Alpha Blend“, nicht spiegelnd übertreiben (Rough 0.05, IOR 1.45).

### 4.3 Vordach und Stütze
| Name | loc | dim | Material |
|---|---|---|---|
| N_Canopy | (8.0, −1.5, 4.8) | (16.0, 3.0, 2.4) | Facade_Rib (ein Stück mit dem Attika-Band, kragt 3 m vor, Unterkante z 3,6) |
| N_Canopy_Soffit | (8.0, −1.5, 3.59) | (15.7, 2.95, 0.02) | Soffit_White (helle Unterseite) |
| N_Canopy_Side_Left | (0.15, −1.5, 3.0) | (0.3, 3.0, 6.0) | Facade_Rib (Wandscheibe links bis zum Boden, schließt das Vordach seitlich) |
| N_Column | (15.8, −2.8, 1.8) | Zylinder Ø 0.30, Höhe 3.6 | Column_White (hellgrau #D9DADC) |
| N_Downlight_## | in der Vordach-Unterseite, 2 Reihen bei y −0,8 und −2,2, x 2,5–14,5 alle 3 m | Scheibe Ø 0.2 | Sign_Emissive (warmweiß) |
| N_Paving_Canopy | (8.0, −1.5, 0.01) | (16.0, 3.0, 0.02) | Paving_Light (helleres Pflaster unter dem Vordach) |

### 4.4 Lager-Fassade (x 28–44)
- Geschlossen, Rippenfassade.
- **Fensterband** `N_Window_Band_01..08`: 8 Fenster 1,0 × 0,6, z 2,9–3,5, in 2 Gruppen à 4 (x 30,0–34,3 und 35,5–39,8, Abstand 0,1), Rahmen Frame_Dark, Glas dunkel getönt (`MAT_Glass_Tinted`).
- Notausgangstür `N_Emergency_Door` (42,0, 0.0, 1.1), (1.1, 0.05, 2.2), Frame_Dark, darüber grünes Fluchtweg-Schild 0,4 × 0,2 (Emission).

## 5. Eingang
| Name | loc | dim | Material |
|---|---|---|---|
| N_Door_L / _R (Schiebetür, eine Tür für rein und raus) | (2.8 / 3.8, 0.15, 1.15) | je (1.0, 0.04, 2.3) | Glass, Rahmen Frame_Dark |
| N_Door_Sensor | (3.3, 0.1, 2.5) | (0.4, 0.1, 0.1) | Frame_Dark |
| N_Door_Sticker | auf beiden Türflügeln z 1,0 und 1,5 | Streifen (0.9, 0.005, 0.05) | Sign_White (Sicherheitsstreifen) |
| N_Mat_Outside | (3.3, −1.0, 0.012) | (2.4, 1.6, 0.01) | Mat_Dark |
| N_Opening_Hours | Glas neben der Tür, (5.0, 0.12, 1.5) | (0.5, 0.01, 0.7) | Sign_White mit schwarzer Schrift „Mo–Sa 7–20 Uhr“ |
- Innen hinter der Tür liegt der Windfang mit Pfandautomaten (baut Teil 2).

## 6. Schilder und Logo

### 6.1 Logo „PREISNORD“ (fiktiv)
- Quadratisches Schild, Grund **weiß** #FFFFFF.
- **Roter Rand** #D3121C, 8 % der Kantenlänge breit, darin ein dünner **blauer Innenrand** #00407F (2 %).
- Mitte: ein großes stilisiertes **„P“ aus drei parallelen blauen Bändern** (#00407F, #3D7CC9, #00407F), Bänder je 6 % breit, Bogen oben rechts eckig gebrochen. **Kein „A“, kein Dreieck.**
- Darunter in Blau #00407F Großbuchstaben „PREISNORD“, fett, Höhe 12 % der Kantenlänge.
- Als Bild im Skript malen (1024 × 1024 px), `MAT_Logo` mit Emission Stärke 1,5 (leuchtet abends leicht).

### 6.2 Schilder
| Name | loc | dim | Material |
|---|---|---|---|
| N_Sign_Box_01 | (13.8, 0.0, 7.1) | (2.2, 0.35, 2.2) | Leuchtkasten: Front und Rückseite `MAT_Logo`, Seiten Frame_Dark. Unterkante z 6,0 (sitzt auf der Attika über dem Vordach) |
| N_Sign_Box_02 | (22.0, 0.15, 7.1) | (2.2, 0.35, 2.2) | wie 01 (über der Glasfront rechts von der Stütze) |
| N_Pylon | (−3.0, −40.0, 3.5) | Stele (1.4, 0.5, 7.0) dunkel Frame_Dark, oben Leuchtkasten 1,4 × 1,4 mit `MAT_Logo` | an der Einfahrt |
| N_Sign_Parking | an der Einfahrt, (−1.0, −40.0, 1.2) | (0.8, 0.05, 0.6) auf Pfosten | Sign_White „Kundenparkplatz“ |

## 7. Außenanlage

### 7.1 Parkplatz
- **Fläche:** Pflaster `MAT_Paving` (Betonsteinpflaster grau #8F9194, Rough 0.8, Fugenraster 0,2 × 0,1 als Bump). Fahrgassen mit dunklerem Pflaster `MAT_Paving_Dark` #5E6064. Gehweg vor der Front 3 m breit, helles Pflaster `MAT_Paving_Light` #B9BABC.
- Fläche `N_Parking` (22.0, −22.0, 0.0), (64.0, 38.0, 0.02), also x −10–54, y −41 bis −3.
- **Stellplätze 2,5 × 5,0**, Linien weiß 0,12 breit. 3 Doppelreihen quer zur Front (Stellplätze in y-Richtung), Fahrgassen 6,5 m:
  - Reihe 1 an der Front: y −8,0 bis −3,0, x −8 bis 54 → 24 Plätze; vor Tür und Wagenbox (x 1–11) keine Plätze, dafür Gehweg, also **20 Plätze**
  - Fahrgasse y −14,5 bis −8,0
  - Doppelreihe 2: y −24,5 bis −14,5 → 2 × 24 Plätze
  - Fahrgasse y −31,0 bis −24,5
  - Reihe 3: y −36,0 bis −31,0 → 24 Plätze
  - Fahrgasse zur Einfahrt y −41,0 bis −36,0
  - zusammen ca. **92 Plätze**, davon 4 Behinderten-Plätze (3,5 breit, blaues Bodensymbol) und 2 Eltern-Kind-Plätze (pink-blaues Symbol) direkt neben dem Gehweg bei x 7–20.
- **Einfahrt** bei x −8 bis −2, y −41.
- Grünstreifen `N_Green_##` zwischen den Reihen, 1,5 breit, Rasen #5E7F3A, Bodendecker-Büsche als niedrige Hügel (Displace auf der Vorlage anwenden).

### 7.2 Sonstiges
| Name | loc | dim / Anzahl | Material |
|---|---|---|---|
| N_Cart_Box | (8.0, −4.5, 1.2) | Wagenbox: Dach (6.0, 2.4, 0.1) auf 4 Stützen 2,4 hoch, Seiten aus Glas 1,2 hoch | Frame_Dark, Dach Glass |
| N_Cart_Row_01..20 | in der Wagenbox, 2 Reihen ab (5.5, −4.0) und (5.5, −5.0) nach +X, Abstand 0,187 | 20 Linked Duplicates des Einkaufswagens aus Teil 2 (bis dahin Platzhalter-Box 1,0 × 0,6 × 1,0) | — |
| N_Bike_Rack | (21.0, −2.0, 0) | 8 Bügel Ø 0,05, 0,8 hoch | Frame_Dark |
| N_Dog_Park | unter dem Vordach (1.0, −1.0, 0.5) und (1.0, −2.0, 0.5) | 2 Haken an der Wandscheibe | Frame_Dark |
| N_EV_Charger | (50.0, −5.0, 0) | 1 Säule (0.6, 0.35, 1.9), 2 Ladepunkte | Alu, Display Screen |
| N_Lamp_## | Raster 15 × 12 m über dem Parkplatz | Mast Ø 0.12 × 6, Kopf (0.6, 0.25, 0.15) | Frame_Dark, Spot unten |
| N_Tree_## | 8 Bäume in den Grünstreifen | Stamm Ø 0,25 × 3, Krone als 3 Ikosaeder (Ø 2,5–3,5), **kahl** oder mit wenig Laub (es ist der 29.12.) | Bark, Leaves_Brown |
| N_Bin_Out | (6.0, −0.8, 0) | Mülleimer Ø 0,4 × 0,9 | Frame_Dark |
| N_Bollard_## | 6 Poller vor der Glasfront, y −2,9, x 5–15 alle 2 m | Zylinder Ø 0,2 × 0,9 | Column_White |
| N_Car_## | 30 Autos auf zufälligen Plätzen | Box (4.4, 1.8, 1.0) + Kabine (2.2, 1.6, 0.5), 4 Räder | zufällig: Grau, Schwarz, Weiß, Silber, Dunkelblau |

## 8. Materialien (Principled BSDF, Name immer mit Präfix `MAT_`)
| Material | Farbe | Werte |
|---|---|---|
| Facade_Rib | #3A3E44 | Metallic 0.6, Rough 0.45, Rippen-Normal-Map (Abschnitt 4.1) |
| Frame_Dark | #2B2E33 | Metallic 0.8, Rough 0.4 |
| Glass | #FFFFFF | Transmission 1.0, Rough 0.05 |
| Glass_Tinted | #2A3038 | Transmission 0.6, Rough 0.05 |
| Soffit_White | #EDEDED | Rough 0.8 |
| Column_White | #D9DADC | Rough 0.5 |
| Plaster | #F2F2F0 | Rough 0.9 |
| Concrete | #9A9A9A | Rough 0.9 |
| Roof_Dark | #4A4D52 | Rough 0.9 |
| Alu | #B9BEC3 | Metallic 0.7, Rough 0.35 |
| PV | #1B2333 | Rough 0.2 |
| Paving / Paving_Dark / Paving_Light | #8F9194 / #5E6064 / #B9BABC | Rough 0.8, Fugen-Bump |
| Line_White | #E6E6E6 | Rough 0.6 |
| Grass | #5E7F3A | Rough 0.9 |
| Bark / Leaves_Brown | #4A3A2C / #8A5A2B | Rough 0.9 |
| Logo | Bild aus 6.1 | Emission 1,5 |
| Sign_White / Sign_Emissive | #FFFFFF | Emission 0 / 5 |
| Mat_Dark | #2A2A2A | Rough 0.95 |
| Poster | bunt, rot-weiß | Rough 0.5 |
| Screen | #101010 | Emission #9FC4FF 0.5 |

## 9. Licht, Welt, Kameras
- Szene spielt am **29.12. um 6:00 Uhr**, also dunkel: World #05070D, Stärke 0,3.
- Laternen: je ein Spot 3000 K, ca. 800 W, 100°, nach unten. Downlights im Vordach 4000 K, je 80 W.
- Die zwei Logo-Kästen und die Stele leuchten (Emission). Hinter der Glasfront ein Area-Light 26 × 3 m (4000 K, 1.500 W) als Platzhalter für die Innenbeleuchtung aus Teil 2.
- Kameras: `CAM_N_Front` (−12, −32, 1.7) mit Blick auf (14, 0, 3); `CAM_N_Entrance` (8, −9, 1.7) Blick nach +Y; `CAM_N_Top` orthografisch über (22, −5).

## 10. Leistung
- Fassadenrippen, Pflasterfugen und Parkplatzlinien nur als Texturen.
- Autos, Wagen, Laternen, Bäume, PV-Module: je eine Vorlage, Rest Linked Duplicates.
- Budget Außenbereich unter 300.000 Dreiecke. Am Ende Dreiecke zählen und ausgeben.

## 11. Abnahme
- [ ] Skript läuft fehlerfrei, `preisnord.blend` und 3 Kontrollbilder liegen vor.
- [ ] Gebäude 44,0 × 30,6 m, Flachdach mit Attika auf 6,0 m, dunkle Fassade mit waagerechten Rippen.
- [ ] Glasfront x 1,5–28,0 mit dunklen Profilen, Vordach x 0–16 (3 m tief) mit einer Stütze rechts und Wandscheibe links, Eingang unter dem Vordach.
- [ ] Lagerteil rechts geschlossen mit Fensterband aus 2 × 4 Fenstern.
- [ ] Zwei quadratische Logo-Kästen auf der Attika, Stele an der Einfahrt. Nirgends ein echter Markenname oder ein „A“-Logo, nur „PREISNORD“.
- [ ] Pflaster-Parkplatz mit ca. 92 Plätzen, Wagenbox, Fahrradbügel, Laternen, Bäume.
