# AUFTRAG AN DICH (Terminal-Agent)

Baue im Blender-Discounter „PREISNORD“ die komplette **Einrichtung** (alles außer Waren). Diese Datei ist **Teil 2 von 3** (1 Außen, 2 Einrichtung, 3 Produkte).
1. Ergänze in `build_preisnord.py` (aus Teil 1) die Funktion `build_fixtures()` und rufe sie nach `build_exterior()` auf. Gibt es das Skript nicht, schreibe es neu: leere Szene, Boden 27,4 × 30,0 m, Außenwände als einfache Boxen, dann alle Möbel aus dieser Datei.
2. Ausführen mit `blender --background --python build_preisnord.py`, `.blend` speichern, 4 Kontrollbilder nach `renders/`:
   - `nord_innen_top.png`: orthografisch von oben, Decke ausgeblendet.
   - `nord_innen_vogel.png`: Vogelperspektive wie Fabians Referenzbild, Kamera (30, −6, 14) mit Blick auf (12, 15, 0), Decke ausgeblendet.
   - `nord_innen_eingang.png`: Kamera (2.8, 4.6, 1.7), Blick nach +Y den Wandgang entlang.
   - `nord_innen_kasse.png`: Kamera (15, 9.5, 1.7), Blick nach +X auf Kassen und Tiefkühl.
3. Abnahme in Abschnitt 10 prüfen.

**Regeln:**
- Kein echter Markenname, kein echtes Logo. Schilder zeigen „PREISNORD“ oder neutrale Wörter.
- 1 Einheit = 1 m, Z oben. Ursprung = vordere linke Außenecke (wie Teil 1). Front bei y = 0, zeigt nach −Y. **Verkaufsraum innen x 0,3–27,7, y 0,3–30,3.** Raumhöhe 4,5.
- Jedes Möbel einmal als Vorlage (Collection `N_FIXTURE_TEMPLATES`, ausgeblendet), aufstellen als **Linked Duplicates** oder Collection-Instanzen. Collections: `N_SHELVES`, `N_COOLING`, `N_PRODUCE`, `N_BAKERY`, `N_PROMO`, `N_CHECKOUT`, `N_ENTRY`, `N_CARTS`, `N_SIGNS`, `N_CEILING`, `N_LIGHTS`.
- Nur Principled BSDF. Low-Poly, Zylinder 12 Segmente. Gitter (Drahtkörbe, Wagenkorb, Lochblech) als Flächen mit Alpha-Textur. Ein Möbelmodul unter 2.000 Dreiecke, Einkaufswagen unter 1.500. Fase nur auf der Vorlage anwenden, Duplikate ohne Modifier.
- **Gondel = 1,0 m tief (je Seite 0,5)**, Modul 1,25 m. Wandregal = halbe Gondel, 0,5 tief.

**Hinweis:** Die **Anordnung** folgt Fabians Grundriss-Bild (Aldi-Nord-Abteilungsplan, isometrisch, ohne Maße). Das **Aussehen** folgt Fabians Vogelperspektive-Bild einer Filiale. Alle Maße und Koordinaten sind **Annahmen**: Das Bild wurde mit 2,8-m-Gängen und den Möbelmaßen unten hochgerechnet. Gesichert aus Presseberichten sind nur: Obst & Gemüse am Eingang, Backwaren am Anfang, Wandkühlung für Snacks/Convenience daneben, dreidimensionale Abteilungsschilder, Wein in Kartons, Ware in Pappkartons im Regal, Getränke auf Paletten, breite Gänge, LED-Licht, Holzbau („loftartig“). Annahmen darfst du anpassen, solange die Wege aus Abschnitt 8 frei bleiben.

---

## 1. Grundriss (Blick von oben, Front unten)

