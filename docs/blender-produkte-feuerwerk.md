# AUFTRAG AN DICH (Terminal-Agent)

Fülle im Blender-Discounter „SPARFIX“ den **Feuerwerk-Bereich** mit Produkten:
1. Gibt es `build_sparfix.py` / `sparfix.blend` schon, erweitere das Skript um eine Funktion `build_fireworks_products()` und rufe sie nach dem Bau des Feuerwerk-Bereichs auf. Die bisherigen Platzhalter-Kartons `FW_Box_S`, `FW_Box_M`, `FW_Box_L`, `FW_Rocketset`, `FW_Fountain` werden gelöscht und durch die Produkte unten ersetzt. Gibt es das Skript nicht, schreibe `build_fireworks_products.py`, das nur die Möbel aus Abschnitt 2 plus alle Produkte in eine leere Szene baut.
2. Ausführen mit `blender --background --python <skript>.py`, `.blend` speichern, zwei Kontrollaufnahmen rendern: `renders/feuerwerk_regal.png` (Kamera (10.0, 6.9, 1.6), Blick nach +X in den Gang zwischen `FW_Shelf_Row_A` und der Nordseite von `FW_Shelf_Row_B`; zweites Bild `renders/feuerwerk_jugend.png` von (15.5, 2.0, 1.6) nach +Y auf die Südseite von Reihe B) und `renders/feuerwerk_truhen.png` (Kamera (15.5, 3.6, 1.7), Blick nach −Y, leicht nach unten auf die Aktionstruhen).
3. Prüfe die Abnahme in Abschnitt 7.

