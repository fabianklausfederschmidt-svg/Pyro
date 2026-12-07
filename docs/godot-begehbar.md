# AUFTRAG AN DICH (Terminal-Agent, Claude Code auf Fabians Windows-PC)

Fabian will den Blender-Markt „SPARFIX“ wie in einem Spiel zu Fuß begehen. In Blender ruckelt es, Texturen und Licht wirken schlecht. Ziel: Szene sauber als `.glb` exportieren und in **Godot 4.7** mit First-Person-Figur, gebackenem Licht und Kollisionen begehbar machen.

**Was du automatisch erledigst (soweit möglich):**
1. Blender-Projekt finden (vermutlich im Ordner `lidl-blender` im Benutzerordner; sonst Fabian fragen). Die `.blend` **nicht verändern**: immer mit einer Kopie arbeiten (`<name>_godot.blend`).
2. Szene per Blender-Python im Hintergrund prüfen (`blender --background <datei> --python <skript>`) und einen kurzen Bericht ausgeben: Collections, Anzahl Objekte, Dreiecke gesamt, Objekte mit Maßstab ≠ 1 oder negativem Maßstab, Text-/Kurvenobjekte, Materialien ohne Principled BSDF oder mit prozeduralen Knoten, Bilder größer als 2048 px.
3. `tools/export_godot.py` schreiben und ausführen (Abschnitt B): erzeugt Kollisionsboxen und exportiert **zwei** Dateien: `sparfix_bau.glb` (Gebäude + Möbel + Kollision) und `sparfix_waren.glb` (Produkte). Welche Collections Ware sind, aus den Collection-Namen ableiten (Zonen-Collections `Z_*` = Möbel). **Ist unklar, wohin etwas gehört: Fabian fragen, nicht raten.**
4. Bevor du `bpy.ops.export_scene.gltf(...)` aufrufst: die Parameternamen in der installierten Blender-Version prüfen (`bpy.ops.export_scene.gltf.get_rna_type().properties.keys()`), nicht aus dem Gedächtnis.
5. Im Godot-Projekt (Fabian legt es in Schritt C2 selbst an) diese Dateien anlegen: `scripts/player.gd`, `scripts/fps_anzeige.gd`, `scenes/player.tscn`, `scenes/markt.tscn` (Abschnitte E bis G). Die `.glb` nach `modelle/` kopieren.
6. Am Ende Fabian eine Liste geben, welche Klicks in Godot er noch selbst machen muss (Import-Einstellungen, Backen), mit den Schrittnummern aus dieser Datei.

**Regeln:**
- Sprache Deutsch. Unbelegtes als [Annahme] kennzeichnen.
- Kein echtes Logo, kein echter Markenname.
- Blender-Oberfläche ist auf **Englisch**: Menü- und Buttonnamen stehen hier auf Englisch.
- Koordinaten: Blender (x, y, z) mit Z oben wird in Godot zu **(x, z, −y)** mit Y oben. 1 Einheit = 1 m in beiden Programmen.
- Stand der Versionen (07.12.2026): Godot **4.7.2** ist die neueste stabile Version, Godot 4.8 ist erst Release Candidate (Menüs können sich dort ändern). Blender: Exportdialog nach Handbuch Blender 5.3.

---

## A. Szene in Blender vorbereiten (Fabian, mit Kopie der .blend)

**A1. Kopie anlegen.** `File > Save As…` → Name `<name>_godot.blend`. Ab hier nur in der Kopie arbeiten.

**A2. Maßstab prüfen.** `Scene Properties` (Kegel-Symbol) → `Units` → `Unit System: Metric`, `Unit Scale: 1.000`, `Length: Meters`. Eine Gondel muss im `N`-Panel (`Item` → `Dimensions`) etwa 1,25 × 1,0 m zeigen.

