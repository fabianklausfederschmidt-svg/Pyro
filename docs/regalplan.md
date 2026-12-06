# Regalplan SPARFIX: wo steht was (Stand 06.12.2026, Version 2)

Gilt verbindlich für alle Blender-Dateien (`docs/blender-discounter-29-12.md`, `docs/blender-einrichtung.md`, `docs/blender-fertiggerichte.md`, `docs/blender-produkte-*.md`). Koordinaten in m, Ursprung vordere linke Gebäudeecke, Eingangsfront bei y = 0, Verkaufsraum x 0,3–45,0 und y 0,3–30,7.

Belegt sind nur die Grundregeln aus der Recherche: Obst und Backstation gleich nach dem Eingang, danach Längsregale, Kühlware hinten, Tiefkühlung in hohen Schränken rechts und links am Marktende, durch die man zur Kasse geht, Aktionsware an den Kopfgondeln, breitere Gänge. **Alle Maße und Positionen unten sind Annahmen [Inference].**

## 1. Grundriss

```
 y=30,7 ┌───────────────────────────────────────────────────────────────┐ Wand x=45
        │ KÜHLWAND 01–17 (x 1,0–43,5, Front y 29,6), Fleisch x 26–33,5   │
        │  Back-  ←──────── hinterer Quergang y 26,95–29,6 ─────────→ Tür│
        │  stat.  ═Kopfregale hinten y 26,35–26,95═            TK  TK    │
        │ (Ro)    ║01║02║03║04║05║06║07║08║   Getränke-     ┃W┃ ┃O┃    │
        │ OBST    ║  ║  ║  ║  ║  ║  ║  ║  ║   Paletten +    ┃ ┃ ┃ ┃    │
        │ Stufen- ║  ║  ║  ║  ║  ║  ║  ║  ║   Wühltische    ┃ ┃ ┃ ┃    │
        │ regale  ║  ║  ║  ║  ║  ║  ║  ║  ║   an TK-Rücks.  ┃ ┃ ┃ ┃    │
        │ Inseln  ═Kopfregale vorn y 12,0–12,6═              TK-Gasse    │
        │  ↑      ←──────── vorderer Quergang y 9,0–12,0 ───────→  ↓     │
        │  │ Gang │ FW Reihe A (Front −Y) │ AKTION │  Warteraum Kassen   │
        │  │ x2–  │ FW Reihe B            │ Blöcke │ K1  K2  K3  K4  SB  │
        │  │ 8,5  │ FW Truhen an der Front│ Wühlt. │                     │
 y=0    └──┴Windfang┴────────────────────────────────────┴Ausg.┴─────────┘
         x=2      x=8                                    x=37,4–38,6
```

Rundlauf: Eingang (Windfang x 2–8) → Gang nach Norden (x 2–8,5), rechts davon der Feuerwerk-Bereich → Obst/Gemüse links mit Backstation → Gänge zwischen den Gondeln → hinterer Quergang an der Kühlwand → Tiefkühl-Gasse nach Süden → Warteraum → Kassen → Ausgang.

## 2. Maße der Laufwege

| Weg | Lage | lichte Breite |
|---|---|---|
| Eingangsgang | x 2,0–8,5, y 3,7–12,0 | 6,5 m (ein Teil für Korbständer und Saison-Palette) |
| Gang Obst-Stufenregal ↔ Inseln | x 1,6–4,6 | 3,0 m |
| Gang Inseln ↔ Gondel 01 | x 6,2–9,2 | 3,0 m |
| Gänge zwischen den Gondeln | Abstand der Mittellinien 3,6 m | 2,6 m |
| Gang Gondel 08 ↔ Paletten/Wühltische | x 35,4–38,6 | 3,2 m (Hubwagen) |
| Vorderer Quergang | y 9,0–12,0 | 3,0 m |
| Hinterer Quergang | y 26,95–29,6 | 2,65 m, frei von Möbeln |
| Tiefkühl-Gasse | x 40,75–43,75 | 3,0 m |
| Kassengänge | je östlich eines Kassentisches | 2,0 m |

## 3. Möbel-Koordinaten

**Gondeln** `FX_Gondola`: 8 Reihen, je 11 Module à 1,25 m, **y 12,6–26,35**. Modul m beginnt bei y = 12,6 + 1,25 × (m − 1) (Modul 1 = y 12,6–13,85, Modul 11 = y 25,1–26,35). Tiefe 1,0 (je Seite 0,5). W = Front bei Mittellinie − 0,5, zeigt nach −X. O = Front bei Mittellinie + 0,5, zeigt nach +X.

| Gondel | Mittellinie x | Front W | Front O |
|---|---|---|---|
| 01 | 9,7 | 9,2 | 10,2 |
| 02 | 13,3 | 12,8 | 13,8 |
| 03 | 16,9 | 16,4 | 17,4 |
| 04 | 20,5 | 20,0 | 21,0 |
| 05 | 24,1 | 23,6 | 24,6 |
| 06 | 27,7 | 27,2 | 28,2 |
| 07 | 31,3 | 30,8 | 31,8 |
| 08 | 34,9 | 34,4 | 35,4 |

