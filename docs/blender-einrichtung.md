# AUFTRAG AN DICH (Terminal-Agent)

Baue die komplette **Ladeneinrichtung** (alles außer Waren) für den Blender-Discounter „SPARFIX“:
1. Gibt es `build_sparfix.py` schon, ersetze dessen einfache Möbel-Boxen durch die Modelle aus dieser Datei (Funktion `build_fixtures()`, nach `build_shell()` aufrufen). Gibt es das Skript nicht, schreibe `build_fixtures.py`, das Boden (45 × 31 m, Fliesen) und alle Möbel aus dieser Datei in eine leere Szene stellt.
2. Ausführen mit `blender --background --python <skript>.py`, `.blend` speichern, 3 Kontrollbilder nach `renders/` rendern: Draufsicht orthografisch, Blick vom Eingang (5, 3, 1.7) nach +Y, Blick durch einen Gang (20, 27, 1.7) nach −Y.
3. Abnahme in Abschnitt 8 prüfen.

**Regeln:**
- Kein echtes Logo, kein echter Markenname. Schilder zeigen „SPARFIX“ oder neutrale Wörter.
- 1 Einheit = 1 m, Z oben. Ursprung = vordere linke Gebäudeecke, Eingang bei y = 0. Maße unten in **m**, sofern nicht anders angegeben.
- Jedes Möbel einmal als Vorlage (Collection `FIXTURE_TEMPLATES`, ausgeblendet), aufstellen als **Linked Duplicates**. Collections: `SHELVES`, `COOLING`, `PRODUCE`, `PROMO`, `CHECKOUT`, `SERVICE`, `CARTS`, `SIGNS`, `LIGHTS`.
- Nur Principled BSDF. Low-Poly, Kanten mit 5 mm Fase.

**Hinweis:** Fast alle Maße und Positionen sind **Annahmen**, die zu Fotos echter Filialen passen. Gesichert sind nur die Wagenmaße eines üblichen 180-Liter-Einkaufswagens und die Normmaße von Europalette und Obstkiste. Annahmen darfst du anpassen.

---

## 1. Materialien

| Material | Farbe | Werte |
|---|---|---|
| `MAT_Shelf_Grey` | #8C9196 | Metallic 0.6, Rough 0.45 (Regalgestell, hellgrau-metallisch) |
| `MAT_Shelf_Dark` | #3A3D40 | Metallic 0.6, Rough 0.45 (dunkle Regalvariante) |
| `MAT_Wood_Light` | #CDAE7E | Rough 0.6 (Holzoptik für Blenden, Obst, Schilder) |
| `MAT_Wood_Dark` | #8A6A45 | Rough 0.6 |
| `MAT_Shelf_Back` | #D9D4CC | Rough 0.8 (Lochblech-Rückwand, Löcher Ø 5 mm als Alpha-Muster) |
| `MAT_PriceRail` | #F4F4F4 | Rough 0.5 (Preisleiste) |
| `MAT_ESL` | #FFFFFF, Feld #1A1A1A | elektronisches Preisschild |
| `MAT_Price_Offer` | #E30613 | Angebotsschild rot |
| `MAT_Price_Week` | #FF7A00 | Wochen-Angebot orange |
| `MAT_Cooler_Body` | #E8E8E8 | Rough 0.4 |
| `MAT_Cooler_Frame` | #1C1C1C | Metallic 0.5, Rough 0.35 (schwarze Türrahmen) |
| `MAT_Glass` | #FFFFFF | Transmission 1.0, Rough 0.05 |
| `MAT_Crate_Green` | #2E8B3E | Rough 0.6 (Obstkiste Kunststoff) |
| `MAT_Pallet` | #C9A97A | Rough 0.8 (Holzpalette) |
| `MAT_Counter` | #4A4E52 | Rough 0.5 (Kassentisch, dunkelgrau) |
| `MAT_Belt` | #1E1E1E | Rough 0.7 (Förderband) |
| `MAT_Steel` | #C8CCD0 | Metallic 1.0, Rough 0.3 |
| `MAT_Screen` | #0B0B0B | Emission #9FC4FF Stärke 0.5 |
| `MAT_Basket_Red` | #C8102E | Rough 0.5 |
| `MAT_Sign_Text` | #1A1A1A | Rough 0.6 |
| `MAT_LED` | #FFFFFF | Emission Stärke 8 (Lichtlinien) |
| `MAT_Brand_Yellow` / `MAT_Brand_Blue` | #FFD200 / #0050AA | SPARFIX-Hausfarben (fiktiv) |