```
 y=30,3 ┌──────────────────────────────────────────────────────────────┐
        │ FLEISCH (4 Mod.)  │ WURST (6 Mod.)                     │Eck│ K│
        │F ←──────────── hinterer Quergang y 26,7–29,3 ─────────→  │ &│
        │I  [A3 Süß│Trock]  [B2]   [C2 Akt]  [Wein│K&M]            │ M│
        │F&F       [A2 Akt]  [Akt]  [C2 Akt]  [D2 Akt]              │  │
        │S        [A2 Akt]  [Akt]  ║C Kons│Haush║ ║D Haush│Snack║ [E GETR.] │T│
        │Ü                  [Akt]  ║    │Tiern║ ║      │Getr ║ [Paletten]│K│
        │FRÜH  [A1 Frühst.]        ║    │O&G  ║ ║      │     ║ [       ]│ │
        │BACK        [B1 O&G ]       └──┘      ┌─O&G┐                      │ │
        │BACKST.     [  big  ] [O&G Front-Block]│Akt│  K1  K2  K3  K4      │ │
        │F&F                                                               │
        │╔Windfang╗ ═══════ Geländer ══════════ (Kassen y 2,5–7,0) ═══════ │
        │Pf│ Tür  ║ ←──────────── Ausgangsweg y 0,3–2,5 ────────────────── │
 y=0    └──┴──────┴────────────────────────────────────────────────────────┘
         x=0,3 1,5  6,3                       x=18,6                  x=27,7
```
Rundlauf: Tür → Windfang (Pfand links) → durch die Eingangsklappe nach Norden in den Wandgang → Frisch & Fertig, Backwaren, Frühstück, Süßes an der linken Wand → Fisch, Fleisch, Wurst hinten → Käse & Milch, Tiefkühl an der rechten Wand → durch die Mittelgänge (Obst, Konserven, Haushalt, Snacks, Getränke, Aktion) → Kassen rechts vorn → Ausgangsweg an der Glasfront nach links → Ausgangstür im Windfang → dieselbe Außentür.

---

## 2. Materialien (Aussehen nach Fabians Vogelperspektive-Bild)

| Material | Farbe | Werte / Verwendung |
|---|---|---|
| `MAT_N_Floor` | #D3CDC6 | Rough 0.25 (leicht glänzend). Große Fliesen 1,20 × 0,60, Fugen 3 mm #B9B3AC als Textur |
| `MAT_N_Wall` | #F4F4F2 | Rough 0.9 (Wände weiß) |
| `MAT_N_Shelf` | #A9ADB2 | Metallic 0.5, Rough 0.45 (Regalgestell hellgrau) |
| `MAT_N_Shelf_Board` | #E9EAEB | Rough 0.5 (Regalböden fast weiß) |
| `MAT_N_Back` | #D9D6D0 | Rough 0.8 (Lochblech-Rückwand, Löcher als Alpha) |
| `MAT_N_PriceRail` | #24519C | Rough 0.5 (**blaue Preisleiste**, prägend im Bild) |
| `MAT_N_PriceRail_Promo` | #D3121C | Rough 0.5 (rote Preisleiste an Aktionsmöbeln) |
| `MAT_N_Label` | #FFFFFF | Preisschild-Papier |
| `MAT_N_Promo_Skirt` | #C8234B | Rough 0.55 (rot-magenta Verkleidung der Aktionstische) |
| `MAT_N_Wood` | #C9A273 | Rough 0.6 (Holzoptik: O&G-Möbel, Backstation, Deckenbinder) |
| `MAT_N_Wood_Dark` | #6B4F36 | Rough 0.6 (dunkle Pinie, Weinregal, Wandpaneel) |
| `MAT_N_Crate` | #3C3F44 | Rough 0.6 (O&G-Kisten anthrazit, Gitter-Alpha) |
| `MAT_N_Cooler` | #ECECEC | Rough 0.4 (Kühlkorpus weiß) |
| `MAT_N_Cooler_Frame` | #1C1C1C | Metallic 0.5, Rough 0.35 (schwarze Türrahmen) |
| `MAT_N_Glass` | #FFFFFF | Transmission 1.0, Rough 0.05 (Viewport: Alpha Blend) |
| `MAT_N_Band_Petrol` | #1E5F6B | Rough 0.6 (Wandband über der Kühlung) |
| `MAT_N_Sign_Letter` | #FFFFFF | Rough 0.5 (3D-Buchstaben) |
| `MAT_N_Counter` | #33363A | Rough 0.5 (Kassentisch anthrazit) |
| `MAT_N_Belt` | #1A1A1A | Rough 0.7 |
| `MAT_N_Steel` | #C8CCD0 | Metallic 1.0, Rough 0.3 |
| `MAT_N_Screen` | #0B0B0B | Emission #9FC4FF Stärke 0.5 |
| `MAT_N_Pallet` | #C9A97A | Rough 0.8 |
| `MAT_N_Cardboard` | #B0855A | Rough 0.85 (Regalkartons) |
| `MAT_N_LED` | #FFFFFF | Emission 8 |
| `MAT_N_Ceiling` | #F2F2F2 | Rough 0.85 |
| `MAT_N_Brand_Blue` / `_Red` | #00407F / #D3121C | Hausfarben PREISNORD (fiktiv, wie Logo Teil 1) |

