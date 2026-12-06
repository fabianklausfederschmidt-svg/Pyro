# AUFTRAG AN DICH (Terminal-Agent)

Baue mit diesem Text eine Discounter-Filiale (Vorbild: typischer deutscher Lidl) in Blender nach:
1. Schreibe ein Python-Skript `build_sparfix.py` (bpy) im aktuellen Ordner, das eine leere Szene anlegt und alles unten Beschriebene aufbaut.
2. Führe es aus: `blender --background --python build_sparfix.py`
3. Speichere `sparfix.blend`, exportiere `sparfix.glb` und rendere 4 Vorschaubilder (Kameras siehe Abschnitt 9) in den Ordner `renders/`.
4. Prüfe am Ende die Abnahmeliste (Abschnitt 11) und behebe Fehler selbst.
Ist Blender nicht installiert oder nicht im PATH, sag das und frag nach dem Pfad.

**Regeln:**
- Keine echte Marke: kein Lidl-Name, kein Lidl-Logo, kein Logo-Farbkreis. Alle Schilder zeigen den fiktiven Namen „SPARFIX“.
- 1 Einheit = 1 m, Z oben. Ursprung = vordere linke Außenecke des Gebäudes. Die Front mit dem Eingang liegt bei y = 0 und zeigt nach −Y.
- Low-Poly: Boxen und Zylinder (12 Segmente). Drahtgitter als Flächen mit Gitter-Alpha-Textur, nicht als Einzelstäbe. Regeln für flüssige Ansicht: Abschnitt 10a.
- Gleiche Objekte als Linked Duplicates. Nur Principled-BSDF-Materialien. Meshes lieber über `bpy.data` als über viele `bpy.ops`.
- Collections: ARCH, FACADE, ENTRANCE, FIREWORKS, PRODUCE, AISLES, COOLING, CHECKOUT, BACKROOM, CARTS, EXTERIOR, LIGHTS.
- `loc` = Mittelpunkt (x, y, z), `dim` = Größe (x, y, z), in m. Bei Möbeln steht z = 0 für „auf dem Boden“.

**Hinweis:** Fast alle Maße und Positionen sind Annahmen. Du darfst sie anpassen, wenn etwas nicht passt.

---

## 1. Eckdaten
- Gebäude 63 m (X) × 31 m (Y). Pultdach, Traufe vorne 6,0 m und hinten 5,0 m.
- Eingangsportal 7,0 m hoch, 8 m breit, 3 m vorgezogen.
- Verkaufsraum x 0,3–45, y 0,3–30,7, das sind ca. 1.360 m² (echte Filialen: 1.160–1.400 m²). Raumhöhe 4,5 m.
- Lager und Nebenräume x 45–62,7. Wandstärke 0,3 m.

## 2. Grundriss
Verbindliche Lage aller Möbel: `docs/regalplan.md` (Version 2). Kurzfassung:
```
 y=30,7 ┌─────────────────────────────────────────────────┬─────────────┐
        │ KÜHLWAND x 1–43,5 (Front y 29,6)                 │             │
        │ Back ←──── hinterer Quergang y 26,95–29,6 ──→ Tür│             │
        │ (Ro) ║01║02║03║04║05║06║07║08║  Pal.   ┃W┃ ┃O┃  │  LAGER      │
        │ OBST ║  ║  ║  ║  ║  ║  ║  ║  ║  Wühl.  ┃ ┃ ┃ ┃  │  x 45–62,7  │
        │      ║  ║  ║  ║  ║  ║  ║  ║  ║         TK-Gasse │             │
        │  ↑   ←──── vorderer Quergang y 9–12 ─────→   ↓   │             │
        │  │ Gang │ FEUERWERK x 9,5–21,5 │AKTION│ K1 K2 K3 K4 SB         │
 y=0    └──┴─Windf.─┴──────────── Glasfront ───────┴Ausg.┴──┴─────────────┘
         x=2      x=8                             x=37,4–38,6          x=63
```
Rundlauf: Eingang → freier Eingangsgang (x 2–8,5), rechts davon Feuerwerk → Obst/Gemüse mit Backstation links → Gänge zwischen den Längsregalen → Kühlwand hinten → Tiefkühl-Gasse nach Süden → Warteraum → Kassen → Ausgang.

