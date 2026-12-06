# AUFTRAG AN DICH (Terminal-Agent)

Fülle im Blender-Discounter „SPARFIX“ die Abteilung **Haushalt** (Waschmittel, Reiniger, Papier, Folien, Tiernahrung) mit Produkten:
1. Gibt es `build_sparfix.py` / `sparfix.blend` schon, erweitere das Skript um eine Funktion `build_household()` und rufe sie nach `build_sales_floor()` auf. Gibt es sie nicht, schreibe `build_household.py`, das nur das Regal aus Abschnitt 2 plus alle Produkte in eine leere Szene baut.
2. Ausführen mit `blender --background --python <skript>.py`, `.blend` speichern, eine Kontrollaufnahme `renders/haushalt.png` rendern (Kamera auf (37,0, 15,5, 1,5), Blick nach −X auf Gondel 08 Ost).
3. Prüfe die Abnahme in Abschnitt 6.

**Regeln:**
- Alle Produkte sind **erfundene Nachmache-Marken**. Keine echten Logos, keine echten Markennamen, keine Fotos. Man soll am Aussehen (Form, Größe, Farben, Aufbau der Packung) erkennen, welches Produkt gemeint ist, aber Name und Design sind geändert.
- 1 Einheit = 1 m. Maße unten in **cm**, im Skript durch 100 teilen.
- Jedes Produkt einmal als Vorlage bauen (Collection `PRODUCT_TEMPLATES`, ausgeblendet), im Regal nur **Linked Duplicates**. Collection für alles Sichtbare: `HOUSEHOLD`.
- **Flüssige Ansicht:** Modifier (Fase, Subdivision, Displace) nur auf der Vorlage und dort anwenden (Apply); Duplikate tragen keine Modifier. Lange gleiche Reihen (Dosen, Flaschen, Kartons, Palettenlagen) per Geometry Nodes „Instance on Points“. Eine Ware unter 300 Dreiecke, Rundkörper 12 Segmente, Etiketten einer Abteilung in einem gemeinsamen Texture-Atlas.
- Etiketten: pro Produkt ein kleines Bild (256 × 256 px) im Skript über `bpy.data.images.new` erzeugen und mit Pixeln füllen: Farbflächen, Bänder und Bilder als einfache Formen. Schrift direkt ins Etikett-Bild malen (keine Text-Objekte auf Waren, sonst ruckelt die Ansicht). Kein Text kleiner als 1 cm, sonst weglassen.
- Low-Poly: Flaschen und Dosen 12 Segmente, Kanister als Box mit 1 cm Fase plus Griffloch (Boolean, oben hinten). Rollen-Packs (Toilettenpapier, Küchenrolle) als Gruppe aus Zylindern unter einer Folien-Box (`MAT_Shrink`, Transmission 0.85, Rough 0.2), Kartons als Box mit 2 mm Fase.

**Hinweis:** Alle Maße und **alle Farbwerte sind Schätzungen** nach Produktfotos. Gesichert sind nur Füllmengen und Produktnamen der Vorbilder. Die Regalbelegung ist eine Annahme. Produkte mit **°** konnte ich nicht auf einem deutlichen Foto prüfen: Ihr Design ist aus dem allgemeinen Aussehen der Vorbilder abgeleitet und unsicherer als der Rest.

---

## 1. Lage im Laden

- **Gondel 08 Ostseite** (Mittellinie x = 34,9, Front bei x = 35,4, zeigt nach +X), y 12,6–26,35 (11 Module à 1,25 m).
- Reihenfolge von vorn (y 12,6) nach hinten: Reiniger → Spülmittel/Tabs → Waschmittel → Folien/Müllbeutel → Toilettenpapier/Küchenrollen → Tiernahrung (hinten). *Annahme.*
- Schweres (Waschmittel-Kanister, Katzenstreu, Toilettenpapier-Großpacks) unten. Viele Reiniger stehen in **gelben Papp-Trays** der Eigenmarke. *Nach Regalfoto.*