---

## 3. Regale

### 3.1 Gondel `NX_Gondola`
- Modul 1,25 breit × **1,0 tief** (je Seite 0,5) × **1,80 hoch**. Sockel 0,12 mit Blende `MAT_N_Shelf`. Mittelwand Lochblech `MAT_N_Back`, 3 cm.
- 5 Böden je Seite, Oberkante z 0,12 / 0,45 / 0,80 / 1,15 / 1,50, je 0,47 tief, 2 cm, `MAT_N_Shelf_Board`. Unterster Boden 0,50 tief (für Kartons und Trays).
- An jeder Bodenkante **blaue Preisleiste** `MAT_N_PriceRail` 4 cm hoch, 1 cm dick, alle 25 cm ein weißes Papier-Preisschild 8 × 4 cm (Papier, keine ESL).
- **Keine Holzblende oben** (im Referenzbild endet das Regal oben offen). Oben auf der Mittelwand eine graue Abdeckleiste 3 cm.
- Ware steht viel im **offenen Umkarton** im Regal (macht Teil 3).

### 3.2 Kopfregal `NX_Endcap`
- 1,0 breit × 0,6 tief × 1,60 hoch, 4 Böden. Oben ein Schild 1,0 × 0,02 × 0,30 auf z 1,65, weiß mit rotem Band `MAT_N_Brand_Red` und Text „AKTION“ (rote Kopfschilder wie im Referenzbild).

### 3.3 Wandregal `NX_WallShelf`
- Halbe Gondel: 1,25 × 0,5 × 1,80, Rückwand gegen die Wand, sonst wie 3.1.

### 3.4 Wein-Kistenregal `NX_WineRack`
- 1,25 × 0,60 × 1,60, dunkle Pinie `MAT_N_Wood_Dark`. 4 Ebenen schräg nach vorn (15°), auf jeder Ebene stehen **offene Weinkartons** (Weinflaschen nur im Karton, Herkunft groß auf den Karton gedruckt: macht Teil 3).

---

## 4. Kühlung

### 4.1 Kühlwand mit Glastüren `NX_Cooler_Doors`
- Modul 2,50 × 1,00 × 2,10, 4 Glastüren je 0,62, schwarze Rahmen `MAT_N_Cooler_Frame` 4 cm, Korpus `MAT_N_Cooler`.
- 5 Böden innen z 0,30 / 0,65 / 1,00 / 1,35 / 1,70, Innenlicht senkrechte LED-Linien hinter jedem Türpfosten (Emission 3, kühlweiß).
- Variante **Wurst** (`NX_Cooler_Doors_Wurst`): zusätzlich warmweiße LED-Leiste (3000 K) unter jedem Boden (spezielle Regalbeleuchtung).

### 4.2 Offenes Wandkühlregal `NX_Cooler_Open` (Frisch & Fertig, Käse & Milch)
- Modul 2,50 × 0,90 × 2,00, **ohne Türen**, vorn oben eine Nachtrollo-Kassette (schwarz, 0,10 × 0,10).
- Unten eine **weiße, nach vorn gerundete Sockelschale** (Viertelkreis Radius 0,25, `MAT_N_Cooler`), wie die weißen runden Kühlmöbel im Referenzbild.
- 4 Böden z 0,55 / 0,90 / 1,25 / 1,60, unterste Auslage in der Sockelschale auf z 0,35. Innenlicht als LED-Linie unter jedem Boden.

### 4.3 Tiefkühlschrank `NX_Freezer_Doors`
- Modul 2,50 × 1,00 × 2,10, 4 Glastüren mit beheiztem schwarzem Rahmen, innen 5 Gitterkörbe (Gitter-Alpha), Innenlicht kaltweiß (Emission 3). Türen öffnen nach außen (deshalb 3,4 m Gang davor).

