# AUFTRAG AN DICH (Terminal-Agent)

Baue die komplette **Ladeneinrichtung** (alles außer Waren) für den Blender-Discounter „SPARFIX“:
1. Gibt es `build_sparfix.py` schon, ersetze dessen einfache Möbel-Boxen durch die Modelle aus dieser Datei (Funktion `build_fixtures()`, nach `build_shell()` aufrufen). Gibt es das Skript nicht, schreibe `build_fixtures.py`, das Boden (45 × 31 m, Fliesen) und alle Möbel aus dieser Datei in eine leere Szene stellt.
2. Ausführen mit `blender --background --python <skript>.py`, `.blend` speichern, 3 Kontrollbilder nach `renders/` rendern: Draufsicht orthografisch, Blick vom Eingang (5, 3, 1.7) nach +Y, Blick durch einen Gang (20, 27, 1.7) nach −Y.
3. Abnahme in Abschnitt 8 prüfen.

**Regeln:**
- Kein echtes Logo, kein echter Markenname. Schilder zeigen „SPARFIX“ oder neutrale Wörter.
- 1 Einheit = 1 m, Z oben. Ursprung = vordere linke Gebäudeecke, Eingang bei y = 0. Maße unten in **m**, sofern nicht anders angegeben.
- Jedes Möbel einmal als Vorlage (Collection `FIXTURE_TEMPLATES`, ausgeblendet), aufstellen als **Linked Duplicates**. Collections: `SHELVES`, `COOLING`, `PRODUCE`, `PROMO`, `CHECKOUT`, `SERVICE`, `CARTS`, `SIGNS`, `LIGHTS`.
- Nur Principled BSDF. Low-Poly, Kanten mit 5 mm Fase nur an großen Flächen (Tische, Blenden), Fase auf der Vorlage anwenden.
- **Flüssige Ansicht:** Duplikate ohne eigene Modifier. Ein Gondelmodul als Collection bauen und per Collection-Instanz aufstellen (88 Module, 1 Mesh-Satz). Alle Gitter (Drahtkörbe, TK-Körbe, Einkaufswagen-Korb, Kisten-Wände, Lochblech) als Flächen mit Alpha-Textur statt Einzelstäbe. Zylinder 12 Segmente. Ein Möbelmodul unter 2.000 Dreiecke, Einkaufswagen unter 1.500.

**Lage aller Möbel:** verbindlich nach `docs/regalplan.md` (Version 2). Die Koordinaten unten sind daraus übernommen.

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
- Aufstellung: 8 Reihen, Mittellinie x = 9,7 / 13,3 / 16,9 / 20,5 / 24,1 / 27,7 / 31,3 / 34,9, jeweils y 12,6–26,35 (11 Module à 1,25). Ergibt 2,6 m Gänge.

### 2.2 Kopfregal (Stirnseite) `FX_Endcap`
- 1,0 breit × 0,6 tief × 1,60 hoch, 4 Böden, Front mit Holzblende oben. *Annahme.*
- An beiden Enden jeder Gondelreihe, x = Mittellinie: vorn y 12,0–12,6 (Front bei y = 12,0, zeigt nach −Y), hinten y 26,35–26,95 (Front bei y = 26,95, zeigt nach +Y).
- Variante „Aktion“: oben ein oranges Schild `MAT_Price_Week` 1,0 × 0,02 × 0,35 auf z 1,65.

### 2.3 Kassenregal `FX_Checkout_Rack` (Quengelware)
- Einseitig, 1,25 lang × 0,40 tief × 1,60 hoch, 5 Böden auf z = 0,12 / 0,45 / 0,78 / 1,11 / 1,44, Lochblech-Rückwand, `MAT_Shelf_Grey`, Preisleisten wie Gondel.
- Aufstellung: 4 Stück, je eins an der Ostseite jedes Kassengangs, y 5,6–6,85, Front nach −X: x 31,1–31,5 / 34,1–34,5 / 37,1–37,5 / 40,1–40,5. *Annahme.*
- Das frühere Wandregal bei y = 10 entfällt (es versperrte die Tiefkühl-Gasse).

