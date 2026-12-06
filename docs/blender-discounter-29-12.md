# Blender-Bauanleitung: typische Discounter-Filiale (nach Lidl-Recherche) mit Feuerwerk-Bereich

> **Für den Terminal-Agenten:** Schreibe aus dieser Datei ein Python-Skript `tools/blender/build_sparfix.py` (bpy),
> das die Filiale in einer leeren Szene aufbaut. Ausführen: `blender --background --python tools/blender/build_sparfix.py`.
> Positionen stehen als Tabellen in Abschnitt 4–8 und lassen sich direkt in Listen übernehmen.

Belege stehen in `docs/recherche-lidl-aufbau.md` (Quellen Q1–Q9). Kennzeichnung hier:
- **[Q n]** = durch Quelle n belegt. **[Video]** = im Vorbild-Video gesehen (Q7, Zeitstempel ungefähr).
- **[Inference]** = Annahme, vor allem fast alle Maße und Positionen. Darf angepasst werden.

---

## 1. Regeln

1. **Keine echte Marke:** kein Lidl-Logo, kein Lidl-Schriftzug, kein Logo-Farbkreis. Schilder zeigen den fiktiven Namen **„SPARFIX“**.
2. 1 Blender-Einheit = 1 m, Z nach oben. **Ursprung = vordere linke Außenecke des Gebäudes.** Front (Eingangsseite) liegt bei y = 0 und zeigt nach −Y.
3. Low-Poly: Boxen, Zylinder, Drahtgitter als dünne Stäbe (Ø 4 mm) oder Plane mit Alpha-Gittertextur.
4. Gleiche Objekte als **Linked Duplicates** (Wagen, Körbe, Kartons, Regalmodule).
5. Nur **Principled BSDF**-Materialien.

Collections: `ARCH` · `FACADE` · `ENTRANCE` · `FIREWORKS` · `PRODUCE` · `AISLES` · `COOLING` · `CHECKOUT` · `BACKROOM` · `CARTS` · `EXTERIOR` · `LIGHTS`

---

## 2. Gebäude-Eckdaten

| Wert | Maß | Grundlage |
|---|---|---|
| Außenmaß | **63 m (X) × 31 m (Y)** | [Q1] Neubau Pforzheim |
| Dach | **Pultdach**, vorne höher als hinten: Traufe vorne 6,0 m, hinten 5,0 m | Form [Q1]; Höhen [Inference] |
| Eingangsportal | **7,0 m hoch**, 8 m breit, 3 m tief vorgezogen | Höhe [Q1]; Breite/Tiefe [Inference] |
| Verkaufsraum innen | x 0,3–45, y 0,3–30,7 (ca. 1.360 m²) | Größenordnung 1.160–1.400 m² [Q4][Q5]; Lage [Inference] |
| Lager/Nebenräume | x 45–62,7 (ganze Tiefe) | [Inference] |
| Raumhöhe Verkaufsraum | 4,5 m (abgehängte Decke) | [Inference] |
| Wände | 0,3 m | [Inference] |

---

## 3. Grundriss (Draufsicht) **[Inference, gestützt auf Q3, Q8, Video]**

```
 y=31 ┌──────────────────────────────────────────────┬──────────────────┐
      │ KÜHLREGALE an der Rückwand (volle Breite)     │                  │
      │                                               │                  │
      │ OBST/   ║ ║ ║ ║ ║ ║ ║ ║   Längsregale    TK-  │  LAGER /         │
      │ GEMÜSE  ║ ║ ║ ║ ║ ║ ║ ║                  Schr.│  NEBENRÄUME      │
      │ (Holz-  ║ ║ ║ ║ ║ ║ ║ ║                  ┃ ┃  │  (WC, Personal)  │
      │ optik)  ║ ║ ║ ║ ║ ║ ║ ║                  ┃ ┃  │                  │
      │ (Back)                                        │                  │
 y=11 │ ┌─────────────────┐                           │                  │
      │ │ FEUERWERK       │        K1 K2 K3 K4 SB SB  │                  │
      │ └─────────────────┘                           │                  │
      │ [Windfang]                                    │                  │
 y=0  └──┬──────┬────────────────────────────┬──────┬─┴──────────────────┘
         │EING. │      Glasfront              │AUSG. │   Alu-Paneele
       x=2     x=8                          x=36   x=40               x=63
       [PORTAL 7 m]
       Wagenunterstand links vor dem Eingang
```

