# AUFTRAG AN DICH (Terminal-Agent)

Diese Datei legt **nur zwei Dinge** neu fest: die **Größe des Marktes** und die **Anordnung der Regale und Möbel** im Blender-Discounter „SPARFIX“. Formen, Maße und Materialien der einzelnen Möbel bleiben wie in `docs/blender-einrichtung.md`. Waren bleiben wie in den Produktdateien.

1. Lies die Datei ganz. Wähle die Variante: **STANDARD** (ganzer Markt) oder **AUSSCHNITT** (kleiner Markt, läuft flüssiger). Ohne Vorgabe: STANDARD.
2. Gibt es `build_sparfix.py` schon, ersetze dort Gebäudemaße und alle Möbel-Positionen durch die Werte aus dieser Datei. Sonst schreibe `build_layout.py`, das Boden, Wände und alle Möbel als einfache Boxen in Originalgröße in eine leere Szene stellt (Möbel-Vorlagen gibt es dann später).
3. Baue die Positionen **aus den Formeln in Abschnitt 2** (Parameter N und G), nicht als feste Liste. Dann gibt es beide Varianten mit demselben Skript.
4. Ausführen mit `blender --background --python <skript>.py`, `.blend` speichern, 3 Kontrollbilder nach `renders/`: Draufsicht orthografisch, Blick vom Windfang (4,3, 2,5, 1,7) nach +Y in den Feuerwerk-Gang, Blick aus dem Feuerwerk-Gang (5,7, Gondel-Ende − 0,6, 1,7) nach −Y.
5. Abnahme in Abschnitt 8 prüfen.

**Regeln:**
- Kein echtes Logo, kein echter Markenname. Schilder zeigen „SPARFIX“ oder neutrale Wörter.
- 1 Einheit = 1 m, Z oben. Ursprung = vordere linke Außenecke des Gebäudes. Eingangsfront bei y = 0, zeigt nach −Y. Wandstärke 0,3. Raumhöhe 4,5.
- Möbel als Linked Duplicates bzw. Collection-Instanzen (wie in `blender-einrichtung.md`). Ein Gondelmodul = 1,25 m.
- Jede Zone (Abschnitt 3) bekommt eine eigene Collection, z. B. `Z_EINGANG`, `Z_OBST`, `Z_GONDELN`, `Z_RECHTS`, `Z_HINTEN`, `Z_KASSE`. So lassen sich Teile ein- und ausblenden.

**Hinweis:** Gesehen sind nur die Reihenfolge und Art der Zonen (siehe Kennzeichen **[gesehen]**). Alle Zahlen sind **Annahmen**, abgeleitet aus dem bisherigen Regalplan und üblichen Gangbreiten. Annahmen darfst du anpassen, solange die Gänge frei bleiben.

---

## 1. Marktgröße

| | STANDARD | AUSSCHNITT |
|---|---|---|
| Parameter N (Anzahl Gondeln) | 8 | 4 |
| Parameter G (Module je Gondel) | 8 | 6 |
| Verkaufsraum innen | x 0,3–38,8, y 0,3–28,3 (38,5 × 28,0 m, ca. 1.080 m²) | x 0,3–24,4, y 0,3–25,8 (24,1 × 25,5 m, ca. 615 m²) |
| Gebäude außen (ohne Lager) | 39,1 × 28,6 m | 24,7 × 26,1 m |
| Lager (hinter der rechten Wand) | x 39,1–51,1, y 0–28,6 | x 24,7–32,7, y 0–26,1 (darf ganz entfallen) |
| Gondel-Regalfront gesamt | 17 Seiten × 10,0 m | 9 Seiten × 7,5 m |

Breite und Tiefe ergeben sich aus N und G:
- Ostfront der letzten Gondel **E = 3,6 · N + 0,8**. STANDARD: E = 29,6. AUSSCHNITT: E = 15,2.
- Rechte Innenwand **x_W = E + 9,2**. Hintere Innenwand **y_W = 18,3 + 1,25 · G**.
- Fassade: Glasfront von x 0,3 bis zum Westrand der ersten Kasse, Rest geschlossene Wand. **[gesehen: Glasfront mit Obst direkt dahinter]**