### 4.4 Wandband und Abteilungsschilder (über allen Wandmöbeln)
- Über den Kühlmöbeln (z 2,10–2,90) ein **Petrol-Wandband** `MAT_N_Band_Petrol` 0,80 hoch, 2 cm vor der Wand.
- Darauf **3D-Buchstaben** `MAT_N_Sign_Letter`, 0,30 hoch, 5 cm tief, je Abschnitt: „FRISCH & FERTIG“, „BACKWAREN“, „FRÜHSTÜCK“, „SÜSSWAREN“, „FISCH“, „FLEISCH“, „WURST“, „KÄSE & MILCH“, „TIEFKÜHL“. Neben jedem Wort ein einfaches Strich-Symbol (Fisch, Brezel, Tasse …) als flache weiße Form.
- Über Fleisch und Wurst statt Petrol ein **Holzpaneel** `MAT_N_Wood_Dark` (im Referenzbild ist ein Teil der Wand holzverkleidet).

---

## 5. Obst & Gemüse, Backwaren

### 5.1 Stufenregal `NX_Produce_Tier`
- **2,10 breit × 1,30 tief**, hinten 1,40 hoch, vorne 0,75 hoch. 3 schräge Stufen (15°). Korpus Holzoptik `MAT_N_Wood`, Rückseite (zeigt in den Gang) mit senkrechten Holzlatten.
- Je Stufe 3 Kisten `NX_Crate` 0,60 × 0,40 × 0,18 (anthrazit, Gitter-Alpha) quer, dazwischen Holzleisten.
- Oben an der Rückkante eine schwarze Preisleiste 2,10 × 0,03 × 0,12 mit großen weißen Schildern 0,20 × 0,10.

### 5.2 Aktionsseite O&G `NX_Produce_Promo`
- Halbe Gondel 0,5 tief, Böden schräg, Preisleisten **rot** `MAT_N_PriceRail_Promo`, oben Schild „AKTION“ wie 3.2.

### 5.3 Backstation `NX_Bakery`
- Wandmodul **3,60 breit × 0,70 tief × 2,10 hoch**, Holzoptik. 4 Spalten × 5 Reihen Fächer mit **Glasklappen** (0,80 × 0,35, Scharnier oben, schwarzer Rahmen), Gitterböden dahinter. Unten Fach für Papiertüten und Zangen.
- Rechts daneben ein Tüten-/Zangenspender 0,30 breit (Edelstahl). Die Station wird von hinten aus dem Backraum befüllt: in der Wand dahinter eine Tür nicht nötig (sitzt an der Außenwand), nur optisch.

### 5.4 Brot vom Vortag `NX_Bread_Rack`
- Kleines Holzregal 0,60 × 0,40 × 1,20, 3 Böden, Schild „VOM VORTAG – 0,50 €“ (weiß, rote Schrift). Steht am Südende der Backstation.

---

## 6. Aktion, Kasse, Eingang

### 6.1 Aktionstisch `NX_Promo_Table`
- **2,40 lang × 1,20 breit × 0,85 hoch**, Seiten mit rot-magenta Verkleidung `MAT_N_Promo_Skirt`, oben Rand 0,12 hoch, darin Kartons/Ware (Teil 3). An der Längsseite rote Preisleiste. So sehen die roten Inseln im Referenzbild aus.
- Am 29.12. liegt hier vor allem Silvester-Ware (kommt aus der Feuerwerk-Planung, nicht aus dieser Datei).

### 6.2 Kassentisch `NX_Checkout`
- **4,50 lang (in y) × 1,00 breit × 0,90 hoch**, `MAT_N_Counter`. Am Südende ein **L-Fuß** (Packablage 1,00 × 1,00) nach **Osten**, damit der Kassengang frei bleibt (L-Form wie im Grundriss).
- Nordende: **Förderband** 2,40 × 0,50 `MAT_N_Belt` (Kunde legt von Norden aus auf). Mitte: Kassierplatz mit Scanner-Glas 0,30 × 0,30, Bildschirm 0,30 × 0,22 auf Arm (z 1,20), Kartenterminal. Personal sitzt auf der Ostseite (Drehstuhl schwarz).
- Über dem Band ein **Kassen-Aufsatz** 1,20 × 0,30 × 0,60 auf z 1,40–2,00 mit Fächern (Tabak, Geschenk- und Prepaidkarten), dunkel mit Glasfront.
- Kassennummer: Mast Ø 0,05 × 2,4 am Nordende, Leuchtkasten 0,30 × 0,10 × 0,30, weiße Ziffer auf Blau `MAT_N_Brand_Blue` (Emission 3).
- An der Westseite des Tisches im Gang ein flaches Quengel-Fach 1,25 × 0,25 × 1,00 (Süßes an der Kasse).