## 3. Hülle und Fassade
| Name | loc | dim | Material |
|---|---|---|---|
| ARCH_Slab | (31.5, 15.5, -0.1) | (63, 31, 0.2) | Concrete |
| ARCH_Floor_Sales | (22.65, 15.5, 0.005) | (44.7, 30.4, 0.01) | Floor_Tile |
| ARCH_Floor_Back | (53.85, 15.5, 0.005) | (17.7, 30.4, 0.01) | Concrete |
| ARCH_Wall_Back | (31.5, 30.85, 2.5) | (63, 0.3, 5.0) | Plaster |
| ARCH_Wall_Left | x 0.15, y 12–31, Höhe 5.5 (y 0–12 ist Glas) | Dicke 0.3 | Plaster |
| ARCH_Wall_Right | (62.85, 15.5, 2.75) | (0.3, 31, 5.5) | Alu_Panel |
| ARCH_Wall_Inner | (45.15, 15.5, 2.25) | (0.3, 30.4, 4.5) | Wall_Inner |
| ARCH_Roof | Mesh mit 8 Ecken: x -0.5…63.5; vorne y -0.5 bei z 6.0, hinten y 31.5 bei z 5.0 | Dicke 0.4 | Roof_Edge |
| ARCH_Ceiling | (22.65, 15.5, 4.5) | (44.7, 30.4, 0.05) | Ceiling |
| FAC_Glass_Front | (20, 0.15, 2.0) | (40, 0.04, 4.0) | Glass (große Glasfront) |
| FAC_Glass_Side | (0.15, 6, 2.0) | (0.04, 12, 4.0) | Glass |
| FAC_Mullion_## | senkrecht alle 1,5 m an beiden Glasflächen | (0.08, 0.15, 4.0) | Frame_DarkGrey (dunkle Profile) |
| FAC_Transom_## | waagerecht auf z 2.6 und 4.0 | Länge der Glasfläche × 0.15 × 0.08 | Frame_DarkGrey |
| FAC_Panel_Upper | (20, 0.1, 5.0) | (40, 0.2, 2.0) | Alu_Panel (Alu-Verkleidung) |
| FAC_Panel_Right | (51.5, 0.1, 3.0) | (23, 0.2, 6.0) | Alu_Panel |
| FAC_Poster_01..04 | innen hinter dem Glas, z 1.6 | (2.5, 0.02, 1.4) | Poster (bunt, fiktiv; Plakate hinter Glas) |
| FAC_Portal | Mitte (5, -1.5): 2 Stützen (0.6, 3, 7) bei x 1.3 und 8.7, Kopfteil (8, 3, 1.2) bei z 5.8–7.0 | — | Alu_Panel |
| FAC_Sign_Cube | (1.0, -0.6, 5.2) | (1.4, 1.4, 1.4) | Sign_Emissive + Text „SPARFIX“ (Leuchtwürfel an der Ecke) |
| FAC_Skylight_01..06 | im Dach über dem Verkaufsraum | (3, 1.5, 0.3) | Glass (Oberlichter) |
| FAC_PV_## | Reihen auf dem Dach, x 5–60, 10° geneigt | Modul (1.7, 1.0, 0.04) | PV |

## 4. Eingang
| Name | loc | dim | Material |
|---|---|---|---|
| ENT_Door_L / _R | (4.4 / 5.6, 0.1, 1.2) | (1.2, 0.04, 2.4) | Glass |
| ENT_Vestibule_L / _R | (2 / 8, 2, 1.25) | (0.03, 3.4, 2.5) | Glass, Kanten Frame_DarkGrey |
| ENT_Inner_Door_L / _R | (4.4 / 5.6, 3.7, 1.2) | (1.2, 0.04, 2.4) | Glass |
| ENT_Handrail | an der rechten Windfangwand, z 1.0 | Rohr Ø 0.04, 3 m, 3 Pfosten | Frame_DarkGrey |
| ENT_Mat | (5, 2, 0.012) | (6, 3.4, 0.01) | Mat_Dark |
| ENT_Exit_Door_L / _R | (37.4 / 38.6, 0.1, 1.2) | (1.2, 0.04, 2.4) | Glass |

