# fw_core.py - Baukasten fuer die Feuerwerk-Abteilung (Anleitung "blender-produkte-feuerwerk2")
#   * LABEL_STUDIO: Etiketten als 2D-Szene (Flaechen + Text-Objekte, Blender-Standardschrift), mit Eevee gerendert
#   * gemeinsamer Texture-Atlas 4096 x 4096 fuer alle Etiketten
#   * Grundkoerper (Quader, Zylinder, Kegel, Prisma) in cm mit Etikett-UVs
# Reine 3D-Requisiten: geschlossene Packungen und Attrappen, keine Funktion.
import bpy, bmesh, math, os, random, hashlib
import numpy as np
from mathutils import Matrix, Vector

CM = 0.01

# ------------------------------------------------------------------ Farben
def _h2rgb(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]

def _lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def lin(h, a=1.0):
    return (*[_lin(c) for c in _h2rgb(h)], a)

def mix(c0, c1, t):
    a, b = _h2rgb(c0), _h2rgb(c1)
    return "#%02X%02X%02X" % tuple(int(round((a[i] + (b[i] - a[i]) * t) * 255)) for i in range(3))

def dark(c, f=0.5):
    return mix(c, "#000000", f)

def light(c, f=0.5):
    return mix(c, "#FFFFFF", f)

# ------------------------------------------------------------------ Schriftbreite (Schaetzung fuer Inter/Bfont)
_CW = {" ": 0.28, ".": 0.28, ",": 0.28, ":": 0.28, "!": 0.3, "'": 0.22, "-": 0.36, "&": 0.7, "•": 0.4,
       "I": 0.3, "i": 0.26, "l": 0.26, "j": 0.28, "f": 0.36, "t": 0.38, "r": 0.4, "M": 0.86, "W": 0.95,
       "m": 0.86, "w": 0.8, "%": 0.8, "/": 0.36, "(": 0.34, ")": 0.34, "1": 0.45}

def text_w(s, size):
    best = 0
    for line in s.split("\n"):
        w = 0.0
        for ch in line:
            if ch in _CW:
                w += _CW[ch]
            elif ch.isupper():
                w += 0.7
            elif ch.isdigit():
                w += 0.62
            else:
                w += 0.56
        best = max(best, w)
    return best * size

