# AUFTRAG AN DICH (Terminal-Agent)

Fülle im Blender-Discounter „SPARFIX“ die **Aktionsware Non-Food** mit Produkten:
1. Gibt es `build_sparfix.py` / `sparfix.blend` schon, erweitere das Skript um eine Funktion `build_promo_products()` und rufe sie nach dem Bau der Einrichtung (Aktionsblöcke, Wühltische, Kopfregale) auf. Gibt es sie nicht, schreibe `build_promo_products.py`, das nur die Möbel aus Abschnitt 2 plus alle Produkte in eine leere Szene baut.
2. Ausführen mit `blender --background --python <skript>.py`, `.blend` speichern, zwei Kontrollaufnahmen rendern: `renders/aktion_block.png` (Kamera (25.25, 0.9, 1.7), Blick nach +Y über beide Aktionsblöcke bis zu den vorderen Kopfregalen) und `renders/aktion_wuehltisch.png` (Kamera (36.5, 22.0, 1.7), Blick nach +X auf die Wühltische W2 und W3).
3. Prüfe die Abnahme in Abschnitt 7.

**Regeln:**
- Alle Produkte sind **erfundene Nachmache-Marken**. Keine echten Logos, keine echten Markennamen, keine Fotos. Man soll am Aussehen (Form, Größe, Farben, Aufbau der Packung) erkennen, welche Art Produkt gemeint ist, aber Name und Design sind geändert.
- Marken im Spiel (Eigenmarken von SPARFIX): **SILVERKRAFT** (Elektro-Kleingeräte), **LIVANO home** (Wohnen, Licht, Besteck), **ERNESTINO** (Küche, Gläser), **ESMIRA** (Kleidung), **PLAYVIA** (Spielzeug), **PARKWEG** (Werkzeug), **CRIVOX** (Sport, Outdoor). Fremdmarke: **TEVAL** (Raclette-Gerät).
- 1 Einheit = 1 m. Maße unten in **cm**, im Skript durch 100 teilen.
- Jedes Produkt einmal als Vorlage bauen (Collection `PRODUCT_TEMPLATES`, ausgeblendet), im Laden nur **Linked Duplicates**. Collection für alles Sichtbare: `PROMO_NONFOOD`.
- **Flüssige Ansicht:** Modifier (Fase, Subdivision, Displace) nur auf der Vorlage und dort anwenden (Apply); Duplikate tragen keine Modifier. Lange gleiche Reihen (Dosen, Flaschen, Kartons, Palettenlagen) per Geometry Nodes „Instance on Points“. Eine Ware unter 300 Dreiecke, Rundkörper 12 Segmente, Etiketten einer Abteilung in einem gemeinsamen Texture-Atlas.
- Etiketten: pro Produkt ein Bild (512 × 512 px) im Skript über `bpy.data.images.new` erzeugen und mit Pixeln füllen: Farbflächen, Bänder und ein „Produktbild“ aus einfachen Formen (das Gerät als vereinfachte Silhouette, z. B. Raclette = Rechteck mit 8 kleinen Trapezen davor). Schrift direkt ins Etikett-Bild malen (keine Text-Objekte auf Waren, sonst ruckelt die Ansicht). Kein Text kleiner als 1 cm, sonst weglassen.
- Low-Poly: Kartons als Box mit 2 mm Fase, Textilien als flache Box mit Subdivision 1 und Displace (Stärke 5 mm), Gläser 12 Segmente.

**Hinweis:** Fast alle Maße und alle Farbwerte sind **Schätzungen** [Annahme]. Produktfotos konnte ich für diese Abteilung nicht ansehen. Belegt sind nur: welche Artikelarten der Discounter rund um Silvester als Aktion hatte, die Stückzahlen der Sets und die Gerätemaße des 8-Personen-Raclettes (ca. 52 × 40 × 11 cm). Das Packungsdesign der Eigenmarken (weißer Karton mit Produktbild und farbigem Markenband) ist eine Annahme. Die Belegung ist eine Annahme.

---

## 1. Lage im Laden