Rundlauf: Eingang → Feuerwerk → Obst/Gemüse mit Backstation links → Längsregale → Kühlregale hinten → Tiefkühl-Gasse rechts → Kassen vorne → Ausgang.
Belege: Obst nach dem Eingang [Q3], Obst neben Brötchen-Rondell, Längsregale [Q8], Tiefkühlschränke als Gasse zur Kasse [Q8], Feuerwerk gleich hinter dem Eingang [Video 1:06]. Konkrete Lage [Inference].

---

## 4. Gebäudehülle und Fassade

`loc` = Mittelpunkt (x, y, z), `dim` = Größe (x, y, z), alles in m.

| Name | Coll. | loc | dim | Material | Grundlage |
|---|---|---|---|---|---|
| `ARCH_Slab` | ARCH | (31.5, 15.5, -0.1) | (63, 31, 0.2) | `MAT_Concrete` | [Inference] |
| `ARCH_Floor_Sales` | ARCH | (22.65, 15.5, 0.005) | (44.7, 30.4, 0.01) | `MAT_Floor_Tile` | Fliesen [Video] |
| `ARCH_Floor_Back` | BACKROOM | (53.85, 15.5, 0.005) | (17.7, 30.4, 0.01) | `MAT_Concrete` | [Inference] |
| `ARCH_Wall_Back` | ARCH | (31.5, 30.85, 2.5) | (63, 0.3, 5.0) | `MAT_Plaster` | [Inference] |
| `ARCH_Wall_Left` | ARCH | (0.15, 15.5, 2.75) | (0.3, 31, 5.5) | `MAT_Plaster` (y 12–31), Glas (y 0–12) | Eckverglasung [Inference nach Foto Q2] |
| `ARCH_Wall_Right` | ARCH | (62.85, 15.5, 2.75) | (0.3, 31, 5.5) | `MAT_Alu_Panel` | Alu-Verkleidung [Q1] |
| `ARCH_Wall_Sales_Backroom` | ARCH | (45.15, 15.5, 2.25) | (0.3, 30.4, 4.5) | `MAT_Wall_Inner` | [Inference] |
| `ARCH_Roof` | ARCH | Pultdach-Fläche: Vorderkante z = 6.0 bei y = -0.5, Hinterkante z = 5.0 bei y = 31.5, x -0.5 … 63.5 | Dicke 0.4 | `MAT_Roof_Edge` (Attika-Blech) | Pultdach [Q1]; Höhen [Inference] |
| `ARCH_Ceiling_Sales` | ARCH | (22.65, 15.5, 4.5) | (44.7, 30.4, 0.05) | `MAT_Ceiling` | [Inference] |
| `FAC_Glass_Front` | FACADE | (20, 0.15, 2.0) | (40, 0.04, 4.0) | `MAT_Glass` | große Glasfront [Q2][Q3][Q4] |
| `FAC_Glass_Side` | FACADE | (0.15, 6, 2.0) | (0.04, 12, 4.0) | `MAT_Glass` | [Inference nach Foto Q2] |
| `FAC_Mullion_##` | FACADE | senkrecht alle 1,5 m entlang beider Glasflächen | (0.08, 0.15, 4.0) | `MAT_Frame_DarkGrey` | dunkle Profile [Foto Q2] |
| `FAC_Transom_##` | FACADE | waagerecht auf z = 2.6 und 4.0 | (Länge der Glasfläche, 0.15, 0.08) | `MAT_Frame_DarkGrey` | [Foto Q2] |
| `FAC_Panel_Upper` | FACADE | über dem Glas: (20, 0.1, 5.0) | (40, 0.2, 2.0) | `MAT_Alu_Panel` | Alu [Q1], silbergrau [Foto Q2] |
| `FAC_Panel_Front_Right` | FACADE | (51.5, 0.1, 3.0) | (23, 0.2, 6.0) | `MAT_Alu_Panel` | [Q1] |
| `FAC_Posters_##` | FACADE | 4 Stück innen hinter dem Glas, z = 1.6 | (2.5, 0.02, 1.4) | `MAT_Poster` (bunte Fläche, fiktiv) | Werbeplakate hinter Glas [Foto Q2] |
| `FAC_Portal` | ENTRANCE | (5, -1.5, 3.5) | Rahmen: 2 Stützen (0.6, 3, 7) + Kopfteil (8, 3, 1.2) bei z 5.8–7.0 | `MAT_Alu_Panel`, Unterseite `MAT_Ceiling` | 7 m Portal [Q1]; Form [Inference] |
| `FAC_Sign_Cube` | FACADE | (1.0, -0.6, 5.2) | (1.4, 1.4, 1.4), selbstleuchtend | `MAT_Sign_Emissive` + Text „SPARFIX“ | Leuchtwürfel an der Ecke [Foto Q2]; Inhalt fiktiv |
| `FAC_Skylights_##` | ARCH | 6 Oberlichter im Dach über dem Verkaufsraum | (3, 1.5, 0.3) | `MAT_Glass` | Oberlichter [Q4]; Anzahl [Inference] |
| `FAC_PV_##` | ARCH | Photovoltaik-Reihen auf dem Dach, x 5–60 | Module (1.7, 1.0, 0.04), 10° geneigt | `MAT_PV` | PV [Q3] |