---

## 2. Regale

### 2.1 Gondelregal (Mittelraum) `FX_Gondola`
- **Modul:** 1,25 breit × 1,0 tief (doppelseitig, je Seite 0,5) × 1,80 hoch. *Annahme.*
- Sockel 0,12 hoch mit Blende (`MAT_Shelf_Grey`). Mittelwand Lochblech `MAT_Shelf_Back`, 0,03 dick.
- 5 Böden je Seite: Oberkante z = 0,12 / 0,45 / 0,80 / 1,15 / 1,50, je 0,47 tief, 2 cm dick, leicht nach vorn geneigt (3°). Unterster Boden 0,50 tief.
- An jeder Bodenkante eine **Preisleiste** 4 cm hoch, 1 cm dick, `MAT_PriceRail`, darauf alle 20–30 cm ein **ESL-Schild** 8 × 4 × 0,8 cm.
- Oben eine **Blende in Holzoptik** 1,25 × 0,03 × 0,25 auf z 1,80–2,05 an beiden Seiten.
- Aufstellung: 8 Reihen, Mittellinie x = 11,0 / 14,2 / 17,4 / 20,6 / 23,8 / 27,0 / 30,2 / 33,4, jeweils y 13,0–26,75 (11 Module à 1,25). Ergibt 2,2 m Gänge.

### 2.2 Kopfregal (Stirnseite) `FX_Endcap`
- 1,0 breit × 0,6 tief × 1,60 hoch, 4 Böden, Front mit Holzblende oben. *Annahme.*
- An beiden Enden jeder Gondelreihe: Front bei y = 12,4 (vorn) und y = 27,35 (hinten).
- Variante „Aktion“: oben ein oranges Schild `MAT_Price_Week` 1,0 × 0,02 × 0,35 auf z 1,65.