### 6.3 Pfandautomat `NX_Bottle_Return`
- In eine **weiße Wand** eingebaut (wie im Referenzbild): Front 0,90 × 1,90, grau #8E9499, rundes Einwurfloch Ø 0,22 auf z 1,05, darüber Bildschirm 0,20 × 0,15 mit **grünem** Startbild (#3DAA4A, Emission 1), Bon-Ausgabe z 1,25, daneben Anleitungstafel 0,30 × 0,45 (blau-weiß, ohne Logo).
- Hinter der Wand ein geschlossener Pfandraum (nicht begehbar).

### 6.4 Einkaufswagen `NX_Cart` und Korb `NX_Basket`
- Wagen: 1,032 × 0,595 × 1,025, Rollen Ø 0,125, Stapeltiefe 0,187 (üblicher 180-Liter-Wagen). Korb als Gitterfläche `MAT_N_Steel`. **Griff mit Becherhalter**, kleines Fach am Griff, Pfandschloss blau `MAT_N_Brand_Blue`.
- Kinderwagen-Variante `NX_Cart_Kids`: halbe Größe, knallbunte Kunststoffteile (gelb, grün). 2 Stück im Windfang.
- Korb: 0,43 × 0,30 × 0,22, Kunststoff blau `MAT_N_Brand_Blue`, Gitterwände, 2 schwarze Griffe. Korbstapel (12 Stück, Versatz z 0,05) auf Rollboden 0,45 × 0,32.

---

## 7. Positionen

### 7.1 Eingang und Kasse
| Möbel | Lage |
|---|---|
| Außentür (aus Teil 1) | Front, x 2,3–4,3 |
| **Pfandraum** (weiße Wand, 2,6 hoch) | Wand bei x 1,5 von y 0,3 bis 4,3, Front nach +X. Raum dahinter x 0,3–1,5 geschlossen |
| 2 × `NX_Bottle_Return` | in dieser Wand, Front bei x 1,52, Mitte y 1,4 und 2,6 |
| **Windfang** (Glaswände 2,6 hoch, Rahmen `MAT_N_Cooler_Frame`) | x 1,5–6,3, y 0,3–4,3. Nordwand y 4,3 mit **Eingangsklappe** (Schwenktür nur nach innen, Glas, 2 Flügel) bei x 1,5–4,1. Ostwand x 6,3 mit **Ausgangs-Schiebetür** (nur raus) bei y 0,5–2,3 |
| Korbstapel 2 × | im Windfang an der Nordwand, (4,6, 4,0) und (5,2, 4,0) |
| Kinderwagen 2 × | im Windfang (5,6, 1,0), (5,6, 1,8) |
| Schmutzfangmatte innen | x 2,0–5,0, y 0,4–3,0, `Mat_Dark` |
| **Geländer** zwischen Ausgangsweg und Laden | Rohr Ø 0,05 auf z 1,0, Pfosten alle 1,5 m, `MAT_N_Steel`, y 2,5, x 6,3–18,6 |
| **Kassen K1–K4** `NX_Checkout` | Tisch-x: K1 19,85–20,85 / K2 22,10–23,10 / K3 24,35–25,35 / K4 26,60–27,60. Alle y 2,5–7,0. L-Fuß am Südende nach Osten (nur K1–K3, bei K4 fällt er weg, da Wand) |
| Kassengänge (je 1,25 breit) | westlich jedes Tisches: x 18,6–19,85 / 20,85–22,1 / 23,1–24,35 / 25,35–26,6 |
| Warteraum vor den Kassen | x 18,6–26,7, y 7,0–9,3 |
| Ausgangsweg | y 0,3–2,5, x 6,3–27,7 (nach dem Bezahlen nach Westen zur Ausgangstür) |
| Mülleimer | (18,3, 1,4), Edelstahl Ø 0,35 × 0,7 |
| Packtisch | an der Glasfront x 12,0–16,0, y 0,3–0,8, Höhe 0,9, `MAT_N_Counter` |

