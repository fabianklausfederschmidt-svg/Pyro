# AUFTRAG AN DICH (Terminal-Agent)

Fülle im Blender-Discounter „SPARFIX“ die Abteilung **Obst & Gemüse**:
1. Gibt es `build_sparfix.py` schon, ergänze eine Funktion `build_produce_goods()` und rufe sie nach den Möbeln auf. Gibt es das Skript nicht, schreibe `build_produce_goods.py`, das die Möbel aus Abschnitt 2 und alle Waren in eine leere Szene baut.
2. Ausführen mit `blender --background --python <skript>.py`, `.blend` speichern, Kontrollbild `renders/obst-gemuese.png` (Kamera (8, 18, 1.6), Blick nach −X auf die Stufenregale).
3. Abnahme in Abschnitt 6 prüfen.

**Regeln:**
- Alle Marken sind **erfundene Nachmache-Marken**. Keine echten Logos, keine echten Markennamen, keine Fotos. Form, Größe, Farben und Aufbau sollen an das Vorbild erinnern.
- 1 Einheit = 1 m, Maße unten in **cm**.
- Jede Ware einmal als Vorlage bauen (Collection `PRODUCT_TEMPLATES`, ausgeblendet), aufstellen als **Linked Duplicates**. Sichtbares in Collection `PRODUCE_GOODS`.
- **Flüssige Ansicht:** Modifier (Fase, Subdivision, Displace) nur auf der Vorlage und dort anwenden (Apply); Duplikate tragen keine Modifier. Lange gleiche Reihen (Dosen, Flaschen, Kartons, Palettenlagen) per Geometry Nodes „Instance on Points“. Eine Ware unter 300 Dreiecke, Rundkörper 12 Segmente, Etiketten einer Abteilung in einem gemeinsamen Texture-Atlas.
- Loses Obst und Gemüse als Low-Poly-Formen (8–12 Segmente) mit leichter Zufallsverformung (Displace, Stärke 3 %), damit nicht alle Stücke gleich aussehen. Zufallsdrehung in allen Achsen.
- Füllung der Kisten: Stücke als Haufen, der zur Mitte 20 % höher ist als der Kistenrand. Für Performance nur die oberste Lage als Einzelstücke, darunter eine flache Füllfläche in der Warenfarbe.
- Etiketten auf Beuteln und Schalen als im Skript erzeugtes Bild (256 × 128 px): Farbflächen und Schrift direkt ins Etikett-Bild malen (keine Text-Objekte auf Waren), kein Text unter 1 cm.

**Hinweis:** Fast alle Maße und Farben sind **Schätzungen** nach Fotos. Gesichert sind nur die Verkaufseinheiten (z. B. Kartoffeln im 2,5-kg-Netz, Zwiebeln im 1-kg-Beutel, Erdbeeren in der 500-g-Schale) und die Art der Verpackung. Die Belegung ist eine Annahme.

---

## 1. Lage im Laden
- 5 Stufenregale an der linken Wand (x 0,3–1,6, y 12,0–24,0, Front nach +X), 3 Obst-Inseln (x 4,6–6,2, Mitte y = 14 / 18 / 22), 1 Saison-Palette bei (7,4, 10,8) am Ende des Eingangsgangs.
- Jedes Stufenregal hat 3 Stufen (unten, Mitte, oben) mit je 4 grünen Kisten (60 × 40 × 18). Jede Insel hat 4 Fächer pro Seite.

## 2. Möbel (nur bauen, falls noch nicht vorhanden)
- **Stufenregal** 240 × 130 × 140 (hinten) / 75 (vorne), 3 schräge Stufen mit 15° Neigung, Holzoptik #CDAE7E. Oben an der Rückkante eine schwarze Preisleiste 240 × 3 × 12 mit weißen Preisschildern 20 × 10.
- **Obstkiste** 60 × 40 × 18, grün #2E8B3E, Gitterwände.
- **Obst-Insel** 240 × 160 × 90, Holzoptik, 4 schräge Kistenfächer pro Seite.
- **Saison-Palette**: Europalette 120 × 80 × 14,4 mit rot-grünem Holzkasten 120 × 80 × 60.
- **Pappkarton offen** (für Paprika, Salat): 40 × 30 × 15, Pappe #B0855A, Aufdruck grün.

---

## 3. Lose Ware (Einzelstücke)