**A3. Transforms anwenden.** Godot will Objekte ohne Restmaßstab.
- Einzelobjekte (Boden, Wände, Decke): auswählen → `Object > Apply > All Transforms` (Strg+A).
- **Linked Duplicates / Instanzen** (Regale, Produkte) teilen sich ein Mesh. Dort `Apply` nicht benutzen, sonst bricht die Verknüpfung oder Blender verweigert es. Stattdessen nur verschieben und drehen, Maßstab bei **1,0** lassen. Wenn ein solches Objekt einen Maßstab ≠ 1 hat: einmal das Original-Mesh im `Edit Mode` skalieren, dann den Objekt-Maßstab auf 1 setzen.
- **Nie negativen Maßstab** (gespiegelt). Spiegeln über `Mirror`-Modifier oder Drehung lösen.

**A4. Namen.** Klare Namen ohne Umlaute und Leerzeichen, z. B. `Gondel_G3_M01`. Godot übernimmt die Namen als Knotennamen.
- Achtung: Blender hängt beim Duplizieren `.001` an. Bei Kollisionsobjekten (Endung `-colonly`) zerstört das die Endung (`Wand-colonly.001`). Das Export-Skript benennt Kollisionsobjekte darum selbst.

**A5. Instanzen.** Gleiche Möbel und gleiche Produkte als **Linked Duplicates** (`Alt+D`) anlegen, nicht als Kopien (`Shift+D`). Im glTF wird das Mesh dann nur einmal gespeichert, und Godot zeichnet gleiche Meshes mit gleichem Material automatisch gebündelt (nur im Renderer **Forward+**).
- Collection-Instanzen (Empty mit `Instance Collection`): [Annahme] der Exporter löst sie auf. Falls sie in Godot fehlen: Instanzen auswählen → `Object > Apply > Make Instances Real` (in der Kopie!).
- Option `GPU Instances` im Export **aus** lassen. [Annahme] Godot nutzt sie nicht zuverlässig; die automatische Bündelung in Godot reicht.

**A6. Nur echte Meshes.** Text-, Kurven- und Geometry-Nodes-Objekte (Schilder, Preisschilder): auswählen → `Object > Convert > Mesh`. Laut Exporter-Handbuch werden Kurven und andere Nicht-Mesh-Daten sonst nicht übernommen. Besser: Schrift als Bild ins Etikett (wie in den Produktdateien beschrieben).

**A7. Materialien.** Der Exporter versteht nur **Principled BSDF** mit Bild-Texturen (und Unlit). Übernommen werden: `Base Color`, `Metallic`, `Roughness`, `Normal` (über `Normal Map`-Knoten, Bild auf `Non-Color`), `Emission`, `Alpha`.
- Prozedurale Knoten (`Noise Texture`, `Voronoi`, `Color Ramp` usw.) kommen **nicht** an. Entweder durch ein Bild ersetzen oder in Cycles backen (`Render Properties` → `Bake`) und das Bild einsetzen.
- Glas (Kühltüren, Windfang): eigenes Material, `Alpha` z. B. 0,25. Möglichst wenige transparente Flächen (kosten Leistung, Sortierfehler).
- Rückseiten: Ist im Material (EEVEE) `Settings` → `Backface Culling` an, wird die Fläche in Godot nur von vorn gezeigt. Für dünne Wände und Schilder aus lassen.
- Normalen prüfen: `Edit Mode` → alles wählen → `Mesh > Normals > Recalculate Outside`.

**A8. Texturgrößen.** Bilder: `Image Editor` → `Image > Resize`.
| Was | Größe |
|---|---|
| Boden, Wand (kachelnd) | 1024 oder 2048 px |
| Produkt-Etikett, Schild | 256–1024 px (Text lesbar aus ca. 1 m) |
| Kleine Ware in der Ferne | 256 px |
Formate PNG oder JPEG. Viele kleine Etiketten am besten auf **ein Atlas-Bild** je Abteilung (ein Material = weniger Zeichenaufrufe). [Annahme] Werte sind Erfahrungswerte, keine Godot-Vorgabe.

**A9. Polygone.** Budget aus der Haupt-Anleitung: unter 3 Mio. Dreiecke. Zylinder (Dosen, Flaschen) mit 12 Segmenten. Unsichtbare Unterseiten und Rückseiten an der Wand löschen. Modifier (`Bevel`, `Array`) brauchen nicht angewendet zu werden, `Apply Modifiers` im Export macht das.