## 5. Feuerwerk-Bereich (drinnen, gleich rechts vom Eingangsgang, x 9,5–21,5, y 0,6–9,0)
Feuerwerk steht drinnen in Regalen, auf Truhen und in Aufstellern. Der Eingangsgang x 2–8,5 bleibt frei, die Gänge des Bereichs öffnen sich zum Eingang (Westen) und zum Aktionsfeld (Osten).

**Regalmodul FW_Shelf (2,0 × 0,9 × 1,6 m):**
- 2 Seitenwangen (0.04, 0.9, 1.6) und Sockel (2.0, 0.9, 0.12) in Shelf_DarkMetal. Rückwand (2.0, 0.02, 1.5) in Shelf_WoodBack.
- 3 Böden auf z 0.12 / 0.62 / 1.12, je (2.0, 0.85, 0.03).
- Je Boden 3 schräge Drahtkörbe (0.64 × 0.8, vorne 0.10 und hinten 0.22 hoch) mit 2 Trennstäben. Korbwände als Flächen mit Gitter-Alpha-Textur, nicht als Einzelstäbe (siehe Abschnitt 10a). Je Korb ein Preisschild (0.10, 0.005, 0.06) an der Kante, Material PriceTag.

| Name | loc | Aufbau | Material |
|---|---|---|---|
| FW_Shelf_Row_A | (15.5, 8.55, 0), Rot. Z 180° (Front nach −Y) | 6 Module einseitig, 12 m, x 9.5–21.5, y 8.1–9.0 | s. o. |
| FW_Shelf_Row_B | (15.5, 4.8, 0) | 4 Module doppelseitig, 8 m × 1,8 m, x 11.5–19.5, y 3.9–5.7 | s. o. |
| FW_Extinguisher_01/02 | (9.45, 8.55, 0.9) und (21.55, 8.55, 0.9) | Zylinder Ø 0.15 × 0.55 an den Stirnseiten von Reihe A | Extinguisher_Red |
| FW_PromoChest_01..03 | x 12.8 / 15.5 / 18.2, y 1.05, z 0.425 (an der Glasfront) | (2.2, 0.9, 0.85), oben 0.15 tiefe Mulde | Promo_Yellow, Front mit blauen Kreisen Promo_Blue |
| FW_Display_01..04 | (11.0, 4.4) (11.0, 5.2) (20.0, 4.4) (20.0, 5.2), z 0.8, an den Enden von Reihe B | (0.6, 0.4, 1.6) Karton-Aufsteller | 2× Display_Purple, 2× Promo_Yellow |
| FW_Sign_Hanging | (15.5, 6.9, 3.4) | (3, 0.02, 0.6) an 2 Seilen, Text „SILVESTER“ | Brand_Orange |

**Kartons (Linked Duplicates, zufällig ±5° gedreht):**
- FW_Box_S (0.25, 0.25, 0.2), FW_Black mit Kante FW_Pink: 2–4 je Korb.
- FW_Box_M (0.35, 0.35, 0.25), FW_Blue oder FW_Red: 1–2 je Korb.
- FW_Box_L (0.6, 0.4, 0.35), FW_Gold oder FW_Black: 3–5 je Truhe.
- FW_Rocketset (0.9, 0.25, 0.12), FW_Red: einige auf den Truhen.
- FW_Fountain, Zylinder Ø 0.15 × 0.35, FW_Black mit Deckel FW_Gold: Gruppen à 4.

