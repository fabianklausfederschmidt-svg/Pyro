# Blender-Test: zwei Feuerwerksartikel nach docs/blender-produkte-feuerwerk.md
#   W1  WECO XXL "Deamon Drums" (Batterie, Layout W)
#   6.1 NICO "Phantoms and Ghosts" (Raketensortiment, 6 Ghost + 5 Phantom, Packung = Annahme)
# Aufruf:  blender --background --python feuerwerk_test.py -- <ausgabeordner>
# Reine 3D-Requisiten (Attrappen), keine Funktion.

import bpy, bmesh, math, os, sys
from mathutils import Vector

OUT = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else os.path.join(os.path.dirname(__file__), "out")
LBL = os.path.join(OUT, "labels")
os.makedirs(LBL, exist_ok=True)
CM = 0.01

def hexcol(h, a=1.0):
    h = h.lstrip("#")
    srgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in srgb]
    return (*lin, a)

FONTDIR = "C:/Windows/Fonts"
def font(name):
    p = os.path.join(FONTDIR, name)
    if os.path.exists(p):
        return bpy.data.fonts.load(p, check_existing=True)
    return bpy.data.fonts.get("Bfont Regular") or bpy.data.fonts.load("<builtin>")
F_IMPACT = font("impact.ttf")
F_BOLD = font("arialbd.ttf")
F_COMIC = font("comicbd.ttf")
F_BLACK = font("ariblk.ttf")

# ---------------------------------------------------------------- Szene leeren
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
MAIN = bpy.context.scene
MAIN.name = "FEUERWERK_TEST"

def set_engine(sc):
    for eng in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
        try:
            sc.render.engine = eng
            return
        except TypeError:
            pass

# ================================================================ LABEL_STUDIO
# Jede Packungsseite wird als 2D-Layout aus Flächen + Text-Objekten gebaut und
# einmal gerendert (Emission, Standard-Farbtransformation). Koordinaten in cm,
# Ursprung unten links der Seite.
LS = bpy.data.scenes.new("LABEL_STUDIO")
set_engine(LS)
LS.view_settings.view_transform = "Standard"
LS.render.film_transparent = False
LS.world = bpy.data.worlds.new("LS_World")
LS.world.color = (0, 0, 0)
_emis = {}
def emis(col):
    key = tuple(round(c, 4) for c in col)
    if key in _emis:
        return _emis[key]
    m = bpy.data.materials.new("E_%d" % len(_emis))
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value = col; e.inputs[1].default_value = 1.0
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(e.outputs[0], o.inputs[0])
    _emis[key] = m
    return m

class Label:
    def __init__(self, name, w, h, bg):
        self.name, self.w, self.h = name, w, h
        self.objs = []
        self.z = 0.0
        self.rect(0, 0, w, h, bg)
    def _link(self, ob, col):
        LS.collection.objects.link(ob)
        ob.data.materials.append(emis(hexcol(col) if isinstance(col, str) else col))
        ob.location.z = self.z * 0.001
        self.z += 1
        self.objs.append(ob)
        return ob
    def poly(self, pts, col):
        me = bpy.data.meshes.new("p")
        bm = bmesh.new()
        vs = [bm.verts.new((x * CM, y * CM, 0)) for x, y in pts]
        bm.faces.new(vs); bm.to_mesh(me); bm.free()
        return self._link(bpy.data.objects.new("p", me), col)
    def rect(self, x, y, w, h, col):
        return self.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], col)
    def quad(self, pts, col):
        return self.poly(pts, col)
    def circle(self, cx, cy, r, col, n=32):
        return self.poly([(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)], col)
    def ring(self, cx, cy, r1, r2, col, n=32):
        self.circle(cx, cy, r2, col, n)
    def star(self, cx, cy, r1, r2, k, col, rot=0):
        pts = []
        for i in range(2 * k):
            r = r1 if i % 2 == 0 else r2
            a = rot + math.pi * i / k
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        return self.poly(pts, col)
    def text(self, s, x, y, size, col, fnt=None, rot=0, shear=0.0, align="LEFT", outline=None, ow=0.08, valign="BOTTOM"):
        def mk(c, off):
            cu = bpy.data.curves.new("t", "FONT")
            cu.body = s
            cu.font = fnt or F_BOLD
            cu.size = size * CM
            cu.shear = shear
            cu.align_x = align
            cu.align_y = valign
            cu.offset = off * size * CM
            ob = bpy.data.objects.new("t", cu)
            ob.location = (x * CM, y * CM, 0)
            ob.rotation_euler.z = math.radians(rot)
            return self._link(ob, c)
        if outline:
            mk(outline, ow)
        return mk(col, 0.0)
    def render(self, px_per_cm=50, maxpx=1024):
        cam_d = bpy.data.cameras.new("lc"); cam_d.type = "ORTHO"
        cam_d.ortho_scale = max(self.w, self.h) * CM
        cam = bpy.data.objects.new("lc", cam_d)
        cam.location = (self.w * CM / 2, self.h * CM / 2, 1.0)
        LS.collection.objects.link(cam)
        LS.camera = cam
        rx = min(maxpx, int(self.w * px_per_cm)); ry = int(rx * self.h / self.w)
        if ry > maxpx:
            ry = maxpx; rx = int(ry * self.w / self.h)
        LS.render.resolution_x, LS.render.resolution_y = rx, ry
        LS.render.resolution_percentage = 100
        path = os.path.join(LBL, self.name + ".png")
        LS.render.filepath = path
        bpy.ops.render.render(write_still=True, scene=LS.name)
        for o in self.objs + [cam]:
            bpy.data.objects.remove(o, do_unlink=True)
        img = bpy.data.images.load(path, check_existing=False)
        img.name = self.name
        return img

