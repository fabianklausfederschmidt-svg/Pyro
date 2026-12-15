# Hilfsskript fuer die Blender-Oberflaeche: zeigt das Ergebnis durch eine Kamera.
# Start: blender sparfix.blend --python show_ergebnis.py
# Andere Kamera: Umgebungsvariable SPARFIX_CAM setzen, z. B. CAM_Getraenke_Gang.
import bpy, os

CAM = os.environ.get("SPARFIX_CAM", "CAM_Snacks")

def show():
    sc = bpy.context.scene
    cam = bpy.data.objects.get(CAM)
    if cam:
        sc.camera = cam
    for win in bpy.context.window_manager.windows:
        for area in win.screen.areas:
            if area.type == 'VIEW_3D':
                sp = area.spaces.active
                sp.shading.type = 'MATERIAL'
                sp.shading.use_scene_lights = False   # ohne die >300 Szenenlichter: fluessiger
                sp.shading.use_scene_world = False
                sp.region_3d.view_perspective = 'CAMERA'
                sp.clip_end = 500
    return None

bpy.app.timers.register(show, first_interval=2.0)
