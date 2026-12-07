# SPARFIX-Markt in Godot begehbar machen – Anleitung zum Nachklicken

Diese Anleitung ist für dich zum Selbermachen: Du gehst sie von oben nach unten durch. Menü- und Buttonnamen stehen auf **Englisch**, so wie sie in Blender und Godot angezeigt werden. Skripte, die du brauchst, stehen direkt im Text zum Kopieren.

**Was am Ende herauskommt:** Du läufst mit W A S D und Maus durch den Markt wie in einem Spiel. Das Licht ist gebacken (sieht gut aus, kostet beim Laufen fast nichts). Wände, Regale und Kassen sind fest.

**Versionen (Stand 07.12.2026):** Godot **4.7.2** ist die neueste stabile Version. Godot 4.8 ist noch nicht fertig (Release Candidate), dort können Menüs anders heißen. Der Blender-Exportdialog ist nach dem Handbuch von Blender 5.3 beschrieben.

**Merkhilfe Koordinaten:** Ein Punkt (x, y, z) in Blender liegt in Godot bei **(x, z, −y)**. Grund: In Blender zeigt Z nach oben, in Godot Y. 1 Einheit = 1 Meter in beiden Programmen.

**[Annahme]** steht überall dort, wo etwas nicht durch die Handbücher belegt ist (Startwerte, Erfahrungswerte).

**Dauer:** grob 2–3 Stunden beim ersten Mal, Backen nicht mitgerechnet. [Annahme]

---

## Teil A – Blender: Szene vorbereiten

### A1. Mit einer Kopie arbeiten
1. Deine Markt-Datei in Blender öffnen.
2. `File > Save As…` → Dateiname `sparfix_godot.blend` → **Save As**.
3. Ab jetzt nur noch in dieser Kopie arbeiten. Das Original bleibt unberührt.

### A2. Maßstab prüfen
1. Rechts im `Properties`-Fenster das Symbol **Scene** anklicken (Kegel mit Kugeln).
2. Bereich `Units` aufklappen:
   - `Unit System`: **Metric**
   - `Unit Scale`: **1.000**
   - `Length`: **Meters**
3. Probe: ein Regalmodul anklicken, im 3D-Fenster **N** drücken → Reiter `Item` → `Dimensions`. Ein Gondelmodul muss ca. **1,25 m × 1,0 m** zeigen.

### A3. Maßstab und Drehung festschreiben („Apply“)
Godot mag Objekte, deren Maßstab genau 1 ist.
1. **Einzelstücke** (Boden, Wände, Decke, Glasfront): Objekt anklicken → `Object > Apply > All Transforms` (oder **Strg+A** → `All Transforms`).
2. **Linked Duplicates** (mehrere Objekte teilen sich ein Mesh, z. B. alle gleichen Regale oder Produkte): Hier **kein** Apply. Blender verweigert das bei geteilten Meshes oder löst die Verknüpfung. Diese Objekte nur verschieben und drehen, Maßstab bei **1,0** lassen.
   - Hat so ein Objekt einen Maßstab ≠ 1 (im `N`-Panel unter `Scale` zu sehen): Ein Exemplar anklicken → **Tab** (`Edit Mode`) → **A** (alles wählen) → **S** und auf die richtige Größe skalieren → **Tab** zurück → bei `Scale` wieder 1 / 1 / 1 eintragen. Das ändert alle verknüpften Exemplare mit.
3. **Nie negativen Maßstab** (z. B. Scale X = −1 zum Spiegeln). Stattdessen das Objekt um 180° drehen oder einen `Mirror`-Modifier nehmen.

### A4. Gleiche Dinge als Linked Duplicates
Gleiche Regale, Truhen, Produkte immer mit **Alt+D** kopieren (Linked Duplicate), nicht mit Shift+D. Dann speichert die Exportdatei das Mesh nur einmal, und Godot zeichnet gleiche Teile mit gleichem Material gebündelt. Das macht den größten Teil der Leistung aus.
- Prüfen: Objekt anklicken → `Properties` → Reiter **Object Data** (grünes Dreieck). Steht neben dem Mesh-Namen eine Zahl (z. B. „12“), teilen sich 12 Objekte dieses Mesh.
- Hast du Collection-Instanzen (ein Empty, das eine ganze Collection zeigt) und sie fehlen später in Godot: in der Kopie alle diese Empties wählen → `Object > Apply > Make Instances Real`. [Annahme] Normalerweise löst der Exporter sie selbst auf.

### A5. Schrift und Kurven in Meshes umwandeln
Der Export nimmt nur echte Meshes mit. Text-Objekte (Schilder) und Kurven fehlen sonst.
1. Im `Outliner` (oben rechts) Text-Objekte suchen (Symbol „a“).
2. Alle wählen → `Object > Convert > Mesh`.
3. Besser auf Dauer: Schrift als Bild ins Etikett malen (wie in den Produktdateien beschrieben). Das spart viele Dreiecke.