**A10. Lichter und Kameras** aus Blender **nicht** exportieren. Licht wird in Godot neu gesetzt (Godot-Doku rät dazu, weil Lichter sonst zu hell oder zu dunkel ankommen).

---

## B. Export-Skript `tools/export_godot.py` (schreibt Claude Code)

Das Skript läuft mit `blender --background <name>_godot.blend --python tools/export_godot.py` und macht:

1. **Kollisionsboxen erzeugen** in neuer Collection `GODOT_KOLLISION`:
   - Für jedes Mesh-Objekt in den Möbel-Collections (`Z_*`, Wände, Boden, Kassen, Truhen, Paletten): eine Quader-Box aus der **Welt-Bounding-Box** des Objekts. Name: `KOL_<Objektname ohne Punkte>-colonly` (Punkte durch `_` ersetzen, damit keine `.001` am Ende stehen).
   - Boden: eine Box, Oberkante z = 0, 0,2 m dick, über den ganzen Verkaufsraum.
   - Wände: Box je Wand. Glasfront und Windfang-Glas auch (sonst läuft man durchs Glas). **Türöffnungen frei lassen** (Eingang innen x 34,0, y 1,0–3,0; Außentür und Ausgang nur, wenn man rausgehen können soll).
   - Keine Boxen für Produkte, Lampen, Hängeschilder (über Kopfhöhe 2,2 m).
   - Boxen bekommen kein Material.
2. **Export `sparfix_bau.glb`**: alle Gebäude- und Möbelobjekte + `GODOT_KOLLISION`. **Export `sparfix_waren.glb`**: alle Produkt-Collections. Je Export vorher nur die passenden Objekte auswählen und `Selected Objects` nutzen.
3. **Exporteinstellungen** (Namen wie im Dialog `File > Export > glTF 2.0 (.glb/.gltf)`; im Skript die passenden Parameter in der installierten Version nachschlagen):

| Bereich im Dialog | Einstellung |
|---|---|
| `Format` | **glTF Binary (.glb)** |
| `Include` | `Selected Objects` an; `Custom Properties` aus; `Cameras` aus; `Punctual Lights` aus |
| `Transform` | `+Y Up` **an** |
| `Data > Scene Graph` | `GPU Instances` aus; `Flatten Object Hierarchy` aus; `Geometry Nodes Instances` aus |
| `Data > Mesh` | `Apply Modifiers` **an**; `UVs` an; `Normals` an; `Tangents` an (nötig für Normal Maps); `Loose Edges`/`Loose Points` aus |
| `Data > Material` | `Materials: Export`; `Images: Automatic` (PNG bleibt PNG, JPEG bleibt JPEG) |
| `Data > Shape Keys`, `Armature`, `Skinning` | aus |
| `Data > Lighting` | egal (Lichter werden nicht exportiert) |
| `Data > Draco Compression` | **aus** (spart nur Dateigröße, [Annahme] Godot liest Draco nicht sicher) |
| `Animation` | aus |
| oben `Remember Export Settings` | an (Fabian kann dann von Hand gleich exportieren) |

4. Konsole: Anzahl exportierter Objekte, Dreiecke und Kollisionsboxen je Datei; Warnung für jedes Kollisionsobjekt, dessen Name nicht auf `-colonly` endet.

Fabian kann denselben Export auch von Hand machen: Objekte wählen → `File > Export > glTF 2.0 (.glb/.gltf)` → Einstellungen aus der Tabelle → `Export glTF 2.0`.

---

## C. Godot installieren und Projekt anlegen (Fabian)

