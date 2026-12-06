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
- Low-Poly: Boxen und Zylinder. Drahtgitter als dünne Stäbe (Ø 4 mm).
- Gleiche Objekte als Linked Duplicates. Nur Principled-BSDF-Materialien. Meshes lieber über `bpy.data` als über viele `bpy.ops`.
- Collections: ARCH, FACADE, ENTRANCE, FIREWORKS, PRODUCE, AISLES, COOLING, CHECKOUT, BACKROOM, CARTS, EXTERIOR, LIGHTS.
- `loc` = Mittelpunkt (x, y, z), `dim` = Größe (x, y, z), in m. Bei Möbeln steht z = 0 für „auf dem Boden“.

**Kennzeichnung:** (Q n) = durch Quelle n am Ende belegt. Alles ohne (Q n) ist eine Annahme [Inference], vor allem fast alle Maße und Positionen. Annahmen darfst du anpassen, wenn etwas nicht passt.

---

## 1. Eckdaten
- Gebäude 63 m (X) × 31 m (Y) (Q1). Pultdach (Q1), Traufe vorne 6,0 m und hinten 5,0 m.
- Eingangsportal 7,0 m hoch (Q1), 8 m breit, 3 m vorgezogen.
- Verkaufsraum x 0,3–45, y 0,3–30,7, das sind ca. 1.360 m² (echte Filialen: 1.160–1.400 m², Q4 Q5). Raumhöhe 4,5 m.
- Lager und Nebenräume x 45–62,7. Wandstärke 0,3 m.

## 2. Grundriss
```
 y=31 ┌──────────────────────────────────────────────┬──────────────┐
      │ KÜHLREGALE an der Rückwand                    │              │
      │ OBST/   ║ ║ ║ ║ ║ ║ ║ ║  Längsregale     TK   │  LAGER       │
      │ GEMÜSE  ║ ║ ║ ║ ║ ║ ║ ║                  ┃ ┃  │              │
      │ (Back)  ║ ║ ║ ║ ║ ║ ║ ║                  ┃ ┃  │              │
 y=11 │ ┌───────────────┐                             │              │
      │ │ FEUERWERK     │          K1 K2 K3 K4 SB SB  │              │
      │ └───────────────┘                             │              │
      │ [Windfang]                                    │              │
 y=0  └──┬──────┬─────────── Glasfront ─────┬──────┬──┴──────────────┘
       x=2 EING. x=8                      x=36 AUSG. x=40           x=63
```
Rundlauf: Eingang → Feuerwerk → Obst/Gemüse mit Backstation links (Q3 Q8) → Längsregale (Q8) → Kühlregale hinten → hohe Tiefkühlschränke als Gasse zur Kasse (Q8) → Kassen vorne → Ausgang.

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
| FAC_Glass_Front | (20, 0.15, 2.0) | (40, 0.04, 4.0) | Glass (große Glasfront, Q2 Q3 Q4) |
| FAC_Glass_Side | (0.15, 6, 2.0) | (0.04, 12, 4.0) | Glass |
| FAC_Mullion_## | senkrecht alle 1,5 m an beiden Glasflächen | (0.08, 0.15, 4.0) | Frame_DarkGrey (dunkle Profile, Q2) |
| FAC_Transom_## | waagerecht auf z 2.6 und 4.0 | Länge der Glasfläche × 0.15 × 0.08 | Frame_DarkGrey |
| FAC_Panel_Upper | (20, 0.1, 5.0) | (40, 0.2, 2.0) | Alu_Panel (Alu-Verkleidung, Q1) |
| FAC_Panel_Right | (51.5, 0.1, 3.0) | (23, 0.2, 6.0) | Alu_Panel |
| FAC_Poster_01..04 | innen hinter dem Glas, z 1.6 | (2.5, 0.02, 1.4) | Poster (bunt, fiktiv; Plakate hinter Glas, Q2) |
| FAC_Portal | Mitte (5, -1.5): 2 Stützen (0.6, 3, 7) bei x 1.3 und 8.7, Kopfteil (8, 3, 1.2) bei z 5.8–7.0 | — | Alu_Panel |
| FAC_Sign_Cube | (1.0, -0.6, 5.2) | (1.4, 1.4, 1.4) | Sign_Emissive + Text „SPARFIX“ (Leuchtwürfel an der Ecke, Q2) |
| FAC_Skylight_01..06 | im Dach über dem Verkaufsraum | (3, 1.5, 0.3) | Glass (Oberlichter, Q4) |
| FAC_PV_## | Reihen auf dem Dach, x 5–60, 10° geneigt | Modul (1.7, 1.0, 0.04) | PV (Q3) |

