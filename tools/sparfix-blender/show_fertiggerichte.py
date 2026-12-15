# Hilfsskript fuer die Blender-Oberflaeche: zeigt die Fertiggerichte-Abteilung.
# Start: blender sparfix.blend --python show_fertiggerichte.py
import bpy

def show():
    sc = bpy.context.scene
    cam = bpy.data.objects.get("CAM_ReadyMeals")
    if cam:
        sc.camera = cam
    for win in bpy.context.window_manager.windows:
        for area in win.screen.areas:
            if area.type == 'VIEW_3D':
                sp = area.spaces.active
                sp.shading.type = 'MATERIAL'
                sp.region_3d.view_perspective = 'CAMERA'
                sp.clip_end = 500
    return None

bpy.app.timers.register(show, first_interval=1.5)