## 6. Restlicher Verkaufsraum
| Name | Anordnung | dim | Material |
|---|---|---|---|
| PRD_Produce_Shelf_01..05 | linke Wand, x 0.3–1.6, y 12–24 | je (1.3, 2.4, 1.4), schräge Auslage | Wood_Light (Holzoptik in der Obstabteilung) |
| PRD_Produce_Table_01..03 | frei stehend, x 4.6–6.2, Mitte y 14 / 18 / 22 | je (1.6, 2.4, 0.9) | Wood_Light |
| PRD_Bake_Rondell | (4.5, 25.5, 0) | Zylinder Ø 2.4 × 1.9 mit Fächern | Wood_Light + Glass (Brötchen-Rondell neben Obst) |
| AIS_Gondola_01..08 | entlang Y, Mittellinie x = 9.7 + n·3.6 (9.7 … 34.9), y 12.6–26.35 | je (1.0, 13.75, 1.8), 11 Module à 1,25 (wie Einrichtungsdatei) | Shelf_DarkMetal + Shelf_WoodBack (Längsregale) |
| AIS_Endcap_## | an jedem Gondel-Ende: vorn y 12.0–12.6, hinten y 26.35–26.95 | (1.0, 0.6, 1.6) | Banderolen Promo_Red / Promo_Yellow (Aktionsware an Kopfgondeln) |
| AIS_PriceRail_## | an allen Regalböden | Leiste 0.04 hoch | ESL (elektronische Preisschilder) |
| PROD_Box_## | auf allen Böden | 0.2–0.5 m | Cardboard + 5 Akzentfarben |
| COOL_Wall_01..17 | Rückwand, y 29.6–30.6, x 1.0–43.5 (Module 11–13 = Fleisch-Kühlmöbel) | Module (2.5, 1.0, 2.1) mit Glastüren | Cooler_White + Glass |
| COOL_Freezer_W / _O | Reihe West x 39.8–40.75, Reihe Ost x 43.75–44.7, y 11.8–26.2, Türen zueinander, Gasse 3.0 m | je 18 Module (0.95, 0.8, 2.1) | Cooler_White + Glass |
| CHK_Counter_K1..K4 | x 29 / 32 / 35 / 38, y 2.5–7.0 (Mitte y 4.75) | je (1.0, 4.5, 0.9), Band (0.5, 2.4, 0.02) am Nordende | Counter, Belt_Dark |
| CHK_SelfCheckout_01..04 | x 41.5 / 43.0, y 3.5 / 5.5 | je (0.6, 0.6, 1.0) mit Bildschirm |
| CHK_Rack_01..04 | Kassenregale je an der Ostseite des Kassengangs, y 5.6–6.85 | je (0.4, 1.25, 1.6) |
| PROMO_Block_01/02 | Aktionsfeld, Mitte (25.25, 4.3) und (25.25, 7.3) | je (2.4, 1.6, 1.4) |
| PROMO_Table_01..03 | (25.25, 1.6) lange Seite x; (39.3, 20.5) und (39.3, 23.5) lange Seite y | je (2.0, 1.0, 0.8) |
| DRK_Pallet_01..06 | x 38.6–39.8, y 12.6–17.5, an der Rückseite der TK-Reihe West | je (1.2, 0.8, 0.144) | Counter, Screen (Selfscanning) |
| BCK_Door | (45.15, 27.9, 1.1) | Schwingtür (1.8, 0.05, 2.2) | Frame_DarkGrey |
| BCK_Rack_01..06 | im Lager | (6, 1.1, 3.5) | Shelf_DarkMetal |

Gänge 2,6 m zwischen den Längsregalen, vorderer Quergang 3,0 m, hinterer Quergang 2,65 m, Tiefkühl-Gasse 3,0 m. Echte Filialen haben „breitere Gänge“.

## 7. Außen und Einkaufswagen
| Name | loc | dim / Anzahl | Material |
|---|---|---|---|
| EXT_Parking | (31.5, -22, 0) | (90, 40, 0.02) | Asphalt |
| EXT_ParkSpaces | 4 Reihen à 30 Plätze 2,5 × 5 m, Fahrgassen 6,5 m | 120 Plätze (Wangen hat 127) | Linien Line_White |
| EXT_EV_Charger | (60, -6, 0) | Säule (0.5, 0.3, 1.8) | Counter (E-Ladesäule) |
| EXT_BikeRack | (12, -2, 0) | 8 Bügel | Frame_DarkGrey |
| EXT_Lamp_## | Raster über dem Parkplatz | Mast Ø 0.12 × 6, Kopf (0.6, 0.25, 0.15) | Frame_DarkGrey |
| EXT_Pylon_Sign | (80, -40, 3.5) | (1.2, 0.4, 7), Leuchtkasten „SPARFIX“ | Brand_Green, Emission |
| CART_Shelter | (-5, -2.5, 1.2) | Dach (8, 2.5, 0.08) auf 4 Stützen, 2,4 m | Frame_DarkGrey, Dach Glass |
| CART_Shopping | Vorlage, ausgeblendet | Gitterkorb (1.0, 0.55, 0.45) auf z 0.45–0.9, Griff z 1.0, Gestell, 4 Räder Ø 0.12 | Cart_Wire, Griff Cart_Handle |
| CART_Row_01..24 | ab (-1.5, -2.5) Richtung −X, Abstand 0,187 m (ineinander geschoben) | 24 Duplikate | (Wagen stehen vor dem Eingang) |
| CART_Inside_01..05 | locker in den Gängen des Feuerwerk-Bereichs (y 1.5–3.9 und 5.7–8.1) | 5 Duplikate | — |
| EXT_Car_## | 40 auf zufälligen Plätzen | Box (4.4, 1.8, 1.0) + Kabine (2.2, 1.6, 0.5) | zufällige Farben |