# ------------------------------------------------------------ Bildbausteine
def flames(L, x0, x1, y0, h, cols=("#B3200E", "#F25C05", "#FFB000", "#FFE45C"), n=9, seed=1):
    import random
    rnd = random.Random(seed)
    for li, c in enumerate(cols):
        hh = h * (1 - li * 0.2)
        pts = [(x0, y0)]
        step = (x1 - x0) / n
        for i in range(n):
            xa = x0 + i * step
            pts.append((xa + step * 0.5, y0 + hh * (0.55 + 0.45 * rnd.random())))
            pts.append((xa + step, y0 + hh * 0.25 * rnd.random()))
        pts.append((x1, y0))
        L.poly(pts, c)

def sparks(L, cx, cy, r, col, n=24, dot=0.18):
    for i in range(n):
        a = 2 * math.pi * i / n
        for f in (0.45, 0.7, 1.0):
            L.circle(cx + r * f * math.cos(a), cy + r * f * math.sin(a), dot * (1.2 - f * 0.5), col, 8)

def fan(L, cx, cy, r, col, n=9, spread=110, w=0.15):
    for i in range(n):
        a = math.radians(90 - spread / 2 + spread * i / (n - 1))
        ex, ey = cx + r * math.cos(a), cy + r * math.sin(a)
        nx, ny = -math.sin(a) * w, math.cos(a) * w
        L.poly([(cx - nx, cy - ny), (cx + nx, cy + ny), (ex + nx * 0.3, ey + ny * 0.3), (ex - nx * 0.3, ey - ny * 0.3)], col)

def qr(L, x, y, s, seed=3):
    import random
    rnd = random.Random(seed)
    L.rect(x, y, s, s, "#FFFFFF")
    n = 9; c = s / (n + 2)
    for i in range(n):
        for j in range(n):
            corner = (i < 3 and j < 3) or (i > 5 and j < 3) or (i < 3 and j > 5)
            if corner:
                edge = i in (0, 2, 6, 8) or j in (0, 2, 6, 8) or (i % 6 == 1 and j % 6 == 1)
                if edge:
                    L.rect(x + c + i * c, y + c + j * c, c, c, "#000000")
            elif rnd.random() < 0.5:
                L.rect(x + c + i * c, y + c + j * c, c, c, "#000000")

def weco_logo(L, x, y, w):
    h = w * 0.42
    L.rect(x, y, w, h, "#0A0A0A")
    L.text("weco", x + w / 2, y + h * 0.36, h * 0.55, "#E6007E", F_BLACK, align="CENTER")
    L.text("feuerwerk", x + w / 2, y + h * 0.1, h * 0.2, "#9A9A9A", F_BOLD, align="CENTER")

def siegel(L, cx, cy, r):
    L.circle(cx, cy, r, "#C9CDD2")
    L.circle(cx, cy, r * 0.93, "#8E949B")
    L.circle(cx, cy, r * 0.72, "#E6007E")
    L.text("QUALITÄT", cx, cy + r * 0.76, r * 0.17, "#1A1A1A", F_BOLD, align="CENTER")
    L.text("DEUTSCHLAND", cx, cy - r * 0.9, r * 0.14, "#1A1A1A", F_BOLD, align="CENTER")
    # Daumen hoch (vereinfacht)
    L.rect(cx - r * 0.32, cy - r * 0.05, r * 0.18, r * 0.34, "#FFFFFF")
    L.poly([(cx - r * 0.1, cy - r * 0.05), (cx + r * 0.3, cy - r * 0.05), (cx + r * 0.3, cy + r * 0.25), (cx + r * 0.05, cy + r * 0.3), (cx + r * 0.02, cy + r * 0.55), (cx - r * 0.1, cy + r * 0.3)], "#FFFFFF")
    L.text("von weco", cx, cy - r * 0.45, r * 0.2, "#FFFFFF", F_BOLD, align="CENTER")

# ================================================================ W1 DEAMON DRUMS
# Maß 28 x 22 x 20 cm (Annahme laut Anleitung). Front = 28 x 20, Seite = 22 x 20, Oben = 28 x 22.
DB_W, DB_T, DB_H = 28.0, 22.0, 20.0