---

## 5. Eingang

| Name | loc | dim | Material | Grundlage |
|---|---|---|---|---|
| `ENT_Door_L` / `_R` | (4.4 / 5.6, 0.1, 1.2) | (1.2, 0.04, 2.4) | `MAT_Glass` | Schiebetür [Video 0:56] |
| `ENT_Vestibule_Side_L` / `_R` | (2 / 8, 2, 1.25) | (0.03, 3.4, 2.5) | `MAT_Glass` + Kantenprofile `MAT_Frame_DarkGrey` | Glas-Windfang [Video 1:02] |
| `ENT_Vestibule_Door_Inner_L/R` | (4.4 / 5.6, 3.7, 1.2) | (1.2, 0.04, 2.4) | `MAT_Glass` | [Inference] |
| `ENT_Handrail` | an der rechten Windfangwand, z = 1.0 | Rohr Ø 0.04, 3 m, 3 Pfosten | `MAT_Frame_DarkGrey` | Handlauf [Video 1:02] |
| `ENT_Mat` | (5, 2, 0.012) | (6, 3.4, 0.01) | `MAT_Mat_Dark` | Schmutzfangmatte [Video 1:00] |
| `ENT_Exit_Door_L/R` | (37.4 / 38.6, 0.1, 1.2) | (1.2, 0.04, 2.4) | `MAT_Glass` | [Inference] |

---

## 6. Feuerwerk-Bereich (direkt hinter dem Windfang)

Lage: x 1–17, y 4–11. Feuerwerk steht **drinnen** in Regalen, auf Truhen und in Aufstellern. [Video 1:06–2:05]

### 6.1 Regalmodul `FW_Shelf` (2,0 × 0,9 × 1,6 m) [Video; Maße Inference]
- 2 Seitenwangen (0.04, 0.9, 1.6), Sockel (2.0, 0.9, 0.12), `MAT_Shelf_DarkMetal`
- Rückwand (2.0, 0.02, 1.5), `MAT_Shelf_WoodBack`
- 3 Böden auf z = 0.12 / 0.62 / 1.12, je (2.0, 0.85, 0.03), `MAT_Shelf_DarkMetal`
- je Boden 3 **schräge Drahtkörbe** `FW_Basket` (0.64 × 0.8, vorne 0.10 hoch, hinten 0.22), 2 Längs-Trennstäbe, `MAT_Shelf_DarkMetal`
- je Korb ein **Preisschild** `FW_PriceTag` (0.10, 0.005, 0.06) an der Bodenkante, `MAT_PriceTag`

