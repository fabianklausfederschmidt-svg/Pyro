# AUFTRAG AN DICH (Terminal-Agent)

Fülle im Blender-Discounter „SPARFIX“ die Abteilung **Brot & Backwaren**:
1. Gibt es `build_sparfix.py` schon, ergänze eine Funktion `build_bakery_goods()` und rufe sie nach den Möbeln auf. Gibt es das Skript nicht, schreibe `build_bakery_goods.py`, das die Möbel aus Abschnitt 2 und alle Waren in eine leere Szene baut.
2. Ausführen mit `blender --background --python <skript>.py`, `.blend` speichern, 2 Kontrollbilder: `renders/backstation.png` (Kamera (4, 26.8, 1.6), Blick nach −X) und `renders/brotregal.png` (Kamera (7.7, 19, 1.5), Blick nach +X).
3. Abnahme in Abschnitt 6 prüfen.

**Regeln:**
- Alle Marken sind **erfundene Nachmache-Marken**. Keine echten Logos, keine echten Markennamen, keine Fotos. Form, Größe, Farben und Aufbau sollen an das Vorbild erinnern.
- 1 Einheit = 1 m, Maße unten in **cm**.
- Jede Ware einmal als Vorlage (Collection `PRODUCT_TEMPLATES`, ausgeblendet), aufstellen als **Linked Duplicates**. Sichtbares in Collection `BAKERY_GOODS`.
- **Flüssige Ansicht:** Modifier (Fase, Subdivision, Displace) nur auf der Vorlage und dort anwenden (Apply); Duplikate tragen keine Modifier. Lange gleiche Reihen (Dosen, Flaschen, Kartons, Palettenlagen) per Geometry Nodes „Instance on Points“. Eine Ware unter 300 Dreiecke, Rundkörper 12 Segmente, Etiketten einer Abteilung in einem gemeinsamen Texture-Atlas.
- Backwaren: Low-Poly-Formen mit Subdivision 1, Kruste als Farbverlauf (Vertex-Farbe hell→dunkel nach oben), Mehl- oder Salzpunkte als kleine helle Flecken in der Textur.
- Beutel aus Klarfolie: leicht glänzend (Transmission 0.9, Rough 0.15), Ware darin sichtbar, bedruckte Flächen als Bild (256 × 256 px, im Skript erzeugt). Schrift direkt ins Etikett-Bild malen (keine Text-Objekte auf Waren), kein Text unter 1 cm.

**Hinweis:** Fast alle Maße und Farben sind **Schätzungen** nach Fotos. Gesichert sind die Füllmengen und die Verpackungsart. Die Belegung ist eine Annahme.

---

## 1. Lage im Laden
- **Backstation** an der linken Wand (Wandmodul x 0,3–1,0, y 25,0–28,6, Front nach +X) und **Brötchen-Rondell** bei (4,5, 25,5). Lose Ware, im Markt gebacken.
- **Verpacktes Brot und Kuchen:** Gondel 01, Westseite (Front bei x = 9,2, zeigt nach −X), y 12,6–26,35. Böden z = 0,12 / 0,45 / 0,80 / 1,15 / 1,50.

## 2. Möbel (nur bauen, falls noch nicht vorhanden)
- **Backstation-Wandmodul** 360 × 70 × 210, Holzoptik #CDAE7E. 4 Spalten × 5 Reihen Fächer (je 80 × 60 × 35), Front jeweils eine Glasklappe 80 × 35 mit schwarzem Rahmen #1C1C1C, Scharnier oben, Griffleiste unten. Gitterboden in jedem Fach. Unterstes Fach offen: Papiertüten und Zangen. Oben Schild „BACKSTUBE“ 360 × 5 × 35, #8A6A45 mit weißer Schrift.
- **Rondell**: Zylinder Ø 240 × 190, 8 Segmente × 4 Etagen, jedes Fach mit gebogener Glasklappe.
- **Tüten-Spender**: Papiertüten 20 × 10 × 35, braun #B88A55, gestapelt; Zange Edelstahl 25 cm, je Fachreihe 1.
- **Preisschild Backstation**: über jeder Klappe ein weißes Schild 12 × 6 mit schwarzer Zahl.

---

## 3. Lose Backwaren (Backstation und Rondell)