---

## 2. Grundriss und Formeln

```
 y_W ┌──────────────────────────────────────────────────────────────┐
     │ KÜHLWAND (Glastüren) über die ganze Breite                    │
     │ ←──────────── Kühl-Gang 2,8 m ────────────────────────────→   │
     │      [TK-Insel]          [TK-Insel]                           │
     │ ←──────────── hinterer Quergang 2,6 m ────────────────── Tür  │
     │ W ║01║02║03║04║05║06║07║08║  Pal.  ┃TK┃   ┃TK┃                │
     │ L ║  ║FW║  ║  ║  ║  ║  ║  ║  Wühl. ┃W ┃   ┃O ┃                │
     │   ║  ║  ║  ║  ║  ║  ║  ║  ║        ┃  ┃   ┃  ┃                │
     │ ══Kopfregale mit roten Hängeschildern══      TK-Gasse  ↓       │
     │ Back ←──────── vorderer Quergang (Warteraum) ──────────→       │
     │ stat.  Obst-Inseln         Aktion   K1  K2  K3  K4  SB         │
     │ [Windfang] Obst-Stufenregale an der Glasfront  │  │  │  │Ausg. │
 y=0 └──────────────────────────────────────────────────────────────┘
     x=0,3   FW = Feuerwerk-Gang zwischen Gondel 01 und 02         x_W
```

**Rundlauf [gesehen, Reihenfolge]:** Windfang mit Glastüren und Eingangsschranke → Obst hinter der Glasfront → vorderer Quergang an den Gondelköpfen → Gänge nach hinten → Kühl-Gang mit Glastür-Kühlwand und Truhen-Insel → Kasse mit Band → Ausgang.

**Formeln (alle Maße in m):**

| Größe | Formel | STANDARD | AUSSCHNITT |
|---|---|---|---|
| Mittellinie Gondel n | x_n = 3,6 · n + 0,3 | 3,9 / 7,5 / 11,1 / 14,7 / 18,3 / 21,9 / 25,5 / 29,1 | 3,9 / 7,5 / 11,1 / 14,7 |
| Gondel-Ende hinten | y_G = 10,1 + 1,25 · G | 20,1 | 17,6 |
| Modul m beginnt bei | y = 10,1 + 1,25 · (m − 1) | m = 1…8 | m = 1…6 |
| Kopfregal vorn | y 9,5–10,1 | | |
| Kopfregal hinten | y_G … y_G + 0,6 | 20,1–20,7 | 17,6–18,2 |
| Hinterer Quergang | y_G + 0,6 … y_G + 3,2 | 20,7–23,3 | 18,2–20,8 |
| TK-Insel | y_G + 3,2 … y_G + 4,3 | 23,3–24,4 | 20,8–21,9 |
| Kühl-Gang | y_G + 4,3 … y_G + 7,1 | 24,4–27,2 | 21,9–24,7 |
| Kühlwand Front / Rückseite | y_G + 7,1 / y_G + 8,1 | 27,2 / 28,2 | 24,7 / 25,7 |

---

## 3. Zonen und Positionen

### 3.1 Zone EINGANG (`Z_EINGANG`) – gleich in beiden Varianten
| Möbel | Lage |
|---|---|
| Windfang (Glaswände, 2,6 hoch) | x 1,3–7,3, y 0,3–3,8. Außen-Schiebetür x 3,3–5,3 bei y 0,3, innere Glas-Schiebetür x 3,3–5,3 bei y 3,8 **[gesehen: zwei Glastüren hintereinander]** |
| Eingangsschranke (Schwenkbügel) | direkt hinter der inneren Tür, x 5,3–6,1, y 3,8–4,6 **[gesehen]** |
| Pfandautomat `FX_Bottle_Return` | in der linken Windfang-Wand, Front bei x 1,35 nach +X, Mitte y 2,3 |
| Korbständer `FX_Basket` | (2,3, 4,6) und (6,7, 4,6) |
| Backstation `FX_Bakery` | an der linken Wand, x 0,3–1,0, y 4,3–7,9, Front nach +X |
| Zeitschriftenständer | Rücken an linker Wand, Mitte (0,5, 8,9) |
| Brötchen-Rondell | **entfällt** (kein Platz im Eingangsbereich) |

