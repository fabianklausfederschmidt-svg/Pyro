# Blender-Bauanleitung: Discounter-Filiale mit Feuerwerk-Verkauf (3D-Nachbau nach Video)

> **Für den Terminal-Agenten:** Schreibe aus dieser Datei ein Python-Skript `tools/blender/build_sparfix.py` (bpy),
> das die Filiale in einer leeren Szene aufbaut. Ausführen mit
> `blender --background --python tools/blender/build_sparfix.py`.
> Alle Positionen stehen in Abschnitt 4–6 als Tabellen und lassen sich direkt in Listen übernehmen.

Kennzeichnung:
- **[Video]** = in den Standbildern des Vorbild-Videos zu sehen (Zeitstempel ungefähr, ±2 s).
- **[Inference]** = Annahme (vor allem alle Maße und Positionen). Darf angepasst werden.

---

## 0. Vorbild

**Video:** [PyroStop: „Unsere Lidl Einkaufstour 2024/2025 … VLOG“](https://www.youtube.com/watch?v=Ag8eSMPFIYI) (4:14 min, aufgenommen am 28.12.2024 laut Beschreibung, Ort nicht genannt).
Angesehen über die YouTube-Vorschaustandbilder (alle 2 s, 320 × 180 px). Das reicht für Möbel, Farben und Reihenfolge, aber nicht für Texte oder Maße.

| Zeit (ca.) | Was zu sehen ist |
|---|---|
| 0:40–0:50 | Nacht, **dichter Nebel**, Straßenlaternen, Werbemast an der Einfahrt |
| 0:48–0:52 | **Einkaufswagen in einer Reihe draußen** vor dem Laden, Metallgitter-Wagen |
| 0:54 | voller Parkplatz, nasser dunkler Asphalt |
| 0:56 | **verglaste Eingangsfront**, innen hell, Schiebetüren |
| 1:00–1:04 | **dunkelgraue Schmutzfangmatte**, **Glas-Windfang mit Metall-Handlauf**, dahinter **helle beige Fliesen** |
| 1:06–1:12 | gleich hinter dem Eingang: **niedrige Aktionstruhe mit gelb-blau bedruckter Front**, darauf Feuerwerkskartons; dahinter **Regal mit Holzoptik-Rückwand**; links **hoher blauer Karton-Aufsteller** |
| 1:12–1:30 | **dunkle Metallregale mit Drahtkörben**, voll mit Feuerwerk |
| 1:30–2:05 | Regale fast leer: **dunkelgraue Böden, schräge Drahtgitter-Einsätze mit Trennstäben, weiße Preisschilder** an den Kanten; **roter Feuerlöscher** an der Regal-Stirnseite (ca. 1:34, 2:02); **gelbe Karton-Displays** |
| 2:00–2:05 | Hauptgang mit Regalen links und rechts, helle Fliesen |

**Nicht im Video zu sehen:** Gesamtgrundriss, Kassen, Kühlregale, Decke. Das ist unten alles [Inference].

---

## 1. Regeln

1. **Keine echte Marke:** kein Lidl-Logo, kein Lidl-Schriftzug, kein Logo-Farbkreis. Schilder tragen den fiktiven Namen **„SPARFIX“**.
2. 1 Blender-Einheit = 1 m, Z nach oben, Eingangsfront zeigt nach **−Y**, Ursprung = linke vordere Innenecke.
3. Low-Poly: Boxen, Zylinder, Drahtgitter als dünne Stäbe (Ø 4 mm) oder Plane mit Alpha-Gittertextur.
4. Gleiche Objekte als **Linked Duplicates** (gemeinsames Mesh), z. B. Wagen, Körbe, Kartons.
5. Nur **Principled BSDF**-Materialien.

---

## 2. Collections

`ARCH` (Gebäude) · `ENTRANCE` (Windfang) · `FIREWORKS` (Feuerwerk-Bereich) · `AISLES` (normale Regale) · `COOLING` · `CHECKOUT` · `CARTS` · `EXTERIOR` · `LIGHTS`

---

## 3. Grundriss **[Inference, außer markiert]**

Innenmaß **46 m (X) × 25 m (Y)**, Höhe **4,5 m** (Größenordnung eines Lidl-Neubaus mit „rund 1160 Quadratmetern Verkaufsfläche“ laut [Nordkurier](https://www.nordkurier.de/regional/prignitz/neubau-ist-fertig-lidl-hat-in-perleberg-wieder-seine-pforten-geoeffnet-4016283)).

```
            +Y
   ┌──────────────────────────────────────────────────────┐ y = 25
   │ KÜHLREGALE an der Rückwand                    [LAGER]│
   │                                                      │
   │          ║ ║ ║ ║ ║ ║ ║ ║   normale Regale            │ y = 8..21
   │ ┌──────────────┐                                     │
   │ │ FEUERWERK    │                                     │ x = 1..15, y = 5..17
   │ └──────────────┘                                     │
   │ [Windfang]            K1  K2  K3  K4                 │ y = 0..5
   └──┬────────┬──────────────────────┬───────┬───────────┘ y = 0 (Glasfront)
      │EINGANG │                      │AUSGANG│
   x = 0                                                x = 46
            −Y: Wagenunterstand, Parkplatz
```

- Feuerwerk-Bereich direkt hinter dem Windfang. **[Video: ca. 1:06, Sekunden nach der Tür. Seite links/rechts: Inference]**
- Gänge 2,2 m breit. **[Inference]**

---

## 4. Gebäude und Eingang (Platzierung)

`loc` = Mittelpunkt der Box (x, y, z), `dim` = Größe (x, y, z). Alles in m.

| Name | Collection | loc | dim | Material | Grundlage |
|---|---|---|---|---|---|
| `ARCH_Floor` | ARCH | (23, 12.5, 0) | (46, 25, 0.02) | `MAT_Floor_Tile` | [Video] Fliesen |
| `ARCH_Ceiling` | ARCH | (23, 12.5, 4.5) | (46, 25, 0.05) | `MAT_Ceiling` | [Inference] |
| `ARCH_Wall_Back` | ARCH | (23, 25.15, 2.25) | (46.6, 0.3, 4.5) | `MAT_Wall` | [Inference] |
| `ARCH_Wall_Left` | ARCH | (-0.15, 12.5, 2.25) | (0.3, 25, 4.5) | `MAT_Wall` | [Inference] |
| `ARCH_Wall_Right` | ARCH | (46.15, 12.5, 2.25) | (0.3, 25, 4.5) | `MAT_Wall` | [Inference] |
| `ARCH_Front_Parapet` | ARCH | (23, -0.15, 3.85) | (46.6, 0.3, 1.3) | `MAT_Wall` | [Inference] Wand über dem Glas |
| `ARCH_Glass_Front` | ARCH | (23, 0, 1.6) | (46, 0.03, 3.2) | `MAT_Glass` | [Video 0:56] |
| `ARCH_Glass_Mullion_##` | ARCH | x = 0, 2, 4 … 46; y = 0; z = 1.6 | (0.08, 0.1, 3.2) | `MAT_Frame_Metal` | [Video] Profile; Abstand Inference |
| `ENT_Door_L` | ENTRANCE | (3.4, -0.05, 1.2) | (1.2, 0.04, 2.4) | `MAT_Glass` | [Video] Schiebetür |
| `ENT_Door_R` | ENTRANCE | (4.6, -0.05, 1.2) | (1.2, 0.04, 2.4) | `MAT_Glass` | [Video] |
| `ENT_Vestibule_Side_L` | ENTRANCE | (2, 1.5, 1.2) | (0.03, 3, 2.4) | `MAT_Glass` | [Video 1:02] Glaswand |
| `ENT_Vestibule_Side_R` | ENTRANCE | (6, 1.5, 1.2) | (0.03, 3, 2.4) | `MAT_Glass` | [Video 1:02] |
| `ENT_Vestibule_Frame_##` | ENTRANCE | Kanten der Glaswände | (0.06, 0.06, 2.4) | `MAT_Frame_Metal` | [Video] |
| `ENT_Handrail` | ENTRANCE | (5.9, 1.5, 1.0) | Rohr Ø 0.04, Länge 2.8 (entlang Y), 3 Pfosten | `MAT_Frame_Metal` | [Video 1:02] |
| `ENT_Mat` | ENTRANCE | (4, 1.5, 0.012) | (4, 3, 0.01) | `MAT_Mat_Dark` | [Video 1:00] |
| `EXT_Sign_Store` | EXTERIOR | (4, -0.2, 3.9) | (5, 0.2, 1.0) | `MAT_Brand_Green` + Text „SPARFIX“ (Text-Objekt, weiß) | fiktiv |

---

## 5. Feuerwerk-Bereich (Platzierung)

### 5.1 Feuerwerk-Regal `FW_Shelf` (Aufbau eines Moduls) **[Video 1:12–2:05; Maße Inference]**

Ein Modul ist **2,0 m breit, 0,9 m tief, 1,6 m hoch**:
- 2 Seitenwangen: Box (0.04, 0.9, 1.6), `MAT_Shelf_DarkMetal`
- Rückwand: Box (2.0, 0.02, 1.5), `MAT_Shelf_WoodBack` (helle Holzoptik)
- Sockel: Box (2.0, 0.9, 0.12), `MAT_Shelf_DarkMetal`
- 3 Böden auf z = 0.12 / 0.62 / 1.12: Box (2.0, 0.85, 0.03), `MAT_Shelf_DarkMetal`
- Auf jedem Boden **3 Drahtkörbe** `FW_Basket` nebeneinander, je (0.64, 0.8, 0.22), **vorne 0,10 m hoch, hinten 0,22 m** (schräg), aus Stäben, `MAT_Shelf_DarkMetal`; je Korb 2 Trennstäbe längs
- Je Korb ein **Preisschild** `FW_PriceTag` (0.10, 0.005, 0.06) an der Bodenvorderkante, `MAT_PriceTag` (weiß)

Doppelregal = zwei Module Rücken an Rücken (gemeinsame Rückwand, Tiefe gesamt 1,8 m). Gänge zwischen den Reihen ca. 1,8–2,3 m.

| Name | loc (Mitte Sockel-Unterkante) | Rotation Z | Module | Grundlage |
|---|---|---|---|---|
| `FW_Shelf_Wall_A` | (5, 16.55, 0) | 180° | 4 nebeneinander (8 m) an der Wand hinter dem Bereich | [Inference] |
| `FW_Shelf_Double_B` | (8, 12.9, 0) | 0° | 3 Doppelmodule (6 m) | [Inference] |
| `FW_Shelf_Double_C` | (8, 8.9, 0) | 0° | 3 Doppelmodule (6 m) | [Inference] |

### 5.2 Weitere Möbel

| Name | loc | dim | Material | Grundlage |
|---|---|---|---|---|
| `FW_PromoChest_01..03` | x = 3.5 / 6 / 8.5, y = 5.8, z = 0.425 | (2.2, 0.9, 0.85) | Korpus `MAT_Promo_Yellow`, Front mit blauen Kreisflächen `MAT_Promo_Blue`, oberer Rand (0.05 hoch) `MAT_Frame_Metal`, oben offene Mulde 0.15 tief | [Video 1:08] Truhe mit bedruckter Front. Schrift fiktiv („GROSSE AUSWAHL“), kein Logo |
| `FW_CardboardDisplay_01..04` | x = 1.2 / 1.2 / 13 / 13.7, y = 6.5 / 8 / 6 / 6, z = 0.8 | (0.6, 0.4, 1.6) | 2× `MAT_Display_Purple`, 2× `MAT_Promo_Yellow` | [Video 1:08 links: blau/lila; 1:30: gelb] |
| `FW_FireExtinguisher_01..02` | an den Stirnseiten von B und C: (4.9, 12.9, 0.9) und (4.9, 8.9, 0.9) | Zylinder Ø 0.15 × 0.55 + Wandhalter | `MAT_Extinguisher_Red` | [Video 1:34, 2:02] |
| `FW_Sign_Hanging` | (8, 11, 3.2) | (2.4, 0.02, 0.6), an 2 Seilen von der Decke | `MAT_Brand_Orange` + Text „SILVESTER“ | [Inference] |

### 5.3 Feuerwerk-Kartons (Deko auf Regalen/Truhen)

Als Linked Duplicates, leicht zufällig gedreht (±5°) und versetzt. Bedruckung nur Farbe, keine echten Labels.

| Name | dim | Farbe | Verteilung | Grundlage |
|---|---|---|---|---|
| `FW_Box_S` | (0.25, 0.25, 0.2) | dunkel mit Neon (`MAT_FW_Black` + Kante `MAT_FW_Pink`) | 2–4 pro Korb | [Video 2:30] dunkle Kartons mit Neonfarben |
| `FW_Box_M` | (0.35, 0.35, 0.25) | `MAT_FW_Blue` / `MAT_FW_Red` | 1–2 pro Korb | [Inference] |
| `FW_Box_L` | (0.6, 0.4, 0.35) | `MAT_FW_Gold` / `MAT_FW_Black` | 3–5 pro Truhe | [Inference] |
| `FW_Rocketset` | (0.9, 0.25, 0.12) | `MAT_FW_Red` | einige auf den Truhen | [Video 1:20] lange Packungen |
| `FW_Fountain` | Zylinder Ø 0.15 × 0.35 | `MAT_FW_Black` + Deckel `MAT_FW_Gold` | Gruppen à 4 | [Video] Zylinder-Artikel |

Optionale zweite Variante „ausverkauft“: nur 0–1 Karton pro Korb. **[Video 1:30–2:05]**

---

## 6. Restlicher Laden (Platzierung) **[alles Inference, nicht im Video]**

| Name | loc | dim / Anzahl | Material |
|---|---|---|---|
| `SHELF_Gondola_01..16` | 8 Doppelreihen ab x = 18, Abstand 3,0 m in X, Mitte y = 14.5, entlang Y ausgerichtet | je (1.8, 12, 1.8), Aufbau wie `FW_Shelf`, aber ohne Drahtkörbe | `MAT_Shelf_DarkMetal` + `MAT_Shelf_WoodBack` |
| `PROD_Box_##` | auf den Gondel-Böden | Kartons 0.3–0.5 m, Linked Duplicates | `MAT_Cardboard` + 4 Akzentfarben |
| `SHELF_Cooler_01..08` | Reihe an der Rückwand, y = 24.4, x = 3 … 38 | je (5, 1.0, 2.0), Glasfront, innen Emissive kühlweiß | `MAT_Cooler_White`, `MAT_Glass` |
| `ARCH_Door_Backroom` | (43, 24.98, 1.1) | (1.8, 0.05, 2.2) | `MAT_Frame_Metal` |
| `CHK_Counter_K1..K4` | x = 22 / 25 / 28 / 31, y = 3, z = 0.45 | je (1.0, 4.5, 0.9), Laufband (0.5, 2.5, 0.02) dunkel, Kassenbox (0.4, 0.4, 0.3) | `MAT_Counter`, `MAT_Belt_Dark` |

---

## 7. Einkaufswagen und Außenbereich

| Name | loc | dim / Anzahl | Material | Grundlage |
|---|---|---|---|---|
| `CART_Shopping` | Quelle bei (0, 0, 0), versteckt | Korb (1.0, 0.55, 0.45) aus Gitterstäben auf z = 0.45–0.9, Griff Rohr in z = 1.0 mit Kunststoffgriff, Fahrgestell, 4 Räder Ø 0.12 | `MAT_Cart_Wire`, Griff `MAT_Cart_Handle` | [Video 0:48, 1:24] Metallgitter-Wagen |
| `CART_Row_01..20` | Reihe ab (-8, -2, 0) nach −X, Abstand 0,30 m (ineinandergeschoben) | 20 Linked Duplicates | — | [Video 0:48] Reihe draußen; Abstand Inference |
| `CART_Inside_01..06` | locker im Feuerwerk-Bereich und Gang verteilt, zufällig gedreht | 6 Linked Duplicates | — | [Video 1:04, 2:00] |
| `EXT_CartShelter` | (-9, -2, 1.2) | Dach (8, 2.5, 0.08) auf 4 Pfosten Ø 0.08, Höhe 2.4 | `MAT_Frame_Metal` | [Inference] |
| `EXT_Parking` | (23, -15, 0) | (70, 30, 0.02) | `MAT_Asphalt_Wet` | [Video 0:54] |
| `EXT_ParkLines_##` | Reihen bei y = -8 und y = -20, alle 2,5 m in X | (0.1, 5, 0.005) | `MAT_Line_White` | [Inference] |
| `EXT_Lamp_01..08` | Raster über dem Parkplatz, y = -6 und -24, x = 0, 15, 30, 45 | Mast Zylinder Ø 0.12 × 6, Kopf Box (0.6, 0.25, 0.15) | `MAT_Frame_Metal` | [Video 0:44] |
| `EXT_Pylon_Sign` | (52, -28, 3.5) | (1.2, 0.4, 7), oben Leuchtkasten mit „SPARFIX“ | `MAT_Brand_Green` | [Video 0:42] Mast vorhanden; Inhalt fiktiv |
| `EXT_Car_##` | 20 Stück auf Parkplätzen, zufällige Farbe | Box (4.4, 1.8, 1.0) + Kabine (2.2, 1.6, 0.5) | `MAT_Car_##` | [Video 0:54] Parkplatz voll |

---

## 8. Materialien

| Material | Base Color | Weitere Werte | Grundlage |
|---|---|---|---|
| `MAT_Floor_Tile` | `#CFC6B8` | Roughness 0.35; optional Fugenraster 0,6 m | [Video] beige, glänzend; Rastermaß Inference |
| `MAT_Wall` | `#EDEDED` | Roughness 0.8 | [Inference] |
| `MAT_Ceiling` | `#F2F2F2` | Roughness 0.9 | [Inference] |
| `MAT_Glass` | `#FFFFFF` | Transmission 1.0, Roughness 0.05 | [Video] |
| `MAT_Frame_Metal` | `#5A5E62` | Metallic 0.8, Roughness 0.4 | [Video] |
| `MAT_Mat_Dark` | `#2A2A2A` | Roughness 0.95 | [Video] |
| `MAT_Shelf_DarkMetal` | `#3A3D40` | Metallic 0.6, Roughness 0.45 | [Video] |
| `MAT_Shelf_WoodBack` | `#C9B08A` | Roughness 0.7 | [Video] helle Holzoptik |
| `MAT_PriceTag` | `#FFFFFF` | Roughness 0.6 | [Video] |
| `MAT_Promo_Yellow` | `#F5D000` | Roughness 0.6 | [Video] |
| `MAT_Promo_Blue` | `#1F3A93` | Roughness 0.6 | [Video] |
| `MAT_Display_Purple` | `#4B2C8F` | Roughness 0.6 | [Video] blau/lila Aufsteller |
| `MAT_Extinguisher_Red` | `#C62828` | Roughness 0.3 | [Video] |
| `MAT_Cart_Wire` | `#B8BCC0` | Metallic 0.9, Roughness 0.3 | [Video] |
| `MAT_Cart_Handle` | `#2F4F8F` | Roughness 0.5 | [Inference] |
| `MAT_Cardboard` | `#B0855A` | Roughness 0.85 | [Inference] |
| `MAT_FW_Black/Pink/Blue/Red/Gold` | `#151515` / `#FF2D95` / `#1565C0` / `#D32F2F` / `#D4A017` | Roughness 0.5 | [Video] bunt/neon; Werte Inference |
| `MAT_Brand_Green` / `MAT_Brand_Orange` | `#2E7D32` / `#FF8F00` | — | fiktive SPARFIX-Farben |
| `MAT_Cooler_White`, `MAT_Counter`, `MAT_Belt_Dark` | `#E8E8E8`, `#9E9E9E`, `#202020` | — | [Inference] |
| `MAT_Asphalt_Wet` | `#2B2B2B` | Roughness 0.2 | [Video] nass |
| `MAT_Line_White` | `#E0E0E0` | Roughness 0.6 | [Inference] |

---

## 9. Licht und Umgebung

| Objekt | Typ | Werte | Grundlage |
|---|---|---|---|
| `LIGHT_Panel_##` | Area, 1.2 × 0.6 m | Raster alle 4 m in X und Y auf z = 4.45, 5000 K, ~150 W je Panel (an Render anpassen) | [Video] hell und gleichmäßig; Raster Inference |
| `LIGHT_Lamp_##` | Spot nach unten, an jedem `EXT_Lamp` | 3000 K, ~800 W, Spot-Winkel 100° | [Video 0:44] warm |
| `LIGHT_Cooler_##` | Emission im Kühlregal | Strength 3, kühlweiß | [Inference] |
| World | Farbe `#05070D`, Stärke 0.3 | Nacht | [Video] |
| World Volume | Principled Volume, Density 0.015–0.03, Farbe hellgrau | dichter Nebel draußen | [Video 0:40–0:58] |

Kameras für Kontrollrenders: `CAM_Top` (über der Mitte, orthografisch), `CAM_Entrance` (draußen bei (4, -10, 1.7), Blick auf den Eingang), `CAM_Fireworks` (bei (4, 3, 1.7), Blick in den Feuerwerk-Bereich).

---

## 10. Skript-Gliederung

```
clear_scene()
make_collections()
mats = make_materials()
build_architecture(mats)     # Abschnitt 4
build_entrance(mats)         # Abschnitt 4
build_fireworks(mats)        # Abschnitt 5
build_store_rest(mats)       # Abschnitt 6
build_carts(mats)            # Abschnitt 7
build_exterior(mats)         # Abschnitt 7
setup_lights_world()         # Abschnitt 9
add_cameras()
save_blend("assets/levels/sparfix.blend")
render_previews("renders/")   # top, entrance, fireworks
export_glb("assets/levels/sparfix.glb")
```

- Meshes über `bpy.data` bauen statt vieler `bpy.ops`-Aufrufe (schneller im Hintergrundmodus). **[Inference]**
- Skalierung vor dem Export anwenden.
- Export: `bpy.ops.export_scene.gltf(filepath=..., export_format='GLB')`.
- Die Blender-Version oben im Skript festhalten. **[Unverified]:** welche Version installiert ist.

---

## 11. Abnahme

- [ ] Das Skript läuft ohne Fehler durch.
- [ ] Kein Lidl-Name und kein Logo, nur „SPARFIX“.
- [ ] Feuerwerk steht drinnen, gleich hinter dem Windfang: Metallregale mit schrägen Drahtkörben und Preisschildern, Aktionstruhen mit gelb-blauer Front, Karton-Aufsteller und Feuerlöscher.
- [ ] Wagenreihe draußen, Glasfront, Windfang mit Matte und Handlauf.
- [ ] `.blend`, `.glb` und 3 Kontrollrenders liegen vor.
