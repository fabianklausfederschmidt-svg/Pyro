# AUFTRAG AN DICH (Terminal-Agent)

Baue im Blender-Discounter „SPARFIX“ **alle Feuerwerksartikel** aus dieser Datei und stelle sie in den Feuerwerk-Bereich (Lage nach Grundriss V4).
1. Gibt es `build_sparfix.py` / `sparfix.blend` schon, ersetze dort die bisherige Funktion `build_fireworks_products()` (alte Feuerwerk-Waren löschen) durch eine neue nach dieser Datei. Gibt es das Skript nicht, schreibe `build_fireworks_products.py`, das die Möbel aus Abschnitt 2 und alle Produkte in eine leere Szene baut.
2. Ausführen mit `blender --background --python <skript>.py`, `.blend` speichern, Kontrollbilder nach `renders/`:
   - `feuerwerk_sued.png`: Kamera (8,3, 10,6, 1,55), Blick nach +Y auf die Südseite von Reihe B.
   - `feuerwerk_nord.png`: Kamera (8,3, 15,2, 1,55), Blick nach −Y auf die Nordseite von Reihe B.
   - `feuerwerk_truhen.png`: Kamera (7,0, 14,2, 1,9), Blick nach +Y, 35° nach unten auf die Truhen.
   - `feuerwerk_studio.png`: alle Vorlagen nebeneinander auf grauem Boden (Raster 8 Spalten), Kamera schräg von vorn oben, damit man jedes Produkt einzeln prüfen kann.
3. Prüfe die Abnahme in Abschnitt 8.