## 2. Möbel (nur bauen, falls noch nicht vorhanden)

**Gondelmodul `FX_Gondola`**: 1,25 breit × 1,0 tief (je Seite 0,5) × 1,80 hoch. Böden Oberkante z = 0,12 / 0,45 / 0,80 / 1,15 / 1,50, je 0,47 tief (unten 0,50), 2 cm dick, 3° nach vorn geneigt. Preisleiste 4 cm mit ESL-Schildern 8 × 4 cm. Holzblende oben z 1,80–2,05.
**Haushalt-Variante:** In den Modulen 9–10 (Toilettenpapier) entfällt der Boden z = 0,45, damit die Großpacks stehen können. *Annahme.*

**Gelbes Tray `RM_Tray_W`**: offene Schale 30 × 40 × 12 mit hochgezogener Rückwand 25 cm, Pappe gelb #FFD200, Seiten mit rotem Rand #D52B1E. Für 6–8 Reinigerflaschen. *Nach Regalfoto.*
**Rotes Tray `RM_Tray_Pet`**: offene Schale 40 × 30 × 8, rot #D52B1E mit blauem Schild vorn (Schrift „COSHIRA“). Für Katzenfutter-Dosen.

---

## 3. Produkte

Spalten: **Name im Spiel** | erkennbares Vorbild (nur zur Orientierung, nicht ins Modell schreiben) | Form und Maß (B × T × H in cm) | Design.

### 3.1 Reiniger und Spülen
| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **W6 WC-Reiniger Blau**, 1 l | Discounter-Eigenmarke WC-Gel | Entenhals-Flasche: Körper 9 × 6 × 22, schräger Hals 6 cm lang nach vorn geneigt (35°), Kappe rot | Flasche dunkelblau #1F4FA8, Etikett weiß mit rot-gelbem Logo „W6“ (gelbe Fläche #FFD200, rote Schrift #D52B1E). Sorten: Grün #3BA34A, Gelb #F6D000, Orange #F28C00. Im gelben Tray. |
| **W6 Allzweckreiniger Active Orange**, 1 l | Discounter-Eigenmarke | Flasche 9 × 6 × 26, Drehverschluss | Durchscheinend orange #F28C00, Etikett mit W6-Logo, Orangenscheibe. Sorte Zitrone: gelb, Bergfrische: grün. |
| **W6 Glasreiniger**, 1 l | Discounter-Eigenmarke | Sprühflasche 10 × 6 × 28, Sprühkopf weiß mit Abzug (Box 3 × 6 × 8) | Durchscheinend blau #2B8FD6, Etikett W6-Logo, weißer Glanzstern. Im gelben Tray. |
| **W6 Geschirr-Tabs Classic**, 60 Stück Family-Pack | Discounter-Eigenmarke Spülmaschinen-Tabs | Karton 25 × 12 × 15, liegend | Gelb #FFD200 unten, oben blaues Band #1F4FA8 mit weißer Schrift „Family-Pack 60x“. Großes W6-Logo (rot auf gelb) links, „CLASSIC“ blau. Bild: Tab (Quader weiß-blau-rot). |
| **PRALL Spülmittel Kraftgel**, 500 ml ° | bekannte Spülmittel-Marke | Flasche 7 × 4,5 × 23, Push-Pull-Deckel | Durchscheinend dunkelblau #1F3FA8, rotes Logo-Oval „Prall“, Zitrone-Variante grün. |
| **CILLY BÄNG Kraftreiniger** ° | bekannte Fettreiniger-Marke | Sprühflasche 10 × 6 × 28 | Weiß mit rotem Kopf und orangem Explosions-Stern. |
| **DANKLORA Hygiene-Reiniger** ° | bekannte Chlorreiniger-Marke | Flasche 10 × 7 × 27 | Weiß mit blauem Etikett #1E4FA0. |