### 3.2 Zone OBST (`Z_OBST`) – direkt hinter der Glasfront [gesehen]
| Möbel | STANDARD | AUSSCHNITT |
|---|---|---|
| Stufenregal `FX_Produce_Tier` (2,4 breit) | 5 Stück, x 7,3–19,3, Rückseite y 0,4, Front y 1,7 nach +Y | 2 Stück, x 7,3–12,1 |
| Obst-Insel `FX_Produce_Island`, lange Seite in x | 3 Stück, Mitte x 9,7 / 13,3 / 16,9, y 4,2–5,8 | 1 Stück, Mitte x 9,7 |
| Saison-Palette | entfällt (Ware auf Insel 3) | entfällt |

Gang zwischen Stufenregal und Inseln: y 1,7–4,2 (2,5 m).

### 3.3 Zone AKTION (nur STANDARD, `Z_KASSE`)
- 2 Aktionsblöcke `FX_Promo_Block` (2,4 × 1,6, lange Seite in y): x 20,7–22,3, y 0,7–3,1 und 3,5–5,9.
- Wühltisch vorn: **entfällt**.

### 3.4 Vorderer Quergang
- y 6,1–9,5 über die ganze Breite (3,4 m). Östlicher Teil ist zugleich Warteraum vor den Kassen.
- Über jedem vorderen Kopfregal ein **rotes Hängeschild** 0,8 × 0,02 × 0,4 (`MAT_Price_Offer`, weiße Schrift „AUS DEM PROSPEKT“), Unterkante z 2,6. **[gesehen: rote Schilder in einer Reihe über den Gondelköpfen]**

### 3.5 Zone GONDELN (`Z_GONDELN`)
- **Wandregal links (WL):** halbe Gondel (nur eine Seite, Lochblech an der Wand), x 0,3–0,8, y 10,1 … y_G, Front nach +X. **[gesehen: Wandregal an der Seitenwand mit Bildstreifen darüber]**
- **Gondeln 01…N** `FX_Gondola` (1,0 tief): Mittellinie x_n, y 10,1 … y_G. West-Front = x_n − 0,5, Ost-Front = x_n + 0,5. Gänge dazwischen 2,6 m.
- **Kopfregale** `FX_Endcap` vorn und hinten an jeder Gondel (Formel oben).
- **Feuerwerk-Gang = Gang 2** (x 4,4–7,0), zwischen Gondel 01 Ost und Gondel 02 West. Er liegt in Verlängerung des Windfangs: Wer reinkommt, läuft geradeaus hinein. **[gesehen: Feuerwerk in normalen Regalen eines langen Gangs, der auf die Kühlwand zuläuft; Lage neben dem Eingang ist Annahme]**
  - Gondel 01 Ost und 02 West: Rückwand in `MAT_Wood_Light` statt Lochblech **[gesehen: Aktionsregale mit Holz-Rückwand]**.
  - Vor den Kopfregalen 01 und 02 je 2 `FW_Display` (0,6 × 0,4), Rückseite an y 9,5: Gondel 01 Mitte x 3,6 und 4,2 (lila), Gondel 02 Mitte x 7,2 und 7,8 (gelb).
  - Hängeschild „SILVESTER“ bei (5,7, 9,8, 3,4).
  - Die früheren Feuerwerk-Möbel `FW_Shelf_Row_A`, `FW_Shelf_Row_B` und `FW_PromoChest` **entfallen**.

