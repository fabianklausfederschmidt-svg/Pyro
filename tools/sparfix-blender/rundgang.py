# SPARFIX - Rundgang in der Ich-Perspektive (Blender 5.3)
#
# Starten:  im 3D-Fenster F5 druecken  (oder Seitenleiste N -> Reiter "Rundgang" -> "Rundgang starten")
# Steuerung: W A S D laufen, Strg (gedrueckt halten) rennen, Maus umsehen, Esc / rechte Maustaste beenden
#
# Person 1.80 m gross -> Augenhoehe 1.68 m. Kollision mit Waenden, Regalen, Kassen usw. (Grundriss in 2D,
# alles was zwischen 0.15 m und 1.0 m Hoehe steht). Tueren sind offen, man laeuft durch.
# Wird beim Bauen von build_sparfix.py als Text "sparfix_rundgang.py" (Register) in die .blend gelegt.
import bpy, math, time, blf
from mathutils import Euler, Vector

BODY_H = 1.80
EYE_H = 1.68                 # Augenhoehe einer 1.80 m grossen Person
RADIUS = 0.25                # Koerper-Radius fuer die Kollision
WALK = 1.4                   # m/s
RUN = 4.0                    # m/s mit Strg
SENS = 0.0025                # Maus-Empfindlichkeit (rad pro Pixel)
START = (36.7, -4.0, 90.0)   # vor dem Eingang, Blick nach Norden (+Y) = in den Markt

SKIP_PREFIX = ("ARCH_Floor", "ARCH_Slab", "ARCH_Ceiling", "ARCH_Roof", "ENT_Mat", "ENT_Door", "ENT_Inner_Door",
               "ENT_Exit_Door", "BCK_Door", "EXT_Parking", "EXT_ParkSpaces", "GOODS_", "FX_Floor_Sticker")
SKIP_COLL = {"FIXTURE_TEMPLATES", "PRODUCT_TEMPLATES", "LIGHTS", "READY_MEALS", "HOUSEHOLD", "DRUGSTORE",
             "SWEETS_SNACKS", "DRINKS"}
CELL = 1.0


def build_obstacles():
    """2D-Rechtecke (x0, x1, y0, y1) aller Hindernisse + Raster zum schnellen Nachschlagen."""
    boxes = []
    objs = set()
    for c in bpy.data.collections:          # Waren-Collections gar nicht erst anfassen (> 14 000 Objekte)
        if c.name not in SKIP_COLL and c.name != "WAREN":
            objs.update(c.objects)
    for o in objs:
        if o.type != 'MESH' or o.name.startswith(SKIP_PREFIX) or o.hide_viewport:
            continue
        vs = [o.matrix_world @ Vector(c) for c in o.bound_box]
        x0, x1 = min(v.x for v in vs), max(v.x for v in vs)
        y0, y1 = min(v.y for v in vs), max(v.y for v in vs)
        z0, z1 = min(v.z for v in vs), max(v.z for v in vs)
        if z0 > 1.0 or z1 < 0.15:            # haengt ueber dem Kopf bzw. liegt flach am Boden
            continue
        if (x1 - x0) * (y1 - y0) < 0.02:     # Kleinkram (Masten, Kartons in Koerben ...)
            continue
        boxes.append((x0, x1, y0, y1))
    grid = {}
    for i, (x0, x1, y0, y1) in enumerate(boxes):
        for gx in range(math.floor(x0 / CELL), math.floor(x1 / CELL) + 1):
            for gy in range(math.floor(y0 / CELL), math.floor(y1 / CELL) + 1):
                grid.setdefault((gx, gy), []).append(i)
    return boxes, grid


def blocked(boxes, grid, x, y, r=RADIUS):
    seen = set()
    for gx in range(math.floor((x - r) / CELL), math.floor((x + r) / CELL) + 1):
        for gy in range(math.floor((y - r) / CELL), math.floor((y + r) / CELL) + 1):
            for i in grid.get((gx, gy), ()):
                if i in seen:
                    continue
                seen.add(i)
                x0, x1, y0, y1 = boxes[i]
                if x0 - r < x < x1 + r and y0 - r < y < y1 + r:
                    return True
    return False