**C1. Installieren.** Von der offiziellen Godot-Seite **Godot 4.7.2, Windows, Standard-Version** (nicht „.NET“; wir nutzen GDScript) herunterladen. Es ist eine ZIP ohne Installer: entpacken z. B. nach `C:\Godot\` und `Godot_v4.7.2-stable_win64.exe` starten. Grafiktreiber der Intel Arc B580 vorher auf den neuesten Stand bringen (Intel-Treiberseite).

**C2. Projekt.** Im Projekt-Manager **Create** → `Project Name: sparfix-begehbar` → Ordner wählen → `Renderer: Forward+` → **Create & Edit**.

**C3. Ordner** im `FileSystem`-Dock (unten links, Rechtsklick → `Create New > Folder`): `modelle`, `scenes`, `scripts`. Danach Claude Code die Dateien aus Abschnitt E–G anlegen lassen und die beiden `.glb` nach `modelle/` kopieren. Godot importiert neue Dateien automatisch, sobald das Fenster wieder aktiv ist.

**C4. Rendermethode für Intel Arc.** **Forward+ mit Vulkan** (Standard) beibehalten. Nur Forward+ bündelt gleiche Meshes automatisch und kann TAA; Lightmaps backen Forward+ und Mobile.
- Wenn der Editor zäh reagiert (Menüs langsam, Tooltips verschwinden; für Arc B580 in Foren ab Godot 4.4 berichtet): `Project > Project Settings…` → oben **Advanced Settings** einschalten → `Rendering > Rendering Device > Driver.windows` auf **d3d12** → **Save & Restart**. [Annahme] Ob das beim Arc hilft, ist nicht belegt; einfach beide testen und das schnellere behalten.
- Nicht auf **Compatibility** wechseln: dort werden gebackene Lightmaps nur eingeschränkt unterstützt, und es fehlen TAA, FXAA und SMAA. Auch **Mobile** nicht nehmen: dort gibt es kein SSAO.

---

## D. Import-Einstellungen in Godot (Fabian)

**D1. `sparfix_bau.glb`** im `FileSystem` anklicken → oben links Reiter **Import**:
- `Meshes > Ensure Tangents`: an
- `Meshes > Generate LODs`: an
- `Meshes > Create Shadow Meshes`: an
- `Meshes > Light Baking`: **Static Lightmaps (VoxelGI/SDFGI/LightmapGI)**
- `Meshes > Lightmap Texel Size`: **0.4** zum Testen (schnell backen), später **0.2** für schöneres Licht. Kleiner = schärfer, aber länger und mehr Grafikspeicher.
- `glTF > Embedded Texture Handling`: **Extract Textures** (Bilder landen als eigene Dateien, Einstellungen je Bild möglich)
- unten **Reimport** klicken. Das erste Mal dauert lange (UV2 wird berechnet).

**D2. `sparfix_waren.glb`** → **Import**:
- `Meshes > Generate LODs`: an
- `Meshes > Light Baking`: **Dynamic** (Waren bekommen das gebackene Licht über Sonden; spart Backzeit und erhält die automatische Bündelung [Annahme])
- `glTF > Embedded Texture Handling`: **Extract Textures**
- **Reimport**.

**D3. Kollision prüfen.** Doppelklick auf `sparfix_bau.glb` → Fenster **Advanced Import Settings**. Im Baum müssen unter den `KOL_…`-Einträgen `StaticBody3D` mit `CollisionShape3D` stehen. Fehlt das: Name endet nicht genau auf `-colonly` (Abschnitt A4).

**D4. Nichts in der importierten Szene selbst ändern.** Beim nächsten Export geht es verloren. Einstellungen gehören in die Import-Optionen oder in `markt.tscn`.

---

## E. Spielfigur: `scripts/player.gd` (schreibt Claude Code wörtlich so)

```gdscript
extends CharacterBody3D
## First-Person-Figur für den SPARFIX-Markt.
## Steuerung: W A S D oder Pfeiltasten, Maus schauen, Shift rennen,
## Esc Maus freigeben, Klick Maus wieder fangen, F11 Vollbild, F3 FPS-Anzeige.

@export var gehen := 2.0            # m/s (echtes Gehen ca. 1,4 m/s, fühlt sich im Spiel zu langsam an)
@export var rennen := 4.0           # m/s
@export var maus_empfindlichkeit := 0.0025
@export var start_blick_grad := 90.0  # 90 = Blick nach -X (vom Windfang in den Frontgang)