### 2.3 Wandregal Getränke / Drogerie `FX_WallShelf`
- Einseitig, 1,25 × 0,55 × 2,00, 6 Böden, Lochblech-Rückwand. Variante Drogerie: weiße Böden (#F2F2F2) mit LED-Linie unter jeder Bodenkante (`MAT_LED`, Stärke 2).
- Aufstellung: 6 Module rechts der Kassenzone, Rückseite an y = 10,0, x 36,5–44,0, Front nach −Y. *Annahme.*

### 2.4 Palettenplatz Getränke `FX_PalletSpot`
- **Europalette** 1,20 × 0,80 × 0,144 (Norm), `MAT_Pallet`, 3 Kufen, 5 Deckbretter.
- 6 Paletten in einer Reihe vor der rechten Regalwand, y 13–18, x 36,5. *Annahme.*

---

## 3. Kühlung

### 3.1 Kühlwand mit Glastüren `FX_Cooler_Doors` (Milchprodukte, Wurst, Käse)
- Modul 2,50 breit × 1,00 tief × 2,10 hoch, 4 Glastüren je 0,62 breit, schwarze Rahmen `MAT_Cooler_Frame` 4 cm. Korpus `MAT_Cooler_Body`.
- 5 Böden innen auf z 0,30 / 0,65 / 1,00 / 1,35 / 1,70, Innenlicht als senkrechte LED-Linien hinter jedem Türpfosten (`MAT_LED`, Stärke 3, kühlweiß).
- **Blende** über den Modulen in Holzoptik, 0,45 hoch (z 2,10–2,55), davor 3D-Buchstaben 0,25 hoch, 4 cm tief, `MAT_Sign_Text`: Text pro Abschnitt „MILCHPRODUKTE“, „WURST & KÄSE“, „FLEISCH“. Neben dem Text ein einfaches Symbol (Kuh-Silhouette als Strichzeichnung). *Gestaltung nach Fotos neuer Filialen.*
- Aufstellung: entlang der Rückwand, Rückseite an y = 30,6, x 1,0–43,5 (17 Module).

### 3.2 Fleisch-Kühlmöbel mit runden Schiebetüren `FX_Cooler_Curved`
- Modul 2,50 × 1,05 × 2,00. Front oben als **Viertelkreis gebogene Glasschiebetüren** (Radius 0,5), unterer Teil gerade. Rahmen schwarz, Innenlicht leicht rosa (#FFD6DC, Stärke 3).
- Ersetzt 3 Module der Kühlwand bei x 26–33,5. *Annahme.*

### 3.3 Tiefkühl-Hochschränke `FX_Freezer_Tall`
- Modul 0,80 breit × 0,95 tief × 2,10 hoch, 1 Glastür mit beheiztem schwarzem Rahmen, 5 Gitterkörbe innen (`MAT_Steel`, Drahtstäbe Ø 4 mm), Innenlicht kaltweiß.
- Blende oben wie 3.1 mit Text „TIEFKÜHL“.
- Aufstellung als **Gasse zur Kasse**: zwei Reihen, Türen zueinander. Reihe West: Rückseite bei x = 37,5, Türen nach +X. Reihe Ost: Rückseite bei x = 43,5, Türen nach −X. Je y 12,0–26,4 (18 Module). Gangbreite dazwischen 4,1 m. Tiefkühlware steht hinten am Ende des Einkaufs, kurz vor der Kasse.

### 3.4 Tiefkühltruhe offen (Aktion, optional) `FX_Freezer_Chest`
- 2,10 × 0,90 × 0,85, oben Schiebedeckel aus Glas, Korpus weiß, Rand rot #C8102E. 2 Stück in der TK-Gasse, Mitte x = 40,5, y 16 und 21. *Annahme, ältere Filialen.*

---

## 4. Obst, Gemüse, Brot

### 4.1 Stufenregal Obst/Gemüse `FX_Produce_Tier`
- 2,40 breit × 1,30 tief × 1,40 hoch (hinten) / 0,75 hoch (vorne). 3 schräge Stufen (Neigung 15°), Korpus komplett **Holzoptik** `MAT_Wood_Light`.
- Auf jeder Stufe 4 **Obstkisten** `FX_Crate`: 0,60 × 0,40 × 0,18 (Euro-Format), grün `MAT_Crate_Green`, Wände als Gitter (Alpha-Muster).
- Oben an der Rückkante eine schwarze Preistafel-Leiste 2,40 × 0,03 × 0,12 mit großen weißen Preisschildern 0,20 × 0,10.
- Aufstellung: 5 Stück an der linken Wand, Rückseite bei x = 0,3, y 12,0–24,0, Front nach +X.

### 4.2 Obst-Insel `FX_Produce_Island`
- 2,40 × 1,60 × 0,90, Tisch in Holzoptik mit 4 schrägen Kistenfächern pro Seite. 3 Stück frei stehend, Mitte x = 5,5, y = 14 / 18 / 22.

### 4.3 Saison-Palette `FX_Promo_Crate_Pallet`
- Europalette mit rot-grünem Holz-Aufsatzkasten 1,20 × 0,80 × 0,60 (z. B. für Erdbeeren). 1 Stück bei (8,5, 12,5).

### 4.4 Backstation `FX_Bakery`
- Wandmodul 3,60 breit × 0,70 tief × 2,10 hoch, Holzoptik. 4 Spalten × 5 Reihen Fächer mit **Klappen aus Glas** (je 0,80 × 0,35, Scharnier oben, schwarzer Rahmen), dahinter Fächer mit Gitterboden. Unten Fach für Tüten und Zangen. Oben Leuchtschild „BACKSTUBE“ 3,60 × 0,05 × 0,35 in `MAT_Wood_Dark` mit weißer Schrift.
- Davor Brötchen-Rondell (Zylinder Ø 2,4 × 1,9, Fächer mit Klappen) bei (4,5, 25,5) laut Hauptplan.
- Aufstellung Wandmodul: Rückseite an der linken Wand x = 0,3, y 25,0–28,6, Front nach +X. *Annahme.*

---

## 5. Aktionsflächen

### 5.1 Aktionsblock `FX_Promo_Block`
- 4 Europaletten im Quadrat (2,40 × 1,60), darauf Kartonstapel bis 1,40 hoch (Waren später). Oben ein hängendes Schild 2,0 × 0,02 × 0,50, `MAT_Price_Week` mit weißer Schrift „WOCHEN-HIT“, an 2 Seilen von der Decke auf z 3,0.
- 2 Stück im Gang vor den Gondeln: (17, 11,5) und (27, 11,5). *Annahme.*

### 5.2 Non-Food-Wühltisch `FX_Promo_Table`
- 2,00 × 1,00 × 0,80, Korpus weiß, Rand 0,15 hoch, innen Gitterkorb. 3 Stück, quer vor der Kühlwand: y = 28,0, x = 10 / 16 / 22. *Annahme nach dem Testkonzept „Aktionsware quer vor der Kühlware“.*

### 5.3 Feuerwerk-Bereich
- Schon im Hauptplan (x 1–17, y 4–11). Hier nichts zusätzlich bauen.

---

## 6. Kasse, Service, Wagen

### 6.1 Kassentisch `FX_Checkout`
- Gesamt 4,50 lang (in y) × 1,00 breit × 0,90 hoch, `MAT_Counter`.
- Vorderer Teil: **Förderband** 2,40 × 0,50, `MAT_Belt`, mit Warentrenner-Ablage. Mitte: Kassierplatz mit Scanner-Glasplatte 0,30 × 0,30, Kassenbildschirm 0,30 × 0,22 auf Arm (z 1,20), Kartenterminal. Hinten: Ablage 1,20 lang, zweigeteilt durch eine schwenkbare Trennstange (`MAT_Steel`).
- Sitzplatz für Personal mit Drehstuhl (schwarz) auf der Westseite.
- **Kassennummer:** Mast Ø 0,05 × 2,4 mit Leuchtkasten 0,30 × 0,10 × 0,30 oben, grün leuchtende Ziffer (#3BD16F, Emission 4).
- Aufstellung: 4 Stück, Mittellinie x = 22 / 25 / 28 / 31, y 2,5–7,0, Band zeigt nach +Y (Kunde kommt von hinten). Zwischen den Kassen 2,0 m Gang.

### 6.2 SB-Kasse `FX_SelfCheckout`
- Säule 0,60 × 0,60 × 1,00 mit Bildschirm 0,40 × 0,30 (geneigt 20°, z 1,25), Scanner-Fläche oben, seitliche Ablage 0,45 × 0,45 mit Waage. Farbe dunkelgrau #2B2B2B, kleines Leuchtband oben `MAT_Brand_Blue`.
- 4 Stück in 2 × 2 Anordnung, x = 33,8 / 35,4, y = 4,0 / 6,0. *Annahme.*

### 6.3 Pfandautomat `FX_Bottle_Return`
- **In die Wand eingebaut**: Gehäusefront 0,90 breit × 1,90 hoch, grau #8E9499, runde Einwurföffnung Ø 0,22 auf z 1,05, darüber Bildschirm 0,20 × 0,15, daneben Anleitungstafel 0,30 × 0,45 in blau/gelb (fiktiv, ohne Logo), Bon-Ausgabe auf z 1,25. Umgebende Wand weiß gefliest (Fliesen 0,30 × 0,60).
- Aufstellung: im Windfang an der linken Wand, Front bei x = 2,05 nach +X, Mitte y = 2,0. Alternativ rechts vom Eingang. *Annahme.*

### 6.4 Einkaufswagen `FX_Cart`
- **Maße (üblicher 180-Liter-Wagen):** 1,032 lang × 0,595 breit × 1,025 hoch, Rollen Ø 0,125, Korbvolumen 180 l. Stapeltiefe pro Wagen **0,187 m** (Wagen schieben sich ineinander).
- Korb aus Draht (Stäbe Ø 5 mm, `MAT_Steel`), Klappe hinten, Kindersitz-Klappe blau #2F4F8F, Schiebegriff Kunststoff blau Ø 0,035, Pfandschloss mittig am Griff (gelb #FFD200, 0,08 × 0,05 × 0,04).
- **Reihe draußen:** im Unterstand, ab (−1,5, −2,5) nach −X, Abstand 0,187 m (das korrigiert die 0,30 m im Hauptplan).

### 6.5 Einkaufskorb und Korbständer `FX_Basket`
- Korb 0,43 × 0,30 × 0,22, Kunststoff rot `MAT_Basket_Red`, Gitterwände, 2 schwarze Bügelgriffe.
- Ständer: Stapel aus 12 Körben (Versatz z 0,05) auf einem Rollboden 0,45 × 0,32. 2 Ständer innen neben der Innentür: (1,5, 4,2) und (8,5, 4,2).

### 6.6 Sonstiges
| Name | Form / Maß | Position |
|---|---|---|
| `FX_Rollcontainer` | Gitter-Rollwagen 0,72 × 0,80 × 1,60, verzinkt | 3 Stück verteilt im Gang hinten (y 27,5) |
| `FX_Magazine_Rack` | Zeitschriftenständer 0,60 × 0,35 × 1,50, dunkelgrau, 4 schräge Fächer | (9, 4,5) |
| `FX_Extinguisher` | Zylinder Ø 0,15 × 0,55 rot, Wandhalter, Schild 0,20 × 0,20 rot | alle 15 m an Wänden, z 0,9 |
| `FX_Exit_Sign` | Leuchtschild grün 0,40 × 0,05 × 0,20, Emission | über Ausgang (38, 0,3, 2,6) und Lagertür |
| `FX_Mirror` | Rundspiegel Ø 0,6 an der Decke | an den Enden der Gänge, z 3,0 |
| `FX_Floor_Sticker` | Kreis Ø 0,5, rot-weiß, 1 mm hoch | vor dem Aktionsblock |
| `FX_Bin` | Mülleimer Edelstahl Ø 0,35 × 0,70 | hinter den Kassen bei (36, 2) |

---

## 7. Schilder und Licht

### 7.1 Schilder
- **Rundes Hängeschild Obst** `FX_Sign_Ring`: Ring Ø 2,0, Höhe 0,45, Wandstärke 0,05, Holzoptik, Text rundum „OBST & GEMÜSE – FRISCH VOM MARKT“. Mitte bei (5, 18, 3,4), an 3 Seilen.
- **Gang-Tafeln** `FX_Sign_Aisle`: Holzbrett 1,20 × 0,03 × 0,40 mit abgerundeten Ecken, dunkle Schrift, über jedem Gang auf z 2,8, an 2 Seilen. Texte z. B. „KONSERVEN“, „NUDELN & SAUCEN“, „SÜSSES“, „GETRÄNKE“, „DROGERIE“, „FRÜHSTÜCK“.
- **Wandgrafik** über der Kühlwand: Bildstreifen 0,8 hoch (fiktive Motive, z. B. Bauernhof) auf z 2,6–3,4.

### 7.2 Licht
- **Decke:** abgehängt, z 4,5, Farbe Dunkelgrau #3C3F42 oder Holzlamellen `MAT_Wood_Light` (Variante neue Filiale).
- **LED-Lichtlinien** `FX_LED_Line`: 0,06 breit × 0,06 hoch, durchgehend in Gangrichtung (y), unter der Decke auf z 4,4, Abstand 3,2 m (über jedem Gang mittig zwischen den Gondeln). `MAT_LED` + je Linie ein Area-Light (Rechteck 0,06 × 12 m, 4000 K, 600 W).
- Über Obst/Gemüse zusätzlich runde Spots (Ø 0,15) im 1,5-m-Raster, 3000 K.
- In Kühl- und TK-Möbeln Innenlicht als Emission (schon in Abschnitt 3).

---

## 8. Abnahme
- [ ] Skript läuft fehlerfrei. Alle gleichen Möbel sind Linked Duplicates.
- [ ] Kein echtes Logo oder Markenname.
- [ ] Gondeln 1,80 m hoch mit Holzblende, Preisleisten mit ESL-Schildern, 2,2-m-Gänge.
- [ ] Kühlwand hinten mit Glastüren und Holzblende mit 3D-Schrift. Tiefkühl-Hochschränke als Gasse vor den Kassen.
- [ ] Obst in grünen Kisten auf Holz-Stufenregalen links, Backstation mit Klappen, rundes Hängeschild.
- [ ] 4 Kassen mit Band und Leuchtnummer, 4 SB-Kassen, Pfandautomat in der Wand, Wagen und Körbe.
- [ ] LED-Lichtlinien über den Gängen. 3 Kontrollbilder liegen vor.