Gangmitten (für Kameras und Lichtlinien): x 7,7 / 11,5 / 15,1 / 18,7 / 22,3 / 25,9 / 29,5 / 33,1 / 37,0.

**Kopfregale** `FX_Endcap` (1,0 × 0,6 × 1,6) an jeder Gondel, x = Mittellinie: vorn y 12,0–12,6 (Front bei y 12,0, zeigt nach −Y), hinten y 26,35–26,95 (Front bei y 26,95, zeigt nach +Y).

**Weitere Möbel:**

| Möbel | Lage |
|---|---|
| Obst-Stufenregale (5 × 2,4) | Rückseite x 0,3, Front x 1,6, y 12,0–24,0 |
| Obst-Inseln (3 × 1,6 × 2,4) | x 4,6–6,2, Mitte y 14 / 18 / 22 |
| Saison-Palette | Mitte (7,4, 10,8), lange Seite in x |
| Backstation (Wandmodul) | x 0,3–1,0, y 25,0–28,6 |
| Brötchen-Rondell Ø 2,4 | Mitte (4,5, 25,5) |
| Kühlwand 01–17 (je 2,5 m) | Rückseite y 30,6, Front y 29,6, Modul n ab x = 1,0 + 2,5 × (n − 1), bis x 43,5 |
| Fleisch-Kühlmöbel (statt Kühlwand 11–13) | x 26,0–33,5 |
| Tiefkühl Reihe West (18 × 0,8) | Rückseite x 39,8, Front x 40,75 (Türen nach +X), y 11,8–26,2 |
| Tiefkühl Reihe Ost (18 × 0,8) | Rückseite x 44,7, Front x 43,75 (Türen nach −X), y 11,8–26,2 |
| Getränke-Paletten (6 Europaletten) | x 38,6–39,8 (lange Seite in x), y 12,6–17,5, an der Rückseite der TK-Reihe West |
| Wühltische (3 × 2,0 × 1,0) | 1 im Aktionsfeld: Mitte (25,25, 1,6), lange Seite in x. 2 an der TK-Rückseite: Mitte (39,3, 20,5) und (39,3, 23,5), lange Seite in y |
| Aktionsblöcke (2 × 2,4 × 1,6) | Aktionsfeld x 22,5–28,0: Mitte (25,25, 4,3) und (25,25, 7,3) |
| Feuerwerk-Bereich | x 9,5–21,5, y 0,6–9,0 (Details in Abschnitt 4) |
| Kassen K1–K4 (je 1,0 × 4,5) | Mittellinie x 29,0 / 32,0 / 35,0 / 38,0, y 2,5–7,0; Kassengang je östlich (z. B. K1-Gang x 29,5–31,5) |
| Kassenregale (Quengelware) | je eins pro Kassengang an der Ostseite, y 5,6–6,85, 0,40 tief (Abschnitt 5) |
| SB-Kassen (4) | x 41,5 / 43,0, y 3,5 / 5,5 |
| Warteraum vor den Kassen | y 7,0–11,8, x 28,0–44,7 |
| Korbständer | (2,6, 4,4) und (7,4, 4,4) |
| Zeitschriftenständer | (0,7, 6,0) an der Seitenverglasung |
| Lagertür | Innenwand x 45,15, y 27,0–28,8 |

## 4. Feuerwerk-Bereich (x 9,5–21,5, y 0,6–9,0)

| Teil | Lage |
|---|---|
| `FW_Shelf_Row_A` einseitig, 6 Module | x 9,5–21,5, Rückseite y 9,0, Front y 8,1, zeigt nach −Y. A1 x 9,5–11,5 … A6 x 19,5–21,5 |
| Gang A/B | y 5,7–8,1 (2,4 m) |
| `FW_Shelf_Row_B` doppelseitig, 4 Module | x 11,5–19,5, y 3,9–5,7, Mitte (15,5, 4,8). B1 x 11,5–13,5 … B4 x 17,5–19,5. BS = Südseite, BN = Nordseite |
| Gang B/Truhen | y 1,5–3,9 (2,4 m) |
| `FW_PromoChest_01..03` | Mitte x 12,8 / 15,5 / 18,2, y 1,05 (y 0,6–1,5), an der Glasfront |
| `FW_Display_01/02` (lila) | (11,0, 4,4) und (11,0, 5,2) an der Westseite von Reihe B |
| `FW_Display_03/04` (gelb) | (20,0, 4,4) und (20,0, 5,2) an der Ostseite von Reihe B |
| Feuerlöscher | an den Stirnseiten von Reihe A: (9,45, 8,55) und (21,55, 8,55) |
| Hängeschild „SILVESTER“ | (15,5, 6,9, 3,4) |

