# Blender-Bauanleitung: Discounter-Filiale am 29.12. (Feuerwerks-Verkaufsstart)

> **Für den Terminal-Agenten (Claude Code):** Diese Datei ist eine Bauanleitung. Baue daraus mit einem
> Python-Skript (`bpy`) in Blender eine **fiktive** Discounter-Filiale, wie sie am Morgen des 29.12. aussieht.
> Lies zuerst Abschnitt 1 (Regeln), dann baue nach Abschnitt 4–10 und prüfe am Ende Abschnitt 11.

Stand: 05.12.2026. Kennzeichnung: **[Belegt]** = mit Quelle unten. **[Inference]** = abgeleitete Annahme,
für das Spiel frei änderbar. **[Spieldesign]** = bewusste Entscheidung fürs Spiel, nicht die Realität.

---

## 1. Regeln (verbindlich)

1. **Keine echte Marke.** Kein Lidl-Logo, kein Lidl-Schriftzug, keine Lidl-Farbkombination (Blau/Gelb/Rot),
   keine echten Produktnamen oder Herstellerlogos. Die Filiale heißt im Spiel **„SPARFIX“** (fiktiv).
   Vorbild ist nur der *Typ* „deutscher Discounter“, nicht eine bestimmte Kette.
2. **Einheiten:** 1 Blender-Einheit = 1 Meter. Z zeigt nach oben. Vorderseite (Eingang) zeigt nach **−Y**.
3. **Alles per Skript**, reproduzierbar: ein Skript `tools/blender/build_sparfix.py`, das die Szene von leer
   aufbaut. Kein Handmodellieren, das nicht im Skript steht.
4. **Low-Poly / spieltauglich:** einfache Boxen und Zylinder, wenig Polygone, keine Subdivision.
5. Erfinde keine „echten“ Details. Wo diese Datei [Inference] sagt, ist es eine Annahme.

---

## 2. Realer Kontext: Wie sieht so ein Morgen aus? (mit Quellen)

| Thema | Was belegt ist | Quelle |
|---|---|---|
| Verkaufszeitraum | Kategorie-F2-Feuerwerk nur 29.–31.12., bei Sonntag ab 28.12. 2026 ist der 29.12. ein Dienstag. | [1], [2] |
| Altersnachweis | Raketen und Batterien nur gegen Altersnachweis ab 18. | [2] |
| Präsentation | Feuerwerk steht laut Ratgeberseite „meist auf Paletten in der Aktionsfläche“. (Bildunterschrift zu einem KI-Symbolbild, also nur Textangabe.) | [2] |
| Nicht jede Filiale hat alles | Wegen Lagervorgaben teils eingeschränktes Sortiment oder Nachlieferung während der Verkaufstage. | [2] |
| Öffnungszeit | Im Clip-Bericht stürmen Jugendliche „um 7 Uhr morgens“ in eine Filiale; ein Nutzer: Regale „um 7:01 Uhr bereits leergefegt“. Andere Stimme: Schlange „hundert Meter über den Parkplatz um kurz vor 7 Uhr“. | [3], [4] |
| Schlange | Lange Warteschlangen vor Ladenöffnung, Kälte, Dunkelheit. In einem Vlog: erstmals eine Menschenschlange vor der Filiale. | [3], [4], [6] |
| Drinnen | „kaum durchgekommen“, Regale „binnen kürzester Zeit leergeräumt“; Clips zeigen Mitarbeiter, die Packungen an Kunden verteilen. | [3], [4] |
| Tempo | Vlog: „nach 2 Minuten fast alles ausverkauft“, danach ca. 1 h auf Nachschub gewartet. Anderer Vlog: „nicht lang überlegen, alles rasant weg“. | [5], [6] |
| Kauf-Trend | Verbundfeuerwerke (große Boxen, 2–5 min Brenndauer) besonders gefragt. | [7] |
| Filialgröße (Beispiel) | Ein Neubau mit „rund 1160 Quadratmetern Verkaufsfläche“, „breitere Gänge“. | [8] |

**Wichtig zur Uhrzeit:** Die Quellen nennen eher **7 Uhr** als Öffnung. Die Spielidee sagt **6 Uhr**.
→ **[Spieldesign]** Im Spiel öffnet SPARFIX um 6:00. Das ist eine bewusste Abweichung.