## 8. Materialien (Principled BSDF, Name immer mit Präfix MAT_)
| Material | Farbe | Werte |
|---|---|---|
| Alu_Panel | #B9BEC3 | Metallic 0.7, Rough 0.35 |
| Frame_DarkGrey | #4A4F55 | Metallic 0.8, Rough 0.4 |
| Glass | #FFFFFF | Transmission 1.0, Rough 0.05 |
| Plaster | #E6E4DF | Rough 0.9 |
| Roof_Edge | #6B7075 | Metallic 0.5 |
| PV | #1B2333 | Rough 0.2 |
| Floor_Tile | #CFC6B8 | Rough 0.35, Fugen 0.6 m |
| Wall_Inner / Ceiling | #EDEDED / #F2F2F2 | Rough 0.85 |
| Wood_Light | #C9A877 | Rough 0.6 |
| Shelf_DarkMetal | #3A3D40 | Metallic 0.6, Rough 0.45 |
| Shelf_WoodBack | #C9B08A | Rough 0.7 |
| PriceTag / ESL | #FFFFFF / #F4F4F4 | Rough 0.6 |
| Promo_Yellow / Promo_Blue / Promo_Red | #F5D000 / #1F3A93 / #D32F2F | Rough 0.6 |
| Display_Purple | #4B2C8F | Rough 0.6 |
| Extinguisher_Red | #C62828 | Rough 0.3 |
| Cooler_White | #E8E8E8 | Rough 0.4 |
| Counter / Belt_Dark / Screen | #9E9E9E / #202020 / #101010 | Screen mit schwacher Emission |
| Mat_Dark | #2A2A2A | Rough 0.95 |
| Cart_Wire / Cart_Handle | #B8BCC0 / #2F4F8F | Metallic 0.9 / Rough 0.5 |
| Cardboard | #B0855A | Rough 0.85 |
| FW_Black / FW_Pink / FW_Blue / FW_Red / FW_Gold | #151515 / #FF2D95 / #1565C0 / #D32F2F / #D4A017 | Rough 0.5 |
| Brand_Green / Brand_Orange | #2E7D32 / #FF8F00 | — |
| Sign_Emissive | weiß | Emission 5 |
| Poster | bunt | Rough 0.5 |
| Asphalt / Line_White / Concrete | #2B2B2B / #E0E0E0 / #9A9A9A | Asphalt Rough 0.3 |

## 9. Licht, Welt, Kameras
- Grundlicht über die LED-Lichtlinien der Einrichtungsdatei (9 Area-Lights über den Gangmitten). Zusätzlich höchstens 24 Spots nach unten im 6-m-Raster auf z 4.45 für Eingang, Feuerwerk, Kassen und Querläufe, 4000–5000 K, 90°, ca. 60 W, Schatten nur an den 8 Spots über dem Feuerwerk.
- Über Obst und Backstation warmweiße Spots mit 3000 K. In Kühl- und TK-Modulen Emission der Stärke 3.
- An jeder Laterne ein Spot mit 3000 K, ca. 800 W, 100°. In der Portal-Unterseite 4 Downlights mit 4000 K.
- World: Nacht #05070D, Stärke 0.3. Optional leichter Nebel als Principled Volume mit Density 0.02.
- Kameras: CAM_Top (orthografisch von oben), CAM_Front (20, -30, 1.7) mit Blick auf Front und Portal, CAM_Entrance_Inside (5, 4.5, 1.7) mit Blick nach +X in den Feuerwerk-Bereich, CAM_Aisle (18.7, 28, 1.7) mit Blick nach −Y durch den Gang zwischen Gondel 03 und 04.