| Ware | Form / Maß (cm) | Farbe / Details |
|---|---|---|
| Weizenbrötchen | gedrückte Kugel 9 × 8 × 5, oben ein Längsschnitt | #D9A35A, Schnitt heller #EBC98A |
| Kaiserbrötchen | Kugel 10 × 10 × 5,5 mit 5 gebogenen Kerben (Stern) | #D29A4E |
| Doppelbrötchen | zwei verbundene Kugeln 14 × 7 × 5 | #D9A35A |
| Laugenbrötchen | Kugel 9 × 9 × 6, Kreuzschnitt | dunkelbraun #6E3A14, glänzend (Rough 0.3), weiße Salzkörner |
| Laugenbrezel | Brezelform aus Torus-Kurve, 15 × 12 × 4, dicker Bauch Ø 4, dünne Arme Ø 1,5 | #6E3A14, Bauch aufgeplatzt hell #D9B27A, Salzkörner |
| Laugenstange mit Käse | Zylinder 22 × Ø 4, oben Käsekruste | #6E3A14, Käse #E8B54A |
| Käsebrötchen | Kugel 10 × 10 × 6, Käse oben verlaufen | #D9A35A, Käse #E8B54A |
| Kürbiskernbrötchen | Kugel 10 × 9 × 6, dunkle Kerne oben | #B8803E, Kerne #3E5A2A |
| Körnerbrötchen „Weltmeister“-Typ | Kugel 10 × 9 × 6, ganz mit Saaten bedeckt | #9A6A3A, helle Sesam-Punkte |
| Baguette | Zylinder 55 × Ø 6, 5 schräge Schnitte | #D9A35A |
| Rustikale Stange | gedrehte Stange 30 × Ø 5, mehlig | #C98E48, Mehl #F2EBDD |
| Krustenbrot rund | gedrückte Kugel Ø 22 × 12, Kreuzschnitt, mehlig | #8A5A2A |
| Kastenbrot „Sonnenquader“-Typ | Quader 25 × 12 × 10, Kanten gerundet, Kerne oben | #9A6A3A |
| Berliner | Kugel Ø 9 × 6, Zucker oben | #D9A35A, Zucker weiß |
| Schoko-Donut | Torus Ø 10 × 3,5 | Teig #D9A35A, Glasur #3E2314 |
| Croissant (lose) | gebogene Spindel 15 × 8 × 5 mit 5 Rippen | #D9963E glänzend |

**Belegung Backstation (Spalten von vorn y 25 nach hinten y 28,6, Reihen von oben):**

| Reihe (Fachhöhe Unterkante) | Spalte 1 | Spalte 2 | Spalte 3 | Spalte 4 |
|---|---|---|---|---|
| 1 (z 1,70) | Croissant | Berliner | Schoko-Donut | Croissant |
| 2 (z 1,35) | Laugenbrezel | Laugenbrötchen | Laugenstange mit Käse | Käsebrötchen |
| 3 (z 1,00) | Weizenbrötchen | Kaiserbrötchen | Doppelbrötchen | Kürbiskernbrötchen |
| 4 (z 0,65) | Körnerbrötchen | Körnerbrötchen | Rustikale Stange | Baguette (schräg) |
| 5 (z 0,30) | Krustenbrot | Kastenbrot | Krustenbrot | Kastenbrot |

Füllung: Brötchen 15–25 Stück pro Fach als lockerer Haufen. Brote 3–4 pro Fach.
**Rondell:** oben Brezeln und Laugenbrötchen, darunter Weizen- und Kaiserbrötchen, dann Körnerbrötchen, unten Baguettes stehend.

---

## 4. Verpackte Backwaren (Gondel 01 W)