def demon(L, cx, cy, s):
    # lila Dämon, Kopf im Dreiviertelprofil nach links, Hörner, rote Augen, Maul mit Zähnen
    L.poly([(cx - 4.2 * s, cy + 2.5 * s), (cx - 6.8 * s, cy + 6.5 * s), (cx - 7.8 * s, cy + 9.6 * s), (cx - 6.0 * s, cy + 8.2 * s), (cx - 4.3 * s, cy + 5.2 * s), (cx - 2.6 * s, cy + 3.6 * s)], "#3E1C55")
    L.poly([(cx + 1.6 * s, cy + 3.4 * s), (cx + 3.4 * s, cy + 6.8 * s), (cx + 3.0 * s, cy + 9.8 * s), (cx + 4.6 * s, cy + 7.4 * s), (cx + 3.6 * s, cy + 4.0 * s), (cx + 2.6 * s, cy + 2.6 * s)], "#3E1C55")
    head = [(cx - 4.6 * s, cy + 3.0 * s), (cx - 1.0 * s, cy + 4.6 * s), (cx + 2.8 * s, cy + 3.2 * s), (cx + 3.4 * s, cy - 0.4 * s),
            (cx + 2.2 * s, cy - 4.2 * s), (cx - 0.4 * s, cy - 6.6 * s), (cx - 3.6 * s, cy - 6.0 * s), (cx - 5.8 * s, cy - 2.6 * s), (cx - 5.6 * s, cy + 0.8 * s)]
    L.poly(head, "#6A2C8E")
    L.poly([(cx - 4.6 * s, cy + 3.0 * s), (cx - 1.0 * s, cy + 4.6 * s), (cx + 2.8 * s, cy + 3.2 * s), (cx + 1.0 * s, cy + 1.6 * s), (cx - 3.0 * s, cy + 1.4 * s)], "#8E44B8")
    for ex in (-2.6, 0.9):
        L.poly([(cx + (ex - 1.0) * s, cy + 0.6 * s), (cx + (ex + 1.1) * s, cy + 1.0 * s), (cx + (ex + 0.6) * s, cy - 0.1 * s), (cx + (ex - 0.8) * s, cy - 0.1 * s)], "#2A0A30")
        L.circle(cx + ex * s, cy + 0.4 * s, 0.38 * s, "#FF2A1A", 12)
        L.circle(cx + ex * s, cy + 0.4 * s, 0.16 * s, "#FFE08A", 8)
    L.poly([(cx - 3.4 * s, cy - 2.6 * s), (cx + 1.6 * s, cy - 2.4 * s), (cx + 0.8 * s, cy - 5.2 * s), (cx - 2.6 * s, cy - 5.4 * s)], "#2A0A1A")
    for i in range(6):
        tx = cx - 3.1 * s + i * 0.85 * s
        L.poly([(tx, cy - 2.6 * s), (tx + 0.6 * s, cy - 2.6 * s), (tx + 0.3 * s, cy - 3.7 * s)], "#F4F0E6")
        L.poly([(tx + 0.2 * s, cy - 5.3 * s), (tx + 0.8 * s, cy - 5.3 * s), (tx + 0.5 * s, cy - 4.4 * s)], "#F4F0E6")

def label_demon_front():
    L = Label("DB_front", DB_W, DB_H, "#1A0710")
    flames(L, 0, DB_W, 4.5, 15.5, seed=4)
    L.rect(0, 0, DB_W, 5.2, "#2A0E3A")                     # unteres Band
    demon(L, 8.6, 10.4, 1.0)
    # pinkes Band "1x ANZÜNDEN", schräg über die linke Ecke
    L.quad([(0, 15.3), (10.5, 16.8), (10.5, 19.0), (0, 17.6)], "#E6007E")
    L.text("1x ANZÜNDEN", 2.2, 16.0, 1.15, "#FFFFFF", F_IMPACT, rot=8.0)
    # Artikelband türkis -> blau, schräg ansteigend
    L.quad([(6.0, 5.6), (DB_W, 8.4), (DB_W, 10.2), (6.0, 7.4)], "#2347B8")
    L.quad([(6.0, 5.6), (15, 6.8), (15, 8.6), (6.0, 7.4)], "#1FB5A8")
    L.text("XXL-Multi-Effekt-Batterie", 10.2, 6.6, 1.15, "#FFFFFF", F_IMPACT, rot=7.5)
    # Name zweizeilig
    L.text("DEAMON", 13.6, 13.2, 3.1, "#7A0E2A", F_IMPACT, rot=8.0, shear=0.12, outline="#FFFFFF", ow=0.06)
    L.text("DRUMS", 14.4, 9.6, 3.3, "#FFFFFF", F_IMPACT, rot=8.0, shear=0.12, outline="#7A0E2A", ow=0.06)
    # Siegel + WECO-Feld rechts oben
    siegel(L, 24.4, 16.6, 2.6)
    weco_logo(L, 22.0, 11.0, 5.4)
    # unteres Band: Schusszahl, Kästchen, QR
    L.text("42", 8.0, 1.5, 3.6, "#FFFFFF", F_IMPACT, shear=0.2, outline="#2A0E3A", ow=0.04)
    L.text("SCHUSS", 8.2, 0.5, 0.95, "#FFFFFF", F_IMPACT, shear=0.2)
    L.rect(13.0, 2.7, 5.2, 2.0, "#E6007E"); L.text("ca. 50 Sek.", 13.3, 3.3, 1.0, "#FFFFFF", F_IMPACT); L.text("Brenndauer", 13.3, 2.8, 0.5, "#FFFFFF", F_BOLD)
    L.rect(13.0, 0.5, 5.2, 2.0, "#7A1E6A"); L.text("ca. 40 m", 13.3, 1.1, 1.0, "#FFFFFF", F_IMPACT); L.text("Effekthöhe", 13.3, 0.6, 0.5, "#FFFFFF", F_BOLD)
    qr(L, 21.0, 0.6, 3.6, 11)
    L.text("scan&watch", 22.8, 4.4, 0.55, "#E6007E", F_BOLD, align="CENTER")
    return L.render()