### 3.6 Zone RECHTS (`Z_RECHTS`): Getränke-Paletten und Tiefkühl-Gasse
| Möbel | Formel | STANDARD | AUSSCHNITT |
|---|---|---|---|
| Gang hinter Gondel N | E … E + 2,8 | x 29,6–32,4 | x 15,2–18,0 |
| Getränke-Paletten (lange Seite in x) | x E + 2,8 … E + 4,0, ab y 10,1 je 0,82 | 6 Stück, y 10,1–15,0 | 4 Stück, y 10,1–13,4 |
| Wühltische `FX_Promo_Table` (lange Seite in y) | x E + 3,0 … E + 4,0, danach | y 15,4–17,4 und 17,9–19,9 | y 13,8–15,8 und 16,1–18,1 |
| TK-Reihe West `FX_Freezer_Tall` | Rückseite E + 4,0, Front E + 4,95, Türen nach +X | x 33,6 / 34,55 | x 19,2 / 20,15 |
| Tiefkühl-Gasse | E + 4,95 … E + 7,95 | x 34,55–37,55 | x 20,15–23,15 |
| TK-Reihe Ost | Front E + 7,95, Rückseite E + 8,9 (an der Wand) | x 37,55 / 38,5 | x 23,15 / 24,1 |
| TK-Module je Reihe (0,8 breit, ab y 10,1) | so viele, dass Ende ≤ y_G + 0,4 | 13 (y 10,1–20,5) | 9 (y 10,1–17,3) |

Die Tiefkühl-Gasse endet vorn im Warteraum vor den Kassen.

### 3.7 Zone HINTEN (`Z_HINTEN`)
| Möbel | STANDARD | AUSSCHNITT |
|---|---|---|
| TK-Insel `FX_Freezer_Chest`, offene Kühltruhe mit Glas-Schiebedeckeln, Modul 2,5 × 1,1 × 0,9 **[gesehen: Truhen-Insel gegenüber der Kühlwand]** | 2 × 4 Module, x 4,3–14,3 und 18,3–28,3 | 1 × 4 Module, x 4,3–14,3 |
| Kühlwand `FX_Cooler_Doors` (2,5 breit), Modul n ab x 1,1 + 2,5 · (n − 1) **[gesehen: lange Glastür-Kühlwand]** | 15 Module, x 1,1–38,6 | 9 Module, x 1,1–23,6 |
| Fleisch `FX_Cooler_Curved` statt Kühlwand-Modulen | 10–12 (x 23,6–31,1) | 6–7 (x 13,6–18,6) |
| Lagertür in der rechten Wand | y 21,1–22,9 | y 18,6–20,4 |

### 3.8 Zone KASSE (`Z_KASSE`)
| Möbel | Formel | STANDARD | AUSSCHNITT |
|---|---|---|---|
| Kassen `FX_Checkout` (1,0 × 4,5), y 1,5–6,0, Band am Nordende **[gesehen: Kasse mit Band]** | Mitte x = E − 5,3 + 3,0 · (i − 1) | 4 Stück: x 24,3 / 27,3 / 30,3 / 33,3 | 2 Stück (K3, K4): x 12,9 / 15,9 |
| Kassengang | je östlich der Kasse, 2,0 breit | | |
| Kassenregal `FX_Checkout_Rack` (0,4 tief), y 4,7–5,95, Front nach −X | Ostseite jedes Kassengangs | x 26,4 / 29,4 / 32,4 / 35,4 (je +0,4) | x 15,0 / 18,0 (je +0,4) |
| Ausgang (Schiebetür in der Front) | x E + 4,5 … E + 6,1 | x 34,1–35,7 | x 19,7–21,3 |
| SB-Kassen `FX_SelfCheckout`, Front nach −X | x E + 7,3 … E + 7,9 | 2 Stück, Mitte y 2,7 / 4,3 | 1 Stück, Mitte y 2,7 |

### 3.9 Wagen
- Einkaufswagen-Reihe draußen unter dem Unterstand links vor dem Eingang, ab (−1,5, −2,5) nach −X, Abstand 0,187 (wie bisher).

---

## 4. Licht
- LED-Lichtlinien `FX_LED_Line` über jeder Gangmitte, y 10,1 … y_G, z 4,4.
- Gangmitten STANDARD: x 2,1 / 5,7 / 9,3 / 12,9 / 16,5 / 20,1 / 23,7 / 27,3 / 31,0 / 36,05. AUSSCHNITT: x 2,1 / 5,7 / 9,3 / 12,9 / 16,6 / 21,65.
- Zusätzlich je eine Linie quer über dem vorderen Quergang (y 7,8) und dem Kühl-Gang (Mitte des Kühl-Gangs), x 1,0 … x_W − 1,0.

