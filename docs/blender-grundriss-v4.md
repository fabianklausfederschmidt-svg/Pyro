# AUFTRAG AN DICH (Terminal-Agent)

Diese Datei legt **nur Marktgröße und Anordnung** im Blender-Discounter „SPARFIX“ fest. Vorlage ist ein Lidl-Grundriss (Karte von Fabian). Formen, Maße und Materialien aller Möbel bleiben wie in `docs/blender-einrichtung.md` und `docs/blender-produkte-feuerwerk.md`. Die Waren bleiben wie in den Produktdateien, sie werden nur in andere Regale umgestellt (Abschnitt 6).

1. Gibt es `build_sparfix.py` schon, ersetze dort Gebäudemaße und alle Möbel-Positionen durch die Werte aus dieser Datei. Sonst schreibe `build_layout.py`, das Boden, Wände und alle Möbel als einfache Boxen in Originalgröße in eine leere Szene stellt.
2. Variante wählen: **GANZ** (ganzer Markt) oder **AUSSCHNITT** (nur vorderer Teil, läuft flüssiger, Abschnitt 5). Ohne Vorgabe: GANZ.
3. Ausführen mit `blender --background --python <skript>.py`, `.blend` speichern, 3 Kontrollbilder nach `renders/`: Draufsicht orthografisch; Blick aus dem Windfang (33,5, 2,0, 1,7) nach −X den Frontgang entlang; Blick in den Feuerwerk-Bereich von (2,5, 12,9, 1,7) nach +X.
4. Abnahme in Abschnitt 8 prüfen.

**Regeln:**
- Kein echtes Logo, kein echter Markenname. Schilder zeigen „SPARFIX“ oder neutrale Wörter.
- 1 Einheit = 1 m, Z oben. Ursprung = vordere linke Außenecke. Front mit Eingang und Ausgang bei y = 0, zeigt nach −Y. Wandstärke 0,3, Raumhöhe 4,5.
- Möbel als Linked Duplicates bzw. Collection-Instanzen. Gondelmodul 1,25 m, Gondel 1,0 tief (je Seite 0,5), Kopfregal 1,0 × 0,6, Wandregal = halbe Gondel 0,5 tief.
- **Achtung, neu:** Die Gondeln laufen jetzt **quer (in x-Richtung)**, nicht mehr von vorn nach hinten. Seiten heißen **S** (Front bei Mittellinie − 0,5, zeigt nach −Y) und **N** (Front bei Mittellinie + 0,5, zeigt nach +Y).
- Jede Zone eine Collection: `Z_EINGANG`, `Z_KASSE`, `Z_FRONT`, `Z_KUEHL`, `Z_AKTION`, `Z_FEUERWERK`, `Z_GONDELN`, `Z_HINTEN`.

**Hinweis:** Die Karte zeigt nur die Anordnung, ohne Maße. Alle Zahlen sind **Annahmen**: Die Karte wurde mit den bisherigen Möbelmaßen und 2,6-m-Gängen hochgerechnet. Annahmen darfst du anpassen, solange die Gänge aus Abschnitt 7 frei bleiben.

---

## 1. Marktgröße
- Verkaufsraum innen **x 0,3–42,4, y 0,3–20,3** (42,1 × 20,0 m, ca. 840 m²).
- Gebäude außen 42,7 × 20,6 m. Lager hinter der Rückwand: x 0–42,7, y 20,6–28,6. Lagertür in der Rückwand bei x 34,0–35,6.
- Front: Glasfront von x 0,3 bis 34,0, dann Windfang, dann Ausgang ganz rechts.

## 2. Grundriss (Blick von oben, Front unten)