Nicht belegt (weil ich keine Videobilder sehe): genaues Ladenlayout, wo genau die Aktionsfläche liegt,
Absperrungen, Anzahl Kassen. Alles dazu unten ist **[Inference]**.

---

## 3. Atmosphäre fürs Level

- Draußen: dunkel, Winter, kurz vor Öffnung, kalt (Atemwolken optional), nasser Asphalt. **[Belegt: Dunkelheit/Kälte, 3]**
- Parkplatz voll, Schlange zieht sich über den Parkplatz. **[Belegt, 4]**
- Drinnen: helles, flaches Kunstlicht, Gedränge an der Feuerwerksfläche, leere Paletten nach Minuten. **[Inference für Licht]**
- Ein Mitarbeiter mit Rollwagen bringt Nachschub (Nachschub-Event). **[Belegt: Warten auf Nachschub, 5]**

---

## 4. Grundriss und Maße **[Inference, außer markiert]**

Ziel-Verkaufsfläche ca. **1.150 m²** (orientiert an [8]): Innenmaß **46 m × 25 m**.

```
            +Y (hinten: Lager, Kühlregale an der Rückwand)
   ┌──────────────────────────────────────────────────────┐
   │ KÜHL ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ │  y = 23..25
   │                                                      │
   │  ║ ║ ║ ║ ║ ║ ║ ║ ║ ║   Regalgänge (Gondeln, 10 Reihen) │  y = 6..20
   │  ║ ║ ║ ║ ║ ║ ║ ║ ║ ║                ┌─────────────┐  │
   │  ║ ║ ║ ║ ║ ║ ║ ║ ║ ║                │ AKTIONS-    │  │
   │                                     │ FLÄCHE      │  │  ← Feuerwerk auf Paletten
   │  OBST/GEMÜSE  ░░░░░                 │ FEUERWERK   │  │    x = 30..44, y = 8..18
   │                                     └─────────────┘  │
   │  K1  K2  K3  K4  ← Kassen           Wagenbox         │  y = 2..5
   └────┬────────┬────────────────────────────────────────┘  y = 0  (Front, Glas)
        │AUSGANG │ EINGANG (Schiebetür)
        └────────┘
   x = 0                                                x = 46
            −Y (vorne: Parkplatz, Schlange)
```

- Raumhöhe innen: **4,5 m**. Wände 0,3 m dick. Front (y = 0) großteils Glas.
- Eingang: Schiebetür, 2,4 m breit, Mitte bei **x = 8**. Ausgang daneben bei **x = 4** (durch Kassenzone).
- Aktionsfläche Feuerwerk: **x = 30–44, y = 8–18** (offene Fläche, Paletten in Blöcken).
  **[Spieldesign]** Bewusst am anderen Ende vom Eingang, damit man durch den Laden *rennen* muss.
- Gänge zwischen Regalen: **2,2 m**. **[Inference, „breitere Gänge“ laut 8, Zahl ist Annahme]**

---

## 5. Zonen (als leere „Empty“-Objekte + Collections)

| Zone | Collection | Zweck im Spiel |
|---|---|---|
| Parkplatz und Schlange | `ZONE_Outside` | Spawn in der Schlange, Countdown bis 6:00 |
| Windfang/Eingang | `ZONE_Entrance` | Trigger „Türen öffnen“ |
| Wagenbox | `ZONE_Carts` | Einkaufswagen nehmen |
| Regalgänge | `ZONE_Aisles` | Hindernisse, NPC-Wege |
| Aktionsfläche Feuerwerk | `ZONE_Fireworks` | Artikel greifen, Bestand sinkt |
| Kassen | `ZONE_Checkout` | Bezahlen, Altersprüfung |
| Lagertür | `ZONE_Backroom` | Nachschub-Mitarbeiter kommt hier raus |

---

## 6. Objektliste

Maße in Metern (Breite X × Tiefe Y × Höhe Z). Alles **[Inference]**, außer Europalette.