| Name | loc (Mitte, Unterkante) | Rot. Z | Aufbau |
|---|---|---|---|
| `FW_Shelf_Row_A` | (9, 10.5, 0) | 180° | 6 Module einseitig (12 m), Rücken zur Obstabteilung |
| `FW_Shelf_Row_B` | (10, 7.2, 0) | 0° | 4 Module doppelseitig (8 m, Tiefe 1,8) |
| `FW_FireExtinguisher_01/02` | (5.9, 7.2, 0.9) und (14.1, 7.2, 0.9) | — | Zylinder Ø 0.15 × 0.55 an den Stirnseiten von Reihe B, `MAT_Extinguisher_Red` [Video 1:34, 2:02] |

### 6.2 Weitere Möbel
| Name | loc | dim | Material | Grundlage |
|---|---|---|---|---|
| `FW_PromoChest_01..03` | x = 10 / 12.5 / 15, y = 4.8, z = 0.425 | (2.2, 0.9, 0.85), oben 0.15 tiefe Mulde, Rand 0.05 | Korpus `MAT_Promo_Yellow`, Front mit blauen Kreisflächen `MAT_Promo_Blue`, Rand `MAT_Frame_DarkGrey`; Schrift fiktiv „GROSSE AUSWAHL“ | [Video 1:08] |
| `FW_CardboardDisplay_01..04` | (1.6, 5.0) (1.6, 6.0) (16.4, 5.0) (16.4, 6.0), z = 0.8 | (0.6, 0.4, 1.6) | 2× `MAT_Display_Purple`, 2× `MAT_Promo_Yellow` | [Video 1:08, 1:30] |
| `FW_Sign_Hanging` | (10, 8.8, 3.4) | (3, 0.02, 0.6), an 2 Seilen | `MAT_Brand_Orange` + Text „SILVESTER“ | [Inference] |

### 6.3 Feuerwerk-Kartons (Deko, Linked Duplicates, ±5° zufällig gedreht)
| Name | dim | Farbe | Menge |
|---|---|---|---|
| `FW_Box_S` | (0.25, 0.25, 0.2) | `MAT_FW_Black` mit Kante `MAT_FW_Pink` | 2–4 je Korb [Video: dunkle Kartons, Neonfarben] |
| `FW_Box_M` | (0.35, 0.35, 0.25) | `MAT_FW_Blue` / `MAT_FW_Red` | 1–2 je Korb |
| `FW_Box_L` | (0.6, 0.4, 0.35) | `MAT_FW_Gold` / `MAT_FW_Black` | 3–5 je Truhe |
| `FW_Rocketset` | (0.9, 0.25, 0.12) | `MAT_FW_Red` | einige auf Truhen [Video 1:20] |
| `FW_Fountain` | Zylinder Ø 0.15 × 0.35 | `MAT_FW_Black`, Deckel `MAT_FW_Gold` | Gruppen à 4 |

---

## 7. Restlicher Verkaufsraum **[Lage Inference, Abfolge nach Q3/Q8]**