### 2.4 Palettenplatz Getränke `FX_PalletSpot`
- **Europalette** 1,20 × 0,80 × 0,144 (Norm), `MAT_Pallet`, 3 Kufen, 5 Deckbretter.
- 6 Paletten in einer Reihe an der Rückseite der TK-Reihe West: x 38,6–39,8 (lange Seite in x), y 12,6–17,5 (je 0,8 + 2 cm Luft). *Annahme.*

---

## 3. Kühlung

### 3.1 Kühlwand mit Glastüren `FX_Cooler_Doors` (Milchprodukte, Wurst, Käse)
- Modul 2,50 breit × 1,00 tief × 2,10 hoch, 4 Glastüren je 0,62 breit, schwarze Rahmen `MAT_Cooler_Frame` 4 cm. Korpus `MAT_Cooler_Body`.
- 5 Böden innen auf z 0,30 / 0,65 / 1,00 / 1,35 / 1,70, Innenlicht als senkrechte LED-Linien hinter jedem Türpfosten (`MAT_LED`, Stärke 3, kühlweiß).
- **Blende** über den Modulen in Holzoptik, 0,45 hoch (z 2,10–2,55), davor 3D-Buchstaben 0,25 hoch, 4 cm tief, `MAT_Sign_Text`: Text pro Abschnitt „MILCHPRODUKTE“, „WURST & KÄSE“, „FLEISCH“. Neben dem Text ein einfaches Symbol (Kuh-Silhouette als Strichzeichnung). *Gestaltung nach Fotos neuer Filialen.*
- Aufstellung: entlang der Rückwand, Rückseite an y = 30,6, Front bei y = 29,6, x 1,0–43,5 (17 Module, Modul n ab x = 1,0 + 2,5 × (n − 1)).

