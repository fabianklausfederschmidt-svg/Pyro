# Regalplan SPARFIX: wo steht was (Stand 07.12.2026, Version 3)

Gilt verbindlich für alle Blender-Dateien. **Größe des Markts und alle Möbel-Positionen stehen jetzt in `docs/blender-grundriss-v3.md`** (Varianten STANDARD und AUSSCHNITT, Positionen per Formel). Diese Datei sagt, welche Abteilung wo steht, und was sich gegenüber Version 2 geändert hat.

Grundlage: Video MrPyromanager „Feuerwerk EINKAUFSTOUR (Völlige Eskalation) Silvester 2025/2026“, Lidl-Teile (Recherche: `docs/recherche-anordnung-video.md`). Gesehen ist nur die Reihenfolge der Zonen. **Alle Maße und Positionen sind Annahmen [Inference].**

## 1. Grundriss STANDARD (38,5 × 28,0 m Verkaufsraum)

```
 y=28,3 ┌───────────────────────────────────────────────────────────┐
        │ KÜHLWAND 01–15 (Front y 27,2), Fleisch = 10–12             │
        │ ←──────── Kühl-Gang y 24,4–27,2 ──────────────────────→    │
        │    [TK-Insel x 4,3–14,3]   [TK-Insel x 18,3–28,3]          │
        │ ←──────── hinterer Quergang y 20,7–23,3 ─────────── Tür    │
        │ W ║01║02║03║04║05║06║07║08║  Pal.   ┃TK┃   ┃TK┃           │
        │ L ║  ║FW║  ║  ║  ║  ║  ║  ║  Wühl.  ┃W ┃   ┃O ┃  y 10,1–  │
        │   ║  ║  ║  ║  ║  ║  ║  ║  ║         ┃  ┃   ┃  ┃  20,1     │
        │ ═ Kopfregale vorn y 9,5–10,1, rote Hängeschilder ═          │
        │ Back ←──── vorderer Quergang y 6,1–9,5 (Warteraum) ───→     │
        │ stat. Obst-Inseln          Aktion  K1  K2  K3  K4   SB      │
        │ [Windfang] Obst-Stufenregale an der Glasfront  │ │ │ │Ausg. │
 y=0    └───────────────────────────────────────────────────────────┘
         x=0,3  FW = Feuerwerk-Gang x 4,4–7,0                  x=38,8
```

Rundlauf: Windfang → geradeaus in den Feuerwerk-Gang **oder** rechts durchs Obst → Gänge nach hinten → hinterer Quergang, Kühl-Gang → Tiefkühl-Gasse nach vorn → Warteraum → Kasse → Ausgang.

## 2. Abteilungen

| Ort | STANDARD | AUSSCHNITT | Datei |
|---|---|---|---|
| Stufenregale, Obst-Inseln | Obst & Gemüse (5 Stufenregale, 3 Inseln) | 2 Stufenregale, 1 Insel | blender-produkte-obst-gemuese.md |
| Backstation, Wandregal links (WL) | Brot & Backwaren | gleich | blender-produkte-brot.md |
| Gondel 01 W, 02 O | Konserven | nur 01 W | blender-produkte-konserven.md |
| Gondel 01 O + 02 W, Kopfregale 01/02, 4 Aufsteller | Feuerwerk | gleich | blender-produkte-feuerwerk.md |
| Gondel 03 W + O | Grundnahrung | AUSSCHNITT: 02 O | blender-produkte-grundnahrung.md |
| Gondel 04 W + O | Frühstück & Backzutaten | AUSSCHNITT: 03 W | blender-produkte-fruehstueck.md |
| Gondel 05 W, Modul 1–3 | Fertiggerichte | entfällt | blender-fertiggerichte.md |
| Gondel 05 W, Modul 4–8 | Suppen, Brühen, Fix | entfällt | blender-produkte-grundnahrung.md |
| Gondel 05 O + 06 W | Süßwaren | AUSSCHNITT: 03 O | blender-produkte-suesses-snacks.md |
| Gondel 06 O | Salzige Snacks | AUSSCHNITT: 04 W | blender-produkte-suesses-snacks.md |
| Gondel 07 W + O, Getränke-Paletten | Getränke | AUSSCHNITT: 04 O + Paletten | blender-produkte-getraenke.md |
| Gondel 08 W | Drogerie | entfällt | blender-produkte-drogerie.md |
| Gondel 08 O | Haushalt | entfällt | blender-produkte-haushalt.md |
| Kühlwand 01–02 / 03 / 04–05 / 06–09 | Feinkost / Fisch & Fleischersatz / Fertiggerichte gekühlt / Molkerei | 01 Feinkost, 02 Fertig gekühlt, 03–05 Molkerei | blender-produkte-kuehlung.md, blender-fertiggerichte.md |
| Kühlwand 10–12 (Fleisch-Kühlmöbel) | Frischfleisch | 06–07 | blender-produkte-fleisch-wurst.md |
| Kühlwand 13–15 | Wurst & Käse | 08–09 | blender-produkte-fleisch-wurst.md |
| TK-Insel | Eis | gleich | blender-produkte-tiefkuehl.md |
| TK-Reihen West + Ost | Tiefkühl ohne Eis | gleich | blender-produkte-tiefkuehl.md |
| Kassenregale, Kassentische | Kassenware | 2 Kassen | blender-produkte-suesses-snacks.md |
| Kopfregale (außer 01/02), Aktionsblöcke, Wühltische | Aktionsware Non-Food | ohne Aktionsblöcke | blender-produkte-aktion.md |