```
 y=20,3 ┌──────────────────────────────────────────────────────────────┐
        │K│ TK-Schränke x 3,7–19,7     │Wandregal x 21,3–33,8 │Tür│ K5 ═│
        │Ü│ NF-Vorw.  ═G0 (5 Mod)═      ═══════ G1 (10 Mod) ═══    K4 ═│
        │H│ [FW-Truhen]                                             K3 ═│
        │L│ FW Reihe B (Montag) │Food Vorw.│ ═══ G2 (10 Mod) ═══      K2 ═│
        │W│ NF Aktion (Donnerst.)│Food Akt.│ ═══ G3 (10 Mod) ═══      K1 ═│
        │A│ [Pal.] [FRISCHFLEISCH-INSEL]  [O&G Doppelreihe Stufenregale]  ║│
        │N│ ←─────────────── Frontgang ──────────────── [Windfang] Ausg.│
        │D│ Wandregal Haushalt  Backstation  Wandregal Getränke │Eing.│ ↓ │
 y=0    └──────────────────────────────────────────────────────────────┘
         x=0,3                                            x=34   x=39,6 x=42,4
```

Rundlauf: Eingang (Front, x 35,7–37,7) → Windfang → nach links in den Frontgang → an Obst, Fleisch, Kühlwand vorbei → Aktions- und Feuerwerk-Flächen links → Gondelgänge nach rechts → Kassen rechts → Kassen-Ausgangsgang nach vorn → **Ausgang ganz rechts in der Front** (x 40,2–41,8).

---

## 3. Positionen

### 3.1 Zone EINGANG und KASSE
| Möbel | Lage |
|---|---|
| Windfang (Glaswände 2,6 hoch) | x 34,0–39,4, y 0,3–3,8. Außentür in der Front x 35,7–37,7. Innere Tür in der Westwand (x 34,0), y 1,0–3,0 |
| Pfandautomat `FX_Bottle_Return` | in der Ostwand des Windfangs, Front bei x 39,35 nach −X, Mitte y 2,3 |
| Korbständer `FX_Basket` | im Windfang (34,6, 3,45) und (35,2, 3,45) |
| Trennwand Ausgang (Glas, 2,6 hoch) | x 39,4–39,6, y 0,3–4,3 |
| Ausgang (Schiebetür, nur raus) | Front, x 40,2–41,8 |
| Kassen `FX_Checkout` (4,5 × 1,0), **5 Stück, lange Seite in x**, x 35,9–40,4. Band am Westende, Kunde läuft nach +X | Tisch-Mitte y 6,8 / 9,8 / 12,8 / 15,8 / 18,8 (K1 vorn … K5 hinten) |
| Kassengang | je 2,0 m südlich des Tisches (K1-Gang y 4,3–6,3) |
| Kassenregal `FX_Checkout_Rack` (0,4 tief, 1,25 lang) | am Südrand jedes Kassengangs, x 35,9–37,15, Front nach +Y (K1: y 4,3–4,7) |
| Kassennummer-Mast | am Westende jedes Tisches |
| Ausgangsgang hinter den Kassen | x 40,4–42,4, y 4,3–20,3, führt nach vorn zum Ausgang |
| SB-Kassen | **entfallen** (nicht auf der Karte) |
| Einkaufswagen draußen | Reihe vor der Front ab (35,0, −2,5) nach −X, Abstand 0,187 |

### 3.2 Zone FRONT
| Möbel | Lage |
|---|---|
| Wandregal links (halbe Gondel) | 7 Module, x 3,7–12,45, y 0,3–0,8, Front nach +Y |
| Backstation `FX_Bakery` | x 13,0–16,6, y 0,3–1,0, Front nach +Y |
| Wandregal rechts | 10 Module, x 21,3–33,8, y 0,3–0,8, Front nach +Y |
| **Obst & Gemüse**: Doppelreihe `FX_Produce_Tier` Rücken an Rücken | Südreihe 5 Stück x 21,3–33,3, y 3,3–4,6 (Front nach −Y); Nordreihe 5 Stück, y 4,6–5,9 (Front nach +Y) |
| Köpfe der O&G-Reihe: `FX_Promo_Crate_Pallet` (lange Seite in y) | x 20,5–21,3 und 33,3–34,1, y 4,0–5,2 |
| Obst-Inseln | **entfallen** |
| Frontgang | y 0,8–3,3, frei |

