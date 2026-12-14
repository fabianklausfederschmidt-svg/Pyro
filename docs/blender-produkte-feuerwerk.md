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
- Alle Produkte tragen ihre **Original-Namen** aus dem Lidl-Handzettel (auf Fabians Wunsch, 13.12.2026). Logos und Motive werden aus Grundformen nachgebaut, keine Fotos.
- Hersteller-Marken: **WECO** (größter Teil), **NICO** und neu **ALBERT FEUERWERK**, wie im Handzettel.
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

**WECO** (größter Hersteller im Sortiment): Schrift „weco“ in runden, fetten Kleinbuchstaben **Pink #E6007E**, darunter klein „feuerwerk“ in Grau #9A9A9A mit weiten Buchstabenabständen. Auf der Packung steht das Logo in einem **schwarzen Feld** (Pink auf Schwarz).
- **Gütesiegel „WECO-Qualität“**: Kreis Ø 6 cm (bei kleinen Packungen Ø 4), Ring silbern Metallic, innen pinker Kreis mit weißem „Daumen hoch“-Umriss, oben im Ring „QUALITÄT“, unten „DEUTSCHLAND“, Mitte „von weco“.
- **Layout W (alle WECO-Batterien):**
  - Oberseite: Etwa 55–65 % **flaches bedrucktes Abdeckpapier mit gedruckten Ringen** (Ring hellgrau, innen dunkelgrau, Raster laut Produkt; im Auspack-Video 2026 so gesehen, keine offenen Röhren). Der Rest ist eine **schräg abgeschnittene bedruckte Deckpappe** (Schnitt diagonal von vorn-mitte nach hinten-rechts) mit Effektbild und einem **pinken Kasten** „xxx g Effektladung“. Auf der Röhrenfläche ein weißes Etikett „FÄCHER-BATTERIE“ (nur bei Fächern) und ein pinker Punkt mit Kaliber „xx mm“.
  - Vorderseite von oben nach unten: pinkes Band 2,5 cm mit weißem „1x ANZÜNDEN“ (läuft schräg über die linke Ecke); großes Motiv; Produktname groß in Blockschrift kursiv, leicht schräg ansteigend; darunter ein **grau-schwarzes Schrägband** mit weißer Artikelart (z. B. „XXL-Multi-Effekt-Batterie“); unten ein Band (ca. 25 % der Höhe) mit sehr großer weißer, kursiver **Schusszahl** und „SCHUSS“, daneben zwei pinke Kästchen „ca. xx Sek. Brenndauer“ und „ca. xx m Effekthöhe“ und ein QR-artiges Feld (nur Schwarz-Weiß-Raster, kein echter Code) mit „scan&watch“.
  - Rechts oben auf der Vorderseite das Gütesiegel, darunter das WECO-Feld.
  - Schmale Seite: zwei hochkant Effektfotos (schwarze Fenster mit Funken), darunter grauer Balken mit weißem Effekttext, QR-Feld „watch“.
- **Layout W-CBP (WECO-Verbund):** lange, flache Umverpackung; Front mit Flammen links und blauem Eis bzw. Motiv; links unten große Schusszahl und „3 fertig verbundene Feuerwerksbatterien“; mittig Abbildung der drei grauen Blöcke; rechts 3 runde Effektfotos mit silbernem Rand; hinten oben „COMPLETE BATTERY POWER“, unten ein silberner Rand-Streifen 2 cm mit „CBP Complete Battery Power“. Rechts das WECO-Feld und ein kleines schwarz-rot-gelbes Fahnenfeld „CREATED IN GERMANY“.