### 3.2 Waschmittel
| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **FORMEL Vollwaschmittel Ultra Plus**, Pulver 30 WL | Discounter-Eigenmarke Waschpulver | Standbeutel mit Griff 25 × 9 × 32 | Grün #6CB33F mit hellem Licht-Strahl oben, große rote Schrift „FORMEL“ #D52B1E mit weißem Rand, darunter blau „ULTRA PLUS“ #1F4FA8. Rechts unten blaues Feld „30“. |
| **FORMEL Color Waschmittel flüssig XXL**, 5 l | Discounter-Eigenmarke Flüssigwaschmittel | Kanister 28 × 14 × 30 mit Griff, Deckel blau Ø 7 | Weiß #F5F5F5, Etikett mit blauem Berg-Hintergrund #2B6FC0, rote Schrift „FORMEL“, gelber Sticker „XXL“ #FFD200. Sorte Vollwaschmittel: grünes Band. |
| **FORMEL Tabs Aktiv** ° | Discounter-Eigenmarke Waschtabs | Karton 20 × 10 × 18 | Grün-weiß, rotes Logo, Bild Tab. |
| **ARIELLE Pulver Klassik** ° | bekannte Waschmittel-Marke | Karton 28 × 10 × 30, Griff oben | Grün #00843D mit dunkelgrünem Kreis-Logo und weißer Schrift. |
| **LENORA Weichspüler Aprilfrisch** ° | bekannte Weichspüler-Marke | Flasche 12 × 8 × 28, Deckel blau | Durchscheinend hellblau #7FB8E6, Blumen-Etikett. |

### 3.3 Papier, Folien, Müllbeutel
| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **FLORALIS Toilettenpapier Supersoft**, 10 × 180 Blatt 4-lagig | Discounter-Eigenmarke | Folienpack 56 × 11,5 × 20 (*Schätzung*): 10 Rollen (Rolle Ø 11 × 10) stehend, 2 Lagen à 5 in einer Reihe | Folie weiß mit rosa Band #E7A1B8, Schreibschrift „Floralis“ in Blau, weiße Schrift „supersoft“ auf rosa. Rollen weiß. Sorte Recycling: graues Band #9AA0A6. |
| **FLORALIS Küchentücher**, 4 × 64 Blatt | Discounter-Eigenmarke Küchenrolle | Folienpack 4 Rollen (Ø 12 × 23) als 2 × 2 (24 × 24 × 23) | Folie weiß mit blauem Band #1F4FA8, Schreibschrift „Floralis“. |
| **AROMIA Alufolie**, 30 m | Discounter-Eigenmarke | Karton 31 × 5 × 5, liegend | Silber #C8CCD0 mit blauem Band und weißer Schrift „Aluminiumfolie“, rotes Logo-Oval links „Aromia“. Sorte Frischhaltefolie: grünes Band, Backpapier: braun. |
| **VELA Müllbeutel 25 l mit Griff** | Discounter-Eigenmarke | Rolle in Banderole Ø 6 × 26 | Rolle orange #F28C00 (Folie), Banderole orange mit blauem Oval-Logo „vela“ #1F4FA8 und blauer Schrift „Müllbeutel mit Griff“. Sorte 60 l: blau, 120 l: schwarz-grau. |

### 3.4 Tiernahrung
| Name | Vorbild-Typ | Form / Maß | Design |
|---|---|---|---|
| **COSHIRA Feinste Stückchen in Sauce**, Dose 400 g | Discounter-Eigenmarke Katzenfutter | Dose Ø 7,3 × 11 | Etikett je Sorte: Huhn gelb #F6C600, Rind rot #C8102E, Thunfisch blau #2B6FC0. Oben blaues Band mit weißer Schrift „COSHIRA“, Bild: Katzenkopf (weißer Kreis mit Ohren-Dreiecken) und Fleischstücke. Im roten Tray. |
| **COSHIRA Katzenstreu**, 10 l | Discounter-Eigenmarke | Beutel 30 × 12 × 45 mit Griffloch | Blau #2B6FC0, oben weiß „COSHIRA“, Bild: liegende weiße Katze, gelbes Feld „Katzenstreu“. Sorte Natur klumpend: grünes Band. |
| **FELIKS Häppchen in Gelee**, 12 × 85 g ° | bekannte Katzenfutter-Marke | Karton 20 × 10 × 12 | Schwarz-weiße Comic-Katze auf violettem Grund #6C3A8C. |
| **BELLOSO Hunde-Alleinfutter**, 4 kg | Discounter-Eigenmarke Trockenfutter | Sack 30 × 12 × 50 | Grün #1E7A3A, weiße Schrift „Belloso“, Hundekopf als braune Form. |
| **BONSO Leckerle** ° | bekannte Hundesnacks | Beutel 15 × 5 × 22 | Rot-gelb. |