## 4. Eingang
| Name | loc | dim | Material |
|---|---|---|---|
| ENT_Door_L / _R | (4.4 / 5.6, 0.1, 1.2) | (1.2, 0.04, 2.4) | Glass |
| ENT_Vestibule_L / _R | (2 / 8, 2, 1.25) | (0.03, 3.4, 2.5) | Glass, Kanten Frame_DarkGrey |
| ENT_Inner_Door_L / _R | (4.4 / 5.6, 3.7, 1.2) | (1.2, 0.04, 2.4) | Glass |
| ENT_Handrail | an der rechten Windfangwand, z 1.0 | Rohr Ø 0.04, 3 m, 3 Pfosten | Frame_DarkGrey |
| ENT_Mat | (5, 2, 0.012) | (6, 3.4, 0.01) | Mat_Dark |
| ENT_Exit_Door_L / _R | (37.4 / 38.6, 0.1, 1.2) | (1.2, 0.04, 2.4) | Glass |

## 5. Feuerwerk-Bereich (drinnen, direkt hinter dem Windfang, x 1–17, y 4–11)
Feuerwerk steht drinnen in Regalen, auf Truhen und in Aufstellern (Q7 ab ca. 1:06).

**Regalmodul FW_Shelf (2,0 × 0,9 × 1,6 m):**
- 2 Seitenwangen (0.04, 0.9, 1.6) und Sockel (2.0, 0.9, 0.12) in Shelf_DarkMetal. Rückwand (2.0, 0.02, 1.5) in Shelf_WoodBack.
- 3 Böden auf z 0.12 / 0.62 / 1.12, je (2.0, 0.85, 0.03).
- Je Boden 3 schräge Drahtkörbe (0.64 × 0.8, vorne 0.10 und hinten 0.22 hoch) mit 2 Trennstäben (Q7). Je Korb ein Preisschild (0.10, 0.005, 0.06) an der Kante, Material PriceTag.

| Name | loc | Aufbau | Material |
|---|---|---|---|
| FW_Shelf_Row_A | (9, 10.5, 0), Rot. Z 180° | 6 Module einseitig, 12 m | s. o. |
| FW_Shelf_Row_B | (10, 7.2, 0) | 4 Module doppelseitig, 8 m × 1,8 m | s. o. |
| FW_Extinguisher_01/02 | (5.9, 7.2, 0.9) und (14.1, 7.2, 0.9) | Zylinder Ø 0.15 × 0.55 an den Stirnseiten | Extinguisher_Red (Q7) |
| FW_PromoChest_01..03 | x 10 / 12.5 / 15, y 4.8, z 0.425 | (2.2, 0.9, 0.85), oben 0.15 tiefe Mulde | Promo_Yellow, Front mit blauen Kreisen Promo_Blue (Q7) |
| FW_Display_01..04 | (1.6, 5.0) (1.6, 6.0) (16.4, 5.0) (16.4, 6.0), z 0.8 | (0.6, 0.4, 1.6) Karton-Aufsteller | 2× Display_Purple, 2× Promo_Yellow (Q7) |
| FW_Sign_Hanging | (10, 8.8, 3.4) | (3, 0.02, 0.6) an 2 Seilen, Text „SILVESTER“ | Brand_Orange |

**Kartons (Linked Duplicates, zufällig ±5° gedreht):**
- FW_Box_S (0.25, 0.25, 0.2), FW_Black mit Kante FW_Pink: 2–4 je Korb.
- FW_Box_M (0.35, 0.35, 0.25), FW_Blue oder FW_Red: 1–2 je Korb.
- FW_Box_L (0.6, 0.4, 0.35), FW_Gold oder FW_Black: 3–5 je Truhe.
- FW_Rocketset (0.9, 0.25, 0.12), FW_Red: einige auf den Truhen.
- FW_Fountain, Zylinder Ø 0.15 × 0.35, FW_Black mit Deckel FW_Gold: Gruppen à 4.

