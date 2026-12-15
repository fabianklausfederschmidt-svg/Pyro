# Recherche: Blender → Godot (Quellen zu `docs/godot-begehbar.md`)

Stand: 07.12.2026. Godot-Doku in Version 4.7 als Quelltext (`_sources/*.rst.txt`) gelesen, Blender-Handbuch 5.3 im Browser gelesen.

## Versionen
- Godot-Download-Archiv: neueste stabile Version 4.7.2 (18.08.2026); 4.8 nur RC2 (04.12.2026). https://godotengine.org/download/archive/
- Godot 4.8 RC 2, kein Termin für Stable genannt. https://godotengine.org/article/release-candidate-godot-4-8-rc-2/
- Godot 4.7.2 Maintenance Release, nichts zu Intel/Arc. https://godotengine.org/article/maintenance-release-godot-4-7-2/
- Blender 5.3 (aktuelles Handbuch „Blender 5.3 Manual“); Pipeline-Notizen 5.3 ohne Änderungen am Exportdialog außer Animation Pointer. https://developer.blender.org/docs/release_notes/5.3/pipeline_io/

## Blender glTF-Exporter
- Handbuch glTF 2.0 (Exportoptionen, Bezeichnungen, Materialien, GPU Instances, Lichter, Kurven nicht exportiert): https://docs.blender.org/manual/en/latest/addons/scene_gltf2.html

## Godot-Doku 4.7
- Namens-Endungen `-col`, `-colonly`, `-convcolonly`, `-occ`, `-noimp` usw.: https://docs.godotengine.org/en/4.7/tutorials/assets_pipeline/importing_3d_scenes/node_type_customization.html
- Import-Optionen (Generate LODs, Create Shadow Meshes, Light Baking, Lightmap Texel Size, Embedded Texture Handling): https://docs.godotengine.org/en/4.7/tutorials/assets_pipeline/importing_3d_scenes/import_configuration.html
- Export-Hinweise (triangulieren, Transforms anwenden, Licht in Godot neu setzen, Achsen): https://docs.godotengine.org/en/4.7/tutorials/assets_pipeline/importing_3d_scenes/model_export_considerations.html
- LightmapGI (Static Lightmaps, Texel Size 0.2/0.5, Bake Lightmaps, Bake Mode, Quality, Interior, Environment Mode, Absturz bei zu großer Textur): https://docs.godotengine.org/en/4.7/tutorials/3d/global_illumination/using_lightmap_gi.html
- Occlusion Culling (Projekteinstellung, Bake Occluders, Cull Mask, Debug-Ansicht): https://docs.godotengine.org/en/4.7/tutorials/3d/occlusion_culling.html
- Mesh LOD: https://docs.godotengine.org/en/4.7/tutorials/3d/mesh_lod.html
- Automatische Instanz-Bündelung nur Forward+: https://docs.godotengine.org/en/4.7/tutorials/performance/optimizing_3d_performance.html
- Renderer-Vergleich (Forward+/Mobile/Compatibility, LightmapGI, SSAO, Fallback Vulkan↔D3D12): https://docs.godotengine.org/en/4.7/tutorials/rendering/renderers.html
- Kantenglättung (MSAA 3D, TAA nur Forward+, FXAA/SMAA nicht in Compatibility): https://docs.godotengine.org/en/4.7/tutorials/3d/3d_antialiasing.html
- Projekteinstellungen (Anisotropic Filtering Level, Driver.windows vulkan/d3d12, Physics Interpolation): https://docs.godotengine.org/en/4.7/classes/class_projectsettings.html
- Texturimport (Detect 3D → Mipmaps + VRAM Compressed): https://docs.godotengine.org/en/4.7/tutorials/assets_pipeline/importing_images.html
- Jolt Standard für neue Projekte: https://docs.godotengine.org/en/4.7/tutorials/physics/using_jolt_physics.html

## Intel Arc
- Forum: Arc B580, Menüs im Godot-Editor zäh (ab Godot 4.4, ohne Lösung im Thread): https://community.intel.com/t5/Intel-ARC-Graphics/ARC-B580-Menus-are-sluggish-in-the-godot-editor/td-p/1673696
- Darin verlinkt (nicht gelesen): https://github.com/godotengine/godot/issues/103087

## Nicht belegt (in der Anleitung als [Annahme] markiert)
- Ob `d3d12` beim Arc B580 besser läuft als Vulkan.
- Ob Godot `EXT_mesh_gpu_instancing` und Draco-Kompression zuverlässig liest.
- Ob Blender Collection-Instanzen im glTF auflöst.
- Startwerte für Licht, Texturgrößen, Draw-Call-Ziel, Visibility Range, TAA-Unschärfe.
- GDScript (player.gd, lichter_anlegen.gd) und Blender-Skript (Kollisionsboxen) nicht ausgeführt (kein Godot/Blender im Cloud-Container).
- Seit 07.12.2026 abends: Anleitung als Klick-Anleitung für Fabian selbst, nicht mehr als Terminal-Auftrag.