### A6. Materialien exporttauglich machen
Der Export versteht nur den Knoten **Principled BSDF** mit Bild-Texturen. Übernommen werden: `Base Color`, `Metallic`, `Roughness`, `Normal` (über einen `Normal Map`-Knoten), `Emission`, `Alpha`.
1. Oben auf den Reiter **Shading** wechseln und jedes Material kurz ansehen.
2. Steckt ein prozeduraler Knoten drin (`Noise Texture`, `Voronoi Texture`, `Wave Texture`, `Color Ramp` …), kommt er in Godot **nicht** an (Fläche wird einfarbig oder rosa). Entweder ein Bild stattdessen nehmen oder backen:
   - `Render Properties` (Kamera-Rückseite-Symbol) → `Render Engine`: **Cycles**
   - im Shader-Editor `Add > Texture > Image Texture` → **New** → 1024 × 1024 → Knoten **nicht** verbinden, aber anklicken (aktiv)
   - Objekt wählen → `Render Properties` → `Bake` → `Bake Type`: **Diffuse**, bei `Contributions` nur **Color** → **Bake**
   - Bild speichern: im `Image Editor` → `Image > Save As…`
   - Bild-Knoten an `Base Color` hängen, prozedurale Knoten löschen.
3. **Normal Map:** Bild-Knoten → `Color Space`: **Non-Color** → in einen `Normal Map`-Knoten (`Add > Vector > Normal Map`) → dessen `Normal` an `Normal` des Principled BSDF.
4. **Glas** (Kühltüren, Windfang): eigenes Material, `Alpha` ca. 0,25, `Roughness` ca. 0,05. So wenige Glasflächen wie möglich (Transparenz kostet Leistung und kann falsch sortiert aussehen).
5. **Leuchtbalken** (LED-Linien): Principled BSDF → `Emission Color` weiß, `Emission Strength` ca. 5. [Annahme]
6. **Rückseiten:** Im Material-Reiter (`Properties` → rote Kugel) → `Settings` → `Backface Culling`: **aus** lassen bei Wänden, Schildern und allem Dünnen. Ist es an, sieht man die Fläche in Godot nur von vorn.
7. **Normalen geradeziehen** (verhindert unsichtbare oder schwarze Flächen): Objekt wählen → **Tab** → **A** → `Mesh > Normals > Recalculate Outside` → **Tab**. Für alle Objekte auf einmal: alle wählen, dann **Tab** (Multi-Edit).

### A7. Texturgrößen begrenzen
Zu große Bilder machen den Grafikspeicher voll, zu kleine sehen matschig aus.

| Was | Größe |
|---|---|
| Boden, Wände (Kachelmuster) | 1024 oder 2048 px |
| Produkt-Etikett, Schild | 256–1024 px (Schrift aus ca. 1 m lesbar) |
| Kleine Ware | 256 px |

[Annahme] Erfahrungswerte.
- Verkleinern: oben Reiter **UV Editing** oder ein `Image Editor`-Fenster → Bild auswählen → `Image > Resize` → Größe eintragen → **OK** → `Image > Save`.
- Nur **PNG** oder **JPEG** verwenden.
- Tipp für die Leistung: Viele kleine Etiketten einer Abteilung auf **ein** gemeinsames Bild legen (Atlas) und ein Material nutzen.

### A8. Dreiecke sparen
1. Anzeige einschalten: im 3D-Fenster oben rechts `Viewport Overlays` (zwei Kreise) → **Statistics** an. Oben links stehen dann Dreiecke (`Triangles`).
2. Ziel: unter 3 Mio. Dreiecke für den ganzen Markt.
3. Zylinder (Dosen, Flaschen) mit 12 Segmenten. Flächen, die nie jemand sieht (Unterseiten, Rückseiten an der Wand), löschen.

### A9. Kollision vorbereiten (damit man nicht durch Wände läuft)
Godot macht aus Objekten mit bestimmten Namens-Endungen automatisch feste Körper:
- **`-col`** am Namensende: Das Objekt bleibt sichtbar **und** wird genau in seiner Form fest. Gut für Boden, Wände, Glasfront (Türöffnungen bleiben dabei offen).
- **`-colonly`** am Namensende: Das Objekt wird unsichtbar und ist **nur** Kollision. Gut für einfache Ersatz-Boxen um Möbel.

**Schritt 1 – Boden und Wände:** Im `Outliner` Boden, jede Wand, Glasfront und Windfang-Glas doppelt anklicken und an den Namen **`-col`** anhängen, z. B. `Wand_Nord-col`.
- Achtung: Endet ein Name auf `.001` (Blender-Kopie), steht die Endung nicht mehr am Schluss. Den `.001`-Teil entfernen.

**Schritt 2 – Möbel als Boxen:** Statt jedes Regal genau zu berechnen, bekommt jedes Möbel eine unsichtbare Box. Das geht mit diesem Skript:
1. Oben auf den Reiter **Scripting** wechseln.
2. Im Textfenster **New** klicken.
3. Folgendes Skript einfügen:

```python
# SPARFIX: Kollisionsboxen fuer alle ausgewaehlten Mesh-Objekte anlegen.
# Erzeugt je Objekt eine Box "KOL_<Name>-colonly" in der Collection GODOT_KOLLISION.
import bpy
from mathutils import Vector

MIN_DICKE = 0.1  # m, so duenn darf eine Box hoechstens werden

szene = bpy.context.scene
col = bpy.data.collections.get("GODOT_KOLLISION")
if col is None:
    col = bpy.data.collections.new("GODOT_KOLLISION")
    szene.collection.children.link(col)

auswahl = [o for o in bpy.context.selected_objects if o.type == 'MESH' and not o.name.startswith("KOL_")]
anzahl = 0
for o in auswahl:
    ecken = [o.matrix_world @ Vector(c) for c in o.bound_box]
    mn = Vector((min(p.x for p in ecken), min(p.y for p in ecken), min(p.z for p in ecken)))
    mx = Vector((max(p.x for p in ecken), max(p.y for p in ecken), max(p.z for p in ecken)))
    for i in range(3):
        if mx[i] - mn[i] < MIN_DICKE:
            mitte = (mx[i] + mn[i]) / 2
            mn[i] = mitte - MIN_DICKE / 2
            mx[i] = mitte + MIN_DICKE / 2
    mitte = (mn + mx) / 2
    h = (mx - mn) / 2
    verts = [(-h.x, -h.y, -h.z), (h.x, -h.y, -h.z), (h.x, h.y, -h.z), (-h.x, h.y, -h.z),
             (-h.x, -h.y, h.z), (h.x, -h.y, h.z), (h.x, h.y, h.z), (-h.x, h.y, h.z)]
    faces = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    name = "KOL_" + o.name.replace(".", "_") + "-colonly"
    alt = bpy.data.objects.get(name)
    if alt is not None:
        bpy.data.objects.remove(alt, do_unlink=True)
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    box = bpy.data.objects.new(name, me)
    box.location = mitte
    box.display_type = 'WIRE'
    col.objects.link(box)
    anzahl += 1

print("Kollisionsboxen angelegt:", anzahl)
```

4. Im `Outliner` die Möbel auswählen, die fest sein sollen: Regale, Gondeln, Kopfregale, Kühlwand, Kühlinsel, Tiefkühlschränke, Kassen, Aktionsblöcke, Paletten, Truhen, Backstation, Pfandautomat. Tipp: Rechtsklick auf eine Collection → **Select Objects** wählt alles darin. Mit **Strg+Klick** weitere dazu.
   - **Nicht** auswählen: Produkte, Boden, Wände (haben schon `-col`), Lampen, Hängeschilder.
5. Im Textfenster **Run Script** (Dreieck-Symbol) klicken oder **Alt+P**.
6. Im `Outliner` erscheint die Collection `GODOT_KOLLISION` mit Drahtgitter-Boxen. Die Zahl steht unter `Window > Toggle System Console`.
7. Kontrolle: Durchlass-Gänge müssen frei sein. Ragt eine Box in einen Gang (z. B. weil ein Objekt schräg steht), die Box im `Edit Mode` kleiner machen. Die Boxen gehen immer entlang der Achsen; für schräg stehende Möbel ist das zu groß.
8. Skript nochmal laufen lassen ist okay: alte Boxen gleichen Namens werden ersetzt.

### A10. Lichter und Kameras
Nicht aus Blender exportieren. Das Licht setzt du in Godot neu (Teil F). Godot rät selbst dazu, weil Blender-Lichter dort zu hell oder zu dunkel ankommen.

### A11. Speichern
**Strg+S**.

---

## Teil B – Blender: Exportieren

Du exportierst **zwei** Dateien:
- `sparfix_bau.glb`: Gebäude, Möbel, Kollisionsboxen. Bekommt in Godot gebackenes Licht.
- `sparfix_waren.glb`: alle Produkte. Bekommt kein eigenes gebackenes Licht (spart viel Backzeit).

Lege dafür einen Ordner an, z. B. `Dokumente\sparfix_export`.

### B1. Erste Datei: Bau
1. Im 3D-Fenster **Alt+A** (nichts ausgewählt).
2. Im `Outliner` alle Gebäude- und Möbel-Collections und `GODOT_KOLLISION` wählen: Rechtsklick → **Select Objects** auf jede (mit Strg dazu). Keine Produkte.
3. `File > Export > glTF 2.0 (.glb/.gltf)`.
4. Rechts im Dialog einstellen (Bereiche aufklappen):

| Bereich | Einstellung |
|---|---|
| `Format` | **glTF Binary (.glb)** |
| `Include` | `Selected Objects` **an**; `Visible Objects`, `Renderable Objects`, `Active Collection` aus; `Custom Properties` aus; `Cameras` aus; `Punctual Lights` **aus** |
| `Transform` | `+Y Up` **an** |
| `Data` → `Scene Graph` | `Geometry Nodes Instances` aus; `GPU Instances` **aus**; `Flatten Object Hierarchy` aus |
| `Data` → `Mesh` | `Apply Modifiers` **an**; `UVs` an; `Normals` an; `Tangents` **an**; `Loose Edges` aus; `Loose Points` aus |
| `Data` → `Material` | `Materials`: **Export**; `Images`: **Automatic** |
| `Data` → `Shape Keys`, `Armature`, `Skinning` | aus |
| `Data` → `Compression` (Draco) | **aus** [Annahme: Godot liest Draco nicht sicher] |
| `Animation` | aus |
| ganz oben | `Remember Export Settings` **an** (merkt sich alles) |

5. Unten Dateiname `sparfix_bau.glb` → **Export glTF 2.0**.