@onready var kopf: Node3D = $Kopf
@onready var fps_anzeige: CanvasItem = $HUD/FPS

var schwerkraft: float = ProjectSettings.get_setting("physics/3d/default_gravity")


func _ready() -> void:
	_tasten_anlegen()
	rotation_degrees.y = start_blick_grad
	Input.mouse_mode = Input.MOUSE_MODE_CAPTURED


func _tasten_anlegen() -> void:
	# Legt die Aktionen an, falls sie in der Input Map fehlen. physical_keycode = Tastenposition,
	# funktioniert darum auch mit deutscher Tastatur.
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

`scripts/fps_anzeige.gd`:

```gdscript
extends Label

func _process(_delta: float) -> void:
	text = "FPS: %d" % Engine.get_frames_per_second()
```

## F. Szene `scenes/player.tscn` (schreibt Claude Code)

Knotenbaum (Ursprung der Figur = Füße):

```
Player (CharacterBody3D, Skript res://scripts/player.gd)
├── CollisionShape3D   Shape: CapsuleShape3D (Radius 0,3, Height 1,8), Position (0; 0,9; 0)
├── Kopf (Node3D)      Position (0; 1,65; 0)       ← Augenhöhe
│   └── Camera3D       Fov 75, Near 0,05, Current an
└── HUD (CanvasLayer)
    └── FPS (Label)    Skript res://scripts/fps_anzeige.gd, Position (10; 10), Visible aus
```

Als Textszene im Format `format=3` ohne `uid`-Angaben schreiben (Godot ergänzt sie beim ersten Speichern).

## G. Hauptszene `scenes/markt.tscn` (schreibt Claude Code)

```
Markt (Node3D)
├── WorldEnvironment            Environment siehe G1
├── Bau      = Instanz von res://modelle/sparfix_bau.glb
├── Waren    = Instanz von res://modelle/sparfix_waren.glb
├── Licht (Node3D)              Deckenlichter siehe G2
├── LightmapGI                  siehe H
├── OccluderInstance3D          siehe I2
└── Player   = Instanz von res://scenes/player.tscn
             Position Godot (36,7; 0,05; −2,3)  = Blender (36,7; 2,3; 0) im Windfang
```

Danach `markt.tscn` als Hauptszene setzen: `Project > Project Settings…` → `Application > Run > Main Scene` → `res://scenes/markt.tscn`. Spielen mit **F5**.