## 6. Restlicher Verkaufsraum
| Name | Anordnung | dim | Material |
|---|---|---|---|
| PRD_Produce_Shelf_01..04 | linke Wand, x 1.0, y 12–24 | je (1.2, 3.0, 1.4), schräge Auslage | Wood_Light (Holzoptik in der Obstabteilung, Q3) |
| PRD_Produce_Table_01..04 | frei stehend, x 4–7, y 13–23 | je (1.6, 1.2, 0.9) | Wood_Light |
| PRD_Bake_Rondell | (4.5, 25.5, 0) | Zylinder Ø 2.4 × 1.9 mit Fächern | Wood_Light + Glass (Brötchen-Rondell neben Obst, Q8) |
| AIS_Gondola_01..08 | entlang Y, x = 11 + n·3.2 (11 … 33.4), y 13–26 | je (1.8, 13, 1.8) | Shelf_DarkMetal + Shelf_WoodBack (Längsregale, Q8) |
| AIS_Endcap_## | an jedem Gondel-Ende vorne und hinten | (1.8, 0.9, 1.6) | Banderolen Promo_Red / Promo_Yellow (Aktionsware an Kopfgondeln, Q3) |
| AIS_PriceRail_## | an allen Regalböden | Leiste 0.04 hoch | ESL (elektronische Preisschilder, Q3) |
| PROD_Box_## | auf allen Böden | 0.2–0.5 m | Cardboard + 5 Akzentfarben |
| COOL_Wall_## | Rückwand, y 29.6–30.6, x 1–44 | Module (2.5, 1.0, 2.2) mit Glastüren | Cooler_White + Glass |
| COOL_Freezer_L / _R | Reihen bei x 38.5 und 42.5, y 12–26, Türen zueinander | Module (1.0, 2.5, 2.2) | Cooler_White + Glass (Q8) |
| CHK_Counter_K1..K4 | x 22 / 25 / 28 / 31, y 4.5 | je (1.0, 4.5, 0.9), Band (0.5, 2.5, 0.02) | Counter, Belt_Dark |
| CHK_SelfCheckout_01/02 | x 34 / 35.5, y 5 | je (1.0, 0.7, 1.4) mit Bildschirm | Counter, Screen (Selfscanning, Q3) |
| BCK_Door | (45.15, 27, 1.1) | Schwingtür (1.8, 0.05, 2.2) | Frame_DarkGrey |
| BCK_Rack_01..06 | im Lager | (6, 1.1, 3.5) | Shelf_DarkMetal |

Gänge 2,2 m zwischen den Längsregalen, 3,0 m vor Kühlwand und Kassen. Echte Filialen haben „breitere Gänge“ (Q3 Q4 Q5).