**NICO** (zweiter Hersteller): **gelbes Feld** mit schwarzer Schrift „NICO“ (fett, schmal) und darunter klein „Feuerwerk“, links daneben ein gelber Comic-**Drachenkopf mit Hörnern** in einem schwarzen Quadrat, rechts gelbe Flammen. Auf der Packung das Logo als gelbe Flammen in der rechten unteren Ecke mit schwarzem „NICO“.
- **Layout N (NICO-Batterien):** Motiv randlos über die ganze Front; Name sehr groß mit Farbverlauf und weißer Kontur; „xx Schuss“ bzw. „xx Effekte“ in silbern-kursiver Schrift oben links; **unten ein gelbes Band** (ca. 10 % der Höhe, #FFE100) mit schwarzer Kursivschrift „Effektdauer ca. xx Sek. • Effekthöhe ca. xx m“. Rechts oben ein kleiner gelber Drache. Oberseite: Röhrenraster links/vorn, hinten ein bedruckter Deckel mit Namen, zwei gelbe Warnrauten „Explosivmasse bis xxx g“ und „Fächer-Effekt“, runder Aufkleber „nur 1x zünden!“. Schmale Seite schwarz mit zwei Effektfotos und einem gelb umrandeten Feld „EFFEKTVIDEO ansehen“. Manche haben einen runden rot-schwarzen Stempel „TESTED IN GERMANY“.

**ALBERT FEUERWERK** (neue Retro-Marke „Mehr Neon“, Logo Kopf eines Mannes): Logo = **pinker Kopf** im Umriss (lange Haare, Schnurrbart, eckige Sonnenbrille mit Lamellen), dahinter zwei gegenläufige Neon-Dreiecke (Cyan #2DE2E6 und Gelb #FFE600), darunter Schrift „ALBERT“ gelb mit pinker Kontur und „Feuerwerk“ in pinker Schreibschrift.
- **Layout E (alle ALBERT-Batterien):** **Oberseite ganz geschlossen**: Dunkelblau #1B1F5E mit Raster aus kleinen pinken ALBERT-Köpfen (Muster 4 × 4 cm). Front: dunkelblauer Rahmen 1 cm, dünne pinke Linie #FF2EA6, innen ein farbiges **80er-Jahre-Bild** (Neon, Sonnenuntergang, Palmen, Skyline); oben links gelbes Quadrat 5 × 5 cm mit pinkem Logo; oben rechts pinker Artikelcode (z. B. „ACM18-1“) und gelbes Feld „NEU“; Name groß in gelber Neon-Schreibschrift mit pinkem Schatten; darunter ein **pinkes Schrägband** mit gelber Schrift „xx SCHUSS – xx SEK. – xxx G NEM – xx MM“ und einer zweiten Zeile Effektbeschreibung; unten rechts ein türkiser Kreis Ø 5 cm mit dunkelblauem „MEHR NEON“. Seiten dunkelblau mit weißem Kleintext (als graue Linien), einem Prüfzeichen-Feld und dem Namen klein in Pink.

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

## 3. Batterien WECO (Kategorie F2, ab 18)

Vorbild-Spalte nur zur Orientierung, **nicht** ins Modell schreiben. Layout W gilt immer zusätzlich (Abschnitt 1.2).

| Nr | Name im Spiel | Vorbild-Typ | Daten (Handzettel) | Form / Maß B × T × H [Annahme] | Aussehen | Platz |
|---|---|---|---|---|---|---|
| W1 | **WECO XXL „Deamon Drums“** | XXL-Multi-Effekt-Fächer-Batterie, Titelprodukt, Neu | 42 Schuss, 40 m, 50 s, bis 20 mm, bis 500 g (Aufdruck „347 g“), 19,99 € | **Siehe 10.4** (Quader 28 × 23 × 21) | Hauptmotiv: **lila Dämon** (Kopf im Dreiviertelprofil nach links, zwei große gebogene Hörner, rot glühende Augen, offenes Maul mit weißen Zähnen) vor **orange-gelben Flammen**. Name zweizeilig „DEAMON“ in Weinrot #7A0E2A mit weißer Kontur, „DRUMS“ weiß mit weinroter Kontur, schräg ansteigend. Artikelband türkis #1FB5A8 → blau #2347B8 mit weißer Schrift „XXL-Multi-Effekt-Batterie“. Unteres Band dunkellila. Schmale linke Seite lila #5A2A8A mit 2 Effektfotos (weiß-goldene Funken). Deckpappe: weiße Funkenfontäne auf Schwarz, pinker Kasten „347 g“. | S-0,62-B3-K3 + S-0,62-B4-K1 (Titelprodukt, 2 Körbe), T02 |
| W2 | **WECO „Big Bang“** | Knister-Leuchtstern-Batterie | 16 Schuss, 25 m, 20 s, bis 14 mm, bis 200 g, Preis folgt (Spiel: 3,99 € [Annahme]) | **Siehe 10.15** (Würfel 10 × 10 × 11) | Türkis-grüner Hintergrund #1C8C84 mit dunklen Wirbeln. Motiv: **Atom-Modell** aus 3 silbernen Bahnen (Ellipsen) mit 4 silbernen Kugeln (Metallic). Name „BIG“ grün #2BAA5E, „BANG“ lila #6B2A86, beide mit weißer Kontur. Band „1x ANZÜNDEN“ hier **orange** #F28C1A statt pink. Artikelband grau „Knister-Leuchtstern-Batterie“. Unten Schusszahl „16“. | S-1,12-B1-K1 |
| W3 | **WECO „Discovery“** | Feuertopf-Kombinations-Batterie | 16 Schuss, 35 m, 20 s, bis 14 mm, bis 200 g, Preis folgt (Spiel: 4,99 €) | **Siehe 10.16** (Würfel 10 × 10 × 11) | Weltraum-Motiv: **graublaue Raumstation** (Zylinder, Solarpaneele als Rechtecke) vor hellblauem Licht, unten dunkelblau. Name „DISCOVERY“ weiß, Blockschrift, auf blauem Verlauf. Artikelband „Feuertopf-Kombinations-Batterie“. | S-1,12-B1-K2 |
| W4 | **WECO „Flashback“** | Leuchtkometen-Crackling-Batterie | 100 Schuss, 25 m, 35 s, 8 mm, bis 200 g, 5,99 € | **Siehe 10.17** (16 × 15 × 11) | Schwarz mit **geschwungenen Streifen** in Rot #E02020 und Grün #20C040 (Retro-Kometen, laufen von links unten nach rechts oben über Front und Seite). Name „FLASHBACK“ rot mit grüner Kontur, groß, schräg. Unteres Band grün mit weißem „100“. | S-1,12-B2-K3 |
| W5 | **WECO „Matrix“** | Multi-Effekt-Fächer-Batterie | 54 Schuss, 60 m, 30 s, bis 15 mm, bis 200 g, Fächer, Preis folgt (Spiel: 9,99 €) | **Siehe 10.18** (25 × 18 × 14) | Dunkelgrau-schwarz. Motiv: **Androiden-Kopf** im Profil (grauer Helm, Visier mit 5 orange-gelben Leuchtpunkten, gelbe Kabel am Hals). Name „MATRIX“ weiß auf hellblauem Balken #6FB8E8. Artikelband **gelb** #FFE000 mit schwarzer Schrift „Multi-Effekt-Fächer-Batterie“. | S-1,12-B4-K2 |
| W6 | **WECO XXL „Essence of Fire“** | XXL-Multi-Effekt-Fächer-Batterie | 52 Schuss, 45 m, 45 s, bis 22 mm, bis 500 g, Fächer, 24,99 € | **Siehe 10.20** (30 × 25 × 22) | Schwarz mit **orangen Flammen**. Motiv vorn links: bauchige **Glasflasche** (Umriss orange-gelb, Korken rot) mit einem orange glühenden **Phönix** darin. Name „FIRE“ weiß und „ESSENCE OF FIRE“ rot-weiß, zweizeilig. Unteres Band orange-schwarz. Seite: 2 Effektfotos pink-grün. | S-0,62-B3-K1 |
| W7 | **WECO XXL „Fire & Ice“** | XXL-Multi-Effekt-Blinker-Batterie | 48 Schuss, 40 m, 35 s, bis 20 mm, bis 500 g (Aufdruck „336 g“), 17,99 € | **Siehe 10.21** (29 × 22 × 18) | Links ein **roter Drache** (Kopf mit Hörnern, Flügel, Flammen), rechts ein **eisblauer Drache** #8EC8F0 (Kopf), Mitte Übergang Feuer/Eis. Name „FIRE“ rot #D0201A, „&“ weiß, „ICE“ hellblau #6FB8E8, weiß umrandet. Seite schwarz mit grünen Funkenbildern. | S-0,62-B1-K1 |
| W8 | **WECO XXL „Daredevil“** | XXL-Knister-Bukett-Fächer-Batterie | 31 Schuss, 40 m, 35 s, bis 25 mm, bis 500 g (Aufdruck „485 g“), Fächer, 17,99 € | **Siehe 10.22** (26 × 22 × 18) | Sepia/Holz-Töne: braun #6B4526 bis orange #D8892E, ein **Stuntfahrer** auf Motorrad als dunkle Silhouette, Holzplanken unten. Name „DARE“ weiß, „DEVIL“ rot #D0201A. | S-0,62-B1-K2 |
| W9 | **WECO XXL „Rainbow Sky“** | XXL-Multi-Effekt-Fächer-Batterie | 30 Schuss, 50 m, 30 s, bis 25 mm, bis 500 g (Aufdruck „381 g“), Fächer, 19,99 € | **Siehe 10.24** (26 × 22 × 18) | Schwarz. Ein **Regenbogen-Bogen** (7 Farbstreifen) kommt aus der unteren linken Ecke und läuft schräg nach oben. Bunte Effektkreise (rot, blau, grün). Name „RAINBOW“ in Regenbogen-Verlauf, „SKY“ blau #3A5BD9, beide weiß umrandet. Artikelband **türkis** #1FB5A8. | S-0,62-B1-K3 |
| W10 | **WECO XXL „Beastmaster“** | XXL-3-Stufen-Power-Batterie | 54 Effekte / 18 Schuss, 55 m, 30 s, bis 30 mm, bis 500 g (Aufdruck „432 g“), Fächer, Preis folgt (Spiel: 24,99 €) | **Siehe 10.25** (22 × 22 × 23) | Dunkle Fabrikhalle, rote Laserstrahlen. Motiv: **Skelett** (weiße Knochen, Schädel mit rot glühenden Augen) mittig. Name „THE NEW“ rot klein, „BEASTMASTER“ weiß groß. Artikelband **rot** #C8102E „XXL-3-Stufen-Power-Batterie“. Unten „18 SCHUSS“ und „54 EFFEKTE“ nebeneinander, beide groß weiß. | S-0,62-B2-K1 |
| W11 | **WECO „Stormy Flash“** | Wirbel-Batterie | 13 Schuss, 40 m, 25 s, bis 30 mm, bis 500 g, Preis folgt (Spiel: 9,99 €) | **Siehe 10.26** (18 × 16 × 17) | Grau-weißes **Gewitter**, viele weiße Blitze. Rechts eine **dunkelblaue Comic-Gewitterwolke** mit bösen gelben Augen und gelben Blitzen. Name „STORMY“ gelb #F2D600, „FLASH“ weiß. Unteres Band gelb-schwarz, Artikelband „Wirbel-Batterie“. | S-1,12-B4-K1 |
| W12 | **WECO „Game Show“** | Verbund-Batterie (3 Blöcke) | 148 Effekte, 50 m, 60 s, Preis folgt (Spiel: 39,99 €) | **Siehe 10.27** (Umkarton 48 × 28 × 28) | Retro-Videospiel: dunkellila Grund, rechts **Tetris-artige Quadrate** in Pink, Gelb, Hellblau, Grün mit je einem Effektfoto darin, links ein **Frauenkopf** mit lila Haar (Pop-Art), ein Gamepad-Umriss. Name „GAME SHOW“ weiß-pink oben. Linke Schmalseite: Verbund-Schema mit 3 grauen Blöcken und Ziffern 1–3 („12 Schuss / 80 Schuss / 16 Schuss“). | S-0,12-B1-K1, T02 |
| W13 | **WECO Verbund „Rising Colours“** | Verbund-Batterie, Layout W-CBP | 93 Schuss, 50 m, 110 s, ca. 993 g, Fächer, Preis folgt (Spiel: 49,99 €) | **Siehe 10.29** (Umkarton 60 × 20 × 15) | Layout W-CBP: Front links **orange Flammen**, rechts **blaues Eis**, Mitte dunkel. Name „RISING COLOURS“ weiß mit lila Rand oben mittig. Links unten „93 SCHUSS“, darunter „3 fertig verbundene Feuerwerksbatterien“. In der Mitte Abbildung von 3 grauen Röhrenblöcken. Rechts 3 runde Effektfotos (Ø 7, silberner Rand). Pinker Kasten „993 g“ oben. | S-0,12-B1-K2, T02 |
| W14 | **WECO Verbund „Magic Dance“** | Verbund-Batterie, Layout W-CBP | 82 Schuss, 40 m, 75 s, Fächer, Preis folgt (Spiel: 44,99 €) | **Siehe 10.30** (Umkarton 60 × 20 × 15) | Dunkellila Nachthimmel #2A1745, **tanzende Paar-Silhouetten** in Rot-Orange, Feuerwerks-Kugeln orange. Name „MAGIC DANCE“ pink #E6007E und weiß. Rechts 3 Effektfotos, „82“ groß. | S-0,12-B1-K3, T02 |
| W15 | **WECO Verbund „Daybreak“** | Verbund-Batterie, Layout W-CBP, R | 153 Schuss, 35 m, 70 s, ca. 542 g, Fächer, 29,99 € | **Siehe 10.48** (60 × 20 × 15) | **Pink-lila Sonnenaufgang** über schwarzen Bergkämmen. Name „DAYBREAK“ lila #8B3FC7 mit weißem Rand. „153“ groß weiß links. Rechts 3 Effektfotos. | S-0,12-B2-K1, T02 |
| W16 | **WECO XXL „Big Surprise“** | XXL-Multi-Effekt-Batterie, R | 51 Schuss, 40 m, 35 s, bis 20 mm, bis 500 g (Aufdruck „400 g“), Fächer, 22,22 € | **Siehe 10.39** (29 × 22 × 18) | **Pop-Art-Comic** mit Rasterpunkten: links eine Faust und rote Lippen, oben ein großes Auge (blau), rechts unten eine **Comic-Frau** mit roten Haaren, erschrocken. Gelb-grüne Sprechblase „BOOM!“. Name „BIG“ rot #D0201A, „SURPRISE“ weiß. Artikelband rot. | S-0,62-B3-K2 |
| W17 | **WECO „Viking“** | Multicolor-Knister-Batterie, R | 16 Schuss, 30 m, 20 s, bis 16 mm, bis 200 g, 3,99 € | **Siehe 10.40** (Würfel 10 × 10 × 11) | Psychedelische **Wirbel** in Orange, Blau, Gelb (geschwungene Bänder). Rechts ein **Vikinger-Kopf** (grauer Helm mit Hörnern, langer geflochtener blonder Bart). Name „VIKING“ orange #F28C1A. Artikelband dunkel „Multicolor-Knister-Batterie“. | S-1,12-B1-K3 |
| W18 | **WECO „Heaven's Glow“** | Multicolor-Goldpalmen-Batterie, R | 36 Schuss, 30 m, 40 s, bis 18 mm, bis 200 g, 9,99 € | **Siehe 10.41** (14 × 14 × 13) | **Pastell-Wolken** in Türkis, Hellgelb, Rosa, Lila (weiche Flecken). Name „HEAVEN'S“ gelb, „GLOW“ weiß, beide mit dunkler Kontur. | S-0,62-B2-K3 |
| W19 | **WECO XXL „Final Countdown“** | XXL-Multi-Effekt-Fächer-Batterie, R | 72 Schuss, 40 m, 60 s, bis 20 mm, bis 500 g (Aufdruck „493 g“), Fächer, 29,99 € | **Siehe 10.44** (32 × 22 × 18) | **Roboter-Krieger** (graue Metall-Silhouette) in einer zerstörten Stadt, Grundton **Türkis-Grau** #4E7C80; rechts orange-rotes Feuer. Name „FINAL“ rot #D0201A, „COUNTDOWN“ weiß, groß. Artikelband rot. | S-0,62-B4-K3, S-0,12-B2-K2 |
| W20 | **WECO „Gargoyle“** | Brokat-Glitzer-Batterie, R | 16 Schuss, 40 m, 20 s, bis 20 mm, bis 200 g, 5,99 € | **Siehe 10.45** (Würfel 12) | Nebel grau-türkis, **Vollmond** weiß oben links, **steinerner Wasserspeier** (grau, Flügel, rote Augen) mittig. Name „GARGOYLE“ rot mit grauem Schatten. Artikelband türkis „Brokat-Glitzer-Batterie“. | S-1,12-B2-K1 |
| W21 | **WECO XXL „Skyfall“** | XXL-Glitter-Effekt-Batterie, Neu, R | 20 Schuss, 60 m, 40 s, bis 30 mm, bis 500 g (Aufdruck „472 g“), 22,99 € | **Siehe 10.54** (21 × 21 × 24) | **Gold-Glitzer** (Braun #6B4A1E bis Gold #E0B040), ein großer goldener Kreisbogen (Ring) mittig, unten goldene Berggipfel. Name „SKYFALL“ weiß auf dunkelgrauem Band. Artikelband „XXL-Glitter-Effekt-Batterie“. | S-0,62-B2-K2 |
| W22 | **WECO „Trinity of Fire“** | Multi-Effekt-Fächer-Batterie, Neu, R | 24 Schuss, 45 m, 20 s, bis 20 mm, bis 200 g, Fächer, 11,99 € | **Siehe 10.55** (19 × 17 × 14) | Rot-schwarze **Flammen**, mittig ein rot leuchtender **Dreifaltigkeits-Knoten** (drei verschlungene Bögen) mit Glüh-Rand. Name „TRINITY“ rot, „OF FIRE“ weiß. | S-1,12-B4-K3 |
| W23 | **WECO XXL „Standing Ovation“** | XXL-Brokat-Effekt-Batterie, Neu, R | 60 Schuss, 55 m, 60 s, bis 20 mm, bis 500 g (Aufdruck „487 g“), 29,99 € | **Siehe 10.57** (31 × 21 × 16) | **Konzert-Publikum** als schwarze Silhouetten mit erhobenen Armen vor pink-lila Bühnenlicht, darüber goldene **Funken-Flügel**. Name „STANDING“ pink-rot, „OVATION“ weiß. Artikelband orange. | S-0,62-B4-K2, S-0,12-B2-K3 |
| W24 | **WECO „Gold Dust“** | Gold-Bukett-Batterie, Neu, R | 16 Schuss, 40 m, 20 s, bis 18 mm, bis 200 g, 5,55 € | **Siehe 10.58** (12 × 12 × 14) | Braun-Gold, links ein **goldenes Pharaonen-Profil** (Kopftuch mit Streifen), Goldstaub-Punkte. Name „GOLD“ gold Metallic, „DUST“ weiß. | S-1,12-B2-K2 |

---

## 4. Batterien NICO und ALBERT (Kategorie F2, ab 18)

| Nr | Name im Spiel | Vorbild-Typ | Daten (Handzettel) | Form / Maß B × T × H [Annahme] | Aussehen | Platz |
|---|---|---|---|---|---|---|
| N1 | **NICO „Black Moon Burn“** | Effekt-Batterie, Neu | 66 Schuss, 30 m, 40 s, bis 20 mm, bis 500 g, Preis folgt (Spiel: 19,99 €) | **Siehe 10.6** (Quader 33 × 20 × 20) | Layout N. Schwarzer Grund, mittig ein **glühender roter Mond** mit Feuerring (Orange #F25C05 → Rot). Name „BLACK MOON BURN“ dreizeilig, silber-weiß mit roter Glut-Kante. „66 Schuss“ silber-kursiv links. Gelbes Band unten, gelbe Flammen rechts. | N-0,62-B1-K1 |
| N2 | **NICO „Horizon Shaker“** | Effekt-Fächer-Batterie, Neu | 110 Effekte, 35 m, 40 s, bis 20 mm, bis 500 g, Fächer, 19,99 € | **Siehe 10.7** (Quader 42 × 20 × 18) | Layout N. **Pink-lila Wolkenhimmel**, mittig eine **weiße Sonnenscheibe** am Horizont, bunte Funkenstrahlen (gelb, pink, türkis). Name „HORIZON“ / „SHAKER“ mit Verlauf Türkis #22C4D6 → Pink #E83E8C, dicke weiße Kontur. „110 Effekte“ silber-kursiv. Gelbes Band „Effektdauer ca. 40 Sek. • Effekthöhe ca. 35 m“. | N-0,62-B1-K2 |
| N3 | **NICO „Jokers Inferno“** | Batterie | 25 Schuss, 40 m, 35 s, bis 20 mm, bis 200 g, 9,99 € | **Siehe 10.32** (Würfel 15 × 15 × 14) | Layout N. **Joker-Gesicht** frontal: weiße Haut, rotes breites Grinsen mit Zähnen, gelb leuchtende Augen, grüne Haare, dazu bunte Flammen grün/gelb/pink. Name „JOKERS“ weiß klein, „INFERNO“ grün-weiß groß. Roter Stempel „TESTED IN GERMANY“ rechts. | N-1,12-B1-K1 |
| N4 | **NICO „Golden Tiger“** | Gold-Glamour-Batterie, R | 10 Schuss, 50 m, 30 s, 30 mm, bis 200 g, 13,99 € | **Siehe 10.53** (18 × 18 × 19) | Layout N. Brüllende **Raubkatze** frontal (gold-schwarz gefleckt, offenes Maul, gelbe Augen). Name „GOLDEN TIGER“ gold Metallic. „10 Schuss“ silber. | N-1,12-B1-K2 |
| N5 | **NICO „Cosmic Treasure“** | Effekt-Batterie, Neu, R | 36 Schuss, 40 m, 40 s, bis 20 mm, bis 500 g, 14,99 € | **Siehe 10.56** (25 × 19 × 16) | Layout N. Weltraum lila-blau mit Planeten (Kreise rot, blau), unten eine **Holz-Schatztruhe** mit Goldbeschlägen. Name „COSMIC“ hellblau-weiß Verlauf, „TREASURE“ weiß-pink. Schwarzer Streifen mit gelber Schrift „Palmen-Effekte & umherschwirrende Sternwolken“. | N-0,62-B1-K3 |
| N6 | **NICO Verbund „Fantastic Sky“** | Verbund-Effekt-Batterie (3er), R | 87 Effekte, 30 m, 55 s, 14,99 € | **Siehe 10.51** (52 × 18 × 18) | Layout N. **Bunter Nebel-Sternenhimmel** (Lila, Blau, Orange). „Fantastic“ in Regenbogen-Schreibschrift, „DAY“ weiß-silber 3D. Links „3er Batterieverbund“ und „87 Effekte“. Links unten Abbildung von 3 grauen Blöcken mit Ziffern 1–3. | N-0,12-B1-K1, T02 |
| N7 | **NICO Verbund „Gemini Strike“** | 2er-Verbund-Batterie, Neu, R | 156 Schuss, 35 m, 65 s, bis 20 mm, ca. 620 g, Fächer, 33,33 € | **Siehe 10.59** (66 × 18 × 19) | Layout N. **Zwei Tiger**: links orange brüllend, rechts weiß mit eisblau leuchtenden Augen, dazwischen Feuer und blaue Blitze. Name „GEMINI STRIKE“ in Feuer-Schrift Gelb → Orange. „156 Schuss“ weiß-kursiv, „2er Batterieverbund“. | N-0,12-B1-K2+K3 (quer über 2 Körbe), T02 |
| N8 | **NICO „Lucky No. 7“** | 7er-Fontänen-Batterie, R | 10 Effekte, 4 m, 200 s, 6,99 € | **Siehe 10.52** (Dreiecks-Prisma, Seite 18, H 18) | Layout N auf allen drei Seiten. **Lila** Sternenhimmel #4B1D7A, roter Bühnenbogen mit weißen **Glühbirnen** (Punkte) als Rahmen, Name „LUCKY“ weiß-rosa, „No. 7“ gold Schreibschrift. Gelber Stern „200 SEKUNDEN“. „7er Fontänenbatterie“ weiß. Gelbes Band unten. | N-1,12-B2-K1 |
| E1 | **ALBERT „Argento Ballerino“** | Effekt-Batterie, Neu | 18 Schuss, 35–45 m, 28 s, 25/30 mm, 346,6 g, 18,99 € | **Siehe 10.8** (Würfel 21 × 21 × 22) | Layout E. Bild: **Muskel-Tänzer** im Sprung (blonde Mähne, Sonnenbrille, hellblaues Tanktop, weiße Hose), um ihn **Neon-Wirbel** in Grün und Pink, Palmen, Skyline, oranger Sonnenuntergang. Name „BALLERINO“ gelb Neon-Schrift. Code „ACM18-1“. | N-0,62-B2-K1 |
| E2 | **ALBERT „Neon Knight“** | Verbund-Effekt-Batterie | 86 Schuss, 35/45 m, 83 s, 25/30 mm, ca. 1.438 g, Fächer, 89,99 € (teuerstes Produkt) | **Siehe 10.10** (Quader 60 × 22 × 22) | Layout E. **Gotische Stadt** bei Nacht (dunkle Türme, Spitzbögen), lila Himmel, Fledermäuse, weißer Blitz; rechts ein **Ritter** in Rüstung mit langem Haar, pinker Sonnenbrille und Schwert. Name „NEON KNIGHT“ in goldener gotischer Schrift. Code „ACM86-1“. | N-0,12-B2-K1+K2, T02 |
| E3 | **ALBERT „Pink Pirate“** | Effekt-Batterie | 12 Schuss, 25 m, 26 s, 25 mm, bis 200 g, 9,99 € | **Siehe 10.11** (13 × 13 × 18) | Layout E. **Piraten-Figur** mit Dreispitz, Sonnenbrille, pinkem Hemd, Säbel; Strand mit Palmen, kleines pinkes Segelschiff. Name „PINK PIRATE“ gelb. Code „ACE25-12-1“. | N-1,12-B1-K3 |
| E4 | **ALBERT „Neon City“** | Effekt-Batterie | 25 Schuss, 30 m, 44 s, 30 mm, bis 500 g, 24,99 € | **Siehe 10.12** (Würfel 21) | Layout E. Mann mit blonder Mähne und **pinkem Tanktop** von hinten, blickt auf eine **Neon-Skyline** (Orange-Gelb). Name „Neon City“ gelb Neon-Schreibschrift. Code „AC30-25-2“. | N-0,62-B2-K2 |
| E5 | **ALBERT „Al Dorado“** | Effekt-Batterie | 24 Schuss, 30 m, 33 s, bis 30 mm, bis 500 g, Fächer, 27,99 € | **Siehe 10.13** (24 × 21 × 21) | Layout E. **Goldener Herrscher** mit Federkrone, Tempel aus Gold, Palmen, goldenes Feuerwerk. Name „Al Dorado“ gelb-orange. Code „AC30-24-1“. | N-0,62-B2-K3 |

---

## 5. Fontänen, Vulkane, Bombenrohre, Knaller (F2, ab 18)

| Nr | Name im Spiel | Vorbild-Typ | Daten | Form / Maß [Annahme] | Aussehen | Platz |
|---|---|---|---|---|---|---|
| F1 | **WECO „Double Feature“** | Single-Shot-Fontänen-Kombination, 4 Teile, Neu | 35 m, 2-Stufen-Effekt, 7,99 € | **Siehe 10.5** (Karton 20 × 12 × 15 + 4 Röhren Ø 5,5 H 13,5) | Karton dunkelblau-lila mit **Blitz** pink/gelb, Name „DOUBLE FEATURE“ weiß-pink, Gütesiegel, „4x Einzelteile“ weiß in schwarzem Feld. Die 4 Röhren: „Double **Fury**“ pink/gelb, „Double **Freaky**“ hellblau, „Double **Force**“ gelb/grün, „Double **Fire**“ rot/orange; jede mit Monster-Gesicht°, unten schwarzes Band 3 cm mit WECO. | N-1,12-B4-K3 |
| F2 | **WECO „Laser“** | Brillant-Fontänen-Batterie | 3 m, 70 s, 18 mm, 3,99 € | **Siehe 10.33** (11 × 9 × 15) | Schwarz mit **Neon-Laserstrahlen** in Rot, Grün, Pink diagonal. Name „LASER“ grün-weiß, **senkrecht** auf Front und Seite. „70 Sek.“ groß. | S-1,12-B3-K1 |
| F3 | **WECO „Outburst“** | Fontänen-Batterie, R | 8 m, 80 s, bis 15 mm (Aufdruck „240 g“), 8,99 € | **Siehe 10.49** (13 × 13 × 16) | **Lava-Feuer** Orange-Rot, rechts eine pinke Rauchwolke mit Funken. Name „OUTBURST“ orange-gelb mit rotem Rand. Artikelband „Fontänen-Batterie“. Unten „80 Sek.“ | S-1,12-B3-K2 |
| F4 | **WECO „Yin“ / „Yang“** | Multi-Colour-Fontänen-Batterie, 2 Varianten | 10 m, 45 s, 22 mm, 4,99 € | **Siehe 10.2** (Zylinder Ø 10, H 14,5 + Deckel) | **Yin:** Schwarz-Dunkelblau, großes Yin-Yang-Symbol (schwarz/weiß), blaue Tusche-Spritzer, Name „YIN“ weiß senkrecht auf grauem Band. **Yan:** Weiß, rote Kirschblüten-Spritzer, Name „YANG“ rot senkrecht. Beide: WECO-Feld, Gütesiegel, unten „45 Sek.“ groß. | S-1,12-B3-K3 (je halb/halb) |
| F5 | **WECO XXL „Gold-Vulkan“** | XXL-Fontäne (Gold-Vulkan) | 5 m, 55 s (Aufdruck „250 g“), 9,99 € | **Siehe 10.3** (Quader 10 × 10 × 21) | Bild: **alter Gott** mit langem weißem Bart, weißem Haar, leuchtend orangen Augen, darunter eine goldene **Funkenfontäne** und eine offene Hand. Name „GÖTTER-FUNKEN“ weiß mit oranger Kontur, „XXL“ in Weiß auf schwarzem Eck-Etikett oben links. Unten „55 Sek.“, „5 m“, „250 g“ in Pink-Kästen. Seite: Goldfunken. | N-1,12-B3-K1 |
| F6 | **WECO Premium-Vulkan**, 4 Sorten: **„Silberberg“**, **„Gold-Silver-Stars“**, **„Color-Stars“**, **„Einhornpups“** | Premium-Vulkan (je Stück) | 6 m, 50 s, Preis folgt (Spiel: 3,49 € je Stück) | **Siehe 10.31** (Kegel Ø 9 → 3, H 20) | **Holografische Glitzerfolie** silber (Metallic 1.0, Roughness 0.15, leicht regenbogenfarbig). Auf jeder Sorte ein senkrechtes Namensband: Color-Stars bunt auf Schwarz, Gold-Silver-Stars gelb auf Schwarz, Silberberg grau auf Hellblau, Einhornpups pink Schreibschrift + kleines **Comic-Einhorn** (weiß, Regenbogenmähne). Oben rotes Feld mit weißem Kreuz „SWISS MADE“° (im Spiel als rotes Feld mit weißem Plus), unten eine rote Gefahren-Raute. | N-1,12-B3-K2+K3, D03-F3 |
| F7 | **NICO „Beast Shots“** | Bombenrohrsortiment, 4 Teile | 25 mm Kaliber, 3,99 € | **Siehe 10.34** (Beutel 21 × 40, Rohre Ø 3,5 L 23) | Kopfkarte: grüner **Monster-Gorilla** mit roten Augen, Name „BEAST SHOTS“ rot mit gelber Kontur, „4 Premium-Effekt Bombenrohre“. Rohre: „Höllenhund“ lila/gelb mit rotem Hund, „Lava-Golem“ orange/rot, „Feuerwurm“ blau mit Drachenschlange, „Roter Drache“ rot; oben rote Kappe, unten gelbes Band mit NICO. Folie umschließt alles. | D04-H (Haken) |
| F8 | **NICO „Double Crusher“** | Bombenrohre, 10 Teile, 3-fach sortiert | 35 m, Preis folgt (Spiel: 9,99 €) | **Siehe 10.38** (36 × 14 × 6) | Schwarz, Name „DOUBLE CRUSHER“ weiß mit gelbem Rand auf der Front-Längsseite, gelb-rote Flammenkante, gelbe NICO-Ecke. Rohre im Fenster: weiß, blau, rot gemischt. Großes weißes „10“. | N-1,12-B2-K3 |
| F9 | **WECO „Flash Bang“** | Knallbombetten, 10 Stück | Preis folgt (Spiel: 4,99 €) | **Siehe 10.1** (Schachtel 23 × 5,5 × 11,5) | Schwarz mit **orange-gelber Explosion**, Name „FLASH BANG“ gelb, dreidimensional schräg, „10 STÜCK“ weiß auf rot, „Mit lautem Knalleffekt“. Auf der Front abgebildet: eine Bombette (schwarze Röhre, gelbes Etikett, rote Kappe, schwarzer runder Standfuß). | N-1,12-B2-K2 |
| F10 | **WECO „Kracherinferno“** | Knallersortiment, über 150 Einzelteile, 4-fach sortiert | 4,99 € | **Siehe 10.37** (26 × 4 × 28) | Schwarz-rot mit **Flammen**, Name „KRACHER“ gelb-rot, „INFERNO“ weiß, schräg. „Ultimatives China-Knall-Sortiment“ weiß quer. Unten 4 Bildfelder: „4x Mini-Knaller 30“, „2x Knaller“, „2x Riesen-China-Böller“, „2x Super-Böller II“ (rote Schachteln). Runder Sticker „über 150 Einzelteile“ weiß/rot. | N-1,12-B3-K1, D04-F2 |

---

## 6. Raketensortimente (F2, ab 18)

Die Raketen sind im Handzettel ohne Packung abgebildet. Für **6.1 Phantoms and Ghosts** gibt es ein Foto der echten Packung (von Fabian) und das Auspack-Video: **klare Folientüte mit Aufdruck und Kopfkarte** (Fabian, 13.12.2026: klar, wie im Video). **Für die übrigen Sets [Annahme]:** dieselbe Bauart (Folientüte + Kopfkarte), Raketen nebeneinander, **alle in dieselbe Richtung** (Spitzen zur Kopfkarte, Stäbe zum anderen Ende). Maße: Länge = längste Rakete + 20, Breite an der Kopfkarte = Anzahl × Kopf-Ø / 2 (zwei Lagen) + 4, zum Stabende auf ca. 40 % verjüngt.

**Nachtrag Auspack-Video 2026 (FireworksandBalloons):** Dort stecken alle Raketensets (Phantoms and Ghosts, Heroes of Fire, Rocket Clash, Prestige u. a.) in einer **klaren, durchsichtigen Folientüte** (nicht schwarz), oben eine bedruckte **Kopfkarte** quer über die ganze Breite (H ≈ 8–10), Raketen **Köpfe oben** nebeneinander in 1–3 Reihen, Tüte zum Stabende hin verjüngt; bei WECO-Sets ein runder Aufkleber (Ø 8, schwarz-rot-gold, „Qualität – Made in Germany“°) etwa auf halber Höhe. Maße (Kopfbreite ≈ 15 cm als Maßstab) [Annahme ±15 %]: Phantoms and Ghosts oben 25 breit, unten 10, Länge ≈ 75; große Sets (Heroes of Fire, Rocket Clash) oben 38–40 breit, Länge ≈ 90. **Achtung:** 6.1 bleibt wie von Fabian per Foto vorgegeben (schwarze Tüte mit Fenster), bis er etwas anderes sagt.

**Großsortimente (Videos nachgesehen, 13.12.2026):** **World Champion** (6.4) und **Super Sonic** (6.7) stecken beide in einer **klaren Folientüte mit Kopfkarte**, nicht in einer Kartonschale.

### 6.1 NICO „Phantoms and Ghosts“, 11 Teile, 13,99 €
Nach Fabians Packungsfoto und dem Auspack-Video (13.12.2026). Aussehen = Foto, Folie klar; alle **Maße in cm sind Annahme** (aus Foto-Verhältnissen geschätzt, kein Maßstab im Bild).

**Packung (Folientüte):**
- Form: flache Tüte, **L 90**, an der Kopfkarte **29 breit**, direkt hinter der Kopfkarte (ab x = 15) in **einer geraden Linie auf 12 verjüngt**, keine Ausbuchtung (Fabian, 13.12.2026); Höhe direkt hinter der Karte **7,5**, ebenso gerade auf 2 am Ende abfallend. Die ersten 11,5 cm sind flach verschweißt (dort steckt die Kopfkarte). Das Tütenende ist auf dem Foto abgeschnitten [Annahme: gerade verschweißt].
- Folie: **klar, durchsichtig** (Fabian, 13.12.2026, wie im Auspack-Video: Raketen sind durch die Folie gut zu sehen; auf Fabians Foto wirkte sie vor dunklem Grund schwarz). Material: Transmission 1, Roughness 0,05, IOR 1,45, Klarlack 0,8, nur der Aufdruck ist deckend; dazu leichte **Knitterfalten** (Noise-Bump: Scale 9, Detail 2, Stärke 0,2), damit Lichtkanten zeigen, dass es Plastik ist. An beiden Längsseiten ein **klarer Schweißrand** 1,2 cm (Alpha 0,3). Ein eigenes Sichtfenster entfällt (ganze Tüte klar); der schwarze Rand von früher entfällt ebenfalls. Der Aufdruck sitzt direkt auf der klaren Folie: oben nur einzelne Motive (dünne dunkle Linien, weiße Sterne), zum schmalen Ende hin das **deckende Magenta-Band** (Video: unteres Drittel der Tüte pink bedruckt mit „Phantoms and Ghosts“, Geist und gelbem „11“-Stern). Die weißen Geisterschwaden vom Foto sind **weggelassen** (Fabian, 13.12.2026).
- Druck auf der Folie (von Kopfkarte zum Ende): weißes **Geistergesicht** (Sechseck, 2 schwarze Augen, Dreiecksmund) gleich hinter der Kopfkarte; weißer **Explosionsstern** mit schwarzem Kern; Umriss eines **blauen Geists** (#2E63C9, Linie); ab x = 58 **Magenta-Band** #C61C8C bis zum Ende mit „**Phantoms**“ (Magenta, weiße Kontur) und „**and Ghosts**“ (weiß), dunkler **Kapuzengeist** mit rosa Augen und „CATCH ME“, weißer Stern, **gelber Stern mit großer „11“** (schwarz).

**Kopfkarte** (Karton, **12 × 29**, 1,2 mm, am Tüten-Kopf eingeschweißt, Raketenspitzen zeigen zu ihr):
- Grund schwarz, breites **Magenta-Band** über die Karte; an der Innenkante **gelber Streifen** mit kleiner Schrift „11-teiliges Raketensortiment“.
- „**Phantoms**“ groß Magenta mit weißer Kontur, darunter „**and Ghosts**“ weiß, kleiner „11 Sound-Raketen“.
- Oben **NICO-Logo** (gelbes Feld mit roten Flammen, „NICO“ schwarz), rundes Emblem, Kapuzengeist „CATCH ME“, weißer Stern, blauer Geist-Umriss, unten **QR-Code**.

**Raketen** (alle Spitzen zur Kopfkarte, Etikettschrift längs zur Achse, liegt auf dem Foto „kopfüber“):
- **6 × „Ghost“**: stumpfe schwarze Spitze H **3,0**; Kopf Ø **3,4**, L **11,0** mit Rundum-Etikett (Grundfarbe, 12-zackige Comic-Explosion, „Ghost“ weiß mit schwarzer Kontur längs, „NICO“ klein); dünner schwarzer Motor Ø **2,0**, L **9,0** mit feiner grauer Warnschrift und weißen Ringen; **rote Kappe** (Kragen 0,5 + Kegel 2,5) mit **grüner Zündschnur** (Ø 0,24, L 2,5); Holzstab 0,6 × 0,9, L **55**. Gesamt ≈ **70**.
  - Farben: Blau #3E7FD6 / gelbe Explosion; Schwarz / Pink #E0218A; Magenta #B3197F / schwarz; Gelb #F2E600 / blau (NICO blau, weiße Kontur).
- **5 × „Phantom“**: **oben keine Kappe/Spitze**, der Kopf endet flach (Fabian, 13.12.2026); langer Kopf Ø **2,6**, L **16,0** direkt bis zur roten Düsenkappe (kein sichtbarer Motor); rote Düsenkappe (Kragen 0,5 + Kegel 2,0), grüne Zündschnur mit **roter Kappe auf der Lunte** (Ø 0,7, L 1,5, sitzt über dem Lunten-Ende); Stab L **45**. Gesamt ≈ **62**. Grund Blau #3E7FD6 oder Schwarz, weiße Explosion, „Phantom“ Magenta #C21A8C mit weißer Kontur, „NICO“ gelb.
- **Reihenfolge** quer in der Tüte (wie Foto): Ghost gelb, Ghost schwarz, Phantom blau, Ghost magenta, Phantom schwarz, Ghost blau, Phantom blau, Ghost schwarz, Phantom schwarz, Ghost blau, Phantom blau.
- Lage: Ghost-Spitzen 16 cm, Phantom-Spitzen 23,5 cm vom Kopfende (leicht versetzt); quer verteilt auf 21 cm, Köpfe in zwei Lagen (jede zweite Rakete obenauf), Stäbe laufen zum schmalen Ende zusammen.
- **Platz:** T01 (6 Stück), D02-F3 hochkant (3 Stück).

### 6.2 NICO „Heroes of Fire“, 27 Teile, 27,99 €
- Drei Größen, je **9 Stück** [Anzahl je Größe Annahme]: **groß** wie Ghost (Kopf Ø 3,4, L 11, gesamt ≈ 73), **mittel** Kopf Ø 2,8, L 9, Stab 48, gesamt ≈ 63, **klein** Kopf Ø 2,2, L 7, Stab 40, gesamt ≈ 52.
- Alle: schwarzer Kegelkopf, schwarzer Körper, **oranger** Düsen-Kegel #F2701A, Holzstab.
- Etiketten in 5 Farben gemischt: **Lila** #8B3FC7, **Hellgrün** #6BD425, **Blau** #3A7BD5, **Gelb** #F2E600, **Pink** #E83E8C; darauf senkrecht dunkle Schrift, im Handzettel nicht lesbar° [Annahme: „Power-Effekt“].
- Packung (Annahme wie oben), Kopfkarte rot-orange mit Flammenrand, Name gelb mit schwarzer Kontur.
- **Platz:** T01 (4 Stück), D02-F4 hochkant (2 Stück).

### 6.3 NICO „Golden Hero“, 5 Teile, R, Preis folgt (Spiel: 14,99 €)
- Spitze: **goldener** glänzender Kegel (Gold #E8A317 → Orange #F28C1A, Metallic 0.8) Ø **4,0**, H **6,5**.
- Kopf: Ø 4,0, L **10**, zwei Sorten im Wechsel (Handzettel vergrößert geprüft):
  - **„GOLDEN Brocade“** (Rakete 1, 3, 5): Grund dunkel-braun mit goldenen Feuerwerks-Funken, „GOLDEN“ weiß klein + „Brocade“ große Gold-Schreibschrift mit schwarzer Kontur, **senkrecht** (von unten nach oben lesbar).
  - **„GOLDEN Willow“** (Rakete 2, 4): Grund **Gold-Glitzer** (gelb-gold, Funkelpunkte), Schrift gleich aufgebaut, „Willow“ schwarz-gold.
  - Unter dem Kopf ein 1 cm gelbes Band mit kleinem „NICO“.
- Körper Ø 2,4, L 12, schwarz; Düse **orange**, lang (L 6); Stab L 60. Gesamt ≈ 78.
- **Packung (Foto einer Vorjahres-Packung, Video-Vorschaubild):** klare Folientüte (Bauart wie Nachtrag oben), Köpfe oben nebeneinander in einer Reihe, oben **Kopfkarte ≈ 30 × 10**: gelb-goldener Grund mit dunklem Streifen oben, Name „**GOLDEN HERO**“ in orange-gelber Metallic-Blockschrift, rechts oben NICO-Drache (gelb), rechts unten „NICO“ schwarz + gelbe Flammen; unten gelbes Band „… Effekte / Ausgewählte Gold-Stern-Effekte“°. Auf dem Vorjahresfoto sind die Spitzen **schwarz-silber**, im Handzettel 2026 **gold** → Handzettel gilt (gold).
- **Platz:** T01 (3 Stück), D02-F2 hochkant (3 Stück).

### 6.4 WECO „World Champion“, über 20 Teile, 19,99 €
**Packung (Auspack-Video 198–206 s, in der Hand gesehen; am 14.12.2026 auf Fabians Wunsch neu gemessen und vergrößert):** lange **klare Folientüte** ≈ **34 breit** an der Kopfkarte, zum Ende nur leicht auf ≈ **26** verjüngt, Länge ≈ **110**, prall gefüllt ≈ **12 dick** hinter der Karte und ≈ 9 am Ende [Annahme ±15 %, Maßstab Kopf- und Schulterbreite des Auspackers]. Der ganze Beipack (Fontänen, Vulkan, Stab-Batterien, Böller) liegt **innerhalb** der Tüte, unterhalb des Deutschland-Bands (ab ≈ 55 cm vom Kopfende). Oben **Kopfkarte 32 × 9**: gelb-orange-rote **Flammen**, Name „**WORLD**“ / „**CHAMPION**“ weiß mit roter Kontur, fett, schräg; darunter „Innovatives-Familien-Sortiment“ weiß; rechts rundes Siegel mit Deutschland-Fahne und WECO; links oben kleines Feld „… EINZELTEILE“°. In der Tüte oben die **Raketen Köpfe oben** nebeneinander (Ogiven-Köpfe, farbige Etiketten mit WECO), auf halber Höhe ein breites **Schwarz-Rot-Gold-Band** (3 Streifen je 5, zusammen ≈ 15 hoch, ≈ 46 cm vom Kopfende) quer über die Tüte mit großem rundem Siegel „QUALITÄT von **weco** – RAKETEN – MADE IN GERMANY“ (Ø 16, silberner Rand, pinker Daumen), darunter die übrigen Teile (Fontänen, Batterien, Böller; pink-gelb). Inhalt laut Handzettel:
- **7 Raketen** mit **dickem Ogiven-Kopf**: Ø **4,5**, L 14, schwarz glänzend mit 8 flachen Längsrillen, Spitze kleine goldene Kappe Ø 1. Etikettband 7 cm darunter in je einer Farbe (Gelb, Rot mit Schrift „DEVIL“°, Silber-Blau, Grün, Pink, Türkis, Orange-Gold) mit rundem weißem Siegel oben. Unter dem Etikett schwarzes Band mit WECO. Körper schwarz Ø 2,2, Düse orange, Stab L 55.
- 2 Fontänen-Zylinder Ø 7, H 13: „Fire Bees“ (orange-gelb, Bienen) und „Crazy Bees“ (pink, Biene).
- 1 kleiner Karton „Überraschungs-Vulkan“ 15 × 9 × 9 (lila-rosa) und 1 Kegel lila (Ø 7, H 14).
- 2 Stab-Batterien „60 BATTERIE“: lila Röhre Ø 3, L 30 auf schwarzem Kreuzfuß Ø 12.
- 1 Schachtel „Super-Böller I“ (rot, 7 × 4 × 2), 1 Schachtel „Riesen-China-Böller D“ (rot-weiß, 7 × 5 × 2), 2 rote Einzelböller.
- **Platz:** T03 (4 Stück), N-0,12-B3-K1.

### 6.5 WECO „Rocket Clash“, Kugel- und Effektraketen, 12 Teile, R, 19,99 €
- **8 Effektraketen**: schwarzer, glatter Kegelkopf Ø **4,0**, H 7; Kopf L 9 mit **Glitzer-Etikett** in Rot, Grün, Grün, Orange, Gelb, Grün, Orange-Gelb, Gelb (Funkenmuster), unten schwarzes Band mit WECO. Körper schwarz Ø 2,4, L 12, Düse orange, Stab L 60.
- **4 Kugelraketen**: Kopf ist eine **Folien-Glitzerkugel** Ø **4,5** (Rot, Grün, Lila, Gold; Metallic 0.9, Roughness 0.3, leicht facettiert), darunter schwarzes Röhrchen Ø 1,8, L 10 mit farbigem Etikett, Düse orange, Stab L 50.
- **Platz:** T01 (3 Stück).

### 6.6 WECO „Prestige“, Premium-Gold-Raketen, 5 Teile, Neu, R, Preis folgt (Spiel: 24,99 €)
- Spitze: **stumpfer** schwarzer Kegel mit Filz-Glitzer-Struktur (Normal-Noise), Ø **4,6**, H 6.
- Kopf: Ø 4,6, L **10**, Etikett (Handzettel vergrößert geprüft) von oben: 1 cm Wirbel-Muster, schräg umlaufendes Band mit „**GOLD**“ (weiß mit dunkler Kontur), darunter schräges Band mit „**RAKETE**“ (weiß), darunter große **römische Ziffer** „I“ oder „II“ weiß; unten **orange-gelbes** Feld mit WECO-Logo (weiß, „feuerwerk“). Sorte **I**: Grund lila-schwarz mit goldenen Wirbellinien, GOLD-Band **gelb**, RAKETE-Band **pink**. Sorte **II**: Grund petrol-blau mit goldenen Wirbellinien, GOLD-Band **orange-bronze**, RAKETE-Band **hellblau**. Reihenfolge I, II, I, II, I.
- Körper schwarz Ø **2,8** (dick), L 14, Düse orange mit kleiner Seitenlasche (Flügel 2 × 3 cm), Stab L 60.
- **Platz:** T01 (3 Stück), D02-F1 hochkant (3 Stück).

### 6.7 WECO „Super Sonic“, über 200 Teile, Preis folgt (Spiel: 29,99 €)
**Packung (Video von Fabian, erste 40 s, 13.12.2026):** lange **klare Folientüte** mit Kopfkarte, alles durch die Folie sichtbar. Tüte ≈ **24 breit** an der Karte, zum Ende auf ≈ 14 verjüngt, Länge ≈ **70**, Dicke ≈ 7 [Annahme ±15 %, Maßstab Kopfbreite]. **Kopfkarte 24 × 9**: Grund schwarz-dunkelblau mit **blau-lila Schallwellen/Lichtstreifen**; Name „**SUPER**“ blau #3A6FE0 / „**SONIC**“ weiß, fett, kursiv, mit dunkler Kontur; links weißes Feld „**220** EINZELTEILE“ (schwarz, groß); oben links hellblaues Band „Inkl. 7 Super-Effekt-Raketen“° mit weißem Barcode-Feld darüber; rechts rundes **pinkes Gütesiegel** „Qualität von WECO“; unten **türkis-blaues Band** „Mega-Familien-Sortiment“ weiß; rechts unten WECO-Logo pink. **Anordnung in der Tüte (von oben):** 7 Raketen **Köpfe oben** nebeneinander (lila-blaue Köpfe, orange Düsen sichtbar), auf ihnen ein weißes **Inhalts-Etikett** (≈ 7 × 9, schräg aufgeklebt), darunter die Schachteln übereinander gestapelt: „**KNATTER-FRITZE** 20“ (blau, Comic-Figur), „Knallteufel“ (rot, Teufelchen, 2 ×), „BLITZ …“ (grün-blau), Wunderkerzen, weitere Kleinteile; die Raketenstäbe laufen hinter den Schachteln bis zum Tütenende. Inhalt laut Bild:
- 7 Raketen mit **stumpfem schwarzem Glitzer-Kegelkopf** Ø 4, Etikett **blau-lila** mit „RED STAR ROCKET“° (weiß/rot), die beiden äußeren rot-orange „BURST ROCKET“°; Düse orange, Stab.
- Kleinteile-Schachteln: 2 × „Knallteufel 50 Stück“ (rot, 8 × 5 × 3), „Knallerbsen 10 Stück“ (blau-gelb), Wunderkerzen-Päckchen (grün, 18 × 4 × 1), „Color-Sprüher“ (bunte Konfetti, 18 × 4 × 3), „Funkenwirbel 6“ (blau, lachende Wolke), „Knatter-Fritze 20“ (blau-rot), „Dicke Brummer 3“ (gelb, Biene), „Feuer-Wirbel 10“ (rot, Marienkäfer), 2 × „Meteorite 6“ (schwarz mit Sternen).
- **Platz:** T03 (3 Stück), N-0,12-B3-K2.

---

## 7. Sortimente und Jugendfeuerwerk

| Nr | Name im Spiel | Vorbild-Typ | Daten | Form / Maß [Annahme] | Aussehen | Platz |
|---|---|---|---|---|---|---|
| X1 | **NICO „Snap & Sparkle“** | Feuerwerkssortiment, F2, Neu | über 90 Effekte, Preis folgt (Spiel: 19,99 €) | **Siehe 10.61** (klare Tüte 20 × 75 mit Kopfkarte) | Auf der Titelseite stehen NICO-Artikel, die vermutlich zu diesem Set gehören [Annahme]: Raketen „Blaze“ (Kopf orange-rot, „RED STAR ROCKET“) und „Spark“ (hellblau, „BLUE STAR ROCKET“), 2 goldene Glitter-Röhren, Schachtel „Knallschote“ (rot, Chili mit Sombrero), „NICO Biene“ (grün, Biene, „5x“), „Silber-Knallteufel“ (grau, roter Teufel, „50“), „Blitz-Cracker“ (rot, Vikinger mit Axt, „10 Stück“), ein Bombenrohr (beige, rote Spitze), ein Flügelkreisel mit Flammenflügel. Diese Bilder auf die Front als Collage. | N-0,12-B3-K3 |
| X2 | **WECO „Magic Box“** | Leuchtfeuerwerkssortiment, F2 | über 50 Teile, 9,99 € | **Siehe 10.35** (38 × 8 × 28) | Schwarz, **Collage** aus kleinen Produktbildern (Meteorite, Knallerbsen, Chrysanthemen-Fontäne, Quattro, Römisches Licht), bunte **Sterne** (Lila, Blau, Gelb, Pink, Grün) quer. Name „MAGIC BOX“ silber-weiß 3D auf pink-orangem Schrägband, darunter „Zauberhaftes Leuchtsortiment“. Links gelber Stern „über 50 Einzelteile“. | N-0,12-B4-K1, D03-F2 |
| X3 | **WECO „Leuchtspektakel“** | Leuchtfeuerwerkssortiment, F2 | 9 Teile, 6,99 € | **Siehe 10.36** (Beutel 30 × 32 + Kopfkarte) | Kopf schwarz, Name „LEUCHT-SPEKTAKEL“ pink/grün, rotes Feld „9 Teile“. In der Schale: grün-gelbe Schachtel „Chico-Chico“, blaue „Chrysanthemen-Fontäne“, schwarzes „Römisches Licht“, lila Kegel „Quattro“, oranger Kegel, rote Fontäne. | N-1,12-B3-K3, D03-F2 |
| X4 | **WECO „Skyfire Collection“** | Feuerwerkssortiment, F2, Neu, R | 19 Teile, 15-fach sortiert, 35,99 € | **Siehe 10.46** (44 × 14 × 33) | Collage der Einzel-Batterien (bunt), darüber **orange-gelbe Blitze** quer über die ganze Front. Name „SKYFIRE“ weiß, „COLLECTION“ weiß-rot. Schwarzes Band „Mega-Selection-Pack“, „15-fach sortiert“. Seite: Inhaltsliste (graue Linien). | N-0,12-B4-K2+K3, T03 |
| X5 | **WECO „Jewels of the Sky“** | Brillant-Batteriefeuerwerk, F2, R | 8 Teile, insgesamt 253 Schuss, 27,99 € | **Siehe 10.50** (48 × 38 × 13) | Schwarz, Collage aus 8 Batterie-Etiketten (blau, grün, rot, lila). Name „JEWELS OF THE SKY“ in Blau-Grün-Gelb, kleiner **Diamant** (Raute in Grün/Blau). „253 SCHUSS“ und „8 TEILE“ groß weiß. „Brillant-Batteriefeuerwerk-Sortiment“. | T03, N-0,12-B4-K1 (obenauf) |
| J1 | **WECO „Zauberlichter“** | Zauberlichter, F1, 5-fach sortiert | 10 Stück, 70 s, 2,99 € | **Siehe 10.23** (Beutel 9 × 58) | Stäbe in Gelb, Grün, Rot/Pink, Lila, Blau (je 2), unteres Ende 8 cm drahtgrau. Kopfkarte lila-pink mit Comic-**Zauberer** (Brille, schwarzer Hut), Name „ZAUBERLICHTER“ gelb, „10 Stück“. | D01-H |
| J2 | **WECO „Little Monster“** | Jugendfeuerwerk, F1, R | über 180 Teile, 4,99 € | **Siehe 10.42** (28 × 5 × 38) | **Gelber Rand**, Collage: grünes **Plüschmonster** mit großen Augen und ein lila Monster, Name „LITTLE“ gelb, „MONSTER“ weiß. Felder: „Premium-Wunderkerzen 8-fach sortiert ca. 35 Sekunden“, „Party-Knaller 4 Stück“, „Feuerwirbel 6“, „180 Einzelteile“. | D01-F2 |
| J3 | **WECO „Funkenritter“** | Jugendfeuerwerk, F1, Neu, R | 395 Teile, 14-fach sortiert, 9,99 € | **Siehe 10.60** (42 × 8 × 34) | **Chibi-Feuerritter** links (weiße Flammenhaare, rote Augen, schwarze Rüstung, Feuerball in der Hand). Name „FUNKEN“ weiß-blau, „RITTER“ weiß, groß. Collage: Wunderkerzen, Knirpse 50, Hexe, Sternentanz, Power-Flash 8, Funkenwirbel. „395 EINZELTEILE“ rot. Rand türkis und rot. | D01-F1 |
| J4 | **WECO Tischfeuerwerk**, 5 Motive | Tischfeuerwerk, F1, R | je Stück 4,99 € | **Siehe 10.43** (Zylinder Ø 7, H 19) | Comic-Karikaturen: **„PARTY BOX“** gelb-orange (Paar), **„FUNNY BOX“** blau (Clown mit Spiralfeder), **„PARTY GAG“** türkis (Mann mit Hut), **„PARTY STAR“** rot-orange (Paar, Herz), **„HAPPY NEW YEAR“** lila-blau (Paar mit Partyhüten, Sektglas). Schrift oben im Bogen, unten schwarzes Band mit WECO. | D01-F3 |
| J5 | **WECO „Party-Fun-Bag“** | Tischfeuerwerk-Set, F1, R | 4 Teile, 2,99 € | **Siehe 10.47** (24 × 6 × 11) | Lila-pink **Konfetti** und Luftschlangen, Name „PARTY-FUN-BAG“ gelb-grün, „4 Teile“ gelb. Röhrchen: „PROSIT NEUJAHR“ orange-blau mit Smiley, „PARTY STAR“ rot, „PROSIT NEUJAHR“ grün mit grünen Konfetti, „PARTY STAR“ pink-grün; rote Kappen. | D01-F4 |

---

## 8. Belegung Reihe B (Übersicht)

Regeln: Ware bis 2 cm hinter die Korbkante, nach hinten mit derselben Sorte auffüllen. Kartons kippen mit der Korbneigung (8°). Abstand 1 cm. Kleine Würfel (Kante ≤ 14) bis 2 Lagen hoch. Lange Verbunde liegen quer über 2 Körbe (Trennstab dort weglassen). Zufalls-Drehung ±4° um Z.

**Seite S (WECO, Blick nach +Y):**
| Boden | B1 (K1 / K2 / K3) | B2 | B3 | B4 |
|---|---|---|---|---|
| 1,12 | Big Bang / Discovery / Viking | Gargoyle / Gold Dust / Flashback | Laser / Outburst / Yin + Yan | Stormy Flash / Matrix / Trinity of Fire |
| 0,62 | Fire & Ice / Daredevil / Rainbow Sky | Beastmaster / Skyfall / Heaven's Glow | Essence of Fire / Big Surprise / Deamon Drums | Deamon Drums / Standing Ovation / Final Countdown |
| 0,12 | Game Show / Rising Colours / Magic Dance | Daybreak / Final Countdown / Standing Ovation | Gold-Vulkan-Vorrat (3 × 3 Stück) / Double Feature-Vorrat / Flash Bang-Vorrat | Skyfire Collection (K1+K2) / Jewels of the Sky |

**Seite N (NICO, ALBERT, Bodenfeuerwerk, Sortimente, Blick nach −Y):**
| Boden | B1 (K1 / K2 / K3) | B2 | B3 | B4 |
|---|---|---|---|---|
| 1,12 | Jokers Inferno / Golden Tiger / Pink Pirate | Lucky No. 7 / Flash Bang / Double Crusher | Gold-Vulkan / Premium-Vulkan / Premium-Vulkan | Kracherinferno / Leuchtspektakel / Double Feature |
| 0,62 | Black Moon Burn / Horizon Shaker / Cosmic Treasure | Argento Ballerino / Neon City / Al Dorado | Kracherinferno / Magic Box / Leuchtspektakel | Snap & Sparkle / Horizon Shaker / Black Moon Burn |
| 0,12 | Fantastic Sky / Gemini Strike (K2+K3) | Neon Knight (K1+K2) / Golden Tiger-Vorrat | World Champion / Super Sonic / Snap & Sparkle | Magic Box / Skyfire Collection (K2+K3) |

Hinweis: In den Tabellen der Abschnitte 3–7 ist je Produkt der Hauptplatz genannt; Abweichungen gelten wie in dieser Übersicht (sie ist maßgebend).

**Aufsteller:**
- `FW_Display_01` (lila, West, vorn): **nur F1-Jugendware**: F1 = Funkenritter, F2 = Little Monster, F3 = Tischfeuerwerk (5 Motive gemischt), F4 = Party-Fun-Bag. Haken: Zauberlichter.
- `FW_Display_02` (lila, West, hinten): Raketensortimente hochkant: F1 = Prestige, F2 = Golden Hero, F3 = Phantoms and Ghosts, F4 = Heroes of Fire.
- `FW_Display_03` und `_04` (gelb, Ost): F1 = Gold-Vulkan, F2 = Magic Box / Leuchtspektakel, F3 = Premium-Vulkan (4 Sorten in Reihe), F4 = Yin + Yan. Haken: Beast Shots. **Annahme:** F1-Ware (Jugend, ab 12) steht im Spiel getrennt von F2 (ab 18), darum nur in `FW_Display_01`.

**Truhen:**
- `T01` (x 3,7–5,9): Raketensortimente liegend in 2 Lagen (Phantoms and Ghosts, Heroes of Fire, Golden Hero, Rocket Clash, Prestige), leicht verrutscht (±8° um X/Y).
- `T02` (x 5,9–8,1): Verbund-Batterien: Rising Colours, Magic Dance, Daybreak, Game Show, Fantastic Sky, Gemini Strike, Neon Knight (je 1–2, Lange Seite in x).
- `T03` (x 8,1–10,3): große Sortimente: World Champion, Super Sonic, Skyfire Collection, Jewels of the Sky, obenauf Deamon Drums (Titelprodukt) 4 Stück.

**Spielzustand „29.12., 6:05 Uhr“ (optional):** zwei Collections `FW_FILL_OPENING` (95 % voll) und `FW_FILL_RUSH` (Titel- und Aktionsware 80 % leer, je leerem Korb ein rotes Schild „AUSVERKAUFT“ 15 × 8 cm, 3–5 Kartons schräg auf dem Boden) [Annahme].

---

## 9. Abnahme
- [ ] Skript läuft fehlerfrei, jedes Produkt einmal als Vorlage, im Laden nur Linked Duplicates.
- [ ] Kein echter Marken- oder Produktname, kein echtes Logo, kein Foto. Nur WECO, NICO, ALBERT und die Namen aus dieser Datei.
- [ ] Nur geschlossene Verpackungen und Attrappen, keine Zündschnüre, kein Innenleben.
- [ ] Jedes Produkt hat Form, Maß, Hauptfarbe und Motiv laut Tabelle und ist auf `feuerwerk_studio.png` von seinen Nachbarn unterscheidbar.
- [ ] WECO-Batterien zeigen Layout W (Röhren + schräge Deckpappe oben, pinkes „1x ANZÜNDEN“, Schusszahl unten), NICO das gelbe Band, ALBERT die geschlossene Muster-Oberseite.
- [ ] „Lucky No. 7“ ist ein Dreiecks-Prisma, „Yin/Yang“ Zylinder mit Deckel, Premium-Vulkane Kegel mit Glitzerfolie.
- [ ] Raketen: Kegel, dicker Kopf, dünner Körper, Düse, Stab, Längen laut Abschnitt 6.
- [ ] Große Ware unten, kleine oben, F1-Ware nur in `FW_Display_01`, Raketen in T01 und `FW_Display_02`.
- [ ] Polygonzahl der Abteilung unter 250.000.

---

## 10. Detail-Anleitungen nach Fotos (ersetzen die Tabellenzeile)

Ab 13.12.2026 wird jeder Artikel einzeln nach mehreren Fotos (verschiedene Winkel, auch Vorjahre mit gleichem Design) beschrieben, so genau wie 6.1 „Phantoms and Ghosts“. Steht ein Artikel hier, gilt **dieser Abschnitt** statt der Tabellenzeile. Maße sind aus Fotos geschätzt (Hand im Bild, Seitenverhältnisse) = **[Annahme]**, außer es steht „belegt“ dabei. Nicht gesehene Seiten sind mit ° markiert.

### 10.1 WECO „Flash Bang“, Knallbombetten 10 Stück (F9)
**Schachtel** (Faltschachtel, liegend, Hauptseite = lange Seite): **23 × 5,5 × 11,5** (B × T × H).
- Grund aller Seiten: Schwarz #111 mit **Feuer**: orange-gelbe Flammen #F28C1A → #FFD23A von links unten und rechts, dazwischen grauer **Metallgitter-Streifen** (Raute-Muster, #6E6E6E auf #2A2A2A) quer über die untere Hälfte.
- Front links oben „**FLASH**“ gelb #FFE000, darunter rechts versetzt „**BANG**“ weiß, beide fette Blockschrift mit schwarzem Schatten, leicht schräg ansteigend (ca. 8°), Höhe je ca. 3,2 cm.
- Front links unten „**10**“ weiß groß (Höhe 4 cm), darunter „**STÜCK**“ weiß klein.
- Rechts daneben **rotes Band** #C8102E (schräg, 9 × 1,6) mit weißer Schrift „Mit lautem Knalleffekt“ (so im Handzettel 2026/27; ältere Jahrgänge: „Mit lautem Blitzknall“).
- Front rechts: **Bombette als Bild** stehend (H 8, wie unten beschrieben), daneben oben das runde **WECO-Gütesiegel** (Ø 4,2: pinker Ring #E6007E, weiße Mitte, Daumen-hoch-Symbol, „QUALITÄT“ oben, „DEUTSCHLAND“ unten) und darunter das **WECO-Logo** (pink, weiße Kontur, darunter weiß „feuerwerk“).
- **Oberseite** (Handzettel-Bild): oben dunkelrotes Band #7A0E14 über die ganze Länge mit weißem „Mit lautem Knalleffekt“ (auf dem Kopf, zur Rückseite gelesen), davor Flammen und rechts WECO-Logo pink. **Linke Schmalseite:** Flammen-Grund, WECO-Logo pink senkrecht. Rechte Schmalseite°: wie links. **Rückseite°**: Flammen-Grund, weißer Textblock 14 × 6 (graue Linien als Warntext), Strichcode 4 × 2,5 weiß unten rechts, F2-Prüffeld.

**Bombette** (10 Stück liegen nicht sichtbar in der Schachtel; im Laden nur die Schachtel. Eine Bombette einzeln als Vorlage für Bild/Werbung):
- **Rohr** Ø **2,4**, H **10,5**, schwarz glänzend #151515 (Roughness 0.35).
- **Standfuß**: runde schwarze Kunststoffscheibe Ø **5,0**, H **0,7**, mit hellgrauer Oberkante (Ring 0,3 breit, #9A9A9A), Rohr steht mittig darauf.
- Oben **gelbes Band** #FFE000, 1,8 hoch, darauf schwarzer Pfeil nach oben und „**Hier oben!**“ schwarz klein; Abschluss **rote Papierkappe** #A8141C, Ø 2,5, H 0,3, flach.
- Rohr-Etikett: Schwarz mit grauem **Metallgitter-Muster** (diagonales Rautennetz #555 auf #1A1A1A) und einem breiten hellgrauen Schrägstreifen; kleines rundes Logo „VPI“ weiß-schwarz unter dem gelben Band.
- Etikett längs (Schrift läuft von unten nach oben): „**FLASH**“ gelb, „**BANG**“ weiß, fett, Höhe 1,3; darüber WECO-Logo pink klein; auf der Rückseite des Rohrs graue Kleinschrift (Warntext°).
- **Platz:** N-1,12-B2-K2 (Schachteln liegend, je 3 übereinander).

### 10.2 WECO „Yin“ / „Yang“, Fontänen-Batterie, 2 Varianten (F4)
**Form:** stehender **Zylinder Ø 10, H 14,5** (Verhältnis H : Ø ≈ 1,45 aus Fotos) + **Stülpdeckel** Ø 10,4, H 2,0, undurchsichtig bedruckt (siehe „Deckel“ unten). Rundum laminiertes Papier, glänzend (Roughness 0,25).
- **Oberer Rand der Dose** (unter dem Deckel sichtbar): schwarzes Band 2,0 hoch rundum; vorn links ein kleines **pinkes Fähnchen** #E6007E mit weißem „1x ANZÜNDEN“ (3 × 0,8).
- **Oberseite** (Deckel ab): Magenta #C0186E mit dunklem Rauten-/Schriftmuster°, darin kleine dunkle Löcher° (Fontänen-Mündungen).
- **Front** (Mitte vorn, Abwicklung 31,4 × 14,5; Front = mittleres Drittel):
  - Großes **Yin-Yang-Zeichen**, angeschnitten, links vom Namen (Ø ≈ 12, nur rechte Hälfte sichtbar, schwarz/weiß mit den zwei Punkten).
  - Senkrechtes **graues Namensfeld** (3 × 9, #9A9A9A, Schrägkante oben) mit „**YIN**“ schwarz bzw. „**YANG**“ rot #D0201A, fette Blockschrift, von unten nach oben.
  - Rechts daneben senkrecht weiße Kleinschrift „Multi-Colour-Fontänen-Batterie“ (Yin) bzw. „Crackling-Fontänen-Batterie“ (Yang).
  - Oben **WECO-Logo** in schwarzem Kasten (4,5 × 2), rechts darunter das **runde Gütesiegel** (Ø 3,2, pink/weiß, „QUALITÄT DEUTSCHLAND“).
  - Unten: „**ca. 45 Sek.**“ (45 weiß groß 3,0 hoch, „Brenndauer“ klein), daneben gestapelt „ca. **10 m** Effekthöhe“ und „**22 mm** Kaliber“, weiß.
  - Links unten ein **dunkler Textblock** 4,5 × 4 (Yin dunkelblau, Yang dunkelrot) mit weißem Effekttext (z. B. Yin: „Leuchtsterne in Rosarot, Zitronengelb und Blau …“), als weiße Linien.
- **Yin**-Grund: Schwarz → Dunkelblau #1A2A6A mit **blauen Tusche-Spritzern** #3A5BD9 und schwarzen japanischen Pinselzeichen° (nur als Striche).
- **Yang**-Grund: Rot #C8102E → Weiß, **Kirschblüten-Zweige** (dunkle Äste, rote und rosa Blütenpunkte), weißer Spritzer-Rand.
- **Linke Seite:** QR-Code 2,5 × 2,5 auf weißem Feld, darunter kleine gelbe Piktogramme°.
- **Rückseite** (belegt durch Video): großes **weißes Feld** 12 × 10 mit WECO-Logo pink oben, schwarzer Warntext („KOMBINATION (FONTÄNE …) KAT. F2“, „unter 18 Jahren verboten“), grau als Linien; oben rechts Gefahrensymbol-Raute klein°.
- **Deckel** (laut Handzettel-Bild): Oberseite mit großem **Yin-Yang-Zeichen** im Stil der Variante (Yin: blau-schwarz mit Pinselzeichen, Yang: weiß-rot mit Kirschblüten). Rand rundum schwarz, vorn ein silbergraues Schrägfeld mit „**YIN**“ (dunkelblau) bzw. „**YANG**“ (rot), fett 1,4 hoch, darunter weiß klein „Deckel entfernen“.
- **Platz:** S-1,12-B3-K3 (je halb/halb), stehend.

### 10.3 WECO XXL-Fontäne „Götter-Funken XXL – Gold-Vulkan“ (F5)
**Form:** stehender Quader **10 × 10 × 21** (Grundfläche quadratisch, Höhe ≈ 2,1 × Breite laut Bild), glänzend kaschiert (Roughness 0,25). Quelle: Packungsbild im Handzettel (Front, linke Seite und Deckel sichtbar) und Werbebilder 2025.
- **Front:** Bild eines **alten Gottes** (Zeus-Typ): lange weiße Haare und Bart, wehend nach rechts, **orange glühende Augen**, ernster Blick, grau-weißes Gewand; unten rechts eine **offene Hand** mit goldenem Licht. Hintergrund hellgrau-blau mit weißen Wolken/Nebel. Oben rechts das runde **Gütesiegel** (Ø 3,5, pink/weiß) und darunter **WECO-Logo** (pink, schwarzer Kasten 4 × 2,2).
  - Schwarz-gelbes Fähnchen „**1x ANZÜNDEN**“ (gelb #FFC800 Schrift auf schwarz, 4 × 0,8) über dem Namen.
  - Name zweizeilig „**GÖTTER-**“ / „**FUNKEN**“ in **Pink #E6007E mit weißer Kontur**, fette schmale Blockschrift, leicht schräg ansteigend, je 2,2 hoch; darunter rechts „**XXL**“ weiß auf **orangem Band** #E07A10 (schräg), darunter „**Gold-Vulkan**“ weiß auf breitem orangem Band (10 × 1,6, schräg).
  - Unten links in einem schwarzen Feld: „ca. **55** Sek. Brenndauer“ (55 pink groß 2,4 hoch) und darunter „ca. **5** m Effekthöhe“ (5 pink); unten rechts schwarzes Feld „**250 g** Effektladung“ (250 weiß groß).
- **Linke Seite:** oben schwarzes Eckfeld mit „**XXL**“ weiß groß und „Gold-Vulkan“ weiß auf orangem Grund (4 × 4); darunter **Effektfoto** einer goldenen Funkenfontäne auf Schwarz (ganze Höhe); pinker Kasten (5 × 3,5, leicht schräg) mit weißem Text „Imposanter Gold-Vulkan mit goldenen Feuerblüten und blauen Leuchtkugeln“; unten links weißer **QR-Code** 3 × 3 mit „watch“ / „scan“ an den Rändern; rechts unten kleines zweites Effektfoto.
- **Deckel:** hellgrauer Wolken-Grund; links „**XXL** Gold-Vulkan“ weiß auf orangem Feld, Mitte QR-Code „watch / scan“, rechts oben schwarzes Feld mit WECO-Logo, rechts unten orangefarbenes Feld „ca. **5** m Effekthöhe“ (5 pink).
- **Rechte Seite und Rückseite°:** nicht gesehen. Annahme: rechte Seite wie linke (Effektfoto), Rückseite weißes Warntext-Feld wie bei 10.2 mit WECO-Logo, F2-Prüffeld.
- **Platz:** N-1,12-B3-K1, stehend.

### 10.4 WECO XXL „Deamon Drums“, XXL-Multi-Effekt-Fächer-Batterie (W1)
Neu 2026/27, darum nur das Handzettel-Bild als Quelle (Front, linke Seite, Oberseite sichtbar). **Form:** Quader **28 × 23 × 21** (B × T × H), glänzend kaschiert.
- **Oberseite:** flaches bedrucktes Abdeckpapier (im Auspack-Video von oben gesehen): links ca. 60 % schwarz mit **7 × 6 = 42 gedruckten Ringen** Ø 2,6 (hellgrau, innen dunkelgrau), Raster 3,3. Rechts ca. 40 % (über 3 Reihen) **Deckpappe** mit Foto weißer Brokat-Funken auf Schwarz; darauf pinker Kasten #E6007E „**347 g** Effektladung“ (weiß, 5 × 2,5) und davor ein pinkes Ausrufezeichen-Symbol. Vorn links auf den Röhren ein rundes weißes Symbol „**FÄCHER-BATTERIE**“ (Ø 3,5, pinker Fächer aus 5 Strahlen) und ein weißer Kreis „**20 mm**“ (Ø 2). Vorn rechts auf der Oberkante: „**42** SCHUSS“ weiß groß, daneben dunkelrote Kästchen „ca. **50** Sek. Brenndauer“ / „ca. **40** m Effekthöhe“.
- **Front:** Grund aus **orange-gelben und pinken Flammen** #F28C1A / #E83E8C, rechts oben gelblicher Lichtschein. Mittig-links ein **lila Dämon** #6A2A8A (Kopf in Dreiviertelansicht nach rechts, zwei große gebogene Hörner nach oben-außen, **rot glühende Augen**, weit offenes Maul mit spitzen weißen Zähnen, zerzauste lila Mähne).
  - Oben links pinkes Fähnchen **„1x ANZÜNDEN“** (weiß, 7 × 1,4, leicht schräg).
  - Name rechts der Mitte: „**DEAMON**“ dunkelrot #5A0A1E mit weißer Kontur, darunter „**DRUMS**“ weiß mit dunkelroter Kontur, fette schmale Blockschrift je 3,2 hoch, schräg ansteigend (8°).
  - Darunter quer ein **Verlaufsband** Grün #1FB57A → Blau #2347B8 (schräg, 18 × 1,6) mit weißer kursiver Schrift „XXL-Multi-Effekt-Batterie“.
  - Oben rechts **Gütesiegel** (Ø 5, silberner Ring, pinke Mitte, Daumen hoch, „QUALITÄT“ / „DEUTSCHLAND“), darunter WECO-Logo pink in schwarzem Kasten (6 × 3).
  - Unten: Band dunkelrot #4A0A14 über die ganze Breite (H 4): links „**42**“ weiß groß (3 hoch) mit „SCHUSS“, daneben zwei dunkle Kästchen „ca. **50** Sek. Brenndauer“ und „ca. **40** m Effekthöhe“; rechts darüber weißer **QR-Code** 3,5 × 3,5 mit pinkem „watch“ und „scan&“.
- **Linke Seite:** lila #4A1A6A mit Flammenresten; oben links QR-Code „watch / scan&“, daneben zwei hochkante **Effektfotos** (weiße Fontäne, weiße Sterne auf Schwarz, je 5 × 9); quer ein graues Band mit weißer Schrift „Große Brokat-Buketts mit farbigen Sternen, sowie Gold-, Wirbel- und Pfeifen-Effekte“; unten ein drittes Effektfoto und dunkelrote Kästchen „ca. 50 Sek. / ca. 40 m“.
- **Rechte Seite / Rückseite°:** nicht gesehen. Annahme: rechts wie links gespiegelt, Rückseite Flammen-Grund mit weißem Warntext-Feld, F2-Prüffeld.

### 10.5 WECO „Double Feature“, Single-Shot-Fontänen-Kombination, 4 Teile (F1)
Neu 2026/27, darum nur das Handzettel-Bild als Quelle (4 Röhren frei stehend + Karton von vorn-links-oben). Alle Maße aus Seitenverhältnissen geschätzt [Annahme].
- **Röhren (4 Stück, gleiche Form):** Zylinder **Ø 5,5, H 13,5**, glänzend bedruckt. Oben **schwarzer Deckel** (flach, Ø 5,5, H 0,3) mit einem kurzen **grünen Strich** #2BB34A (2 × 0,3, leicht gebogen) als Zündstellen-Markierung. Unten **schwarzes Band H 3** mit WECO-Logo (pink-weiß, 3 × 1,2). Darüber ein **graues Band H 1,8** #6E6E6E, auf dem der Name sitzt (Wort 1 „DOUBLE“ farbig mit weißer Kontur, Wort 2 weiß, fette Blockschrift, leicht schräg). Darüber Motiv rundum: **Monster-Figur** in Blitzen (gelb #FFE600, weiße Funken).
  - „Double **Fury**“: Grund pink/magenta #E6007E mit gelben Blitzen, grüne Monster-Silhouette; „DOUBLE“ pink.
  - „Double **Freaky**“: Grund hellblau #4FB3E8 / gelb, blaues Eis-Monster; „DOUBLE“ blau.
  - „Double **Force**“: Grund gelb-orange mit roten Lavaflecken, Stein-Monster; „DOUBLE“ grün.
  - „Double **Fire**“: Grund rot-orange #E4321E, Feuer-Monster; „DOUBLE“ rot.
- **Karton:** Quader **20 × 12 × 15** (B × T × H) [Annahme], glänzend. Grund **dunkelblau-violett** #1E1A4A mit Stadt-/Nachthimmel und **lila Blitz** #9B30D9 rechts der Mitte, unten oranger Lichtschein.
  - **Front:** links ein **Sichtfenster in Röhrenform** (oben rund, ca. 6 × 13, schwarzer Rahmen 0,4) mit klarer Folie, dahinter Röhre „Freaky“. Name „**DOUBLE**“ rot #D7192B mit weißer Kontur, darunter „**FEATURE**“ weiß mit roter Kontur, fett, 15° ansteigend (je 2,5 hoch). Darunter pinkes Band #E6007E schräg mit weißer Schrift „Single-Shot-Fontänen-Kombination“. Rechts oben **Gütesiegel** (Ø 3,5, silber, pinke Mitte, Daumen hoch) und WECO-Logo pink in schwarzem Kasten. Rechts unten rundes Effektsymbol „**2-Stufen-Effekt**“ (Ø 4, schwarz, weißer Rand: Boden-Effekt 1 + Höhen-Effekt 2) neben zwei runden Effektfotos (Ø 3,5). Unterkante: schwarze Kästchen „**4** EINZELTEILE“ (weiß groß), „Vielfältige Fontäneneffekte – gekrönt von je einem finalen Höhen-Bukett“, „je ca. **20 Sek.** Brenndauer“, „ca. **35 m** Effekthöhe“.
  - **Linke Seite:** ebenfalls Sichtfenster in Röhrenform (Röhre „Force“ sichtbar), oben weißer **QR-Code** 2,5 × 2,5 mit „watch“, darunter pinkes Fähnchen „2-Stufen Kombi-Effekt“.
  - **Oberseite:** dunkel, entlang der Vorderkante **pinkes Band** H 1 mit Schrift „Single-Shot-Fontänen-Kombination“, darüber verkleinertes Bild der 4 Röhren und Name kopfstehend° (für Ansicht von hinten).
  - **Rückseite / rechte Seite°:** nicht gesehen. Annahme: gleicher Blau-Lila-Grund, Rückseite weißes Warntext-Feld + Barcode.
- **Inhalt im Karton:** 4 Röhren aufrecht, **2 × 2** hinter den Fenstern [Annahme].

### 10.6 NICO „Black Moon Burn“, Effekt-Batterie 66 Schuss (N1)
Neu 2026/27, nur das Handzettel-Bild (Front, linke Seite, Oberseite). Maße aus Seitenverhältnis geschätzt [Annahme].
- **Form:** Quader **33 × 20 × 20** (B × T × H), glänzend kaschiert.
- **Oberseite:** komplett **bedruckte Deckpappe** (keine offenen Röhren sichtbar). Grund schwarz mit Feuerrand; mittig-links eine große schwarze Scheibe („schwarzer Mond“), gefüllt mit **silbernen Ringen** (Ring Ø 2,4, Strichstärke 0,3, Verlauf Silber #D8D8D8 → Grau, Raster 2,8) und darüber der Name „BLACK MOON BURN“ dreizeilig wie vorn. Links oben „**66** Schuss“ gelb #FFE600. Ein gelber Ring mit „20 mm“ und Doppelpfeil. Rechts ein Effektfoto (weiße/rote Fontäne auf Schwarz). Vorn rechts gelbes Dreieck-Symbol „bis **500 g** Explosivmasse“, hinten gelb „nur 1x zünden!“. Rechte Ecke gelbe Flammen + NICO-Logo (schwarz auf Gelb).
- **Front:** Grund **Feuer-Orange/Rot** #E8501A → Dunkelrot, mittig ein **brennender schwarzer Mond** (Kugel, links unten angeschnitten) mit **Feuerring** (Kreis Ø ≈ 15, orange-gelbe Flammen). Name „**BLACK** / **MOON** / **BURN**“ dreizeilig, **Metall-Schrift** (Silber-Gold-Verlauf #E9E2C8 → #9A8A60 mit dunkler Kante), Antiqua-Versalien, je 4 hoch. Links oben „**66**“ silber-kursiv groß mit „Schuss“. Links unten gelbes Dreieck „bis 500 g Explosivmasse“. Rechts unten **gelbe Flammen** #FFD200 und NICO-Logo (schwarz, 4 × 1,5). Rechts oben **Drachen-Logo** (Ø 4, gelber Drache, „Fly with the Dragon!“). **Unten gelbes Band** #FFE600 H 2 mit schwarzer Schrift „Effektdauer ca. 40 Sek. · Effekthöhe ca. 30 m“.
- **Linke Seite:** schwarz; oben dunkelgraues Band mit weißer Schrift „nur 1x zünden!“; drei hochkante **Effektfotos** (rot-goldene Sterne, weiße Fontäne, je 5 × 10) mit dünnen gelben Trennlinien; rundes Symbol „ca. **40** Sek“ (weiß-rot), QR-Code 2,5 × 2,5 mit „Code abscannen – EFFEKTVIDEO ansehen!“, rechts Symbol „ca. **30** Meter“; unten gelber Fließtext-Block (Effektbeschreibung, 3 Zeilen klein) und gelbes Band H 2.
- **Rechte Seite / Rückseite°:** nicht gesehen. Annahme: rechts wie links gespiegelt, Rückseite schwarz-rot mit weißem Warntext-Feld + Barcode.

### 10.7 NICO „Horizon Shaker“, Effekt-Fächer-Batterie 110 Effekte (N2)
Neu 2026/27, nur das Handzettel-Bild (Front, linke Seite, Oberseite). Maße aus Seitenverhältnis [Annahme]. Gleiche Bauart wie 10.6 (NICO-Layout).
- **Form:** langer flacher Quader **42 × 20 × 18** (B × T × H), glänzend kaschiert.
- **Oberseite:** bedruckte Deckpappe, schwarz. Linke Hälfte **silberne Ringe** (Ø 2,4, Raster 2,8, ca. 6 × 4 sichtbar) wie bei 10.6, darüber Name „HORIZON SHAKER“ wie vorn. Links vorn „**110** Effekte“ gelb, gelber Ring „20 mm“, Kasten „Effektdauer ca. 40 Sek. / Effekthöhe ca. 35 m“ (weiß auf Schwarz). Mitte gelbe Symbole „bis 500 g Explosivmasse“ und „Fächer-Effekt“. Rechte Hälfte Effektfoto (grüne/goldene Fächerstrahlen auf Schwarz), hinten gelb „nur 1x zünden!“, rechte Ecke gelbe Flammen + NICO-Logo.
- **Front:** Bild **pink-lila Wolkenhimmel** (#E85AB8 / #7A3FC8, Wolken weiß-rosa), oben mittig eine **weiße Sonnenscheibe** (Ø ≈ 10, halb hinter dem Horizont) mit Lichtstrahlen; bunte Feuerwerks-Funken (gelb, orange, pink, türkis), rechts unten ein **Regenbogen-Band** in Wellen. Name „**HORIZON**“ / „**SHAKER**“ zweizeilig, fette runde Versalien je 5 hoch, Verlauf Türkis #22C4D6 → Pink #E83E8C → Gelb, **dicke weiße Kontur**, 10° ansteigend. Links oben „**110**“ silber-kursiv mit „Effekte“ weiß. Links unten gelbe Dreiecke „bis 500 g Explosivmasse“ und „Fächer-Effekt“. Rechts unten gelbe Flammen + NICO-Logo; rechts oben Drachen-Logo (Ø 4). **Unten gelbes Band** #FFE600 H 2: „Effektdauer: ca. 40 Sek. • Effekthöhe ca. 35 m“ schwarz.
- **Linke Seite:** schwarz, oben graues Band „nur 1x zünden!“, drei hochkante Effektfotos (gold, rot-grün, weiß), Symbol „ca. 40 Sek“, QR-Code „EFFEKTVIDEO ansehen!“, gelbes Augenschutz-Symbol oben rechts, Symbol „35 Meter“ unten rechts, gelber Fließtext-Block, gelbes Band unten.
- **Rechte Seite / Rückseite°:** nicht gesehen. Annahme wie 10.6.

### 10.8 ALBERT FEUERWERK „Argento Ballerino“, Effekt-Batterie 18 Schuss (E1)
Neu 2026/27, nur das Handzettel-Bild (Front, rechte Seite, Oberseite). Maße [Annahme].
- **Form:** fast Würfel **21 × 21 × 22** (B × T × H), **matter** Faltkarton (kein Glanz), Oberseite mit sichtbarer **Deckellasche** (Falz 1,5 cm hinter der Vorderkante, Spalt 1 mm).
- **Grundfarbe überall:** Dunkelblau #1E2A5A, je Fläche ein **pinker Rahmen** #FF2E9A (Linie 0,3, 1 cm vom Rand).
- **Oberseite:** Muster aus kleinen pinken ALBERT-Logos (Kopf mit Sonnenbrille + Schriftzug, 2,5 × 1,5) im Versatz-Raster, 8 × 8.
- **Front:** Bild im Rahmen: Synthwave-Nacht, lila-pinker Himmel, Palmen, Stadt-Skyline (lila/orange), unten oranger Sonnenuntergang. Mittig ein **muskulöser Tänzer im Sprung** (blonde lange Mähne, Schnurrbart, schwarze Sonnenbrille, hellblaues Tanktop, hellgraue Hose, weiße Schuhe, Schweißbänder hellblau), rechter Arm hoch, linker nach unten. Um ihn **Neon-Kometen** in Grün #3CFF6A, Rot #FF3B3B und weiße Wirbel. Name „**BALLERINO**“ gelb #FFF200, kursive Neon-Pinselschrift mit Schwung-Unterstrich, 4 hoch, über die ganze Breite. Links oben **gelbes Logo-Feld** 6 × 7 mit ALBERT-Logo (pink). Rechts oben pinkes Fähnchen „**ACM18-1**“ gelb, darunter gelbes Fähnchen „**NEU**“ pink. Unten links schräges **pinkes Band** „18 SCHUSS – 28 SEK. / 346,6 G NEM – 25/30 MM“ gelb, darunter gelbes Band mit pinker Schrift „Goldkometen, neuartige Farbwirbel und Sonnenwirbel-Aufstiege in wechselnder Fächerung zu Goldeffekten mit Leuchtsternen in Neonfarben“. Rechts unten **gelber Kreis** Ø 5 mit „**MEHR NEON**“ hellblau.
- **Rechte Seite:** Dunkelblau mit pinkem Rahmen. Oben links Text „Effekte:“ + 5 nummerierte Zeilen (hellblau, klein). Mitte rechts kleines Ballerino-Bild + Schriftzug hellblau, Kreis „MEHR NEON“. Links pinkes Pfeil-Symbol „EFFEKT“ (3 Pfeile nach oben), „CE 2806“, Registriernummer, weißes Feld „ACM18-1-260“, Hersteller-/Importeur-Text hellblau. Rechts Rand drei runde Siegel (Ø 2,5).
- **Linke Seite / Rückseite°:** nicht gesehen. Annahme: links wie rechts (Text-Seite), Rückseite Bild-Wiederholung kleiner + Warntext.

### 10.9 ALBERT-Grundlayout (gilt für 10.8, 10.10–10.13)
Alle ALBERT-Batterien 2026/27 haben dieselbe Bauart (am Handzettel bei 5 Artikeln gleich gesehen):
- **Matter Faltkarton**, Oberseite geschlossen mit Deckellasche (Falz 1,5 cm hinter der Vorderkante, Spalt 1 mm). Kanten leicht gerundet (Bevel 0,2).
- Grundfarbe **Dunkelblau #1E2A5A**, auf jeder Fläche ein **pinker Rahmen** #FF2E9A (Linie 0,3, 1 cm vom Rand).
- **Oberseite:** Muster aus pinken ALBERT-Logos (2,5 × 1,5) im Versatz-Raster; vorn mittig der Produktname klein in Hellblau/Pink-Schreibschrift.
- **Front:** Synthwave-Bild im Rahmen. Links oben **gelbes Logo-Feld** (6 × 7, bei langen Kartons 4 × 6) mit pinkem ALBERT-Kopf (Sonnenbrille, Schnurrbart) + Schriftzug „ALBERT Feuerwerk“. Rechts oben pinkes Fähnchen mit gelbem **Artikelcode**. Ein **gelber Kreis „MEHR NEON“** (Ø 5, Schrift hellblau). Unten links ein schräges **pinkes Band** mit gelber Datenzeile (Schuss – Sek. – NEM – Kaliber), daneben/darunter ein **gelbes Band** mit pinker Effektbeschreibung in Versalien.
- **Text-Seite (rechte Seite):** Dunkelblau mit pinkem Rahmen; oben „Effekte:“ + Beschreibung (hellblau, klein); Mitte rechts kleines Motiv-Bild in Pink/Hellblau-Strichgrafik + Name; „CE 2806“, Registriernummer, weißes Feld mit Los-Nr., Hersteller-/Importeur-Text; rechts unten weißer **Barcode** hochkant (1,5 × 4); unten drei runde Siegel (Ø 2,5).
- **Linke Seite / Rückseite°:** nicht gesehen. Annahme: wie die Text-Seite.

### 10.10 ALBERT „Neon Knight“, Verbund-Effekt-Batterie 86 Schuss (E2)
- **Form:** langer Quader **60 × 22 × 22** [Annahme aus Seitenverhältnis ≈ 2,7 : 1], Grundlayout 10.9; Logo-Feld klein (4 × 6), Artikelcode „**ACM86-1**“.
- **Front-Bild:** **Gotische Burgstadt** bei Nacht (dunkle Türme mit Spitzdächern, Fenster orange erleuchtet), Himmel lila-türkis, **Fledermäuse** schwarz, zwei weiße **Blitze**, pink-goldene Feuerwerksbuketts oben. Links im Bild ein leuchtendes **Schwert** (türkis-weiß) im Stein. Rechts ein **Ritter** (rot-orange lange Locken, Schnurrbart, **pinke Herz-Sonnenbrille**, Bronze-Rüstung, lila Umhang), zeigt mit dem Finger nach vorn, hält ein Schwert gesenkt. Unten Flammen orange-gelb, rechts ein Turm mit pink leuchtender Kuppel.
- **Name:** „**NEON**“ gelb #FFF200 Versalien + „**Knight**“ gelb, große gotisch-verschnörkelte Schrift mit langem „t“-Kreuz, pinker Schatten, links der Mitte, 6 hoch.
- **Bänder:** pinkes Band links unten „86 SCHUSS – KAL. 25/30 MM / 1438 G NEM – 83 SEK. – 35/45 METER“; gelbes Band „Goldeffekte kombiniert mit Neonsternen, blauen Sternbuketts mit Neon-Sternkranz sowie imposantes Fächer-Finale mit Feuertöpfen“. „MEHR NEON“-Kreis rechts unten.
- **Rechte Seite (schmal):** Text-Seite nach 10.9 mit Warnsymbolen (Piktogramme weiß) und kleinem Ritter-Motiv.

### 10.11 ALBERT „Pink Pirate“, Effekt-Batterie 12 Schuss (E3)
- **Form:** hochkant **13 × 13 × 18** [Annahme], Grundlayout 10.9, Code „**AC25-12-1**“.
- **Front-Bild:** pink-türkiser Abendhimmel, Palmenblätter links, pinke Feuerwerksbuketts. **Pirat** (Dreispitz pink mit Federn, blonde Locken, Spitzbart, gelbe Sonnenbrille, offener pinker Mantel, schwarzes Totenkopf-Shirt, Gürtel, gelber Säbel in der Linken), rechter Arm streckt zur Kamera. Links schwarze **Totenkopf-Flagge** mit gelbem Rand. Rechts unten kleines **pinkes Segelschiff** auf türkisem Meer, Sandstrand.
- **Name:** „**PINK**“ / „**PIRATE**“ gelb, Abenteuer-Schrift (Serifen, leicht wellig), pinke Kontur, 3 hoch, unten Mitte.
- **Bänder:** pink „12 SCHUSS – 25 MM / 168 G NEM – 26 SEK.“; gelb „Neonsterne in Pink, Aqua und Violett kombiniert mit Gold- und Crackereffekten“. „MEHR NEON“-Kreis rechts Mitte.
- **Rechte Seite:** Text-Seite 10.9: „Effekte: Im Wechsel geschossene Brokatgold- und Weißgold-Effekte …“, „Verpackung mit Unbedenklichkeitsbescheinigung BAM-…“, Pirat + Schiff als pink-hellblaue Grafik, „CE 2806“, Feld „AC25121-26A“, Barcode unten rechts.

### 10.12 ALBERT „Neon City“, Effekt-Batterie 25 Schuss (E4)
- **Form:** Würfel **21 × 21 × 21** [Annahme], Grundlayout 10.9, Code „**AC30-25-2**“.
- **Front-Bild:** Mann **von hinten** (blonde Vokuhila-Mähne, pinkes Tanktop, Jeans, muskulöse Arme), blickt im Dreiviertelprofil nach rechts über eine **Neon-Skyline** (Hochhäuser lila/orange, Straßen gelb-orange leuchtend), Himmel pink-lila mit Feuerwerk (pink, gelb).
- **Name:** „**Neon City**“ gelb #FFF200, dünne **Neonröhren-Schreibschrift** mit pinkem Glow, quer über den Rücken, 5 hoch.
- **Bänder:** pink „25 SCHUSS – 44 SEK. / 500 G NEM – 30 MM“; gelb (rechts unten, schmal) „Neon-Dahlien & -Verwandlungssterne mit Blütensternen & Goldcrackern“. „MEHR NEON“-Kreis rechts Mitte.
- **Rechte Seite:** Text-Seite 10.9 mit Skyline-Grafik.

### 10.13 ALBERT „Al Dorado“, Effekt-Batterie 24 Schuss (E5)
- **Form:** Quader **24 × 21 × 21** [Annahme], Grundlayout 10.9, Code „**AC30-24-1**“.
- **Front-Bild:** gold-orange Dschungel (Palmenblätter gelb), links ein goldenes **Feuerwerks-Bukett** (weiß-gold, aus einer Fackel). Rechts ein **Herrscher** (braune Haut, Schnurrbart, gelbe Sonnenbrille, große **goldene Federkrone**, Goldketten, Armreifen, goldener Hüftrock), Hände in die Hüften. Unten goldener **Tempel** mit Bögen.
- **Name:** „**Al**“ / „**Dorado**“ gelb-grün #E6F02A, kantige Inka-Blockschrift, 5 hoch, links Mitte.
- **Bänder:** pink „24 SCHUSS – 30 MM / 499,2 G NEM – 33 SEK.“; gelb „Goldfeuertöpfe zu langziehenden Goldeffekten, blauen Leuchtsternen & bunten Blütensternen“. „MEHR NEON“-Kreis rechts unten.
- **Rechte Seite:** Text-Seite 10.9 mit Herrscher-Grafik.

### 10.14 WECO-Grundbauart kleine Batterien (gilt für 10.15–10.18 und alle WECO-Batterien ohne eigene Angabe)
Belegt durch ein echtes Foto der Batterie „Discovery“ (Vorder- und Rückseite, Händlerfoto aus einer früheren Saison, Design gleich wie im Handzettel 2026/27) plus Handzettel-Bilder.
- **Aufbau:** Röhrenblock mit **außen herumgewickeltem Druckbogen** (glänzend), an den senkrechten Kanten sieht man leicht die grau-weißen Papierlagen (Kante 0,2 hell #CFCFCF). **Kein Faltkarton.**
- **Oberseite:** **flaches bedrucktes Abdeckpapier** (im Auspack-Video bei mehreren WECO-Batterien von oben gesehen, keine offenen Röhren): vordere 60 % schwarz mit **gedruckten Ringen** an den Röhrenstellen (Ring hellgrau #C8C8C8, Strich 0,25, innen dunkelgrau #3A3A3A), Papier an den Kanten 1 cm nach unten umgeschlagen, leicht gewellt (Bump 0,05) und ein kleiner pinker Kreis mit Kaliber („14 mm“ / „15 mm“); hintere 40 % Effektfoto, darin Gütesiegel, schwarzes Kästchen „Batterie-Feuerwerk bis **200 g** Effektladung“ (weiß, Zahl pink). Vorn an der Kante „**16** SCHUSS“ groß in Weiß mit farbiger Kontur + zwei Kästchen „ca. 20 Sek. Brenndauer / ca. 25 m Effekthöhe“.
- **Unten:** brauner **Klapp-Standfuß** (Pressspan #B8A07A, 1 cm größer als die Grundfläche je Seite, Dicke 0,4) unter dem Block.
- **Front:** oben schräges Fähnchen „**1x ANZÜNDEN**“ (weiß auf Pink oder Orange), Name groß, darunter dunkelgraues Querband H 2,5 #3A3A3A mit weißer Produktart, rechts **Gütesiegel** (Ø 3,5, Silberring, pinke Mitte, Daumen hoch) + WECO-Logo pink. Unten links Feld „**16** SCHUSS“ + Kästchen „ca. 20 Sek. Brenndauer / ca. 35 m Effekthöhe“, rechts **scan&watch**-Sprechblase (grau, Handy-Symbol, QR 2,5 × 2,5).
- **Linke Seite:** oben scan&watch-QR, zwei hochkante Effektfotos in schwarzen Rahmen mit runden Ecken, graues Querband mit Effekt-Text (weiß, 3–4 Zeilen), unten „ca. 20 Sek. / ca. 35 m“.
- **Rückseite (Foto):** dunkelgrauer Grund mit Effektfoto rechts oben; links oben runder **Sticker** Ø 4 schwarz mit pinkem Rand „Batterie mit Sicherheits-Klapp-Standfuß“ (Symbol Kiste + Fuß); Mitte **orangener Aufkleber** #FF5A1F 5 × 6 „**HIER HAUPT-ANZÜNDUNG**“ (schwarz, fett), oben daraus ragt die **grüne Zündschnur** (Ø 0,25, L 2,5) heraus; rechts daneben **blauer Aufkleber** #2E5BCC 3,5 × 7 hochkant „Ersatzanzündung unter dieser Abdeckung“ (weiß). Unten pinke Schwung-Linie, WECO-Logo, „16 Schuss“ weiß.
- **Rechte Seite°:** nicht gesehen. Annahme: Warntext-Block weiß + Barcode.
- **Hinweis:** Auf dem Händlerfoto ist ein zweites Exemplar oben mit schwarzer Folie mit pinken „weco“-Schriftzügen überzogen; im Auspack-Video 2026 sind die Oberseiten bedrucktes Papier ohne Folie → OHNE Folie bauen.

### 10.15 WECO „Big Bang“, Knister-Leuchtstern-Batterie 16 Schuss (W2)
- **Form:** Würfel **10 × 10 × 11** [Annahme], Bauart 10.14.
- **Oberseite:** vorn **hellbeiges** Deckpapier #E8D8B8 (statt grau) mit **schwarzen runden Löchern** Ø 1,6 im Raster 3 × 3 (eines mit pinkem „14 mm“-Kreis); hinten schwarz mit grünem Funkenstrahl.
- **Front:** Grund türkis-petrol #1E7C7A mit Funken-Explosion pink/orange/weiß, Mitte ein **silbernes Atom-Modell** (3 Elektronenbahnen als Metallringe, 4 Chromkugeln). Name „**BIG**“ türkis #2FB5A5 / „**BANG**“ Verlauf Lila → Orange, fette Blockschrift, 3 hoch, leicht schräg. „1x ANZÜNDEN“ auf **orangem** Fähnchen. Graues Band „Knister-Leuchtstern-Batterie“. Unten Feld „16 SCHUSS“ türkis, Kästchen „ca. 20 Sek. / ca. 25 m“, QR-Feld „scan& watch“ orange.
- **Linke Seite:** QR orange „scan& watch“, Effektfotos (goldene Knister-Funken, grüner Strahl), graues Band „Leuchtsterne in Rot & Grün mit Knistereffekt“, unten türkise Kugel-Grafik.

### 10.16 WECO „Discovery“, Feuertopf-Kombinations-Batterie 16 Schuss (W3)
- **Form:** Würfel **10 × 10 × 11** [Annahme], Bauart 10.14 (Rückseite + Standfuß genau wie dort beschrieben, am Foto gesehen).
- **Oberseite:** gedruckte Ringe 3 × 3 wie 10.14 (Ø 2,4), pinker „14 mm“-Kreis; hinten Foto goldener Buketts + Gütesiegel.
- **Front:** **Weltraum-Motiv**: Astronaut im Raumanzug (weiß-grau, Visier spiegelnd) vor Erde-Horizont, blaues Licht; unten goldene Funken. Name „**DISCOVERY**“ weiß, fette schmale Blockschrift mit blauem Schatten, schräg 15°. „1x ANZÜNDEN“ auf **pinkem** Fähnchen. Graues Band „Feuertopf-Kombinations-Batterie“. Unten „16 SCHUSS“ blau-weiß, „ca. 20 Sek. / ca. 35 m“.
- **Linke Seite:** scan&watch oben, rote Effektfotos, graues Band „Knatter-Feuertöpfe kombiniert mit Buketts in Gold, Rot, Grün und Gelb mit Popping Stars.“

### 10.17 WECO „Flashback“, Leuchtkometen-Crackling-Batterie 100 Schuss (W4)
- **Form:** flacher Quader **16 × 15 × 11** [Annahme], Bauart 10.14.
- **Oberseite:** vordere 2/3 schwarz mit **10 × 10 kleinen gedruckten Ringen** (Ø 1,2, Raster 1,4); entlang der Vorderkante mehrfarbige Streifen (pink, rot, grün, hellblau) als Rand. Hinteres Drittel grünes Funkenfoto + Gütesiegel + „bis 200 g“. „**100** SCHUSS“ grün-weiß.
- **Front:** schwarz mit **leuchtenden Linien-Schwüngen** in Rot und Grün (Neon-Bögen), Rauch grün. Name „**FLASHBACK**“: „FLAS“ rot #E2232A, „HBACK“ grün #2BB34A, fette Blockschrift weiß umrandet, schräg 12°. „1x ANZÜNDEN“ auf **rotem** Fähnchen. Graues Band „Leuchtkometen-Crackling-Batterie“. Unten grüne Kästchen „100 SCHUSS“, „ca. 35 Sek. / ca. 25 m“, scan&watch.
- **Linke Seite:** scan&watch, Effektfoto in rot-grünem Ring, Text „Knisternde Feuertöpfe mit **roten** und **grünen** Leuchtkugeln“ (Farbwörter farbig), grüne Kästchen unten.

### 10.18 WECO „Matrix“, Multi-Effekt-Fächer-Batterie 54 Schuss (W5)
- **Form:** Quader **25 × 18 × 14** [Annahme], Bauart 10.14.
- **Oberseite:** vordere 60 % schwarz mit **gemischten gedruckten Ringen**: große (Ø 2,4) und kleine (Ø 1,4) im Wechsel, insgesamt 54; links vorn weißes Symbol „FÄCHER-BATTERIE“, pinker Kreis „15 mm“. Hinten goldenes Funkenfoto + Gütesiegel + „bis 200 g“. „**54** SCHUSS“ hellblau-weiß.
- **Front:** dunkelblau-schwarz mit gelben Lichtstrahlen; links-mittig ein **Cyborg-Kopf** (Profil nach rechts, graue Haut, schwarzes Visier mit 6 orangen LED-Punkten, orange leuchtendes Ohr-Implantat, Hals aus **gelben Kabeln** und schwarzen Ringen, Brust Rüstung grau). Name „**MATRIX**“ hellblau-weiß #CFEFFF, fette Blockschrift mit blauem Schatten, schräg. „1x ANZÜNDEN“ auf **pinkem** Fähnchen. **Gelbes** Band #FFE600 „Multi-Effekt-Fächer-Batterie“ (schwarz). Unten „54 SCHUSS“, „ca. 30 Sek. / ca. 60 m“, scan&watch.
- **Linke Seite:** pinkes Band oben, scan&watch, goldene Effektfotos, Text „Rote & grüne Knister-Kometen, gefolgt von schrillen Pfeifen und brillanten Goldflimmer-Buketts mit Knister-Effekt.“, „ca. 30 Sek.“; unten ragen **rote/gelbe Kabel** des Cyborgs ins Bild.

### 10.19 WECO XXL-Grundbauart (gilt für 10.20–10.22 und alle WECO-XXL-Batterien)
Wie 10.14, aber größer und mit diesen Unterschieden (Handzettel-Bilder):
- **Oberseite:** wie 10.14 **flaches bedrucktes Abdeckpapier** (Video-Nahaufnahmen von Deamon Drums, Rainbow Sky und einer 60-Schuss-Batterie): vordere ca. 60 % schwarz mit gedruckten Ringen (hellgrau, innen dunkelgrau, Raster wie die Röhren darunter), ein Symbol „FÄCHER-BATTERIE“ und ein Kreis mit Kaliber. Die Handzettel-Bilder zeigen offene Röhren, das echte Produkt nicht. Hintere 40 % Deckpappe mit Effektfoto, Gütesiegel (Ø 4) und einem **pinken Kasten** #E6007E „insgesamt ca. **xxx g** Effektladung“ (weiß, 6 × 3) mit pinkem Ausrufezeichen davor. Vorn an der Röhrenkante „**NN** SCHUSS“ (weiß, Kontur in Produktfarbe) + Kästchen „ca. xx Sek. / ca. xx m“.
- **Front:** „1x ANZÜNDEN“-Fähnchen schräg (Farbe je Produkt), großes Motivbild, Name schräg 15°, Produktart in weißer schmaler Schrift auf dunklem Band, Gütesiegel + WECO-Logo rechts, unten „NN SCHUSS“-Feld + Daten-Kästchen + scan&watch-Sprechblase.
- **Linke Seite:** scan&watch oben links, pinkes Band oben quer (H 1,2), zwei Effektfotos in Rahmen mit runden Ecken (je 6 × 8), graues Band mit Effekttext, unten Daten-Kästchen und drittes Effektfoto.
- **Rückseite / rechte Seite / Standfuß:** wie 10.14 [Annahme: gleiche Hauptanzündung-/Ersatzanzündung-Aufkleber, Klapp-Standfuß].

### 10.20 WECO XXL „Essence of Fire“, Multi-Effekt-Fächer-Batterie 52 Schuss (W6)
- **Form:** Quader **30 × 25 × 22** [Annahme], Bauart 10.19. Effektladung-Kasten „bis **416 g**“ (orange statt pink).
- **Oberseite:** gedrucktes Ringfeld (Abdeckpapier wie 10.19) ca. 8 × 6 (Ø 2,8), links vorn weißes Symbol „FÄCHER-BATTERIE“, pinker Kreis „20 mm“; hinten Foto weiß-pinke Chrysantheme.
- **Front:** Grund dunkelgrau-schwarz mit Punktmuster, rechts und unten **orange Flammen** #F57C1F. Links unten eine **bauchige Glasflasche** (Parfüm-Form, bernstein-orange #E08A1E, mit rotbraunem Glasstopfen in Kugelform), darin ein **Phönix** (Feuervogel, dunkelrot-orange), links/rechts der Flasche schwarze Flügel-Federn. Name „**ESSENCE**“ orange-rot #E2541E mit weißer Kontur / „**OF FIRE**“ weiß, fette schmale Blockschrift, schräg. „1x ANZÜNDEN“ auf **pinkem** Fähnchen. Produktart „XXL Multi-Effekt-Fächer-Batterie“ weiß auf orangem Band. Unten „**52** SCHUSS“ weiß mit oranger Kontur, orange Kästchen „ca. 45 Sek. / ca. 45 m“.
- **Linke Seite:** Effektfotos (pink Chrysantheme, grün-weiß), Text „Herrliche Multicolor-Leuchtsternbuketts, abwechselnd in Kombination mit Blinksternen in Rot und Silber, gefolgt von gefächert geschossenen Goldweiden mit Leuchtstern-Buketts in Blau und abschließenden Salven aus Titanium-Gold-Palmen mit Silber-Chrysanthemen!“, unten **oranges Band**.

### 10.21 WECO XXL „Fire & Ice“, Multi-Effekt-Blinker-Batterie 48 Schuss (W7)
- **Form:** Quader **29 × 22 × 18** [Annahme], Bauart 10.19. Pinker Kasten „insgesamt ca. **336 g** Effektladung“.
- **Oberseite:** gedrucktes Ringfeld (Abdeckpapier wie 10.19) 8 × 6 (Ø 2,6), pinker Kreis „20 mm“; hinten Foto goldene Funken.
- **Front:** links **roter Drache** #C8201E (Kopf nach rechts, Hörner beige, offenes Maul, Flammen-Atem orange, Schuppen-Hals bis unten), rechts **eisblauer Drache** #6FB8E8 (Kopf nach links, Eiszapfen-Hörner, Krallen auf Eisscholle), Mitte Grenze Feuer/Eis. Name „**FIRE**“ rot #D7192B mit weißer Kontur, „**&**“ weiß, „**ICE**“ hellblau #8FD3F5 mit weißer Kontur, schräg. „1x ANZÜNDEN“ auf **rotem** Fähnchen. Produktart „XXL Multi-Effekt-Blinker-Batterie“ weiß auf dunkelgrau. Unten „**48** SCHUSS“ weiß mit roter Kontur, blaue Kästchen „ca. 35 Sek. / ca. 40 m“.
- **Linke Seite:** Feuer-Grund orange, Effektfotos (grün, weiß), Text „Silberschweif-Buketts mit Blink-Weiß, Brokat-Kronen und Blinksterne in Grün & Gold. Salve mit Chrysanthemen-Effekt“.

### 10.22 WECO XXL „Daredevil“, Knister-Bukett-Fächer-Batterie 31 Schuss (W8)
- **Form:** Quader **26 × 22 × 18** [Annahme], Bauart 10.19. Pinker Kasten „insgesamt ca. **485 g** Effektladung“.
- **Oberseite:** gedrucktes Ringfeld (Abdeckpapier wie 10.19) 6 × 5 (Ø 3,1), pinker Kreis „25 mm“; hinten Foto grüne Buketts.
- **Front:** **Sepia-/Holz-Töne**: oben ein **Stuntfahrer** (dunkle Lederjacke, Mütze, ernstes Gesicht, Dreiviertelprofil), goldene Funken; unten **Holzplanken** braun #6B4526 → orange #D8892E. Name „**DARE**“ weiß / „**DEVIL**“ orange-rot #E2541E, fette Blockschrift, schräg 15°, schwarze Kontur. „1x ANZÜNDEN“ auf **pinkem** Fähnchen. Graues Band „XXL-Knister-Bukett-Fächer-Batterie“ weiß. Unten „**31** SCHUSS“ weiß mit brauner Kontur, braune Kästchen „ca. 35 Sek. / ca. 40 m“.
- **Linke Seite:** Effektfotos (rot, grün, gold), Text „Leuchtintensive Knister-Kometen mit Blau gefolgt von imposanten Blinkstern-Buketts in Rot und Grün sowie großen Goldflimmerbuketts mit grünen und roten Spitzen; teilweise in Fächerform geschossen.“, orange-braune Kästchen.

### 10.23 WECO „Zauberlichter“, 10 Stück 5-fach sortiert (J1)
- **Form:** langer flacher **Folienbeutel** **9 × 58** (B × H) [Annahme aus Seitenverhältnis 1 : 6,4], Tiefe 1,2. Oben **Kopfkarte** 9 × 5 (Karton, Eurolochung Ø 0,6 mittig oben), Folie klar wie Phantoms-Tüte (Roughness 0,05).
- **Kopfkarte:** Grund Lila-Pink-Verlauf #7A2A8A → #E6007E mit Sternen; rechts ein **Zauberer-Junge** (runde Brille, schwarze Haare, roter Umhang, Zauberstab); Name „**ZAUBER-LICHTER**“ gelb mit roter Kontur; links „**10** STÜCK“ weiß in lila Kreis; Text „Leucht. Flammen in Rot, Grün, Gold, Blau & Violett“; gelber Kasten „Bengal-fackeln“; oben weiß „ca. 70 Sek. Brenndauer“; WECO-Logo oben rechts.
- **Hinterkarte** im Beutel über die ganze Länge: dunkel-lila #2A1240 mit pinkem Lichtschein und kleinen weißen Glitzer-Sternen.
- **Stäbe (10, nebeneinander, Abstand 0,7):** oben dünner farbiger **Draht-Griff** Ø 0,25 (L 36, leicht wellig), dann silberne **Metallhülse** Ø 0,5 L 1, unten **dicker Brennsatz** Ø 0,6 L 19 in gleicher Farbe, matt. Farben von links: **Gelb #F2D200 ×2, Grün #2BB34A ×2, Rot #E2232A ×2, Lila #7A3FC8 ×2, Blau/Violett #4A3AB0 ×2** (Annahme: Paare wie im Bild).

### 10.24 WECO XXL „Rainbow Sky“, Multi-Effekt-Fächer-Batterie 30 Schuss (W9)
- **Form:** Quader **26 × 22 × 18** [Annahme], Bauart 10.19. Pinker Kasten „insgesamt ca. **381 g** Effektladung“.
- **Oberseite:** gedrucktes Ringfeld (Abdeckpapier wie 10.19) 6 × 5 (Ø 3,1), weißes Symbol „FÄCHER-BATTERIE“ (pinker Rahmen), pinker Kreis „25 mm“; hinten Foto bunter Buketts.
- **Front:** **schwarzer Nachthimmel** über einer Stadt-Skyline (unten, bläulich), bunte Feuerwerks-Buketts (pink, blau, gelb). Aus der linken unteren Ecke steigt ein **Regenbogen** (7 Streifen, je 0,5 breit) schräg nach oben bis hinter den Namen. Name „**RAINBOW**“ jeder Buchstabe andere Regenbogenfarbe, „**SKY**“ weiß-lila, beide mit weißer Kontur, fett, schräg. „1x ANZÜNDEN“ auf **blauem** Fähnchen #2347B8. Produktart „XXL-Multi-Effekt-Fächer-Batterie“ weiß auf **türkisem** Band #1FB5A8. Unten „**30** SCHUSS“ weiß mit pinker Kontur, Kästchen „ca. 30 Sek. / ca. 50 m“.
- **Linke Seite:** blaues Band oben, 4 runde Effektfotos (Ø 4, rot, rot, grün, blau) überlappend; graues Band „Großkalibrige Bombetten mit Farbwechsel-Leuchtsternen, gefächerten Goldweiden-Salven mit Blinkrot-Leuchtsternen, Buketts in Orange mit Blinkgrün und finaler Goldpalmen-Salve“; Regenbogen läuft unten weiter.

### 10.25 WECO XXL „The New Beastmaster“, 3-Stufen-Power-Batterie 18 Schuss / 54 Effekte (W10)
- **Form:** fast Würfel **22 × 22 × 23** [Annahme], Bauart 10.19. Pinker Kasten „insgesamt ca. **432 g** Effektladung“.
- **Oberseite:** **3 × 3 große gedruckte Ringe** Ø 3,6 (vordere 55 %, Abdeckpapier), Symbol „FÄCHER-BATTERIE“, pinker Kreis „30 mm“; hinten Foto weißer Strahlen. Vorn „**18** SCHUSS“ + „**54** EFFEKTE“ weiß mit roter Kontur.
- **Front:** dunkle **Maschinenhalle** (Rohre, Kabel, blaugrau), rote Lichtreflexe. Mitte ein **Skelett** (Knochen weiß-bläulich, Schädel mit **orange-gelb glühenden Augen**, rote Glanzlichter), Arme vor der Brust, Hände halten ein Gerät mit roten LEDs. Name: „**THE**“ rot #D7192B links, „**NEW**“ rot rechts oben (kleiner, 1,8 hoch), „**BEASTMASTER**“ weiß groß (3 hoch) mit schwarzer Kontur, schräg 15°. „1x ANZÜNDEN“ auf **pinkem** Fähnchen. **Rotes Band** #C8201E schräg „XXL-3-Stufen-Power-Batterie“ weiß. Unten „**18** SCHUSS“ und „**54** EFFEKTE“ groß weiß mit roter Kontur, rote Kästchen „ca. 30 Sek. / ca. 55 m“.
- **Linke Seite:** Effektfotos (weiß-lila Strahlen, grüne Palmen, gold), graues Band „Popping Star Feuertopf, Palmen-Effekte und Sterne, in 3-Stufen geschossen“, unten rote Daten.

### 10.26 WECO „Stormy Flash“, Wirbel-Batterie 13 Schuss (W11)
- **Form:** Quader **18 × 16 × 17** [Annahme], Bauart 10.19 (kleinere Variante). Pinker Kasten „insgesamt ca. **243 g** Effektladung“.
- **Oberseite:** **7 große gedruckte Ringe** Ø 3,6 im Sechseck-Bündel (Abdeckpapier, an der Vorderkante leicht eingerissen/umgeknickt wie im Video), grau, pinker Kreis „30 mm“; hinten Foto Silberfunken.
- **Front:** grau-weißes **Gewitter** (Wolken hellgrau #C8CCD4, viele dünne weiße Blitze, rechts oben bunte Funken). Rechts unten eine **dunkelblaue Comic-Gewitterwolke** #2A3550 als Wirbel mit bösem **gelbem Auge** und gelben Zickzack-Blitzen #F2D600. Name „**STORMY**“ gelb-olivgrün Verlauf #E8E000 → #8A8A00 mit schwarzer Kontur, „**FLASH**“ weiß, fett, schräg. „1x ANZÜNDEN“ auf **pinkem** Fähnchen. Graues Band „Wirbel-Batterie“ weiß. Unten „**13** SCHUSS“ weiß mit gelber Kontur, gelb-graue Kästchen „ca. 25 Sek. / ca. 40 m“.
- **Linke Seite:** pinkes Band oben, Effektfotos (Silberwirbel), graues Band „Herrliche Silber-Wirbel Kometen gefolgt von Blinksterne-Buketts in Rosa, Orange und Blinkweiß.“, unten „ca. 25 Sek. / ca. 40 m“.

### 10.27 WECO „Game Show“, Verbund-Batterie 148 Effekte (W12)
- **Form:** Umkarton (Faltkarton, glänzend) **48 × 28 × 28** [Annahme, Tiefe unsicher], darin 3 Batterie-Blöcke (Spiel: nicht sichtbar, kein Innenleben nötig).
- **Oberseite:** links pinker Kasten „insgesamt ca. **403 g** Effektladung“, darunter graues Bild der 3 Blöcke (Röhren von oben), Felder „**148** EFFEKTE“ weiß mit pinker Kontur, „ca. **60** Sek. Brenndauer“, „ca. **50** m Effekthöhe“; Name „**GAME**“ (Regenbogen-Buchstaben) / „**SHOW**“ weiß, rechts Gütesiegel, WECO-Logo, Tetris-Steine pink/grün.
- **Front (lange Seite):** dunkel-lila Retro-Gaming-Grund #2A1240 mit **Neon-Gitterboden** (pink-lila Linien, Fluchtpunkt-Perspektive). Oben Mitte eine **lachende Frau** (Pop-Art, pink-lila Haare, pinke Lippen). Mitte rechts **6 farbige Rahmen-Quadrate** (je 6 × 6, Rand 0,8: gelb #FFE600, pink #E6007E, grün #7ACB2A, lila #8A3FC8, blau #3AA0E0, rot #E2232A) mit je einem Effektfoto. Ganz rechts ein **Gamepad** (lila, orange-rote Knöpfe). Links Mitte scan&watch-Sprechblase, darunter **Illustration der 3 Blöcke** (grau mit Kohlefaser-Muster, Röhren-Kreise oben, Block 1 klein, Block 2 hoch, Block 3 hoch). Rechts oben schwarzes Feld „CREATED IN GERMANY“ (Flagge), WECO-Logo weiß. Unterkante: dünne graue Linie.
- **Linke Schmalseite:** pink-lila, oben „CREATED IN GERMANY“, gelbes rundes Feld „Zünd-Logik“; Liste mit gelben Ziffern **1.** „1 × **12** Schuss“, **2.** „1 × **80** Schuss“, **3.** „1 × **16** Schuss“ (je mit 2 runden Effektfotos), daneben Schema der 3 Blöcke mit gelber Zündschnur-Linie 1 → 2 → 3; ganz unten weißer **Barcode** hochkant + „Effekthöhe: ca. 50 m / Brenndauer: ca. 60 Sek.“.
- **Rückseite / rechte Seite°:** nicht gesehen [Annahme: rechts wie links, Rückseite Warntext].

### 10.28 WECO CBP-Verbund-Grundbauart (gilt für 10.29, 10.30)
„CBP – Complete Battery Power“: langer flacher **Umkarton** (Faltkarton, glänzend) mit 3 fertig verleiteten Batterie-Blöcken innen. Maße aus dem Auspack-Video (Karton in beiden Händen, Kopfbreite ≈ 15 cm als Maßstab): **60 × 20 × 15** (L × T × H) [Annahme ±10 %].
- **Front (lange Seite):** Motiv je Produkt; links schwarzes Feld mit **CBP-Logo** (silber, „Complete Battery Power“), scan&watch-Sprechblase, 2 runde Effektfotos Ø 6 mit Silberrand; Mitte **Illustration der 3 Blöcke** (grau mit Kohlefaser-Muster #3A3A3A, oben gedruckte Röhrenkreise hellgrau); rechts 3 runde Effektfotos; Unterkante: Felder „**NN** SCHUSS“, „3 fertig verleitete Feuerwerksbatterien“, „ca. **NN** Sek. Brenndauer“, unten silbernes Band H 1,2 mit „CBP-Complete Battery Power“ kursiv.
- **Oberseite:** Name groß, pinker Kasten „insgesamt ca. **xxx g** Effektladung“, Gütesiegel, WECO-Logo in schwarzem Feld, Feld „CREATED IN GERMANY“ (Flagge), Text „Complete Battery Power“, kleines Bild der 3 Blöcke, „1x ANZÜNDEN“.
- **Rückseite (Video gesehen):** fast über die ganze Länge ein **hellgrau-weißes Etikettenfeld** #E6E6E6 (H 80 % der Höhe): links rote GHS-Raute (Explosionssymbol) Ø 3, Textspalten grau (Warnhinweise), oben rechts 4 kleine farbige Kästchen (Effekt-Icons), unten rechts pinker Kasten + weißes Feld mit Barcode. Links und rechts davon schmale Streifen des Frontmotivs.
- **Linke Schmalseite:** Zünd-Schema „1. → 2. → 3.“ mit Effektfotos und gelbem Kreis-Feld, Barcode hochkant unten.

### 10.29 WECO „Rising Colours“, Verbund-Batterie 93 Schuss (W13)
- **Form:** Umkarton **60 × 20 × 15** (Video bestätigt Länge ≈ 60), Bauart 10.28. Pinker Kasten „insgesamt ca. **993 g** Effektladung“.
- **Motiv:** links **Feuer** (orange-gelbe Flammen #F28C1A, Lava), rechts **Eis** (blaue Eiskristalle #3AA0E0), Mitte dunkler Nachthimmel mit Funken. Name „**RISING**“ (weiß-blau) / „**COLOURS**“ (Buchstaben bunt: blau, lila, gelb, pink), fette schmale Blockschrift, schräg 10°, auf der Oberseite und vorn klein. Unten „**93** SCHUSS“, „3 fertig verleitete Feuerwerksbatterien“, „ca. **110** Sek. Brenndauer“; Fächer-Symbol.

### 10.30 WECO „Magic Dance“, Verbund-Batterie 82 Schuss (W14)
- **Form:** Umkarton **60 × 20 × 15**, Bauart 10.28. Pinker Kasten „insgesamt ca. **418 g**“° (Zahl im Bild schlecht lesbar).
- **Motiv:** dunkellila Nachthimmel #2A1745 mit Sternennebel (pink, orange), **tanzendes Paar** als Silhouette (dunkel, orange Gegenlicht) oben Mitte und links; orange-gelbe Feuerwerkskugeln rechts. Name „**MAGIC**“ pink-rot Verlauf #E6007E → #D7192B / „**DANCE**“ weiß-silber, fette schmale Blockschrift, schräg. Unten „**82** SCHUSS“, „3 fertig verleitete Feuerwerksbatterien“, „ca. **75** Sek.“; Fächer-Symbol.

### 10.31 WECO Premium-Vulkan „Bugano“, 4 Sorten (F6)
- **Form:** **Kegel** Ø unten **9**, Ø oben 3, H **20** [Annahme, Video: etwa Handlänge + ein Drittel], oben **klare Kunststoffkappe** Ø 3,2 H 3,5 (Zylinder mit leicht gerundetem Deckel, durchscheinend #F0F0F0 Alpha 0,5; bei „Silberberg“ **rote** Kappe mit silberner Unterkante). Unter der Kappe sichtbar ein kurzer silberner Hals.
- **Oberfläche:** **holografische Glitzerfolie** (Mosaik-Pailletten-Muster, Metallic 1, Roughness 0,15, Regenbogen-Schimmer über eine Noise-Textur in Hue).
- **Gemeinsame Aufdrucke:** oben rotes Schild „**+ SWISS MADE**“ (weißes Kreuz auf Rot, 3 × 1,2) mit Unterzeile „Schweizer Qualitätsfeuerwerk“; darunter WECO-Logo in schwarzem Kasten; unten Schriftzug „Schweizer **BUGANO** Vulkan“ (blau-silber, „BUGANO“ groß in Ritterschrift) mit rotem Dreieck-Logo (weißes Kreuz); rechts senkrecht kleine Felder „ca. 50 Sek. Brenndauer“, „ca. 6 m Effekthöhe“, „250 g Effektmasse“; links pinke Fähnchen mit Effekttext; links oben dunkle scan&watch-Sprechblase.
- **Sorten (Name senkrecht von unten nach oben, fette Blockschrift):**
  - „**COLOR STARS**“: Folie bunt-silber, „COLOR“ Regenbogen-Buchstaben, „STARS“ weiß; Text „Große Goldfontäne mit Multicolor-Stars.“
  - „**GOLD-SILVER STARS**“: Folie gold-silber, „GOLD-SILVER“ gelb/schwarz, „STARS“ weiß auf schwarzem Band; Text „Mit großer Verwandlungs-Fontäne von Gold auf Silber.“
  - „**SILBERBERG**“: Folie dunkel-irisierend (lila/grün/blau), Name silber-blau, großes goldenes „**50** Sek.“-Feld; rote Kappe.
  - „**Einhorn Pups**“: Folie rosa-silber, Name **waagerecht** pink Schreibschrift „Einhorn“ + schwarz „Pups“; **weißes Comic-Einhorn** (pinke Wangen, Regenbogen-Mähne, Regenbogen-Pups-Wolke hinten), weiße Wolken mit „scan & watch“, „SWISS MADE“ grau-rot ohne WECO-Kasten.

### 10.32 NICO „Jokers Inferno“, Batterie 25 Schuss (N3)
- **Form:** Würfel **15 × 15 × 14** (Video: Würfel etwa so breit wie der Kopf, bestätigt), NICO-Bauart wie 10.6.
- **Oberseite:** schwarzes Abdeckpapier mit **5 × 5 gedruckten Ringen** (vordere Hälfte, Ø 2,4), gelber Ring „20 mm“, gelb „**25** Schuss“, Felder „Effektdauer ca. 35 Sek. / Effekthöhe ca. 40 m“, gelbes Dreieck „bis 250 g Explosivmasse“; hintere Hälfte Joker-Gesicht + Funken, gelbe Flammen + NICO-Logo.
- **Front:** **Joker-Gesicht** frontal formatfüllend (weiß geschminkt, rote Streifen über Augen und Wangen, **gelb-orange glühende Augen**, breites Grinsen mit gelben Zähnen, wilde **grüne Haare** #2BB34A), Hintergrund bunte Flammen/Laserstrahlen (grün, pink, gelb, blau). Links oben „**25**“ silber-kursiv + „Schuss“. Rechts oben Drachen-Logo, darunter runder Stempel „NICO – Created in GERMANY“ (silber, rot). Name „**JOKERS**“ weiß (1,5 hoch) / „**INFERNO**“ **neon-grün** #7CFF4A leuchtend (3 hoch), Mitte unten. Links unten gelbes Dreieck „bis 250 g Explosivmasse“, rechts unten gelbe Flammen + NICO-Logo; unten gelbes Band „Effektdauer ca. 35 Sek. Höhe ca. 40 m“.
- **Linke Seite:** schwarz, graues Band „nur 1x zünden!“, gelbe Trennlinien, Effektfotos, Dreieck „bis 250 g“, QR „EFFEKTVIDEO ansehen!“, Symbole „ca. 35 Sek.“, „ca. 40 Meter“, gelber Fließtext unten.

### 10.33 WECO „Laser“, Brillant-Fontänen-Batterie (F2)
- **Form:** hochkant **11 × 9 × 15** [Annahme, Video: etwa handgroß], Bauart 10.14 (gewickelt, ohne Röhren-Oberseite: Oberseite **dunkel bedruckt** mit Name „LASER“ grün und „Brillant-Fontänen-Batterie“).
- **Front und rechte Seite gleich gestaltet** (über die Kante laufendes Motiv): schwarzer Grund mit **Neon-Laserstrahlen** (rot, pink, grün, gelb) diagonal, Funken. Je ein **dunkelgraues senkrechtes Band** (B 3) mit Name „**LASER**“ **senkrecht** (von unten nach oben), weiß mit grüner Kontur #2BB34A, fett, 6 hoch; daneben senkrecht „Brillant-Fontänen-Batterie“ weiß. Oben je schwarzes Feld mit WECO-Logo pink, Gütesiegel. Unten Felder „ca. **70** Sek. Brenndauer“ (weiß mit grüner Kontur), „ca. **3 m** Effekthöhe“, „**18 mm** Kaliber“ (grün hinterlegt); scan&watch klein.

### 10.34 NICO „Beast Shots“, Bombenrohrsortiment 4 Teile (F7)
Belegt durch Handzettel + Auspack-Video (Beutel in der Hand, Handbreite ≈ 8,5 cm als Maßstab).
- **Verpackung:** klarer Folienbeutel **21 × 40** (B × H) [Annahme ±10 %], oben **Kopfkarte 21 × 13** (Karton, Eurolochung Ø 0,6 oben mittig, im Beutel eingeschweißt).
- **Kopfkarte:** Dschungel-/Flammen-Grund (dunkelgrün #1E4A2A, rote und orange Flammen), Name „**BEAST**“ / „**SHOTS**“ gelb-orange Verlauf #FFD200 → #F28C1A mit dicker schwarzer Kontur, 3 hoch, leicht schräg; links pinkes Feld „**4** Premium-Effekt BOMBENROHRE“; rechts oben kleines Drachen-Logo; unten **gelbes Band** H 1,8 „25 mm Singleshot-Bombetten“ schwarz, rechts NICO-Logo.
- **4 Rohre** nebeneinander, Abstand 0,5: Zylinder **Ø 3,5, L 23**, oben farbige Kappe H 0,6 (Grün #2BB34A, Lila #8A3FC8, Blau #3A6FD8, Rosa #E85AB8), unten **gelbes Band** H 2,5 mit „NICO“ schwarz, darunter **schwarzer Erdspieß-Fuß** (Kegel Ø 2,2 → 0,4, L 8, Kunststoff matt).
- **Rohr-Motive** (rundum, dunkler Grund mit Flammen, Name senkrecht gelb in fetter Schrift über 2 Zeilen):
  - „**HELL HOUND**“: grün-blauer Höllenhund.
  - „**FIRE SNAKE**“: lila-blaue Feuerschlange.
  - „**MAGMA GOLEM**“: blauer Stein-Golem mit Lava-Rissen.
  - „**RED DRACO**“: roter Drache in orangen Flammen.

### 10.35 WECO „Magic Box“, Leuchtfeuerwerkssortiment über 50 Teile (X2)
- **Form:** flacher Faltkarton **38 × 8 × 28** (B × T × H) [Annahme aus Seitenverhältnis; im Video nicht gesehen], glänzend, liegt/steht hochkant.
- **Front:** schwarzer Grund, **Collage** aus schräg gestellten Produktbildern (Schachteln in Grautönen mit farbigen Etiketten): oben links „METEORITE – Mit Blitzstern-Effekt, 12 Stück“ (türkis/rot), Mitte „2 × 10 Stück“ Knallerbsen (pink mit gelben Smileys), „KNALL-ERBSEN – Der Klassiker!“ (grün-pink), links Mitte „SONNEN…“ (orange Sonne), unten „QUATTRO – Pracht-Fontäne“ (blau), „CHRYSANTHEMEN FONTÄNE“ (blau-weiß mit Funken), „RÖMISCHES LICHT“ (pink) unten quer. Darüber **bunte Sterne** (Lila, Blau, Gelb, Pink, Grün, Orange, je 2–5 cm) als Band von links oben nach rechts. Name „**MAGIC BOX**“ weiß-silber, fette Blockschrift mit roter Unterkante, schräg 12°, darunter **pinkes Band** „Zauberhaftes Leuchtsortiment“ weiß und orangefarbener Strich. Rechts oben Gütesiegel + WECO-Logo. Links unten „über **50** EINZELTEILE“ weiß mit oranger Kontur.
- **Linke Schmalseite:** schwarz-pink-orange Verlauf, senkrecht „über **50** EINZELTEILE“ (gelb) und Text „Mit Vulkan-Fontänen, aufsteigenden Sonnenvögeln, leuchtintensiven Römischen Lichtern, lautstarken Silber-Krachern und einer Vielzahl farbiger Jugendfeuerwerk-Pyro-Hits!“.
- **Oberseite:** Name kopfstehend + „Zauberhaftes Leuchtsortiment“ auf grau-pinkem Band.
- **Rückseite°:** nicht gesehen → schlichter Block mit Warntext + Barcode (Fabians Regel).

### 10.36 WECO „Leuchtspektakel“, Leuchtfeuerwerk-Sortiment 9 Teile (X3)
Handzettel zeigt eine offene Schale, im **Auspack-Video** ist es ein **klarer Folienbeutel mit Kopfkarte** (in der Hand gesehen) → so bauen.
- **Form:** Beutel **30 × 32** (B × H), Tiefe ≈ 7 [Annahme ±15 %], oben **Kopfkarte 30 × 9** (Karton, quer, Eurolochung).
- **Kopfkarte:** schwarz mit bunten Funken; links weißer Kreis „**9** TEILIG“ (schwarz), grünes Band „Mit Sound- und Leuchtartikeln“; Name „**LEUCHT-**“ (Verlauf Pink → Orange) / „**SPEKTAKEL**“ (weiß-grün) fett, schräg; rechts Gütesiegel + WECO-Logo; unten grünes Band „Leuchtfeuerwerk-Sortiment“ weiß.
- **Inhalt (lose im Beutel, schräg verrutscht):** Schachtel „**CHICO-CHICO** – Fontäne mit 5-facher Verwandlung“ (20 × 6 × 4, grau-grün, Schrift weiß-grün); Kegel „**Überraschungs-Vulkan**“ (orange-rot, Ø 7, H 12, liegend); Schachtel „**Feuer-Batterie**“ (rot-gelb, 8 × 6 × 9); Rakete-förmige „**Luftikus-Fontäne**“ (schwarz-rot, Ø 3, H 14, rote Kappe); Schachtel „**QUATTRO** – 4-Farb-Pracht-Fontäne“ (blau, 7 × 7 × 12); Schachtel „**CHRYSANTHEMEN FONTÄNE**“ (blau-weiß, 16 × 6 × 4); Schachtel „**Zauber-Hütte**“° (rot-orange, 8 × 8 × 7); Stab „**RÖMISCHES LICHT**“ (pink, Ø 2,5, L 28, quer unten); 1 Teil verdeckt.

### 10.37 WECO „Kracherinferno“, Knallersortiment über 150 Einzelteile (F10)
- **Form:** flacher Faltkarton **26 × 4 × 28** (B × T × H) [Annahme; im Video als dünne Schachtel gesehen], glänzend.
- **Front:** Grund schwarz-rot mit **Flammen** (unten Holzbrett-Optik orange) und weißen Blitzen oben. Name „**KRACHER**“ Verlauf Rot → Gelb mit schwarzer Kontur / „**INFERNO**“ weiß, fett, schräg 10°; graues Querband dahinter; „Ultimatives China-Knall-Sortiment“ weiß. Links oben rote Fähnchen „Inhalt siehe Rückseite“ / „4-fach sortiert“. Rechts oben Gütesiegel + WECO-Logo. Unten **4 Packungsbilder** schräg: „**4x** MINI-KNALLER 30“ (dunkel, rote Böller), „**2x** CHINA-KNALLER 8“ (rot), „**2x** RIESEN-CHINA-BÖLLER D 4“ (grau-weiß, Warnraute), „**2x** SUPER BÖLLER II 4“ (rot-weiß, Warnraute), Zahlen in gelben Fähnchen. Links unten „über **150** EINZELTEILE“ weiß, „EINZELTEILE“ rot.
- **Linke Schmalseite:** schwarz, senkrecht „Ultimatives China-Knall-Sortiment“ weiß. **Oberseite:** Name kopfstehend.
- **Rückseite°:** Inhaltsliste + Warntext + Barcode (Annahme nach „Inhalt siehe Rückseite“).

### 10.38 NICO „Double Crusher“, Bombenrohre 10 Teile (F8)
- **Form:** flacher Karton **36 × 14 × 6** (L × T × H) [Annahme, Video: in einer Hand gehalten, etwa 2,5 Handbreiten lang], liegend.
- **Oberseite:** links ca. 55 % **Sichtfenster** (klare Folie, 18 × 11) mit 10 Rohren quer nebeneinander in 3 Gruppen („**3 x**“ braun-orange, „**4 x**“ blau-silber, „**3 x**“ gold-braun; je Ø 3, L 12, gelbe Bänder mit NICO); rechts schwarze Fläche mit lila-pinken Lichtstreifen, Name „**DOUBLE CRUSHER**“ weiß mit schwarzer Kontur, „Effekthöhe bis 35 m“, 3 kleine Effektfotos, „3-fach sortiert“ gelb, oben Drachen-Logo; unten gelbes Band „10 Single-Shots mit 2-Stufen-Effekt“.
- **Front (lange Seite, H 6):** schwarz mit **pink-lila-blauen Lichtwirbeln**, Name „**DOUBLE CRUSHER**“ weiß kursiv mit schwarzer Kontur, rechts gelbe Flammen + NICO-Logo.
- **Linke Schmalseite:** „**10**“ weiß groß + „Feuerwerkskörper mit lautem Knall …“ klein. **Rückseite°:** Warntext + Barcode.

### 10.39 WECO XXL „Big Surprise“, Multi-Effekt-Batterie 51 Schuss (W16)
- **Form:** Quader **29 × 22 × 18** [Annahme; Video: etwa 2 Kopfbreiten breit], Bauart 10.19. Pinker Kasten „insgesamt ca. **400 g** Effektladung“.
- **Oberseite:** Abdeckpapier mit gedrucktem Ringfeld (ca. 8 × 6, Ø 2,6), Symbol „FÄCHER-BATTERIE“, Kreis „20 mm“; hinten Foto goldener Funken + Gütesiegel.
- **Front:** **Pop-Art-Comic** mit Rasterpunkten (beige #F2E3C8 Grund, Punkte #E0B8A0): links eine große **Faust/Hand** im Comic-Stil (Daumen hoch, Umriss schwarz), rote **Lippen** (offener Mund), oben ein großes **Auge** mit Wimpern (blaue Iris); rechts unten **erschrockene Comic-Frau** (schwarze Haare, rote Lippen, Hände an den Wangen, grüne Augen). Name „**BIG**“ rot #D7192B, „**SURPRISE**“ weiß, fett, schräg, schwarze Kontur. „1x ANZÜNDEN“ auf **pinkem** Fähnchen; **rotes Band** schräg „XXL-Multi-Effekt-Batterie“ weiß; pinke Sprechblase „**BOOM!**“ links unten. Unten „**51** SCHUSS“ weiß mit roter Kontur, rote Kästchen „ca. 35 Sek. / ca. 40 m“, scan&watch.
- **Linke Seite:** Pop-Art (Auge, Lippen), Effektfotos (pink, gold), graues Band „Silber-, Grün- und Gold-Blinker, herrliche Sterne, Silber Wirbel und Silber Kronen“, unten „51“ und Comic-Schrift.

### 10.40 WECO „Viking“, Multicolor-Knister-Batterie 16 Schuss (W17)
- **Form:** Würfel **10 × 10 × 11** [Annahme], Bauart 10.14. Oberseite: 3 × 3 gedruckte Ringe Ø 2,4, pinker Kreis „16 mm“; hinten Foto rote Funken, „bis 200 g“.
- **Front:** **Wikinger** im Profil nach links (Helm mit Hörnern, langer geflochtener Bart) aus **bunten Strähnen/Seilen** (gelb, orange, blau, türkis, lila, wellenförmig, psychedelisch). Name „**VIKING**“ orange-gelb Verlauf mit weißer Kontur, fett, schräg. „1x ANZÜNDEN“ auf **blauem** Fähnchen #2347B8. **Pinkes Band** „Multicolor-Knister-Batterie“ weiß. Unten „**16** SCHUSS“ weiß mit blauer Kontur, blaue Kästchen „ca. 20 Sek. / ca. 30 m“, QR „watch / scan&“ pink.
- **Linke Seite:** grünes Effektfoto, QR pink, graues Band „Leuchtbuketts mit roten, grünen und blauen Sternen sowie Knistereffekt“.

### 10.41 WECO „Heaven's Glow“, Multicolor-Goldpalmen-Batterie 36 Schuss (W18)
- **Form:** Quader **14 × 14 × 13** [Annahme; Video: etwa so breit wie der Kopf], Bauart 10.14. Oberseite: 6 × 6 gedruckte Ringe Ø 1,9, Kreis „18 mm“; hinten Foto Goldpalmen, „bis 200 g“.
- **Front:** **Regenbogen-Wolkenhimmel** (Pastell: pink, gelb, türkis, lila) mit hellem Licht in der Mitte. Name „**HEAVEN'S**“ orange #F28C1A / „**GLOW**“ weiß-türkis, fett, schräg, weiße Kontur. „1x ANZÜNDEN“ auf **pinkem** Fähnchen. Graues Band „Multicolor-Goldpalmen-Batterie“. Unten „**36** SCHUSS“, türkise Kästchen „ca. 40 Sek. / ca. 30 m“, scan&watch.
- **Linke Seite:** scan&watch, Effektfotos, graues Band „Herrliche Goldpalmen mit blauen, gelben, roten und grünen Leuchtsternen mit finalisierender Crackling-Wolke“.

### 10.42 WECO „Little Monster“, Jugendfeuerwerk über 180 Teile (J2)
- **Form:** flacher Faltkarton hochkant **28 × 5 × 38** (B × T × H) [Annahme aus Seitenverhältnis], glänzend.
- **Front:** Collage aus Produktschachteln auf dunklem Grund, umrahmt von einem **gelb-orangen Rand** (1,5). Oben schwarzes Feld „**Helios Premium-Wunderkerzen**“ (Goldschrift, „je ca. 35 Sekunden, 40 St.“), lila Monster (rund, Zähne) rechts oben, pinkes Fähnchen „8-fach sortiert“. Mitte links **grünes Plüsch-Monster** (große Augen, pinke Haare), Name „**LITTLE**“ (Buchstaben bunt: grün, gelb, pink, lila) / „**MONSTER**“ weiß, fett, schräg; pinkes Band „Monstermäßiges-Jugendfeuerwerk-Sortiment“. Rechts Schachtel „**FUNKEN-WIRBEL** Bodenwirbel, 6 Stück“ (blau), unten rechts „**PARTY KNALLER** 4 Stück – Mit bunten Mini-Luftschlangen“ (orange), unten links „über **180** EINZELTEILE“ weiß, „Mit tollen Pyro-Highlights“. Gütesiegel links, WECO-Logos, kleine Bienen-Figuren.
- **Linke Schmalseite:** gelb-orange, senkrecht „Monstermäßiges-Jugendfeuerwerk-Sortiment“ lila; kleine Monster-Figuren. **Oberseite:** „LITTLE MONSTER“ kopfstehend auf gelb-pinkem Grund.
- F1-Kennzeichnung nach Abschnitt 1 (grünes Rund).

### 10.43 WECO Tischfeuerwerk, 5 Motive (J4)
- **Form:** **Zylinder Ø 7, H 19** [Annahme aus Seitenverhältnis 1 : 2,7], oben **schwarzer flacher Deckel** (Ø 7,2, H 0,8, leicht gewölbt), unten **schwarzer Standfuß-Ring** (Ø 8, H 0,8, flach ausgestellt), Körper glänzend bedruckt.
- **Gemeinsam:** oben Name in großer Comic-Blockschrift (rund um die Dose, 3 hoch, dunkle Kontur), darunter farbiges Band mit Untertitel; Mitte Comic-Figuren; unten schwarzer Kasten 4 × 2 mit WECO-Logo pink.
- **Motive:**
  - „**PARTY BOMB**“ (blau-gelb, Grund gelb-orange Strahlen): Comic-Paar (Mann rote Haare, Frau braune Locken) mit Cocktail; Band „Mit fetziger Party-Füllung“.
  - „**FUNNY BOMB**“ (Grund blau mit Konfetti, Name grün): **Clown** mit roter Nase, Stern-Brille, Springfeder-Hals; Band grün „Mit Humor-Füllung“.
  - „**PARTY GAG**“ (Grund hellblaue Strahlen, Name rot): Mann mit Hut und Blumen-Spritzer, Figur mit Scherzbrille; Band „Mit ultimativer Party-Stimmungs-Füllung“.
  - „**PARTY STAR**“ (Grund orange-gelb mit Feuerwerk, Name pink): Paar mit Sektgläsern und Herz; Band „Mit Gute-Laune-Füllung“.
  - „**HAPPY NEW YEAR**“ (Grund dunkelblau mit Luftschlangen, Name orange): drei Partygäste mit Sekt; Band „Mit fetziger Party-Füllung“.

### 10.44 WECO XXL „Final Countdown“, Multi-Effekt-Fächer-Batterie 72 Schuss (W19)
- **Form:** Quader **32 × 22 × 18** [Annahme aus Seitenverhältnis], Bauart 10.19. Pinker Kasten „insgesamt ca. **493 g** Effektladung“.
- **Oberseite:** Abdeckpapier mit gedrucktem Ringfeld 9 × 8 (Ø 2,6), Symbol „FÄCHER-BATTERIE“, Kreis „20 mm“; hinten weißes Funkenfoto + Gütesiegel.
- **Front:** zerstörte **Sci-Fi-Stadt** in Petrol-Türkis #2A7A80 (Ruinen, Rauch), mittig ein **Kampfroboter/Mech** (türkis-grau, rote Augenlinse), rechts unten **Feuer** orange, Funken. Name „**FINAL**“ rot #D7192B mit weißer Kontur / „**COUNTDOWN**“ weiß, fett, schräg 12°. „1x ANZÜNDEN“ auf **pinkem** Fähnchen; **rotes Band** „XXL-Multi-Effekt-Fächer-Batterie“ weiß. Unten „**72** SCHUSS“ weiß mit roter Kontur, rote Kästchen „ca. 60 Sek. / ca. 40 m“, scan&watch.
- **Linke Seite:** scan&watch, Effektfotos (pink, weiß), graues Band „Große Palmen …° rote und blaue …° Sterne“ (im Bild nur teilweise lesbar).

### 10.45 WECO „Gargoyle“, Brokat-Glitzer-Batterie 16 Schuss (W20)
- **Form:** Würfel **12 × 12 × 12** [Annahme], Bauart 10.14. Oberseite **hellbeiges** Abdeckpapier #E8D8B8 (wie Big Bang) mit 3 × 3 gedruckten schwarzen Kreisen Ø 2,2, pinker Kreis „20 mm“; hinten Foto weiß-pinker Funken, „bis 200 g“.
- **Front:** Nachtszene mit großem **Vollmond** (grau-weiß) hinten, davor ein **steinerner Gargoyle** (grau, Fledermausflügel, Hörner, **rot glühende Augen**, Krallen), oben bunte Funken. Name „**GARGOYLE**“ weiß-silber mit dunkler Kontur, fett, auf **rotem** Grund-Band°, schräg. „1x ANZÜNDEN“ auf **türkisem** Fähnchen #1FB5A8; türkises Band „Brokat-Glitzer-Batterie“ weiß. Unten „**16** SCHUSS“, türkise Kästchen „ca. 20 Sek. / ca. 40 m“, scan&watch.
- **Linke Seite:** scan&watch, Effektfotos (grün-rot, weiß-pink), Text „Silber-Glitzer… mit rotem … Brokat …“° (unleserlich).

### 10.46 WECO „Skyfire Collection“, Feuerwerkssortiment 19 Teile (X4)
- **Form:** großer Faltkarton hochkant **44 × 14 × 33** (B × T × H) [Video: in beiden Händen vor dem Oberkörper, ≈ 3 Kopfbreiten breit, ≈ 2 hoch; Tiefe Annahme], glänzend.
- **Front:** dunkle **Collage aus Produktbildern** (Schachteln/Batterien in Reihen, je mit weißem/farbigem Namen: „DICKE …“, „FEUER-…“, „Römische-Lichter-Batterie 60 SCHUSS“, „Multi-Fontäne 30 Sek. / 250 m°“, „FEUER-STURM Knatterbukett-Batterie“, „HIGHRISER 15“, „CALIMBRO“, „POWER Leuchtkugel-Batterie 12 SCHUSS“, „CHICO-CHICO“, „DOMINO“, „LUFTIKUS“, „15 SCHUSS“, „10 SCHUSS“), dazwischen Effektfotos (gold, weiß). Quer darüber **orange-weiße Blitz-/Energie-Linien** (Emission). Name „**SKYFIRE**“ weiß mit pinker Kontur / „**COLLECTION**“ silber-schwarz, fett, schräg 15°. Links oben orange Fähnchen „15-fach sortiert“ und graues Band „Mega-Selection-Pack“ weiß; ganz links oben ein weißer **Barcode**-Streifen (4 × 6). Rechts **pinker Kasten** „Brillante Fontänen-Effekte, knisternde Vulkane, Knatterstern-Batterien, freche ‚Flitze Feuerstein' Mini Vulkane u.v.m.“ weiß; rechts oben Gütesiegel + WECO-Logo.
- **Linke Schmalseite:** grau-orange, senkrecht „Inhaltsartikel“, darunter kleine Produktfotos mit orangen Etiketten (Inhaltsliste).
- **Oberseite:** Name kopfstehend, „Mega-Selection-Pack“, „15-fach sortiert“, großes „**19**“ orange (Teile).

### 10.47 WECO „Party-Fun-Bag“, Tischfeuerwerk-Set 4 Teile (J5)
- **Form:** liegender Faltkarton **24 × 6 × 11** [Annahme], glänzend, oben vorn ein **Sichtfenster** (klare Folie, 14 × 5) mit den 4 Röhrchen-Köpfen.
- **Karton:** lila-pinker Party-Grund mit bunten Luftschlangen und Konfetti-Punkten. Name „**PARTY-**“ grün / „**FUN-BAG**“ weiß, fett, schräg, schwarze Kontur; darunter „Fetziges Tischfeuerwerk-Sortiment“ weiß. Links pinkes Band „Mit lustiger Party-Füllung“, Rund „Jugendfeuerwerk“, großes „**4** TEILIG“ (weiß auf Pink), „4-fach sortiert – Attraktive Tischbomben mit Konfetti- und Überraschungsfüllung!“. Rechts Gütesiegel, WECO-Logo, Kleeblatt + Marienkäfer.
- **4 Röhrchen** (im Fenster, je **Ø 4,5, H 11**): oben **rote** offene Pappkante (innen rot), Körper glänzend, Mitte WECO-Logo in weißem Feld, unten seitlich eine rote Zündschnur-Lasche: „**PROSIT NEUJAHR**“ (blau-weiß, Smiley), „**PARTY STAR**“ (rot, grünes Kleeblatt), „**PROSIT NEUJAHR**“ (grün, Kleeblätter), „**PARTY STAR**“ (pink, gelber Stern); Untertitel „Mit lustiger Party-Füllung“.

### 10.48 WECO Verbund „Daybreak“, CBP-Verbund-Batterie 153 Schuss (W15)
- **Form:** Bauart 10.28, **60 × 20 × 15** (L × T × H) [Annahme, wie Rising Colours]. Pinker Kasten „insgesamt ca. **542 g** Effektladung“.
- **Front:** **Sonnenaufgang** in Pink-Lila #B0308C → Orange #F07A2A hinter dunklen **Bergkämmen** (fast schwarz, Rand lila beleuchtet), dazu schräge pinke Lichtstrahlen und rot-orange Glut am rechten Rand. Links CBP-Logo + scan&watch + 3 runde Effektfotos (gold, rot, weiß); Mitte die 3 Blöcke (Kohlefaser-Grau, oben Röhrenkreise); rechts Symbol „FÄCHER-BATTERIE“ (silberner Becher mit 5 Strahlen) und 3 runde Effektfotos (rot, türkis-weiß, rot). Unten silbernes Band „CBP-Complete Battery Power“.
- **Oberseite:** Name „**DAYBREAK**“ lila #8B3FC7 mit weißem Rand, fett, schräg; links „**153** SCHUSS“ weiß mit lila Kontur (groß), schwarzes Feld „3 fertig verleitete Feuerwerksbatterien“ (weiß-lila), Kasten „ca. **70** Sek. Brenndauer“; hinten Gütesiegel (pink), WECO-Logo, „CREATED IN GERMANY“, Text „COMPLETE BATTERY POWER – Mehrere komplett verbundene Feuerwerks-Batterien ergeben ein professionelles und sicheres Feuerwerk mit nur einer Anzündung“ weiß klein.
- **Linke Schmalseite:** Zünd-Schema nach 10.28 („1. … Schuss“, „2. … Schuss“, gelber Kreis „TOP-SHOW“°), Zündfolgen-Text, WECO-Logo pink.
- **Rückseite:** nach 10.28 (Etikettenfeld).

### 10.49 WECO „Outburst“, Fontänen-Batterie (F3)
- **Form:** Quader hochkant **13 × 13 × 16** [Annahme aus Seitenverhältnis B : H ≈ 1 : 1,25; Kaliber 15 mm], Bauart 10.14 (Abdeckpapier oben, Klapp-Standfuß).
- **Front:** **Lava**: rot-orange glühendes Gestein mit schwarzen Rissen, rechts oben eine **graue Rauch-/Staubwolke** (Explosion), rechts Mitte das Symbol „**MULTI EFFEKT VULKAN**“ (silberner Becher, oben 5 pinke Sterne). Name „**OUTBURST**“ orange-gelb Verlauf mit rotbrauner Kontur, fett, schräg 10°, auf dunklem Querband. Rotes Band „1x ANZÜNDEN“ (oberhalb) und rotes Band „Fontänen-Batterie“ weiß (unterhalb). Unten schwarze Felder „ca. **80** Sek. Brenndauer“ und „ca. **8 m** Effekthöhe / **15 mm** Kaliber“ (weiß, rot unterlegt), scan&watch rechts unten.
- **Oberseite (oberer Bandstreifen, umlaufend):** Name „OUTBURST“, „Fontänen-Batterie“, Felder „ca. 80 Sek.“, „ca. 8 m / 15 mm“, pinker Kasten „insgesamt ca. **240 g** Effektladung“ rechts, Gütesiegel.
- **Linke Seite:** Lava-Grund, scan&watch oben, 2 + 2 runde Effektfotos (gold-weiße Fontänen, bunte Funken) mit Silberrand; graues Band mit Text „Rote & grüne Sterne mit Knatter in Silber, violette & goldene Chrysanthemen-Effekte, blaue Sterne sowie eine Gold-Fontäne mit roten, grünen & blauen Sternen inkl. Silberregen“ weiß.
- **Rückseite°:** schlichter Block mit Warntext + Barcode.

### 10.50 WECO „Jewels of the Sky“, Brillant-Batteriefeuerwerk-Sortiment 8 Teile (X5)
- **Form:** flacher Karton liegend **48 × 38 × 13** (L × T × H) [Annahme aus Seitenverhältnis Oberseite ≈ 1 : 0,8], glänzend. Oberseite ist ein **Foto der 8 Inhalts-Batterien** (flach, als Druck, nicht echt), Seiten schwarz mit Funken in Blau, Grün, Gelb, Orange.
- **Oberseite (8 Etiketten nebeneinander, je eigene Farbe, alle mit grauem Kristall-Symbol, Name in Edelstein-Schrift, WECO-Logo, Feld „1x ANZÜNDEN“ pink):**
  - 2 × „**SAPHIR**“ Fontänen-Batterie (blau-weiße Funken, „ca. **45** Sek.“, „ca. 3 m“, „20 mm“°), je ≈ 18 × 12;
  - 2 × „**AQUAMARIN**“ Leuchtkugelbatterie (lang und schmal, hellblau-petrol, „**100** Schuss“, „ca. 15 Sek.“), je ≈ 30 × 5;
  - „**SMARAGD**“ Feuerwerk-Batterie (grün mit roter Blüte, „**13** Schuss“, „ca. 20 Sek.“, „ca. 20 m“);
  - „**RUBIN**“ Feuertopf-Batterie° (rot, „**15** Schuss“, „ca. 25 Sek.“, „ca. 20 m“);
  - „**ACHAT**“ Feuertopf-Batterie° (orange-braun, „**12** Schuss“, „ca. 20 Sek.“, „ca. 20 m“);
  - „**GRANAT**“ Feuerwerk-Batterie (pink-rot, „**13** Schuss“, „ca. 20 Sek.“, „ca. 20 m“).
  - Summe 100 + 100 + 13 + 15 + 12 + 13 = 253 Schuss passt zum Aufdruck.
- **Front (lange Seite, H 13):** schwarz mit Funken; Name „**JEWELS**“ Regenbogen-Verlauf (grün → gelb → orange) mit dunkler Kontur, „**of the**“ türkis klein, „**Sky**“ blau-weiß, fett; davor ein **Diamant-Symbol** (türkis-grün, Ø 4). Links unten „**253** SCHUSS“ weiß-grün und „**8** TEILIG“ (blau) groß; rechts Gütesiegel pink + WECO-Logo; Band „Brillant-Batteriefeuerwerk-Sortiment“ weiß fett.
- **Linke Schmalseite:** pinkes Fähnchen „JE NUR 1x ANZÜNDEN“ (2 ×, oben und unten), großes „**8** TEILIG“ weiß auf Blau-Grün, graues Feld „Brillante Power-Effekt-Batterien inklusive 2 imposanten Leuchtkugel-Batterien.“, WECO-Logo unten.
- **Rückseite°:** schlichter Block mit Warntext + Barcode.

### 10.51 NICO Verbund „Fantastic Sky“, 3er-Verbund-Effekt-Batterie 87 Effekte (N6)
Handzettel + Shop-Foto (gleiches Design seit 2023) + Auspack-Video (Rück- und Unterseite).
- **Form:** langer Umkarton **52 × 18 × 18** (L × T × H) [Annahme aus Seitenverhältnis L : H ≈ 2,9], glänzend.
- **Front:** **bunter Nebel-Sternenhimmel**: Lila #5A2A8C, Blau #2A5AC8, Pink #D0308C, Orange-Glut unten links, viele weiße Sterne, Funkenregen. Name „**Fantastic**“ in **Neon-Regenbogen-Schreibschrift** (rot → orange → gelb → grün → türkis → blau, mit Leuchtrand), darunter „**SKY**“ weiß-silber 3D-Blockschrift (6 hoch, kursiv). Links gelb „**3er** Batterieverbund“ und „**87 Effekte** – Nur 1 x anzünden!“ (gelb-weiß kursiv). Links unten **Illustration der 3 Blöcke** (schwarz, nummeriert ① ② ③ in gelben Kreisen): ① Zylinder Ø 5 mit 7 Röhren, ② flacher Block mit vielen kleinen Röhren, ③ quadratischer Block mit 3 × 4 Röhren, auf schwarzem Sockel. Rechts runder Stempel „NICO – Created in GERMANY“ (silber), rechts oben Drachen-Logo, rechts unten **gelbe Flammen** + „NICO Feuerwerk“. **Gelbes Band** unten „Effektdauer ca. 55 Sek. · Effekthöhe ca. 30 m“.
- **Oberseite:** links Name klein + „3er Batterieverbund / 87 Effekte“, kleine Blöcke-Grafik, gelber Kreis „20 mm“°; Mitte **2 Reihen gedruckte Röhrenringe** (schwarz, grauer Rand, Ø 2,2) ; hinten 3 Effektfotos (gold, rot-orange), Stempel, rechts gelbe Flammen + NICO. Texte „Effektdauer ca. 55 Sek.“ / „Effekthöhe ca. 30 m“ gelb.
- **Linke Schmalseite:** schwarz, 3 hochkante Effektfotos (Fontäne, Funken), Symbole „ca. **55** Sek.“ und „ca. **30** Meter“, QR „Code abscannen – EFFEKTVIDEO ansehen!“, gelber Fließtext „Verbundfeuerwerk mit 3 Batterien und 87 Effekten: Phase 1 … Phase 2 … Phase 3 …“ (klein), unten gelbes Band.
- **Rückseite und Unterseite (Video):** **schlicht weiß-cremefarben** #F2EEE2 mit kleinem Logo/Warntext-Block, kein Motiv.

### 10.52 NICO „Lucky No. 7“, 7er-Fontänen-Batterie (N8)
Form am **echten Foto bestätigt** (Packung auf Asphalt, Video-Vorschaubild 2025): **Dreiecks-Prisma**.
- **Form:** Grundfläche gleichseitiges Dreieck, Seite **18**, Höhe **18** [Annahme aus Seitenverhältnis Front ≈ 1 : 1], Kanten scharf, glänzend.
- **Jede der 3 Seiten gleich bedruckt:** lila Grund #5A1E8C mit pinken Funken, mittig ein **rot-pinkes Bühnen-Rauten-Schild** mit weißen **Glühbirnen-Punkten** am Rand (Ø 0,6, Emission). Name „**LUCKY**“ weiß-rosa Blockschrift mit Gold-Kontur, groß, leicht gebogen; darunter „**No. 7**“ goldene Schreibschrift. Oben links „**7**er Fontänenbatterie“ weiß auf schwarzem Band. Links unten gelber Stern „**200** SEKUNDEN EFFEKTDAUER!“ (schwarz-weiß). Rechts unten **gelbe Flammen** + „NICO Feuerwerk“. Unten **gelbes Band** H 2 „Effektdauer ca. 200 Sek. · Effekthöhe ca. 4 m“. Eine Seite statt Motiv: schwarz mit Effektfotos, QR „EFFEKTVIDEO ansehen“ und Text „Nur 1x zünden!“.
- **Oberseite (Dreieck):** schwarz, „LUCKY No. 7“ klein, „7er Fontänenbatterie“, „Effekthöhe ca. 4 m / Effektdauer ca. 200 Sek.“ gelb, Drachen-Logo, Funken-Kreise (Röhren-Andeutung).

### 10.53 NICO „Golden Tiger“, Gold-Glamour-Batterie 10 Schuss (N4)
Handzettel + Shop-Foto + Video-Vorschaubild (in der Hand vor dem Gesicht, gleiches Design seit 2024).
- **Form:** Würfel **18 × 18 × 19** [Video: etwas breiter als ein Kopf; Annahme ±10 %], glänzend.
- **Front:** **Tigerkopf** frontal (orange-weiß-schwarz gestreift, gelbe Augen, weit offenes Maul mit langen Reißzähnen, rote Zunge), Hintergrund schwarz mit **goldenem Barock-Rahmen** links. Name „**GOLDEN**“ / „**TIGER**“ in **Gold-Metallic** (Verlauf #F5D66B → #A07818, dunkle Kontur), kursiv, quer über die Schnauze. Links oben „**10** Schuss“ silber-kursiv. Links unten runder Stempel „NICO – Created in GERMANY“. Rechts oben Drachen-Logo, rechts unten gelbe Flammen + NICO. **Gelbes Band** unten „Dauer: ca. 30 Sek. Höhe ca. 50 m“.
- **Oberseite:** schwarz; links „**10** Schuss“ gelb, gelber Ring „30 mm“; **2 Reihen gedruckte Röhrenringe** (je 5, Ø 3,4, schwarz mit grauem Rand); Stempel; hinten Tigerkopf + Name klein; gelbes Feld „nur 1x zünden!“; gelbe Warnraute „bis 200 g Explosivmasse“; Text „Effektdauer ca. 30 Sek. / Effekthöhe ca. 50 m“.
- **Linke Seite:** schwarz mit goldenem Barock-Rahmen, oben graues Band „nur 1x zünden!“, großes Effektfoto (goldene Kronen-Funken), Symbole „ca. **30** Sek.“ und „ca. **50** Meter“, QR „Code abscannen – EFFEKTVIDEO ansehen!“, gelber Fließtext „10 Schuss, nacheinander aufsteigend mit anschließender, lautstark aufzischender Zerlegung zu goldenen ‚Flower-Crown-Effekten' mit roten, blauen und grünen Sternen.“
- **Rückseite°:** schlicht (wie Fantastic Sky im Video: weiß-creme mit Warntext + Barcode) [Annahme].

### 10.54 WECO XXL „Skyfall“, XXL-Glitter-Effekt-Batterie 20 Schuss (W21)
Neu 2026/27, nur Handzettel-Bild. Im Handzettel steht dahinter ein **nackter grauer Röhrenblock** (Papierlagen, pinker Aufkleber) als Illustration des Inneren → im Spiel **nicht** bauen.
- **Form:** Quader hochkant **21 × 21 × 24** [Annahme aus Seitenverhältnis B : H ≈ 1 : 1,2; 30-mm-Röhren 5 × 4], Bauart 10.19. Pinker Kasten „insgesamt ca. **472 g** Effektladung“.
- **Oberseite:** Abdeckpapier mit gedrucktem Ringfeld 5 × 4 (Ø 3,8), pinker Kreis „30 mm“; hinten Foto weiß-goldener Funken + Gütesiegel; vorn „**20** SCHUSS“ + „ca. 40 Sek. / ca. 60 m“.
- **Front:** **Gold-Glitzer-Welt**: Grund Braun #6B4A1E → Gold #E0B040 mit Glitzerpunkten und goldenen Lichtstrahlen, mittig ein großer **goldener Ring** (Kreisbogen, Ø ≈ 16, Strich 0,6, Metallic) mit einem **Fenster in einen roten Feuerwerkshimmel** (Kreisfläche dunkelrot-orange mit Funken), unten rechts und links **goldene Berggipfel** (wie aus Goldfolie). Name „**SKYFALL**“ weiß mit pinker Kontur, fett, schräg 10°, auf dunkelgrauem Band; darunter **rotes Band** „XXL-Glitter-Effekt-Batterie“ weiß. „1x ANZÜNDEN“ auf **pinkem** Fähnchen. Rechts Gütesiegel + WECO-Logo. Unten „**20** SCHUSS“ weiß mit pinker Kontur, dunkelrote Kästchen „ca. 40 Sek. Brenndauer / ca. 60 m Effekthöhe“, scan&watch rechts unten.
- **Linke Seite:** Gold-Glitzer, scan&watch oben, 3 Effektfotos (weiß-pink, rot-grün), graues Band „Brokat-Kometen mit Blinksternen und goldenen Horse-Tail-Effekten“, unten goldener Berg + Kästchen „ca. 40 Sek. / ca. 60 m“.

### 10.55 WECO „Trinity of Fire“, Multi-Effekt-Fächer-Batterie 24 Schuss (W22)
- **Form:** Quader **19 × 17 × 14** [Annahme], Bauart 10.14 (mit pinkem Kasten „insgesamt ca. **204 g**° Effektladung“, Zahl klein gedruckt).
- **Oberseite:** Abdeckpapier mit gedrucktem Ringfeld 6 × 4 (Ø 2,6), Symbol „FÄCHER-BATTERIE“ (silberner Becher, 5 pinke Strahlen) links, pinker Kreis „20 mm“; hinten Foto pink-weißer Funken + Gütesiegel; vorn „**24** SCHUSS“ + „ca. 20 Sek. / ca. 45 m“.
- **Front:** **Feuer**: Grund Rot-Orange #D93A1A mit Flammen, oben dunkel; rechts ein großer rot glühender **Dreifaltigkeits-Knoten** (Triquetra: 3 verschlungene Bögen, Ø ≈ 9, mit Kreis darum, Glüh-Rand orange) auf Flammen. Name „**TRINITY**“ rot #E0201A mit weißer Kontur / „**OF FIRE**“ weiß, fett, schräg. „1x ANZÜNDEN“ auf **pinkem** Fähnchen; **rotes Band** „Multi-Effekt-Fächer-Batterie“ weiß. Rechts Gütesiegel + WECO-Logo. Unten „**24** SCHUSS“ weiß mit roter Kontur, Kästchen „ca. 20 Sek. / ca. 45 m“, scan&watch.
- **Linke Seite:** Feuer-Grund, scan&watch oben, 3 Effektfotos, graues Band „Rote Blinkstern-Buketts, Wirbel Aufstieg, Gold-Glitter-Effekte und Crackling“.

### 10.56 NICO „Cosmic Treasure“, Effekt-Batterie 36 Schuss (N5)
- **Form:** Quader **25 × 19 × 16** [Annahme], Layout N (wie 10.6).
- **Front:** **Weltraum** in Lila-Blau #3A2A8C mit Nebeln (pink, blau), Sternen und **Planeten** (rot-orange mit Ring oben rechts, blau-weiß rechts), unten eine **offene Holz-Schatztruhe** mit Goldbeschlägen, aus der Licht kommt. Name „**COSMIC**“ hellblau-weiß Verlauf (#8FD8FF → weiß) mit dunkler Kontur / „**TREASURE**“ weiß-pink Verlauf (#FFFFFF → #F07AB0), fett, Blockschrift; darunter „Palmen-Effekte &“ weiß + schwarzes Band mit gelber Schrift „umherschwirrende Sternwolken“. Links oben „**36** Schuss“ silber-kursiv. Rote Blitzlinien am linken Rand. Rechts oben Drachen-Logo, rechts unten gelbe Flammen + NICO. Gelbes Band unten „Dauer: ca. 40 Sek. Höhe ca. 40 m“.
- **Oberseite:** schwarz; links „**36** Schuss“ gelb, gelber Ring „20 mm“, gedruckte Röhrenringe (6 × 6, Ø 2,6, nur vordere Hälfte sichtbar, Rest vom Aufdruck überdeckt); Mitte Name + „Palmen-Effekte & umherschwirrende Sternwolken“; „Effektdauer ca. 40 Sek. / Effekthöhe ca. 40 m“ gelb; gelbe Warnraute „bis 500 g Explosivmasse“; hinten Feuerwerksfoto (pink-lila), „nur 1x zünden!“ gelb; rechts gelbe Flammen + NICO.
- **Linke Seite:** schwarz, oben graues Band „nur 1x zünden!“, 4 Effektfotos (rot-weiß, pink-lila), QR „Code abscannen – EFFEKTVIDEO ansehen!“, Symbole „ca. **40** Sek.“ / „ca. **40** Meter“, gelber Fließtext „36 Schuss, nacheinander golden aufsteigende Leuchteffekte … Verwandlung zu goldenen Palmen-Effekten und rote, grüne … Sterne …“° (klein), gelbes Band unten.

### 10.57 WECO XXL „Standing Ovation“, XXL-Brokat-Effekt-Batterie 60 Schuss (W23)
- **Form:** breiter Quader **31 × 21 × 16** [Annahme], Bauart 10.19. Pinker Kasten „insgesamt ca. **487 g** Effektladung“ (Tabelle hatte 497, Bild zeigt **487**).
- **Oberseite:** Abdeckpapier mit gedrucktem Ringfeld 10 × 6 (Ø 2,6), pinker Kreis „20 mm“; hinten Foto goldener Funken + Gütesiegel; vorn „**60** SCHUSS“ + „ca. 60 Sek. / ca. 55 m“.
- **Front:** **Konzert**: unten schwarze **Publikums-Silhouetten** mit erhobenen Armen und Händen, Hintergrund pink-lila **Bühnenlicht** (#C0308C, Scheinwerfer, Lichtkegel, Stufen einer Bühne rechts), oben ein dunkler **Drache/Phönix** mit weit ausgebreiteten **goldenen Funken-Flügeln** (gold-orange Federn aus Funken). Name „**STANDING**“ pink-rot #E0305A mit weißer Kontur / „**OVATION**“ weiß, fett, schräg. „1x ANZÜNDEN“ auf **pinkem** Fähnchen mit pinkem Band links; **oranges** Band „XXL-Brokat-Effekt-Batterie“ weiß. Rechts Gütesiegel + WECO-Logo, rechts unten scan&watch. Unten „**60** SCHUSS“ + Kästchen „ca. 60 Sek. / ca. 55 m“.
- **Linke Seite:** pink-lila, scan&watch oben, 3 runde Effektfotos (gold, weiß), graues Band „Wuchtige Brokat-Buketts mit bunten Sternen, Falling Leaves und Gold-Glitter“, unten Publikums-Silhouetten.

### 10.58 WECO „Gold Dust“, Gold-Bukett-Batterie 16 Schuss (W24)
- **Form:** Quader hochkant **12 × 12 × 14** [Annahme aus Seitenverhältnis], Bauart 10.14. Kasten „Batterie-Feuerwerk bis **200 g** Effektladung“ hinten oben.
- **Oberseite:** Abdeckpapier mit gedrucktem Ringfeld 4 × 4 (Ø 2,2), pinker Kreis „18 mm“; hinten Foto goldener Funken + Gütesiegel; vorn „**16** SCHUSS“ + „ca. 20 Sek. / ca. 40 m“.
- **Front:** Grund Braun-Gold #8A5A1E → Orange-Gold #E09A30 mit **Goldstaub** (Glitzerpunkte) und weißen Feuerwerks-Sternen oben; links eine große **goldene Pharaonen-Maske im Profil** nach rechts (gestreiftes Kopftuch Gold/Dunkelblau, Kobra an der Stirn, geschlossene Augen, Metallic 0,9). Name „**GOLD**“ gold Metallic mit weißer Kontur / „**DUST**“ weiß, fett, schräg; darunter dunkles Band „Gold-Bukett Batterie“ weiß. „1x ANZÜNDEN“ auf **pinkem** Fähnchen (unten mittig). Rechts Gütesiegel + WECO-Logo. Unten „**16** SCHUSS“ weiß mit goldener Kontur, Kästchen „ca. 20 Sek. / ca. 40 m“, scan&watch.
- **Linke Seite:** braun-gold, scan&watch oben, 2 Effektfotos (goldene Buketts), graues Band „Große Gold-Glitter-Buketts mit Gold-Schweif Aufstieg“.

### 10.59 NICO Verbund „Gemini Strike“, 2er-Verbund-Batterie 156 Schuss (N7)
- **Form:** sehr langer Umkarton **66 × 18 × 19** (L × T × H) [Annahme aus Seitenverhältnis Front ≈ 3,5 : 1], Layout N, glänzend. Oberseite **bedruckt** (nicht offen, wie Fantastic Sky).
- **Front:** Grund Feuer + blaue Blitze (links Orange-Rot, rechts Eisblau-Türkis). Links ein **brüllender Tiger** (orange-schwarz, Augen **orange-rot glühend**), rechts ein **weißer Tiger** (weiß-grau gestreift, Augen **eisblau leuchtend**), zwischen den beiden helle **Blitze** und Funken. Name „**GEMINI**“ / „**STRIKE**“ in **Feuer-Schrift** (Gelb #FFD200 → Orange #F06010, Flammenkanten), fett, kursiv. Links oben „**156 Schuss**“ gelb-kursiv mit „Nur 1 x anzünden!“ weiß; darunter „**2er** Batterieverbund“ (gelb + weiß). Links unten gelbe Warnraute „**620 g** Explosivmasse“ und Grafik der **2 Blöcke** (silbergraue Röhrenfelder auf schwarzem Sockel). Rechts oben Drachen-Logo, rechts unten gelbe Flammen + NICO. **Gelbes Band** „Effektdauer ca. 65 Sek. · Effekthöhe ca. 35 m“.
- **Oberseite:** links Name klein (Feuer-Schrift), „2er Batterieverbund“, „156 Schuss – Nur 1 x anzünden!“, Grafik der 2 Blöcke, gedruckte Röhrenringe (2 Felder, Ø 2,6), gelber Kreis „20 mm“; Mitte Tigerkopf (orange) klein; rechts Felder mit Effektfotos, „EFFEKTVIDEO“-QR, gelbe Rauten „Fächer-Effekt“ und „Explosivmasse 620 g“, „Effektdauer ca. 65 Sek. / Effekthöhe ca. 35 m“, gelbe Flammen + NICO.
- **Linke Schmalseite:** schwarz, Effektfotos, QR „EFFEKTVIDEO ansehen“, kleiner Tigerkopf oben, gelber Text, gelbes Band. **Rückseite:** schlicht weiß-creme mit Warntext + Barcode [Annahme nach Fantastic Sky im Video].

### 10.60 WECO „Funkenritter“, Jugendfeuerwerk-Sortiment 395 Teile (J3)
- **Form:** flacher Faltkarton **42 × 8 × 34** (B × T × H) [Annahme aus Seitenverhältnis], glänzend; steht hochkant im Aufsteller, große Fläche = Front.
- **Front:** **Collage** aus Inhalts-Schachteln (schräg, sich überlappend) auf dunklem Grund mit **orange-gelben Blitzen**. Links ein **Chibi-Feuerritter** (großer runder Kopf, weißes Gesicht/Helm, Haare als **Flammen** orange-gelb, **rote Augen**, schwarze Rüstung, roter Umhang, Feuerball in der rechten Hand). Name „**FUNKEN**“ (Verlauf Blau → Pink, mit Funken-Textur) / „**RITTER**“ weiß mit blauer Kontur, fett, schräg; darunter schwarzes Band „FEURIGES-Jugendfeuerwerk-Sortiment“ weiß. Links oben blaues Fähnchen „14-fach sortiert“ und Rund „Jugendfeuerwerk“; rechts oben Gütesiegel + WECO-Logo. Links unten „**395**“ rot mit weißer Kontur (groß) + „EINZELTEILE“ und Sprechblase „Mit coolen Pyro-Highlights“ (blau, Pyro in Pink).
- **Schachteln in der Collage:** „**40** Stück **WUNDERKERZEN**“ (schwarz-lila, Funken), „**FLITZE** Feuerstein“ (Steinzeitmann, orange), „KNATTER-KEGEL“, „**CARAT**“ (türkis, Diamant), „**HEXE** Mini-Blitze 8 Stück“ (lila, Hexe auf Besen), „**KNIRPSE 50** Knallerbsen“ (grün-blau), „**STERNENTANZ** Blinkende Blitze“ (pink, Einhorn), 2 × „**POWER FLASH** 8 Stück Mini-Blitze“ (gelb-grün, gelber Blitz mit Gesicht), „**BOY** mit Knatter-Effekt 6 Stück“, „…TEUFEL“ (rot, Teufelchen), „…KREISEL“.
- **Linke Schmalseite:** Verlauf Pink-Orange, senkrecht „FEURIGES-Jugendfeuerwerk-Sortiment“ weiß. **Oberseite:** „FUNKENRITTER“ kopfstehend, Schachtel-Ausschnitte.
- F1-Kennzeichnung nach Abschnitt 1 (grünes Rund).

### 10.61 NICO „Snap & Sparkle“, Feuerwerkssortiment über 90 Effekte (X1)
**Packung (Auspack-Video, Fabian 13.12.2026):** lange **klare Folientüte** mit **Kopfkarte**, alles sichtbar durch die Folie. Tüte ≈ **20 breit** an der Karte, zum Ende auf ≈ 12 verjüngt, Länge ≈ **75**, Dicke ≈ 6 [Annahme ±15 %, Maßstab Hand ≈ 8,5]. **Kopfkarte 20 × 7**: blauer Grund mit Funken, Name „**Snap &**“ / „**Sparkle**“ gelb-orange mit roter Kontur, fett, verspielt; rechts gelbe Flammen + NICO-Logo, oben schmales gelbes Band. Rückseite der Karte: weißes Etikett mit Warntext + Barcode. **Anordnung in der Tüte (von oben):** Raketen und Gold-Glitter-Röhren Köpfe oben nebeneinander, dazwischen und darunter die Schachteln übereinander gestapelt (Knall Schote, Blitz Cracker, NICO Biene, Silber-Knallteufel), ganz unten die rote **Knall Schote**-Schachtel, Stäbe laufen hinter den Schachteln nach unten. Inhalt laut Handzettel-Titelseite:
- **2 Raketen „BLAZE – RED STAR ROCKET“:** schwarzer Kegelkopf Ø 4, H 5; Kopf Ø 4, L 9, Etikett orange-rot mit Flammenmonster, Name „BLAZE“ gelb-orange senkrecht; Motor schwarz Ø 2,6, L 12 mit weißem Kleingedruckt; oranger Düsen-Kegel; Stab L 60.
- **1 Rakete „SPARK – BLUE STAR ROCKET“:** wie Blaze, Etikett hellblau-weiß mit Blitzfigur, Name „SPARK“ blau.
- **2 „GOLD GLITTER“-Röhren:** goldene Glitzer-Röhre Ø 3,5, L 14, Schrift „GOLD GLITTER“ silber senkrecht, unten orange Düse, Stab L 60.
- **„KNALL SCHOTE“:** Schachtel 8 × 3 × 15 hochkant, rot, oben 6 rote Peitschen mit grünen Zündschnüren sichtbar, **Chili mit Sombrero und Pistole**, Text „6 Crackling-Peitschen mit lauten Knattereffekten“.
- **Bombenrohr:** Röhre Ø 2,5, L 18, beige mit Text, unten rote Kappe + **pinker Kegel**, oben „NICO“-Etikett gelb.
- **Flügelkreisel:** schwarz-rote Röhre (Ø 1,5, L 8) auf einem Flügel 12 × 4 mit **Flammenmuster** (gelb-orange-rot auf Schwarz), NICO-Logo.
- **„NICO BIENE“:** Schachtel 10 × 3 × 7, grün mit pinkem Comic-Stern, Biene, „WROOOM!“, „5x NICO Biene“.
- **„SILBER KNALLTEUFEL“:** Schachtel 10 × 3 × 7, silbergrau mit gelben Sternen, rotes Teufelchen, „50 lustige Trickknaller“.
- **„BLITZ CRACKER“:** Schachtel 10 × 3 × 7, rot, **Wikinger mit Axt**, „CRACK! CRACK!“, „10 Stück Blitzcracker“.