def label_demon_side():
    L = Label("DB_side", DB_T, DB_H, "#5A2A8A")
    L.rect(0, 0, DB_T, 5.2, "#2A0E3A")
    flames(L, 12, DB_T, 5.2, 9, cols=("#8A1E10", "#D2440A"), n=4, seed=9)
    for i, (x, c) in enumerate(((1.4, "#FFFFFF"), (8.6, "#FFD7F0"))):
        L.rect(x, 9.0, 6.0, 8.6, "#050505")
        sparks(L, x + 3.0, 14.4, 2.4, c, 18, 0.12)
        L.poly([(x + 2.9, 9.2), (x + 3.1, 9.2), (x + 3.05, 14.0), (x + 2.95, 14.0)], c)
    L.quad([(0, 5.6), (DB_T, 4.4), (DB_T, 7.6), (0, 8.8)], "#5C5C5C")
    L.text("Große Brokat-Buketts mit farbigen Sternen,", 0.8, 7.4, 0.62, "#FFFFFF", F_BOLD, rot=-3.3)
    L.text("Gold-, Wirbel- und Pfeifen-Effekte", 0.8, 6.4, 0.62, "#FFFFFF", F_BOLD, rot=-3.3)
    qr(L, 16.2, 13.2, 3.6, 5); L.text("watch", 18.0, 17.2, 0.7, "#E6007E", F_IMPACT, align="CENTER")
    L.rect(1.0, 0.8, 4.6, 3.6, "#050505"); fan(L, 3.3, 1.0, 3.2, "#E8E0C8", 7, 70, 0.06)
    L.rect(6.6, 2.6, 4.4, 1.9, "#E6007E"); L.text("ca. 50 Sek.", 6.8, 3.1, 0.9, "#FFFFFF", F_IMPACT)
    L.rect(6.6, 0.5, 4.4, 1.9, "#7A1E6A"); L.text("ca. 40 m", 6.8, 1.0, 0.9, "#FFFFFF", F_IMPACT)
    L.rect(17.6, 0.6, 3.0, 2.0, "#DADADA")                   # Prüfzeichen-Feld
    return L.render()

def label_demon_back():
    L = Label("DB_back", DB_W, DB_H, "#1A0710")
    flames(L, 0, DB_W, 0, 14, seed=12)
    L.rect(0, 0, DB_W, 5.2, "#2A0E3A")
    L.text("DEAMON DRUMS", DB_W / 2, 12.0, 2.6, "#FFFFFF", F_IMPACT, align="CENTER", outline="#7A0E2A")
    for i in range(7):
        L.rect(2.0, 9.0 - i * 0.9, 24.0 * (0.6 + 0.4 * ((i * 37) % 10) / 10), 0.35, "#BBBBBB")
    weco_logo(L, 2.0, 14.5, 5.4)
    return L.render()

def label_demon_top():
    # Layout W: Röhren 7 x 6 (Ø 2,6, Raster 3,2) vorn/links offen, hinten rechts schräge Deckpappe
    L = Label("DB_top", DB_W, DB_T, "#1E1E1E")
    p = 3.2; ox = (DB_W - 7 * p) / 2 + p / 2; oy = (DB_T - 6 * p) / 2 + p / 2
    for i in range(8):
        for j in range(6):
            x = ox + i * p - p * 0.5 if i == 7 else ox + i * p
            if i == 7: continue
            L.circle(x, oy + j * p, 1.3, "#8E8E8E", 20)
            L.circle(x, oy + j * p, 1.0, "#141414", 20)
    # Deckpappe: Schnitt diagonal von vorn-mitte (x=15, y=0) nach hinten-rechts (x=28, y=14)
    deck = [(15.5, DB_T), (DB_W, DB_T), (DB_W, 5.0), (12.0, DB_T)]
    deck = [(10.5, DB_T), (DB_W, DB_T), (DB_W, 4.0)]
    L.poly(deck, "#0C0C0C")
    fan(L, 22.0, 9.5, 11.0, "#E8E4D8", 15, 160, 0.05)
    sparks(L, 22.5, 16.5, 4.0, "#F2E6C8", 20, 0.12)
    L.poly([(18.6, 14.2), (25.8, 15.4), (25.4, 18.4), (18.2, 17.2)], "#E6007E")
    L.text("347 g", 19.3, 15.3, 1.7, "#FFFFFF", F_IMPACT, rot=9)
    L.text("Effektladung", 19.6, 14.6, 0.6, "#FFFFFF", F_BOLD, rot=9)
    # Schusszahl-Etikett auf der Deckkante, Fächer-Aufkleber, Kaliber-Punkt
    L.poly([(13.8, 1.0), (20.5, 1.6), (20.2, 4.4), (13.5, 3.8)], "#2A0E3A")
    L.text("42", 14.2, 1.8, 1.9, "#FFFFFF", F_IMPACT, rot=5)
    L.text("SCHUSS", 16.9, 1.9, 0.6, "#FFFFFF", F_IMPACT, rot=5)
    L.rect(1.4, 17.0, 5.4, 2.4, "#F4F4F4"); fan(L, 4.1, 17.3, 1.9, "#E6007E", 7, 140, 0.12)
    L.text("FÄCHER-BATTERIE", 4.1, 17.2, 0.45, "#1A1A1A", F_BOLD, align="CENTER")
    L.circle(oy + 3.0, ox + 4 * p - 3.2, 1.0, "#E6007E", 16)
    L.text("20mm", oy + 3.0, ox + 4 * p - 3.4, 0.42, "#FFFFFF", F_BOLD, align="CENTER")
    return L.render()

