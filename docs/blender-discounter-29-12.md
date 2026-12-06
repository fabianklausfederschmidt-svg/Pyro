# Blender-Bauanleitung: Discounter-Filiale am Feuerwerks-Verkaufsstart (nach Video-Vorbild)

> **Für den Terminal-Agenten (Claude Code):** Diese Datei ist eine Bauanleitung. Baue daraus mit einem
> Python-Skript (`bpy`) in Blender die unten beschriebene Filiale am Morgen des Verkaufsstarts.
> Lies zuerst Abschnitt 1 (Regeln), dann baue nach Abschnitt 4–10 und prüfe am Ende Abschnitt 11.

Stand: 06.12.2026. Kennzeichnung:
- **[Video]** = in den Standbildern des Vorbild-Videos zu sehen (Zeitstempel ungefähr, ±2 s).
- **[Quelle]** = aus einem Artikel oder Gesetz (Liste unten).
- **[Inference]** = meine Annahme, z. B. alle Maße. Für das Spiel frei änderbar.
- **[Spieldesign]** = bewusste Entscheidung fürs Spiel, nicht die Realität.

---

## 0. Vorbild: genau dieser Laden

**Video:** [„Unsere Lidl Einkaufstour 2024/2025 … Silvester Feuerwerk Einkaufstour VLOG“ (Kanal PyroStop)](https://www.youtube.com/watch?v=Ag8eSMPFIYI),
4:14 min. Laut Beschreibung am **28.12.** bei Lidl eingekauft (2024 war der 29.12. ein Sonntag, daher Start am 28.).
Der Ort der Filiale wird nicht genannt. Ich rate ihn nicht.

**Wie ich das Video „gesehen“ habe:** über die Vorschau-Standbilder von YouTube (ein Bild alle 2 s, 320 × 180 Pixel).
Das ist grob. Kleine Details, Texte und genaue Maße kann ich daraus nicht ablesen.
Eine Kassenzone ist im Video nicht zu sehen (nur ein Kassenbon, ca. 2:08).

**Was das Video zeigt, kurz:**
| Zeit (ca.) | Szene |
|---|---|
| 0:40–0:50 | Anfahrt im Dunkeln mit **dichtem Nebel**, Straßenlaternen, Preis-/Logo-Mast an der Straße |
| 0:48–0:52 | **Einkaufswagen-Reihe draußen** vor dem Laden, Metallgitter-Wagen, Leute stehen dazwischen |
| 0:54–0:58 | Parkplatz voll mit Autos, nasser dunkler Asphalt, Laternen im Nebel |
| 0:56–1:00 | **Menschentraube vor der verglasten Eingangsfront**, Licht von innen, Schiebetüren |
| 1:00–1:04 | Durch die Tür: **dunkelgraue Schmutzfangmatte**, Glas-Windfang mit Metallgeländer, dahinter **helle beige Bodenfliesen** |
| 1:04–1:06 | Gleich nach dem Eingang: Einkaufswagen stehen im Gang, Regal mit Getränken/Waren |
| 1:06–1:12 | **Feuerwerk drinnen**: niedrige Aktionstruhe mit bedruckter gelb-blauer Front, darauf Feuerwerkskartons; dahinter Regal mit Holzoptik-Rückwand; links ein hoher blauer Karton-Aufsteller |
| 1:12–1:30 | Leute greifen Kartons aus **dunklen Metallregalen mit Drahtkörben**, Feuerwerk landet im Wagen, Gedränge mit Wagen im Gang |
| 1:30–2:05 | **Regale fast leer**: dunkelgraue Metallböden, schräge Drahtgitter-Einsätze, weiße Preisschilder an den Kanten; **roter Feuerlöscher** an der Regal-Stirnseite; gelbe Karton-Displays |
| 2:00–2:05 | Hauptgang: Leute mit Wagen, helle Fliesen, Regale links und rechts |

**Das heißt fürs Level:** Das Feuerwerk steht **drinnen in Regalen und Aktionsmöbeln, nahe am Eingang**.
Es steht nicht draußen und nicht nur auf Paletten. Die Einkaufswagen holt man **draußen vor dem Eingang**. **[Video]**

---

## 1. Regeln (verbindlich)

1. **Keine echte Marke.** Kein Lidl-Logo, kein Lidl-Schriftzug, keine Lidl-Farbkombination (Blau/Gelb/Rot im Logo-Stil),
   keine echten Produktnamen oder Herstellerlogos. Die Filiale heißt im Spiel **„SPARFIX“** (fiktiv).
   Aufbau, Möbel und Stimmung sollen dem Video entsprechen, Namen und Logos nicht.
2. **Einheiten:** 1 Blender-Einheit = 1 Meter. Z zeigt nach oben. Eingangsfront zeigt nach **−Y**.
3. **Alles per Skript**, reproduzierbar: `tools/blender/build_sparfix.py` baut die Szene von leer auf.
4. **Low-Poly / spieltauglich:** Boxen, Zylinder, einfache Drahtgitter als dünne Stäbe oder Alpha-Textur.
5. Nichts erfinden, was hier als [Video] steht. Alles mit [Inference] darf angepasst werden.

---

## 2. Realer Kontext (Quellen)

| Thema | Inhalt | Quelle |
|---|---|---|
| Verkaufszeitraum | F2-Feuerwerk nur 29.–31.12., bei Sonntag ab 28.12. 2026: Start Dienstag, 29.12. | [1], [2] |
| Altersnachweis | Raketen und Batterien nur ab 18 mit Nachweis | [2] |
| Öffnung | Berichte nennen Ansturm „um 7 Uhr morgens“, Regale „um 7:01 Uhr“ leer | [3] |
| Schlange | „hundert Meter über den Parkplatz um kurz vor 7 Uhr“, drinnen „kaum durchgekommen“ | [4] |
| Tempo | Anderer Vlog: „nach 2 Minuten fast alles ausverkauft“, dann Warten auf Nachschub | [5] |

**[Spieldesign]** Im Spiel öffnet SPARFIX um **6:00** statt um 7:00, wie in der Spielidee festgelegt.

---

## 3. Atmosphäre (aus dem Video)

- Draußen: **Nacht, dichter Nebel**, orange Laternen mit Lichthof, nasser Asphalt, viele Autos. **[Video 0:40–0:58]**
  → In Blender: Volumetric-Nebel (World Volume, geringe Dichte) für Renders. In der Engine Fog neu setzen.
- Eingangsfront hell erleuchtet, Glas, davor Menschentraube. **[Video 0:56]**
- Drinnen: helles, gleichmäßiges Kunstlicht, beige Fliesen, Gedränge mit Wagen, Regale leeren sich schnell. **[Video 1:06–2:05]**

---

## 4. Grundriss und Maße

Alle Maße sind **[Inference]**. Das Video zeigt keinen Gesamtgrundriss.
Größenordnung angelehnt an einen Lidl-Neubau mit „rund 1160 Quadratmetern Verkaufsfläche“ [6]. Innenmaß **46 m × 25 m**.

```
            +Y (hinten: Kühlregale an der Rückwand, Lagertür)
   ┌──────────────────────────────────────────────────────┐ y = 25
   │ KÜHL ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  [LAGER]│
   │                                                      │
   │        ║ ║ ║ ║ ║ ║ ║ ║    normale Regalgänge          │ y = 8..21
   │        ║ ║ ║ ║ ║ ║ ║ ║                                │
   │ ┌──────────────┐                                     │
   │ │ PYRO-ZONE    │  ← Feuerwerk-Regale + Aktionstruhen  │ x = 1..15, y = 5..14
   │ │ (Gang 1)     │    direkt hinter dem Eingang         │
   │ └──────────────┘                                     │
   │  [Windfang]          K1  K2  K3  K4  ← Kassen         │ y = 1..5
   └──┬────────┬──────────────────────┬───────┬───────────┘ y = 0 (Glasfront)
      │EINGANG │                      │AUSGANG│
      └────────┘                      └───────┘
   x = 0                                                x = 46
            −Y (vorne: Wagenunterstand, Parkplatz, Schlange)
```

- Raumhöhe innen **4,5 m**, Wände 0,3 m. Front (y = 0) auf ganzer Länge Glas mit Metallrahmen. **[Video: Glasfront 0:56; Länge Inference]**
- **Eingang** links bei **x = 4** (Schiebetür, 2,4 m breit), dahinter ein **Windfang** 4 × 3 m mit Glaswänden,
  Metall-Handlauf und **dunkelgrauer Schmutzfangmatte** auf dem ganzen Windfang-Boden. **[Video 1:02–1:06; Maße Inference]**
- **Pyro-Zone** gleich nach dem Windfang (x = 1–15, y = 5–14). **[Video: Feuerwerk ab ca. 1:06, also Sekunden nach der Tür; Lage links/rechts Inference]**
- Kassen vorne rechts vom Eingang, Ausgang rechts davon (x = 30). **[Inference, Kassen im Video nicht zu sehen]**
- Gänge **2,2 m** breit. Im Video passen zwei Wagen knapp aneinander vorbei. **[Inference aus Video 2:00]**

---

## 5. Zonen (Collections + Empties)

| Zone | Collection | Inhalt |
|---|---|---|
| Parkplatz/Schlange | `ZONE_Outside` | Parkplatz, Autos, Laternen, Wagenunterstand, Schlange |
| Windfang | `ZONE_Entrance` | Schiebetür, Glaswände, Matte, Handlauf |
| Pyro-Zone | `ZONE_Fireworks` | Feuerwerk-Regale, Aktionstruhen, Karton-Aufsteller, Feuerlöscher |
| Regalgänge | `ZONE_Aisles` | normale Gondeln mit Waren |
| Kühlwand | `ZONE_Cooling` | Kühlregale hinten |
| Kassen | `ZONE_Checkout` | 4 Kassen |
| Lager | `ZONE_Backroom` | Lagertür, Nachschub-Rollwagen |

---

## 6. Objektliste

Maße in Metern (X × Y × Z). Maße **[Inference]**, Aussehen wie angegeben.

### Außen
| Name | Anz. | Maße | Aussehen |
|---|---|---|---|
| `EXT_Parking` | 1 | 60 × 30 | dunkler nasser Asphalt **[Video 0:54]** |
| `EXT_ParkLines_##` | ~30 | 0,1 × 5 | weiße Linien |
| `EXT_Lamp_##` | 8 | Mast 6 m | Laterne, warmes Licht **[Video 0:44]** |
| `EXT_Pylon_Sign` | 1 | 1,2 × 0,4 × 7 | Werbemast an der Einfahrt, Text „SPARFIX“ **[Video 0:42: Mast vorhanden; Inhalt fiktiv]** |
| `EXT_Car_Placeholder_##` | 20 | 4,4 × 1,8 × 1,5 | Auto-Klötze, Parkplatz voll **[Video 0:54]** |
| `EXT_CartShelter` | 1 | 8 × 2,5 × 2,4 | Wagenunterstand mit Dach links neben dem Eingang, Wagen in Reihe **[Video 0:48: Wagenreihe draußen; Dach Inference]** |
| `EXT_Sign_Store` | 1 | 6 × 0,3 × 1,5 | Leuchtschild über dem Eingang, „SPARFIX“ |

### Eingang
| Name | Anz. | Maße | Aussehen |
|---|---|---|---|
| `ARCH_Glass_Front` | 1 | 46 × 0,05 × 3,2 | Glas mit dunkelgrauen Metallprofilen alle 2 m **[Video 0:56]** |
| `ENT_Door_Slide_L/R` | 2 | 1,2 × 0,05 × 2,4 | Schiebetür-Flügel, öffnen nach ±X |
| `ENT_Vestibule_Glass_##` | 3 | 4 × 0,05 × 2,4 | Windfang-Glaswände **[Video 1:04: Glas + Metallrahmen]** |
| `ENT_Handrail` | 1 | 3,5 × 0,05 × 1,0 | Metall-Handlauf am Windfang **[Video 1:04]** |
| `ENT_Mat` | 1 | 4 × 3 × 0,01 | dunkelgraue Rippen-Schmutzfangmatte **[Video 1:02]** |

### Pyro-Zone (Kern des Levels)
| Name | Anz. | Maße | Aussehen |
|---|---|---|---|
| `FW_Shelf_##` | 6 | 6 × 0,9 × 1,6 | **dunkelgraues Metallregal**, 3 Böden, **Rückwand in heller Holzoptik**, auf den Böden **schräge Drahtgitter-Körbe mit Trennstäben** **[Video 1:30–2:00]** |
| `FW_Shelf_Basket_##` | je Boden 4 | 1,4 × 0,8 × 0,25 | Drahtkorb, vorne niedriger als hinten (schräg) **[Video 1:36]** |
| `FW_PriceTag_##` | je Korb 1 | 0,12 × 0,01 × 0,07 | **weiße Preisschilder** an der Bodenkante **[Video 1:40]** |
| `FW_PromoChest_##` | 3 | 2,0 × 0,9 × 0,85 | niedrige Aktionstruhe, oben offene Ablage mit grauem Rand, **Front bedruckt (gelb mit blauen Kreisen)**, Text fiktiv z. B. „GROSSE AUSWAHL“ **[Video 1:08: Truhe + bedruckte Front; Wortlaut fiktiv]** |
| `FW_CardboardDisplay_##` | 4 | 0,6 × 0,4 × 1,6 | hoher Karton-Aufsteller, kräftig bedruckt (blau/lila bzw. gelb) **[Video 1:08 links, 1:30]** |
| `FW_FireExtinguisher_##` | 2 | Ø 0,15 × 0,55 | **roter Feuerlöscher** an der Stirnseite der Feuerwerk-Regale **[Video 1:32, 2:02]** |
| `FW_Sign_Hanging` | 1 | 2 × 0,02 × 0,6 | Hängeschild „SILVESTER“ **[Inference]** |

### Feuerwerk-Artikel (Instanzen, fiktive Bedruckung)
| Name | Maße | Hinweis |
|---|---|---|
| `FW_Item_Battery_S/M/L` | 0,25 / 0,35 / 0,5 Würfel | bunte Kartons, im Video viele dunkle Kartons mit Neonfarben **[Video 2:30]** |
| `FW_Item_Compound` | 0,6 × 0,4 × 0,35 | große flache Box |
| `FW_Item_Rocketset` | 0,9 × 0,25 × 0,12 | lange Packung, im Video in den Wagen ragend **[Video 1:20]** |
| `FW_Item_Fountain` | Ø 0,15 × 0,35 | Zylinder (Fontäne/Vulkan) **[Video 2:36: Zylinder-Artikel]** |
| `FW_Item_Crackers` | 0,3 × 0,2 × 0,1 | kleine Packung |

### Innen allgemein
| Name | Anz. | Maße | Aussehen |
|---|---|---|---|
| `ARCH_Floor` | 1 | 46 × 25 | **helle beige-graue Großfliesen** (ca. 0,6 × 0,6), leicht glänzend **[Video 1:04, 2:00; Fliesenmaß Inference]** |
| `SHELF_Gondola_##` | 16 | 10 × 1,0 × 1,8 | normale Warenregale, gleiches Metallgrau, Holzoptik-Rückwand **[Inference: wie Pyro-Regale]** |
| `SHELF_Cooler_##` | 8 | 5 × 1,0 × 2,0 | Kühlregale hinten **[Inference]** |
| `PROD_Box_Generic_##` | viele | 0,3–0,5 | Warenkartons (Instanzen) |
| `CHK_Counter_K#` | 4 | 4,5 × 1,0 × 0,9 | Kassen **[Inference, nicht im Video]** |
| `CART_Shopping_##` | 25 | 1,0 × 0,55 × 1,0 | **Metallgitter-Wagen**, blauer/grauer Griff, 4 Räder **[Video 0:48, 1:24]**; eine Quelle + Linked Duplicates |
| `TROLLEY_Restock` | 1 | 1,2 × 0,8 × 1,2 | Nachschub-Rollwagen **[Inference]** |

---

## 7. Pyro-Zone im Detail

```
   y=14 ┌────────────────────────────────────┐
        │ FW_Shelf_01  FW_Shelf_02  (Rücken an Wand)
        │                                     │
   y=11 │ FW_Shelf_03 ║ FW_Shelf_04 ← Doppelregal (beidseitig)
        │   [Löscher]  ║  [Löscher]          │
    y=8 │ FW_Shelf_05 ║ FW_Shelf_06 ← Doppelregal
        │                                     │
    y=6 │ [Chest_01] [Chest_02] [Chest_03]  [Display ×4]
        └────────────────────────────────────┘
       x=1                                 x=15
        ↑ vom Windfang kommt man hier bei x≈4 an
```
- Anordnung ist **[Inference]**. Aus dem Video belegt sind nur die Möbeltypen und dass sie gleich hinter dem Eingang stehen.
- Jeder Drahtkorb und jede Truhe bekommt Custom Properties:
  `item_type` (`battery_s|battery_m|battery_l|compound|rocketset|fountain|crackers`), `stock` (z. B. 6–30), `price_eur` (fiktiv).
- Für jeden Korb zwei Zustände: voll und `_Empty` (leerer Korb mit Preisschild). Die Engine schaltet bei `stock = 0` um.
  **[Video 1:30–2:05: genau dieser Zustand, leere Drahtkörbe mit Preisschildern]**

---

## 8. Materialien, Farben, Licht

| Material | Farbe (Hex) | Wofür | Grundlage |
|---|---|---|---|
| `MAT_Shelf_DarkMetal` | `#3A3D40`, Metallic 0,6 | Regale, Drahtkörbe | [Video] dunkelgrau |
| `MAT_Shelf_WoodBack` | `#C9B08A` | Regal-Rückwände | [Video] helle Holzoptik |
| `MAT_PriceTag` | `#FFFFFF` | Preisschilder | [Video] |
| `MAT_Floor_Tile` | `#CFC6B8`, Rauheit 0,35 | Boden | [Video] beige-grau, glänzend |
| `MAT_Mat_Dark` | `#2A2A2A` | Schmutzfangmatte | [Video] |
| `MAT_Glass` | Transmission 1,0 | Front, Windfang | [Video] |
| `MAT_Frame_Metal` | `#5A5E62` | Fensterprofile, Handlauf | [Video] |
| `MAT_Promo_Yellow` / `MAT_Promo_Blue` | `#F5D000` / `#1F3A93` | Aktionstruhen-Front, Karton-Displays | [Video] gelb-blaue Druckfront. Nur als Fläche/Muster nutzen, **kein Logo-Kreis im Lidl-Stil** |
| `MAT_Extinguisher_Red` | `#C62828` | Feuerlöscher | [Video] |
| `MAT_Cart_Wire` | `#B8BCC0`, Metallic 0,9 | Einkaufswagen | [Video] |
| `MAT_Brand_Primary` / `Accent` | `#2E7D32` / `#FF8F00` | SPARFIX-Schilder (fiktiv) | [Spieldesign] |
| `MAT_Asphalt_Wet` | `#2B2B2B`, Rauheit 0,2 | Parkplatz | [Video] |

Nur **Principled BSDF** (sauberer glTF-Export).

**Licht:**
- Innen: Area-Lights an der Decke alle ~4 m, kühlweiß ~5000 K, gleichmäßig hell. **[Video: helle, gleichmäßige Ausleuchtung; Raster Inference]**
- Außen: Welt fast schwarz-blau `#05070D`, 8 Laternen als Point/Spot Lights, warm ~3000 K. **[Video]**
- Nebel: World Volume (Principled Volume, Dichte ca. 0,02) nur für Blender-Renders. **[Video: dichter Nebel]**

---

## 9. Gameplay-Marker (Empties)

| Name | Ort | Bedeutung |
|---|---|---|
| `SPAWN_Player_Queue` | x = 4, y = −5 | Spieler-Spawn in der Menschentraube vor der Tür |
| `QUEUE_Point_##` (01–40) | locker verteilt vor der Front, dann über den Parkplatz | NPC-Plätze. Im Video eher **Traube** als ordentliche Reihe **[Video 0:56]** |
| `POI_CartShelter` | Mitte `EXT_CartShelter` | Wagen draußen nehmen |
| `TRIGGER_Doors_Open` | x = 4, y = 0 | Türen öffnen um 6:00 **[Spieldesign]** |
| `POI_Fireworks_Entry` | x = 4, y = 6 | Beginn der Pyro-Zone |
| `POI_Checkout_K1..K4` | vor jeder Kasse | Kassen |
| `SPAWN_Restock_Worker` | Lagertür | Nachschub-NPC |
| `EXIT_Store` | Ausgang x = 30, y = −1 | rausgehen → nächsten Laden wählen |

---

## 10. Skript-Struktur (bpy) und Export

```
tools/blender/build_sparfix.py
  clear_scene()
  make_collections()            # ZONE_* aus Abschnitt 5
  make_materials() -> dict      # Abschnitt 8
  build_architecture()          # Boden, Wände, Decke, Glasfront
  build_entrance()              # Schiebetür, Windfang, Handlauf, Matte
  build_fireworks_zone()        # Regale mit Drahtkörben, Truhen, Displays, Löscher, Artikel, Custom Props, voll/leer
  build_aisles()                # normale Gondeln + Waren-Instanzen, Kühlwand
  build_checkout()
  build_carts()                 # 1 Quellwagen + Linked Duplicates im Wagenunterstand und im Laden
  build_exterior()              # Parkplatz, Laternen, Autos, Mast, Wagenunterstand
  place_markers()
  setup_lights_world()          # inkl. Nebel nur für Render
  export(path)
```

- Ausführen: `blender --background --python tools/blender/build_sparfix.py`
- Mit `bpy.data.meshes` / `bpy.data.objects` bauen statt vieler `bpy.ops`-Aufrufe. **[Inference]**
- Blender-Version oben im Skript als Kommentar festhalten. **[Unverified]** welche Version Fabian nutzt.
- Export: **glTF 2.0 Binary** `assets/levels/sparfix_29-12.glb` mit
  `bpy.ops.export_scene.gltf(filepath=..., export_format='GLB', export_extras=True)`
  (`export_extras` nimmt die Custom Properties mit). Zusätzlich `.blend` speichern. FBX nur bei Unity.
  Die Engine ist noch offen, deshalb erst einmal glTF.

---

## 11. Abnahme-Checkliste

- [ ] Skript läuft im Hintergrundmodus fehlerfrei (Ausgabe zeigen).
- [ ] Kein Lidl-Name, -Logo oder Logo-Farbkreis. Nur „SPARFIX“.
- [ ] Feuerwerk steht **drinnen**, gleich hinter dem Windfang, in dunklen Metallregalen mit Drahtkörben, auf Aktionstruhen und in Karton-Displays.
- [ ] Einkaufswagen stehen draußen im Wagenunterstand.
- [ ] Jeder Korb/jede Truhe hat `item_type`, `stock`, `price_eur` und eine leere Variante.
- [ ] Alle Marker aus Abschnitt 9 sind vorhanden.
- [ ] `.glb` exportiert, neu importiert, Objektanzahl stimmt.
- [ ] Renders: `renders/sparfix_top.png`, `renders/sparfix_entrance.png` (mit Nebel), `renders/sparfix_fireworks.png`.
- [ ] Ehrlicher Bericht, was gebaut, was offen und was ungetestet ist.

---

## Quellen

- **Vorbild-Video:** [PyroStop: Unsere Lidl Einkaufstour 2024/2025 (YouTube)](https://www.youtube.com/watch?v=Ag8eSMPFIYI), angesehen über YouTube-Vorschaubilder am 06.12.2026.
1. [§ 22 Abs. 1, 1. SprengV](https://www.gesetze-im-internet.de/sprengv_1/__22.html)
2. [drohnen.de: Lidl Feuerwerk 2026/2027](https://www.drohnen.de/74573/lidl-oeffnungszeiten-feuerwerksverkauf-2025-2026-zeiten-tipps-nachlieferung/) (Sekundärquelle)
3. [echo24: Videos zeigen Kunden-Ansturm bei Lidl, Kaufland und Co.](https://www.echo24.de/verbraucher/start-silvester-feuerwerk-video-kunden-ansturm-lidl-kaufland-rakete-boeller-regal-leer-93489098.html)
4. [Schwäbische: „Nur krank“: Szenen aus Lidl-Markt](https://www.schwaebische.de/panorama/nur-krank-szenen-aus-lidl-markt-sorgen-fuer-unverstaendnis-4230063)
5. [YouTube: Silvester FEUERWERK EINKAUFSTOUR 2024/25 (PyroHigh)](https://www.youtube.com/watch?v=zG4U5gIeOzk)
6. [Nordkurier: Lidl in Perleberg hat Neubau eröffnet](https://www.nordkurier.de/regional/prignitz/neubau-ist-fertig-lidl-hat-in-perleberg-wieder-seine-pforten-geoeffnet-4016283)

Weitere Video-Kontexte: `docs/recherche-einkaufstouren.md`.