### 7.2 Linke Wand (Front bei x 1,3; Wandregale stehen x 0,3–0,8)
| Abschnitt (von vorn) | Möbel | y |
|---|---|---|
| Frisch & Fertig („To Go“) | 1 × `NX_Cooler_Open` (x 0,4–1,3) | 4,8–7,3 |
| Frische Backwaren | `NX_Bakery` (x 0,3–1,0, y 7,3–10,9) + `NX_Bread_Rack` (flache Variante 0,60 × 0,30) davor am Südende (x 1,0–1,3, y 7,3–7,9) | 7,3–10,9 |
| Backwaren (abgepackt) | 3 × `NX_WallShelf` | 10,9–14,65 |
| Frühstück | 3 × `NX_WallShelf` | 14,65–18,4 |
| Süßwaren | 4 × `NX_WallShelf` | 18,4–23,4 |
| Frisch & Fertig | 1 × `NX_Cooler_Open` | 23,4–25,9 |
| Fisch | 1 × `NX_Cooler_Doors` (x 0,3–1,3) | 25,9–28,4 |
| Eckblende weiß | 0,9 breit | 28,4–29,3 |

### 7.3 Rückwand (Front bei y 29,3, Möbel y 29,3–30,3, Türen nach −Y)
| Abschnitt | Möbel | x |
|---|---|---|
| Fleisch | 4 × `NX_Cooler_Doors` | 0,3–10,3 |
| Wurst | 6 × `NX_Cooler_Doors_Wurst` | 10,3–25,3 |
| Eckblende | 1,4 breit, weiß | 25,3–26,7 |

### 7.4 Rechte Wand (Front bei x 26,7, Möbel x 26,7–27,7, Türen nach −X)
| Abschnitt | Möbel | y |
|---|---|---|
| Tiefkühl | 5 × `NX_Freezer_Doors` | 8,0–20,5 |
| Käse & Milch | 3 × `NX_Cooler_Doors` | 20,5–28,0 |
| Eckblende | weiß | 28,0–29,3 |

### 7.5 Mittelraum (Reihen laufen von vorn nach hinten, in y-Richtung)
Gondel-Seiten heißen **W** (Front zeigt nach −X) und **O** (Front zeigt nach +X).

| Reihe | Möbel | x | y | Belegung |
|---|---|---|---|---|
| **A1** | Gondel, 4 Module, vorn 1 `NX_Endcap` (y 9,1–9,7) | 4,1–5,1 | 9,7–14,7 | W und O: Frühstück |
| **A2** | 2 × `NX_Promo_Table` (lange Seite in y) | 4,0–5,2 | 15,9–20,7 | Aktion |
| **A3** | Gondel, 4 Module | 4,1–5,1 | 21,7–26,7 | W: Süßwaren, O: Trockene Lebensmittel |
| **B1** | **O&G groß:** 2 Reihen à 4 `NX_Produce_Tier` Rücken an Rücken. Westreihe x 7,9–9,2 (Front nach −X), Ostreihe x 9,2–10,5 (Front nach +X) | 7,9–10,5 | 5,0–13,4 | Obst & Gemüse |
| **B2** | 4 × `NX_Promo_Table` | 8,6–9,8 | 14,6–24,2 | Aktion |
| **U-Front** | 3 × `NX_Produce_Tier`, lange Seite in x, Front nach +Y | 10,5–16,8 | 5,0–6,3 | Obst & Gemüse |
| **U-Rechts** | 1 × `NX_Produce_Tier`, lange Seite in y, Front nach −X | 16,8–18,1 | 6,3–8,4 | Obst & Gemüse |
| | 3 × `NX_Produce_Promo` (halbe Gondel, Front nach +X) | 18,1–18,6 | 5,0–8,4 (+ ein Stück 0,15 Blende) | Aktion (O&G-Aktion) |
| **C1** | Gondel, 8 Module | 13,3–14,3 | 8,7–18,7 | W: Konserven (8 Mod.). O: Obst & Gemüse (Mod. 1–2, Kartoffeln, Zwiebeln), Tiernahrung (Mod. 3–4), Haushalt (Mod. 5–8) |
| **C2** | 2 × `NX_Promo_Table` | 13,2–14,4 | 19,9–24,7 | Aktion |
| **D1** | Gondel, 8 Module | 17,1–18,1 | 9,3–19,3 | W: Haushalt (8 Mod.). O: Getränke (Mod. 1–3), Snacks (Mod. 4–8) |
| **D2** | 1 × `NX_Promo_Table` | 17,0–18,2 | 19,9–22,3 | Aktion |
| **D3** | 3 × `NX_WineRack` (Front nach −X) Rücken an Rücken mit 1,5 × `NX_Cooler_Open` (verkürzt auf 3,75 m, Front nach +X) | Wein x 17,1–17,7, Kühlregal x 17,7–18,6 | 22,95–26,7 | W: Wein. O: Käse & Milch (Aktion/Premium-Käse) |
| **E** | **Getränke-Palettenblock:** 2 Reihen Europaletten (1,20 × 0,80, lange Seite in x) Rücken an Rücken, je 17 Paletten | 20,9–23,3 | 9,3–22,9 | Getränke (Kisten, Sixpacks, Wasser) |