def step(boxes, grid, pos, dx, dy):
    """Bewegen mit Gleiten an Hindernissen (x und y getrennt pruefen)."""
    x, y = pos
    if not blocked(boxes, grid, x + dx, y):
        x += dx
    if not blocked(boxes, grid, x, y + dy):
        y += dy
    return x, y


class SPARFIX_OT_rundgang(bpy.types.Operator):
    """Ich-Perspektive: W A S D laufen, Strg rennen, Maus umsehen, Esc beenden"""
    bl_idname = "sparfix.rundgang"
    bl_label = "Rundgang starten"

    def invoke(self, context, event):
        if context.area is None or context.area.type != 'VIEW_3D':
            self.report({'WARNING'}, "Bitte im 3D-Fenster starten")
            return {'CANCELLED'}
        self.area = context.area
        self.space = context.space_data
        self.rv3d = self.space.region_3d
        self.region = next(r for r in self.area.regions if r.type == 'WINDOW')
        self.boxes, self.grid = build_obstacles()
        sc = context.scene
        if "sparfix_pos" in sc:
            x, y, yaw = sc["sparfix_pos"]
        else:
            x, y, yaw = START
        if blocked(self.boxes, self.grid, x, y):
            x, y, yaw = START
        self.pos = [x, y]
        self.yaw = math.radians(yaw)
        self.pitch = 0.0
        self.keys = set()
        # alte Ansicht merken
        r = self.rv3d
        self.saved = (r.view_location.copy(), r.view_rotation.copy(), r.view_distance, r.view_perspective,
                      self.space.lens, self.space.clip_start, self.space.overlay.show_overlays,
                      self.space.show_gizmo)
        r.view_perspective = 'PERSP'
        self.space.lens = 22
        self.space.clip_start = 0.05
        self.space.overlay.show_overlays = False
        self.space.show_gizmo = False
        self.center = (self.region.x + self.region.width // 2, self.region.y + self.region.height // 2)
        context.window.cursor_warp(*self.center)
        context.window.cursor_modal_set('NONE')
        self.last = time.perf_counter()
        self.timer = context.window_manager.event_timer_add(1 / 60, window=context.window)
        self.hud = bpy.types.SpaceView3D.draw_handler_add(self.draw_hud, (), 'WINDOW', 'POST_PIXEL')
        self.apply_view()
        context.window_manager.modal_handler_add(self)
        return {'RUNNING_MODAL'}

    def apply_view(self):
        rot = Euler((math.pi / 2 + self.pitch, 0.0, self.yaw - math.pi / 2), 'XYZ').to_quaternion()
        eye = Vector((self.pos[0], self.pos[1], EYE_H))
        d = 0.01
        self.rv3d.view_rotation = rot
        self.rv3d.view_distance = d
        self.rv3d.view_location = eye - rot @ Vector((0, 0, d))

    def draw_hud(self):
        blf.size(0, 16)
        blf.color(0, 1, 1, 1, 0.9)
        blf.position(0, 20, 20, 0)
        run = "RENNEN" if self.running() else "gehen"
        blf.draw(0, f"Rundgang ({run})   W A S D laufen   Strg rennen   Maus umsehen   Esc beenden"
                    f"      x {self.pos[0]:.1f}  y {self.pos[1]:.1f}")

    def running(self):
        return bool(self.keys & {'LEFT_CTRL', 'RIGHT_CTRL'})

    def modal(self, context, event):
        t = event.type
        if t in {'ESC', 'RIGHTMOUSE'} and event.value == 'PRESS':
            self.finish(context)
            return {'FINISHED'}
        if t in {'W', 'A', 'S', 'D', 'UP_ARROW', 'DOWN_ARROW', 'LEFT_ARROW', 'RIGHT_ARROW', 'LEFT_CTRL', 'RIGHT_CTRL'}:
            if event.value == 'PRESS':
                self.keys.add(t)
            elif event.value == 'RELEASE':
                self.keys.discard(t)
            return {'RUNNING_MODAL'}
        if t == 'MOUSEMOVE':
            dx = event.mouse_x - self.center[0]
            dy = event.mouse_y - self.center[1]
            if dx or dy:
                self.yaw -= dx * SENS
                self.pitch = max(-1.45, min(1.45, self.pitch + dy * SENS))
                context.window.cursor_warp(*self.center)
            return {'RUNNING_MODAL'}
        if t == 'TIMER':
            now = time.perf_counter()
            dt = min(0.1, now - self.last)
            self.last = now
            k = self.keys
            f = (1 if k & {'W', 'UP_ARROW'} else 0) - (1 if k & {'S', 'DOWN_ARROW'} else 0)
            s = (1 if k & {'D', 'RIGHT_ARROW'} else 0) - (1 if k & {'A', 'LEFT_ARROW'} else 0)
            if f or s:
                n = math.hypot(f, s)
                v = (RUN if self.running() else WALK) * dt / n
                fx, fy = math.cos(self.yaw), math.sin(self.yaw)      # vorwaerts
                rx, ry = fy, -fx                                     # rechts
                self.pos = list(step(self.boxes, self.grid, self.pos,
                                     (fx * f + rx * s) * v, (fy * f + ry * s) * v))
            self.apply_view()
            self.area.tag_redraw()
            return {'RUNNING_MODAL'}
        if t in {'WHEELUPMOUSE', 'WHEELDOWNMOUSE', 'MIDDLEMOUSE', 'LEFTMOUSE'}:
            return {'RUNNING_MODAL'}          # keine normale Navigation waehrend des Rundgangs
        return {'PASS_THROUGH'}

    def finish(self, context):
        context.window_manager.event_timer_remove(self.timer)
        bpy.types.SpaceView3D.draw_handler_remove(self.hud, 'WINDOW')
        context.window.cursor_modal_restore()
        context.scene["sparfix_pos"] = (self.pos[0], self.pos[1], math.degrees(self.yaw))
        r = self.rv3d
        (loc, rot, dist, persp, lens, clip, ov, gz) = self.saved
        r.view_location, r.view_rotation, r.view_distance, r.view_perspective = loc, rot, dist, persp
        self.space.lens, self.space.clip_start = lens, clip
        self.space.overlay.show_overlays, self.space.show_gizmo = ov, gz
        self.area.tag_redraw()


class SPARFIX_OT_rundgang_reset(bpy.types.Operator):
    """Naechster Rundgang beginnt wieder vor dem Eingang"""
    bl_idname = "sparfix.rundgang_reset"
    bl_label = "Zurueck zum Eingang"

    def execute(self, context):
        if "sparfix_pos" in context.scene:
            del context.scene["sparfix_pos"]
        return {'FINISHED'}


class SPARFIX_PT_rundgang(bpy.types.Panel):
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Rundgang"
    bl_label = "SPARFIX Rundgang"

    def draw(self, context):
        col = self.layout.column()
        col.operator("sparfix.rundgang", icon='PLAY')
        col.operator("sparfix.rundgang_reset", icon='LOOP_BACK')
        col.label(text="F5 im 3D-Fenster startet")
        col.label(text="W A S D laufen, Strg rennen")
        col.label(text="Maus umsehen, Esc beenden")


CLASSES = (SPARFIX_OT_rundgang, SPARFIX_OT_rundgang_reset, SPARFIX_PT_rundgang)
_KM = []


def register():
    for c in CLASSES:
        try:
            bpy.utils.register_class(c)
        except ValueError:          # schon registriert (Skript doppelt ausgefuehrt)
            bpy.utils.unregister_class(c)
            bpy.utils.register_class(c)
    kc = bpy.context.window_manager.keyconfigs.addon
    if kc and not _KM:
        km = kc.keymaps.new(name="3D View", space_type='VIEW_3D')
        _KM.append((km, km.keymap_items.new("sparfix.rundgang", 'F5', 'PRESS')))


def unregister():
    for km, kmi in _KM:
        km.keymap_items.remove(kmi)
    _KM.clear()
    for c in reversed(CLASSES):
        bpy.utils.unregister_class(c)


if __name__ == "__main__":
    register()