### B2. Zweite Datei: Waren
1. **Alt+A**.
2. Im `Outliner` nur die Produkt-Collections wählen (Rechtsklick → **Select Objects**).
3. `File > Export > glTF 2.0 (.glb/.gltf)` → Einstellungen sind gespeichert, nur prüfen, dass `Selected Objects` an ist.
4. Dateiname `sparfix_waren.glb` → **Export glTF 2.0**.

### B3. Später neu exportieren
Immer **denselben Dateinamen** überschreiben. Godot merkt die Änderung und lädt neu.

---

## Teil C – Godot installieren und Projekt anlegen

### C1. Grafiktreiber
Vorher den neuesten Treiber für die **Intel Arc B580** von der Intel-Seite installieren (Intel Arc Control / Intel Graphics Software).

### C2. Godot herunterladen
1. Auf der offiziellen Godot-Seite (godotengine.org) → **Download** → **Windows**.
2. Die **normale** Version „Godot Engine“ nehmen, **nicht** „.NET“ (wir schreiben in GDScript).
3. Die ZIP entpacken, z. B. nach `C:\Godot\`. Es gibt keinen Installer.
4. `Godot_v4.7.2-stable_win64.exe` starten. (Optional: Rechtsklick → **An Start anheften**.)

### C3. Projekt anlegen
1. Im Projekt-Manager **Create** klicken.
2. `Project Name`: **sparfix-begehbar**.
3. `Project Path`: Ordner wählen, z. B. `Dokumente\Godot\sparfix-begehbar` (**Create Folder** anhaken).
4. `Renderer`: **Forward+**.
5. **Create & Edit**. Der Editor öffnet sich.

### C4. Rendermethode für die Intel Arc
- **Forward+ mit Vulkan** (Standard) behalten. Nur Forward+ bündelt gleiche Meshes automatisch und kann TAA. Lightmaps backen kann Forward+ (und Mobile).
- Nicht **Compatibility** nehmen (Lightmaps nur eingeschränkt, kein TAA/FXAA/SMAA) und nicht **Mobile** (kein SSAO).
- **Wenn der Editor zäh ist** (Menüs langsam, Tooltips verschwinden – für die Arc B580 in Foren ab Godot 4.4 gemeldet):
  1. `Project > Project Settings…`
  2. oben rechts **Advanced Settings** einschalten
  3. links `Rendering > Rendering Device`
  4. `Driver.windows`: **d3d12**
  5. **Save & Restart**
  - [Annahme] Ob das beim Arc hilft, ist nicht belegt. Beides ausprobieren und das Schnellere behalten.

### C5. Ordner im Projekt
Unten links im Dock `FileSystem`:
1. Rechtsklick auf `res://` → **Create New > Folder…** → `modelle` → **OK**.
2. Genauso `scenes` und `scripts`.

### C6. Modelle ins Projekt holen
1. Im Windows-Explorer `sparfix_bau.glb` und `sparfix_waren.glb` markieren.
2. Auf den Ordner `modelle` im `FileSystem`-Dock ziehen.
3. Godot importiert (unten Fortschrittsbalken). Beim ersten Mal dauert es.

---

## Teil D – Godot: Import-Einstellungen

### D1. Bau-Datei
1. Im `FileSystem` `sparfix_bau.glb` **einmal** anklicken.
2. Oben links neben `Scene` den Reiter **Import** öffnen.
3. Einstellen:
   - `Meshes > Ensure Tangents`: an
   - `Meshes > Generate LODs`: an
   - `Meshes > Create Shadow Meshes`: an
   - `Meshes > Light Baking`: **Static Lightmaps (VoxelGI/SDFGI/LightmapGI)**
   - `Meshes > Lightmap Texel Size`: **0.4** (zum Testen; später 0.2 für schöneres Licht – kleiner = schärfer, dauert länger)
   - `glTF > Embedded Texture Handling`: **Extract Textures**
4. Unten **Reimport** klicken. Beim ersten Mal dauert das (Godot rechnet eine zweite UV-Karte für das Licht).

### D2. Waren-Datei
1. `sparfix_waren.glb` anklicken → Reiter **Import**.
2. Einstellen:
   - `Meshes > Generate LODs`: an
   - `Meshes > Light Baking`: **Dynamic** (Waren bekommen das gebackene Licht trotzdem über Licht-Sonden)
   - `glTF > Embedded Texture Handling`: **Extract Textures**
3. **Reimport**.

### D3. Kollision prüfen
1. `sparfix_bau.glb` **doppelt** anklicken → Fenster **Advanced Import Settings** öffnet sich.
2. Links im Baum: Bei Wänden/Boden (`-col`) muss unter dem Mesh ein `StaticBody3D` hängen. Bei den `KOL_…`-Boxen steht nur `StaticBody3D` mit `CollisionShape3D` (kein sichtbares Mesh).
3. Fehlt das: Name endet nicht genau auf `-col` bzw. `-colonly` → in Blender korrigieren (A9), neu exportieren.
4. Fenster mit **Close** schließen.

### D4. Wichtig
In der importierten `.glb` selbst **nichts** ändern. Beim nächsten Export wäre es weg. Alles Weitere passiert in der Szene `markt.tscn` (Teil F).