**G1. Environment** (Innenraum ohne Himmel):
- `Background > Mode`: **Custom Color**, Farbe dunkelgrau (z. B. #202020)
- `Ambient Light > Source`: **Color**, Farbe hellgrau, `Energy` 0,3 (nur Grundhelligkeit, das echte Licht kommt aus den Lightmaps)
- `Tonemap > Mode`: **AgX** (wenn vorhanden, sonst **Filmic**), `Exposure` 1,0
- `SSAO`: an (Kontaktschatten unter Regalen)
- `Glow`: aus. `SDFGI`, `VoxelGI`: aus (das Licht wird gebacken)

**G2. Deckenlichter.** Wenn in der `.blend` Objekte `FX_LED_Line` stehen: deren Lage auslesen und daraus Lichtpunkte machen. Sonst nach Grundriss V4 (Blender-Koordinaten, z 4,4):
- Linien in x-Richtung bei Blender-y **2,05 / 7,2 / 10,8 / 14,4 / 18,05**, jeweils Punkte bei x = 2, 6, 10, … 34 (alle 4 m).
- Linie über dem Ausgangsgang: x 41,4, Punkte bei y = 5, 9, 13, 17.
- Je ein Punkt über jedem Kassierplatz (Kassen-Tischmitte, x etwa 37).
- Variante **AUSSCHNITT**: alles mit Blender-y > 15,4 weglassen.
- Umrechnung Godot: Position (x; 4,2; −y).
- Jeder Punkt ein **OmniLight3D**: `Range` 6, `Energy` 1,0, Farbe leicht kühlweiß (#F4F7FF), `Shadow` aus, `Bake Mode` **Static**. [Annahme] Werte sind Startwerte, nach Gefühl nachstellen.
- Die Leuchtbalken selbst im Material mit `Emission` (Blender) bleiben sichtbar und helfen beim Backen.

---

## H. Licht backen mit LightmapGI (Fabian)

Gebacken wird nur, was neben oder unter dem `LightmapGI`-Knoten liegt (hier alles unter `Markt`).

**H1.** Knoten `LightmapGI` anklicken, im Inspector:
- `Quality`: **Low** zum Testen, **High** für das Ergebnis
- `Bounces`: 3 (Standard)
- `Directional`: an (Normal Maps wirken besser)
- `Interior`: **an**
- `Environment > Mode`: **Disabled** (reiner Innenraum, verhindert Lichtlecks)
- `Use Denoiser`: an
- `Max Texture Size`: 16384 lassen

**H2.** Oben über der 3D-Ansicht **Bake Lightmaps** klicken → Speicherort `modelle/markt.lmbake` bestätigen. Dauer: Minuten (Godot backt auf der Grafikkarte).

**H3.** Bei Absturz oder „zu großer Textur“: in D1 `Lightmap Texel Size` größer stellen (0,5), **Reimport**, neu backen.

**H4.** Nach jedem neuen Export aus Blender: Reimport passiert automatisch, **Lightmaps danach neu backen**.

**H5.** Lichter mit `Bake Mode` **Static** sind danach fest. Ändern = neu backen. Ausgeblendete Lichter (`Visible` aus) werden trotzdem gebacken; zum Weglassen `Bake Mode` **Disabled** nehmen.

**H6.** Glanz auf Boden und Kühltüren: optional ein `ReflectionProbe` je Gang (Lightmaps liefern keine Spiegelungen).

---

## I. Bildqualität und Leistung (Fabian)

Alle Einstellungen: `Project > Project Settings…`, oben **Advanced Settings** an.

**I1. Kantenglättung und Texturschärfe**
- `Rendering > Anti Aliasing > Quality > MSAA 3D`: **4×** (nicht `MSAA 2D` verwechseln). Glättet Regalkanten ohne Unschärfe.
- `Screen Space AA`: **SMAA** dazu, wenn Kanten noch flimmern.
- `Use TAA`: aus lassen. [Annahme] TAA macht kleine Schrift auf Etiketten beim Gehen unscharf; ausprobieren.
- `Rendering > Textures > Default Filters > Anisotropic Filtering Level`: **16×** (Boden und Regalböden im flachen Winkel bleiben scharf).
- Texturen: Godot erkennt Bilder, die in 3D benutzt werden, schaltet **Mipmaps** an und komprimiert als **VRAM Compressed** (Meldung im `Output`). Für Etiketten mit kleiner Schrift, die matschig aussehen: Bild anklicken → **Import** → `Compress > Mode`: **Lossless** → **Reimport**.

**I2. Occlusion Culling** (Regale verdecken viel, das spart Grafikarbeit)
- `Rendering > Occlusion Culling > Use Occlusion Culling`: **an**.
- Knoten `OccluderInstance3D` anklicken → oben **Bake Occluders**. Lila Drahtgitter = Verdecker.
- Player und Waren nicht als Verdecker: Waren-Meshes und Player auf `VisualInstance3D > Layers` **2** legen und am `OccluderInstance3D` unter `Bake > Cull Mask` Layer 2 abwählen, dann neu backen. Produkte sind ohnehin zu klein als Verdecker.
- Kontrolle: 3D-Ansicht oben links `Perspective` → `Display Advanced… > Occlusion Culling Buffer`.

**I3. LOD**
- Automatisch durch `Generate LODs` (D1/D2). Kontrolle: `Perspective` → `View Information` zeigt gezeichnete Primitive; zum Vergleich `Display Advanced… > Disable Mesh LOD`.
- Für viele Kleinteile (Ware) zusätzlich **Visibility Range**: Waren-Instanz im Inspector `GeometryInstance3D > Visibility Range > End` z. B. 25 m [Annahme], dann verschwindet sehr ferne Ware. Wirkt nur auf ganze Knoten, darum besser je Gang/Abteilung eine eigene Collection exportieren, wenn das gebraucht wird.

**I4. Ruckeln beim Gehen**
- `Display > Window > V-Sync > V-Sync Mode`: **Enabled**.
- `Physics > Common > Physics Ticks per Second`: auf die Bildwiederholrate des Monitors stellen (z. B. 144), wenn die Bewegung bei 60 hakt. [Annahme] Alternativ `Physics > Common > Physics Interpolation` an; kann Maus-Blick leicht verzögern.
- Physik-Engine: Neue Projekte nutzen **Jolt** (`Physics > 3D > Physics Engine`). So lassen.

**I5. Leistung messen.** Spiel mit F5 starten → F3 zeigt FPS. Im Editor unten `Debugger > Monitors` (FPS, Draw Calls, Objekte). Ziel: Draw Calls deutlich unter 2.000 [Annahme]. Zu viele Draw Calls → mehr Linked Duplicates, Etiketten auf Atlas, gleiche Materialien wiederverwenden.

---

## J. Häufige Fehler

| Symptom | Ursache | Lösung |
|---|---|---|
| Markt riesig/winzig oder gedreht | Maßstab nicht angewendet, `+Y Up` aus | A2, A3; Export mit `+Y Up` |
| Man fällt durch den Boden | Keine Kollision, Name endet nicht auf `-colonly` (z. B. `-colonly.001`) | D3, A4, Skript neu laufen lassen |
| Man bleibt an unsichtbaren Kanten hängen | Kollisionsbox zu groß oder Türöffnung zu | Box im Skript anpassen, Türen frei |
| Rosa/weiße Flächen, Textur fehlt | Prozedurale Knoten, Bild fehlt oder nicht PNG/JPEG | A7: Bild einsetzen oder backen |
| Wände von einer Seite unsichtbar | `Backface Culling` im Blender-Material an, Normalen falsch | A7: aus; `Recalculate Outside` |
| Schilder/Text fehlen | Text- oder Kurvenobjekt | `Object > Convert > Mesh` |
| Alles schwarz/fleckig nach dem Backen | `Light Baking` nicht auf Static Lightmaps, UV2 fehlt, nicht neu importiert | D1, Reimport, neu backen |
| Absturz beim Backen | Texel Size zu klein | H3 |
| Lichtlecks an Wandkanten | Dünne Wände, Environment-Licht | Wände ≥ 0,2 m, `Interior` an, `Environment > Mode` Disabled |
| Lichter aus Blender viel zu hell | `Punctual Lights` exportiert | aus, Licht in Godot setzen |
| Etiketten matschig | Kompression, kein Anisotropic | I1 |
| Flimmernde Kanten | Kein MSAA | I1 |
| Änderungen in Godot weg nach Export | In der importierten `.glb`-Szene geändert | D4: Änderungen nur in `markt.tscn` |
| Glas sieht falsch sortiert aus | Viele transparente Flächen hintereinander | Wenige Glasflächen, eigenes Material |
| Maus dreht nicht / klebt | Maus nicht gefangen | Ins Fenster klicken; Esc gibt sie frei |
| Editor-Menüs zäh (Arc) | Treiber/Vulkan | Treiber aktualisieren, C4 (d3d12 testen) |
| Ruckeln trotz hoher FPS | Physik 60 Hz vs. Monitor | I4 |
| Godot zeigt alte Version | Neue `.glb` unter anderem Namen | Immer gleichen Dateinamen überschreiben |

## K. Abnahme
- [ ] Player startet im Windfang, Blick in den Frontgang, läuft mit WASD, schaut mit Maus.
- [ ] Kein Durchlaufen durch Wände, Regale, Kassen, Glas. Gänge (2,6 m) frei begehbar.
- [ ] Lightmaps gebacken, keine schwarzen Flecken, Schatten unter Regalen.
- [ ] Etiketten aus 1 m lesbar, Kanten glatt.
- [ ] FPS stabil (Ziel 60 oder Monitor-Hz), F3-Anzeige funktioniert.
- [ ] Kein echtes Logo, kein echter Markenname.