| Name | loc / Anordnung | dim | Material | Grundlage |
|---|---|---|---|---|
| `PRD_Produce_Shelf_##` | 4 Regale an der linken Wand, x 1.0, y 12–24 | je (1.2, 3.0, 1.4), schräge Auslage | `MAT_Wood_Light` | Holzoptik in der Obstabteilung [Q3] |
| `PRD_Produce_Table_##` | 4 Tische frei stehend, x 4–7, y 13–23 | je (1.6, 1.2, 0.9) | `MAT_Wood_Light` | [Inference] |
| `PRD_Bake_Rondell` | (4.5, 25.5, 0) | Zylinder Ø 2.4 × 1.9, Fächer mit Klappen | `MAT_Wood_Light` + `MAT_Glass` | „Brötchen-Rondell“ neben Obst [Q8] |
| `AIS_Gondola_##` | 8 Doppelregale entlang Y, x = 11, 14.2, 17.4 … 33.4; y 13–26 | je (1.8, 13, 1.8) | `MAT_Shelf_DarkMetal` + `MAT_Shelf_WoodBack` | Längsregale [Q8]; Maße [Inference] |
| `AIS_Endcap_##` | an jedem Gondel-Kopfende (vorne und hinten) | (1.8, 0.9, 1.6) | `MAT_Promo_Red` / `MAT_Promo_Yellow` Banderolen | Aktionsware an Kopfgondeln, auffällige Farben [Q3] |
| `AIS_PriceRail_##` | an allen Regalböden | Leiste 0.04 hoch | `MAT_ESL` (weiß mit dunklem Feld) | elektronische Preisschilder [Q3] |
| `COOL_Wall_##` | Rückwand y 29.6–30.6, x 1–44 | Module (2.5, 1.0, 2.2) mit Glastüren | `MAT_Cooler_White`, `MAT_Glass` | Kühlregale hinten [Q8] |
| `COOL_Freezer_Canyon_L/R` | zwei Reihen x 38.5 und 42.5, y 12–26, Türen zueinander | Module (1.0, 2.5, 2.2) | `MAT_Cooler_White`, `MAT_Glass` | hohe TK-Schränke als Gasse zur Kasse [Q8] |
| `PROD_Box_##` | auf allen Böden | 0.2–0.5 m Kartons/Packungen | `MAT_Cardboard` + 5 Akzentfarben | [Inference] |
| `CHK_Counter_K1..K4` | x = 22 / 25 / 28 / 31, y = 4.5 | je (1.0, 4.5, 0.9), Band (0.5, 2.5, 0.02), Kassenbox | `MAT_Counter`, `MAT_Belt_Dark` | [Inference] |
| `CHK_SelfCheckout_01..02` | x = 34 / 35.5, y = 5 | je (1.0, 0.7, 1.4) Säule mit Bildschirm | `MAT_Counter`, `MAT_Screen` | Selfscanning geplant [Q3] |
| `BCK_Door` | (45.15, 27, 1.1) | Schwingtür (1.8, 0.05, 2.2) | `MAT_Frame_DarkGrey` | [Inference] |
| `BCK_Racks_##` | im Lager, 6 Hochregale | (6, 1.1, 3.5) | `MAT_Shelf_DarkMetal` | [Inference] |

Gänge: 2,2 m zwischen den Längsregalen, 3,0 m vor den Kühlregalen und an der Kassenzone. „Breitere Gänge“ [Q3][Q4][Q5]; Zahlen [Inference].

---

## 8. Außenanlage und Einkaufswagen

| Name | loc | dim / Anzahl | Material | Grundlage |
|---|---|---|---|---|
| `EXT_Parking` | (31.5, -22, 0) | (90, 40, 0.02) | `MAT_Asphalt` | [Inference] |
| `EXT_ParkSpaces` | 4 Reihen, je 30 Plätze 2,5 × 5 m, Fahrgassen 6,5 m | 120 Plätze | Linien `MAT_Line_White` | Größenordnung 127 Stellplätze [Q4] |
| `EXT_EV_Charger` | (60, -6, 0) | Säule (0.5, 0.3, 1.8) | `MAT_Counter`, Display | E-Ladesäule [Q3][Q4] |
| `EXT_BikeRack` | (12, -2, 0) | 8 Bügel | `MAT_Frame_DarkGrey` | [Inference] |
| `EXT_Lamp_##` | Raster über dem Parkplatz | Mast Ø 0.12 × 6, Kopf (0.6, 0.25, 0.15) | `MAT_Frame_DarkGrey` | [Video 0:44] |
| `EXT_Pylon_Sign` | (80, -40, 3.5) | (1.2, 0.4, 7), Leuchtkasten „SPARFIX“ | `MAT_Brand_Green`, Emission | Mast an der Einfahrt [Video 0:42]; Inhalt fiktiv |
| `CART_Shelter` | (-5, -2.5, 1.2) | Dach (8, 2.5, 0.08) auf 4 Stützen, 2,4 m | `MAT_Frame_DarkGrey`, Dach `MAT_Glass` | Wagen draußen vor dem Eingang [Video 0:48]; Unterstand [Inference] |
| `CART_Shopping` | Quelle, versteckt | Gitterkorb (1.0, 0.55, 0.45) auf z 0.45–0.9, Schiebegriff z 1.0, Fahrgestell, 4 Räder Ø 0.12 | `MAT_Cart_Wire`, Griff `MAT_Cart_Handle` | Metallgitter-Wagen [Video 0:48, 1:24] |
| `CART_Row_01..24` | im Unterstand, ab (-1.5, -2.5) nach −X, Abstand 0,30 m (ineinander) | 24 Linked Duplicates | — | [Video 0:48] |
| `CART_Inside_01..05` | locker im Feuerwerk-Bereich | 5 Linked Duplicates | — | [Video 1:04, 2:00] |
| `EXT_Car_##` | 40 auf zufälligen Plätzen | Box (4.4, 1.8, 1.0) + Kabine (2.2, 1.6, 0.5) | `MAT_Car_##` | [Inference] |