## 10. Skript-Aufbau
```
clear_scene(); make_collections(); mats = make_materials()
build_shell(); build_facade(); build_entrance(); build_fireworks()
build_sales_floor(); build_backroom(); build_exterior()
setup_lights_world(); add_cameras()
save .blend; render 4 previews; apply scale; bpy.ops.export_scene.gltf(filepath="sparfix.glb", export_format='GLB')
```
Schreibe die verwendete Blender-Version als Kommentar oben ins Skript.

## 10a. Leistung (Ansicht soll beim Drehen nicht ruckeln)
- **Echte Instanzen:** Jede Ware und jedes Möbelmodul nur einmal als Mesh. Duplikate als Linked Duplicates (Alt+D) **ohne eigene Modifier**. Alle Modifier (Fase, Subdivision, Displace, Array) auf der Vorlage anwenden (Apply), bevor sie vervielfältigt wird.
- **Regal mit Waren als Collection-Instanz:** Ein voll belegtes Gondelmodul (Regal plus Waren) als Collection bauen und für gleiche Module per Collection-Instanz einsetzen. Große Mengen gleicher Ware (Wasser-Paletten, Dosenreihen, Kartonstapel) per Geometry Nodes „Instance on Points“ statt als einzelne Objekte.
- **Einfache Geometrie:** Kartons 8 Ecken (Fase nur, wenn sie aus 1 m Abstand sichtbar ist), Flaschen und Dosen 12 Segmente, Gläser und Becher 12 Segmente, Gitter und Drahtkörbe als Flächen mit Alpha-Textur, Schrift auf Waren nur im Etikett-Bild (keine Text-Objekte auf Waren). Text-Objekte nur für große Schilder, danach in Mesh umwandeln.
- **Budget:** ganze Szene unter 3 Mio. Dreiecke, eine Ware unter 300 Dreiecke, ein Möbelmodul unter 2.000.
- **Materialien:** wenige gemeinsame Materialien, Etiketten in Texture-Atlanten (2048 × 2048 je Abteilung) statt einer Textur pro Ware. Glas im Viewport als einfache Transparenz (Eevee: Blend Mode „Alpha Blend“, keine Refraktion).
- **Viewport:** Scene › Simplify an (Max Subdivision 0, Texture Limit 1024). Waren-Collections beim Bearbeiten ausblenden oder auf „Display As: Bounds“ stellen. Shading „Solid“ oder „Material Preview“ statt „Rendered“. Clip End der Viewport-Kamera 80 m.
- **Lichter:** wenige große Area-Lights statt vieler Spots, Schatten nur wo nötig (siehe Abschnitt 9). Innenlicht der Kühlmöbel als Emission, nicht als Lampen.
- **Prüfung:** Am Ende des Skripts die Dreiecke der Szene zählen und mit dem Budget ausgeben.

## 11. Abnahme
- [ ] Skript läuft fehlerfrei. Nirgends Lidl-Name oder Logo, nur „SPARFIX“.
- [ ] Außen: 63 × 31 m, Pultdach, 7-m-Portal, Glasfront mit dunklen Profilen, Alu-Paneele, Parkplatz, Wagenunterstand mit Wagen.
- [ ] Innen: freier Eingangsgang, rechts davon Feuerwerk in Regalen mit schrägen Körben, auf Truhen und in Aufstellern. Obst und Backstation links, Längsregale, Kühlwand hinten, TK-Gasse endet vor den Kassen.
- [ ] Lage aller Möbel wie in `docs/regalplan.md`, keine Überschneidungen (Bounding-Boxen im Skript prüfen).
- [ ] Szene unter 3 Mio. Dreiecken, Viewport dreht flüssig (Abschnitt 10a).
- [ ] sparfix.blend, sparfix.glb und 4 Renders liegen vor.