---

## Teil E – Godot: Spielfigur

### E1. Skript anlegen
1. Im `FileSystem` Rechtsklick auf `scripts` → **Create New > Script…**
2. `Inherits`: **CharacterBody3D**; `Template`: **Object: Empty**; `Path`: `res://scripts/player.gd` → **Create**.
3. Den gesamten Text im Skript-Editor löschen und das hier einfügen:

```gdscript
extends CharacterBody3D
## First-Person-Figur für den SPARFIX-Markt.
## Steuerung: W A S D oder Pfeiltasten, Maus schauen, Shift rennen,
## Esc Maus freigeben, Klick Maus wieder fangen, F11 Vollbild, F3 FPS-Anzeige.

@export var gehen := 2.0              # m/s (echtes Gehen ca. 1,4 m/s, wirkt im Spiel zu langsam)
@export var rennen := 4.0             # m/s
@export var maus_empfindlichkeit := 0.0025
@export var start_blick_grad := 90.0  # 90 = Blick nach -X (vom Windfang in den Frontgang)

@onready var kopf: Node3D = $Kopf
@onready var fps_anzeige: Label = $HUD/FPS

var schwerkraft: float = ProjectSettings.get_setting("physics/3d/default_gravity")


func _ready() -> void:
	_tasten_anlegen()
	rotation_degrees.y = start_blick_grad
	Input.mouse_mode = Input.MOUSE_MODE_CAPTURED


func _tasten_anlegen() -> void:
	# physical_keycode = Position der Taste, klappt darum auch mit deutscher Tastatur.
	var belegung := {
		"vor": [KEY_W, KEY_UP],
		"zurueck": [KEY_S, KEY_DOWN],
		"links": [KEY_A, KEY_LEFT],
		"rechts": [KEY_D, KEY_RIGHT],
		"rennen": [KEY_SHIFT],
		"vollbild": [KEY_F11],
		"fps": [KEY_F3],
	}
	for aktion in belegung:
		if not InputMap.has_action(aktion):
			InputMap.add_action(aktion)
			for taste in belegung[aktion]:
				var ev := InputEventKey.new()
				ev.physical_keycode = taste
				InputMap.action_add_event(aktion, ev)


func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventMouseMotion and Input.mouse_mode == Input.MOUSE_MODE_CAPTURED:
		rotate_y(-event.relative.x * maus_empfindlichkeit)
		kopf.rotate_x(-event.relative.y * maus_empfindlichkeit)
		kopf.rotation.x = clampf(kopf.rotation.x, deg_to_rad(-85.0), deg_to_rad(85.0))
	elif event.is_action_pressed("ui_cancel"):
		Input.mouse_mode = Input.MOUSE_MODE_VISIBLE
	elif event is InputEventMouseButton and event.pressed and Input.mouse_mode != Input.MOUSE_MODE_CAPTURED:
		Input.mouse_mode = Input.MOUSE_MODE_CAPTURED
	elif event.is_action_pressed("vollbild"):
		if DisplayServer.window_get_mode() == DisplayServer.WINDOW_MODE_FULLSCREEN:
			DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_WINDOWED)
		else:
			DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_FULLSCREEN)
	elif event.is_action_pressed("fps"):
		fps_anzeige.visible = not fps_anzeige.visible


func _process(_delta: float) -> void:
	if fps_anzeige.visible:
		fps_anzeige.text = "FPS: %d" % Engine.get_frames_per_second()


func _physics_process(delta: float) -> void:
	if not is_on_floor():
		velocity.y -= schwerkraft * delta

	var eingabe := Input.get_vector("links", "rechts", "vor", "zurueck")
	var richtung := (transform.basis * Vector3(eingabe.x, 0.0, eingabe.y)).normalized()
	var tempo := rennen if Input.is_action_pressed("rennen") else gehen

	if richtung != Vector3.ZERO:
		velocity.x = richtung.x * tempo
		velocity.z = richtung.z * tempo
	else:
		velocity.x = move_toward(velocity.x, 0.0, tempo)
		velocity.z = move_toward(velocity.z, 0.0, tempo)

	move_and_slide()
```

4. **Strg+S** zum Speichern.

### E2. Figur-Szene bauen
1. Oben `Scene > New Scene`.
2. Im Dock `Scene` (links oben) **Other Node** klicken → Suche `CharacterBody3D` → **Create**.
3. Den Knoten doppelt anklicken → umbenennen in **Player**.
4. Skript anhängen: `player.gd` aus dem `FileSystem` auf den Knoten **Player** ziehen.

**Kollisions-Kapsel:**
5. **Player** anklicken → **Strg+A** (Add Child Node) → `CollisionShape3D` → **Create**.
6. Im `Inspector` rechts: `Shape` → **[empty]** anklicken → **New CapsuleShape3D**.
7. Auf die Kapsel klicken (klappt auf) → `Radius`: **0.3**, `Height`: **1.8**.
8. Weiter unten `Transform > Position`: x **0**, y **0.9**, z **0** (Ursprung der Figur sind die Füße).