- **Aktionsblock 1 „Silvester-Party“** `FX_Promo_Block` im Aktionsfeld (x 22,5–28,0, zwischen Feuerwerk und Kassen) bei (25,25, 7,3): 4 Europaletten 2,40 × 1,60, Ware bis 1,40 hoch. Hängeschild „WOCHEN-HIT“.
- **Aktionsblock 2 „Küche & Haushalt“** `FX_Promo_Block` bei (25,25, 4,3).
- **Kopfregale vorn** `FX_Endcap` (1,0 × 0,6 × 1,6, y 12,0–12,6, Front bei y = 12,0, zeigt nach −Y) an allen 8 Gondelreihen, x = 9,7 / 13,3 / 16,9 / 20,5 / 24,1 / 27,7 / 31,3 / 34,9. Böden auf z = 0,12 / 0,50 / 0,88 / 1,26 *(Annahme)*. Hier stehen Silvester-Artikel.
- **Kopfregale hinten** `FX_Endcap` (y 26,35–26,95, Front bei y = 26,95, zeigt nach +Y): Wochen-Aktion Spielzeug und Kleidung.
- **Wühltische** `FX_Promo_Table` (2,00 × 1,00 × 0,80, Rand 15 cm): **W1** im Aktionsfeld bei (25,25, 1,6), lange Seite in x; **W2** bei (39,3, 20,5) und **W3** bei (39,3, 23,5) an der Rückseite der Tiefkühl-Reihe West, lange Seite in y. Der Gang vor der Kühlwand bleibt frei.

## 2. Möbel (nur bauen, falls noch nicht vorhanden)