| Objektname (Präfix) | Anzahl | Maße | Bau-Hinweis |
|---|---|---|---|
| `ARCH_Floor` | 1 | 46 × 25 | Plane, Fliesen-Material |
| `ARCH_Wall_*` | 4 | 0,3 dick, 4,5 hoch | Front-Wand mit Glas-Ausschnitt |
| `ARCH_Glass_Front` | 1 | 30 × 0,05 × 3 | Glas-Material, x = 0–30 |
| `ARCH_Door_Slide_L/R` | 2 | 1,2 × 0,05 × 2,4 | zwei Flügel, separat animierbar (öffnen nach ±X) |
| `ARCH_Ceiling` | 1 | 46 × 25 | flach, mit Lichtpanels |
| `SHELF_Gondola_##` | 10 | 12 × 1,0 × 1,8 | Box + 4 Böden (Kanten-Boxen), Reihen parallel zu Y |
| `SHELF_Cooler_##` | 6 | 6 × 1,0 × 2,0 | Rückwand, leicht bläuliches Licht-Emissive |
| `PROD_Box_Generic_##` | viele | 0,3–0,5 Würfel | einfache Kartons auf Böden, per Skript verteilt (Instanzen!) |
| `PAL_Euro_##` | 24 | **1,2 × 0,8 × 0,144** | **[Belegt: Europalette-Normmaß]** Holzpalette aus Brettern |
| `FW_Stack_##` | 24 | 1,2 × 0,8 × 0,8–1,2 | Kartonstapel auf jeder Palette (siehe Abschnitt 7) |
| `FW_Item_Battery_S/M/L` | Instanzen | 0,25 / 0,35 / 0,5 Würfel | „Batterien“ |
| `FW_Item_Compound` | Instanzen | 0,6 × 0,4 × 0,35 | „Verbundfeuerwerk“ (große Box) **[Belegt: Trend, 7]** |
| `FW_Item_Rocketset` | Instanzen | 0,9 × 0,25 × 0,12 | lange flache Packung |
| `FW_Item_Crackers` | Instanzen | 0,3 × 0,2 × 0,1 | kleine Packung |
| `FW_Sign_##` | 4 | 1,5 × 0,02 × 0,6 | Hängeschilder über der Fläche, fiktiver Text „SILVESTER“ |
| `FW_Barrier_##` | 8 | 2,0 × 0,05 × 1,0 | Absperrgitter-Elemente **[Inference]** |
| `CHK_Counter_K#` | 4 | 4,5 × 1,0 × 0,9 | Kassentisch mit Band, Box für Kassenterminal |
| `CHK_Belt_K#` | 4 | 2,5 × 0,5 × 0,02 | dunkles Laufband |
| `CART_Shopping_##` | 20 | 1,0 × 0,55 × 1,0 | Korb (offene Box aus dünnen Wänden) + Griff + 4 Räder; **eine** Quelle, Rest als *Linked Duplicates* |
| `CART_Bay` | 1 | 6 × 2 × 1,1 | Wagenbox mit Geländer, bei x = 12–18, y = 1–3 |
| `TROLLEY_Restock` | 1 | 1,2 × 0,8 × 1,2 | Rollwagen für Nachschub, bei `ZONE_Backroom` |
| `EXT_Parking` | 1 | 60 × 30 | Asphalt-Plane vor der Front (y = −30..0) |
| `EXT_ParkLines_##` | ~30 | 0,1 × 5,0 | weiße Linien |
| `EXT_Lamp_##` | 6 | Mast 6 m | Laterne mit Punktlicht |
| `EXT_Sign_Store` | 1 | 6 × 0,3 × 1,5 | Schild über Eingang, Text „SPARFIX“ (fiktiv) |
| `EXT_Car_Placeholder_##` | 15 | 4,4 × 1,8 × 1,5 | grobe Auto-Klötze, „Parkplatz voll“ **[Belegt: 4]** |

---

## 7. Feuerwerks-Aktionsfläche im Detail **[Inference / Spieldesign]**

- 24 Paletten in **3 Blöcken à 8** (2 × 4), mit 2,0 m Gang zwischen den Blöcken.
- Jede Palette bekommt eine Custom Property:
  `item_type` (`battery_s` | `battery_m` | `battery_l` | `compound` | `rocketset` | `crackers`),
  `stock` (Ganzzahl, z. B. 12–40), `price_eur` (fiktiver Preis).
- Zwei Varianten jeder Palette erzeugen: `FW_Stack_##` (voll) und `FW_Stack_##_Empty`
  (nur Palette + 1–2 Restkartons). Die Engine schaltet um, wenn `stock` = 0.
  **[Belegt: Regale nach Minuten leer, 3, 5]**