| Ware | Form / Maß (cm) | Farbe | Präsentation |
|---|---|---|---|
| Apfel rot | Kugel Ø 7,5, oben/unten eingedellt | #B3202A mit gelben Streifen #E8C24A (Vertex-Farbe) | lose in Kiste |
| Apfel grün | Kugel Ø 7,5 | #8DBF3C | lose in Kiste |
| Birne | Tropfen, Ø 6,5 unten, 10 hoch | #C9C24A | lose |
| Banane | gebogener Zylinder, 20 lang, Ø 3,5, 5 Kanten; als **Staude à 5** | #F3D03E, Enden #5A4A2A | liegend in Kiste, Stauden gestapelt |
| Orange lose | Kugel Ø 8, Oberfläche leicht genoppt | #F28C1E | lose |
| Zitrone | Ellipsoid 7 × 5,5 | #F2DC3A | lose |
| Mango | Ellipsoid 12 × 8 × 7 | Verlauf #E9B23A → #C23A2A | lose |
| Avocado | Tropfen 10 × 7, raue Oberfläche | #2F3B1E | lose |
| Ananas | Ellipsoid Ø 13 × 22 + Blätterkrone 15 hoch (12 spitze Blätter) | Körper #B8862E mit Rautenmuster, Krone #3E6B2E | stehend in Kiste |
| Melone | Kugel Ø 25, Streifen | #3E6B2E / #7FA34A | lose in großer Pappkiste 60 × 40 × 30 |
| Kiwi | Ellipsoid 6,5 × 5 | #7A5A34 | lose |
| Salatgurke | Zylinder Ø 5 × 32, Enden rund, in **Klarfolie** | #2F5A23, Folie glänzend | liegend, parallel |
| Zucchini | Zylinder Ø 5 × 20 | #3F6B2A | lose |
| Aubergine | Tropfen Ø 8 × 20 + grüner Kelch | #3A1F3F | lose |
| Paprika einzeln | Würfel-Kugel mit 4 Höckern, Ø 9 × 10 + Stiel | rot #C8102E / gelb #F2C200 / grün #3E8B2E / orange #F07A1E | lose, Farben in getrennten Kisten |
| Blumenkohl | halbe Kugel Ø 16 weiß + Blätterkranz | #F2EBD9 / #5A8B3A | in Klarfolie, lose |
| Brokkoli | Strunk + Kugelkopf Ø 14, in Klarfolie | #2F5A23 | lose |
| Kohlrabi | Kugel Ø 10 + 4 Blattstiele | #B8D38A | lose |
| Lauch | Zylinder Ø 3,5 × 45, oben grün aufgefächert | weiß #EDEBD8 → grün #3E6B2E | liegend |
| Eisbergsalat | Kugel Ø 15 in Klarfolie | #B8D88A | in Pappkarton |
| Kopfsalat | lockere Kugel Ø 18 | #8DBF3C | lose |
| Chinakohl | Zylinder Ø 12 × 30 | #E5EBC0 | lose |
| Kürbis Hokkaido | gedrückte Kugel Ø 18 × 14 + Stiel | #E0702A | lose in Pappkiste |
| Radieschen | Bund: 12 Kugeln Ø 2,5 + Blätter, Gummiband | #C42A4A / Blätter #4C8C2B | liegend |
| Ingwer, Knoblauch lose | kleine Knollen | #C9A46A / #EDE6D6 | kleine Körbchen |
| Granatapfel | Kugel Ø 9 mit Krone | #8E1A22 | lose |
| Zuckermais | 2 Kolben 20 × Ø 5 auf schwarzer Schale 22 × 12 × 2, in Folie | #F2D24A | liegend |

---

## 4. Verpackte Ware

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **HEIMATSTÜCK Speisekartoffeln**, 2,5 kg | Discounter-Regionalmarke Kartoffeln | Netzbeutel 28 × 12 × 40, oben breites Papier-Etikett 28 × 12 | Netz gelb-braun #C9A46A (Kartoffeln sichtbar, Ø 6), Etikett blau #1F4E9A mit gelbem Feld und weißer Schrift „HEIMATSTÜCK“ und „festkochend“ |
| **Speisezwiebeln**, 1 kg | Zwiebeln im Netz | Netzbeutel 18 × 10 × 30 mit Clip | Netz orange-rot #D9502A, Zwiebeln #C9853A Ø 6, kleines weißes Etikett oben |
| **BIOLAND-FRISCH Speisemöhren**, 1 kg | Discounter-Biomarke Möhren | Klarer Beutel 20 × 8 × 30, Möhren 18 × Ø 3 | Möhren #E8701E, oben grünes Etikettband #4C8C2B mit weißem Blatt-Symbol und Schrift „BIOLAND-FRISCH“ |
| **Paprika Mix**, 500 g | 3er-Paprika in Folie | Folienpack 22 × 10 × 10 mit 3 Paprika rot/gelb/grün | Klarfolie mit kleinem weißen Etikett, im offenen Pappkarton stehend |
| **Erdbeeren**, 500 g | Erdbeeren in Schale | Kunststoffschale 18 × 12 × 7, oben Folie | Schale transparent, Erdbeeren #C8102E (Tropfen 3 × 3,5 mit grünem Kelch), weiß-rotes Etikett auf der Folie |
| **Trauben hell**, 1 kg | Trauben in Schale/Tüte | Schale 22 × 14 × 8 mit Lochfolie | Trauben #B8C850 als Kugeln Ø 1,8 in Rispe |
| **Bio Tafeläpfel**, 1 kg | Bio-Äpfel in Schale | Pappschale 25 × 18 × 6 mit Folie, 6 Äpfel | Schale braun #B0855A, Folie mit grünem Bio-Etikett |
| **FAIRWELT Bio-Bananen**, 1 kg | Fairtrade-Bananen mit Banderole | Staude à 5 mit Banderole 3 cm breit | Banderole blau-grün #1F6E8C / #4C8C2B mit weißer Schrift „FAIRWELT“ |
| **Orangen**, 1 kg | Orangen im Netz | Netz 18 × 12 × 25 mit Papierlasche oben | Netz rot #D52B1E, Orangen Ø 7, Lasche weiß-orange |
| **SALADINO Rohkost-Mix**, 200 g | Discounter-Eigenmarke Salatbeutel | Kissenbeutel 22 × 6 × 28 | Beutel klar, Salat grün/rot/orange sichtbar, oben blaues Band #1F3A93 mit weißem Logo-Oval „SALADINO“, unten Schrift „Rohkost-Mix“ |
| **SALADINO Feldsalat**, 150 g | Discounter-Eigenmarke Salat in Schale | Klarschale 20 × 13 × 8 | Feldsalat-Blätter #2F5A23, blaues Etikett oben |
| **HEIMATSTÜCK Mini-Romana**, 2 Stück | Discounter-Regionalmarke Salatherzen | Folienbeutel 25 × 10 × 15 | Folie rot #C8102E mit weißem Fenster, durch das 2 Salatherzen (#8DBF3C) zu sehen sind |
| **NUSSTRUPP Walnüsse in der Schale**, 1 kg | Discounter-Eigenmarke Nüsse | Netzbeutel 20 × 10 × 30 mit Kopfkarte | Walnüsse #B88A55 Ø 3,5, Kopfkarte dunkelrot #7A1F2A mit goldener Schrift „NUSSTRUPP“ |
| **Knoblauch**, 200 g | Knoblauch im Netz | kleines Netz 10 × 6 × 14 | Netz weiß-lila, 4 Knollen |
| **Rosenkohl**, 750 g | Rosenkohl im Netz | Netz 15 × 8 × 22 | Netz grün, Kugeln Ø 3 #5A8B3A |