**Aktionsblock `FX_Promo_Block`**: 4 Europaletten (120 × 80 × 14,4, Holz #C8A46E) im Quadrat. Darauf Umkartons der Produkte als Stapel, oberste Lage offen (Deckel fehlt, Produkte sichtbar). An jeder Seite ein Pappkragen 0,30 hoch in Rot #D6001C mit gelber Schrift „AKTION“ (#FFD200).

**Kopfregal `FX_Endcap`**: Korpus `MAT_Shelf_DarkMetal` (#3A3D40), 4 Böden, oben orangefarbenes Schild `MAT_Price_Week` (#F28C1A) 1,0 × 0,02 × 0,35 auf z 1,65 mit weißer Schrift „AKTION“.

**Wühltisch `FX_Promo_Table`**: Korpus weiß #F2F2F2, innen Gitterkorb (verzinkt #B9BEC2). Ware liegt locker durcheinander, 2–3 Lagen, ±25° gedreht. Schild an Stange (H 1,4 m) mit gelbem Preisfeld 30 × 20, #FFD200.

**Preisschild am Block `RM_PriceCard`**: gelbe Karte 30 × 21 cm (#FFD200), roter Preis (#D6001C), an einem Klemmhalter oben auf dem Stapel.

---

## 3. Produkte – Aktionsblock 1 „Silvester-Party“

Spalten: **Name im Spiel** | erkennbares Vorbild (nur zur Orientierung, nicht ins Modell schreiben) | Form und Maß (B × T × H in cm) | Design.

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **SILVERKRAFT Raclette-Grill 8 Personen**, 1.400 W | Eigenmarken-Raclette mit Granitstein, 8 Pfännchen und Spatel | Karton 56 × 44 × 15 (Gerät 52 × 40 × 11 plus Polster) | Weißer Karton #F7F7F7. Links oben schwarzes Markenband 56 × 6 #1A1A1A mit weißer Schrift „SILVERKRAFT“. Großes Produktbild: dunkles Gerät von schräg oben, graue Steinplatte #6E6E6E, 8 schwarze Pfännchen, Käse gelb #F5C542 und Kartoffeln. Rechts unten roter Kreis #D6001C „8 PERS.“. Blaue Linie unten #1F4E9C. |
| **TEVAL 3in1 Raclette – Grill – Crêpe** | Markengerät eines Haushaltsgeräte-Herstellers als Aktionsartikel | Karton 52 × 40 × 16 | Hellgrau #E4E6E8 mit rotem Logo-Oval #D2001F und weißer Schrift „TEVAL“ oben links. Foto-Ersatz: rundes schwarzes Gerät mit Crêpe-Platte. Drei Symbol-Kreise unten (Käse, Steak, Pfannkuchen) in Weiß auf Rot. |
| **ERNESTINO Sektgläser aus Kunststoff**, 6er-Set | bruchfeste Champagnergläser für die Party | Klarsicht-Schachtel 28 × 19 × 22, Gläser sichtbar (Kelch Ø 6, H 21, Material Glas mit Transmission 0,9) | Pappeinleger hinten weiß, oben grünes Band #3C8D2F mit weißer Schrift „ERNESTINO“. Kleines Bild: zwei anstoßende Gläser. |
| **ERNESTINO Wassergläser aus Kunststoff**, 6er-Set | bruchfeste Wassergläser | Klarsicht-Schachtel 26 × 17 × 11 | wie oben, Band grün. |
| **LIVANO home LED-Partylicht** | LED-Partylicht mit Disco-Effekt | Würfelkarton 16 × 16 × 18 | Schwarz #121212 mit bunten Lichtstrahlen (rot, grün, blau) aus einer Kugel. Weißes Band oben „LIVANO home“ in Dunkelgrau. |
| **LIVANO home LED-Partylichtrad** | LED-Lichtrad (Farbwechsel) | Flacher Karton 30 × 8 × 30 | Dunkelblau #10226B, buntes Rad-Motiv (8 Segmente). |
| **LIVANO home LED-Fiberglasleuchte** | Faser-Lampe mit Farbwechsel | Hoher Karton 14 × 14 × 40 | Schwarz mit Fächer aus feinen Linien in Pink/Türkis. |
| **LIVANO home LED-Lichtleiste mit Tonsensor** | Lichtleisten-Set | Flacher Karton 40 × 6 × 20 | Weiß mit Wohnzimmer-Silhouette, Leiste leuchtet violett #8B3FC7. |
| **Party-Set „Happy New Year“** (SPARFIX ohne Marke) | Partydeko: Hüte, Luftschlangen, Tröten | Folienbeutel 25 × 4 × 35 mit Pappkopf und Eurolochung | Pappkopf Schwarz-Gold (#111111 / #D4AF37 Metallic 0.7), Inhalt sichtbar: 4 Kegelhüte (Ø 10, H 15, bunte Streifen), Rollen Luftschlangen. *Annahme: Artikelart laut Presse belegt, Ausführung nicht.* |
| **Knicklichter 100 Stück** (SPARFIX ohne Marke) | Knicklichter-Dose | Röhrendose Ø 8 × 22, Deckel weiß | Klare Dose, innen bunte Stäbchen (Emission Stärke 2 in Grün, Pink, Gelb, Blau, Orange). Banderole schwarz mit Neon-Schrift „GLOW“. *Annahme wie oben.* |
| **Gesellschaftsspiel „Party-Quiz“** (SPARFIX ohne Marke) | Gesellschaftsspiel zum Jahreswechsel | Flacher Spielkarton 27 × 27 × 6 | Mitternachtsblau #0E1A40 mit goldenen Uhrzeigern auf 12. *Annahme.* |

## 4. Produkte – Aktionsblock 2 „Küche & Haushalt“

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **SILVERKRAFT Mikrowelle** | Eigenmarken-Mikrowelle | Karton 52 × 42 × 33 | Brauner Wellpappe-Karton #B08A5A mit schwarzem Druck: Strich-Bild der Mikrowelle, Markenband schwarz. Ein weißes Etikett 20 × 10 an der Seite. |
| **SILVERKRAFT Akku-Handstaubsauger** | kabelloser Handstaubsauger | Hoher Karton 18 × 14 × 50 | Weiß, Gerät grau/blau #2D7FC1 als Silhouette, schwarzes Markenband. |
| **SILVERKRAFT Dampfbügeleisen** | Bügeleisen | Karton 30 × 14 × 17 | Weiß, Bügeleisen türkis #1FB5B0, Dampfwolke weiß. |
| **SILVERKRAFT Wasserkocher 1,7 l** | Wasserkocher | Karton 24 × 18 × 26 | Weiß, Edelstahl-Kocher silbern, blaues Licht-Detail. |
| **LIVANO home LED-Tischlampe** | LED-Schreibtischlampe | Flacher Karton 20 × 10 × 45 | Hellgrau #DDE0E3, schwarze Lampe mit gelbem Lichtkegel. |
| **LIVANO home Besteck-Set 24-teilig** | Besteck mit Kunststoffgriff | Klarsicht-Kassette 32 × 24 × 4 | Besteck silbern, Griffe in Schwarz, Rot, Mint oder Grau (4 Varianten). Banderole weiß „24-tlg.“. |
| **Weinkühler Edelstahl gold** (SPARFIX ohne Marke) | goldener Sektkühler | Karton 24 × 24 × 26 | Schwarz mit goldenem Kübel-Bild. Davon 2 Stück ausgepackt oben auf dem Block (Zylinder Ø 22, H 24, Gold #D4AF37, Metallic 1.0, Rough 0.2). |

## 5. Produkte – Kopfregale hinten und Wühltische

| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **PLAYVIA Spielzeug-Staubsauger** | Kinder-Staubsauger | Karton 25 × 15 × 45 mit Fenster | Hellblau #74C0FC, Spielzeug gelb/rot sichtbar, PLAYVIA-Logo als rote Wolke mit weißer Schrift. |
| **PLAYVIA Parkgarage** | Holz-Parkhaus | Flacher großer Karton 60 × 15 × 45 | Grün #6FBF4A, Bild: Holzhaus mit Rampe, bunte Autos. |
| **PLAYVIA Puppenhaus** | Holz-Puppenhaus | Großer Karton 70 × 20 × 60 | Rosa #F7A8C4, Haus-Silhouette. Steht hochkant am Fuß des Kopfregals. |
| **PLAYVIA Bauernhof-Set** | Spielset Bauernhof | Karton 40 × 12 × 30 | Gelb #FFD43B, rote Scheune, Tiere als Kreise. |
| **PLAYVIA Motorikspielzeug** | Holz-Motorikwürfel | Würfelkarton 20 × 20 × 20 | Weiß mit bunten Kugelbahnen. |
| **ESMIRA Nicki-Hausanzug** | Damen-Hausanzug | Gefaltetes Textil in Folie 30 × 4 × 38 | Farben: Altrosa #D8A1A4, Grau #8E9196, Dunkelblau #24304F. Pappkarte oben 30 × 6 weiß mit ESMIRA-Schriftzug in Dunkelrot. |
| **ESMIRA Nachthemd** | Damen-Nachthemd | Gefaltet in Folie 28 × 3 × 36 | Hellblau #A9CFEA mit weißen Punkten, Mint #BDE3D3. |
| **ESMIRA Hausschuhe** | Hausschuhe | Paar an Plastikbügel, je Schuh 27 × 10 × 8 | Grau-Filz #7C7F84, Sohle schwarz. Mehrere Paare durcheinander im Wühltisch. |
| **PARKWEG Arbeitshose** | Berufshose | Gefaltet 32 × 5 × 40, mit Pappband | Dunkelgrau #3C3F44 mit schwarzen Knieeinsätzen. Pappband grün-gelb (#2E7D32 / #FFD200) mit „PARKWEG“. |
| **CRIVOX Thermo-Mütze und Handschuhe** | Winter-Accessoires | Flache Textilpäckchen 20 × 2 × 25 an Haken | Schwarz, Rot #B5121B, Grau. *Annahme: Artikelart im Dezember üblich, nicht belegt.* |

---

## 6. Belegung

**Aktionsblock 1 (25,25, 7,3):** Palette vorn links Raclette SILVERKRAFT (3 Lagen à 4 Kartons, oberste Lage 2 Kartons offen), vorn rechts TEVAL (3 Lagen à 4). Palette hinten links Sektgläser und Wassergläser (Umkarton 60 × 40 × 25 braun, oben offen, je 8 Schachteln sichtbar), hinten rechts LED-Partylichter (Partylicht, Lichtrad, Fiberglas, Lichtleiste gemischt in 4 offenen Umkartons). Party-Sets und Knicklichter in einem Draht-Steckkorb 40 × 40 × 40 auf der Ecke vorn. Preiskarte auf jedem Stapel.

**Aktionsblock 2 (25,25, 4,3):** vorn links Mikrowelle (2 Lagen à 4), vorn rechts Handstaubsauger (stehend, 3 Reihen à 3), hinten links Bügeleisen + Wasserkocher, hinten rechts Tischlampen, Besteck-Kassetten und Weinkühler.

**Kopfregale vorn (y 12,0)**, je Kopfregal von oben nach unten:
| Gondel x | z 1,26 | z 0,88 | z 0,50 | z 0,12 |
|---|---|---|---|---|
| 9,7 | Knicklichter | Party-Sets | Party-Quiz | Sektgläser |
| 13,3 | LED-Partylicht | LED-Lichtrad | Fiberglasleuchte | Lichtleiste |
| 16,9 | Sektgläser | Wassergläser | Besteck-Set | Weinkühler |
| 20,5 | Party-Sets | Knicklichter | Sektgläser | Raclette SILVERKRAFT (1 Karton liegend) |
| 24,1–34,9 | Wiederholung der Reihen 9,7 bis 20,5 in derselben Reihenfolge |

**Kopfregale hinten (y 26,95):** abwechselnd PLAYVIA (Staubsauger, Bauernhof, Motorik oben, Parkgarage/Puppenhaus unten) und Haushalt (Wasserkocher, Bügeleisen).

**Wühltische:**
- W1 (Aktionsfeld): ESMIRA Nicki-Hausanzüge und Nachthemden gemischt, 40 Teile.
- W2 (TK-Rückseite): ESMIRA Hausschuhe (20 Paare) und CRIVOX Mützen/Handschuhe.
- W3 (TK-Rückseite): PARKWEG Arbeitshosen (25 Stück) gestapelt, oben zerwühlt.

Füllgrad: Aktionsblöcke 90 %, Kopfregale 85 %, Wühltische 70 % (zerwühlt). Zufalls-Drehung ±3° um Z, auf Wühltischen ±25°.

---

## 7. Abnahme
- [ ] Skript läuft fehlerfrei, alle Produkte sind Linked Duplicates ihrer Vorlage.
- [ ] Kein echter Markenname, kein echtes Logo, keine Fotos. Nur die Namen aus dieser Datei.
- [ ] Jedes Produkt hat die angegebene Form, Größe und Hauptfarbe und ist auf den Kontrollaufnahmen unterscheidbar.
- [ ] Silvester-Artikel vorn (Aktionsblock 1, vordere Kopfregale), Spielzeug und Kleidung hinten.
- [ ] Polygonzahl der Abteilung unter 200.000.