Der Eingangsgang (x 2–8,5) bleibt frei, die Gänge des Feuerwerk-Bereichs öffnen sich nach Westen zum Eingang und nach Osten zum Aktionsfeld.

## 5. Abteilungen

| Ort | Abteilung | Datei |
|---|---|---|
| Stufenregale, Obst-Inseln, Saison-Palette | Obst & Gemüse | blender-produkte-obst-gemuese.md |
| Backstation, Rondell, Gondel 01 W | Brot & Backwaren | blender-produkte-brot.md |
| Gondel 01 O, 02 W | Konserven | blender-produkte-konserven.md |
| Gondel 02 O, 03 W | Grundnahrungsmittel | blender-produkte-grundnahrung.md |
| Gondel 03 O, 04 O | Frühstück & Backzutaten | blender-produkte-fruehstueck.md |
| Gondel 04 W, Modul 1–4 (y 12,6–17,6) | Fertiggerichte | blender-fertiggerichte.md |
| Gondel 04 W, Modul 5–11 (y 17,6–26,35) | Suppen, Brühen, Fix | blender-produkte-grundnahrung.md |
| Gondel 05 W+O | Süßwaren | blender-produkte-suesses-snacks.md |
| Gondel 06 W | Salzige Snacks | blender-produkte-suesses-snacks.md |
| Gondel 06 O, 07 W+O, Getränke-Paletten | Getränke | blender-produkte-getraenke.md |
| Gondel 08 W | Drogerie | blender-produkte-drogerie.md |
| Gondel 08 O | Haushalt | blender-produkte-haushalt.md |
| Kühlwand 01–02 (x 1–6) | Feinkost, Salate | blender-produkte-kuehlung.md |
| Kühlwand 03–04 (x 6–11) | Fisch, Fleischersatz | blender-produkte-kuehlung.md |
| Kühlwand 05–06 (x 11–16) | Fertiggerichte gekühlt | blender-fertiggerichte.md |
| Kühlwand 07–10 (x 16–26) | Molkerei | blender-produkte-kuehlung.md |
| Fleisch-Kühlmöbel (x 26–33,5) | Frischfleisch | blender-produkte-fleisch-wurst.md |
| Kühlwand 14–17 (x 33,5–43,5) | Wurst & Käse | blender-produkte-fleisch-wurst.md |
| Tiefkühl-Reihen West und Ost | Tiefkühl | blender-produkte-tiefkuehl.md |
| Kassenregale K1–K4 und Kassentische | Kassenware | blender-produkte-suesses-snacks.md |
| Aktionsblöcke, Wühltische, Kopfregale | Aktionsware Non-Food | blender-produkte-aktion.md |
| Feuerwerk-Bereich | Feuerwerk | blender-produkte-feuerwerk.md |

## 6. Was gegenüber Version 1 geändert ist

- Feuerwerk-Reihe A lag quer vor dem Eingang (x 3–15) und versperrte den Weg zum Obst. Jetzt läuft ein freier Eingangsgang x 2–8,5, der Feuerwerk-Bereich liegt östlich davon an der Glasfront.
- Zeitschriftenständer (9, 4,5) überlappte eine Aktionstruhe. Neu an der Seitenverglasung.
- Aktionsblöcke bei y 11,5 standen 0,1 m vor den Kopfregalen. Jetzt im eigenen Aktionsfeld zwischen Feuerwerk und Kassen.
- Wühltische bei y 28,0 standen 0,15 m hinter den hinteren Kopfregalen und engten den Gang zur Kühlwand auf 1,1 m ein. Jetzt im Aktionsfeld und an der Rückseite der TK-Reihe West. Der hintere Quergang ist frei.
- Kassen lagen bei x 22–31, die Tiefkühl-Gasse endete bei x 38,5–42,5 vor einem Wandregal. Jetzt endet die Gasse direkt im Warteraum vor den Kassen x 29–38 und den SB-Kassen.
- Wandregal für Kassenware (y 10) versperrte die Gasse. Ersetzt durch Kassenregale an den Kassengängen.
- Tiefkühl-Reihen standen bei x 37,5–43,5 mit 1,5 m totem Raum zur Wand. Jetzt steht die Ost-Reihe an der Wand, die Gasse ist 3,0 m breit, Truhen entfallen.
- Gondeln: Gangbreite 2,2 → 2,6 m (Mittellinien 3,6 m statt 3,2 m), y-Lage 13,0–26,75 → 12,6–26,35, damit vorn 3,0 m und hinten 2,65 m Quergang bleiben.
- Haupt-Bauanleitung hatte abweichende Werte (Gondeln 1,8 m tief, Kopfregale 1,8 × 0,9, TK bei x 38,5/42,5, Kühlwand bis x 44, Kassen bei y 4,5). Alles auf diesen Plan angeglichen.
- Rollcontainer stehen im Lager, nicht mehr im Gang. Lagertür von y 26,1–27,9 auf 27,0–28,8 verschoben (stieß an die TK-Reihe Ost).