---

## 4. Regalbelegung

Gondel 08 O, Front bei x = 35,4. Module zählen von y = 12,6 an (Modul 1 = y 12,6–13,85). Produkte bis 2 cm hinter der Bodenkante, Reihen nach hinten auffüllen. Abstand zwischen Produkten 1 cm, zwischen Sorten 3 cm.

| Boden (z) | Mod. 1–2 | Mod. 3 | Mod. 4–5 | Mod. 6 | Mod. 7–8 | Mod. 9–10 | Mod. 11 |
|---|---|---|---|---|---|---|---|
| 1,50 | CILLY BÄNG, DANKLORA | PRALL Spülmittel | LENORA | FORMEL Tabs | AROMIA Folien (3 Sorten) | FLORALIS Küchentücher | BONSO Leckerle, FELIKS |
| 1,15 | W6 Allzweck (3 Sorten) in gelben Trays | W6 Glasreiniger in Tray | ARIELLE | W6 Geschirr-Tabs | VELA Müllbeutel (3 Größen) | FLORALIS Küchentücher | COSHIRA Dosen in roten Trays |
| 0,80 | W6 WC-Reiniger (4 Sorten) in gelben Trays | W6 Geschirr-Tabs | FORMEL Pulver | FORMEL Pulver | VELA Müllbeutel | FLORALIS Toilettenpapier (Boden fehlt bis 0,12) | COSHIRA Dosen |
| 0,45 | W6 WC-Reiniger Nachschub-Trays | PRALL Spülmittel | FORMEL Kanister 5 l | FORMEL Kanister 5 l | Umkartons | – | BELLOSO Sack |
| 0,12 | Umkartons W6 | Umkartons | FORMEL Kanister 2-fach | ARIELLE Karton 2-fach | Umkartons | FLORALIS Toilettenpapier Großpacks, 2 hoch | COSHIRA Katzenstreu liegend 2-fach |

Füllgrad: 85 % voll, 15 % zufällig leer. Zufalls-Drehung ±3° um Z.

---

## 5. Material-Kurzliste

| Material | Farbe | Hinweis |
|---|---|---|
| `MAT_W6_Yellow` | #FFD200 | Trays und Logo-Fläche der Reiniger-Eigenmarke |
| `MAT_W6_Red` | #D52B1E | Logo-Schrift, Tray-Rand |
| `MAT_Detergent_Green` | #6CB33F | Waschpulver-Beutel |
| `MAT_Canister_White` | #F5F5F5 | Rough 0.35 |
| `MAT_Shrink` | farblos | Transmission 0.85, Rough 0.2 (Rollen-Packs) |
| `MAT_Paper_Roll` | #FAFAF7 | Rough 0.9 |

---

## 6. Abnahme
- [ ] Skript läuft fehlerfrei, alle Produkte sind Linked Duplicates ihrer Vorlage.
- [ ] Kein echter Markenname, kein echtes Logo, keine Fotos. Nur die Namen aus dieser Datei.
- [ ] Reiniger in gelben Trays, Katzenfutter in roten Trays.
- [ ] Kanister, Katzenstreu und Toilettenpapier-Großpacks unten. WC-Reiniger haben den schrägen Hals.
- [ ] Polygonzahl der Abteilung unter 200.000.