- Hängeschilder über jedem Block, Absperrgitter an der Außenkante.

---

## 8. Materialien, Farben, Licht

**Farbschema (fiktiv, bewusst *nicht* Blau/Gelb/Rot):**

| Material | Farbe (Hex) | Verwendung |
|---|---|---|
| `MAT_Brand_Primary` | `#2E7D32` (Grün) | Schild, Kassen-Akzente |
| `MAT_Brand_Accent` | `#FF8F00` (Orange) | Preisschilder, Feuerwerk-Schilder |
| `MAT_Floor_Tile` | `#BDBDBD` | Boden, leichte Rauheit 0,6 |
| `MAT_Wall` | `#F5F5F5` | Wände |
| `MAT_Shelf_Metal` | `#9E9E9E`, Metallic 0,8 | Regale, Wagen |
| `MAT_Pallet_Wood` | `#C8A26B` | Paletten |
| `MAT_Cardboard` | `#B0855A` | Kartons |
| `MAT_FW_Red/Blue/Black/Gold` | kräftig, je eins | Feuerwerkspackungen (nur Farbe, keine echten Labels) |
| `MAT_Glass` | Transmission 1,0 | Front |
| `MAT_Asphalt_Wet` | `#2B2B2B`, Rauheit 0,25 | Parkplatz |

Nur **Principled BSDF** verwenden (exportiert sauber nach glTF).

**Licht:**
- Innen: Rasterflächen-Lichter (`LIGHT_Panel_##`, Area Light 1,2 × 0,6 m) alle ~4 m an der Decke, kühlweiß (~5000 K).
- Außen: Welt-Hintergrund fast schwarz-blau (`#05070D`), 6 Laternen als Point Lights, warm (~3000 K).
- Licht aus den Glasfronten nach draußen (Innenlicht reicht, Glas-Material).
- **Hinweis:** Lichter werden je nach Engine neu gesetzt. Blender-Licht ist für Vorschau-Renders.

---

## 9. Gameplay-Marker (Empties, für die Engine)

| Name | Ort | Bedeutung |
|---|---|---|
| `SPAWN_Player_Queue` | x = 8, y = −6 | Spieler-Spawn in der Schlange |
| `QUEUE_Point_##` (01–40) | Linie von (8, −2) nach (8, −20), dann am Parkplatz entlang | Plätze für NPCs in der Schlange |
| `TRIGGER_Doors_Open` | x = 8, y = 0 | Türen öffnen um 6:00 **[Spieldesign]** |
| `POI_CartBay` | Mitte `CART_Bay` | Wagen nehmen |
| `POI_Fireworks_Center` | x = 37, y = 13 | Ziel des Ansturms |
| `POI_Checkout_K1..K4` | vor jeder Kasse | Kassen-Warteschlangen |
| `SPAWN_Restock_Worker` | Lagertür hinten rechts | Nachschub-NPC |
| `EXIT_Store` | x = 4, y = −1 | Rausgehen → nächsten Laden wählen |
| `NAV_*` | optional | Wegpunkte für NPCs, falls die Engine kein Navmesh baut |

---

## 10. Skript-Struktur (bpy)

```
tools/blender/build_sparfix.py
  clear_scene()                 # alle Objekte, Meshes, Materialien löschen
  make_collections()            # ZONE_* Collections anlegen
  make_materials() -> dict      # alle MAT_* aus Abschnitt 8
  build_architecture()          # Boden, Wände, Glas, Decke, Türen
  build_shelves()               # 10 Gondeln + Kühlregale + Kartons (Instanzen)
  build_fireworks_area()        # Paletten, Stapel voll/leer, Custom Properties, Schilder
  build_checkout()              # 4 Kassen
  build_carts()                 # 1 Quell-Wagen + 19 linked duplicates in CART_Bay
  build_exterior()              # Parkplatz, Linien, Laternen, Auto-Klötze, Schild
  place_markers()               # Empties aus Abschnitt 9
  setup_lights_world()
  export(path)                  # siehe unten
  if __name__ == "__main__": alles der Reihe nach, dann export()
```