### 3.2 Fleisch-Kühlmöbel mit runden Schiebetüren `FX_Cooler_Curved`
- Modul 2,50 × 1,05 × 2,00. Front oben als **Viertelkreis gebogene Glasschiebetüren** (Radius 0,5), unterer Teil gerade. Rahmen schwarz, Innenlicht leicht rosa (#FFD6DC, Stärke 3).
- Ersetzt 3 Module der Kühlwand bei x 26–33,5. *Annahme.*

### 3.3 Tiefkühl-Hochschränke `FX_Freezer_Tall`
- Modul 0,80 breit × 0,95 tief × 2,10 hoch, 1 Glastür mit beheiztem schwarzem Rahmen, 5 Gitterkörbe innen (`MAT_Steel`, Flächen mit Gitter-Alpha-Textur), Innenlicht kaltweiß.
- Blende oben wie 3.1 mit Text „TIEFKÜHL“.
- Aufstellung als **Gasse zur Kasse**: zwei Reihen, Türen zueinander. Reihe West: Rückseite bei x = 39,8, Front x = 40,75, Türen nach +X. Reihe Ost: Rückseite bei x = 44,7 (an der Wand), Front x = 43,75, Türen nach −X. Je y 11,8–26,2 (18 Module). Gangbreite dazwischen 3,0 m. Die Gasse beginnt am hinteren Quergang und endet im Warteraum vor den Kassen.

### 3.4 Tiefkühltruhe offen (Aktion, optional) `FX_Freezer_Chest`
- **Entfällt** in dieser Filiale: Im neuen Filialkonzept fallen die Truhen weg, und in der 3,0-m-Gasse wäre kein Platz.

---

## 4. Obst, Gemüse, Brot

### 4.1 Stufenregal Obst/Gemüse `FX_Produce_Tier`
- 2,40 breit × 1,30 tief × 1,40 hoch (hinten) / 0,75 hoch (vorne). 3 schräge Stufen (Neigung 15°), Korpus komplett **Holzoptik** `MAT_Wood_Light`.
- Auf jeder Stufe 4 **Obstkisten** `FX_Crate`: 0,60 × 0,40 × 0,18 (Euro-Format), grün `MAT_Crate_Green`, Wände als Gitter (Alpha-Muster).
- Oben an der Rückkante eine schwarze Preistafel-Leiste 2,40 × 0,03 × 0,12 mit großen weißen Preisschildern 0,20 × 0,10.
- Aufstellung: 5 Stück an der linken Wand, Rückseite bei x = 0,3, Front bei x = 1,6, y 12,0–24,0, Front nach +X.

### 4.2 Obst-Insel `FX_Produce_Island`
- 2,40 (in y) × 1,60 (in x) × 0,90, Tisch in Holzoptik mit 4 schrägen Kistenfächern pro Seite. 3 Stück frei stehend, x 4,6–6,2, Mitte y = 14 / 18 / 22.

### 4.3 Saison-Palette `FX_Promo_Crate_Pallet`
- Europalette mit rot-grünem Holz-Aufsatzkasten 1,20 × 0,80 × 0,60 (z. B. für Clementinen). 1 Stück bei (7,4, 10,8), lange Seite in x, am Ende des Eingangsgangs.

### 4.4 Backstation `FX_Bakery`
- Wandmodul 3,60 breit × 0,70 tief × 2,10 hoch, Holzoptik. 4 Spalten × 5 Reihen Fächer mit **Klappen aus Glas** (je 0,80 × 0,35, Scharnier oben, schwarzer Rahmen), dahinter Fächer mit Gitterboden. Unten Fach für Tüten und Zangen. Oben Leuchtschild „BACKSTUBE“ 3,60 × 0,05 × 0,35 in `MAT_Wood_Dark` mit weißer Schrift.
- Davor Brötchen-Rondell (Zylinder Ø 2,4 × 1,9, Fächer mit Klappen) bei (4,5, 25,5) laut Hauptplan.
- Aufstellung Wandmodul: Rückseite an der linken Wand x = 0,3, y 25,0–28,6, Front nach +X. *Annahme.*

---

## 5. Aktionsflächen

### 5.1 Aktionsblock `FX_Promo_Block`
- 4 Europaletten im Quadrat (2,40 × 1,60), darauf Kartonstapel bis 1,40 hoch (Waren später). Oben ein hängendes Schild 2,0 × 0,02 × 0,50, `MAT_Price_Week` mit weißer Schrift „WOCHEN-HIT“, an 2 Seilen von der Decke auf z 3,0.
- 2 Stück im **Aktionsfeld** (x 22,5–28,0, zwischen Feuerwerk und Kassen): Mitte (25,25, 4,3) und (25,25, 7,3), lange Seite in x. *Annahme.*

### 5.2 Non-Food-Wühltisch `FX_Promo_Table`
- 2,00 × 1,00 × 0,80, Korpus weiß, Rand 0,15 hoch, innen Gitterkorb. 3 Stück: Mitte (25,25, 1,6) im Aktionsfeld (lange Seite in x), Mitte (39,3, 20,5) und (39,3, 23,5) an der Rückseite der TK-Reihe West (lange Seite in y). *Annahme.* Der hintere Quergang vor der Kühlwand bleibt frei.

### 5.3 Feuerwerk-Bereich
- Schon im Hauptplan (x 9,5–21,5, y 0,6–9,0, östlich vom freien Eingangsgang x 2–8,5). Hier nichts zusätzlich bauen.

---

## 6. Kasse, Service, Wagen

### 6.1 Kassentisch `FX_Checkout`
- Gesamt 4,50 lang (in y) × 1,00 breit × 0,90 hoch, `MAT_Counter`.
- Vorderer Teil: **Förderband** 2,40 × 0,50, `MAT_Belt`, mit Warentrenner-Ablage. Mitte: Kassierplatz mit Scanner-Glasplatte 0,30 × 0,30, Kassenbildschirm 0,30 × 0,22 auf Arm (z 1,20), Kartenterminal. Hinten: Ablage 1,20 lang, zweigeteilt durch eine schwenkbare Trennstange (`MAT_Steel`).
- Sitzplatz für Personal mit Drehstuhl (schwarz) auf der Westseite.
- **Kassennummer:** Mast Ø 0,05 × 2,4 mit Leuchtkasten 0,30 × 0,10 × 0,30 oben, grün leuchtende Ziffer (#3BD16F, Emission 4).
- Aufstellung: 4 Stück, Mittellinie x = 29,0 / 32,0 / 35,0 / 38,0, y 2,5–7,0, Band am Nordende (Kunde kommt aus dem Warteraum y 7,0–11,8). Kassengang je östlich des Tisches, 2,0 m breit. Kasse 4 steht vor dem Ausgang (x 37,4–38,6), dazwischen 2,2 m frei.

### 6.2 SB-Kasse `FX_SelfCheckout`
- Säule 0,60 × 0,60 × 1,00 mit Bildschirm 0,40 × 0,30 (geneigt 20°, z 1,25), Scanner-Fläche oben, seitliche Ablage 0,45 × 0,45 mit Waage. Farbe dunkelgrau #2B2B2B, kleines Leuchtband oben `MAT_Brand_Blue`.
- 4 Stück in 2 × 2 Anordnung, x = 41,5 / 43,0, y = 3,5 / 5,5 (südlich der Tiefkühl-Gasse). *Annahme.*

### 6.3 Pfandautomat `FX_Bottle_Return`
- **In die Wand eingebaut**: Gehäusefront 0,90 breit × 1,90 hoch, grau #8E9499, runde Einwurföffnung Ø 0,22 auf z 1,05, darüber Bildschirm 0,20 × 0,15, daneben Anleitungstafel 0,30 × 0,45 in blau/gelb (fiktiv, ohne Logo), Bon-Ausgabe auf z 1,25. Umgebende Wand weiß gefliest (Fliesen 0,30 × 0,60).
- Aufstellung: im Windfang an der linken Wand, Front bei x = 2,05 nach +X, Mitte y = 2,0. Alternativ rechts vom Eingang. *Annahme.*

### 6.4 Einkaufswagen `FX_Cart`
- **Maße (üblicher 180-Liter-Wagen):** 1,032 lang × 0,595 breit × 1,025 hoch, Rollen Ø 0,125, Korbvolumen 180 l. Stapeltiefe pro Wagen **0,187 m** (Wagen schieben sich ineinander).
- Korb als Gitterflächen mit Alpha-Textur (Drahtbild 5 mm, `MAT_Steel`), Klappe hinten, Kindersitz-Klappe blau #2F4F8F, Schiebegriff Kunststoff blau Ø 0,035, Pfandschloss mittig am Griff (gelb #FFD200, 0,08 × 0,05 × 0,04).
- **Reihe draußen:** im Unterstand, ab (−1,5, −2,5) nach −X, Abstand 0,187 m (das korrigiert die 0,30 m im Hauptplan).

### 6.5 Einkaufskorb und Korbständer `FX_Basket`
- Korb 0,43 × 0,30 × 0,22, Kunststoff rot `MAT_Basket_Red`, Gitterwände, 2 schwarze Bügelgriffe.
- Ständer: Stapel aus 12 Körben (Versatz z 0,05) auf einem Rollboden 0,45 × 0,32. 2 Ständer innen neben der Innentür: (2,6, 4,4) und (7,4, 4,4).

### 6.6 Sonstiges
| Name | Form / Maß | Position |
|---|---|---|
| `FX_Rollcontainer` | Gitter-Rollwagen 0,72 × 0,80 × 1,60, verzinkt | 3 Stück im Lager neben der Tür, x 46–48, y 27–29 (nicht im Gang) |
| `FX_Magazine_Rack` | Zeitschriftenständer 0,60 × 0,35 × 1,50, dunkelgrau, 4 schräge Fächer | (0,7, 6,0), Rücken zur Seitenverglasung |
| `FX_Extinguisher` | Zylinder Ø 0,15 × 0,55 rot, Wandhalter, Schild 0,20 × 0,20 rot | alle 15 m an Wänden, z 0,9 |
| `FX_Exit_Sign` | Leuchtschild grün 0,40 × 0,05 × 0,20, Emission | über Ausgang (38, 0,3, 2,6) und Lagertür |
| `FX_Mirror` | Rundspiegel Ø 0,6 an der Decke | an den Enden der Gänge, z 3,0 |
| `FX_Floor_Sticker` | Kreis Ø 0,5, rot-weiß, 1 mm hoch | vor dem Aktionsblock |
| `FX_Bin` | Mülleimer Edelstahl Ø 0,35 × 0,70 | hinter den Kassen bei (40,0, 1,2) |

---

## 7. Schilder und Licht

### 7.1 Schilder
- **Rundes Hängeschild Obst** `FX_Sign_Ring`: Ring Ø 2,0, Höhe 0,45, Wandstärke 0,05, Holzoptik, Text rundum „OBST & GEMÜSE – FRISCH VOM MARKT“. Mitte bei (5, 18, 3,4), an 3 Seilen.
- **Gang-Tafeln** `FX_Sign_Aisle`: Holzbrett 1,20 × 0,03 × 0,40 mit abgerundeten Ecken, dunkle Schrift, über jedem Gang (Gangmitten x 11,5 / 15,1 / 18,7 / 22,3 / 25,9 / 29,5 / 33,1) bei y 12,3 auf z 2,8, an 2 Seilen. Texte z. B. „KONSERVEN“, „NUDELN & SAUCEN“, „SÜSSES“, „GETRÄNKE“, „DROGERIE“, „FRÜHSTÜCK“.
- **Wandgrafik** über der Kühlwand: Bildstreifen 0,8 hoch (fiktive Motive, z. B. Bauernhof) auf z 2,6–3,4.

### 7.2 Licht
- **Decke:** abgehängt, z 4,5, Farbe Dunkelgrau #3C3F42 oder Holzlamellen `MAT_Wood_Light` (Variante neue Filiale).
- **LED-Lichtlinien** `FX_LED_Line`: 0,06 breit × 0,06 hoch, in Gangrichtung (y 12,6–26,35), unter der Decke auf z 4,4, über jeder Gangmitte: x 7,7 / 11,5 / 15,1 / 18,7 / 22,3 / 25,9 / 29,5 / 33,1 / 37,0. `MAT_LED` + je Linie ein Area-Light (Rechteck 0,06 × 13,75 m, 4000 K, 600 W).
- Über Obst/Gemüse zusätzlich runde Spots (Ø 0,15) im 1,5-m-Raster, 3000 K.
- In Kühl- und TK-Möbeln Innenlicht als Emission (schon in Abschnitt 3).

---

## 8. Abnahme
- [ ] Skript läuft fehlerfrei. Alle gleichen Möbel sind Linked Duplicates.
- [ ] Kein echtes Logo oder Markenname.
- [ ] Gondeln 1,80 m hoch mit Holzblende, Preisleisten mit ESL-Schildern, 2,6-m-Gänge.
- [ ] Keine Überschneidung: Eingangsgang x 2–8,5, vorderer Quergang y 9–12 und hinterer Quergang y 26,95–29,6 sind frei von Möbeln (Prüfung per Bounding-Box im Skript).
- [ ] Kühlwand hinten mit Glastüren und Holzblende mit 3D-Schrift. Tiefkühl-Hochschränke als Gasse vor den Kassen.
- [ ] Obst in grünen Kisten auf Holz-Stufenregalen links, Backstation mit Klappen, rundes Hängeschild.
- [ ] 4 Kassen mit Band und Leuchtnummer, 4 Kassenregale, 4 SB-Kassen, Pfandautomat in der Wand, Wagen und Körbe.
- [ ] LED-Lichtlinien über den Gängen. 3 Kontrollbilder liegen vor.