**Regeln:**
- Reine **3D-Requisiten**: geschlossene Kartons, Röhren, Kegel, Raketen-Attrappen. Kein Innenleben, keine Zündschnüre, keine Funktion. Nichts hier ist eine Bauanleitung für echtes Feuerwerk.
- Alle Produkte sind **erfundene Nachmache-Marken**. Keine echten Logos, keine echten Namen, keine Fotos. Form, Größe, Farben und Aufbau der Packung sollen das Vorbild erkennen lassen, Name und Bild sind geändert.
- Hersteller-Marken im Spiel: **WECKO** (größter Teil), **NIKKO** und neu **ELBERT FEUERWERK**. Keine anderen Herstellernamen.
- 1 Einheit = 1 m, Z oben. Maße unten in **cm** (B × T × H: B = Breite der Hauptseite, T = Tiefe, H = Höhe), im Skript durch 100 teilen.
- Jedes Produkt einmal als Vorlage (Collection `PRODUCT_TEMPLATES`, ausgeblendet), im Laden nur **Linked Duplicates**. Sichtbares in Collection `FIREWORKS_PRODUCTS`.
- **Flüssige Ansicht:** Fasen und Modifier nur an der Vorlage, dort anwenden. Eine Ware unter 300 Dreiecke (Rakete unter 200), Rundkörper 12 Segmente, Kegel 12 Segmente. Alle Etiketten der Abteilung in einem gemeinsamen Texture-Atlas (4096 × 4096). Polygonzahl der Abteilung unter 250.000.
- **Etiketten erzeugen (Schrift ins Bild, nie Text-Objekte auf der Ware):** Baue für die Etiketten eine eigene Szene `LABEL_STUDIO`: orthografische Kamera von oben, Hintergrund-Ebene in der Grundfarbe, darauf Farbflächen (Ebenen, Kreise, Polygone) und Text-Objekte (Blender-Standardschrift, fett, Kursiv per Scherung 12°) für alle Schriften. Jede Packungsseite einmal mit Eevee rendern (512 px pro 10 cm Kante, höchstens 1024 px) und als PNG speichern, dann als Textur auf die Seiten der Vorlage legen. Text unter 1 cm Höhe weglassen.
- Bildmotive (Figuren, Tiere, Landschaften) nur **vereinfacht** aus Grundformen: Silhouetten aus Polygonen, Augen als Kreise, Effekte als Punkt-Kreise (Kugelbombe), Strahlenbündel (Fächer/Palme), gebogene Linien (Schweif), Sterne. Kein Foto, kein KI-Bild.
- Materialien: Pappe matt (Roughness 0.55, Specular 0.3), Folienkaschierung der Batterien glänzend (Roughness 0.25, Clearcoat 0.3), Gold- und Silberflächen Metallic 0.8. Röhrenmündungen: Pappring #8E8E8E, Loch #141414.
- Jedes F2-Produkt bekommt seitlich unten ein graues Feld 3 × 2 cm (#DADADA) als Prüfzeichen-Feld ohne Inhalt. F1-Produkte (Jugend-/Tischfeuerwerk, Zauberlichter) zusätzlich vorn oben ein grünes Rund Ø 3 cm (#2E9E3E) mit weißer „F1“.

**Hinweis zur Genauigkeit:** Grundlage ist der Lidl-Feuerwerks-Handzettel für Silvester 2026/27, den Fabian geschickt hat (17 Seiten, Bilder einzeln angesehen). **Belegt** sind: Artikel, Art, Schuss-/Teilezahl, Effekthöhe, Brenndauer, Kaliber, Effektmenge, Preis, „Neu“, „nur regional“, Abgabe ab 12/18, sowie Form, Farben, Motive und Aufbau der Packungen, so weit auf den Bildern sichtbar. **Nicht im Handzettel:** Maße in cm. Alle Maße sind aus dem Bild geschätzt [Annahme], Methode in Abschnitt 1. Wo eine Packung im Handzettel nicht abgebildet ist (Raketensortimente, große Sortimente), steht „Packung nicht abgebildet“ und die Packung ist ganz Annahme. Ein ° hinter einem Detail heißt: im Bild nicht sicher erkennbar.

---

## 1. Grundlagen

### 1.1 So sind die Maße geschätzt [Annahme]
1. **Seitenverhältnis** aus dem Produktbild abgelesen (Kanten im Bild, perspektivisch grob ausgeglichen, ±15 %).
2. **Absolute Größe** über Kaliber und Schusszahl: Röhren-Außendurchmesser ≈ Kaliber + 6 mm, Abstand Mitte zu Mitte ≈ Kaliber + 9 mm. Die Oberseite muss alle Röhren fassen (bei Fächerbatterien +15 % wegen schräger Röhren), plus 1 cm Rand je Seite.
3. **Effektmenge** als Gegenprobe: bis 200 g = kleine Batterie (Kante 11–20 cm), bis 500 g = mittel (Kante 19–34 cm), über 500 g = Verbund (lang, 50–75 cm).
4. Raketen über das Verhältnis Kopf-Ø : Kopflänge : Körper : Stab im Bild, Kopf-Ø als Annahme gesetzt.

### 1.2 Hersteller-Marken und gemeinsames Packungsbild

**WECKO** (Nachmache des größten Herstellers): Schrift „wecko“ in runden, fetten Kleinbuchstaben **Pink #E6007E**, darunter klein „feuerwerk“ in Grau #9A9A9A mit weiten Buchstabenabständen. Auf der Packung steht das Logo in einem **schwarzen Feld** (Pink auf Schwarz).
- **Gütesiegel „WECKO-Qualität“**: Kreis Ø 6 cm (bei kleinen Packungen Ø 4), Ring silbern Metallic, innen pinker Kreis mit weißem „Daumen hoch“-Umriss, oben im Ring „QUALITÄT“, unten „DEUTSCHLAND“, Mitte „von wecko“.
- **Layout W (alle WECKO-Batterien):**
  - Oberseite: Etwa 55–65 % offene Röhrenmündungen unter Klarsichtfolie (Pappringe grau, Loch schwarz, Raster laut Produkt). Der Rest ist eine **schräg abgeschnittene bedruckte Deckpappe** (Schnitt diagonal von vorn-mitte nach hinten-rechts) mit Effektbild und einem **pinken Kasten** „xxx g Effektladung“. Auf der Röhrenfläche ein weißes Etikett „FÄCHER-BATTERIE“ (nur bei Fächern) und ein pinker Punkt mit Kaliber „xx mm“.
  - Vorderseite von oben nach unten: pinkes Band 2,5 cm mit weißem „1x ANZÜNDEN“ (läuft schräg über die linke Ecke); großes Motiv; Produktname groß in Blockschrift kursiv, leicht schräg ansteigend; darunter ein **grau-schwarzes Schrägband** mit weißer Artikelart (z. B. „XXL-Multi-Effekt-Batterie“); unten ein Band (ca. 25 % der Höhe) mit sehr großer weißer, kursiver **Schusszahl** und „SCHUSS“, daneben zwei pinke Kästchen „ca. xx Sek. Brenndauer“ und „ca. xx m Effekthöhe“ und ein QR-artiges Feld (nur Schwarz-Weiß-Raster, kein echter Code) mit „scan&watch“.
  - Rechts oben auf der Vorderseite das Gütesiegel, darunter das WECKO-Feld.
  - Schmale Seite: zwei hochkant Effektfotos (schwarze Fenster mit Funken), darunter grauer Balken mit weißem Effekttext, QR-Feld „watch“.
- **Layout W-CBP (WECKO-Verbund):** lange, flache Umverpackung; Front mit Flammen links und blauem Eis bzw. Motiv; links unten große Schusszahl und „3 fertig verbundene Feuerwerksbatterien“; mittig Abbildung der drei grauen Blöcke; rechts 3 runde Effektfotos mit silbernem Rand; hinten oben „COMPLETE BATTERY POWER“, unten ein silberner Rand-Streifen 2 cm mit „CBP Complete Battery Power“. Rechts das WECKO-Feld und ein kleines schwarz-rot-gelbes Fahnenfeld „CREATED IN GERMANY“.

**NIKKO** (Nachmache des Zweitherstellers): **gelbes Feld** mit schwarzer Schrift „NIKKO“ (fett, schmal) und darunter klein „Feuerwerk“, links daneben ein gelber Comic-**Drachenkopf mit Hörnern** in einem schwarzen Quadrat, rechts gelbe Flammen. Auf der Packung das Logo als gelbe Flammen in der rechten unteren Ecke mit schwarzem „NIKKO“.
- **Layout N (NIKKO-Batterien):** Motiv randlos über die ganze Front; Name sehr groß mit Farbverlauf und weißer Kontur; „xx Schuss“ bzw. „xx Effekte“ in silbern-kursiver Schrift oben links; **unten ein gelbes Band** (ca. 10 % der Höhe, #FFE100) mit schwarzer Kursivschrift „Effektdauer ca. xx Sek. • Effekthöhe ca. xx m“. Rechts oben ein kleiner gelber Drache. Oberseite: Röhrenraster links/vorn, hinten ein bedruckter Deckel mit Namen, zwei gelbe Warnrauten „Explosivmasse bis xxx g“ und „Fächer-Effekt“, runder Aufkleber „nur 1x zünden!“. Schmale Seite schwarz mit zwei Effektfotos und einem gelb umrandeten Feld „EFFEKTVIDEO ansehen“. Manche haben einen runden rot-schwarzen Stempel „TESTED IN GERMANY“.

**ELBERT FEUERWERK** (Nachmache der neuen Retro-Marke, Kopf eines Mannes): Logo = **pinker Kopf** im Umriss (lange Haare, Schnurrbart, eckige Sonnenbrille mit Lamellen), dahinter zwei gegenläufige Neon-Dreiecke (Cyan #2DE2E6 und Gelb #FFE600), darunter Schrift „ELBERT“ gelb mit pinker Kontur und „Feuerwerk“ in pinker Schreibschrift.
- **Layout E (alle ELBERT-Batterien):** **Oberseite ganz geschlossen**: Dunkelblau #1B1F5E mit Raster aus kleinen pinken ELBERT-Köpfen (Muster 4 × 4 cm). Front: dunkelblauer Rahmen 1 cm, dünne pinke Linie #FF2EA6, innen ein farbiges **80er-Jahre-Bild** (Neon, Sonnenuntergang, Palmen, Skyline); oben links gelbes Quadrat 5 × 5 cm mit pinkem Logo; oben rechts pinker Artikelcode (z. B. „EC18-1“) und gelbes Feld „NEU“; Name groß in gelber Neon-Schreibschrift mit pinkem Schatten; darunter ein **pinkes Schrägband** mit gelber Schrift „xx SCHUSS – xx SEK. – xxx G NEM – xx MM“ und einer zweiten Zeile Effektbeschreibung; unten rechts ein türkiser Kreis Ø 5 cm mit dunkelblauem „MEHR NEON“. Seiten dunkelblau mit weißem Kleintext (als graue Linien), einem Prüfzeichen-Feld und dem Namen klein in Pink.

### 1.3 Gemeinsame Raketen-Bauweise
Eine Rakete besteht von oben nach unten aus:
1. **Spitze:** Kegel (12 Segmente), unten mit 3 mm breiter Schulter. Form je Set (spitzer Kegel, stumpfer Kegel, Ogive, Kugel).
2. **Kopf:** Zylinder mit Etikett rundum (Textur), dicker als der Körper.
3. **Übergang:** kurzer Kegelstumpf vom Kopf-Ø auf den Körper-Ø (1–1,5 cm lang).
4. **Körper (Motor):** dünnerer Zylinder, meist schwarz mit weißer Warnschrift (als graue Linien-Textur), unten 2 dünne weiße Ringe und 1 roter oder oranger Ring.
5. **Düse:** Kegelstumpf, oben Körper-Ø, unten 60 % davon, Farbe laut Set (rot oder orange).
6. **Stab:** Holzleiste 6 × 9 mm, hellbraun #C9A26B, Holzmaserung als Streifentextur, an der Seite des Körpers anliegend (Stabmitte um Körperradius + 3 mm versetzt), **Stab-Oberkante 1 cm unter der Kopf-Unterkante**, mit 2 schwarzen Klebeband-Ringen (5 mm breit) am Körper befestigt. Gesamtlänge = Stab + 1 + Kopf + Spitze.

---

## 2. Möbel und Platz-Codes (Lage nach Grundriss V4)

Die Möbel sind schon in `blender-grundriss-v4.md` gesetzt. Nur bauen, falls nicht vorhanden. Formen wie bisher:
- **`FW_Shelf_Row_B`**: doppelseitig, 4 Module à 2,0 m, **x 4,3–12,3, y 12,0–13,8**. Module **B1** x 4,3–6,3, **B2** 6,3–8,3, **B3** 8,3–10,3, **B4** 10,3–12,3. Seite **S** zeigt nach −Y (Front y 12,0, zum Aktionsgang), Seite **N** zeigt nach +Y (Front y 13,8, zu den Truhen). Je Seite 3 Böden auf **z 0,12 / 0,62 / 1,12**. Je Boden und Modul 3 schräge Drahtkörbe (0,64 × 0,80 m, vorn 10 cm, hinten 22 cm hoch, Boden 8° nach vorn geneigt). Korb **K1** links, **K2** Mitte, **K3** rechts, jeweils vom Gang aus gesehen (Seite N also K1 bei großem x). Material: Wangen #3A3D40, Rückwand #C9B08A, Körbe verzinkt #B9BEC2. Vorn am Korb ein Preisschild 10 × 6 cm (weiß, schwarzes Anzeigefeld).
- **`FW_Display_01..04`** (Karton-Aufsteller 0,6 × 0,4 × 1,6 m, 4 Fächer auf z 0,05 / 0,45 / 0,85 / 1,25, oben Kopfschild): **01/02 lila** an der Westseite x 3,7–4,3, Mitte y 12,5 und 13,3, Front nach −X; **03/04 gelb** an der Ostseite x 12,3–12,9, gleiche y, Front nach +X. An jedem Aufsteller seitlich 4 Haken (Eurolochung) auf z 1,0 / 1,25.
- **`FW_PromoChest_01..03`** (Aktionstruhe 2,2 × 0,9 × 0,85 m, oben 15 cm tiefe Mulde, Gelb #FFD200, Front mit drei blauen Kreisen #1F4E9C): **01** x 3,7–5,9, **02** x 5,9–8,1, **03** x 8,1–10,3, alle y 15,7–16,6.
- Hängeschild „SILVESTER“ (8,3, 14,7, 3,4), Feuerlöscher an beiden Enden der Reihe B.

**Platz-Code** in den Tabellen: `S-1,12-B2-K3` = Seite S, Boden z 1,12, Modul B2, Korb 3. `D01-F3` = Aufsteller 01, Fach 3 (von unten). `D03-H` = Aufsteller 03, Haken. `T02` = Truhe 02.

**Regionale Artikel:** Im Handzettel sind 25 Artikel „nur regional erhältlich“ (Spalte „R“). SPARFIX führt sie alle [Annahme]. Wer sie weglassen will, füllt die Plätze mit dem Nachbarprodukt.

---

## 3. Batterien WECKO (Kategorie F2, ab 18)

Vorbild-Spalte nur zur Orientierung, **nicht** ins Modell schreiben. Layout W gilt immer zusätzlich (Abschnitt 1.2).

| Nr | Name im Spiel | Vorbild-Typ | Daten (Handzettel) | Form / Maß B × T × H [Annahme] | Aussehen | Platz |
|---|---|---|---|---|---|---|
| W1 | **WECKO XXL „Demon Beats“** | XXL-Multi-Effekt-Fächer-Batterie, Titelprodukt, Neu | 42 Schuss, 40 m, 50 s, bis 20 mm, bis 500 g (Aufdruck „347 g“), 19,99 € | Quader **28 × 22 × 20**. Oben 7 × 6 Röhren Ø 2,6 (Raster 3,2), davon die vorderen/linken 4 Reihen offen, Deckpappe hinten rechts | Hauptmotiv: **lila Dämon** (Kopf im Dreiviertelprofil nach links, zwei große gebogene Hörner, rot glühende Augen, offenes Maul mit weißen Zähnen) vor **orange-gelben Flammen**. Name zweizeilig „DEMON“ in Weinrot #7A0E2A mit weißer Kontur, „BEATS“ weiß mit weinroter Kontur, schräg ansteigend. Artikelband türkis #1FB5A8 → blau #2347B8 mit weißer Schrift „XXL-Multi-Effekt-Batterie“. Unteres Band dunkellila. Schmale linke Seite lila #5A2A8A mit 2 Effektfotos (weiß-goldene Funken). Deckpappe: weiße Funkenfontäne auf Schwarz, pinker Kasten „347 g“. | S-0,62-B3-K3 + S-0,62-B4-K1 (Titelprodukt, 2 Körbe), T02 |
| W2 | **WECKO „Big Boom“** | Knister-Leuchtstern-Batterie | 16 Schuss, 25 m, 20 s, bis 14 mm, bis 200 g, Preis folgt (Spiel: 3,99 € [Annahme]) | Würfel **11 × 11 × 12**. Oben 4 × 4 Röhren Ø 2,0 auf **hellbeiger Pappe** (nur 9 Löcher offen sichtbar, Rest Deckpappe) | Türkis-grüner Hintergrund #1C8C84 mit dunklen Wirbeln. Motiv: **Atom-Modell** aus 3 silbernen Bahnen (Ellipsen) mit 4 silbernen Kugeln (Metallic). Name „BIG“ grün #2BAA5E, „BOOM“ lila #6B2A86, beide mit weißer Kontur. Band „1x ANZÜNDEN“ hier **orange** #F28C1A statt pink. Artikelband grau „Knister-Leuchtstern-Batterie“. Unten Schusszahl „16“. | S-1,12-B1-K1 |
| W3 | **WECKO „Discoverer“** | Feuertopf-Kombinations-Batterie | 16 Schuss, 35 m, 20 s, bis 14 mm, bis 200 g, Preis folgt (Spiel: 4,99 €) | Würfel **11 × 11 × 12**. Oben 3 × 3 große Röhren Ø 3,0 (graue Ringe), Deckpappe hinten | Weltraum-Motiv: **graublaue Raumstation** (Zylinder, Solarpaneele als Rechtecke) vor hellblauem Licht, unten dunkelblau. Name „DISCOVERER“ weiß, Blockschrift, auf blauem Verlauf. Artikelband „Feuertopf-Kombinations-Batterie“. | S-1,12-B1-K2 |
| W4 | **WECKO „Rewind“** | Leuchtkometen-Crackling-Batterie | 100 Schuss, 25 m, 35 s, 8 mm, bis 200 g, 5,99 € | Flacher Quader **17 × 14 × 10**. Oben 10 × 10 sehr kleine Röhren Ø 1,2 dicht an dicht (Instanz-Raster) | Schwarz mit **geschwungenen Streifen** in Rot #E02020 und Grün #20C040 (Retro-Kometen, laufen von links unten nach rechts oben über Front und Seite). Name „REWIND“ rot mit grüner Kontur, groß, schräg. Unteres Band grün mit weißem „100“. | S-1,12-B2-K3 |
| W5 | **WECKO „Code Rain“** | Multi-Effekt-Fächer-Batterie | 54 Schuss, 60 m, 30 s, bis 15 mm, bis 200 g, Fächer, Preis folgt (Spiel: 9,99 €) | Quader **25 × 18 × 14**. Oben gemischtes Raster: 6 große (Ø 2,4) und 48 kleine (Ø 1,6) | Dunkelgrau-schwarz. Motiv: **Androiden-Kopf** im Profil (grauer Helm, Visier mit 5 orange-gelben Leuchtpunkten, gelbe Kabel am Hals). Name „CODE RAIN“ weiß auf hellblauem Balken #6FB8E8. Artikelband **gelb** #FFE000 mit schwarzer Schrift „Multi-Effekt-Fächer-Batterie“. | S-1,12-B4-K2 |
| W6 | **WECKO XXL „Fire Essence“** | XXL-Multi-Effekt-Fächer-Batterie | 52 Schuss, 45 m, 45 s, bis 22 mm, bis 500 g, Fächer, 24,99 € | Quader **30 × 24 × 20**. Oben 8 × 7 Röhren Ø 2,8 (52 belegt) | Schwarz mit **orangen Flammen**. Motiv vorn links: bauchige **Glasflasche** (Umriss orange-gelb, Korken rot) mit einem orange glühenden **Phönix** darin. Name „FIRE“ weiß und „ESSENCE“ rot-weiß, zweizeilig. Unteres Band orange-schwarz. Seite: 2 Effektfotos pink-grün. | S-0,62-B3-K1 |
| W7 | **WECKO XXL „Flame & Frost“** | XXL-Multi-Effekt-Blinker-Batterie | 48 Schuss, 40 m, 35 s, bis 20 mm, bis 500 g (Aufdruck „336 g“), 17,99 € | Quader **29 × 22 × 18**. Oben 8 × 6 Röhren Ø 2,6 | Links ein **roter Drache** (Kopf mit Hörnern, Flügel, Flammen), rechts ein **eisblauer Drache** #8EC8F0 (Kopf), Mitte Übergang Feuer/Eis. Name „FLAME“ rot #D0201A, „&“ weiß, „FROST“ hellblau #6FB8E8, weiß umrandet. Seite schwarz mit grünen Funkenbildern. | S-0,62-B1-K1 |
| W8 | **WECKO XXL „Wagehals“** | XXL-Knister-Bukett-Fächer-Batterie | 31 Schuss, 40 m, 35 s, bis 25 mm, bis 500 g (Aufdruck „485 g“), Fächer, 17,99 € | Quader **26 × 22 × 20**. Oben 6 × 5 Röhren Ø 3,1 (31 belegt) | Sepia/Holz-Töne: braun #6B4526 bis orange #D8892E, ein **Stuntfahrer** auf Motorrad als dunkle Silhouette, Holzplanken unten. Name „WAGE“ weiß, „HALS“ rot #D0201A. | S-0,62-B1-K2 |
| W9 | **WECKO XXL „Rainbow Fan“** | XXL-Multi-Effekt-Fächer-Batterie | 30 Schuss, 50 m, 30 s, bis 25 mm, bis 500 g (Aufdruck „381 g“), Fächer, 19,99 € | Quader **26 × 22 × 19**. Oben 6 × 5 Röhren Ø 3,1 | Schwarz. Ein **Regenbogen-Bogen** (7 Farbstreifen) kommt aus der unteren linken Ecke und läuft schräg nach oben. Bunte Effektkreise (rot, blau, grün). Name „RAINBOW“ in Regenbogen-Verlauf, „FAN“ blau #3A5BD9, beide weiß umrandet. Artikelband **türkis** #1FB5A8. | S-0,62-B1-K3 |
| W10 | **WECKO XXL „Beastkeeper“** | XXL-3-Stufen-Power-Batterie | 54 Effekte / 18 Schuss, 55 m, 30 s, bis 30 mm, bis 500 g (Aufdruck „432 g“), Fächer, Preis folgt (Spiel: 24,99 €) | Fast-Würfel **22 × 22 × 24**. Oben 3 × 3 große Röhren Ø 3,6 offen, hinten Deckpappe, insgesamt 18 Röhren | Dunkle Fabrikhalle, rote Laserstrahlen. Motiv: **Skelett** (weiße Knochen, Schädel mit rot glühenden Augen) mittig. Name „THE NEW“ rot klein, „BEASTKEEPER“ weiß groß. Artikelband **rot** #C8102E „XXL-3-Stufen-Power-Batterie“. Unten „18 SCHUSS“ und „54 EFFEKTE“ nebeneinander, beide groß weiß. | S-0,62-B2-K1 |
| W11 | **WECKO „Stormy Twist“** | Wirbel-Batterie | 13 Schuss, 40 m, 25 s, bis 30 mm, bis 500 g, Preis folgt (Spiel: 9,99 €) | Hochkant **17 × 14 × 20**. Oben 7 große Röhren Ø 3,6 im Sechseck-Bündel sichtbar | Grau-weißes **Gewitter**, viele weiße Blitze. Rechts eine **dunkelblaue Comic-Gewitterwolke** mit bösen gelben Augen und gelben Blitzen. Name „STORMY“ gelb #F2D600, „TWIST“ weiß. Unteres Band gelb-schwarz, Artikelband „Wirbel-Batterie“. | S-1,12-B4-K1 |
| W12 | **WECKO „Game Night“** | Verbund-Batterie (3 Blöcke) | 148 Effekte, 50 m, 60 s, Preis folgt (Spiel: 39,99 €) | Lang **52 × 20 × 20** (Umkarton) | Retro-Videospiel: dunkellila Grund, rechts **Tetris-artige Quadrate** in Pink, Gelb, Hellblau, Grün mit je einem Effektfoto darin, links ein **Frauenkopf** mit lila Haar (Pop-Art), ein Gamepad-Umriss. Name „GAME NIGHT“ weiß-pink oben. Linke Schmalseite: Verbund-Schema mit 3 grauen Blöcken und Ziffern 1–3 („12 Schuss / 80 Schuss / 16 Schuss“). | S-0,12-B1-K1, T02 |
| W13 | **WECKO Verbund „Rising Rainbows“** | Verbund-Batterie, Layout W-CBP | 93 Schuss, 50 m, 110 s, ca. 993 g, Fächer, Preis folgt (Spiel: 49,99 €) | Lang flach **62 × 24 × 17** | Layout W-CBP: Front links **orange Flammen**, rechts **blaues Eis**, Mitte dunkel. Name „RISING RAINBOWS“ weiß mit lila Rand oben mittig. Links unten „93 SCHUSS“, darunter „3 fertig verbundene Feuerwerksbatterien“. In der Mitte Abbildung von 3 grauen Röhrenblöcken. Rechts 3 runde Effektfotos (Ø 7, silberner Rand). Pinker Kasten „993 g“ oben. | S-0,12-B1-K2, T02 |
| W14 | **WECKO Verbund „Magic Swing“** | Verbund-Batterie, Layout W-CBP | 82 Schuss, 40 m, 75 s, Fächer, Preis folgt (Spiel: 44,99 €) | Lang flach **62 × 24 × 17** | Dunkellila Nachthimmel #2A1745, **tanzende Paar-Silhouetten** in Rot-Orange, Feuerwerks-Kugeln orange. Name „MAGIC SWING“ pink #E6007E und weiß. Rechts 3 Effektfotos, „82“ groß. | S-0,12-B1-K3, T02 |
| W15 | **WECKO Verbund „Nightbreak“** | Verbund-Batterie, Layout W-CBP, R | 153 Schuss, 35 m, 70 s, ca. 542 g, Fächer, 29,99 € | Lang flach **62 × 24 × 17** | **Pink-lila Sonnenaufgang** über schwarzen Bergkämmen. Name „NIGHTBREAK“ lila #8B3FC7 mit weißem Rand. „153“ groß weiß links. Rechts 3 Effektfotos. | S-0,12-B2-K1, T02 |
| W16 | **WECKO XXL „Big Shock“** | XXL-Multi-Effekt-Batterie, R | 51 Schuss, 40 m, 35 s, bis 20 mm, bis 500 g (Aufdruck „400 g“), Fächer, 22,22 € | Quader **29 × 22 × 18**. Oben 8 × 7 Röhren Ø 2,6 (51 belegt) | **Pop-Art-Comic** mit Rasterpunkten: links eine Faust und rote Lippen, oben ein großes Auge (blau), rechts unten eine **Comic-Frau** mit roten Haaren, erschrocken. Gelb-grüne Sprechblase „BOOM!“. Name „BIG“ rot #D0201A, „SHOCK“ weiß. Artikelband rot. | S-0,62-B3-K2 |
| W17 | **WECKO „Wiking“** | Multicolor-Knister-Batterie, R | 16 Schuss, 30 m, 20 s, bis 16 mm, bis 200 g, 3,99 € | Würfel **12 × 12 × 13**. Oben 3 × 3 Röhren Ø 2,2 sichtbar | Psychedelische **Wirbel** in Orange, Blau, Gelb (geschwungene Bänder). Rechts ein **Wikinger-Kopf** (grauer Helm mit Hörnern, langer geflochtener blonder Bart). Name „WIKING“ orange #F28C1A. Artikelband dunkel „Multicolor-Knister-Batterie“. | S-1,12-B1-K3 |
| W18 | **WECKO „Heavenly Glow“** | Multicolor-Goldpalmen-Batterie, R | 36 Schuss, 30 m, 40 s, bis 18 mm, bis 200 g, 9,99 € | Quader **18 × 15 × 13**. Oben 6 × 6 Röhren Ø 2,2 | **Pastell-Wolken** in Türkis, Hellgelb, Rosa, Lila (weiche Flecken). Name „HEAVENLY“ gelb, „GLOW“ weiß, beide mit dunkler Kontur. | S-0,62-B2-K3 |
| W19 | **WECKO XXL „Last Countdown“** | XXL-Multi-Effekt-Fächer-Batterie, R | 72 Schuss, 40 m, 60 s, bis 20 mm, bis 500 g (Aufdruck „493 g“), Fächer, 29,99 € | Breiter Quader **34 × 23 × 17**. Oben 9 × 8 Röhren Ø 2,6 | **Roboter-Krieger** (graue Metall-Silhouette) in einer zerstörten Stadt, Grundton **Türkis-Grau** #4E7C80; rechts orange-rotes Feuer. Name „LAST“ rot #D0201A, „COUNTDOWN“ weiß, groß. Artikelband rot. | S-0,62-B4-K3, S-0,12-B2-K2 |
| W20 | **WECKO „Gargoil“** | Brokat-Glitzer-Batterie, R | 16 Schuss, 40 m, 20 s, bis 20 mm, bis 200 g, 5,99 € | Würfel **13 × 13 × 13**. Oben 3 × 3 Röhren Ø 2,6 auf hellbeiger Pappe | Nebel grau-türkis, **Vollmond** weiß oben links, **steinerner Wasserspeier** (grau, Flügel, rote Augen) mittig. Name „GARGOIL“ rot mit grauem Schatten. Artikelband türkis „Brokat-Glitzer-Batterie“. | S-1,12-B2-K1 |
| W21 | **WECKO XXL „Skydrop“** | XXL-Glitter-Effekt-Batterie, Neu, R | 20 Schuss, 60 m, 40 s, bis 30 mm, bis 500 g (Aufdruck „412 g“), 22,99 € | Fast-Würfel **21 × 21 × 23**. Oben 5 × 4 große Röhren Ø 3,6 | **Gold-Glitzer** (Braun #6B4A1E bis Gold #E0B040), ein großer goldener Kreisbogen (Ring) mittig, unten goldene Berggipfel. Name „SKYDROP“ weiß auf dunkelgrauem Band. Artikelband „XXL-Glitter-Effekt-Batterie“. | S-0,62-B2-K2 |
| W22 | **WECKO „Trinity Blaze“** | Multi-Effekt-Fächer-Batterie, Neu, R | 24 Schuss, 45 m, 20 s, bis 20 mm, bis 200 g, Fächer, 11,99 € | Quader **19 × 17 × 14**. Oben 6 × 4 Röhren Ø 2,6 | Rot-schwarze **Flammen**, mittig ein rot leuchtender **Dreifaltigkeits-Knoten** (drei verschlungene Bögen) mit Glüh-Rand. Name „TRINITY“ orange-rot, „BLAZE“ weiß. | S-1,12-B4-K3 |
| W23 | **WECKO XXL „Big Applause“** | XXL-Brokat-Effekt-Batterie, Neu, R | 60 Schuss, 55 m, 60 s, bis 20 mm, bis 500 g (Aufdruck „497 g“), 29,99 € | Breiter Quader **31 × 21 × 16**. Oben 10 × 6 Röhren Ø 2,6 | **Konzert-Publikum** als schwarze Silhouetten mit erhobenen Armen vor pink-lila Bühnenlicht, darüber goldene **Funken-Flügel**. Name „BIG“ pink #FF4FA3, „APPLAUSE“ weiß. Artikelband orange. | S-0,62-B4-K2, S-0,12-B2-K3 |
| W24 | **WECKO „Gold Sand“** | Gold-Bukett-Batterie, Neu, R | 16 Schuss, 40 m, 20 s, bis 18 mm, bis 200 g, 5,55 € | Hochkant **12 × 11 × 14**. Oben 4 × 4 Röhren Ø 2,2 | Braun-Gold, links ein **goldenes Pharaonen-Profil** (Kopftuch mit Streifen), Goldstaub-Punkte. Name „GOLD“ gold Metallic, „SAND“ weiß. | S-1,12-B2-K2 |

---

## 4. Batterien NIKKO und ELBERT (Kategorie F2, ab 18)

| Nr | Name im Spiel | Vorbild-Typ | Daten (Handzettel) | Form / Maß B × T × H [Annahme] | Aussehen | Platz |
|---|---|---|---|---|---|---|
| N1 | **NIKKO „Dark Moon Blaze“** | Effekt-Batterie, Neu | 66 Schuss, 30 m, 40 s, bis 20 mm, bis 500 g, Preis folgt (Spiel: 19,99 €) | Flach breit **34 × 21 × 15**. Oben 11 × 6 Röhren Ø 2,6, kein Deckel (nur Folie) | Layout N. Schwarzer Grund, mittig ein **glühender roter Mond** mit Feuerring (Orange #F25C05 → Rot). Name „DARK MOON BLAZE“ dreizeilig, silber-weiß mit roter Glut-Kante. „66 Schuss“ silber-kursiv links. Gelbes Band unten, gelbe Flammen rechts. | N-0,62-B1-K1 |
| N2 | **NIKKO „Horizon Quake“** | Effekt-Fächer-Batterie, Neu | 110 Effekte, 35 m, 40 s, bis 20 mm, bis 500 g, Fächer, 19,99 € | Lang flach **42 × 20 × 16**. Oben links 4 Reihen Röhren Ø 2,6 offen, rechts schwarzer Deckel | Layout N. **Pink-lila Wolkenhimmel**, mittig eine **weiße Sonnenscheibe** am Horizont, bunte Funkenstrahlen (gelb, pink, türkis). Name „HORIZON“ / „QUAKE“ mit Verlauf Türkis #22C4D6 → Pink #E83E8C, dicke weiße Kontur. „110 Effekte“ silber-kursiv. Gelbes Band „Effektdauer ca. 40 Sek. • Effekthöhe ca. 35 m“. | N-0,62-B1-K2 |
| N3 | **NIKKO „Jesters Inferno“** | Batterie | 25 Schuss, 40 m, 35 s, bis 20 mm, bis 200 g, 9,99 € | Würfel **15 × 15 × 14**. Oben 5 × 5 Röhren Ø 2,6 | Layout N. **Joker-Gesicht** frontal: weiße Haut, rotes breites Grinsen mit Zähnen, gelb leuchtende Augen, grüne Haare, dazu bunte Flammen grün/gelb/pink. Name „JESTERS“ weiß klein, „INFERNO“ grün-weiß groß. Roter Stempel „TESTED IN GERMANY“ rechts. | N-1,12-B1-K1 |
| N4 | **NIKKO „Golden Leopard“** | Gold-Glamour-Batterie, R | 10 Schuss, 50 m, 30 s, 30 mm, bis 200 g, 13,99 € | Würfel **17 × 17 × 18**. Oben 4 große Röhren Ø 3,6 sichtbar | Layout N. Brüllende **Raubkatze** frontal (gold-schwarz gefleckt, offenes Maul, gelbe Augen). Name „GOLDEN LEOPARD“ gold Metallic. „10 Schuss“ silber. | N-1,12-B1-K2 |
| N5 | **NIKKO „Cosmic Chest“** | Effekt-Batterie, Neu, R | 36 Schuss, 40 m, 40 s, bis 20 mm, bis 500 g, 14,99 € | Quader **25 × 19 × 16**. Oben 6 × 6 Röhren Ø 2,6 | Layout N. Weltraum lila-blau mit Planeten (Kreise rot, blau), unten eine **Holz-Schatztruhe** mit Goldbeschlägen. Name „COSMIC“ hellblau-weiß Verlauf, „CHEST“ weiß-pink. Schwarzer Streifen mit gelber Schrift „Palmen-Effekte & umherschwirrende Sternwolken“. | N-0,62-B1-K3 |
| N6 | **NIKKO Verbund „Fantastic Night“** | Verbund-Effekt-Batterie (3er), R | 87 Effekte, 30 m, 55 s, 14,99 € | Lang **52 × 18 × 18**. Oben ein langes Fenster mit Röhren sichtbar | Layout N. **Bunter Nebel-Sternenhimmel** (Lila, Blau, Orange). „Fantastic“ in Regenbogen-Schreibschrift, „NIGHT“ weiß-silber 3D. Links „3er Batterieverbund“ und „87 Effekte“. Links unten Abbildung von 3 grauen Blöcken mit Ziffern 1–3. | N-0,12-B1-K1, T02 |
| N7 | **NIKKO Verbund „Twin Strike“** | 2er-Verbund-Batterie, Neu, R | 156 Schuss, 35 m, 65 s, bis 20 mm, ca. 620 g, Fächer, 33,33 € | Sehr lang **70 × 18 × 17**. Oben zwei Röhrenfelder offen (je 8 × 9) | Layout N. **Zwei Tiger**: links orange brüllend, rechts weiß mit eisblau leuchtenden Augen, dazwischen Feuer und blaue Blitze. Name „TWIN STRIKE“ in Feuer-Schrift Gelb → Orange. „156 Schuss“ weiß-kursiv, „2er Batterieverbund“. | N-0,12-B1-K2+K3 (quer über 2 Körbe), T02 |
| N8 | **NIKKO „Lucky Seven“** | 7er-Fontänen-Batterie, R | 10 Effekte, 4 m, 200 s, 6,99 € | **Dreiecks-Prisma**: Grundfläche gleichseitiges Dreieck, Seite **24**, Höhe **17** | Layout N auf allen drei Seiten. **Lila** Sternenhimmel #4B1D7A, roter Bühnenbogen mit weißen **Glühbirnen** (Punkte) als Rahmen, Name „LUCKY“ weiß-rosa, „Seven“ gold Schreibschrift. Gelber Stern „200 SEKUNDEN“. „7er Fontänenbatterie“ weiß. Gelbes Band unten. | N-1,12-B2-K1 |
| E1 | **ELBERT „Neon Danzerino“** | Effekt-Batterie, Neu | 18 Schuss, 35–45 m, 28 s, 25/30 mm, 346,6 g, 18,99 € | Fast-Würfel **22 × 21 × 20**, Oberseite geschlossen | Layout E. Bild: **Muskel-Tänzer** im Sprung (blonde Mähne, Sonnenbrille, hellblaues Tanktop, weiße Hose), um ihn **Neon-Wirbel** in Grün und Pink, Palmen, Skyline, oranger Sonnenuntergang. Name „DANZERINO“ gelb Neon-Schrift. Code „EC18-1“. | N-0,62-B2-K1 |
| E2 | **ELBERT „Neon Paladin“** | Verbund-Effekt-Batterie | 86 Schuss, 35/45 m, 83 s, 25/30 mm, ca. 1.438 g, Fächer, 89,99 € (teuerstes Produkt) | Sehr lang **72 × 19 × 20**, Oberseite geschlossen | Layout E. **Gotische Stadt** bei Nacht (dunkle Türme, Spitzbögen), lila Himmel, Fledermäuse, weißer Blitz; rechts ein **Ritter** in Rüstung mit langem Haar, pinker Sonnenbrille und Schwert. Name „NEON PALADIN“ in goldener gotischer Schrift. Code „EC86-1“. | N-0,12-B2-K1+K2, T02 |
| E3 | **ELBERT „Pink Corsair“** | Effekt-Batterie | 12 Schuss, 25 m, 26 s, 25 mm, bis 200 g, 9,99 € | Hochkant **14 × 13 × 17**, Oberseite geschlossen | Layout E. **Piraten-Figur** mit Dreispitz, Sonnenbrille, pinkem Hemd, Säbel; Strand mit Palmen, kleines pinkes Segelschiff. Name „PINK CORSAIR“ gelb. Code „EC25-12-1“. | N-1,12-B1-K3 |
| E4 | **ELBERT „Neon Town“** | Effekt-Batterie | 25 Schuss, 30 m, 44 s, 30 mm, bis 500 g, 24,99 € | Fast-Würfel **22 × 21 × 20**, Oberseite geschlossen | Layout E. Mann mit blonder Mähne und **pinkem Tanktop** von hinten, blickt auf eine **Neon-Skyline** (Orange-Gelb). Name „Neon Town“ gelb Neon-Schreibschrift. Code „EC30-25-2“. | N-0,62-B2-K2 |
| E5 | **ELBERT „Goldoria“** | Effekt-Batterie | 24 Schuss, 30 m, 33 s, bis 30 mm, bis 500 g, Fächer, 27,99 € | Quader **25 × 22 × 19**, Oberseite geschlossen | Layout E. **Goldener Herrscher** mit Federkrone, Tempel aus Gold, Palmen, goldenes Feuerwerk. Name „Goldoria“ gelb-orange. Code „EC30-24-1“. | N-0,62-B2-K3 |

---

## 5. Fontänen, Vulkane, Bombenrohre, Knaller (F2, ab 18)

| Nr | Name im Spiel | Vorbild-Typ | Daten | Form / Maß [Annahme] | Aussehen | Platz |
|---|---|---|---|---|---|---|
| F1 | **WECKO „Double Bill“** | Single-Shot-Fontänen-Kombination, 4 Teile, Neu | 35 m, 2-Stufen-Effekt, 7,99 € | Flacher Karton **30 × 9 × 16** mit offenem Fenster vorn links (4 Röhren stehen drin). Röhre Ø **6,5**, H **13**, schwarzer Deckel mit grünem Strich | Karton dunkelblau-lila mit **Blitz** pink/gelb, Name „DOUBLE BILL“ weiß-pink, Gütesiegel, „4x Einzelteile“ weiß in schwarzem Feld. Die 4 Röhren: „Double **Fury**“ pink/gelb, „Double **Freaky**“ hellblau, „Double **Force**“ gelb/grün, „Double **Fire**“ rot/orange; jede mit Monster-Gesicht°, unten schwarzes Band 3 cm mit WECKO. | N-1,12-B4-K3 |
| F2 | **WECKO „Laser Beam“** | Brillant-Fontänen-Batterie | 3 m, 70 s, 18 mm, 3,99 € | Hochkant **12 × 9 × 16** | Schwarz mit **Neon-Laserstrahlen** in Rot, Grün, Pink diagonal. Name „LASER BEAM“ grün-weiß, **senkrecht** auf Front und Seite. „70 Sek.“ groß. | S-1,12-B3-K1 |
| F3 | **WECKO „Lava Burst“** | Fontänen-Batterie, R | 8 m, 80 s, bis 15 mm (Aufdruck „240 g“), 8,99 € | Hochkant **15 × 13 × 19** | **Lava-Feuer** Orange-Rot, rechts eine pinke Rauchwolke mit Funken. Name „LAVA BURST“ orange-gelb mit rotem Rand. Artikelband „Fontänen-Batterie“. Unten „80 Sek.“ | S-1,12-B3-K2 |
| F4 | **WECKO „Yin“ / „Yan“** | Multi-Colour-Fontänen-Batterie, 2 Varianten | 10 m, 45 s, 22 mm, 4,99 € | **Zylinder Ø 11, H 12** mit Stülpdeckel (H 2,5, silberner Rand), Deckel-Aufdruck „Deckel entfernen“ | **Yin:** Schwarz-Dunkelblau, großes Yin-Yang-Symbol (schwarz/weiß), blaue Tusche-Spritzer, Name „YIN“ weiß senkrecht auf grauem Band. **Yan:** Weiß, rote Kirschblüten-Spritzer, Name „YAN“ rot senkrecht. Beide: WECKO-Feld, Gütesiegel, unten „45 Sek.“ groß. | S-1,12-B3-K3 (je halb/halb) |
| F5 | **WECKO XXL „Göttergold“** | XXL-Fontäne (Gold-Vulkan) | 5 m, 55 s (Aufdruck „250 g“), 9,99 € | Hoher Quader **10 × 10 × 20** | Bild: **alter Gott** mit langem weißem Bart, weißem Haar, leuchtend orangen Augen, darunter eine goldene **Funkenfontäne** und eine offene Hand. Name „GÖTTER-GOLD“ weiß mit oranger Kontur, „XXL“ in Weiß auf schwarzem Eck-Etikett oben links. Unten „55 Sek.“, „5 m“, „250 g“ in Pink-Kästen. Seite: Goldfunken. | N-1,12-B3-K1 |
| F6 | **WECKO Premium-Vulkan**, 4 Sorten: **„Silberhügel“**, **„Gold-Silber-Sterne“**, **„Farbsterne“**, **„Einhorn-Pupsi“** | Premium-Vulkan (je Stück) | 6 m, 50 s, Preis folgt (Spiel: 3,49 € je Stück) | **Kegel**: unten Ø **9**, oben Ø 3, H **20**; oben flache Kappe Ø 3 × 1 (klar bzw. bei Silberhügel rot) | **Holografische Glitzerfolie** silber (Metallic 1.0, Roughness 0.15, leicht regenbogenfarbig). Auf jeder Sorte ein senkrechtes Namensband: Farbsterne bunt auf Schwarz, Gold-Silber-Sterne gelb auf Schwarz, Silberhügel grau auf Hellblau, Einhorn-Pupsi pink Schreibschrift + kleines **Comic-Einhorn** (weiß, Regenbogenmähne). Oben rotes Feld mit weißem Kreuz „SWISS MADE“° (im Spiel als rotes Feld mit weißem Plus), unten eine rote Gefahren-Raute. | N-1,12-B3-K2+K3, D03-F3 |
| F7 | **NIKKO „Monster Shots“** | Bombenrohrsortiment, 4 Teile | 25 mm Kaliber, 3,99 € | Kopfkarte **14 × 9** (Eurolochung), darunter 4 Rohre Ø **3,2**, L **18**, unten schwarzer Erdspieß-Kegel L **9** | Kopfkarte: grüner **Monster-Gorilla** mit roten Augen, Name „MONSTER SHOTS“ rot mit gelber Kontur, „4 Premium-Effekt Bombenrohre“. Rohre: „Höllenhund“ lila/gelb mit rotem Hund, „Lava-Golem“ orange/rot, „Feuerwurm“ blau mit Drachenschlange, „Roter Drache“ rot; oben rote Kappe, unten gelbes Band mit NIKKO. Folie umschließt alles. | D04-H (Haken) |
| F8 | **NIKKO „Double Smasher“** | Bombenrohre, 10 Teile, 3-fach sortiert | 35 m, Preis folgt (Spiel: 9,99 €) | Langer flacher Karton **34 × 13 × 5**, liegend; oben Sichtfenster 30 × 9 auf 10 Rohre (quer, je Ø 3) | Schwarz, Name „DOUBLE SMASHER“ weiß mit gelbem Rand auf der Front-Längsseite, gelb-rote Flammenkante, gelbe NIKKO-Ecke. Rohre im Fenster: weiß, blau, rot gemischt. Großes weißes „10“. | N-1,12-B2-K3 |
| F9 | **WECKO „Flash Bum“** | Knallbombetten, 10 Stück | Preis folgt (Spiel: 4,99 €) | Schachtel **23 × 5 × 10** | Schwarz mit **orange-gelber Explosion**, Name „FLASH BUM“ gelb, dreidimensional schräg, „10 STÜCK“ weiß auf rot, „Mit lautem Knalleffekt“. Auf der Front abgebildet: eine Bombette (schwarze Röhre, gelbes Etikett, rote Kappe, schwarzer runder Standfuß). | N-1,12-B2-K2 |
| F10 | **WECKO „Krachergewitter“** | Knallersortiment, über 150 Einzelteile, 4-fach sortiert | 4,99 € | Flacher hochkant Karton **26 × 6 × 26** | Schwarz-rot mit **Flammen**, Name „KRACHER“ gelb-rot, „GEWITTER“ weiß, schräg. „Ultimatives China-Knall-Sortiment“ weiß quer. Unten 4 Bildfelder: „4x Mini-Knaller 30“, „2x Knaller“, „2x Riesen-China-Böller“, „2x Super-Böller II“ (rote Schachteln). Runder Sticker „über 150 Einzelteile“ weiß/rot. | N-1,12-B3-K1, D04-F2 |

---

## 6. Raketensortimente (F2, ab 18)

Die Raketen sind im Handzettel ohne Packung abgebildet. **Packung im Spiel [Annahme]:** flache Kartonschale mit Klarsicht-Schrumpffolie, Raketen liegen nebeneinander (Köpfe abwechselnd oben/unten), oben eine eingesteckte Kopfkarte mit Name und Marke. Maß der Schale: Länge = längste Rakete + 2, Breite = Anzahl × Kopf-Ø / 2 (zwei Lagen) + 2, Höhe = 2 × Kopf-Ø. Wer die echte Packung kennt, ersetzt das.

### 6.1 NIKKO „Spooks & Spectres“ (Vorbild „Phantoms and Ghosts“), 11 Teile, 13,99 €
- **6 × „Spook“** (große Rakete) [Maße Annahme, Verhältnisse aus dem Bild]:
  - Spitze: schwarzer, glänzender Kegel Ø **3,4**, H **6,0**, mit 3-mm-Schulter.
  - Kopf: Zylinder Ø **3,4**, L **11,0**, Etikett rundum.
  - Übergang: Kegelstumpf 3,4 → 2,0, L 1,2.
  - Körper: Ø **2,0**, L **11,5**, schwarz #111 mit weißer Warnschrift (6 senkrechte graue Textzeilen), unten 2 weiße Ringe (je 2 mm, Abstand 4 mm) und 1 roter Ring.
  - Düse: roter Kegelstumpf #D0201A, Ø 2,0 → 1,2, L **3,5**.
  - Stab: 0,6 × 0,9, L **55**. **Gesamtlänge ≈ 73**.
  - Etikett: Grundfarbe je Rakete, darauf eine **Comic-Explosion** (12-zackiger Stern, gerundet) und senkrecht von unten nach oben „Spook“ in weißer, fetter Comic-Schrift mit schwarzer Kontur; unten waagrecht „NIKKO“ in Gelb.
  - 6 Farben in dieser Reihenfolge: **Blau** #5A8FD8 mit gelber Explosion; **Schwarz** mit pinker Explosion #E0218A; **Blau** mit gelber Explosion; **Magenta** #C2188B mit schwarzer Explosion; **Schwarz** mit pinker Explosion; **Gelb** #F2E600 mit blauer Explosion (hier „NIKKO“ blau mit weißer Kontur).
- **5 × „Spectre“** (kleine Rakete):
  - Spitze: schwarzer Kegel Ø **2,6**, H **4,5**.
  - Kopf: Zylinder Ø **2,6**, L **14,0** (schlanker als Spook).
  - Körper: Ø **1,6**, L **8,0**, schwarz, Ringe wie oben. Düse rot, L 2,5. Stab L **45**. Gesamtlänge ≈ **65**.
  - Etikett: Grundfarbe **abwechselnd Blau #5A8FD8 und Schwarz** (Blau, Schwarz, Blau, Schwarz, Blau), weißer Explosions-Stern, senkrecht „Spectre“ in **Magenta** #E0218A mit weißer Kontur, unten „NIKKO“ gelb.
- Kopfkarte der Packung: schwarz, links NIKKO-Drache, Name „SPOOKS & SPECTRES“ in Weiß und Magenta, „11 Teile“ in gelbem Pfeilfeld.
- **Platz:** T01 (6 Stück), D02-F3 hochkant (3 Stück).

### 6.2 NIKKO „Legends of Fire“ (Vorbild „Heroes of Fire“), 27 Teile, 27,99 €
- Drei Größen, je **9 Stück** [Anzahl je Größe Annahme]: **groß** wie Spook (Kopf Ø 3,4, L 11, gesamt ≈ 73), **mittel** Kopf Ø 2,8, L 9, Stab 48, gesamt ≈ 63, **klein** Kopf Ø 2,2, L 7, Stab 40, gesamt ≈ 52.
- Alle: schwarzer Kegelkopf, schwarzer Körper, **oranger** Düsen-Kegel #F2701A, Holzstab.
- Etiketten in 5 Farben gemischt: **Lila** #8B3FC7, **Hellgrün** #6BD425, **Blau** #3A7BD5, **Gelb** #F2E600, **Pink** #E83E8C; darauf senkrecht dunkle Schrift (groß: „LEGEND“, mittel: „FIRE“, klein: „HERO“) und klein „Power-Effekt“.
- Packung (Annahme wie oben), Kopfkarte rot-orange mit Flammenrand, Name gelb mit schwarzer Kontur.
- **Platz:** T01 (4 Stück), D02-F4 hochkant (2 Stück).

### 6.3 NIKKO „Golden Knight“ (Vorbild „Golden Hero“), 5 Teile, R, Preis folgt (Spiel: 14,99 €)
- Spitze: **goldener** glänzender Kegel (Gold #E8A317 → Orange #F28C1A, Metallic 0.8) Ø **4,0**, H **6,5**.
- Kopf: Ø 4,0, L **10**, Etikett **Gold-Glitzer** (Gold mit Funkelpunkten), oben schwarz-goldene Wellen; senkrecht in Schwarz-Gold Schreibschrift abwechselnd **„Golden Bomb“** (Rakete 1, 3, 5) und **„Golden Willow“** (Rakete 2, 4).
- Körper Ø 2,4, L 12, schwarz; Düse **orange**, lang (L 6); Stab L 60. Gesamt ≈ 78.
- **Platz:** T01 (3 Stück), D02-F2 hochkant (3 Stück).

### 6.4 WECKO „World Master“ (Vorbild „World Champion“), über 20 Teile, 19,99 €
Packung nicht abgebildet [Annahme: großer Karton **60 × 40 × 14** mit Sichtfenster 40 × 25, schwarz-blau mit goldenem Pokal, Name gold]. Inhalt (sichtbar durchs Fenster, belegt):
- **7 Raketen** mit **dickem Ogiven-Kopf**: Ø **4,5**, L 14, schwarz glänzend mit 8 flachen Längsrillen, Spitze kleine goldene Kappe Ø 1. Etikettband 7 cm darunter in je einer Farbe (Gelb, Rot mit Schrift „DEVIL“°, Silber-Blau, Grün, Pink, Türkis, Orange-Gold) mit rundem weißem Siegel oben. Unter dem Etikett schwarzes Band mit WECKO. Körper schwarz Ø 2,2, Düse orange, Stab L 55.
- 2 Fontänen-Zylinder Ø 7, H 13: „Fire Bees“ (orange-gelb, Bienen) und „Crazy Bees“ (pink, Biene).
- 1 kleiner Karton „Überraschungs-Vulkan“ 15 × 9 × 9 (lila-rosa) und 1 Kegel lila (Ø 7, H 14).
- 2 Stab-Batterien „60 BATTERIE“: lila Röhre Ø 3, L 30 auf schwarzem Kreuzfuß Ø 12.
- 1 Schachtel „Super-Böller I“ (rot, 7 × 4 × 2), 1 Schachtel „Riesen-China-Böller D“ (rot-weiß, 7 × 5 × 2), 2 rote Einzelböller.
- **Platz:** T03 (4 Stück), N-0,12-B3-K1.

### 6.5 WECKO „Rocket Squad“ (Vorbild „Rocket Clash“), Kugel- und Effektraketen, 12 Teile, R, 19,99 €
- **8 Effektraketen**: schwarzer, glatter Kegelkopf Ø **4,0**, H 7; Kopf L 9 mit **Glitzer-Etikett** in Rot, Grün, Grün, Orange, Gelb, Grün, Orange-Gelb, Gelb (Funkenmuster), unten schwarzes Band mit WECKO. Körper schwarz Ø 2,4, L 12, Düse orange, Stab L 60.
- **4 Kugelraketen**: Kopf ist eine **Folien-Glitzerkugel** Ø **4,5** (Rot, Grün, Lila, Gold; Metallic 0.9, Roughness 0.3, leicht facettiert), darunter schwarzes Röhrchen Ø 1,8, L 10 mit farbigem Etikett, Düse orange, Stab L 50.
- **Platz:** T01 (3 Stück).

### 6.6 WECKO „Noblesse“ (Vorbild „Prestige“), Premium-Gold-Raketen, 5 Teile, Neu, R, Preis folgt (Spiel: 24,99 €)
- Spitze: **stumpfer** schwarzer Kegel mit Filz-Glitzer-Struktur (Normal-Noise), Ø **4,6**, H 6.
- Kopf: Ø 4,6, L **10**, Etikett von oben: 1 cm schwarz-lila Muster, gelbes Feld mit „GOLD“ (gelb, schwarze Kontur), pinkes Band mit weißem „RAKETE“, darunter große **römische Ziffer** „I“ oder „II“ in Gelb; Grund bei Sorte I **lila-schwarz gemustert**, bei Sorte II **türkis-blau gemustert**; unten weißes Feld mit WECKO. Reihenfolge I, II, I, II, I.
- Körper schwarz Ø **2,8** (dick), L 14, Düse orange mit kleiner Seitenlasche (Flügel 2 × 3 cm), Stab L 60.
- **Platz:** T01 (3 Stück), D02-F1 hochkant (3 Stück).

### 6.7 WECKO „Super Sound“ (Vorbild „Super Sonic“), über 200 Teile, Preis folgt (Spiel: 29,99 €)
Packung nicht abgebildet [Annahme: Karton **55 × 38 × 15**, schwarz mit roter Schallwelle, Name chrom, Fenster 35 × 20]. Inhalt laut Bild:
- 7 Raketen mit **stumpfem schwarzem Glitzer-Kegelkopf** Ø 4, Etikett **blau-lila** mit „RED STAR ROCKET“° (weiß/rot), die beiden äußeren rot-orange „BURST ROCKET“°; Düse orange, Stab.
- Kleinteile-Schachteln: 2 × „Knallteufel 50 Stück“ (rot, 8 × 5 × 3), „Knallerbsen 10 Stück“ (blau-gelb), Wunderkerzen-Päckchen (grün, 18 × 4 × 1), „Color-Sprüher“ (bunte Konfetti, 18 × 4 × 3), „Funkenwirbel 6“ (blau, lachende Wolke), „Knatter-Fritze 20“ (blau-rot), „Dicke Brummer 3“ (gelb, Biene), „Feuer-Wirbel 10“ (rot, Marienkäfer), 2 × „Meteorite 6“ (schwarz mit Sternen).
- **Platz:** T03 (3 Stück), N-0,12-B3-K2.

---

## 7. Sortimente und Jugendfeuerwerk

| Nr | Name im Spiel | Vorbild-Typ | Daten | Form / Maß [Annahme] | Aussehen | Platz |
|---|---|---|---|---|---|---|
| X1 | **NIKKO „Crack & Glitter“** | Feuerwerkssortiment, F2, Neu | über 90 Effekte, Preis folgt (Spiel: 19,99 €) | Packung nicht abgebildet [Annahme: Karton **45 × 30 × 12**, Layout N, gelbes Band] | Auf der Titelseite stehen NIKKO-Artikel, die vermutlich zu diesem Set gehören [Annahme]: Raketen „Blaze“ (Kopf orange-rot, „RED STAR ROCKET“) und „Spark“ (hellblau, „BLUE STAR ROCKET“), 2 goldene Glitter-Röhren, Schachtel „Knallschote“ (rot, Chili mit Sombrero), „NIKKO Biene“ (grün, Biene, „5x“), „Silber-Knallteufel“ (grau, roter Teufel, „50“), „Blitz-Cracker“ (rot, Wikinger mit Axt, „10 Stück“), ein Bombenrohr (beige, rote Spitze), ein Flügelkreisel mit Flammenflügel. Diese Bilder auf die Front als Collage. | N-0,12-B3-K3 |
| X2 | **WECKO „Magic Crate“** | Leuchtfeuerwerkssortiment, F2 | über 50 Teile, 9,99 € | Flacher Karton hochkant **38 × 8 × 26** (B × T × H) | Schwarz, **Collage** aus kleinen Produktbildern (Meteorite, Knallerbsen, Chrysanthemen-Fontäne, Quattro, Römisches Licht), bunte **Sterne** (Lila, Blau, Gelb, Pink, Grün) quer. Name „MAGIC CRATE“ silber-weiß 3D auf pink-orangem Schrägband, darunter „Zauberhaftes Leuchtsortiment“. Links gelber Stern „über 50 Einzelteile“. | N-0,12-B4-K1, D03-F2 |
| X3 | **WECKO „Leuchtparade“** | Leuchtfeuerwerkssortiment, F2 | 9 Teile, 6,99 € | **Offene Kartonschale** **30 × 9 × 28** mit hoher Rückwand (Kopf 30 × 8 oben), Inhalt sichtbar unter Schrumpffolie | Kopf schwarz, Name „LEUCHT-PARADE“ pink/grün, rotes Feld „9 Teile“. In der Schale: grün-gelbe Schachtel „Chico-Chico“, blaue „Chrysanthemen-Fontäne“, schwarzes „Römisches Licht“, lila Kegel „Quattro“, oranger Kegel, rote Fontäne. | N-1,12-B3-K3, D03-F2 |
| X4 | **WECKO „Skyflame Collection“** | Feuerwerkssortiment, F2, Neu, R | 19 Teile, 15-fach sortiert, 35,99 € | Großer Karton hochkant **52 × 20 × 40** | Collage der Einzel-Batterien (bunt), darüber **orange-gelbe Blitze** quer über die ganze Front. Name „SKYFLAME“ weiß, „COLLECTION“ weiß-rot. Schwarzes Band „Mega-Selection-Pack“, „15-fach sortiert“. Seite: Inhaltsliste (graue Linien). | N-0,12-B4-K2+K3, T03 |
| X5 | **WECKO „Sky Jewels“** | Brillant-Batteriefeuerwerk, F2, R | 8 Teile, insgesamt 253 Schuss, 27,99 € | Flacher Karton liegend **48 × 34 × 13** | Schwarz, Collage aus 8 Batterie-Etiketten (blau, grün, rot, lila). Name „SKY JEWELS“ in Blau-Grün-Gelb, kleiner **Diamant** (Raute in Grün/Blau). „253 SCHUSS“ und „8 TEILE“ groß weiß. „Brillant-Batteriefeuerwerk-Sortiment“. | T03, N-0,12-B4-K1 (obenauf) |
| J1 | **WECKO „Zauberfunken“** | Zauberlichter, F1, 5-fach sortiert | 10 Stück, 70 s, 2,99 € | Flacher Beutel: Kopfkarte **12 × 6** mit Eurolochung, darunter 10 Stäbe **L 55**, Ø 0,4 nebeneinander in Folie (Breite 8) | Stäbe in Gelb, Grün, Rot/Pink, Lila, Blau (je 2), unteres Ende 8 cm drahtgrau. Kopfkarte lila-pink mit Comic-**Zauberer** (Brille, schwarzer Hut), Name „ZAUBER-FUNKEN“ gelb, „10 Stück“. | D01-H |
| J2 | **WECKO „Little Beast“** | Jugendfeuerwerk, F1, R | über 180 Teile, 4,99 € | Flacher hochkant Karton **30 × 6 × 33** | **Gelber Rand**, Collage: grünes **Plüschmonster** mit großen Augen und ein lila Monster, Name „LITTLE“ gelb, „BEAST“ weiß. Felder: „Premium-Wunderkerzen 8-fach sortiert ca. 35 Sekunden“, „Party-Knaller 4 Stück“, „Feuerwirbel 6“, „180 Einzelteile“. | D01-F2 |
| J3 | **WECKO „Funkenkrieger“** | Jugendfeuerwerk, F1, Neu, R | 395 Teile, 14-fach sortiert, 9,99 € | Flacher hochkant Karton **42 × 8 × 34** | **Chibi-Feuerritter** links (weiße Flammenhaare, rote Augen, schwarze Rüstung, Feuerball in der Hand). Name „FUNKEN“ weiß-blau, „KRIEGER“ weiß, groß. Collage: Wunderkerzen, Knirpse 50, Hexe, Sternentanz, Power-Flash 8, Funkenwirbel. „395 EINZELTEILE“ rot. Rand türkis und rot. | D01-F1 |
| J4 | **WECKO Tischfeuerwerk**, 5 Motive | Tischfeuerwerk, F1, R | je Stück 4,99 € | **Zylinder Ø 7, H 15**, oben schwarzer Ring 1,5 cm (Deckel) | Comic-Karikaturen: **„Party-Kiste“** gelb-orange (Paar), **„Spaß-Kiste“** blau (Clown mit Spiralfeder), **„Party-Gaudi“** türkis (Mann mit Hut), **„Party-Stern“** rot-orange (Paar, Herz), **„Frohes Neues“** lila-blau (Paar mit Partyhüten, Sektglas). Schrift oben im Bogen, unten schwarzes Band mit WECKO. | D01-F3 |
| J5 | **WECKO „Party-Fun-Bag“** | Tischfeuerwerk-Set, F1, R | 4 Teile, 2,99 € | Liegender Karton **24 × 6 × 11** mit Fenster vorn oben (4 Röhrchen Ø 4,5, H 9 sichtbar) | Lila-pink **Konfetti** und Luftschlangen, Name „PARTY-FUN-BAG“ gelb-grün, „4 Teile“ gelb. Röhrchen: „Prosit Neujahr“ orange-blau mit Smiley, „Party-Stern“ rot, „Prosit Neujahr“ grün mit grünen Konfetti, „Party-Stern“ pink-grün; rote Kappen. | D01-F4 |

---

## 8. Belegung Reihe B (Übersicht)

Regeln: Ware bis 2 cm hinter die Korbkante, nach hinten mit derselben Sorte auffüllen. Kartons kippen mit der Korbneigung (8°). Abstand 1 cm. Kleine Würfel (Kante ≤ 14) bis 2 Lagen hoch. Lange Verbunde liegen quer über 2 Körbe (Trennstab dort weglassen). Zufalls-Drehung ±4° um Z.

**Seite S (WECKO, Blick nach +Y):**
| Boden | B1 (K1 / K2 / K3) | B2 | B3 | B4 |
|---|---|---|---|---|
| 1,12 | Big Boom / Discoverer / Wiking | Gargoil / Gold Sand / Rewind | Laser Beam / Lava Burst / Yin + Yan | Stormy Twist / Code Rain / Trinity Blaze |
| 0,62 | Flame & Frost / Wagehals / Rainbow Fan | Beastkeeper / Skydrop / Heavenly Glow | Fire Essence / Big Shock / Demon Beats | Demon Beats / Big Applause / Last Countdown |
| 0,12 | Game Night / Rising Rainbows / Magic Swing | Nightbreak / Last Countdown / Big Applause | Göttergold-Vorrat (3 × 3 Stück) / Double Bill-Vorrat / Flash Bum-Vorrat | Skyflame Collection (K1+K2) / Sky Jewels |

**Seite N (NIKKO, ELBERT, Bodenfeuerwerk, Sortimente, Blick nach −Y):**
| Boden | B1 (K1 / K2 / K3) | B2 | B3 | B4 |
|---|---|---|---|---|
| 1,12 | Jesters Inferno / Golden Leopard / Pink Corsair | Lucky Seven / Flash Bum / Double Smasher | Göttergold / Premium-Vulkan / Premium-Vulkan | Krachergewitter / Leuchtparade / Double Bill |
| 0,62 | Dark Moon Blaze / Horizon Quake / Cosmic Chest | Neon Danzerino / Neon Town / Goldoria | Krachergewitter / Magic Crate / Leuchtparade | Crack & Glitter / Horizon Quake / Dark Moon Blaze |
| 0,12 | Fantastic Night / Twin Strike (K2+K3) | Neon Paladin (K1+K2) / Golden Leopard-Vorrat | World Master / Super Sound / Crack & Glitter | Magic Crate / Skyflame Collection (K2+K3) |

Hinweis: In den Tabellen der Abschnitte 3–7 ist je Produkt der Hauptplatz genannt; Abweichungen gelten wie in dieser Übersicht (sie ist maßgebend).

**Aufsteller:**
- `FW_Display_01` (lila, West, vorn): **nur F1-Jugendware**: F1 = Funkenkrieger, F2 = Little Beast, F3 = Tischfeuerwerk (5 Motive gemischt), F4 = Party-Fun-Bag. Haken: Zauberfunken.
- `FW_Display_02` (lila, West, hinten): Raketensortimente hochkant: F1 = Noblesse, F2 = Golden Knight, F3 = Spooks & Spectres, F4 = Legends of Fire.
- `FW_Display_03` und `_04` (gelb, Ost): F1 = Göttergold, F2 = Magic Crate / Leuchtparade, F3 = Premium-Vulkan (4 Sorten in Reihe), F4 = Yin + Yan. Haken: Monster Shots. **Annahme:** F1-Ware (Jugend, ab 12) steht im Spiel getrennt von F2 (ab 18), darum nur in `FW_Display_01`.

**Truhen:**
- `T01` (x 3,7–5,9): Raketensortimente liegend in 2 Lagen (Spooks & Spectres, Legends of Fire, Golden Knight, Rocket Squad, Noblesse), leicht verrutscht (±8° um X/Y).
- `T02` (x 5,9–8,1): Verbund-Batterien: Rising Rainbows, Magic Swing, Nightbreak, Game Night, Fantastic Night, Twin Strike, Neon Paladin (je 1–2, Lange Seite in x).
- `T03` (x 8,1–10,3): große Sortimente: World Master, Super Sound, Skyflame Collection, Sky Jewels, obenauf Demon Beats (Titelprodukt) 4 Stück.

**Spielzustand „29.12., 6:05 Uhr“ (optional):** zwei Collections `FW_FILL_OPENING` (95 % voll) und `FW_FILL_RUSH` (Titel- und Aktionsware 80 % leer, je leerem Korb ein rotes Schild „AUSVERKAUFT“ 15 × 8 cm, 3–5 Kartons schräg auf dem Boden) [Annahme].

---

## 9. Abnahme
- [ ] Skript läuft fehlerfrei, jedes Produkt einmal als Vorlage, im Laden nur Linked Duplicates.
- [ ] Kein echter Marken- oder Produktname, kein echtes Logo, kein Foto. Nur WECKO, NIKKO, ELBERT und die Namen aus dieser Datei.
- [ ] Nur geschlossene Verpackungen und Attrappen, keine Zündschnüre, kein Innenleben.
- [ ] Jedes Produkt hat Form, Maß, Hauptfarbe und Motiv laut Tabelle und ist auf `feuerwerk_studio.png` von seinen Nachbarn unterscheidbar.
- [ ] WECKO-Batterien zeigen Layout W (Röhren + schräge Deckpappe oben, pinkes „1x ANZÜNDEN“, Schusszahl unten), NIKKO das gelbe Band, ELBERT die geschlossene Muster-Oberseite.
- [ ] „Lucky Seven“ ist ein Dreiecks-Prisma, „Yin/Yan“ Zylinder mit Deckel, Premium-Vulkane Kegel mit Glitzerfolie.
- [ ] Raketen: Kegel, dicker Kopf, dünner Körper, Düse, Stab, Längen laut Abschnitt 6.
- [ ] Große Ware unten, kleine oben, F1-Ware nur in `FW_Display_01`, Raketen in T01 und `FW_Display_02`.
- [ ] Polygonzahl der Abteilung unter 250.000.