**Kopf und Kamera:**
9. **Player** anklicken → **Strg+A** → `Node3D` → **Create** → umbenennen in **Kopf**.
10. **Kopf** → `Transform > Position`: y **1.65** (Augenhöhe).
11. **Kopf** anklicken → **Strg+A** → `Camera3D` → **Create**.
12. **Camera3D** im `Inspector`: `Fov` **75**, `Near` **0.05**, `Current` **an**.

**FPS-Anzeige:**
13. **Player** anklicken → **Strg+A** → `CanvasLayer` → **Create** → umbenennen in **HUD**.
14. **HUD** anklicken → **Strg+A** → `Label` → **Create** → umbenennen in **FPS**.
15. **FPS** im `Inspector`: `Text` **FPS**; `Layout > Transform > Position` x **10**, y **10**; ganz oben `Visible` **aus** (das Auge im Szenenbaum ausschalten geht auch).

16. Die Namen müssen genau stimmen: `Player`, `Kopf`, `HUD`, `FPS` (das Skript sucht danach).
17. **Strg+S** → `res://scenes/player.tscn` → **Save**.

Fertiger Baum:
```
Player (CharacterBody3D, Skript player.gd)
├── CollisionShape3D   (Kapsel 0,3 / 1,8, Position y 0,9)
├── Kopf (Node3D)      (Position y 1,65)
│   └── Camera3D
└── HUD (CanvasLayer)
    └── FPS (Label)
```

---

## Teil F – Godot: Hauptszene „Markt“

### F1. Szene anlegen
1. `Scene > New Scene`.
2. Im Dock `Scene` **3D Scene** klicken → Knoten heißt `Node3D` → umbenennen in **Markt**.
3. **Strg+S** → `res://scenes/markt.tscn` → **Save**.

### F2. Modelle einsetzen
1. `sparfix_bau.glb` aus dem `FileSystem` auf den Knoten **Markt** ziehen. Es erscheint als Unterknoten.
2. Genauso `sparfix_waren.glb`.
3. Beide Positionen müssen 0 / 0 / 0 sein (`Inspector > Transform`).

### F3. Umgebung (Innenraum)
1. **Markt** anklicken → **Strg+A** → `WorldEnvironment` → **Create**.
2. `Inspector` → `Environment` → **[empty]** → **New Environment** → darauf klicken (klappt auf):
   - `Background > Mode`: **Custom Color**, `Color` dunkelgrau (z. B. `202020`)
   - `Ambient Light > Source`: **Color**, `Color` hellgrau, `Energy` **0.3** (nur Grundhelligkeit)
   - `Tonemap > Mode`: **AgX** (falls nicht da: **Filmic**), `Exposure` **1.0**
   - `SSAO > Enabled`: **an** (dunkle Kontaktschatten unter Regalen)
   - `Glow`, `SDFGI`: **aus**
   [Annahme] Startwerte, nach Gefühl nachstellen.

### F4. Deckenlichter mit Skript anlegen
Die Lichter (ca. 60 Stück) setzt ein Hilfsskript, das einmal im Editor läuft.
1. Im `FileSystem` Rechtsklick auf `scripts` → **Create New > Script…** → `Inherits`: **EditorScript** → `Path`: `res://scripts/lichter_anlegen.gd` → **Create**.
2. Alles löschen und einfügen:

```gdscript
@tool
extends EditorScript
## Legt Deckenlichter nach Grundriss V4 an. Vorher markt.tscn öffnen,
## dann im Skript-Editor File > Run (Strg+Umschalt+X).
## Koordinaten in Blender-Werten (x, y), Umrechnung nach Godot: (x, Höhe, -y).

const AUSSCHNITT := false     # true, wenn nur der vordere Teil (bis y 15,4) gebaut ist
const HOEHE := 4.2            # Lichthöhe in Godot (Decke 4,5 m, LED-Linie 4,4 m)
const LINIEN_Y := [2.05, 7.2, 10.8, 14.4, 18.05]   # LED-Linien in x-Richtung
const AUSGANG_Y := [5.0, 9.0, 13.0, 17.0]          # Linie über dem Ausgangsgang, x 41,4
const KASSEN_Y := [6.8, 9.8, 12.8, 15.8, 18.8]     # über jeder Kasse, x 38,0


func _run() -> void:
	var markt := get_scene()
	if markt == null:
		push_error("Erst scenes/markt.tscn öffnen.")
		return

	var licht := markt.get_node_or_null("Licht")
	if licht == null:
		licht = Node3D.new()
		licht.name = "Licht"
		markt.add_child(licht)
		licht.owner = markt
	for alt in licht.get_children():
		alt.free()

	var punkte: Array[Vector3] = []
	for by in LINIEN_Y:
		if AUSSCHNITT and by > 15.4:
			continue
		var bx := 2.0
		while bx <= 34.01:
			punkte.append(Vector3(bx, HOEHE, -by))
			bx += 4.0
	for by in AUSGANG_Y:
		if not (AUSSCHNITT and by > 15.4):
			punkte.append(Vector3(41.4, HOEHE, -by))
	for by in KASSEN_Y:
		if not (AUSSCHNITT and by > 15.4):
			punkte.append(Vector3(38.0, HOEHE, -by))

	var nr := 0
	for p in punkte:
		var l := OmniLight3D.new()
		l.name = "Deckenlicht_%02d" % nr
		l.position = p
		l.omni_range = 6.0
		l.light_energy = 1.0
		l.light_color = Color("f4f7ff")
		l.shadow_enabled = false
		l.light_bake_mode = Light3D.BAKE_STATIC
		licht.add_child(l)
		l.owner = markt
		nr += 1
	print("Deckenlichter angelegt: ", nr)
```