**Regeln:**
- Es sind reine **3D-Requisiten**: geschlossene Kartons, Röhren und Folienbeutel. Kein Innenleben, keine Zündschnüre, keine Funktion. Nichts davon ist eine Bauanleitung.
- Alle Produkte sind **erfundene Nachmache-Marken**. Keine echten Logos, keine echten Markennamen, keine Fotos. Man soll am Aussehen (Form, Größe, Farben, Aufbau der Packung) erkennen, welche Art Produkt gemeint ist, aber Name und Design sind geändert.
- Die zwei Hersteller-Marken im Spiel: **WECKO** (größter Anteil) und **NIKKO**. Keine anderen Herstellernamen verwenden.
- 1 Einheit = 1 m. Maße unten in **cm**, im Skript durch 100 teilen.
- Jedes Produkt einmal als Vorlage bauen (Collection `PRODUCT_TEMPLATES`, ausgeblendet), im Laden nur **Linked Duplicates**. Collection für alles Sichtbare: `FIREWORKS_PRODUCTS`.
- **Flüssige Ansicht:** Modifier (Fase, Subdivision, Displace) nur auf der Vorlage und dort anwenden (Apply); Duplikate tragen keine Modifier. Lange gleiche Reihen (Dosen, Flaschen, Kartons, Palettenlagen) per Geometry Nodes „Instance on Points“. Eine Ware unter 300 Dreiecke, Rundkörper 12 Segmente, Etiketten einer Abteilung in einem gemeinsamen Texture-Atlas.
- Etiketten: pro Produkt ein Bild (512 × 512 px) im Skript über `bpy.data.images.new` erzeugen und mit Pixeln füllen: Hintergrund-Verlauf, Farbflächen, Bänder und das „Effektbild“ aus einfachen Formen (Kreise aus Punkten = Kugelbombe, Strahlen vom Mittelpunkt = Fächer/Palme, gebogene Linien = Schweif, Sterne = 4- oder 5-zackige Polygone). Schrift direkt ins Etikett-Bild malen (keine Text-Objekte auf Waren, sonst ruckelt die Ansicht). Kein Text kleiner als 1 cm, sonst weglassen.
- Low-Poly: Kartons als Box mit 2 mm Fase, Röhren 12 Segmente, Folienbeutel als Box mit Displace (Stärke 3 mm) und oben 2 cm flacher Schweißnaht.
- Jedes Produkt bekommt auf der Vorderseite unten links ein kleines graues Feld (3 × 2 cm, #DADADA) als „Prüfzeichen-Feld“ ohne Inhalt und oben rechts ein Kategorie-Schild: **F2** weißer Kreis Ø 3,5 cm mit schwarzer Schrift, **F1** grüner Kreis #2E9E3E mit weißer Schrift.

**Hinweis:** Alle Maße und alle Farbwerte sind **Schätzungen** [Annahme]. Produktfotos konnte ich für diese Abteilung nicht ansehen. Belegt sind nur: Art des Artikels, Stückzahl bzw. Schusszahl (wo genannt) und dass Batterien, Raketensortimente, Knallsortimente und Jugendfeuerwerk zum Sortiment gehören. Designs folgen dem üblichen Stil von Discounter-Feuerwerk (dunkler Grund, leuchtende Effektbilder, große Schusszahl) und sind deshalb ebenfalls Annahme. Die genaue Belegung ist eine Annahme.

---

## 1. Lage im Laden

- **Feuerwerk-Bereich** drinnen gleich rechts vom Eingang, x 9,5–21,5, y 0,6–9,0. Westlich davon bleibt der Eingangsgang x 2–8,5 frei, die Gänge des Bereichs öffnen sich zum Eingang.
- `FW_Shelf_Row_A`: einseitig, Mitte (15.5, 8.55), um Z 180° gedreht, Front zeigt nach −Y (Front y 8,1, Rückseite y 9,0), 6 Module à 2 m (x 9,5–21,5). Module von links nach rechts (Blick nach +Y): **A1** x 9,5–11,5, **A2** x 11,5–13,5, **A3** x 13,5–15,5, **A4** x 15,5–17,5, **A5** x 17,5–19,5, **A6** x 19,5–21,5.
- `FW_Shelf_Row_B`: doppelseitig, Mitte (15.5, 4.8), x 11,5–19,5, y 3,9–5,7, 4 Module: **B1** x 11,5–13,5, **B2** x 13,5–15,5, **B3** x 15,5–17,5, **B4** x 17,5–19,5. Gang zu Reihe A y 5,7–8,1, Gang zu den Truhen y 1,5–3,9 (je 2,4 m). Südseite (Front zeigt nach −Y, zum Eingang) = **BS**, Nordseite (Front zeigt nach +Y, zu Reihe A) = **BN**.
- Aktionstruhen `FW_PromoChest_01..03` (x 12.8 / 15.5 / 18.2, y 1.05) an der Glasfront, nah am Eingang mit den Einkaufswagen.
- Karton-Aufsteller `FW_Display_01..04` an den Enden von Reihe B: (11.0, 4.4), (11.0, 5.2) lila, (20.0, 4.4), (20.0, 5.2) gelb.
- Je Regalboden 3 schräge Drahtkörbe (0,64 × 0,80 m, vorn 10 cm, hinten 22 cm hoch). Korb **1** links, **2** Mitte, **3** rechts (vom Gang aus gesehen).

## 2. Möbel (nur bauen, falls noch nicht vorhanden)

**Regalmodul `FW_Shelf`** (2,0 × 0,9 × 1,6 m): Seitenwangen und Sockel `MAT_Shelf_DarkMetal` (#3A3D40, Metallic 0.6, Rough 0.45), Rückwand `MAT_Shelf_WoodBack` (#C9B08A). 3 Böden auf z = 0,12 / 0,62 / 1,12. Je Boden 3 Drahtkörbe aus dünnen Zylindern (Ø 4 mm, verzinkt #B9BEC2, Metallic 1.0), Korbboden um 8° nach vorn geneigt. Am Korb vorn ein elektronisches Preisschild 10 × 6 cm (weiß, dunkles Anzeigefeld #2B2B2B).

**Aktionstruhe `FW_PromoChest`** (2,2 × 0,9 × 0,85 m), oben 15 cm tiefe Mulde. Korpus Gelb #FFD200, Front mit drei blauen Kreisen #1F4E9C (Ø 40 cm), Kante oben weiß. Mulde innen Pappe #B0855A.

**Karton-Aufsteller `FW_Display`** (0,6 × 0,4 × 1,6 m): 4 Fächer auf z 0,05 / 0,45 / 0,85 / 1,25, oben Kopfschild 0,6 × 0,02 × 0,30. Zwei Stück Lila #5B2A86 mit gelben Sternen, zwei Stück Gelb #FFD200 mit roten Strahlen.

**Ausverkauft-Schild `FW_SoldOut`**: rotes Rechteck 15 × 0,3 × 8 cm, #D6001C, weiße Schrift „AUSVERKAUFT“, steckt vorn im Korb.

---

## 3. Batterien (Kategorie F2)

Batterien sind würfelige oder flache Kartons mit Pappdeckel oben. Oben auf jedem Karton ein runder schwarzer Aufkleber Ø 4 cm (nur Fläche, kein Text) und ein gelber Warn-Streifen 2 cm breit über die Oberseite (#FFD200 mit schwarzer Schrift „ACHTUNG“ nur wenn ≥ 1 cm Platz). Vorderseite: großes Effektbild oben, Produktname groß in der Mitte, Schusszahl in einem Stern- oder Kreisfeld.

Spalten: **Name im Spiel** | erkennbares Vorbild (nur zur Orientierung, nicht ins Modell schreiben) | Form und Maß (B × T × H in cm) | Design.

### 3.1 Verbund-Batterien (groß)
| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **WECKO Verbund „Rising Rainbows“**, 93 Schuss | größte Verbund-Batterie des Discounters, Aktionspreis mit App | Flacher Quader 48 × 30 × 22, an der Oberseite zwei Tragegriff-Schlitze (Ausschnitt 10 × 2) | Schwarzblau-Verlauf #0B0F2E → #1A2470. Oben ein Regenbogen-Fächer aus 7 Strahlen (rot #E8202A, orange #F28C1A, gelb #FFD43B, grün #3BB54A, türkis #23B5C8, blau #2D5BD6, lila #8B3FC7). Name in weißer, kursiver Großschrift mit Regenbogen-Unterstrich. Rechts ein goldener Stern #F2B705 mit „93“ in Schwarz und darunter „SCHUSS“. Unten links weiße Schrift „WECKO“ auf rotem Querbalken #C8102E. Seiten: dieselbe Farbe, auf jeder Seite ein kleines Effektbild. |
| **WECKO Verbund „Nightbreak“**, 53 Schuss | Verbund-Batterie mittlere Größe | Quader 40 × 26 × 20 | Oben Nachthimmel #08142B, unten Morgenrot-Verlauf #E8582A → #F5B342 (untere 40 %). Gelbe Kugelbomben aus Punkten. Name weiß mit orangem Schatten. Rundes Feld rot #C8102E mit weißer „53“. |
| **WECKO Verbund „Magic Swing“**, 72 Schuss | Verbund-Batterie | Quader 42 × 26 × 20 | Dunkellila #2A0F45, pinke #E83E8C und türkise #22C4D6 Wirbel-Linien quer über die Front. Name in silberner Schrift #D0D4DA, Metallic 0.8. Gelber Stern mit „72“. |
| **NIKKO Verbund „Fantastic Night“** | Verbund-Effekt-Batterie der Zweitmarke | Quader 38 × 24 × 20 | Tiefschwarz #0A0A0A mit großem rotem Kreis-Effekt #E2231A in der Mitte, Strahlen in Gold #E8B020. Oben links weißes Feld 12 × 4 mit schwarzer Schrift „NIKKO“. Name in Gelb #FFE14D. |

### 3.2 XXL-Batterien und Fächer
| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **WECKO XXL „Last Countdown“**, 72 Schuss | XXL-Multi-Effekt-Fächer-Batterie | Flacher, breiter Quader 46 × 22 × 18 (Fächer = Röhren schräg, daher breit) | Schwarz #111111. Großes rotes Digital-Display-Motiv #FF2A1A: Ziffern „00:10“ als Rechtecks-Segmente. Darüber weißer Fächer aus 9 Strahlen. Name in Weiß, Wort „Countdown“ in Rot. Gelber Stern „72“. |
| **WECKO XXL „Big Shock“**, 51 Schuss | XXL-Multi-Effekt-Batterie | Würfel 30 × 30 × 24 | Grellgrün-Verlauf #1FA83A → #0B4D1B. Mitte gelbes Explosions-Polygon (12 Zacken) #FFE600 mit rotem Namen #D0021B. Weißer Kreis „51“. |
| **WECKO XXL „Rainbow Fan“**, 30 Schuss | XXL-Multi-Effekt-Fächer-Batterie | Breiter Quader 40 × 16 × 18 | Weißer Hintergrund #F5F5F5 mit Regenbogen-Fächer von unten Mitte. Name dunkelblau #1A2470. Einzige Batterie mit hellem Grund. |
| **WECKO XXL „Goldhand“**, 25 Schuss | XXL-Gold-Glitzer-Fächer-Batterie | Breiter Quader 38 × 15 × 18 | Schwarz #0E0E0E mit goldenen Funken (#E8B020, Metallic 0.7), goldene Hand-Silhouette als Strichzeichnung. Name in Gold, Prägung als 1 mm erhabener Text. |
| **WECKO XXL „Beastkeeper“**, 54 Salven | XXL-3-Stufen-Batterie | Würfel 30 × 30 × 26 | Dunkelrot #5A0A0A, Monster-Kopf als einfache Silhouette (Dreiecks-Hörner, zwei gelbe Augen #FFD200). Schrift „3 STUFEN“ in weißem Band. Name in rauer Großschrift orange #F26A1B. |
| **WECKO XXL „Superfling“** | XXL-Multi-Effekt-Fächer-Batterie | Breiter Quader 40 × 16 × 18 | Himmelblau #2A9DF4, weiße Comic-Wolke mit gelbem Blitz, Name rot #E2231A mit gelbem Rand. |
| **WECKO XXL „Fire Essence“** | XXL-Multi-Effekt-Fächer | Breiter Quader 40 × 16 × 18 | Verlauf Orange #F25C05 → Schwarz. Flammen-Polygone gelb/rot. Name in weißer Schreibschrift. |
| **WECKO XXL „Hotshot Wagehals“** | XXL-Knister-Bukett-Fächer | Breiter Quader 38 × 15 × 18 | Schwarz mit rot-weißen Zielscheiben-Ringen. Name in Rot #D0021B, weiß umrandet. |

### 3.3 Kleine und mittlere Batterien
| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **NIKKO „Jesters Inferno“**, 25 Schuss | Effekt-Batterie mit Narren-Motiv | Würfel 18 × 18 × 16 | Lila #4B1D7A, grinsendes Narrengesicht als Kreis mit Zackenhut (rot/gelb). Name grün #6BD425. „NEU“-Sticker rot. |
| **NIKKO „Master Blaster“** | Effekt-Batterie | Würfel 20 × 20 × 16 | Schwarz, blaue Blitz-Linien #1E90FF, Name in Chrom-Silber. |
| **NIKKO „Pyro Conversation“**, 24 Effekte | Effekt-Batterie | Würfel 20 × 20 × 16 | Dunkelgrün #0F3D2E, zwei Sprechblasen aus Funken (gelb, weiß). Name weiß. |
| **WECKO „Code Rain“**, 14 Schuss | Multi-Effekt-Fächer-Batterie | Quader 24 × 12 × 14 | Schwarz mit grünen senkrechten Punkt-Spalten #00D84A (Code-Regen-Optik). Name in Grün. |
| **WECKO „Stormy Twist“** | Wirbel-Batterie | Würfel 20 × 20 × 15 | Dunkelblau #0D2A5C mit weißer Spirale. Name gelb. |
| **WECKO „Sky Jewels“** | Brillant-Batterie | Würfel 22 × 22 × 16 | Dunkelviolett #22093D mit Edelstein-Rauten (rot, grün, blau, Metallic 0.5). |
| **WECKO „Heavenly Glow“**, 36 Schuss | Multi-Colour-Goldglanz-Batterie | Würfel 18 × 18 × 14 | Nachtblau #101E4A, goldene Palmen-Effekte. Name gold. |
| **WECKO „Gargoil“** | Brokat-Glitzer-Batterie | Würfel 14 × 14 × 12 | Steingrau #4A4A4A mit Wasserspeier-Silhouette, goldene Funken. |
| **WECKO „Yin Yan“** | Multi-Colour-Batterie | Würfel 12 × 12 × 11 | Hälfte schwarz, Hälfte weiß (S-förmige Trennlinie), bunte Punkte. |
| **WECKO „Wiking“**, 16 Schuss | Multi-Colour-Knister-Batterie | Würfel 12 × 12 × 11 | Rot #B5121B, Wikingerhelm (grau mit weißen Hörnern) in der Mitte. |
| **WECKO „Laser Beam“** | Brillant-Fontänen-Batterie | Würfel 12 × 12 × 11 | Schwarz mit grünen und roten Laser-Linien diagonal. |
| **WECKO „Flashback“**, 100 Schuss | Leucht-Kometen-Knister-Batterie | Flacher Quader 20 × 20 × 8 (viele dünne Röhren) | Neon-Pink #FF2E93 und Cyan #00E5FF auf Schwarz, Retro-Gitter-Linien. Großes „100“. |
| **WECKO „Big Boom“**, 16 Schuss | kleinste Knister-Batterie zum Einstiegspreis | Würfel 10 × 10 × 10 | Gelb #FFD200 mit roter Comic-Schrift „BOOM“. Kleiner weißer Kreis „16“. |
| **WECKO „Discoverer“** | Feuertopf-Kombi-Batterie, sehr günstig | Würfel 9 × 9 × 9 | Orange #F28C1A, einfache weiße Funken. |

---

## 4. Raketen, Knaller und Leuchtfeuerwerk

### 4.1 Raketensortimente (F2)
Raketensortimente sind **lange flache Kartons** mit Sichtfenster vorn (Folie, Material Glas mit Rough 0.2, darunter die Raketenköpfe als Kegel Ø 4–6 cm in Reihe, Stäbe nicht sichtbar). Liegen in Truhen, stehen im Aufsteller hochkant.

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **NIKKO Raketensortiment „Legends of Fire“**, 37 Teile | großes Raketensortiment der Zweitmarke | Langer Karton 100 × 28 × 12, Fenster 70 × 12 | Rot #C8102E mit Flammen-Rand gelb. Drei Helden-Silhouetten (schwarz) links. Name in Gelb mit schwarzem Rand. |
| **WECKO Raketensortiment „World Master“** | Raketensortiment | Langer Karton 95 × 25 × 12, Fenster 65 × 10 | Dunkelblau #12245E, goldener Pokal-Umriss links, Weltkugel als Kreis mit Linien. Name in Gold. |
| **WECKO „Rocket Squad“**, 12 Teile | Kugel- und Effekt-Raketensortiment | Langer Karton 90 × 24 × 12 | Schwarz mit silbernen Kugelbomben, Name in Weiß, Band unten rot. |
| **NIKKO „Phantoms & Spirits“**, 11 Teile | Raketensortiment mit Geister-Motiv | Langer Karton 85 × 22 × 10 | Dunkelgrün #0B2E1E, blasse Geisterformen #CFE8D6 (40 % Deckkraft), Name in Hellgrün. |
| **NIKKO „Golden Knight“**, 5 Teile | kleines Gold-Raketensortiment | Karton 80 × 16 × 9 | Schwarz mit goldenem Helm. Name gold. |
| **WECKO „Rocket Skyline“**, 8 Teile | kleines Raketensortiment | Karton 80 × 18 × 9 | Lila-Verlauf, Stadt-Silhouette unten. |
| **WECKO „Golden Leopard“**, 10 Stück | Gold-Glamour-Raketen | Karton 80 × 18 × 9 | Schwarz mit goldenem Raubkatzen-Muster (Flecken). |

### 4.2 Knallsortimente und Bombenrohre (F2)
| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **WECKO „Krachergewitter“** | großes Knall-Sortiment zum kleinen Preis | Folienbeutel 30 × 8 × 40 mit Eurolochung oben | Transparente Folie, darin rote Pappröhrchen-Bündel als Zylinder-Gruppen. Vorn Papp-Einleger 28 × 12: Rot #D0021B mit gelber Blitz-Schrift. |
| **WECKO „Flash Bum“**, 10 Stück | Knallbombetten | Kleiner Karton 14 × 6 × 10 | Silber #C0C4C8 Metallic 0.6, schwarze Explosions-Wolke. |
| **NIKKO „Double Smasher“** | Bombenrohre | Schachtel 20 × 10 × 6 | Schwarz mit roten Doppelblitzen. |
| **NIKKO „Monster Shots“** | Bombenrohr-Sortiment | Schachtel 22 × 12 × 7 | Giftgrün #7ED321 mit Monster-Augen auf Schwarz. |

### 4.3 Leucht- und Bodenfeuerwerk, Fontänen
| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **WECKO Premium-Vulkan-Sortiment** | Vulkane (4 Sorten im Set) | Schachtel 26 × 14 × 18, 4 Kegel durch Fenster sichtbar (Kegel Ø 6, H 14) | Weiß mit Silber/Gold/Bunt-Feldern; eine Variante pink mit Einhorn-Silhouette. |
| **WECKO „Leuchtparade“** | Leuchtfeuerwerk-Sortiment | Schachtel 30 × 20 × 8 | Blau #1F4E9C, bunte Fontänen-Bögen. |
| **WECKO „Magic Crate“**, über 50 Teile | Leuchtfeuerwerk-Kiste | Karton 40 × 28 × 12 | Lila #5B2A86 mit gelben Sternen, Zauberhut-Symbol. |
| **WECKO „Super Sound“**, über 200 Teile | Feuerwerks-Sortiment Premium | Karton 45 × 30 × 15 | Schwarz mit roter Schallwelle, Name in Chrom. |

---

## 5. Jugendfeuerwerk (Kategorie F1, ab Dezember im Regal)

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **WECKO „Fun Area“**, über 270 Teile | großes Jugendfeuerwerk-Sortiment | Karton mit Tragegriff 40 × 14 × 30 | Hellblau #4FC3F7, bunte Comic-Sterne, lachende Rakete als Figur. Grünes F1-Schild. |
| **WECKO „Pyro-Mix Kids“**, über 165 Teile | Kinder-Sortiment | Karton 30 × 10 × 22 | Gelb #FFE14D, große bunte Buchstaben. |
| **NIKKO „Little Beast“**, über 180 Teile | Fontänen-Konvolut | Folienbeutel 28 × 8 × 36 | Orange #F28C1A Einleger mit niedlichem Monster (grün). |
| **WECKO „Little Critters“** | Jugendfeuerwerk-Kiste | Karton 26 × 10 × 20 | Türkis #26C6DA, kleine Tier-Silhouetten. |
| **WECKO „Zauberfunken“**, 10 Stück | Wunderkerzen | Flache Schachtel 30 × 6 × 1,5 (lang, dünn) | Dunkelblau #10226B, goldene Funken-Sterne, Fenster zeigt graue Stäbe. |
| **WECKO Knallerbsen**, 2 × 25 | Knallerbsen | Zwei kleine Schachteln je 6 × 4 × 3, zusammen in Folie | Rot-weiß gestreift. |
| **WECKO „Dicke Brummer“** | Bodenkreisel | Schachtel 12 × 4 × 8 | Grün #3BB54A mit Kreisel-Spirale gelb. |
| **WECKO Bengalische Handfackel** | Handfackel | Röhre Ø 3 × 30 mit Griff (unteres Drittel braun #8B5A2B) | Rot #D0021B mit weißem Etikett-Band. Gruppen à 10 in einem Papp-Köcher 12 × 12 × 20. |
| **WECKO „Rainbow Pack“**, 6 Teile | Fontänen-Sortiment | Schachtel 24 × 8 × 16 | Weiß mit Regenbogen-Band schräg. |
| **WECKO Knatterlunten**, 25 Stück | Knatterlunten | Folienbeutel 18 × 2 × 24 | Gelber Einleger, rote Schrift. |
| **WECKO „Party Fun Bag“** | Tischfeuerwerk-Beutel | Folienbeutel 22 × 6 × 30 | Pink #FF4FA3 Einleger, Konfetti-Punkte bunt, Sektglas-Symbol. |

---

## 6. Belegung

Produkte stehen bis 2 cm hinter der Korbkante, nach hinten auffüllen. Schräger Korb: Kartons kippen mit der Korbneigung (8°). Abstand zwischen Produkten 1 cm. Kleine Würfel (≤ 14 cm) bis zu 2 Lagen hoch. Zwischen Sorten im selben Korb ein Trennstab.

### 6.1 `FW_Shelf_Row_A` (Front nach −Y)
| Boden (z) | A1 | A2 | A3 | A4 | A5 | A6 |
|---|---|---|---|---|---|---|
| 1,12 | Big Boom (K1), Wiking (K2), Yin Yan (K3) | Laser Beam, Gargoil, Discoverer | Heavenly Glow, Sky Jewels, Stormy Twist | Code Rain, Flashback, Jesters Inferno | Master Blaster, Pyro Conversation | Flash Bum, Double Smasher, Monster Shots |
| 0,62 | Goldhand (K1+2), Rainbow Fan (K3) | Last Countdown (K1+2), Superfling (K3) | Fire Essence (K1+2), Hotshot Wagehals (K3) | Big Shock (alle 3) | Beastkeeper (alle 3) | Krachergewitter hängend am Korb-Rand (K1–3) |
| 0,12 | Rising Rainbows (2 nebeneinander über K1–3, Körbe hier ohne Trennstab) | Rising Rainbows | Nightbreak | Nightbreak | Magic Swing | Fantastic Night |

### 6.2 `FW_Shelf_Row_B`
| Seite / Boden | B1 | B2 | B3 | B4 |
|---|---|---|---|---|
| BS 1,12 | Zauberfunken, Knallerbsen, Dicke Brummer | Knatterlunten, Party Fun Bag, Rainbow Pack | Little Critters, Pyro-Mix Kids | Little Beast, Handfackel-Köcher |
| BS 0,62 | Fun Area | Fun Area | Pyro-Mix Kids | Little Critters |
| BS 0,12 | Magic Crate | Super Sound | Leuchtparade | Vulkan-Sortiment |
| BN 1,12 | Big Boom, Wiking | Yin Yan, Laser Beam | Code Rain, Gargoil | Jesters Inferno, Heavenly Glow |
| BN 0,62 | Big Shock | Beastkeeper | Last Countdown | Goldhand |
| BN 0,12 | Nightbreak | Magic Swing | Fantastic Night | Super Sound |

Die Südseite (zum Eingang) trägt das F1-Jugendfeuerwerk, das ab Dezember allein im Regal steht. *Annahme.*

### 6.3 Aktionstruhen
- `FW_PromoChest_01` (x 12.8): Raketensortimente liegend in 2 Lagen: Legends of Fire, World Master, Rocket Squad (je 4–6 Stück), dazwischen leicht schräg verrutscht.
- `FW_PromoChest_02` (x 15.5): Rising Rainbows (6 Stück, 2 Lagen) und Nightbreak (4 Stück).
- `FW_PromoChest_03` (x 18.2): Mischkiste: Phantoms & Spirits, Golden Knight, Rocket Skyline, Golden Leopard liegend, obenauf 3 Krachergewitter-Beutel.

### 6.4 Aufsteller
- `FW_Display_01/02` (lila, links): Raketensortimente hochkant (Golden Knight, Rocket Skyline, Golden Leopard), je Fach 3 Stück.
- `FW_Display_03/04` (gelb, rechts): Jugendfeuerwerk-Beutel (Little Beast, Party Fun Bag, Knatterlunten) an Haken, Zauberfunken im obersten Fach.

### 6.5 Spielzustand „29.12., 6:05 Uhr“ (optional zweite Szene)
Für das Spiel zwei Füllstände als eigene Collections, umschaltbar:
- `FW_FILL_OPENING`: 95 % voll, 5 % zufällig leer.
- `FW_FILL_RUSH`: Batterien ab 0,62 m und Truhen 80 % leer, je leerem Korb ein `FW_SoldOut`; 3–5 Kartons liegen schräg oder auf dem Boden vor dem Regal; Jugendfeuerwerk auf der Südseite bleibt 70 % voll. *Annahme nach Einkaufstour-Videos („nach Minuten fast alles weg“).*

Zufalls-Drehung ±5° um Z, in Truhen zusätzlich ±8° um X/Y.

---

## 7. Abnahme
- [ ] Skript läuft fehlerfrei, alle Produkte sind Linked Duplicates ihrer Vorlage.
- [ ] Kein echter Markenname, kein echtes Logo, keine Fotos. Nur WECKO und NIKKO und die Namen aus dieser Datei.
- [ ] Nur geschlossene Verpackungen, keine Zündschnüre, kein Innenleben.
- [ ] Jedes Produkt hat die angegebene Form, Größe und Hauptfarbe und ist auf den Kontrollaufnahmen unterscheidbar.
- [ ] Große Verbund-Batterien unten, kleine Batterien oben, Raketensortimente in Truhen und Aufstellern, Jugendfeuerwerk auf der Südseite von Reihe B.
- [ ] F1/F2-Schild auf jedem Produkt.
- [ ] Polygonzahl der Abteilung unter 250.000.