### 3.3 Zone KÜHL
| Möbel | Lage |
|---|---|
| Kühlwand `FX_Cooler_Doors` an der linken Wand | 7 Module à 2,5, Rückseite x 0,3, Front x 1,3 nach +X, y 1,0–18,5 (Modul n ab y 1,0 + 2,5 · (n − 1)) |
| **Frischfleisch-Insel** | Südseite 4 × `FX_Cooler_Curved` (Front nach −Y), Nordseite 4 × `FX_Cooler_Doors` (Front nach +Y), Rücken an Rücken. x 8,9–18,9, y 3,3–5,4 |
| Getränke-Paletten (6 Europaletten, lange Seite in x) | 2 Reihen à 3: x 3,7–7,3, y 3,6–4,4 und 4,4–5,2 |
| Tiefkühl `FX_Freezer_Tall` an der Rückwand | 20 Module à 0,8, x 3,7–19,7, Rückseite y 20,3, Front y 19,35 nach −Y |

### 3.4 Zone AKTION (links, auf der Karte „Werbetermin“ und „Vorwochen“)
| Fläche (Karte) | Möbel | Lage |
|---|---|---|
| Non Food Werbetermin Donnerstag | 4 × `FX_Promo_Block` (2,4 × 1,6) | x 3,7–13,3, y 8,5–10,1 |
| Food Aktion Montag/Donnerstag | 2 × `FX_Promo_Block` | x 14,5–19,3, y 8,5–10,1 |
| Food aus den Vorwochen | 2 × `FX_Promo_Table` (lange Seite in x) | x 14,5–18,5, y 12,4–13,4 (2,0 + 2,0) |
| Hängeschild „WOCHEN-HIT“ | über jedem Aktionsblock wie bisher | |

### 3.5 Zone FEUERWERK
| Fläche (Karte) | Möbel | Lage |
|---|---|---|
| Non Food Werbetermin Montag | `FW_Shelf_Row_B` doppelseitig, 4 Module à 2,0 | x 4,3–12,3, y 12,0–13,8. Seiten S und N |
| | 4 × `FW_Display` (0,6 × 0,4) | lila an der Westseite x 3,7–4,3, Mitte y 12,5 und 13,3; gelb an der Ostseite x 12,3–12,9, gleiche y |
| Non Food aus den Vorwochen | 3 × `FW_PromoChest` (2,2 × 0,9) | x 3,7–10,3, y 15,7–16,6 |
| | Hängeschild „SILVESTER“ | (8,3, 14,7, 3,4) |
| | Feuerlöscher | an beiden Enden der Reihe B, z 0,9 |
- `FW_Shelf_Row_A` (einseitig) **entfällt**. Ihre Ware geht auf Reihe B und die Truhen.

### 3.6 Zone GONDELN (laufen in x-Richtung)
| Gondel | Module | x (Module) | Kopfregale | Mittellinie y | Front S / N |
|---|---|---|---|---|---|
| G3 | 10 | 21,3–33,8 | x 20,7–21,3 und 33,8–34,4 | 9,0 | 8,5 / 9,5 |
| G2 | 10 | 21,3–33,8 | wie G3 | 12,6 | 12,1 / 13,1 |
| G1 | 10 | 21,3–33,8 | wie G3 | 16,2 | 15,7 / 16,7 |
| G0 | 5 | 11,6–17,85 | x 11,0–11,6 und 17,85–18,45 | 16,2 | 15,7 / 16,7 |

Modul m einer Gondel beginnt bei x = Startwert + 1,25 · (m − 1). Kopfregale: Front zeigt nach außen (−X bzw. +X).
Rote Hängeschilder `MAT_Price_Offer` 0,8 × 0,02 × 0,4 mit „AUS DEM PROSPEKT“ über den Kopfregalen an der Westseite (x 21,0), Unterkante z 2,6.

### 3.7 Zone HINTEN
| Möbel | Lage |
|---|---|
| Wandregal hinten (halbe Gondel) | 10 Module, x 21,3–33,8, y 19,8–20,3, Front nach −Y |
| Lagertür | Rückwand, x 34,0–35,6 |

---

## 4. Licht
- LED-Lichtlinien `FX_LED_Line` jetzt **in x-Richtung**, z 4,4, über jedem Gang:
  - y 2,05 (Frontgang), x 1,5–34,0
  - y 7,2, 10,8, 14,4, 18,05, je x 2,0–34,4
  - eine Linie in y-Richtung über dem Ausgangsgang hinter den Kassen: x 41,4, y 4,3–20,3
- Über den Kassen je ein Spot über dem Kassierplatz.