3. **Strg+S**.
4. Oben im Editor zur Szene `markt.tscn` wechseln (Reiter über der 3D-Ansicht), dann zurück in den Skript-Editor (oben **Script**).
5. Im Skript-Editor `File > Run` (oder **Strg+Umschalt+X**).
6. Unten im `Output` steht „Deckenlichter angelegt: …“. In der Szene gibt es jetzt den Knoten **Licht** mit den Lampen.
7. Szene speichern (**Strg+S** in der 3D-Ansicht).
- Stimmen die Lampen nicht mit deinen Leuchtbalken überein (z. B. andere Grundriss-Version): Zahlen oben im Skript anpassen und nochmal laufen lassen; alte Lampen werden dabei ersetzt.
- Lichtwerte sind [Annahme] Startwerte. Zu dunkel → `light_energy` höher oder Lampen dichter.

### F5. Licht-Backen-Knoten
1. **Markt** anklicken → **Strg+A** → `LightmapGI` → **Create**.
2. Einstellungen in Teil G.

### F6. Verdeckungs-Knoten
1. **Markt** anklicken → **Strg+A** → `OccluderInstance3D` → **Create**.
2. Backen in Teil H2.

### F7. Spielfigur einsetzen
1. `player.tscn` aus dem `FileSystem` auf **Markt** ziehen.
2. **Player** anklicken → `Transform > Position`: x **36.7**, y **0.05**, z **−2.3** (= im Windfang; in Blender (36,7 / 2,3 / 0)).
3. Blickrichtung macht das Skript (`start_blick_grad` = 90 im `Inspector`).
4. Hast du die **AUSSCHNITT**-Variante oder einen anderen Grundriss: Player an eine freie Stelle im Gang setzen (Y bleibt 0.05).

### F8. Als Startszene setzen und testen
1. **Strg+S**.
2. Oben rechts **Run Project** (▶) oder **F5**. Beim ersten Mal fragt Godot nach der Hauptszene → **Select Current**.
3. Laufen mit W A S D, schauen mit der Maus. **Esc** gibt die Maus frei, Fenster schließen beendet.

---

## Teil G – Licht backen

### G1. Einstellungen
**LightmapGI** anklicken, im `Inspector`:
- `Quality`: **Low** zum Testen, später **High**
- `Bounces`: **3**
- `Directional`: **an**
- `Interior`: **an**
- `Environment > Mode`: **Disabled** (reiner Innenraum, verhindert Lichtlecks)
- `Use Denoiser`: **an**
- `Max Texture Size`: **16384** lassen

### G2. Backen
1. **LightmapGI** angeklickt lassen.
2. Oben über der 3D-Ansicht **Bake Lightmaps** klicken.
3. Speicherort bestätigen (z. B. `res://modelle/markt.lmbake`) → **Save**.
4. Warten. Godot backt auf der Grafikkarte, das kann Minuten dauern.
5. Mit **F5** ansehen.

### G3. Regeln
- **Absturz oder Fehlermeldung beim Backen:** In D1 `Lightmap Texel Size` auf **0.5** → **Reimport** → neu backen.
- **Nach jedem neuen Export aus Blender:** Godot importiert neu, danach **neu backen**.
- **Lampen ändern** (Position, Farbe, Stärke): danach neu backen.
- Eine Lampe weglassen: im `Inspector` `Bake Mode` auf **Disabled**. Nur ausblenden reicht nicht, sie wird trotzdem gebacken.
- **Glanz** auf Boden und Kühltüren: optional `Strg+A` → `ReflectionProbe` je Gang, `Size` auf Ganggröße. Gebackenes Licht spiegelt nicht.

---

## Teil H – Bildqualität und Leistung

Alles unter `Project > Project Settings…`, oben rechts **Advanced Settings** einschalten. Links den Pfad aufklappen, rechts den Wert setzen. Am Ende **Close**.

### H1. Kanten und Schärfe
- `Rendering > Anti Aliasing > Quality > MSAA 3D`: **4x** (nicht mit `MSAA 2D` verwechseln). Glättet Regalkanten ohne Unschärfe.
- Flimmert es noch: `Rendering > Anti Aliasing > Quality > Screen Space AA`: **SMAA**.
- `Use TAA` aus lassen. [Annahme] TAA kann kleine Etikettenschrift beim Gehen unscharf machen – ausprobieren.
- `Rendering > Textures > Default Filters > Anisotropic Filtering Level`: **16x** (Boden und Regalböden bleiben im flachen Winkel scharf).
- **Matschige Etiketten:** Godot schaltet bei Bildern in 3D automatisch **Mipmaps** an und komprimiert sie. Wird Schrift dadurch unlesbar: Bild im `FileSystem` (Ordner `modelle`) anklicken → Reiter **Import** → `Compress > Mode`: **Lossless** → **Reimport**.