| Name im Spiel | Vorbild-Typ | Form / Maß (cm) | Design |
|---|---|---|---|
| **GRAFENBRÜCK Pfundsschnitten**, 500 g | Discounter-Eigenmarke Roggenmischbrot, halber Laib geschnitten | Halbrunder Laib 22 × 9 × 12 (Scheiben sichtbar) in Klarbeutel mit Clip | Beutel klar, Druck creme #EFE3C8, oben gelbes Banner #F2C200 mit roter Schrift „GRAFENBRÜCK“, braune Schrift „Pfundsschnitten“ |
| **GRAFENBRÜCK Roggenvollkornbrot**, 500 g | dunkles Vollkornbrot in Scheiben | Quader 20 × 10 × 8, dichte Scheiben, im Beutel | Brot #3E2A1A, Beutel mit braunem Feld #6E4A2A und Gelb-Banner |
| **GRAFENBRÜCK Vollkorn-Toast**, 500 g | Discounter-Eigenmarke Toast | Toastlaib 26 × 11 × 11, Scheiben sichtbar, Beutel mit Clip oben | Beutel klar mit blauem Band #1F4E9A und gelbem Banner, Toast #B88A55 |
| **GOLDKRUME Butter-Toast**, 500 g | bekannte Toastmarke | Toastlaib 26 × 11 × 11 | Beutel mit großen gelben Flächen #F5C400 und rotem Band #D52B1E, große weiß umrandete Buchstaben „GOLDKRUME“, kleines Fenster |
| **GRAFENBRÜCK American Sandwich**, 750 g | Sandwich-Toast | Laib 30 × 12 × 12 | Beutel weiß-blau, rotes Abzeichen „American Style“ |
| **GRAFENBRÜCK Weißbrot**, 750 g | Weißbrot geschnitten | Kastenlaib 30 × 12 × 11 | Folie mit gelb-orangem Druck #F2A51E |
| **GRAFENBRÜCK Feiner Stuten**, 400 g | Hefestuten | Kastenlaib 22 × 10 × 10, glänzend braun | Beutel klar, beige Fläche, rote Schreibschrift „Feiner Stuten“ #C8102E, Gelb-Banner |
| **GRAFENBRÜCK Bauernbrötchen zum Fertigbacken**, 6 Stück | Aufbackbrötchen | Beutel 30 × 20 × 8 mit 6 hellen Brötchen (2 × 3) | dunkelbraunes Etikett #4A3020 mit goldener Schrift |
| **GRAFENBRÜCK Hamburger-Brötchen**, 6 × 50 g | Burger-Brötchen | Beutel 30 × 20 × 8, 6 Brötchen Ø 10 mit Sesam | Druck blau #1F4E9A mit gelbem Banner, weiße Schrift „Hamburger“ |
| **GRAFENBRÜCK Roggen-Knäckebrot**, 250 g | Knäckebrot im Karton | flacher Karton 25 × 11 × 5 | grau-braun #8C8478, oben Gelb-Banner, braune Schrift „Roggen Vollkorn-Knäckebrot“, Bild einer Scheibe |
| **MAÎTRE JEAN PAUL Brioche-Zopf**, 600 g | Discounter-Eigenmarke französisches Gebäck | Zopf 32 × 12 × 9 im Beutel | Beutel dunkelblau-violett #2C2F8F mit weißem Fenster, goldene Schrift |
| **MAÎTRE JEAN PAUL Hörnchen mit Milchcreme**, 5 Stück | Croissants verpackt | Beutel 30 × 18 × 6 | blau-violett, Bild von Hörnchen |
| **KUCHENFEE Croissants Nuss-Nougat**, 5 × 48 g | Discounter-Eigenmarke gefüllte Croissants | Beutel 28 × 18 × 6 | dunkelbraun #3E2314, blaues rundes Abzeichen #1F6ED4, Bild Croissant mit Schokocreme |
| **CONFISERIA FIORENZA Marmorkuchen**, 500 g | Discounter-Eigenmarke Kuchen im Karton | Karton 28 × 10 × 8 | dunkelbraun-lila #4A2A3A mit rotem Band #C8102E, Bild Kuchenscheibe, goldene Schrift |
| **BELBACK Apfelstrudel**, 600 g | Discounter-Eigenmarke Strudel | Karton 32 × 12 × 6 | hellblau #A9CBE8 mit beigem Feld, Bild Strudelscheibe mit Puderzucker |
| **BELBACK Käsekuchen**, 500 g | Kuchen im Karton | Karton 22 × 22 × 6 | weiß-gelb, Bild Käsekuchen-Stück |
| **KNUSPERECK Knäcke-Sesam**, 250 g | Knäckebrot Sesam | Karton 25 × 11 × 5 | gelb-orange #F2A51E mit Sesam-Bild |

---

## 5. Belegung Gondel 01 W

Modulbreite 1,25 m, 11 Module von y 12,6 (Modul 1) bis y 26,35 (Modul 11).

| Boden (z) | Modul 1–3 | Modul 4–6 | Modul 7–9 | Modul 10–11 |
|---|---|---|---|---|
| 1,50 | MAÎTRE JEAN PAUL Brioche, Hörnchen | KUCHENFEE Croissants | CONFISERIA FIORENZA Marmorkuchen | BELBACK Apfelstrudel, Käsekuchen |
| 1,15 | GOLDKRUME Butter-Toast | GRAFENBRÜCK Vollkorn-Toast | GRAFENBRÜCK American Sandwich | GRAFENBRÜCK Weißbrot |
| 0,80 | GRAFENBRÜCK Pfundsschnitten | GRAFENBRÜCK Roggenvollkornbrot | GRAFENBRÜCK Feiner Stuten | GRAFENBRÜCK Hamburger-Brötchen |
| 0,45 | GRAFENBRÜCK Bauernbrötchen | Aufback-Baguettes (2er-Beutel, 30 × 12 × 6, hell) | GRAFENBRÜCK Roggen-Knäckebrot | KNUSPERECK Knäcke-Sesam |
| 0,12 | Nachschub-Kisten: blaue Kunststoffkisten 60 × 40 × 25 (#1F4E9A) mit Toast | dito | Knäckebrot im Umkarton 50 × 25 × 25 | dito |

Beutel liegen flach mit der Schauseite nach vorn, Toast steht hochkant. Kartons stehen. Abstand zwischen Waren 1 cm, Sorten 3 cm. Füllgrad 85 %.

---

## 6. Abnahme
- [ ] Skript läuft fehlerfrei. Alle Waren sind Linked Duplicates.
- [ ] Keine echten Markennamen oder Logos, nur die Namen aus dieser Datei.
- [ ] Backstation: Brötchen und Brezeln hinter Glasklappen gut erkennbar, Laugenware dunkel und glänzend.
- [ ] Brotregal: Toast, Brot und Kuchen unterscheidbar. GRAFENBRÜCK-Ware hat überall das gelbe Banner.
- [ ] Polygonzahl der Abteilung unter 250.000.