# ================================================================== LABEL_STUDIO
class Label:
    """Ein Etikett (eine Packungsseite). Koordinaten in cm, Ursprung unten links.
    Die Zeichenbefehle werden gesammelt und erst in Studio.render_all() als Objekte gebaut und gerendert
    (mit Cache: unveraenderte Etiketten werden nicht neu gerendert).
    rot90=True: gezeichnet wird in Betrachter-Koordinaten (vw x vh), gespeichert gedreht (haengende Beutel)."""
    def __init__(self, studio, key, w, h, bg="#000000", weight=1.0, rot90=False):
        self.studio, self.key, self.rot90 = studio, key, rot90
        self.vw, self.vh = w, h
        self.w, self.h = (h, w) if rot90 else (w, h)
        self.weight = weight
        self.ops = []
        if bg:
            self.rect(0, 0, w, h, bg)
        studio.add(self)

    def _p(self, x, y):
        return (self.vh - y, x) if self.rot90 else (x, y)

    def poly(self, pts, col):
        if len(pts) >= 3:
            self.ops.append(("p", tuple((round(a, 3), round(b, 3)) for a, b in (self._p(x, y) for x, y in pts)), col))
        return self

    def rect(self, x, y, w, h, col):
        return self.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], col)

    def quad(self, pts, col):
        return self.poly(pts, col)

    def circle(self, cx, cy, r, col, n=28):
        return self.poly([(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)], col)

    def ellipse(self, cx, cy, rx, ry, col, n=28, rot=0.0):
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        pts = []
        for i in range(n):
            a = 2 * math.pi * i / n
            x, y = rx * math.cos(a), ry * math.sin(a)
            pts.append((cx + x * c - y * s, cy + x * s + y * c))
        return self.poly(pts, col)

    def ring(self, cx, cy, r, w, col, a0=0, a1=360, n=32):
        """Kreisbogen als Band (Breite w)."""
        n = max(4, int(n * abs(a1 - a0) / 360) + 1)
        outer = [(cx + (r + w / 2) * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
                  cy + (r + w / 2) * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
        inner = [(cx + (r - w / 2) * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
                  cy + (r - w / 2) * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
        if abs(a1 - a0) >= 359.9:
            # geschlossener Ring: in 4 Teilen, damit jedes Polygon konvex genug bleibt
            for k in range(4):
                self.ring(cx, cy, r, w, col, a0 + 90 * k, a0 + 90 * (k + 1), 12)
            return self
        for i in range(n):
            self.poly([outer[i], outer[i + 1], inner[i + 1], inner[i]], col)
        return self

    def star(self, cx, cy, r1, r2, k, col, rot=0.0):
        pts = []
        for i in range(2 * k):
            r = r1 if i % 2 == 0 else r2
            a = rot + math.pi * i / k
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        # Stern als Faecher von Dreiecken (nicht konvex)
        for i in range(2 * k):
            if i % 2 == 0:
                a, b, c = pts[i - 1], pts[i], pts[(i + 1) % (2 * k)]
                self.poly([a, b, c], col)
        self.circle(cx, cy, r2 * 1.02, col, 2 * k)
        return self

    def line(self, x0, y0, x1, y1, w, col):
        dx, dy = x1 - x0, y1 - y0
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln * w / 2, dx / ln * w / 2
        return self.poly([(x0 - nx, y0 - ny), (x1 - nx, y1 - ny), (x1 + nx, y1 + ny), (x0 + nx, y0 + ny)], col)

    def path(self, pts, w, col):
        for a, b in zip(pts, pts[1:]):
            self.line(a[0], a[1], b[0], b[1], w, col)
            self.circle(b[0], b[1], w / 2, col, 8)
        return self

    def text(self, s, x, y, size, col, rot=0.0, italic=True, align="LEFT", valign="BOTTOM",
             outline=None, ow=0.09, maxw=None, bold=True):
        if not s:
            return self
        if maxw:
            tw = text_w(s, size)
            if tw > maxw:
                size *= maxw / tw
        if isinstance(col, (list, tuple)):
            # mehrfarbiger Schriftzug: Buchstabe fuer Buchstabe entlang der (gedrehten) Grundlinie
            tw = text_w(s, size)
            x0 = x - (tw / 2 if align == "CENTER" else tw if align == "RIGHT" else 0)
            c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
            adv = 0.0
            for i, ch in enumerate(s):
                if ch != " ":
                    self.text(ch, x0 + adv * c, y + adv * sn, size, col[i % len(col)], rot, italic, "LEFT", valign, outline, ow, None, bold)
                adv += text_w(ch, size)
            return self
        X, Y = self._p(x, y)
        r = rot + (90 if self.rot90 else 0)
        sh = 0.21 if italic else 0.0
        if outline:
            self.ops.append(("t", s, round(X, 3), round(Y, 3), round(size, 3), outline, round(r, 2), sh, align, valign,
                             0.025 * bold + ow))
        self.ops.append(("t", s, round(X, 3), round(Y, 3), round(size, 3), col, round(r, 2), sh, align, valign,
                         0.025 * bold))
        return self

    def sig(self):
        return hashlib.md5(repr((self.w, self.h, self.res(), self.ops)).encode("utf-8")).hexdigest()

    def res(self):
        px_cm = 51.2
        rx = self.w * px_cm; ry = self.h * px_cm
        f = min(1.0, 1024 / max(rx, ry))
        return max(8, int(rx * f)), max(8, int(ry * f))


class Studio:
    def __init__(self, out_dir):
        self.dir = out_dir
        os.makedirs(out_dir, exist_ok=True)
        self.labels = []
        self.index = {}
        self.rects = {}
        sc = bpy.data.scenes.get("LABEL_STUDIO") or bpy.data.scenes.new("LABEL_STUDIO")
        self.sc = sc
        for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
            try:
                sc.render.engine = eng
                break
            except TypeError:
                pass
        try:
            sc.eevee.taa_render_samples = 8
        except Exception:
            pass
        sc.view_settings.view_transform = "Standard"
        sc.view_settings.look = "None"
        sc.render.film_transparent = True
        sc.render.image_settings.file_format = "PNG"
        sc.render.image_settings.color_mode = "RGBA"
        sc.render.resolution_percentage = 100
        w = bpy.data.worlds.new("LS_World")
        w.color = (0, 0, 0)
        sc.world = w
        m = bpy.data.materials.new("MAT_LS_Emission")
        m.use_nodes = True
        nt = m.node_tree
        nt.nodes.clear()
        oi = nt.nodes.new("ShaderNodeObjectInfo")
        em = nt.nodes.new("ShaderNodeEmission")
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        nt.links.new(oi.outputs["Color"], em.inputs["Color"])
        nt.links.new(em.outputs[0], out.inputs[0])
        self.mat = m
        cd = bpy.data.cameras.new("LS_Cam")
        cd.type = "ORTHO"
        cd.clip_start = 0.001
        cd.clip_end = 20
        self.cam = bpy.data.objects.new("LS_Cam", cd)
        sc.collection.objects.link(self.cam)
        sc.camera = self.cam
        self.n_rendered = 0

    def add(self, L):
        if L.key in self.index:
            raise ValueError("Etikett doppelt: " + L.key)
        self.index[L.key] = len(self.labels)
        self.labels.append(L)

    def has(self, key):
        return key in self.index

    # -------------------------------------------------------------- Rendern
    def _build(self, L):
        objs = []
        z = 0.0
        for op in L.ops:
            if op[0] == "p":
                pts, col = op[1], op[2]
                me = bpy.data.meshes.new("lsp")
                me.from_pydata([(x * CM, y * CM, 0) for x, y in pts], [], [list(range(len(pts)))])
                ob = bpy.data.objects.new("lsp", me)
            else:
                _, s, x, y, size, col, rot, sh, al, va, off = op
                cu = bpy.data.curves.new("lst", "FONT")
                cu.body = s
                cu.size = size * CM
                cu.shear = sh
                cu.align_x = al
                cu.align_y = va
                cu.offset = off * size * CM
                cu.space_line = 0.92
                cu.resolution_u = 6
                ob = bpy.data.objects.new("lst", cu)
                ob.location = (x * CM, y * CM, 0)
                ob.rotation_euler.z = math.radians(rot)
            ob.location.z = z
            z += 0.0002
            ob.color = lin(col)
            ob.data.materials.append(self.mat)
            self.sc.collection.objects.link(ob)
            objs.append(ob)
        return objs

    def render_all(self, force=False):
        sc = self.sc
        for L in self.labels:
            path = os.path.join(self.dir, L.key + ".png")
            sigp = os.path.join(self.dir, L.key + ".sig")
            sig = L.sig()
            if not force and os.path.exists(path) and os.path.exists(sigp) and open(sigp).read() == sig:
                continue
            objs = self._build(L)
            cd = self.cam.data
            cd.ortho_scale = max(L.w, L.h) * CM
            self.cam.location = (L.w * CM / 2, L.h * CM / 2, 5.0)
            rx, ry = L.res()
            sc.render.resolution_x, sc.render.resolution_y = rx, ry
            sc.render.filepath = path
            bpy.ops.render.render(write_still=True, scene=sc.name)
            for ob in objs:
                d = ob.data
                bpy.data.objects.remove(ob, do_unlink=True)
                if isinstance(d, bpy.types.Mesh):
                    bpy.data.meshes.remove(d)
                else:
                    bpy.data.curves.remove(d)
            open(sigp, "w").write(sig)
            self.n_rendered += 1
        print("LABEL_STUDIO: %d Etiketten, %d neu gerendert" % (len(self.labels), self.n_rendered))

    # -------------------------------------------------------------- Atlas
    def build_atlas(self, path, size=4096, pad=3):
        items = []
        for i, L in enumerate(self.labels):
            items.append((i, L.w * L.weight, L.h * L.weight))

        def pack(d):
            # Regal-Packen: nach Hoehe sortiert, Reihen von links nach rechts
            order = sorted(items, key=lambda t: -t[2])
            x = y = rowh = 0
            out = {}
            for i, w, h in order:
                pw = max(4, int(w * d)) + 2 * pad
                ph = max(4, int(h * d)) + 2 * pad
                if pw > size:
                    return None
                if x + pw > size:
                    x = 0; y += rowh; rowh = 0
                if y + ph > size:
                    return None
                out[i] = (x, y, pw, ph)
                x += pw; rowh = max(rowh, ph)
            return out

        lo, hi = 1.0, 200.0
        best = None
        for _ in range(30):
            mid = (lo + hi) / 2
            r = pack(mid)
            if r:
                best, lo = (r, mid), mid
            else:
                hi = mid
        rects, d = best
        print("ATLAS: %d Etiketten, %.1f px/cm (Gewicht 1)" % (len(items), d))
        A = np.zeros((size, size, 4), dtype=np.float32)
        for i, (x, y, pw, ph) in rects.items():
            L = self.labels[i]
            img = bpy.data.images.load(os.path.join(self.dir, L.key + ".png"), check_existing=False)
            w, h = pw - 2 * pad, ph - 2 * pad
            img.scale(w, h)
            px = np.empty(w * h * 4, dtype=np.float32)
            img.pixels.foreach_get(px)
            px = px.reshape(h, w, 4)
            px = np.pad(px, ((pad, pad), (pad, pad), (0, 0)), mode="edge")
            A[y:y + ph, x:x + pw] = px
            bpy.data.images.remove(img)
            self.rects[i] = ((x + pad + 0.5) / size, (y + pad + 0.5) / size, (w - 1) / size, (h - 1) / size)
        img = bpy.data.images.get("FW_Atlas") or bpy.data.images.new("FW_Atlas", size, size, alpha=True)
        img.pixels.foreach_set(A.ravel())
        img.filepath_raw = path
        img.file_format = "PNG"
        img.save()
        img.pack()
        self.atlas = img
        return img


# ================================================================== Materialien
MATS = {}

def _bsdf(m):
    return m.node_tree.nodes.get("Principled BSDF")

def _set(b, k, v):
    if k in b.inputs:
        b.inputs[k].default_value = v

def col_mat(hexc, rough=0.5, metal=0.0, name=None, alpha=1.0, coat=0.0):
    key = name or "MAT_FW_C_%s_%02d_%02d" % (hexc.lstrip("#"), int(rough * 100) // 5 * 5, int(metal * 100) // 10 * 10)
    if alpha < 1:
        key += "_A%02d" % int(alpha * 100)
    if key in MATS:
        return MATS[key]
    m = bpy.data.materials.new(key)
    m.use_nodes = True
    b = _bsdf(m)
    _set(b, "Base Color", lin(hexc)); _set(b, "Roughness", rough); _set(b, "Metallic", metal)
    _set(b, "Coat Weight", coat)
    if alpha < 1:
        _set(b, "Alpha", alpha)
        m.surface_render_method = "BLENDED"
        m.use_backface_culling = False
    m.diffuse_color = lin(hexc)
    MATS[key] = m
    return m

def atlas_mat(kind, atlas):
    """kind: gloss (Folienkaschierung), matt (Pappe), film (klare Folie mit Druck), metal, holo."""
    key = "MAT_FW_Print_" + kind.capitalize()
    if key in MATS:
        return MATS[key]
    m = bpy.data.materials.new(key)
    m.use_nodes = True
    nt = m.node_tree
    b = _bsdf(m)
    t = nt.nodes.new("ShaderNodeTexImage")
    t.image = atlas
    t.interpolation = "Linear"
    t.location = (-500, 200)
    if kind == "holo":
        # holografische Glitzerfolie: Rauschen -> Regenbogen, mit dem Druck gemischt
        tc = nt.nodes.new("ShaderNodeTexCoord")
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 180.0
        nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
        hs = nt.nodes.new("ShaderNodeHueSaturation")
        hs.inputs["Saturation"].default_value = 1.4
        nt.links.new(t.outputs[0], hs.inputs["Color"])
        nt.links.new(nz.outputs["Fac"], hs.inputs["Hue"])
        nt.links.new(hs.outputs[0], b.inputs["Base Color"])
        _set(b, "Metallic", 0.85); _set(b, "Roughness", 0.15)
    else:
        nt.links.new(t.outputs[0], b.inputs["Base Color"])
    if kind == "gloss":
        _set(b, "Roughness", 0.25); _set(b, "Coat Weight", 0.3)
    elif kind == "matt":
        _set(b, "Roughness", 0.55); _set(b, "Specular IOR Level", 0.3)
    elif kind == "metal":
        _set(b, "Roughness", 0.3); _set(b, "Metallic", 0.8)
    elif kind == "film":
        # klare Folie: nur der Aufdruck ist deckend (Alpha des Etiketts), leichte Knitterfalten als Bump
        mx = nt.nodes.new("ShaderNodeMath"); mx.operation = "MAXIMUM"
        mx.inputs[1].default_value = 0.16
        nt.links.new(t.outputs["Alpha"], mx.inputs[0])
        nt.links.new(mx.outputs[0], b.inputs["Alpha"])
        _set(b, "Roughness", 0.05); _set(b, "Coat Weight", 0.8); _set(b, "IOR", 1.45)
        tc = nt.nodes.new("ShaderNodeTexCoord")
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 9.0; nz.inputs["Detail"].default_value = 2.0
        bp = nt.nodes.new("ShaderNodeBump")
        bp.inputs["Strength"].default_value = 0.2; bp.inputs["Distance"].default_value = 0.004
        nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
        nt.links.new(nz.outputs["Fac"], bp.inputs["Height"])
        nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
        if "Coat Normal" in b.inputs:
            nt.links.new(bp.outputs["Normal"], b.inputs["Coat Normal"])
        m.surface_render_method = "BLENDED"
        m.use_backface_culling = False
    m.diffuse_color = (0.6, 0.6, 0.6, 1)
    MATS[key] = m
    return m

# Platzhalter-Objekte fuer die Druckmaterialien (werden erst nach dem Atlas erzeugt)
GLOSS, MATT, FILM, METAL, HOLO = "gloss", "matt", "film", "metal", "holo"
PRINT_KINDS = (GLOSS, MATT, FILM, METAL, HOLO)


# ================================================================== Geometrie (in cm)
class Geo:
    """Sammelt Flaechen einer Vorlage. Flaechen tragen entweder ein Etikett (Schluessel + Druckart)
    oder ein Farbmaterial. UVs zuerst etikett-lokal (0..1), nach dem Atlas umgerechnet."""
    ALL = []

    def __init__(self, name, studio):
        self.name, self.st = name, studio
        self.bm = bmesh.new()
        self.uv = self.bm.loops.layers.uv.new("UVMap")
        self.lb = self.bm.faces.layers.int.new("lbl")
        self.slots = []
        self.M = None
        Geo.ALL.append(self)

    def slot(self, m):
        if m not in self.slots:
            self.slots.append(m)
        return self.slots.index(m)

    def _v(self, co):
        co = Vector(co)
        if self.M is not None:
            co = self.M @ co
        return self.bm.verts.new(co)

    def face(self, cos, uvs, surf, smooth=False):
        """surf: (label_key, druckart) oder Material."""
        vs = [self._v(c) for c in cos]
        try:
            f = self.bm.faces.new(vs)
        except ValueError:
            return None
        self._paint(f, uvs, surf)
        f.smooth = smooth
        return f

    def _paint(self, f, uvs, surf):
        if isinstance(surf, tuple):
            key, kind = surf
            f[self.lb] = self.st.index[key] + 1
            f.material_index = self.slot(kind)
        else:
            f[self.lb] = 0
            f.material_index = self.slot(surf)
        for lp, uv in zip(f.loops, uvs):
            lp[self.uv].uv = uv

    # ---------------------------------------------------------- Grundkoerper
    def box(self, B, T, H, faces, c=(0, 0, 0)):
        """Quader, Ursprung Mitte unten (c), Front -Y. faces: dict f,b,l,r,t,u -> surf."""
        x0, x1 = c[0] - B / 2, c[0] + B / 2
        y0, y1 = c[1] - T / 2, c[1] + T / 2
        z0, z1 = c[2], c[2] + H
        q = [(0, 0), (1, 0), (1, 1), (0, 1)]
        self.face([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], q, faces["f"])
        self.face([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], q, faces.get("r", faces["f"]))
        self.face([(x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)], q, faces.get("b", faces["f"]))
        self.face([(x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)], q, faces.get("l", faces["f"]))
        self.face([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], q, faces.get("t", faces["f"]))
        self.face([(x0, y1, z0), (x1, y1, z0), (x1, y0, z0), (x0, y0, z0)], q, faces.get("u", faces["f"]))

    def cyl(self, r0, r1, z0, z1, side, top=None, bottom=None, segs=12, c=(0, 0), smooth=True, v0=0.0, v1=1.0):
        """Zylinder/Kegelstumpf um Z. Etikett rundum: u = 0.5 zeigt nach -Y (Front).
        top/bottom: surf fuer die Deckel (Etikett als Quadrat ueber die Scheibe)."""
        ang = [math.radians(90 + 360 * i / segs) for i in range(segs + 1)]
        p0 = [(c[0] + r0 * math.cos(a), c[1] + r0 * math.sin(a), z0) for a in ang]
        p1 = [(c[0] + r1 * math.cos(a), c[1] + r1 * math.sin(a), z1) for a in ang]
        for i in range(segs):
            if r1 > 1e-6 and r0 > 1e-6:
                self.face([p0[i], p0[i + 1], p1[i + 1], p1[i]],
                          [(i / segs, v0), ((i + 1) / segs, v0), ((i + 1) / segs, v1), (i / segs, v1)], side, smooth)
            elif r1 <= 1e-6:
                self.face([p0[i], p0[i + 1], (c[0], c[1], z1)],
                          [(i / segs, v0), ((i + 1) / segs, v0), ((i + 0.5) / segs, v1)], side, smooth)
            else:
                self.face([p0[i], p0[i + 1], p1[i]],
                          [(i / segs, v0), ((i + 1) / segs, v0), ((i + 0.5) / segs, v1)], side, smooth)
        if top is not None and r1 > 1e-6:
            uv = [(0.5 + math.cos(a) / 2, 0.5 + math.sin(a) / 2) for a in ang[:-1]]
            self.face(p1[:-1], uv, top)
        if bottom is not None and r0 > 1e-6:
            uv = [(0.5 + math.cos(a) / 2, 0.5 - math.sin(a) / 2) for a in ang[:-1]][::-1]
            self.face(p0[:-1][::-1], uv, bottom)

    def prism3(self, side_len, H, sides, top, bottom):
        """Gleichseitiges Dreiecks-Prisma, eine Seite zeigt nach -Y. sides: Liste von 3 surf."""
        R = side_len / math.sqrt(3)
        ang = [math.radians(-90 - 60 + 120 * i) for i in range(3)]   # Ecken: Front-Kante zwischen Ecke 0 und 1
        P = [(R * math.cos(a), R * math.sin(a)) for a in ang]
        # Ecken so drehen, dass Kante 0-1 waagerecht vorn liegt
        P = [(x, y) for x, y in P]
        q = [(0, 0), (1, 0), (1, 1), (0, 1)]
        for i in range(3):
            a, b = P[i], P[(i + 1) % 3]
            self.face([(a[0], a[1], 0), (b[0], b[1], 0), (b[0], b[1], H), (a[0], a[1], H)], q, sides[i])
        uvt = [(0.5 + x / (2 * R), 0.5 + y / (2 * R)) for x, y in P]
        self.face([(x, y, H) for x, y in P], uvt, top)
        self.face([(x, y, 0) for x, y in P][::-1], uvt[::-1], bottom)

    def bevel(self, w=0.15):
        bm = self.bm
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
        edges = [e for e in bm.edges if e.calc_face_angle(0) > math.radians(30)]
        if not edges:
            return
        bmesh.ops.bevel(bm, geom=edges + list({v for e in edges for v in e.verts}), offset=w, segments=1,
                        profile=0.5, affect="EDGES", clamp_overlap=True)
        # neue Fasenflaechen ohne Etikett: Etikett/Material der groessten Nachbarflaeche
        for f in bm.faces:
            if f[self.lb] == 0 and isinstance(self.slots[f.material_index], str):
                nb = [g for e in f.edges for g in e.link_faces if g is not f]
                if nb:
                    g = max(nb, key=lambda g: g.calc_area())
                    if g.calc_area() > f.calc_area() * 2:
                        f[self.lb] = g[self.lb]
                        f.material_index = g.material_index

    # ---------------------------------------------------------- Abschluss
    def finish(self, atlas, rects):
        bm = self.bm
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.002)
        for e in bm.edges:
            if len(e.link_faces) == 2 and e.calc_face_angle(0) > math.radians(40):
                e.smooth = False
        for f in bm.faces:
            k = f[self.lb]
            if k > 0:
                x, y, w, h = rects[k - 1]
                for lp in f.loops:
                    u, v = lp[self.uv].uv
                    u = min(1.0, max(0.0, u)); v = min(1.0, max(0.0, v))
                    lp[self.uv].uv = (x + u * w, y + v * h)
        bmesh.ops.scale(bm, vec=(CM, CM, CM), verts=bm.verts)
        bm.faces.layers.int.remove(self.lb)
        me = bpy.data.meshes.new(self.name)
        bm.to_mesh(me)
        bm.free()
        for s in self.slots:
            me.materials.append(atlas_mat(s, atlas) if isinstance(s, str) else s)
        self.mesh = me
        return me


def xf(loc=(0, 0, 0), rz=0.0, rx=0.0, ry=0.0):
    """Matrix in cm (Rotation in Grad): erst X, dann Y, dann Z, dann Verschieben."""
    return (Matrix.Translation(loc) @ Matrix.Rotation(math.radians(rz), 4, "Z")
            @ Matrix.Rotation(math.radians(ry), 4, "Y") @ Matrix.Rotation(math.radians(rx), 4, "X"))