---

## 8. Freie Wege (im Skript per Bounding-Box prüfen)
| Weg | Lage | Breite |
|---|---|---|
| Wandgang links | x 1,3–4,1, y 4,3–29,3 | 2,8 |
| Gang A–B | x 5,1–7,9 (bei A2 x 5,2–7,9) | 2,8 |
| Gang B–C (im O&G-U) | x 10,5–13,3, y 6,3–26,7 | 2,8 |
| Gang C–D | x 14,3–17,1 (am U-Rechts 14,3–16,8) | 2,8 / 2,5 |
| Gang D–E | x 18,1–20,9 (an D3 18,6–20,9) | 2,8 / 2,3 |
| Gang vor Tiefkühl | x 23,3–26,7 | 3,4 |
| Hinterer Quergang | y 26,7–29,3, x 1,3–26,7 | 2,6 |
| Vorderer Quergang | y 2,5–5,0, x 6,3–18,6 | 2,5 |
| Innen im U | zwischen U-Front (y 6,3) und C1 (y 8,7) | 2,4 |
| Warteraum, Kassengänge, Ausgangsweg | siehe 7.1 | |

## 9. Decke und Licht
- **Decke:** sichtbare Holzkonstruktion (Holzbau, „loftartig“): Brettschichtholz-Binder `MAT_N_Wood` 0,20 × 0,80 quer (in x) alle 5,0 m, Unterkante z 4,5. Dazwischen helle Decke `MAT_N_Ceiling` auf z 5,3. *Annahme.*
- **LED-Lichtlinien** `NX_LED_Line`: 0,06 × 0,06, **in y-Richtung über jeder Gangmitte**, z 4,4: x 2,7 / 6,5 / 11,9 / 15,7 / 19,5 / 25,0, je y 4,5–29,0. `MAT_N_LED` + je Linie ein Area-Light (Rechteck 0,06 × 24,5 m, 4000 K, 800 W).
- Quer über dem vorderen Bereich eine Linie in x-Richtung bei y 3,7, x 6,5–27,5, und über den Kassen je ein Spot über dem Kassierplatz.
- Über Obst & Gemüse und Backwaren warmweiße Spots (3000 K, Ø 0,15) im 1,5-m-Raster. Über Wurst die Regalbeleuchtung aus 4.1.
- Kühl- und TK-Möbel: Innenlicht als Emission, keine Lampen.

## 10. Abnahme
- [ ] Skript läuft fehlerfrei, alle gleichen Möbel sind Linked Duplicates bzw. Collection-Instanzen.
- [ ] Kein echtes Logo oder Markenname, nur „PREISNORD“.
- [ ] Anordnung wie im Grundriss: Pfand und Windfang links vorn, Kassen rechts vorn, O&G-Block mit U am Eingang, Frisch & Fertig/Backwaren/Frühstück/Süßes/Fisch an der linken Wand, Fleisch und Wurst hinten, Käse & Milch und Tiefkühl rechts, Aktionstische in den Reihen, Konserven/Haushalt/Snacks/Getränke in der Mitte rechts.
- [ ] Aussehen wie im Referenzbild: heller Fliesenboden, weiße Wände, hellgraue Gondeln mit blauen Preisleisten, rot-magenta Aktionstische, Kühlwand mit Glastüren und Petrol-Band mit 3D-Schrift, weiße gerundete offene Kühlregale, Pfandautomaten in weißer Wand.
- [ ] Gondeln 1,0 m tief, Wege aus Abschnitt 8 frei (Ergebnis der Prüfung in der Konsole).
- [ ] Dreiecke gezählt, Einrichtung unter 1,5 Mio. 4 Kontrollbilder liegen vor.