---

## 9. Materialien

| Material | Base Color | Weitere Werte | Grundlage |
|---|---|---|---|
| `MAT_Alu_Panel` | `#B9BEC3` | Metallic 0.7, Roughness 0.35 | Alu-Verkleidung [Q1], silbergrau [Foto Q2] |
| `MAT_Frame_DarkGrey` | `#4A4F55` | Metallic 0.8, Roughness 0.4 | Glasprofile [Foto Q2] |
| `MAT_Glass` | `#FFFFFF` | Transmission 1.0, Roughness 0.05 | [Q2][Q3] |
| `MAT_Plaster` | `#E6E4DF` | Roughness 0.9 | Putz [Q1] |
| `MAT_Roof_Edge` | `#6B7075` | Metallic 0.5 | [Inference] |
| `MAT_PV` | `#1B2333` | Roughness 0.2 | [Q3] |
| `MAT_Floor_Tile` | `#CFC6B8` | Roughness 0.35, Fugenraster 0.6 m | [Video] |
| `MAT_Wall_Inner` / `MAT_Ceiling` | `#EDEDED` / `#F2F2F2` | Roughness 0.85 | [Inference] |
| `MAT_Wood_Light` | `#C9A877` | Roughness 0.6 | Holzoptik [Q3][Q4] |
| `MAT_Shelf_DarkMetal` | `#3A3D40` | Metallic 0.6, Roughness 0.45 | [Video] |
| `MAT_Shelf_WoodBack` | `#C9B08A` | Roughness 0.7 | [Video] |
| `MAT_PriceTag` / `MAT_ESL` | `#FFFFFF` / `#F4F4F4` | Roughness 0.6 | [Video] / [Q3] |
| `MAT_Promo_Yellow` / `Blue` / `Red` | `#F5D000` / `#1F3A93` / `#D32F2F` | Roughness 0.6 | Truhe [Video]; Kopfgondeln [Q3] |
| `MAT_Display_Purple` | `#4B2C8F` | Roughness 0.6 | [Video] |
| `MAT_Extinguisher_Red` | `#C62828` | Roughness 0.3 | [Video] |
| `MAT_Cooler_White` | `#E8E8E8` | Roughness 0.4 | [Inference] |
| `MAT_Counter` / `MAT_Belt_Dark` / `MAT_Screen` | `#9E9E9E` / `#202020` / `#101010` (Emission schwach) | — | [Inference] |
| `MAT_Mat_Dark` | `#2A2A2A` | Roughness 0.95 | [Video] |
| `MAT_Cart_Wire` / `MAT_Cart_Handle` | `#B8BCC0` / `#2F4F8F` | Metallic 0.9 / Roughness 0.5 | [Video] / [Inference] |
| `MAT_Cardboard` | `#B0855A` | Roughness 0.85 | [Inference] |
| `MAT_FW_Black/Pink/Blue/Red/Gold` | `#151515` / `#FF2D95` / `#1565C0` / `#D32F2F` / `#D4A017` | Roughness 0.5 | [Video, Farbwerte Inference] |
| `MAT_Brand_Green` / `MAT_Brand_Orange` / `MAT_Sign_Emissive` | `#2E7D32` / `#FF8F00` / Emission weiß 5 | — | fiktiv |
| `MAT_Poster` | bunte Fläche | Roughness 0.5 | fiktiv |
| `MAT_Asphalt` / `MAT_Line_White` / `MAT_Concrete` | `#2B2B2B` (Roughness 0.3) / `#E0E0E0` / `#9A9A9A` | — | [Inference] |