def label_demon_bottom():
    L = Label("DB_bottom", DB_W, DB_T, "#B08A5C")
    return L.render(px_per_cm=4)

def img_mat(name, img, rough=0.25, clear=0.3, metal=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes.get("Principled BSDF")
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = img; t.interpolation = "Linear"
    nt.links.new(t.outputs[0], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    for key in ("Coat Weight", "Clearcoat"):
        if key in b.inputs:
            b.inputs[key].default_value = clear
            break
    return m

def col_mat(name, col, rough=0.5, metal=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = hexcol(col)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    return m

def textured_box(name, w, t, h, mats):
    """mats: dict front, back, left, right, top, bottom. Front zeigt nach -Y. Ursprung Mitte unten."""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    x, y, z = w * CM / 2, t * CM / 2, h * CM
    v = [bm.verts.new(c) for c in [(-x, -y, 0), (x, -y, 0), (x, y, 0), (-x, y, 0), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]]
    faces = {
        "front": (v[0], v[1], v[5], v[4]), "right": (v[1], v[2], v[6], v[5]), "back": (v[2], v[3], v[7], v[6]),
        "left": (v[3], v[0], v[4], v[7]), "top": (v[4], v[5], v[6], v[7]), "bottom": (v[3], v[2], v[1], v[0])}
    uv = bm.loops.layers.uv.new()
    order = ["front", "back", "left", "right", "top", "bottom"]
    ob = bpy.data.objects.new(name, me)
    for i, k in enumerate(order):
        f = bm.faces.new(faces[k]); f.material_index = i
        for loop, c in zip(f.loops, [(0, 0), (1, 0), (1, 1), (0, 1)]):
            loop[uv].uv = c
    bm.to_mesh(me); bm.free()
    for k in order:
        me.materials.append(mats[k])
    bev = ob.modifiers.new("Fase", "BEVEL"); bev.width = 0.002; bev.segments = 1; bev.limit_method = "ANGLE"
    return ob

def build_demon_beats():
    front = label_demon_front(); side = label_demon_side(); back = label_demon_back()
    top = label_demon_top(); bottom = label_demon_bottom()
    mats = {"front": img_mat("DB_front", front), "back": img_mat("DB_back", back),
            "left": img_mat("DB_side", side), "right": img_mat("DB_side_r", side),
            "top": img_mat("DB_top", top, rough=0.35, clear=0.15), "bottom": img_mat("DB_bot", bottom, rough=0.7, clear=0)}
    return textured_box("W1_DeamonDrums", DB_W, DB_T, DB_H, mats)

# ================================================================ 6.1 PHANTOMS AND GHOSTS
def label_rocket_head(name, circ, length, bg, burst, word, word_col, word_outline, nik_col, nik_outline=None):
    """Etikett um den Kopf: Breite = Umfang, Höhe = Kopflänge. Wort senkrecht von unten nach oben."""
    L = Label(name, circ, length, bg)
    cx, cy = circ * 0.75, length * 0.55   # u = 0,75 zeigt bei Drehung 0 nach -Y (Kamera)
    L.star(cx, cy, length * 0.36, length * 0.17, 12, burst, rot=0.2)
    L.star(cx, cy, length * 0.26, length * 0.12, 9, burst, rot=0.7)
    L.text(word, cx + 0.05 * circ, length * 0.2, circ * 0.36, word_col, F_COMIC, rot=90, outline=word_outline, ow=0.09, valign="CENTER")
    L.text("NICO", cx, length * 0.04, circ * 0.16, nik_col, F_IMPACT, align="CENTER", outline=nik_outline, ow=0.06)
    # Rückseite: Warn-Kleintext als graue Linien
    for i in range(5):
        L.rect(circ * (0.12 + i * 0.05), length * 0.15, circ * 0.02, length * 0.6, "#888888")
    return L.render(px_per_cm=60, maxpx=1024)

def label_motor(name, circ, length):
    L = Label(name, circ, length, "#111111")
    for i in range(6):
        L.rect(circ * 0.15 + i * circ * 0.12, length * 0.2, circ * 0.04, length * (0.55 + 0.05 * (i % 3)), "#BDBDBD")
    L.rect(0, length * 0.12, circ, 0.2, "#FFFFFF")
    L.rect(0, length * 0.12 - 0.6, circ, 0.2, "#FFFFFF")
    return L.render(px_per_cm=40, maxpx=512)

_cache = {}
def mat_c(name, col, rough=0.5, metal=0.0):
    if name not in _cache:
        _cache[name] = col_mat(name, col, rough, metal)
    return _cache[name]

def cyl(bm, r1, r2, z0, z1, segs=12, mat=0, uvlay=None):
    """Kegelstumpf/Zylinder entlang Z, mit UV (u = Umfang, v = Höhe) auf dem Mantel."""
    ring0 = [bm.verts.new((r1 * math.cos(2 * math.pi * i / segs), r1 * math.sin(2 * math.pi * i / segs), z0)) for i in range(segs)]
    ring1 = [bm.verts.new((r2 * math.cos(2 * math.pi * i / segs), r2 * math.sin(2 * math.pi * i / segs), z1)) if r2 > 0 else None for i in range(segs)]
    if r2 <= 0:
        tip = bm.verts.new((0, 0, z1))
    for i in range(segs):
        j = (i + 1) % segs
        if r2 > 0:
            f = bm.faces.new((ring0[i], ring0[j], ring1[j], ring1[i]))
            uvs = [(i / segs, 0), ((i + 1) / segs, 0), ((i + 1) / segs, 1), (i / segs, 1)]
        else:
            f = bm.faces.new((ring0[i], ring0[j], tip))
            uvs = [(i / segs, 0), ((i + 1) / segs, 0), ((i + 0.5) / segs, 1)]
        f.material_index = mat
        f.smooth = True
        if uvlay:
            for loop, c in zip(f.loops, uvs):
                loop[uvlay].uv = c
    return ring0, ring1

def rocket(name, head_r, cone_h, head_l, body_r, body_l, nozzle_l, stick_l, head_mat, motor_mat, noz_col, tip_col="#0E0E0E"):
    """Rakete nach Abschnitt 1.3. Ursprung = Stab-Unterkante. Maße in cm."""
    me = bpy.data.meshes.new(name); bm = bmesh.new(); uv = bm.loops.layers.uv.new()
    mats = [mat_c("tip_" + tip_col, tip_col, 0.18), head_mat, motor_mat, mat_c("noz_" + noz_col, noz_col, 0.45),
            mat_c("stick", "#C9A26B", 0.7), mat_c("tape", "#111111", 0.5), mat_c("ring_red", "#D0201A", 0.4)]
    c = CM
    # Stab 0..stick_l; Stab-Oberkante 1 cm unter der Kopf-Unterkante (Abschnitt 1.3)
    z_head0 = stick_l + 1.0
    z_head1 = z_head0 + head_l
    z_body1 = z_head0 - 1.2
    z_body0 = z_body1 - body_l
    z_noz0 = z_body0 - nozzle_l
    cyl(bm, body_r * 0.6 * c, body_r * c, z_noz0 * c, z_body0 * c, 12, 3, uv)
    cyl(bm, body_r * c, body_r * c, z_body0 * c, z_body1 * c, 12, 2, uv)
    cyl(bm, body_r * 1.02 * c, body_r * 1.02 * c, (z_body0 + 0.9) * c, (z_body0 + 1.2) * c, 12, 6, uv)   # roter Ring
    cyl(bm, body_r * c, head_r * c, z_body1 * c, z_head0 * c, 12, 2, uv)
    cyl(bm, head_r * c, head_r * c, z_head0 * c, z_head1 * c, 12, 1, uv)
    cyl(bm, head_r * c, (head_r - 0.3) * c, z_head1 * c, z_head1 * c + 0.0001, 12, 0, uv)
    cyl(bm, (head_r - 0.3) * c, 0, z_head1 * c, (z_head1 + cone_h) * c, 12, 0, uv)
    # Stab: Holzleiste 0,6 x 0,9, seitlich am Körper
    sx = (body_r + 0.3) * c
    r = bmesh.ops.create_cube(bm, size=1.0)
    for vv in r["verts"]:
        vv.co.x = sx + vv.co.x * 0.6 * c
        vv.co.y = vv.co.y * 0.9 * c
        vv.co.z = (vv.co.z + 0.5) * stick_l * c
    for f in {f for vv in r["verts"] for f in vv.link_faces}:
        f.material_index = 4
    # 2 Klebeband-Ringe um Stab + Körper
    for zt in (z_body0 + 2.0, z_body1 - 1.5):
        rr = bmesh.ops.create_cube(bm, size=1.0)
        for vv in rr["verts"]:
            vv.co.x = (body_r * 0.5 + 0.3) * c + vv.co.x * (body_r * 2 + 1.0) * c
            vv.co.y = vv.co.y * (body_r * 2 + 0.1) * c
            vv.co.z = zt * c + vv.co.z * 0.5 * c
        for f in {f for vv in rr["verts"] for f in vv.link_faces}:
            f.material_index = 5
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me)
    for m in mats:
        me.materials.append(m)
    return ob, z_head1 + cone_h

SPOOK = dict(head_r=1.7, cone_h=6.0, head_l=11.0, body_r=1.0, body_l=11.5, nozzle_l=3.5, stick_l=55.0)
SPECTRE = dict(head_r=1.3, cone_h=4.5, head_l=14.0, body_r=0.8, body_l=8.0, nozzle_l=2.5, stick_l=45.0)
SPOOK_COLS = [("#5A8FD8", "#F2E600", "#F2E600", None), ("#111111", "#E0218A", "#F2E600", None), ("#5A8FD8", "#F2E600", "#F2E600", None),
              ("#C2188B", "#111111", "#F2E600", None), ("#111111", "#E0218A", "#F2E600", None), ("#F2E600", "#5A8FD8", "#3A6FD0", "#FFFFFF")]
SPECTRE_COLS = ["#5A8FD8", "#111111", "#5A8FD8", "#111111", "#5A8FD8"]

def build_rockets():
    motor = img_mat("motor", label_motor("motor", 2 * math.pi * 1.0, 11.5), rough=0.4, clear=0.0)
    motor_s = img_mat("motor_s", label_motor("motor_s", 2 * math.pi * 0.8, 8.0), rough=0.4, clear=0.0)
    spooks, spectres = [], []
    for i, (bg, burst, nik, nik_o) in enumerate(SPOOK_COLS):
        img = label_rocket_head("spook_%d" % i, 2 * math.pi * SPOOK["head_r"], SPOOK["head_l"], bg, burst, "Ghost", "#FFFFFF", "#111111", nik, nik_o)
        ob, top = rocket("Ghost_%d" % i, head_mat=img_mat("spook_%d" % i, img), motor_mat=motor, noz_col="#D0201A", **SPOOK)
        spooks.append(ob)
    for i, bg in enumerate(SPECTRE_COLS):
        img = label_rocket_head("spectre_%d" % i, 2 * math.pi * SPECTRE["head_r"], SPECTRE["head_l"], bg, "#FFFFFF", "Phantom", "#E0218A", "#FFFFFF", "#F2E600")
        ob, top = rocket("Phantom_%d" % i, head_mat=img_mat("spectre_%d" % i, img), motor_mat=motor_s, noz_col="#D0201A", **SPECTRE)
        spectres.append(ob)
    return spooks, spectres

def build_tray(n_spook=6, n_spectre=5):
    """Packung = Annahme laut Anleitung: Kartonschale + Schrumpffolie + Kopfkarte."""
    L_len = 73 + 2; W = n_spook * 3.4 / 2 + n_spectre * 2.6 / 2 + 2; H = 2 * 3.4
    col = bpy.data.collections.new("PKG_GhostsPhantoms")
    tray = bpy.data.objects.new("Tray", bpy.data.meshes.new("Tray"))
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= W * CM; v.co.y *= L_len * CM; v.co.z = (v.co.z + 0.5) * 2.0 * CM
    bm.to_mesh(tray.data); bm.free()
    tray.data.materials.append(col_mat("pappe_weiss", "#E9E4DA", 0.6))
    col.objects.link(tray)
    # Kopfkarte
    L = Label("SS_header", W, 12, "#0B0B0B")
    L.rect(0, 9.6, W, 2.4, "#F2E600"); L.text("NICO", W - 1.0, 10.1, 1.6, "#111111", F_IMPACT, align="RIGHT")
    flames(L, 0, W * 0.45, 9.6, 2.4, cols=("#F2B200", "#FFE14D"), n=5, seed=3)
    L.text("PHANTOMS", W / 2, 5.6, 2.6, "#FFFFFF", F_COMIC, align="CENTER", outline="#E0218A", ow=0.07)
    L.text("AND GHOSTS", W / 2, 2.8, 2.0, "#E0218A", F_COMIC, align="CENTER", outline="#FFFFFF", ow=0.07)
    L.poly([(0.6, 0.5), (5.6, 0.5), (6.6, 1.5), (5.6, 2.5), (0.6, 2.5)], "#F2E600")
    L.text("11 Teile", 1.0, 0.9, 1.1, "#111111", F_BOLD)
    L.circle(W / 2, 10.6, 0.5, "#FFFFFF", 16)            # Eurolochung (angedeutet)
    head = textured_box("Kopfkarte", W, 0.15, 12, {k: img_mat("SS_header", L.render()) if k == "front" else col_mat("kk_back", "#111111") for k in ("front", "back", "left", "right", "top", "bottom")})
    head.rotation_euler.x = math.radians(90 - 90)
    col.objects.link(head)
    # Folie
    foil = bpy.data.objects.new("Folie", bpy.data.meshes.new("Folie"))
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= (W + 0.4) * CM; v.co.y *= (L_len + 0.4) * CM; v.co.z = (v.co.z + 0.5) * (H + 0.3) * CM
    bm.to_mesh(foil.data); bm.free()
    fm = bpy.data.materials.new("Folie"); fm.use_nodes = True
    b = fm.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (1, 1, 1, 1); b.inputs["Roughness"].default_value = 0.08
    b.inputs["Alpha"].default_value = 0.12
    if "Transmission Weight" in b.inputs: b.inputs["Transmission Weight"].default_value = 0.0
    if hasattr(fm, "surface_render_method"): fm.surface_render_method = "BLENDED"
    elif hasattr(fm, "blend_method"): fm.blend_method = "BLEND"
    foil.data.materials.append(fm)
    col.objects.link(foil)
    return col, tray, head, foil, W, L_len, H

# ================================================================ Bühne + Renders
set_engine(MAIN)
MAIN.render.resolution_x, MAIN.render.resolution_y = 1600, 1200
MAIN.view_settings.view_transform = "AgX" if "AgX" in [i.identifier for i in MAIN.view_settings.bl_rna.properties["view_transform"].enum_items] else "Filmic"
w = bpy.data.worlds.new("W"); MAIN.world = w; w.use_nodes = True
bgn = w.node_tree.nodes.get("Background"); bgn.inputs[0].default_value = hexcol("#1C2A4A"); bgn.inputs[1].default_value = 0.6
try:
    MAIN.eevee.use_raytracing = True
except Exception:
    pass

def add_light(name, typ, loc, energy, size=1.0, rot=(0, 0, 0)):
    d = bpy.data.lights.new(name, typ); d.energy = energy
    if typ == "AREA": d.size = size
    o = bpy.data.objects.new(name, d); o.location = loc; o.rotation_euler = rot
    MAIN.collection.objects.link(o); return o

def look_at(ob, target):
    d = Vector(target) - ob.location
    ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()

def add_cam(loc, target, lens=50):
    cd = bpy.data.cameras.new("cam"); cd.lens = lens
    c = bpy.data.objects.new("cam", cd); c.location = loc; look_at(c, target)
    MAIN.collection.objects.link(c); MAIN.camera = c; return c

floor = bpy.data.objects.new("Boden", bpy.data.meshes.new("Boden"))
bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=6); bm.to_mesh(floor.data); bm.free()
floor.data.materials.append(col_mat("boden", "#B8B4AC", 0.45))
MAIN.collection.objects.link(floor)

db = build_demon_beats()
MAIN.collection.objects.link(db)
spooks, spectres = build_rockets()
for o in spooks + spectres:
    MAIN.collection.objects.link(o)

add_light("Key", "AREA", (1.2, -1.6, 2.2), 260, 1.5, (math.radians(45), 0, math.radians(35)))
add_light("Fill", "AREA", (-1.8, -1.0, 1.4), 90, 2.0, (math.radians(60), 0, math.radians(-60)))
add_light("Rim", "AREA", (0.0, 1.8, 2.0), 140, 1.5, (math.radians(-45), 0, 0))

def render(path):
    MAIN.render.filepath = os.path.join(OUT, path)
    bpy.ops.render.render(write_still=True, scene=MAIN.name)
    print("RENDER", MAIN.render.filepath)

def hide_all(visible):
    for o in MAIN.collection.objects:
        if o.type == "MESH" and o.name != "Boden":
            o.hide_render = o not in visible

# --- 1: Deamon Drums im Studio (3/4 von vorn links oben)
db.location = (0, 0, 0); db.rotation_euler.z = math.radians(-28)
hide_all([db])
add_cam((-0.42, -0.62, 0.48), (0.0, 0.0, 0.09), 50)
render("1_deamon_drums.png")

# --- 2: Deamon Drums von oben schräg (Oberseite mit Röhren + Deckpappe)
add_cam((-0.22, -0.48, 0.78), (0.0, 0.0, 0.1), 50)
render("2_deamon_drums_oben.png")

# --- 3: Raketenset aufgefächert wie im Handzettel (6 Ghost vorn, 5 Phantom dahinter)
hide_all(spooks + spectres)
for i, o in enumerate(spooks):
    a = (i - 2.5) * 4.0
    o.location = ((i - 2.5) * 0.03, -0.02, 0.0)
    o.rotation_euler = (0, math.radians(a), 0)
for i, o in enumerate(spectres):
    a = (i - 2.0) * 4.5
    o.location = ((i - 2.0) * 0.035, 0.03, 0.0)
    o.rotation_euler = (0, math.radians(a), 0)
add_cam((0.0, -1.55, 0.55), (0.0, 0.0, 0.52), 50)
render("3_phantoms_ghosts_set.png")

# --- 4: Nahaufnahme Köpfe
add_cam((0.05, -0.55, 0.72), (0.0, 0.0, 0.66), 50)
render("4_ghosts_koepfe.png")

# --- 5: Set in der Packung (Annahme) + Deamon Drums daneben, wie es im Regal liegt
col, tray, head, foil, W, L_len, H = build_tray()
MAIN.collection.children.link(col)
pk = []
for i, o in enumerate(spooks + spectres):
    big = i < 6
    r = SPOOK["head_r"] if big else SPECTRE["head_r"]
    layer = 0 if i % 2 == 0 else 1
    idx = i // 2
    d = SPOOK if big else SPECTRE
    tot = d["stick_l"] + 1.0 + d["head_l"] + d["cone_h"]
    o.rotation_euler = (math.radians(90), 0, 0)   # alle gleich: Spitze zur Kopfkarte (-Y)
    o.location = ((-W / 2 + 1.8 + idx * 3.0) * CM, (-L_len / 2 + 1 + tot) * CM, (2.0 + r + layer * 2.6) * CM)
    pk.append(o)
tray.location = (0.25, 0, 0); foil.location = tray.location
for o in pk:
    o.location.x += 0.25
head.location = (0.25, -(L_len / 2) * CM - 0.002, 0.0); head.rotation_euler = (0, 0, 0)
head.location.z = 0.0
db.location = (-0.15, 0.05, 0); db.rotation_euler.z = math.radians(-10)
hide_all(pk + [tray, head, foil, db])
add_cam((0.35, -1.05, 0.75), (0.08, 0.0, 0.05), 45)
render("5_packung_und_batterie.png")

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "feuerwerk_test.blend"))
print("FERTIG")