## 5. Ausschnitt noch kleiner machen
- Kleinste sinnvolle Szene für den Spielablauf: Zone EINGANG + Gondel 01–02 (N = 2, G = 6) + Zone KASSE mit 1 Kasse (nur K4) + Zone RECHTS ohne TK-Reihen. Kühlwand und TK-Insel dürfen dann ganz weg (hintere Wand direkt bei y_G + 3,2).
- Was außerhalb einer Variante liegt, nicht bauen (nicht nur ausblenden).

## 6. Abteilungen (welche Regalseite bekommt welche Ware)

| Ort | STANDARD | AUSSCHNITT |
|---|---|---|
| Wandregal links | Brot & Backwaren | Brot & Backwaren |
| Gondel 01 W | Konserven | Konserven |
| Gondel 01 O + 02 W | **Feuerwerk** | **Feuerwerk** |
| Gondel 02 O | Konserven | Grundnahrung |
| Gondel 03 W + O | Grundnahrung | 03 W Frühstück, 03 O Süßwaren |
| Gondel 04 W + O | Frühstück & Backzutaten | 04 W Salzige Snacks, 04 O Getränke |
| Gondel 05 W | Fertiggerichte (Modul 1–3), Suppen/Fix (Modul 4–8) | – |
| Gondel 05 O + 06 W | Süßwaren | – |
| Gondel 06 O | Salzige Snacks | – |
| Gondel 07 W + O, Paletten | Getränke | Paletten: Getränke |
| Gondel 08 W | Drogerie | – |
| Gondel 08 O | Haushalt | – |
| Kopfregale, Aktionsblöcke, Wühltische | Aktionsware Non-Food | Aktionsware Non-Food |
| Kühlwand | 01–02 Feinkost, 03 Fisch/Fleischersatz, 04–05 Fertiggerichte gekühlt, 06–09 Molkerei, 10–12 Frischfleisch, 13–15 Wurst & Käse | 01 Feinkost, 02 Fertiggerichte gekühlt, 03–05 Molkerei, 06–07 Frischfleisch, 08–09 Wurst & Käse |
| TK-Insel | Eis | Eis |
| TK-Reihen West + Ost | Tiefkühl (ohne Eis) | Tiefkühl (ohne Eis) |
| Kassenregale, Kassentische | Kassenware | Kassenware |

## 7. Freie Wege (müssen frei von Möbeln sein)
| Weg | Lage |
|---|---|
| Windfang-Durchgang | x 3,3–5,3, y 0,3–4,6 |
| Weg Windfang → Feuerwerk-Gang | x 4,4–7,0, y 3,8–10,1 (nur Korbständer bei x 6,7 am Rand erlaubt) |
| Vorderer Quergang | y 6,1–9,5, x 1,0 … x_W (außer `FW_Display` y 9,1–9,5) |
| Gondelgänge | je 2,6 m zwischen den Fronten |
| Hinterer Quergang | y_G + 0,6 … y_G + 3,2 |
| Kühl-Gang | y_G + 4,3 … y_G + 7,1 |
| Tiefkühl-Gasse | E + 4,95 … E + 7,95 |
| Kassengänge | je 2,0 m (am Kassenregal 1,6 m) |

## 8. Abnahme
- [ ] Skript baut STANDARD und AUSSCHNITT aus denselben Formeln (N, G umstellen genügt).
- [ ] Verkaufsraum STANDARD 38,5 × 28,0 m, AUSSCHNITT 24,1 × 25,5 m.
- [ ] Obst steht an der Glasfront neben dem Windfang, Backstation an der linken Wand.
- [ ] Feuerwerk-Gang liegt gerade hinter dem Windfang, Gondel 01 O und 02 W mit Holz-Rückwand.
- [ ] Rote Hängeschilder über den vorderen Kopfregalen.
- [ ] Kühlwand hinten über die ganze Breite, TK-Insel davor, Tiefkühl-Gasse rechts endet vor den Kassen.
- [ ] Keine Überschneidung: Bounding-Box-Prüfung aller Möbel gegen die freien Wege aus Abschnitt 7, Ergebnis in der Konsole.
- [ ] Kein echtes Logo oder Markenname. 3 Kontrollbilder liegen vor.