### H2. Occlusion Culling (Regale verdecken viel → weniger zu zeichnen)
1. `Rendering > Occlusion Culling > Use Occlusion Culling`: **an**.
2. Optional, Waren als Verdecker ausschließen: Rechtsklick auf `sparfix_waren` in `markt.tscn` → **Editable Children** an → die Mesh-Knoten darunter mit **Shift** markieren → `Inspector` → `VisualInstance3D > Layers` → **1 aus, 2 an**. Dann **OccluderInstance3D** anklicken → `Bake > Cull Mask` → Layer **2 aus**. Ist das zu mühsam: weglassen. [Annahme] Kleine Produkte als Verdecker schaden kaum.
3. (Die Spielfigur hat kein sichtbares Mesh und muss nicht ausgeschlossen werden.)
4. Oben **Bake Occluders** → Speicherort bestätigen.
5. Kontrolle: in der 3D-Ansicht oben links **Perspective** → `Display Advanced… > Occlusion Culling Buffer`. Zurück mit `Display Normal`.

### H3. LOD (weniger Details in der Ferne)
- Läuft schon durch `Generate LODs` (D1/D2).
- Kontrolle: oben links **Perspective** → `View Information` (unten rechts stehen gezeichnete Primitive) und `View Frame Time` (FPS).

### H4. Flüssiges Laufen
- `Display > Window > V-Sync > V-Sync Mode`: **Enabled**.
- Hakt die Bewegung auf einem Monitor mit mehr als 60 Hz: `Physics > Common > Physics Ticks per Second` auf die Hz des Monitors stellen (z. B. **144**). [Annahme]
- `Physics > 3D > Physics Engine`: **Jolt Physics** lassen (ist bei neuen Projekten Standard).

### H5. Leistung messen
- Spiel mit **F5** starten → **F3** zeigt FPS.
- Im Editor unten **Debugger** → Reiter **Monitors** → `Time > FPS`, `Raster > Total Draw Calls Rendered` anhaken.
- Ziel: stabile 60 FPS oder Monitor-Hz; Draw Calls möglichst unter 2.000. [Annahme]
- Zu viele Draw Calls → mehr Linked Duplicates (A4), Etiketten auf ein Atlas-Bild (A7), gleiche Materialien wiederverwenden.

---

## Teil I – Häufige Fehler

| Was du siehst | Warum | Was hilft |
|---|---|---|
| Markt riesig, winzig oder liegt auf der Seite | Maßstab nicht angewendet, `+Y Up` aus | A2, A3, B1 (`+Y Up` an) |
| Man fällt durch den Boden | Boden hat kein `-col` am Namensende | A9 Schritt 1, D3 |
| Man läuft durch Regale oder Glas | Keine Kollisionsbox / Name endet auf `.001` | A9, D3 |
| Man bleibt an unsichtbaren Kanten hängen | Box zu groß (schräges Möbel) | Box in Blender verkleinern |
| Fläche rosa, weiß oder einfarbig | Prozeduraler Knoten, Bild fehlt, kein PNG/JPEG | A6 |
| Wand von einer Seite unsichtbar | `Backface Culling` an oder Normalen falsch | A6 Punkt 6 und 7 |
| Schilder oder Text fehlen | Text- oder Kurvenobjekt | A5 |
| Nach dem Backen schwarz oder fleckig | `Light Baking` nicht auf Static Lightmaps, nicht neu importiert | D1, Reimport, G2 |
| Absturz beim Backen | `Lightmap Texel Size` zu klein | G3 |
| Licht scheint an Wandkanten durch | Wände zu dünn, Umgebungslicht | Wände ≥ 0,2 m; `Interior` an, `Environment > Mode` Disabled |
| Blender-Lampen viel zu hell | `Punctual Lights` exportiert | B1 aus, Licht nur in Godot |
| Etiketten matschig | Kompression, kein Anisotropic | H1 |
| Kanten flimmern | Kein MSAA | H1 |
| Änderungen in Godot nach neuem Export weg | In der `.glb`-Szene geändert | D4 |
| Glas sieht falsch sortiert aus | Viele Glasflächen hintereinander | Wenige Glasflächen, eigenes Material |
| Maus dreht die Sicht nicht | Maus nicht gefangen | Ins Spielfenster klicken (Esc gibt frei) |
| Fehler „Node not found: Kopf“ o. ä. | Knotenname im Player falsch | E2 Punkt 16 |
| Editor-Menüs zäh | Arc-Treiber / Vulkan | C1, C4 (d3d12 testen) |
| Ruckeln trotz hoher FPS | Physik 60 Hz, Monitor schneller | H4 |
| Godot zeigt alte Version | Datei unter anderem Namen exportiert | B3: immer überschreiben |

---

## Teil J – Fertig, wenn …
- [ ] Du startest im Windfang und schaust in den Frontgang.
- [ ] W A S D und Maus funktionieren, Shift rennt.
- [ ] Du kommst nicht durch Wände, Regale, Kassen oder Glas, die Gänge sind frei.
- [ ] Das Licht ist gebacken, keine schwarzen Flecken, weiche Schatten unter den Regalen.
- [ ] Etiketten sind aus ca. 1 m lesbar, Kanten glatt.
- [ ] FPS stabil (F3).
- [ ] Kein echtes Logo, kein echter Markenname.
