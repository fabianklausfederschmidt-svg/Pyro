# Regalplan SPARFIX: wo steht was (Stand 07.12.2026, Version 4, ENTWURF)

Gilt verbindlich für alle Blender-Dateien. **Marktgröße und alle Möbel-Positionen stehen in `docs/blender-grundriss-v4.md`.** Grundlage ist ein Lidl-Grundriss, den Fabian geschickt hat (Karte ohne Maße). Version 3 (nach Video) ist ersetzt.

**ENTWURF:** Fünf Punkte sind noch bei Fabian angefragt: Lage des Ausgangs, Feuerwerk-Fläche, Tiefkühl, Backstation/Pfand, Verteilung der Waren. Bis zur Antwort gelten die Vorschläge unten. **Alle Maße und Positionen sind Annahmen [Inference].**

## 1. Abteilungen

| Ort (siehe Grundriss V4) | Abteilung | Module | Datei |
|---|---|---|---|
| Obst-Doppelreihe (10 Stufenregale) + 2 Kopf-Paletten | Obst & Gemüse | | blender-produkte-obst-gemuese.md |
| Backstation (Front) + G0 S (5) | Brot & Backwaren | 5 | blender-produkte-brot.md |
| G3 S | Konserven | 10 | blender-produkte-konserven.md |
| G3 N, Modul 1–7 / 8–10 | Grundnahrung / Suppen, Fix | 7 / 3 | blender-produkte-grundnahrung.md |
| G2 S | Frühstück & Backzutaten | 10 | blender-produkte-fruehstueck.md |
| G2 N | Fertiggerichte trocken | 10 | blender-fertiggerichte.md |
| G1 S | Süßwaren | 10 | blender-produkte-suesses-snacks.md |
| G1 N | Salzige Snacks | 10 | blender-produkte-suesses-snacks.md |
| G0 N | Drogerie | 5 | blender-produkte-drogerie.md |
| Wandregal Front links | Haushalt | 7 | blender-produkte-haushalt.md |
| Wandregal Front rechts, Wandregal hinten, 6 Paletten | Getränke | 10 + 10 | blender-produkte-getraenke.md |
| Kühlwand links (7 Module) | Molkerei, Feinkost & Fisch, Fertiggerichte gekühlt | 7 | blender-produkte-kuehlung.md, blender-fertiggerichte.md |
| Fleisch-Insel Süd / Nord | Frischfleisch / Wurst & Käse | 4 / 4 | blender-produkte-fleisch-wurst.md |
| TK-Schränke an der Rückwand | Tiefkühl | 20 | blender-produkte-tiefkuehl.md |
| Feuerwerk Reihe B, 4 Aufsteller, 3 Truhen | Feuerwerk | | blender-produkte-feuerwerk.md |
| Aktionsblöcke, Wühltische, Kopfregale | Aktionsware | | blender-produkte-aktion.md |
| 5 Kassen, 5 Kassenregale | Kassenware | | blender-produkte-suesses-snacks.md |

## 2. Umrechnung alt (V2) → neu (V4)

Die Gondeln laufen jetzt **quer** (x-Richtung). Seiten heißen S (zeigt nach vorn, −Y) und N (zeigt nach hinten, +Y) statt W und O. Modul 1 liegt am Westende (kleinstes x).

| Abteilung | V2 | V4 | Module V2 → V4 |
|---|---|---|---|
| Brot (Regal) | Gondel 01 W | G0 S | 11 → 5 |
| Konserven | 01 O + 02 W | G3 S | 22 → 10 |
| Grundnahrung | 02 O + 03 W | G3 N, Modul 1–7 | 22 → 7 |
| Suppen, Fix | 04 W Modul 5–11 | G3 N, Modul 8–10 | 7 → 3 |
| Frühstück | 03 O + 04 O | G2 S | 22 → 10 |
| Fertiggerichte trocken | 04 W Modul 1–4 | G2 N | 4 → 10 |
| Süßwaren | 05 W + 05 O | G1 S | 22 → 10 |
| Salzige Snacks | 06 W | G1 N | 11 → 10 |
| Getränke | 06 O + 07 W + 07 O + 6 Paletten | 2 Wandregale + 6 Paletten | 33 → 20 |
| Drogerie | 08 W | G0 N | 11 → 5 |
| Haushalt | 08 O | Wandregal Front links | 11 → 7 |
| Kühlung | Kühlwand 17 Module hinten | Kühlwand 7 Module links + Fleisch-Insel 8 Module | 17 → 15 |
| Tiefkühl | 2 × 18 Schränke (Gasse) | 20 Schränke an der Rückwand | 36 → 20 |
| Feuerwerk | Reihe A (6), Reihe B (4), 3 Truhen, 4 Aufsteller | Reihe B (4), 3 Truhen, 4 Aufsteller | Reihe A entfällt |

## 3. Abweichungen zu bestehenden Dateien (noch nicht angepasst)

- **Gondel-Abteilungen:** meist weniger Module (Tabelle oben). Ware der weggefallenen Module weglassen oder dichter stellen. Fertiggerichte trocken bekommen mehr Platz.
- **Feuerwerk:** `FW_Shelf_Row_A` entfällt, ihre Ware auf Reihe B und die Truhen.
- **Obst:** 10 Stufenregale als Doppelreihe statt 5 an der Wand; die 3 Obst-Inseln entfallen.
- **Brot:** Backstation an der Front, Brötchen-Rondell entfällt.
- **Kühlung:** Fleisch-Kühlmöbel und Wurst & Käse stehen jetzt als Insel, nicht an der Wand.
- **Tiefkühl:** keine Gasse mehr, nur eine Reihe an der Rückwand.
- **Kasse:** 5 Kassen statt 4, lange Seite quer, SB-Kassen entfallen.
- **`blender-einrichtung.md` und `blender-discounter-29-12.md`:** Gebäudemaße und alle Positionen sind durch `blender-grundriss-v4.md` ersetzt. Möbelformen und Materialien gelten weiter.