## 3. Umrechnung alt (V2) → neu (V3)

Gondeln: alt 11 Module y 12,6–26,35, neu 8 Module **y 10,1–20,1**. Modul m alt → Modul m neu für m = 1…8. **Alte Module 9–11 entfallen**: deren Ware auf Modul 1–8 verteilen oder weglassen. Neue Mittellinie Gondel n: x = 3,6 · n + 0,3.

| Abteilung | V2 | V3 STANDARD |
|---|---|---|
| Brot (Regal) | Gondel 01 W | Wandregal links |
| Konserven | 01 O + 02 W | 01 W + 02 O |
| Grundnahrung | 02 O + 03 W | 03 W + 03 O |
| Frühstück | 03 O + 04 O | 04 W + 04 O |
| Fertiggerichte | 04 W Modul 1–4 | 05 W Modul 1–3 |
| Suppen/Fix | 04 W Modul 5–11 | 05 W Modul 4–8 |
| Süßwaren | 05 W + 05 O | 05 O + 06 W |
| Salzige Snacks | 06 W | 06 O |
| Getränke | 06 O + 07 W + 07 O + Paletten | 07 W + 07 O + Paletten |
| Drogerie | 08 W | 08 W |
| Haushalt | 08 O | 08 O |
| Feuerwerk | eigener Bereich x 9,5–21,5 an der Front (Reihe A, Reihe B, 3 Truhen, 4 Aufsteller) | Gondel 01 O + 02 W (16 Module), Kopfregale 01/02, 4 Aufsteller |
| Kühlwand | 17 Module ab x 1,0 | 15 Module ab x 1,1 |

## 4. Abweichungen zu bestehenden Dateien (noch nicht angepasst)

- **Alle Gondel-Abteilungen:** 11 → 8 Module je Seite (−27 % Regalfront). Koordinaten in den Produktdateien (y 12,6–26,35, alte Gondelnummern) gelten nicht mehr, Umrechnung siehe Abschnitt 3.
- **Feuerwerk** (`blender-produkte-feuerwerk.md`): `FW_Shelf_Row_A`, `FW_Shelf_Row_B` und die 3 `FW_PromoChest` entfallen. Ware von dort auf Gondel 01 O + 02 W verteilen (20 m Regalfront statt bisher ca. 28 m plus Truhen). Aufsteller bleiben, neue Lage vor den Kopfregalen 01/02.
- **Getränke:** eine Gondelseite weniger (06 O fällt weg).
- **Obst:** steht nicht mehr an der linken Wand, sondern an der Glasfront, Inseln quer gedreht. Saison-Palette entfällt.
- **Brot:** Brötchen-Rondell entfällt, Backstation an der linken Wand vorn (y 4,3–7,9). Regalware Brot auf das Wandregal links.
- **Kühlung:** Fisch/Fleischersatz 2 → 1 Modul, Wurst & Käse 4 → 3 Module.
- **Tiefkühl:** Eis wandert aus den TK-Schränken in die neue TK-Insel (`FX_Freezer_Chest` ist wieder im Einsatz). TK-Reihen 18 → 13 Module.
- **Aktion:** Wühltisch vorn entfällt (2 statt 3), Aktionsblöcke jetzt x 20,7–22,3.
- **Kasse:** SB-Kassen 4 → 2. Kassenregale an neuer Lage (x 26,4 / 29,4 / 32,4 / 35,4).
- **`blender-einrichtung.md` und `blender-discounter-29-12.md`:** Gebäudemaße (Verkaufsraum 44,7 × 30,4 m) und alle Positionsangaben sind durch `blender-grundriss-v3.md` ersetzt. Möbelformen und Materialien gelten weiter.