---

## 5. Belegung

**Stufenregale (an der linken Wand, von vorn y 12 nach hinten y 24):**

| Regal | Obere Stufe (4 Kisten) | Mittlere Stufe | Untere Stufe |
|---|---|---|---|
| 1 (y 12,0–14,4) | Äpfel rot, Äpfel grün, Bio-Äpfel-Schalen, Birnen | Bananen (2 Kisten), FAIRWELT-Bananen (2 Kisten) | HEIMATSTÜCK Kartoffeln (Netze stehend, 2 Kisten), Zwiebeln (2 Kisten) |
| 2 (y 14,4–16,8) | Orangen lose, Zitronen, Orangen im Netz (2 Kisten) | Kiwi, Mango, Avocado, Granatapfel | Ananas (stehend, 2 Kisten), Melonen (große Pappkiste) |
| 3 (y 16,8–19,2) | Paprika rot, gelb, grün, Paprika Mix (Karton) | Tomaten: Rispentomaten (Kugeln Ø 6 an grüner Rispe, #C8102E) und Cherry-Schalen 20 × 12 × 6 | BIOLAND-FRISCH Möhren, Knoblauch-Netze, Ingwer, Rosenkohl |
| 4 (y 19,2–21,6) | Salatgurken (liegend), Zucchini, Auberginen | Brokkoli, Blumenkohl, Kohlrabi | Kürbis Hokkaido (Pappkiste), Chinakohl |
| 5 (y 21,6–24,0) | SALADINO Rohkost-Beutel (stehend, 2 Kisten), SALADINO Feldsalat-Schalen | Eisbergsalat (Karton), Kopfsalat, HEIMATSTÜCK Mini-Romana | Lauch (liegend), Radieschen-Bunde |

**Obst-Inseln:**
- Insel y = 14: Erdbeer-Schalen (gestapelt, 3 Lagen) und Trauben-Schalen
- Insel y = 18: NUSSTRUPP Walnüsse, Zuckermais, Radieschen
- Insel y = 22: Saisonware: Clementinen in Kisten (wie Orangen, Ø 6, #F28C1E), Granatäpfel

**Saison-Palette (7,4, 10,8):** Clementinen in 2-kg-Pappsteigen 40 × 30 × 12 mit orangem Aufdruck „Clementinen“ in weißer Schrift. Im Dezember typisch, *Annahme*.

Preisschilder: je Kiste ein weißes Schild 20 × 10 an der schwarzen Leiste über dem Regal, Ziffern schwarz. Angebote rot #E30613.
Füllgrad: 80–95 % je Kiste, zufällig.

---

## 6. Abnahme
- [ ] Skript läuft fehlerfrei. Alle Waren sind Linked Duplicates ihrer Vorlage.
- [ ] Keine echten Markennamen oder Logos, nur die Namen aus dieser Datei.
- [ ] Obst und Gemüse liegen in grünen Kisten auf den Stufenregalen, Haufen sichtbar, nicht alle Stücke gleich.
- [ ] Verpackte Ware (Netze, Beutel, Schalen) gut von loser Ware unterscheidbar.
- [ ] Polygonzahl der Abteilung unter 300.000.