## 5. AUSSCHNITT (vorderer Teil, für flüssige Ansicht)
- Nur bauen, was ganz in **y 0,3–15,7** liegt. Bei y = 15,7 eine Rückwand einziehen (0,3 dick). Der Gang hinter G2 bleibt so 2,6 m breit.
- Es bleiben: Eingang, Ausgang, Kassen K1–K3, Frontgang mit Wandregalen und Backstation, Obst, Fleisch-Insel, Kühlwand Module 1–5, Getränke-Paletten, Aktionsflächen, **Feuerwerk Reihe B mit Aufstellern**, Gondeln G3 und G2.
- Es entfallen: G1, G0, Tiefkühl, Wandregal hinten, Kassen K4–K5, Feuerwerk-Truhen.
- Wer die Feuerwerk-Truhen behalten will: statt der 2 Wühltische 2 Truhen auf „Food aus den Vorwochen“ stellen, lange Seite in x, x 14,3–18,7, y 12,4–13,3.
- Größe AUSSCHNITT: 42,1 × 15,4 m, ca. 650 m².

## 6. Welche Ware in welches Regal

| Ort | Abteilung |
|---|---|
| G3 S (zur Obst-Reihe) | Konserven |
| G3 N | Grundnahrung, letzte 3 Module Suppen/Fix |
| G2 S | Frühstück & Backzutaten |
| G2 N | Fertiggerichte (trocken) |
| G1 S | Süßwaren |
| G1 N | Salzige Snacks |
| G0 S | Brot & Backwaren (abgepackt) |
| G0 N | Drogerie |
| Wandregal Front links | Haushalt |
| Wandregal Front rechts | Getränke (Wasser, Saft, Limo) |
| Wandregal hinten | Getränke (Bier, Wein, Sekt, Spirituosen) |
| Getränke-Paletten | Getränke (Kisten, Sixpacks) |
| Kühlwand 1–2 / 3 / 4–5 / 6–7 (von vorn) | Molkerei / Feinkost & Fisch / Fertiggerichte gekühlt / Molkerei Rest (Käse am Stück, Butter) |
| Fleisch-Insel Süd | Frischfleisch |
| Fleisch-Insel Nord | Wurst & Käse |
| Tiefkühl-Schränke | Tiefkühl |
| Obst-Doppelreihe, Köpfe | Obst & Gemüse |
| Backstation | Brot & Backwaren (frisch) |
| Feuerwerk-Flächen | Feuerwerk |
| Aktionsblöcke, Wühltische, Kopfregale | Aktionsware |
| Kassenregale, Kassentische | Kassenware |

## 7. Freie Wege (Bounding-Box-Prüfung)
| Weg | Lage |
|---|---|
| Frontgang | y 1,0–3,3, x 1,3–34,0 |
| Gang Kühlwand ↔ Paletten/Aktion/Feuerwerk | x 1,3–3,7, y 1,0–19,35 |
| Gänge zwischen den Gondelreihen | y 5,9–8,5 / 9,5–12,1 / 13,1–15,7 / 16,7–19,35 (rechts bis zur Rückwand-Regal-Front 19,8) |
| Warteraum vor den Kassen | x 34,4–35,9, y 4,3–19,8 |
| Kassengänge | je 2,0 m (am Kassenregal 1,6 m) |
| Ausgangsgang | x 39,6–42,4, y 0,3–4,3 und x 40,4–42,4, y 4,3–20,3 |

## 8. Abnahme
- [ ] Verkaufsraum 42,1 × 20,0 m (AUSSCHNITT 42,1 × 15,4 m).
- [ ] Eingang in der Front rechts, Ausgang ganz rechts außen in der Front, Kassen rechts mit Band nach Westen.
- [ ] Gondeln laufen quer (x-Richtung), 2,6-m-Gänge.
- [ ] Kühlwand an der linken Wand, Fleisch-Insel und Obst-Doppelreihe vorn, Aktionsflächen und Feuerwerk links.
- [ ] Keine Überschneidung mit den Wegen aus Abschnitt 7 (Ergebnis in der Konsole).
- [ ] Kein echtes Logo oder Markenname. 3 Kontrollbilder liegen vor.