Hinweise für die Umsetzung:
- Ausführen ohne Oberfläche:
  `blender --background --python tools/blender/build_sparfix.py`
- Objekte mit `bpy.data.meshes` / `bpy.data.objects` bauen (schneller und stabiler als viele `bpy.ops`-Aufrufe
  im Hintergrundmodus). **[Inference]**
- Jedes Objekt in die passende `ZONE_*`-Collection linken.
- Transformationen vor dem Export anwenden (Scale = 1).
- Die Blender-Version im Skriptkopf als Kommentar festhalten. Getestet werden muss gegen die
  Version, die Fabian installiert hat. **[Unverified]**: welche Version das ist.

**Export:**
- Primär **glTF 2.0 Binary** (`assets/levels/sparfix_29-12.glb`) über
  `bpy.ops.export_scene.gltf(filepath=..., export_format='GLB', export_extras=True, use_selection=False)`.
  `export_extras=True` nimmt die Custom Properties (`item_type`, `stock`, `price_eur`) mit.
  glTF lässt sich in Godot, Three.js/Phaser-3D-Setups und (mit Importer) Unity laden. **[Inference]**
- Zusätzlich die `.blend` speichern: `assets/levels/sparfix_29-12.blend`.
- FBX nur, falls die Engine-Entscheidung auf Unity fällt.
- Die Engine ist noch offen. Bis dahin glTF.

---

## 11. Abnahme-Checkliste für den Agenten

- [ ] Skript läuft im Hintergrundmodus ohne Fehler durch (Ausgabe zeigen).
- [ ] Kein Lidl-Name, -Logo oder -Farbschema in der Szene. Nur „SPARFIX“.
- [ ] Alle Objekte heißen nach den Präfixen oben und liegen in einer `ZONE_*`-Collection.
- [ ] 24 Paletten mit `item_type`, `stock`, `price_eur`; je eine volle und leere Variante.
- [ ] Alle Marker aus Abschnitt 9 vorhanden.
- [ ] `.glb` exportiert. Nach dem Export einmal neu importieren und die Objektanzahl prüfen.
- [ ] Ein Vorschau-Render von oben (`renders/sparfix_top.png`) und einer vom Eingang (`renders/sparfix_entrance.png`).
- [ ] Ehrlicher Bericht: was gebaut ist, was fehlt, was nicht getestet wurde.

---

## Quellen

1. [§ 22 Abs. 1, 1. SprengV (gesetze-im-internet.de)](https://www.gesetze-im-internet.de/sprengv_1/__22.html), geprüft 05.12.2026.
2. [drohnen.de: Lidl Feuerwerk 2026/2027, Verkaufsstart, Zeiten](https://www.drohnen.de/74573/lidl-oeffnungszeiten-feuerwerksverkauf-2025-2026-zeiten-tipps-nachlieferung/), Stand 03.12.2026 (Ratgeberseite, Sekundärquelle).
3. [echo24: Videos zeigen Kunden-Ansturm bei Lidl, Kaufland und Co.](https://www.echo24.de/verbraucher/start-silvester-feuerwerk-video-kunden-ansturm-lidl-kaufland-rakete-boeller-regal-leer-93489098.html), 29.12.2024.
4. [Schwäbische: „Nur krank“: Szenen aus Lidl-Markt](https://www.schwaebische.de/panorama/nur-krank-szenen-aus-lidl-markt-sorgen-fuer-unverstaendnis-4230063), 02.01.2026.
5. [YouTube: Silvester FEUERWERK EINKAUFSTOUR 2024/25 (PyroHigh)](https://www.youtube.com/watch?v=zG4U5gIeOzk), Untertitel.
6. [YouTube: Einkaufstour 29.12.2022 (Pyro-Kreis Heinsberg)](https://www.youtube.com/watch?v=0-sagGXA17A), Beschreibung.
7. [YouTube: Lange Schlangen für Böller und Raketen (newstime)](https://www.youtube.com/watch?v=IcSw8QPcdX4), Untertitel.
8. [Nordkurier: Lidl in Perleberg hat Neubau eröffnet](https://www.nordkurier.de/regional/prignitz/neubau-ist-fertig-lidl-hat-in-perleberg-wieder-seine-pforten-geoeffnet-4016283).

Weitere Video-Kontexte: `docs/recherche-einkaufstouren.md`.