---

## 10. Licht, Umgebung, Kameras

| Objekt | Typ | Werte | Grundlage |
|---|---|---|---|
| `LIGHT_Spot_##` | Spot nach unten, Raster 3 × 3 m auf z = 4.45 im Verkaufsraum | 4000–5000 K, Winkel 90°, ~60 W | LED-Spots [Q4]; Raster [Inference] |
| `LIGHT_Produce_##` | Spots warmweiß über Obst/Backstation | 3000 K | [Inference] |
| `LIGHT_Cooler_##` | Emission in Kühl-/TK-Modulen | Strength 3, kühlweiß | [Inference] |
| `LIGHT_Lamp_##` | Spot an jedem `EXT_Lamp` | 3000 K, ~800 W, 100° | [Video 0:44] |
| `LIGHT_Portal` | 4 Downlights in der Portal-Unterseite | 4000 K | [Inference] |
| World | Nacht `#05070D`, Stärke 0.3 (Variante Tag: HDRI/Sky Texture) | — | [Video] Nacht |
| World Volume | Principled Volume, Density 0.015–0.03 (optional) | Nebel | [Video 0:40–0:58] |

Kameras: `CAM_Top` (orthografisch über dem Gebäude), `CAM_Front` (Parkplatz bei (20, -30, 1.7), Blick auf Front und Portal), `CAM_Entrance_Inside` (bei (5, 3, 1.7), Blick in den Feuerwerk-Bereich), `CAM_Aisle` (bei (20, 27, 1.7), Blick durch die Längsregale nach vorn).

---

## 11. Skript-Gliederung und Export

```
clear_scene(); make_collections(); mats = make_materials()
build_shell(mats)          # 2 + 4: Bodenplatte, Wände, Pultdach, Decke
build_facade(mats)         # 4: Glas, Profile, Paneele, Portal, Leuchtwürfel, Oberlichter, PV
build_entrance(mats)       # 5
build_fireworks(mats)      # 6
build_sales_floor(mats)    # 7: Obst, Backstation, Längsregale, Kopfgondeln, Kühl, TK, Kassen
build_backroom(mats)       # 7
build_exterior(mats)       # 8: Parkplatz, Wagenunterstand, Wagen, Laternen, Mast, Autos
setup_lights_world(); add_cameras()
save_blend("assets/levels/sparfix.blend"); render_previews("renders/"); export_glb("assets/levels/sparfix.glb")
```
- Meshes über `bpy.data` bauen statt vieler `bpy.ops`-Aufrufe. **[Inference]**
- Das Pultdach als Mesh mit 8 Eckpunkten bauen (vorne z 6.0, hinten z 5.0).
- Skalierung vor dem Export anwenden. Export: `bpy.ops.export_scene.gltf(filepath=..., export_format='GLB')`.
- Blender-Version oben im Skript festhalten. **[Unverified]:** welche Version installiert ist.

## 12. Abnahme
- [ ] Skript läuft fehlerfrei. Kein Lidl-Name und kein Logo, nur „SPARFIX“.
- [ ] Außen: 63 × 31 m, Pultdach, 7 m Portal, Glasfront mit dunklen Profilen, Alu-Paneele, Parkplatz, Wagenunterstand.
- [ ] Innen: Feuerwerk-Bereich gleich hinter dem Windfang, Obst/Backstation links, Längsregale, Kühlwand hinten, TK-Gasse zu den Kassen.
- [ ] `.blend`, `.glb` und 4 Kontrollrenders liegen vor.