## 7. Außen und Einkaufswagen
| Name | loc | dim / Anzahl | Material |
|---|---|---|---|
| EXT_Parking | (31.5, -22, 0) | (90, 40, 0.02) | Asphalt |
| EXT_ParkSpaces | 4 Reihen à 30 Plätze 2,5 × 5 m, Fahrgassen 6,5 m | 120 Plätze (Wangen hat 127, Q4) | Linien Line_White |
| EXT_EV_Charger | (60, -6, 0) | Säule (0.5, 0.3, 1.8) | Counter (E-Ladesäule, Q3 Q4) |
| EXT_BikeRack | (12, -2, 0) | 8 Bügel | Frame_DarkGrey |
| EXT_Lamp_## | Raster über dem Parkplatz | Mast Ø 0.12 × 6, Kopf (0.6, 0.25, 0.15) | Frame_DarkGrey |
| EXT_Pylon_Sign | (80, -40, 3.5) | (1.2, 0.4, 7), Leuchtkasten „SPARFIX“ | Brand_Green, Emission |
| CART_Shelter | (-5, -2.5, 1.2) | Dach (8, 2.5, 0.08) auf 4 Stützen, 2,4 m | Frame_DarkGrey, Dach Glass |
| CART_Shopping | Vorlage, ausgeblendet | Gitterkorb (1.0, 0.55, 0.45) auf z 0.45–0.9, Griff z 1.0, Gestell, 4 Räder Ø 0.12 | Cart_Wire, Griff Cart_Handle |
| CART_Row_01..24 | ab (-1.5, -2.5) Richtung −X, Abstand 0,30 m (ineinander) | 24 Duplikate | (Wagen stehen vor dem Eingang, Q7) |
| CART_Inside_01..05 | locker im Feuerwerk-Bereich | 5 Duplikate | — |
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
- LIGHT_Spot_##: Spots nach unten im 3-m-Raster auf z 4.45 im Verkaufsraum, 4000–5000 K, 90°, ca. 60 W (LED-Spots, Q4).
- Über Obst und Backstation warmweiße Spots mit 3000 K. In Kühl- und TK-Modulen Emission der Stärke 3.
- An jeder Laterne ein Spot mit 3000 K, ca. 800 W, 100°. In der Portal-Unterseite 4 Downlights mit 4000 K.
- World: Nacht #05070D, Stärke 0.3. Optional leichter Nebel als Principled Volume mit Density 0.02.
- Kameras: CAM_Top (orthografisch von oben), CAM_Front (20, -30, 1.7) mit Blick auf Front und Portal, CAM_Entrance_Inside (5, 3, 1.7) mit Blick in den Feuerwerk-Bereich, CAM_Aisle (20, 27, 1.7) mit Blick durch die Regale nach vorn.

## 10. Skript-Aufbau
```
clear_scene(); make_collections(); mats = make_materials()
build_shell(); build_facade(); build_entrance(); build_fireworks()
build_sales_floor(); build_backroom(); build_exterior()
setup_lights_world(); add_cameras()
save .blend; render 4 previews; apply scale; bpy.ops.export_scene.gltf(filepath="sparfix.glb", export_format='GLB')
```
Schreibe die verwendete Blender-Version als Kommentar oben ins Skript.

## 11. Abnahme
- [ ] Skript läuft fehlerfrei. Nirgends Lidl-Name oder Logo, nur „SPARFIX“.
- [ ] Außen: 63 × 31 m, Pultdach, 7-m-Portal, Glasfront mit dunklen Profilen, Alu-Paneele, Parkplatz, Wagenunterstand mit Wagen.
- [ ] Innen: Feuerwerk gleich hinter dem Windfang in Regalen mit schrägen Körben, auf Truhen und in Aufstellern. Obst und Backstation links, Längsregale, Kühlwand hinten, TK-Gasse zu den Kassen.
- [ ] sparfix.blend, sparfix.glb und 4 Renders liegen vor.

## Quellen (nur zur Info, nicht öffnen nötig)
- Q1 Pforzheimer Zeitung, Lidl-Neubau Arlinger: https://www.pz-news.de/pforzheim_artikel,-Lidl-eroeffnet-Mitte-Februar-Neubau-im-Arlinger-_arid,1206648.html
- Q2 Lidl-Immobilien-Flyer (DStGB), Titelfoto: https://www.dstgb.de/themen/stadtentwicklung-und-wohnen/mittendrin-und-gut-versorgt/flyer-lidl-immobilien-filialen.pdf
- Q3 inFranken, neues Lidl-Filialkonzept (28.09.2025): https://www.infranken.de/ratgeber/verbraucher/neues-lidl-konzept-2025-nachhaltigkeit-trifft-moderne-art-6262164
- Q4 Lidl-Pressemitteilung, Holzbau-Filiale Wangen (14.12.2023): https://unternehmen.lidl.de/pressemitteilungen/2023/231214_zertifizierung_wangen
- Q5 Nordkurier, Lidl Perleberg: https://www.nordkurier.de/regional/prignitz/neubau-ist-fertig-lidl-hat-in-perleberg-wieder-seine-pforten-geoeffnet-4016283
- Q7 YouTube PyroStop, Lidl-Einkaufstour 2024/2025: https://www.youtube.com/watch?v=Ag8eSMPFIYI
- Q8 Supermarktblog, neues Lidl-Filialdesign (12.03.2024): https://www.supermarktblog.com/2024/03/12/neues-lidl-filialdesign-von-der-kuehl-schlucht-zum-frostkost-canyon/
