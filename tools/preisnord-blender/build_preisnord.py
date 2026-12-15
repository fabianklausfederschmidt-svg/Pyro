# Blender-Version: 5.3 (getestet mit "blender --background --python build_preisnord.py")
"""
PREISNORD - fiktiver Discounter (zweiter Markt neben SPARFIX), Szene am 29.12. um 6:00 Uhr.
Gebaut nach den Bauanleitungen von Fabian:
    Teil 1  blender-nord-1-aussen.md       -> build_exterior()
    Teil 2  blender-nord-2-einrichtung.md  -> build_fixtures()
    Teil 3  blender-nord-3-produkte.md     -> build_products()

Ausfuehren (in diesem Ordner):
    blender --background --python build_preisnord.py

Umgebungsvariablen (optional):
    PN_NORENDER=1              keine Kontrollbilder rendern
    PN_RENDER_ONLY=a,b         nur diese Kontrollbilder (Dateiname ohne .png, z. B. nord_top)
    PN_PARTS=1,2,3             nur diese Teile bauen (Standard: alle)
    PN_SKIP=og,tk,...          einzelne Waren-Abteilungen auslassen (Kuerzel siehe DEPARTMENTS)

Konventionen: 1 BU = 1 m, Z oben. Ursprung = vordere linke Aussenecke des Gebaeudes,
Front mit Eingang bei y = 0, zeigt nach -Y. Kein echter Markenname, kein echtes Logo:
nur "PREISNORD" und die erfundenen Marken aus Teil 3.

Abweichungen von den Anleitungen (dort als Annahmen ausdruecklich anpassbar):
  Teil 1
  * Stele und Schild "Kundenparkplatz" stehen auf dem Gruenstreifen hinter der Einfahrt (y -42),
    bei (-3, -40) bzw. (-1, -40) stuenden sie in der Einfahrt/Fahrgasse.
  * Ladesaeule auf dem Gehweg (50, -2.6), bei y -5 stuende sie mitten im Stellplatz.
  * Behinderten-/Eltern-Kind-Plaetze bei x 12-31 (x 2-12 ist laut Anleitung frei fuer Tuer und Wagenbox).
  * Gruenstreifen an den Reihenenden (x -10..-8.5 und 52.5..54), dort auch die 8 Baeume.
  * Pflaster/Gehweg mit Oberkante 0.03 statt 0.01 (Bordstein-Wirkung), Matte darauf.
  * Glas als Alpha-Glas (Transmission rendert in Eevee bei Tueren/Scheiben schwarz, siehe SPARFIX).
  * Lichtwerte: Laternen 3000 W statt 800 W, Vordach-Downlights 150 W statt 80 W (sonst zu dunkel in Eevee).
  Teil 2
  * Kasse: Kassierplatz als Aussparung im 1.0-m-Tisch, Packablage am Suedende in Tischbreite
    (L-Fuss nach Osten wuerde den Kassengang der Nachbarkasse sperren; Entscheidung von Fabian).
  * NX_Produce_Promo 1.083 statt 1.25 breit (3 Module + 0.15 Blende = 3.4 m, wie die Lage verlangt).
  * Baguette-Korb Durchmesser 0.30 statt 0.40 (steht vor der Backstation, Wandgang bleibt frei).
  Teil 3
  * Waren in Geometry-Nodes-Instanzen ihrer Vorlage (auch Einzelstuecke), hintere Reihen als _LOD-Vorlage.
  * Ware hoeher als das Fach wird minimal gestaucht statt durch den Boden zu ragen (Liste in der Konsole).
  * Aktionstische tragen Feuerwerk (Vorlagen wie im Projekt Pyroaufstellung/SPARFIX; Entscheidung von Fabian).
  Teil 4 (blender-nord-4-produkte-realistisch.md, Schalter REAL; PN_PARTS=1,2,3 baut ohne Teil 4)
  * Formaenderungen der ✓-Waren greifen schon beim Bau der Vorlagen; refine_products() macht danach Fasen,
    Roughness-Maps, Etiketten-Atlanten (512/256 px), Entsaettigung, AgX-Look und erzeugt erst dann die Instanzen.
  * Cornflakes 1 Lage hoch auf dem untersten Boden (3 Lagen passen nicht unter den Boden 0.45; Entscheidung Fabian).
  * PRICE_RAIL_COLOR = "mix30": Gondelreihen A1 und A3 (8 von 24 Modulen) mit dunkelgrauen Leisten (Entscheidung Fabian).
  * Folie/PET/Glas als Alpha "Blended" statt Transmission (Eevee), Rueckseiten aus. Bevel-Node entfaellt (wirkt in
    Eevee nicht), stattdessen echte 2-mm-Fasen auf den Vorlagen, wo die Dreiecks-Grenze es erlaubt.
  * Mindest-Schrift 6 mm statt 1 cm (sonst bleiben schmale Packungen wie Milchkartons ohne Aufschrift).
  * Budget (Abschnitt 8): PET-Taille gestrichen, Dosen 10 Segmente ohne Aufreissring, verdeckte Reihen als _LOD.
  * H-Milch, Bio-Joghurt, Brie, Bio-Lyoner, Bio-Hack, Orangennektar haben in Teil 4 keinen Platz: H-Milch K&M-Modul 1
    unten, Bio-Joghurt Modul 2 z 0.65, Brie D3 z 0.90, Lyoner Wurst-Modul 1-2, Bio-Hack Fleisch-Modul 2, Nektar D1-O.
  * Wellpappe-Tray ohne ausgefranste Oberkante (Alpha-Zacken 2 mm weggelassen).
"""
import bpy, bmesh, math, random, os, time
import numpy as np
from mathutils import Vector, Matrix, Euler

print("Blender", bpy.app.version_string)
T0 = time.time()

HERE = os.path.dirname(os.path.abspath(__file__))
RENDER_DIR = os.path.join(HERE, "renders")
RENDER = os.environ.get("PN_NORENDER") is None
PARTS = set((os.environ.get("PN_PARTS") or "1,2,3,4").split(","))
REAL = "4" in PARTS and "3" in PARTS          # Teil 4: Waren realistischer
PRICE_RAIL_COLOR = os.environ.get("PN_RAIL", "mix30")   # "blau", "grau" oder "mix30" (30 % der Gondeln dunkelgrau)
SKIP = set(s.strip().lower() for s in (os.environ.get("PN_SKIP") or "").split(",") if s.strip())
random.seed(2912)

COLL = {}
M = {}

def log(*a):
    print(f"[{time.time() - T0:6.1f}s]", *a)

# =============================================================== Helfer
def srgb_to_lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def hexcol(h):
    h = h.lstrip("#")
    return tuple(srgb_to_lin(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4))

def _alpha_ready(m, blended=False):
    """Alpha-Materialien: Gitter/Lochblech 'Dithered' (harte Kanten), Glas/Folie 'Blended' (kein Rauschen)."""
    for attr, val in (("surface_render_method", 'BLENDED' if blended else 'DITHERED'),
                      ("blend_method", 'BLEND' if blended else 'HASHED')):
        try:
            setattr(m, attr, val)
        except Exception:
            pass

def principled(name, hx, rough=0.5, metal=0.0, transmission=0.0, emit=None, strength=0.0, alpha=None):
    if not name.startswith("MAT_"):
        name = "MAT_" + name
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    col = hexcol(hx)
    def s(k, v):
        if k in b.inputs:
            b.inputs[k].default_value = v
    s("Base Color", (*col, 1)); s("Roughness", rough); s("Metallic", metal)
    if transmission:
        s("Transmission Weight", transmission); s("IOR", 1.45)
    if emit:
        s("Emission Color", (*hexcol(emit), 1)); s("Emission Strength", strength)
    if alpha is not None:
        s("Alpha", alpha); _alpha_ready(m, blended=True)
    m.diffuse_color = (*col, 1 if alpha is None else max(alpha, 0.2))
    return m

def bsdf(m):
    return m.node_tree.nodes.get("Principled BSDF")

def _math(nt, op, a, b=None):
    n = nt.nodes.new("ShaderNodeMath"); n.operation = op
    for i, v in enumerate((a, b)):
        if v is None:
            continue
        if isinstance(v, (int, float)):
            n.inputs[i].default_value = v
        else:
            nt.links.new(v, n.inputs[i])
    return n.outputs[0]

def _coords(nt, space="Object"):
    if space == "World":
        g = nt.nodes.new("ShaderNodeNewGeometry"); out = g.outputs["Position"]
    else:
        g = nt.nodes.new("ShaderNodeTexCoord"); out = g.outputs["Object"]
    sep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(out, sep.inputs[0])
    return sep

def add_brick(m, bw, bh, mortar, joint_hex, space="World", axes="XY", bump=0.0, offset=0.5):
    """Fugenraster (Fliesen, Pflaster) per Brick-Texture in Base Color, optional als Bump."""
    nt = m.node_tree; b = bsdf(m)
    sep = _coords(nt, space)
    cmb = nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(sep.outputs[axes[0]], cmb.inputs["X"]); nt.links.new(sep.outputs[axes[1]], cmb.inputs["Y"])
    br = nt.nodes.new("ShaderNodeTexBrick")
    br.offset = offset; br.squash = 1.0
    br.inputs["Scale"].default_value = 1.0
    br.inputs["Brick Width"].default_value = bw
    br.inputs["Row Height"].default_value = bh
    br.inputs["Mortar Size"].default_value = mortar
    base = b.inputs["Base Color"].default_value[:]
    br.inputs["Color1"].default_value = base
    br.inputs["Color2"].default_value = base
    br.inputs["Mortar"].default_value = (*hexcol(joint_hex), 1)
    nt.links.new(cmb.outputs[0], br.inputs["Vector"])
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"])
    if bump:
        bp = nt.nodes.new("ShaderNodeBump")
        bp.inputs["Strength"].default_value = bump
        bp.inputs["Distance"].default_value = 0.005
        nt.links.new(_math(nt, 'SUBTRACT', 1.0, br.outputs["Fac"]), bp.inputs["Height"])
        nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])

def add_perforation(m, pitch=0.015, hole_d=0.006, axes=("X", "Z")):
    """Lochblech als Alpha-Muster in der lokalen Ebene axes (Objektkoordinaten)."""
    nt = m.node_tree; b = bsdf(m)
    sep = _coords(nt)
    fa = _math(nt, 'SUBTRACT', _math(nt, 'FRACT', _math(nt, 'DIVIDE', sep.outputs[axes[0]], pitch)), 0.5)
    fb = _math(nt, 'SUBTRACT', _math(nt, 'FRACT', _math(nt, 'DIVIDE', sep.outputs[axes[1]], pitch)), 0.5)
    d = _math(nt, 'SQRT', _math(nt, 'ADD', _math(nt, 'MULTIPLY', fa, fa), _math(nt, 'MULTIPLY', fb, fb)))
    nt.links.new(_math(nt, 'GREATER_THAN', d, hole_d / 2 / pitch), b.inputs["Alpha"])
    _alpha_ready(m)

def add_grid_alpha(m, pitch, wire, space="Object"):
    """Drahtgitter als Alpha: sichtbar, wo eine der drei Koordinaten nahe an einem Gitterstab liegt
    (funktioniert fuer Flaechen in jeder Achsrichtung)."""
    nt = m.node_tree; b = bsdf(m)
    sep = _coords(nt, space)
    f = wire / pitch
    def near(out):
        fr = _math(nt, 'FRACT', _math(nt, 'DIVIDE', out, pitch))
        return _math(nt, 'LESS_THAN', fr, f)
    a = _math(nt, 'MAXIMUM', near(sep.outputs["X"]), near(sep.outputs["Y"]))
    a = _math(nt, 'MAXIMUM', a, near(sep.outputs["Z"]))
    nt.links.new(a, b.inputs["Alpha"])
    _alpha_ready(m)


class MB:
    """Sammelt Boxen/Staebe/Zylinder in einem bmesh -> ein Mesh mit mehreren Materialien.
    bevel > 0: grosse Boxen bekommen eine Fase (nur Vorlagen)."""
    def __init__(self, bevel=0.0):
        self.bm = bmesh.new()
        self.mats = []
        self.bevel = bevel
        self.uvl = self.bm.loops.layers.uv.verify()

    def _mi(self, m):
        if m not in self.mats:
            self.mats.append(m)
        return self.mats.index(m)

    def _tag(self, verts, m):
        mi = self._mi(m)
        for f in {f for v in verts for f in v.link_faces}:
            f.material_index = mi

    def _cube(self, mat4, dims, m, bevel=None):
        res = bmesh.ops.create_cube(self.bm, size=1.0, matrix=mat4)
        self._tag(res['verts'], m)
        bv = self.bevel if bevel is None else bevel
        if bv and min(abs(d) for d in dims) >= 2.5 * bv:
            edges = list({e for v in res['verts'] for e in v.link_edges})
            bmesh.ops.bevel(self.bm, geom=res['verts'] + edges, offset=bv, offset_type='OFFSET',
                            segments=1, profile=0.5, affect='EDGES', clamp_overlap=True)

    def box(self, dims, center, m, rot=(0, 0, 0), bevel=None):
        mat4 = Matrix.Translation(center) @ Euler(rot).to_matrix().to_4x4() @ Matrix.Diagonal((*dims, 1))
        self._cube(mat4, dims, m, bevel)

    def box_m(self, dims, matrix, m, bevel=None):
        self._cube(matrix @ Matrix.Diagonal((*dims, 1)), dims, m, bevel)

    def rod(self, p1, p2, r, m, seg=4):
        p1, p2 = Vector(p1), Vector(p2)
        d = p2 - p1
        if d.length < 1e-6:
            return
        mat4 = Matrix.Translation((p1 + p2) / 2) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
        res = bmesh.ops.create_cone(self.bm, cap_ends=True, cap_tris=False, segments=seg,
                                    radius1=r, radius2=r, depth=d.length, matrix=mat4)
        self._tag(res['verts'], m)

    def cyl(self, r, depth, center, m, seg=12, axis='Z', r2=None, matrix=None):
        R = {'Z': Matrix.Identity(4),
             'X': Matrix.Rotation(math.radians(90), 4, 'Y'),
             'Y': Matrix.Rotation(math.radians(90), 4, 'X')}[axis]
        mm = Matrix.Translation(center) @ R
        if matrix is not None:
            mm = matrix @ mm
        res = bmesh.ops.create_cone(self.bm, cap_ends=True, cap_tris=False, segments=seg,
                                    radius1=r, radius2=(r if r2 is None else r2), depth=depth, matrix=mm)
        self._tag(res['verts'], m)
        self._smooth(res['verts'], only_quads=True)

    def _smooth(self, verts, only_quads=False):
        """Rundkoerper weich schattieren (Mantel), Deckel bleiben flach -> scharfe Kante am Rand."""
        for f in {f for v in verts for f in v.link_faces}:
            if not only_quads or len(f.verts) == 4:
                f.smooth = True

    def sphere(self, r, center, m, seg=8, rings=5, scale=(1, 1, 1), matrix=None):
        mm = Matrix.Translation(center) @ Matrix.Diagonal((*scale, 1))
        if matrix is not None:
            mm = matrix @ mm
        res = bmesh.ops.create_uvsphere(self.bm, u_segments=seg, v_segments=rings, radius=r, matrix=mm)
        self._tag(res['verts'], m)
        self._smooth(res['verts'])

    def ico(self, r, center, m, subd=1, scale=(1, 1, 1)):
        mm = Matrix.Translation(center) @ Matrix.Diagonal((*scale, 1))
        res = bmesh.ops.create_icosphere(self.bm, subdivisions=subd, radius=r, matrix=mm)
        self._tag(res['verts'], m)
        return res['verts']

    def torus(self, R, r, center, m, seg=12, rseg=6, matrix=None):
        mm = Matrix.Translation(center)
        if matrix is not None:
            mm = matrix @ mm
        vs = []
        for i in range(seg):
            a = 2 * math.pi * i / seg
            for j in range(rseg):
                b = 2 * math.pi * j / rseg
                p = Vector(((R + r * math.cos(b)) * math.cos(a), (R + r * math.cos(b)) * math.sin(a), r * math.sin(b)))
                vs.append(self.bm.verts.new(mm @ p))
        for i in range(seg):
            for j in range(rseg):
                a = vs[i * rseg + j]; b_ = vs[((i + 1) % seg) * rseg + j]
                c = vs[((i + 1) % seg) * rseg + (j + 1) % rseg]; d = vs[i * rseg + (j + 1) % rseg]
                self.bm.faces.new((a, b_, c, d))
        self._tag(vs, m)
        self._smooth(vs)

    def poly(self, verts, faces, m):
        vs = [self.bm.verts.new(v) for v in verts]
        for f in faces:
            self.bm.faces.new([vs[i] for i in f])
        self._tag(vs, m)

    def quad_uv(self, pts, uv, m):
        """Viereck pts (4 Punkte, gegen den Uhrzeigersinn von aussen), uv = (u0, v0, u1, v1)."""
        u0, v0, u1, v1 = uv
        vs = [self.bm.verts.new(p) for p in pts]
        f = self.bm.faces.new(vs)
        for lp, (u, v) in zip(f.loops, ((u0, v0), (u1, v0), (u1, v1), (u0, v1))):
            lp[self.uvl].uv = (u, v)
        f.material_index = self._mi(m)
        return f

    def prism_x(self, prof, x0, x1, m):
        """Profil (y, z) zwischen x0 und x1 extrudieren."""
        n = len(prof)
        v = [(x0, y, z) for y, z in prof] + [(x1, y, z) for y, z in prof]
        f = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + \
            [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
        self.poly(v, f, m)

    def prism_y(self, prof, y0, y1, m):
        """Profil (x, z) zwischen y0 und y1 extrudieren."""
        n = len(prof)
        v = [(x, y0, z) for x, z in prof] + [(x, y1, z) for x, z in prof]
        f = [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + \
            [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]
        self.poly(v, f, m)

    def lathe(self, prof, m, seg=12, uv=None, uv_rows=None, matrix=None, mats=None, ring=False):
        """Rotationskoerper aus Profil [(r, z), ...] (unten nach oben). uv_rows = (i0, i1): Ringe i0..i1
        bekommen das Etikett uv (vordere Haelfte 0..1, hintere gespiegelt). mats[i] = Material je Band.
        ring=True (Teil 4): Etikett als eigener Ring 0.3 mm ueber dem Koerper, Koerper darunter in Koerperfarbe."""
        if ring and uv and uv_rows and mats:
            i0, i1 = uv_rows
            lab_m = mats[i0]
            body_m = next((x for x in mats if x is not lab_m), m)
            mats2 = [body_m if (i0 <= i < i1) else x for i, x in enumerate(mats)]
            self.lathe(prof, m, seg, None, None, matrix, mats2)
            mm = matrix or Matrix.Identity(4)
            rows = []
            for r, z in prof[i0:i1 + 1]:
                rows.append([self.bm.verts.new(mm @ Vector(((r + 0.0003) * math.cos(-math.pi + 2 * math.pi * k / seg),
                                                            (r + 0.0003) * math.sin(-math.pi + 2 * math.pi * k / seg), z)))
                             for k in range(seg)])
            u0, v0, u1, v1 = uv
            mi = self._mi(lab_m)
            for j in range(len(rows) - 1):
                for k in range(seg):
                    k2 = (k + 1) % seg
                    f = self.bm.faces.new((rows[j][k], rows[j][k2], rows[j + 1][k2], rows[j + 1][k]))
                    f.material_index = mi; f.smooth = True
                    def U(kk):
                        t = kk / seg
                        t = 2 * t if t <= 0.5 else 2 * (1 - t)
                        return u0 + (u1 - u0) * t
                    a0, a1 = j / (len(rows) - 1), (j + 1) / (len(rows) - 1)
                    for lp, (uu, vv) in zip(f.loops, ((U(k), a0), (U(k + 1), a0), (U(k + 1), a1), (U(k), a1))):
                        lp[self.uvl].uv = (uu, v0 + (v1 - v0) * vv)
            return []
        mm = matrix or Matrix.Identity(4)
        rings = []
        for r, z in prof:
            ring = []
            for k in range(seg):
                a = -math.pi + 2 * math.pi * k / seg
                ring.append(self.bm.verts.new(mm @ Vector((r * math.cos(a), r * math.sin(a), z))))
            rings.append(ring)
        allv = [v for r in rings for v in r]
        for i in range(len(prof) - 1):
            mat = (mats[i] if mats else m)
            mi = self._mi(mat)
            for k in range(seg):
                k2 = (k + 1) % seg
                f = self.bm.faces.new((rings[i][k], rings[i][k2], rings[i + 1][k2], rings[i + 1][k]))
                f.material_index = mi; f.smooth = True
                if uv and uv_rows and uv_rows[0] <= i < uv_rows[1]:
                    u0, v0, u1, v1 = uv
                    def U(kk):
                        t = kk / seg            # 0 bei -180 Grad (links), 0.5 bei 0 Grad (rechts)
                        t = 2 * t if t <= 0.5 else 2 * (1 - t)
                        return u0 + (u1 - u0) * t
                    zi0 = (i - uv_rows[0]) / (uv_rows[1] - uv_rows[0])
                    zi1 = (i + 1 - uv_rows[0]) / (uv_rows[1] - uv_rows[0])
                    kk2 = k + 1
                    for lp, (uu, vv) in zip(f.loops, ((U(k), zi0), (U(kk2), zi0), (U(kk2), zi1), (U(k), zi1))):
                        lp[self.uvl].uv = (uu, v0 + (v1 - v0) * vv)
        # Deckel
        if prof[0][0] > 1e-4:
            f = self.bm.faces.new(rings[0][::-1]); f.material_index = self._mi(mats[0] if mats else m)
        if prof[-1][0] > 1e-4:
            f = self.bm.faces.new(rings[-1]); f.material_index = self._mi(mats[-1] if mats else m)
        return allv

    def poly_uv(self, pts, uvs, m):
        """Beliebige Flaeche mit UV je Punkt."""
        vs = [self.bm.verts.new(p) for p in pts]
        f = self.bm.faces.new(vs)
        for lp, uv in zip(f.loops, uvs):
            lp[self.uvl].uv = uv
        f.material_index = self._mi(m)
        return f

    def add_mesh(self, me, matrix):
        """Mesh mit Materialien und UVs uebernehmen."""
        vs = [self.bm.verts.new(matrix @ v.co) for v in me.vertices]
        src = me.uv_layers.active
        for pl in me.polygons:
            try:
                f = self.bm.faces.new([vs[i] for i in pl.vertices])
            except ValueError:
                continue
            m = me.materials[pl.material_index]
            f.material_index = self._mi(m)
            if src:
                for lp, li in zip(f.loops, pl.loop_indices):
                    lp[self.uvl].uv = src.data[li].uv

    def text(self, body, size, matrix, m, extrude=0.01, res=None, font=None):
        me = text_mesh("TMP_Text", body, size, m, extrude, res=res, font=font)
        self.add_mesh(me, matrix)
        bpy.data.meshes.remove(me)

    def tris(self):
        return sum(len(f.verts) - 2 for f in self.bm.faces)

    def mesh(self, name):
        bmesh.ops.recalc_face_normals(self.bm, faces=self.bm.faces[:])
        me = bpy.data.meshes.new(name)
        self.bm.to_mesh(me)
        self.bm.free()
        for m in self.mats:
            me.materials.append(m)
        return me


def obj(name, me, coll, loc=(0, 0, 0), rot=(0, 0, 0)):
    o = bpy.data.objects.new(name, me)
    o.location = loc
    o.rotation_euler = rot
    coll.objects.link(o)
    return o

def obj_m(name, me, coll, matrix):
    o = bpy.data.objects.new(name, me)
    o.matrix_world = matrix
    coll.objects.link(o)
    return o

def box_mesh(name, dims, m):
    mb = MB(); mb.box(dims, (0, 0, 0), m)
    return mb.mesh(name)

def single_box(name, dims, loc, m, coll, rot=(0, 0, 0)):
    return obj(name, box_mesh(name, dims, m), coll, loc, rot)

def W(loc, rot_z_deg=0.0):
    return Matrix.Translation(loc) @ Matrix.Rotation(math.radians(rot_z_deg), 4, 'Z')

def Tr(x, y, z): return Matrix.Translation((x, y, z))
def Rz(deg): return Matrix.Rotation(math.radians(deg), 4, 'Z')
def Rx(deg): return Matrix.Rotation(math.radians(deg), 4, 'X')
def Ry(deg): return Matrix.Rotation(math.radians(deg), 4, 'Y')

FONTS = {}
def font(kind="bold"):
    if kind not in FONTS:
        path = {"bold": r"C:\Windows\Fonts\arialbd.ttf", "regular": r"C:\Windows\Fonts\arial.ttf",
                "script": r"C:\Windows\Fonts\segoescb.ttf", "narrow": r"C:\Windows\Fonts\ARIALNB.TTF",
                "serif": r"C:\Windows\Fonts\georgiab.ttf"}[kind]
        FONTS[kind] = bpy.data.fonts.load(path) if os.path.exists(path) else None
    return FONTS[kind]

def text_mesh(name, body, size, m, extrude=0.01, res=None, font=None):
    """Text als echtes Mesh (zentriert). res = Kurvenaufloesung (Low-Poly)."""
    cu = bpy.data.curves.new(name + "_curve", 'FONT')
    cu.body = body; cu.size = size; cu.extrude = extrude
    if font is not None:
        cu.font = font
    if res:
        cu.resolution_u = res
    cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    tmp = bpy.data.objects.new(name + "_tmp", cu)
    bpy.context.scene.collection.objects.link(tmp)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(tmp.evaluated_get(dg))
    bpy.data.objects.remove(tmp)
    bpy.data.curves.remove(cu)
    me.name = name
    me.materials.clear()
    me.materials.append(m)
    return me

FACE_NEG_Y = (math.radians(90), 0, 0)                   # Text lesbar von -Y
FACE_POS_Y = (math.radians(90), 0, math.radians(180))   # lesbar von +Y
FACE_POS_X = (math.radians(90), 0, math.radians(90))    # lesbar von +X
FACE_NEG_X = (math.radians(90), 0, math.radians(-90))   # lesbar von -X

def look_at(o, target):
    o.rotation_euler = (Vector(target) - o.location).to_track_quat('-Z', 'Y').to_euler()

KELVIN_RGB = {3000: (1.0, 0.706, 0.420), 4000: (1.0, 0.820, 0.639),
              5000: (1.0, 0.894, 0.808), 6500: (1.0, 0.976, 0.992)}

def set_kelvin(ld, k):
    ld.color = KELVIN_RGB[k]
    try:
        ld.use_temperature = True
        ld.temperature = k
        ld.color = (1, 1, 1)
    except Exception:
        pass

def add_light(name, kind, energy, k, loc, coll, rot=(0, 0, 0), size=None, size_y=None, spot=None,
              shadow=True, data=None):
    if data is None:
        data = bpy.data.lights.new(name, kind)
        data.energy = energy
        set_kelvin(data, k)
        data.use_shadow = shadow
        if kind == 'AREA':
            data.shape = 'RECTANGLE' if size_y else 'SQUARE'
            data.size = size or 1.0
            if size_y:
                data.size_y = size_y
        if kind == 'SPOT':
            data.spot_size = math.radians(spot or 90); data.spot_blend = 0.5
            data.shadow_soft_size = 0.15
    o = bpy.data.objects.new(name, data)
    o.location = loc; o.rotation_euler = rot
    coll.objects.link(o)
    return o

# ---------------------------------------------------------------- Bilder malen (numpy)
def _rgba(h):
    h = h.lstrip('#')
    a = 1.0 if len(h) == 6 else int(h[6:8], 16) / 255
    return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)] + [a])

class Canvas:
    """Bild-Pixel, gezeichnet in Metern (Breite W, Hoehe H), Ursprung unten links."""
    def __init__(self, W, H, base, nx=256, ny=256):
        self.W, self.H = W, H
        yy, xx = np.mgrid[0:ny, 0:nx]
        self.x = (xx + 0.5) / nx * W
        self.y = (yy + 0.5) / ny * H
        self.a = np.empty((ny, nx, 4)); self.a[:] = _rgba(base)
    def fill(self, mask, col): self.a[mask] = _rgba(col)
    def rect(self, x0, y0, x1, y1, col):
        self.fill((self.x >= x0) & (self.x < x1) & (self.y >= y0) & (self.y < y1), col)
    def frame(self, x0, y0, x1, y1, w, col):
        self.rect(x0, y0, x1, y0 + w, col); self.rect(x0, y1 - w, x1, y1, col)
        self.rect(x0, y0, x0 + w, y1, col); self.rect(x1 - w, y0, x1, y1, col)
    def ellipse(self, cx, cy, rx, ry, col):
        self.fill(((self.x - cx) / rx) ** 2 + ((self.y - cy) / ry) ** 2 <= 1, col)
    def circle(self, cx, cy, r, col): self.ellipse(cx, cy, r, r, col)
    def ring(self, cx, cy, r0, r1, col):
        d = (self.x - cx) ** 2 + (self.y - cy) ** 2
        self.fill((d <= r1 * r1) & (d >= r0 * r0), col)
    def vgrad(self, c0, c1, y0=0.0, y1=None):
        y1 = self.H if y1 is None else y1
        t = np.clip((self.y - y0) / (y1 - y0), 0, 1)[..., None]
        self.a[:] = _rgba(c0) * (1 - t) + _rgba(c1) * t
    def seg(self, p, q, w, col):
        px, py = p; dx, dy = q[0] - px, q[1] - py
        L2 = dx * dx + dy * dy or 1e-12
        t = np.clip(((self.x - px) * dx + (self.y - py) * dy) / L2, 0, 1)
        self.fill((self.x - px - t * dx) ** 2 + (self.y - py - t * dy) ** 2 <= w * w, col)
    def polyline(self, pts, w, col):
        for p, q in zip(pts, pts[1:]):
            self.seg(p, q, w, col)
    def poly(self, pts, col):
        inside = np.zeros(self.x.shape, bool)
        for i in range(len(pts)):
            (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % len(pts)]
            if y1 == y2:
                continue
            inside ^= ((y1 > self.y) != (y2 > self.y)) & (self.x < (x2 - x1) * (self.y - y1) / (y2 - y1) + x1)
        self.fill(inside, col)
    def blobs(self, cx, cy, rx, ry, n, cols, rmin, rmax, seed):
        r = random.Random(seed)
        for _ in range(n):
            a, d = r.uniform(0, 2 * math.pi), math.sqrt(r.random())
            self.circle(cx + d * rx * math.cos(a), cy + d * ry * math.sin(a), r.uniform(rmin, rmax), r.choice(cols))
    def star(self, cx, cy, r, col):
        self.poly([(cx + (r if k % 2 == 0 else r * 0.42) * math.sin(k * math.pi / 5),
                    cy + (r if k % 2 == 0 else r * 0.42) * math.cos(k * math.pi / 5)) for k in range(10)], col)
    def stripes_x(self, period, duty, col, x0=0, x1=None, y0=0, y1=None):
        x1 = self.W if x1 is None else x1; y1 = self.H if y1 is None else y1
        ph = ((self.x - x0) / period) % 1.0
        self.fill((ph < duty) & (self.x >= x0) & (self.x < x1) & (self.y >= y0) & (self.y < y1), col)
    def text(self, body, cx, cy, mw, mh, col, kind="bold"):
        bake_texts(self, [(body, cx, cy, mw, mh, col)], kind)

TMP_MAT = None
def bake_texts(cv, texts, kind="bold"):
    """Schrift ins Bild malen: Text-Mesh erzeugen und seine Dreiecke rastern.
    Texte mit weniger als 1 cm Versalhoehe werden weggelassen (Regel Teil 3)."""
    global TMP_MAT
    if TMP_MAT is None:
        TMP_MAT = bpy.data.materials.new("MAT_TMP_Text")
    ny, nx = cv.a.shape[:2]
    for tt in texts:
        body, cx, cy, mw, mh, hx = tt[:6]
        ang = math.radians(tt[6]) if len(tt) > 6 else 0.0      # optional: Drehung in Grad (senkrecht = 90)
        size = min(mh / 0.72, mw / max(1, len(body) * 0.62))
        me = text_mesh("TMP_BK", body, size, TMP_MAT, 0.0, res=3, font=font(kind))
        xs = [v.co.x for v in me.vertices]
        if not xs:
            bpy.data.meshes.remove(me); continue
        w = max(xs) - min(xs)
        f = min(1.0, mw / w) if w > 0 else 1.0
        # Mindest-Versalhoehe: Teil 3 1 cm; Teil 4 (Etiketten 512 px, Abschnitt 1 "Texte unlesbar") 6 mm
        if 0.72 * size * f < (0.006 if REAL else 0.0098) and cv.W < 2:
            bpy.data.meshes.remove(me); continue
        col = _rgba(hx)
        me.calc_loop_triangles()
        xm = (max(xs) + min(xs)) / 2
        ca, sa = math.cos(ang), math.sin(ang)
        P = [(cx + ((v.co.x - xm) * ca - v.co.y * sa) * f, cy + ((v.co.x - xm) * sa + v.co.y * ca) * f)
             for v in me.vertices]
        for tri in me.loop_triangles:
            (x0, y0), (x1, y1), (x2, y2) = (P[i] for i in tri.vertices)
            j0 = max(0, int(min(x0, x1, x2) / cv.W * nx)); j1 = min(nx, int(max(x0, x1, x2) / cv.W * nx) + 2)
            i0 = max(0, int(min(y0, y1, y2) / cv.H * ny)); i1 = min(ny, int(max(y0, y1, y2) / cv.H * ny) + 2)
            if j1 <= j0 or i1 <= i0:
                continue
            X = cv.x[i0:i1, j0:j1]; Y = cv.y[i0:i1, j0:j1]
            d0 = (x1 - x0) * (Y - y0) - (y1 - y0) * (X - x0)
            d1 = (x2 - x1) * (Y - y1) - (y2 - y1) * (X - x1)
            d2 = (x0 - x2) * (Y - y2) - (y0 - y2) * (X - x2)
            m = ((d0 >= 0) & (d1 >= 0) & (d2 >= 0)) | ((d0 <= 0) & (d1 <= 0) & (d2 <= 0))
            sub = cv.a[i0:i1, j0:j1]; sub[m] = col
        bpy.data.meshes.remove(me)

def canvas_image(name, arr, alpha=False):
    img = bpy.data.images.new(name, arr.shape[1], arr.shape[0], alpha=alpha)
    img.pixels.foreach_set(np.clip(arr, 0, 1).astype(np.float32).ravel())
    try:
        img.pack()
    except Exception as e:
        print("Bild nicht gepackt:", name, e)
    return img

def image_mat(name, img, rough=0.5, emit=0.0, alpha=False, metal=0.0):
    m = bpy.data.materials.new(name if name.startswith("MAT_") else "MAT_" + name)
    m.use_nodes = True
    nt = m.node_tree; b = bsdf(m)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = img
    nt.links.new(t.outputs["Color"], b.inputs["Base Color"])
    if emit:
        nt.links.new(t.outputs["Color"], b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = emit
    if alpha:
        nt.links.new(t.outputs["Alpha"], b.inputs["Alpha"]); _alpha_ready(m)
    return m

def sign_mesh(name, w, h, d, face_mat, side_mat, both=True, uv=(0, 0, 1, 1)):
    """Schild/Leuchtkasten: Front (-Y) und optional Rueckseite (+Y) mit Bild, Raender side_mat.
    Ursprung = Mitte."""
    mb = MB()
    x0, x1, z0, z1, y0, y1 = -w / 2, w / 2, -h / 2, h / 2, -d / 2, d / 2
    mb.quad_uv([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], uv, face_mat)
    if both:
        mb.quad_uv([(x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)], uv, face_mat)
    else:
        mb.poly([(x0, y1, z0), (x0, y1, z1), (x1, y1, z1), (x1, y1, z0)], [(0, 1, 2, 3)], side_mat)
    mb.poly([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], [(0, 1, 2, 3)], side_mat)
    mb.poly([(x0, y0, z0), (x0, y1, z0), (x1, y1, z0), (x1, y0, z0)], [(0, 1, 2, 3)], side_mat)
    mb.poly([(x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0)], [(0, 1, 2, 3)], side_mat)
    mb.poly([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], [(0, 1, 2, 3)], side_mat)
    return mb.mesh(name)

def text_image(name, W, H, bg, texts, nx=512, ny=None, extra=None, kind="bold"):
    """Schildbild: Hintergrund, optional extra(cv) zeichnen, dann Texte [(text, cx, cy, mw, mh, farbe)]."""
    ny = ny or max(16, int(nx * H / W))
    cv = Canvas(W, H, bg, nx, ny)
    if extra:
        extra(cv)
    bake_texts(cv, texts, kind)
    return canvas_image(name, cv.a)

# =============================================================== 0. Szene
def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.unit_settings.system = 'METRIC'
    sc.unit_settings.scale_length = 1.0

def new_coll(name, parent=None, hidden=False):
    c = bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(c)
    COLL[name] = c
    if hidden:
        c.hide_render = True
        lc = find_layer_coll(bpy.context.view_layer.layer_collection, name)
        if lc:
            lc.exclude = True
    return c

def find_layer_coll(lc, name):
    if lc.collection.name == name:
        return lc
    for ch in lc.children:
        r = find_layer_coll(ch, name)
        if r:
            return r
    return None

def make_collections():
    for n in ("N_ARCH", "N_FACADE", "N_ENTRANCE", "N_SIGNS", "N_EXTERIOR", "N_CARS", "N_LIGHTS"):
        new_coll(n)

# =============================================================== Teil 1, Abschnitt 8: Materialien
def stripe_image():
    """Rippenbild 512 x 512: 10 helle Streifen je 20 % der Periode (weiche Kanten), Periode = 1/10 Bildhoehe."""
    n = 512
    v = (np.arange(n) + 0.5) / n
    ph = (v * 10) % 1.0
    h = np.where(ph < 0.2, np.clip(np.minimum(ph, 0.2 - ph) / 0.035, 0, 1), 0.0)
    arr = np.ones((n, n, 4))
    arr[..., 0] = arr[..., 1] = arr[..., 2] = h[:, None]
    img = canvas_image("IMG_Facade_Ribs", arr)
    img.colorspace_settings.name = 'Non-Color'
    return img

def make_materials():
    P = principled
    for nm, hx, r, met in (("Frame_Dark", "#2B2E33", 0.4, 0.8), ("Soffit_White", "#EDEDED", 0.8, 0),
                           ("Column_White", "#D9DADC", 0.5, 0), ("Plaster", "#F2F2F0", 0.9, 0),
                           ("Concrete", "#9A9A9A", 0.9, 0), ("Roof_Dark", "#4A4D52", 0.9, 0),
                           ("Alu", "#B9BEC3", 0.35, 0.7), ("PV", "#1B2333", 0.2, 0),
                           ("Line_White", "#E6E6E6", 0.6, 0), ("Grass", "#5E7F3A", 0.9, 0),
                           ("Bark", "#4A3A2C", 0.9, 0), ("Leaves_Brown", "#8A5A2B", 0.9, 0),
                           ("Sign_White", "#FFFFFF", 0.5, 0), ("Mat_Dark", "#2A2A2A", 0.95, 0),
                           ("Asphalt", "#3A3B3D", 0.9, 0), ("Floor_Sales", "#D3CDC6", 0.3, 0),
                           ("Tire", "#151515", 0.8, 0), ("Car_Glass", "#1A1F26", 0.1, 0.3),
                           ("Car_Light", "#F4F4F0", 0.2, 0), ("Car_Red", "#8A1010", 0.3, 0),
                           ("Signal_Green", "#1C9A3E", 0.5, 0)):
        M[nm] = P(nm, hx, r, met)
    M["Sign_Emissive"] = P("Sign_Emissive", "#FFFFFF", 0.5, emit="#FFE9C8", strength=5)
    M["Exit_Green"] = P("Exit_Sign", "#1C9A3E", 0.5, emit="#2EDC5A", strength=4)
    M["Screen"] = P("Screen", "#101010", 0.3, emit="#9FC4FF", strength=0.5)
    M["Glass"] = P("Glass", "#FFFFFF", 0.05, alpha=0.14)
    M["Glass_Tinted"] = P("Glass_Tinted", "#2A3038", 0.05, alpha=0.75)
    # Fassade: Rippen als Bump aus dem gemalten Streifenbild (Weltkoordinate Z: 1 Bild = 2.0 m = 10 Rippen)
    m = P("Facade_Rib", "#3A3E44", 0.45, 0.6)
    nt = m.node_tree; b = bsdf(m)
    sep = _coords(nt, "World")
    cmb = nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(_math(nt, 'ADD', sep.outputs["X"], sep.outputs["Y"]), cmb.inputs["X"])
    nt.links.new(_math(nt, 'MULTIPLY', sep.outputs["Z"], 0.5), cmb.inputs["Y"])
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = stripe_image(); t.extension = 'REPEAT'
    nt.links.new(cmb.outputs[0], t.inputs["Vector"])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 1.0
    bp.inputs["Distance"].default_value = 0.02
    nt.links.new(t.outputs["Color"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    M["Facade_Rib"] = m
    # Pflaster mit Fugen 0.2 x 0.1 als Bump
    for nm, hx in (("Paving", "#8F9194"), ("Paving_Dark", "#5E6064"), ("Paving_Light", "#B9BABC")):
        m = P(nm, hx, 0.8)
        add_brick(m, 0.2, 0.1, 0.006, "#6E7073" if nm != "Paving_Dark" else "#45474A", bump=0.4)
        M[nm] = m
    # Poster und Logo
    M["Logo"] = image_mat("MAT_Logo", logo_image(), rough=0.4, emit=1.5)
    return M

# =============================================================== Teil 1, Abschnitt 6.1: Logo
def logo_image(n=1024):
    """PREISNORD-Logo: weisses Quadrat, roter Rand 8 %, blauer Innenrand 2 %, 'P' aus drei Baendern
    (dunkel-hell-dunkel, je 6 %), oben rechts eckig gebrochen; darunter 'PREISNORD'. Kein 'A', kein Dreieck."""
    cv = Canvas(1.0, 1.0, "#D3121C", n, n)
    cv.rect(0.08, 0.08, 0.92, 0.92, "#00407F")
    cv.rect(0.10, 0.10, 0.90, 0.90, "#FFFFFF")
    cols = ("#00407F", "#3D7CC9", "#00407F")
    stem_in = 0.30 + 2 * 0.06
    for k, col in enumerate(cols):
        o = k * 0.06
        sx, top, right, bot, c = 0.30 + o, 0.83 - o, 0.71 - o, 0.47 + o, 0.10
        pts = [(sx, 0.28), (sx, top), (right - c, top), (right, top - c), (right, bot), (stem_in, bot)]
        cv.polyline(pts, 0.03, col)
    bake_texts(cv, [("PREISNORD", 0.5, 0.175, 0.74, 0.12, "#00407F")], "bold")
    return canvas_image("IMG_Logo_PREISNORD", cv.a)

# =============================================================== Teil 1: Aussenhuelle
BX, BY = 44.0, 30.6

def build_exterior():
    C = COLL; A, F, E, S, X = C["N_ARCH"], C["N_FACADE"], C["N_ENTRANCE"], C["N_SIGNS"], C["N_EXTERIOR"]
    # ---- 3. Huelle
    single_box("N_Slab", (44.0, 30.6, 0.2), (22.0, 15.3, -0.1), M["Concrete"], A)
    single_box("N_Floor_Sales", (27.4, 30.0, 0.01), (14.0, 15.3, 0.005), M["Floor_Sales"], A)
    single_box("N_Floor_Back", (15.7, 30.0, 0.01), (35.85, 15.3, 0.005), M["Concrete"], A)
    fr = M["Facade_Rib"]
    single_box("N_Wall_Left", (0.3, 30.6, 6.0), (0.15, 15.3, 3.0), fr, A)
    single_box("N_Wall_Right", (0.3, 30.6, 6.0), (43.85, 15.3, 3.0), fr, A)
    single_box("N_Wall_Back", (44.0, 0.3, 6.0), (22.0, 30.45, 3.0), fr, A)
    single_box("N_Wall_Front_Store", (16.0, 0.3, 6.0), (36.0, 0.15, 3.0), fr, A)
    single_box("N_Wall_Front_Pier", (1.5, 0.3, 3.6), (0.75, 0.15, 1.8), fr, A)
    single_box("N_Fascia_Front", (28.0, 0.3, 2.4), (14.0, 0.15, 4.8), fr, A)
    single_box("N_Wall_Inner", (0.3, 30.0, 4.5), (27.85, 15.3, 2.25), M["Plaster"], A)
    single_box("N_Wall_Inner_Top", (0.3, 30.0, 1.05), (27.85, 15.3, 4.5 + 0.525), M["Plaster"], A)
    single_box("N_Roof", (43.4, 30.0, 0.3), (22.0, 15.3, 5.5), M["Roof_Dark"], A)
    # Attika-Abdeckblech (umlaufend, Oberkante 6.0)
    mb = MB(); fd = M["Frame_Dark"]; zc = 5.97
    for dims, c in (((0.35, 33.6, 0.06), (0.15, 15.3 - 1.5, zc)),        # links inkl. Vordach-Wandscheibe
                    ((0.35, 30.6, 0.06), (43.85, 15.3, zc)),
                    ((44.0, 0.35, 0.06), (22.0, 30.45, zc)),
                    ((16.0, 0.35, 0.06), (36.0, 0.15, zc)),              # Lagerfront
                    ((12.0, 0.35, 0.06), (22.0, 0.15, zc)),              # Attika-Band ohne Vordach
                    ((16.0, 0.35, 0.06), (8.0, -2.85, zc)),              # Vordach-Vorderkante
                    ((0.35, 3.0, 0.06), (15.85, -1.5, zc))):             # Vordach rechts
        mb.box(dims, c, fd)
    obj("N_Attika_Cap", mb.mesh("N_Attika_Cap"), F)
    # PV-Module: Reihen x 2-42, y 3-28, 10 Grad nach Sueden, Reihenabstand 1.6
    pv = MB(); pv.box((1.7, 1.0, 0.04), (0, 0, 0), M["PV"]); pv.box((1.72, 1.02, 0.03), (0, 0, -0.01), fd)
    pv_me = pv.mesh("N_PV_Module")
    rail = MB()
    for y in (-0.35, 0.35):
        rail.box((40.0, 0.06, 0.06), (0, y, 0), fd)
    rail_me = rail.mesh("N_PV_Rail")
    k = 0
    for i in range(16):
        yc = 3.5 + 1.6 * i
        obj(f"N_PV_Rail_{i + 1:02d}", rail_me, F, (22.0, yc, 5.71))
        for j in range(23):
            xc = 2.0 + 0.85 + 1.72 * j
            if 33.2 < xc < 38.8 and 22.8 < yc < 27.2:
                continue                                    # Dachanlage
            k += 1
            obj(f"N_PV_{k:03d}", pv_me, F, (xc, yc, 5.88), (math.radians(10), 0, 0))
    single_box("N_Rooftop_Unit", (3.0, 2.0, 1.5), (36.0, 25.0, 6.4), M["Alu"], A)
    mb = MB()
    for x in (-0.9, 0.0, 0.9):
        mb.cyl(0.35, 0.05, (x, 0, 0.77), fd, seg=12)
    obj("N_Rooftop_Fans", mb.mesh("N_Rooftop_Fans"), A, (36.0, 25.0, 6.4))
    single_box("N_Back_Door", (1.2, 0.05, 2.2), (38.0, 30.625, 1.1), fd, A)
    single_box("N_Loading_Gate", (3.0, 0.05, 3.5), (32.0, 30.625, 1.75), M["Alu"], A)

    # ---- 4.2 Glasfront Verkaufsraum (Tuerbereich x 2.3-4.3 frei fuer die Schiebetuer)
    single_box("N_Glass_Front", (0.8, 0.04, 3.6), (1.9, 0.15, 1.8), M["Glass"], F)
    single_box("N_Glass_Front_Top", (2.0, 0.04, 1.3), (3.3, 0.15, 2.95), M["Glass"], F)
    single_box("N_Glass_Front_R", (23.7, 0.04, 3.6), (16.15, 0.15, 1.8), M["Glass"], F)
    mul = box_mesh("N_Mullion", (0.06, 0.15, 3.6), fd)
    k = 0
    xs = [1.5 + 1.25 * i for i in range(22)] + [27.97]
    for x in xs:
        if 2.25 < x < 4.35:
            continue
        k += 1
        obj(f"N_Mullion_{k:02d}", mul, F, (x, 0.15, 1.8))
    for x in (2.3, 4.3):
        k += 1
        obj(f"N_Mullion_{k:02d}", mul, F, (x, 0.15, 1.8))
    single_box("N_Transom_Bottom", (26.5, 0.15, 0.1), (14.75, 0.15, 0.05), fd, F)
    single_box("N_Transom_Top", (26.5, 0.15, 0.1), (14.75, 0.15, 3.55), fd, F)
    single_box("N_Transom_Door", (2.0, 0.15, 0.08), (3.3, 0.15, 2.32), fd, F)
    pimg = text_image("IMG_Poster", 2.0, 1.4, "#FFFFFF", [
        ("WOCHEN-", 1.0, 1.05, 1.8, 0.26, "#FFFFFF"), ("ANGEBOT", 1.0, 0.72, 1.8, 0.26, "#FFFFFF"),
        ("ab Montag", 1.0, 0.22, 1.2, 0.14, "#D3121C")],
        extra=lambda cv: (cv.rect(0, 0.45, 2.0, 1.3, "#D3121C"), cv.rect(0, 1.3, 2.0, 1.4, "#00407F")))
    M["Poster"] = image_mat("MAT_Poster", pimg, 0.5)
    pm = sign_mesh("N_Poster", 2.0, 1.4, 0.02, M["Poster"], M["Sign_White"], both=False)
    for i, x in enumerate((9.0, 13.0, 24.0)):
        obj(f"N_Poster_{i + 1:02d}", pm, F, (x, 0.35, 1.6))

    # ---- 4.3 Vordach und Stuetze
    single_box("N_Canopy", (16.0, 3.0, 2.4), (8.0, -1.5, 4.8), fr, F)
    single_box("N_Canopy_Soffit", (15.7, 2.95, 0.02), (8.0, -1.5, 3.59), M["Soffit_White"], F)
    single_box("N_Canopy_Side_Left", (0.3, 3.0, 6.0), (0.15, -1.5, 3.0), fr, F)
    mb = MB(); mb.cyl(0.15, 3.6, (0, 0, 0), M["Column_White"], seg=12)
    obj("N_Column", mb.mesh("N_Column"), F, (15.8, -2.8, 1.8))
    mb = MB(); mb.cyl(0.1, 0.01, (0, 0, 0), M["Sign_Emissive"], seg=12)
    dl = mb.mesh("N_Downlight")
    k = 0
    dl_data = None
    for y in (-0.8, -2.2):
        for x in (2.5, 5.5, 8.5, 11.5, 14.5):
            k += 1
            obj(f"N_Downlight_{k:02d}", dl, F, (x, y, 3.575))
            lo = add_light(f"N_Light_Downlight_{k:02d}", 'SPOT', 150, 4000, (x, y, 3.55), C["N_LIGHTS"],
                           spot=100, data=dl_data, shadow=False)
            dl_data = lo.data
    single_box("N_Paving_Canopy", (16.0, 3.0, 0.06), (8.0, -1.5, 0.0), M["Paving_Light"], X)

    # ---- 4.4 Lager-Fassade: Fensterband 2 x 4, Notausgang
    wmb = MB()
    wmb.box((1.0, 0.06, 0.6), (0, 0, 0), fd)
    wmb.box((0.9, 0.02, 0.5), (0, -0.035, 0), M["Glass_Tinted"])
    wme = wmb.mesh("N_Window")
    k = 0
    for x0 in (30.0, 35.5):
        for i in range(4):
            k += 1
            obj(f"N_Window_Band_{k:02d}", wme, F, (x0 + 0.5 + 1.1 * i, -0.03, 3.2))
    single_box("N_Emergency_Door", (1.1, 0.05, 2.2), (42.0, -0.025, 1.1), fd, F)
    single_box("N_Emergency_Sign", (0.4, 0.03, 0.2), (42.0, -0.04, 2.45), M["Exit_Green"], F)

    # ---- 5. Eingang
    dm = MB()
    dm.box((1.0, 0.04, 2.3), (0, 0, 0), M["Glass"])
    for x in (-0.48, 0.48):
        dm.box((0.04, 0.05, 2.3), (x, 0, 0), fd)
    for z in (-1.13, 1.13):
        dm.box((1.0, 0.05, 0.04), (0, 0, z), fd)
    for z in (1.0, 1.5):                                   # Sicherheitsstreifen
        dm.box((0.9, 0.005, 0.05), (0, -0.025, z - 1.15), M["Sign_White"])
    door = dm.mesh("N_Door")
    obj("N_Door_L", door, E, (2.8, 0.15, 1.15))
    obj("N_Door_R", door, E, (3.8, 0.15, 1.15))
    single_box("N_Door_Sensor", (0.4, 0.1, 0.1), (3.3, 0.1, 2.5), fd, E)
    single_box("N_Mat_Outside", (2.4, 1.6, 0.01), (3.3, -1.0, 0.035), M["Mat_Dark"], E)
    oimg = text_image("IMG_Opening_Hours", 0.5, 0.7, "#FFFFFF", [
        ("PREISNORD", 0.25, 0.60, 0.42, 0.05, "#00407F"),
        ("Mo-Sa", 0.25, 0.42, 0.40, 0.07, "#111111"), ("7-20 Uhr", 0.25, 0.30, 0.42, 0.07, "#111111"),
        ("So geschlossen", 0.25, 0.12, 0.42, 0.035, "#555555")], nx=256)
    M["Opening"] = image_mat("MAT_Opening_Hours", oimg, 0.5)
    obj("N_Opening_Hours", sign_mesh("N_Opening_Hours", 0.5, 0.7, 0.01, M["Opening"], M["Sign_White"], both=False),
        E, (5.0, 0.12, 1.5))

    # ---- 6.2 Schilder
    box = sign_mesh("N_Sign_Box", 2.2, 2.2, 0.35, M["Logo"], fd)
    obj("N_Sign_Box_01", box, S, (13.8, 0.0, 7.1))
    obj("N_Sign_Box_02", box, S, (22.0, 0.15, 7.1))
    # Stele (verschoben auf den Gruenstreifen hinter der Einfahrt)
    pyl = MB()
    pyl.box((1.4, 0.5, 5.6), (0, 0, 2.8), fd)
    pyl_me = pyl.mesh("N_Pylon")
    obj("N_Pylon", pyl_me, S, (-9.0, -42.2, 0))
    obj("N_Pylon_Box", sign_mesh("N_Pylon_Box", 1.4, 1.4, 0.5, M["Logo"], fd), S, (-9.0, -42.2, 6.3))
    kimg = text_image("IMG_Parking", 0.8, 0.6, "#FFFFFF", [
        ("P", 0.17, 0.30, 0.25, 0.36, "#FFFFFF"), ("Kunden-", 0.53, 0.40, 0.46, 0.09, "#00407F"),
        ("parkplatz", 0.53, 0.26, 0.46, 0.09, "#00407F"), ("max. 90 Min.", 0.53, 0.10, 0.46, 0.05, "#333333")],
        extra=lambda cv: cv.rect(0.03, 0.08, 0.31, 0.52, "#00407F"), nx=256)
    M["Parking_Sign"] = image_mat("MAT_Sign_Parking", kimg, 0.5)
    sp = MB(); sp.cyl(0.03, 1.5, (0, 0, 0.75), fd, seg=8)
    obj("N_Sign_Parking_Post", sp.mesh("N_Sign_Parking_Post"), S, (-1.0, -42.0, 0))
    obj("N_Sign_Parking", sign_mesh("N_Sign_Parking", 0.8, 0.6, 0.05, M["Parking_Sign"], fd), S, (-1.0, -42.0, 1.2))

    build_parking()
    build_exterior_props()

# =============================================================== Teil 1, Abschnitt 7: Aussenanlage
ROWS = [  # (y0, y1, Schnauze Richtung) fuer die Stellplatzreihen
    (-8.0, -3.0), (-19.5, -14.5), (-24.5, -19.5), (-36.0, -31.0)]
STALLS = []        # (x0, x1, y0, y1, art)

def build_parking():
    X = COLL["N_EXTERIOR"]
    single_box("N_Ground", (220.0, 180.0, 0.01), (22.0, -20.0, -0.012), M["Asphalt"], X)
    single_box("N_Parking", (64.0, 38.0, 0.02), (22.0, -22.0, 0.0), M["Paving"], X)
    for i, (y0, y1) in enumerate(((-14.5, -8.0), (-31.0, -24.5), (-41.0, -36.0))):
        single_box(f"N_Lane_{i + 1}", (64.0, y1 - y0, 0.004), (22.0, (y0 + y1) / 2, 0.011), M["Paving_Dark"], X)
    single_box("N_Entry", (6.0, 3.0, 0.004), (-5.0, -42.5, 0.011), M["Paving_Dark"], X)
    # Gehweg vor der Front (3 m), Oberkante 0.03
    single_box("N_Sidewalk_L", (10.0, 3.0, 0.06), (-5.0, -1.5, 0.0), M["Paving_Light"], X)
    single_box("N_Sidewalk_R", (38.0, 3.0, 0.06), (35.0, -1.5, 0.0), M["Paving_Light"], X)
    # Stellplaetze
    def row(y0, y1, x0, n, w=2.5, kind="std"):
        for i in range(n):
            STALLS.append((x0 + i * w, x0 + (i + 1) * w, y0, y1, kind))
    y0, y1 = ROWS[0]
    row(y0, y1, -8.0, 4)                        # links der Wagenbox
    row(y0, y1, 12.0, 4, 3.5, "dis")            # 4 Behindertenplaetze
    row(y0, y1, 26.0, 2, 2.5, "fam")            # 2 Eltern-Kind
    row(y0, y1, 31.0, 8)
    for (y0, y1) in ROWS[1:]:
        row(y0, y1, -8.0, 24)
    log(f"Stellplaetze: {len(STALLS)}")
    # Linien als ein Mesh (Seitenlinien + Kopflinie je Reihe)
    mb = MB(); lw = 0.12; z = 0.0165; lm = M["Line_White"]
    def q(x0, x1, ya, yb):
        mb.poly([(x0, ya, z), (x1, ya, z), (x1, yb, z), (x0, yb, z)], [(0, 1, 2, 3)], lm)
    for (x0, x1, ya, yb, k) in STALLS:
        q(x0 - lw / 2, x0 + lw / 2, ya, yb); q(x1 - lw / 2, x1 + lw / 2, ya, yb)
    for (ya, yb) in ROWS:
        xs = [s[0] for s in STALLS if s[2] == ya] + [s[1] for s in STALLS if s[2] == ya]
        q(min(xs), max(xs), ya - lw / 2, ya + lw / 2) if ya != -19.5 else None
    q(-8.0, 52.0, -19.5 - lw / 2, -19.5 + lw / 2)                   # Mittellinie Doppelreihe
    obj("N_Parking_Lines", mb.mesh("N_Parking_Lines"), X)
    # Bodensymbole
    def sym_dis(cv):
        cv.rect(0, 0, 1, 1, "#1F5AA6")
        cv.circle(0.52, 0.80, 0.07, "#FFFFFF")
        cv.polyline([(0.50, 0.70), (0.50, 0.45), (0.70, 0.45), (0.78, 0.22)], 0.04, "#FFFFFF")
        cv.ring(0.45, 0.33, 0.17, 0.22, "#FFFFFF")
    def sym_fam(cv):
        cv.rect(0, 0, 1, 1, "#FFFFFF")
        cv.circle(0.33, 0.78, 0.08, "#E05A9B"); cv.rect(0.24, 0.20, 0.42, 0.66, "#E05A9B")
        cv.circle(0.68, 0.62, 0.06, "#3D7CC9"); cv.rect(0.61, 0.20, 0.75, 0.53, "#3D7CC9")
    for nm, fn in (("Dis", sym_dis), ("Fam", sym_fam)):
        cv = Canvas(1, 1, "#FFFFFF", 256, 256); fn(cv)
        M["Sym_" + nm] = image_mat(f"MAT_Symbol_{nm}", canvas_image(f"IMG_Symbol_{nm}", cv.a), 0.6)
        mb = MB()
        mb.quad_uv([(-0.6, -0.6, 0), (0.6, -0.6, 0), (0.6, 0.6, 0), (-0.6, 0.6, 0)], (0, 0, 1, 1), M["Sym_" + nm])
        me = mb.mesh(f"N_Symbol_{nm}")
        k = 0
        for s in STALLS:
            if s[4] == nm.lower()[:3]:
                k += 1
                obj(f"N_Symbol_{nm}_{k:02d}", me, X, ((s[0] + s[1]) / 2, (s[2] + s[3]) / 2, 0.017), (0, 0, math.radians(180)))
    # Gruenstreifen an den Reihenenden + Abschluss hinter der Einfahrt
    gm = MB(); g = M["Grass"]
    for (y0, y1) in ((-8.0, -3.0), (-24.5, -14.5), (-36.0, -31.0)):
        for (x0, x1) in ((-10.0, -8.5), (52.5, 54.0)):
            gm.box((x1 - x0, y1 - y0, 0.1), ((x0 + x1) / 2, (y0 + y1) / 2, 0.05), g)
    gm.box((2.0, 2.5, 0.1), (-9.0, -42.25, 0.05), g)
    gm.box((56.0, 2.5, 0.1), (26.0, -42.25, 0.05), g)
    obj("N_Green", gm.mesh("N_Green"), X)
    # Bodendecker: Huegel (Vorlage mit Zufallsverschiebung = "angewendetes Displace")
    bm = MB(); vs = bm.ico(0.45, (0, 0, 0), M["Leaves_Brown"], subd=2, scale=(1.4, 1.0, 0.45))
    rnd = random.Random(7)
    for v in vs:
        v.co += v.co.normalized() * rnd.uniform(-0.06, 0.06)
    bush = bm.mesh("N_Bush")
    k = 0
    for (y0, y1) in ((-8.0, -3.0), (-24.5, -14.5), (-36.0, -31.0)):
        for xc in (-9.25, 53.25):
            y = y0 + 0.8
            while y < y1 - 0.6:
                k += 1
                obj(f"N_Green_Bush_{k:03d}", bush, X, (xc, y, 0.1), (0, 0, math.radians(90 + rnd.uniform(-20, 20))))
                y += 1.3
    # Baeume (kahl, 29.12.)
    tm = MB()
    tm.cyl(0.125, 3.0, (0, 0, 1.5), M["Bark"], seg=8)
    rt = random.Random(3)
    for i in range(6):
        a = i * math.pi / 3
        top = (1.1 * math.cos(a), 1.1 * math.sin(a), 4.2 + rt.uniform(-0.3, 0.3))
        tm.rod((0, 0, 2.6), top, 0.05, M["Bark"], seg=4)
    for c, r in (((0.3, 0.2, 4.4), 1.25), ((-0.4, -0.2, 4.1), 1.5), ((0.0, 0.3, 4.9), 1.75)):
        vs = tm.ico(r * 0.6, c, M["Leaves_Brown"], subd=1)
    tree = tm.mesh("N_Tree")
    k = 0
    for xc in (-9.25, 53.25):
        for yc in (-5.5, -17.0, -22.0, -33.5):
            k += 1
            obj(f"N_Tree_{k:02d}", tree, X, (xc, yc, 0.1), (0, 0, math.radians(k * 47)))
    # Laternen: Mast 6 m an Stellplatzlinien
    lm_ = MB()
    lm_.cyl(0.06, 6.0, (0, 0, 3.0), M["Frame_Dark"], seg=8)
    lm_.box((0.75, 0.06, 0.06), (0.4, 0, 5.97), M["Frame_Dark"])            # Ausleger
    lm_.box((0.6, 0.25, 0.15), (1.0, 0, 6.0), M["Frame_Dark"])
    lm_.box((0.5, 0.2, 0.01), (1.0, 0, 5.92), M["Sign_Emissive"])
    lamp = lm_.mesh("N_Lamp")
    k = 0; ld = None
    for y in (-3.4, -19.5, -36.0):
        for x in (2.0, 17.0, 32.0, 47.0):
            if y == -3.4 and x == 2.0:
                x = -3.0
            k += 1
            obj(f"N_Lamp_{k:02d}", lamp, X, (x, y, 0))
            lo = add_light(f"N_Light_Lamp_{k:02d}", 'SPOT', 3000, 3000, (x + 1.0, y, 5.88), COLL["N_LIGHTS"],
                           spot=100, data=ld)
            ld = lo.data
    build_cars()

CAR_COLORS = (("Grau", "#6B6F74"), ("Schwarz", "#121314"), ("Weiss", "#E8E8E6"), ("Silber", "#A9AEB3"),
              ("Dunkelblau", "#1C2A4A"))

def car_mesh(name, body_hex):
    body = principled("Car_" + name, body_hex, 0.25, 0.6)
    mb = MB()
    mb.box((1.8, 4.4, 0.75), (0, 0, 0.62), body, bevel=0.04)
    mb.box((1.6, 2.2, 0.5), (0, 0.2, 1.24), body, bevel=0.04)
    mb.box((1.62, 2.0, 0.34), (0, 0.2, 1.24), M["Car_Glass"])
    mb.box((1.5, 2.25, 0.34), (0, 0.2, 1.24), M["Car_Glass"])
    for x in (-0.55, 0.55):
        mb.box((0.35, 0.02, 0.1), (x, -2.205, 0.8), M["Car_Light"])
        mb.box((0.35, 0.02, 0.1), (x, 2.205, 0.8), M["Car_Red"])
    for x in (-0.82, 0.82):
        for y in (-1.4, 1.4):
            mb.cyl(0.32, 0.22, (x, y, 0.32), M["Tire"], seg=12, axis='X')
    return mb.mesh("N_Car_" + name)

def build_cars():
    C = COLL["N_CARS"]
    meshes = [car_mesh(n, h) for n, h in CAR_COLORS]
    rnd = random.Random(2912)
    cand = [s for s in STALLS]
    rnd.shuffle(cand)
    for i, s in enumerate(cand[:30]):
        x = (s[0] + s[1]) / 2 + rnd.uniform(-0.1, 0.1)
        y = (s[2] + s[3]) / 2 + rnd.uniform(-0.15, 0.15)
        rot = (0 if rnd.random() < 0.5 else 180) + rnd.uniform(-3, 3)
        obj(f"N_Car_{i + 1:02d}", meshes[i % len(meshes)], C, (x, y, 0.01), (0, 0, math.radians(rot)))

def build_exterior_props():
    X = COLL["N_EXTERIOR"]; fd = M["Frame_Dark"]
    # Wagenbox (Dach Glas, 4 Stuetzen 2.4, Seiten Glas 1.2 hoch, offen zur Front)
    mb = MB()
    for x in (-2.95, 2.95):
        for y in (-1.15, 1.15):
            mb.box((0.08, 0.08, 2.4), (x, y, 1.2), fd)
    mb.box((6.0, 2.4, 0.08), (0, 0, 2.44), fd)
    mb.box((5.9, 0.02, 1.2), (0, -1.15, 0.7), M["Glass"])
    for x in (-2.95, 2.95):
        mb.box((0.02, 2.3, 1.2), (x, 0, 0.7), M["Glass"])
    mb.box((6.0, 0.06, 0.06), (0, -1.15, 1.32), fd)
    obj("N_Cart_Box", mb.mesh("N_Cart_Box"), X, (8.0, -4.5, 0.01))
    single_box("N_Cart_Box_Roof", (5.9, 2.3, 0.04), (8.0, -4.5, 2.5), M["Glass"], X)
    cart = get_cart_template()
    k = 0
    for y in (-4.0, -5.0):
        for i in range(10):
            k += 1
            obj(f"N_Cart_Row_{k:02d}", cart, COLL["N_EXTERIOR"], (5.5 + 0.187 * i + 0.5, y, 0.01))
    # Fahrradbuegel
    mb = MB()
    mb.rod((0, -0.35, 0), (0, -0.35, 0.72), 0.025, fd, seg=8)
    mb.rod((0, 0.35, 0), (0, 0.35, 0.72), 0.025, fd, seg=8)
    mb.rod((0, -0.35, 0.72), (0, -0.27, 0.8), 0.025, fd, seg=8)
    mb.rod((0, 0.35, 0.72), (0, 0.27, 0.8), 0.025, fd, seg=8)
    mb.rod((0, -0.27, 0.8), (0, 0.27, 0.8), 0.025, fd, seg=8)
    hoop = mb.mesh("N_Bike_Hoop")
    for i in range(8):
        obj(f"N_Bike_Rack_{i + 1:02d}", hoop, X, (21.0 - 3.15 + 0.9 * i, -2.0, 0.03))
    # Hundehaken an der Wandscheibe links
    mb = MB(); mb.box((0.1, 0.04, 0.04), (0.05, 0, 0), fd); mb.box((0.03, 0.04, 0.06), (0.1, 0, 0.03), fd)
    hk = mb.mesh("N_Dog_Hook")
    obj("N_Dog_Park_01", hk, X, (0.3, -1.0, 0.5)); obj("N_Dog_Park_02", hk, X, (0.3, -2.0, 0.5))
    # Ladesaeule (Gehweg)
    mb = MB()
    mb.box((0.6, 0.35, 1.9), (0, 0, 0.95), M["Alu"])
    mb.box((0.3, 0.01, 0.2), (0, -0.18, 1.45), M["Screen"])
    for x in (-0.2, 0.2):
        mb.box((0.08, 0.06, 0.12), (x, -0.2, 1.05), fd)
    obj("N_EV_Charger", mb.mesh("N_EV_Charger"), X, (50.0, -2.6, 0.03), (0, 0, math.radians(180)))
    # Muelleimer, Poller
    mb = MB(); mb.cyl(0.2, 0.9, (0, 0, 0.45), fd, seg=12); mb.cyl(0.17, 0.02, (0, 0, 0.9), M["Mat_Dark"], seg=12)
    obj("N_Bin_Out", mb.mesh("N_Bin_Out"), X, (6.0, -0.8, 0.03))
    mb = MB(); mb.cyl(0.1, 0.9, (0, 0, 0.45), M["Column_White"], seg=12)
    mb.cyl(0.101, 0.05, (0, 0, 0.75), M["Car_Red"], seg=12)
    bol = mb.mesh("N_Bollard")
    for i in range(6):
        obj(f"N_Bollard_{i + 1:02d}", bol, X, (5.0 + 2.0 * i, -2.9, 0.03))
    # Daemmerung 6:00 Uhr: schwaches Mondlicht + Streulicht der Laternen auf die Fassade
    L = COLL["N_LIGHTS"]
    sun = bpy.data.lights.new("N_Light_Moon", 'SUN'); sun.energy = 0.08; sun.color = (0.75, 0.82, 1.0)
    sun.angle = math.radians(3)
    o = bpy.data.objects.new("N_Light_Moon", sun); o.rotation_euler = (math.radians(50), 0, math.radians(-30))
    L.objects.link(o)
    add_light("N_Light_Facade_Fill", 'AREA', 5000, 4000, (22.0, -16.0, 7.0), L,
              rot=(math.radians(68), 0, 0), size=60, size_y=8, shadow=False)
    if "2" not in PARTS:     # Platzhalter fuer die Innenbeleuchtung aus Teil 2
        add_light("N_Light_Interior_Placeholder", 'AREA', 1500, 4000, (14.75, 1.8, 3.4), COLL["N_LIGHTS"],
                  size=26, size_y=3)

# =============================================================== Einkaufswagen (Vorlage, Teil 2 Abschnitt 6.4)
FIX_TPL = {}

def get_cart_template():
    if "NX_Cart" in FIX_TPL:
        return FIX_TPL["NX_Cart"]
    me = cart_mesh("NX_Cart", 1.0)
    FIX_TPL["NX_Cart"] = me
    return me

def cart_mesh(name, s=1.0, kids=False):
    """Einkaufswagen 1.032 x 0.595 x 1.025 (180 l), Griff bei -X, Nase bei +X. Korb = Gitterflaechen."""
    st = M.get("N_Steel") or principled("N_Steel", "#C8CCD0", 0.3, 1.0)
    M["N_Steel"] = st
    if "N_Steel_Grid" not in M:
        g = principled("N_Steel_Grid", "#C8CCD0", 0.3, 1.0)
        add_grid_alpha(g, 0.03, 0.005)
        M["N_Steel_Grid"] = g
    if "N_Brand_Blue" not in M:
        M["N_Brand_Blue"] = principled("N_Brand_Blue", "#00407F", 0.5)
    grid = M["N_Steel_Grid"]; blue = M["N_Brand_Blue"]
    plastic = principled(name + "_Plastic", "#F2C200" if kids else "#2B2E33", 0.5) if kids else M["Frame_Dark"]
    L, Wd, H = 1.032 * s, 0.595 * s, 1.025 * s
    mb = MB()
    r = 0.0625 * s
    # Fahrgestell
    xb, xf = -L / 2 + 0.08 * s, L / 2 - 0.05 * s
    for y in (-Wd / 2 + 0.06 * s, Wd / 2 - 0.06 * s):
        mb.rod((xb, y, r * 2), (xf, y * 0.7, r * 2), 0.012 * s, st, seg=4)
        mb.rod((xb, y, r * 2), (xb - 0.02 * s, y, H - 0.08 * s), 0.012 * s, st, seg=4)
    for x in (xb, xf):
        for y in (-Wd / 2 + 0.07 * s, Wd / 2 - 0.07 * s):
            yy = y if x == xb else y * 0.7
            mb.cyl(r, 0.03 * s, (x, yy, r), M["Tire"], seg=12, axis='Y')
    # Korb: hinten hoeher/breiter, vorn schmaler (Stapelform)
    zb0, zb1 = 0.45 * s, 0.97 * s
    bx0, bx1 = -L / 2 + 0.05 * s, L / 2
    w0, w1 = Wd / 2, Wd / 2 * 0.82
    zf0 = 0.52 * s
    v = [(bx0, -w0, zb0), (bx1, -w1, zf0), (bx1, w1, zf0), (bx0, w0, zb0),
         (bx0, -w0, zb1), (bx1, -w1, zb1 - 0.02 * s), (bx1, w1, zb1 - 0.02 * s), (bx0, w0, zb1)]
    mb.poly(v, [(0, 1, 2, 3), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], grid)
    for a, b in ((4, 5), (5, 6), (6, 7), (7, 4), (0, 1), (1, 2), (2, 3), (3, 0)):
        mb.rod(v[a], v[b], 0.006 * s, st, seg=4)
    # Griff mit Becherhalter und Pfandschloss
    hx = bx0 - 0.08 * s
    mb.rod((hx, -w0, H - 0.03 * s), (hx, w0, H - 0.03 * s), 0.016 * s, plastic, seg=8)
    mb.box((0.05 * s, 0.12 * s, 0.06 * s), (hx + 0.03 * s, 0.0, H - 0.07 * s), blue)
    mb.cyl(0.04 * s, 0.06 * s, (hx - 0.01 * s, -w0 * 0.55, H - 0.06 * s), plastic, seg=8)
    mb.box((0.06 * s, 0.14 * s, 0.05 * s), (hx + 0.04 * s, w0 * 0.55, H - 0.07 * s), plastic)
    for y in (-w0, w0):
        mb.rod((hx, y, H - 0.03 * s), (bx0, y, zb1), 0.01 * s, st, seg=4)
    if kids:
        kp = principled(name + "_Green", "#3DAA4A", 0.5)
        mb.box((0.25 * s, Wd * 0.9, 0.04 * s), (L / 2 - 0.12 * s, 0, zb1 + 0.02 * s), kp)
        mb.rod((hx, 0, H), (hx, 0, H + 0.55), 0.008, kp, seg=4)
        mb.box((0.02, 0.18, 0.12), (hx, 0, H + 0.6), kp)
    mb.rod((xb, 0, 0.2 * s), (xf, 0, 0.2 * s), 0.008 * s, st, seg=4)
    return mb.mesh(name)

# =============================================================== TEIL 2: Einrichtung
GZ = (0.12, 0.45, 0.80, 1.15, 1.50)          # Gondel-/Wandregal-Boeden (Oberkante)
CZ = (0.30, 0.65, 1.00, 1.35, 1.70)          # Kuehlwand mit Tueren
OZ = (0.55, 0.90, 1.25, 1.60)                # offenes Kuehlregal (+ Sockelauslage 0.35)
FZ = (0.30, 0.70, 1.10, 1.50, 1.85)          # TK-Koerbe
SLOTS = {}                                   # Warenplaetze fuer Teil 3
TPL_OBJ = {}

def fmat(nm, hx, rough=0.5, metal=0.0, **kw):
    if nm not in M:
        M[nm] = principled(nm, hx, rough, metal, **kw)
    return M[nm]

def fix_materials():
    for nm, hx, r, met in (("N_Wall", "#F4F4F2", 0.9, 0), ("N_Shelf", "#A9ADB2", 0.45, 0.5),
                           ("N_Shelf_Board", "#E9EAEB", 0.5, 0), ("N_PriceRail", "#24519C", 0.5, 0),
                           ("N_PriceRail_Promo", "#D3121C", 0.5, 0), ("N_Label", "#FFFFFF", 0.6, 0),
                           ("N_Promo_Skirt", "#C8234B", 0.55, 0), ("N_Wood", "#C9A273", 0.6, 0),
                           ("N_Wood_Dark", "#6B4F36", 0.6, 0), ("N_Cooler", "#ECECEC", 0.4, 0),
                           ("N_Cooler_Frame", "#1C1C1C", 0.35, 0.5), ("N_Band_Petrol", "#1E5F6B", 0.6, 0),
                           ("N_Sign_Letter", "#FFFFFF", 0.5, 0), ("N_Counter", "#33363A", 0.5, 0),
                           ("N_Belt", "#1A1A1A", 0.7, 0), ("N_Steel", "#C8CCD0", 0.3, 1.0),
                           ("N_Pallet", "#C9A97A", 0.8, 0), ("N_Cardboard", "#B0855A", 0.85, 0),
                           ("N_Ceiling", "#F2F2F2", 0.85, 0), ("N_Brand_Blue", "#00407F", 0.5, 0),
                           ("N_Brand_Red", "#D3121C", 0.5, 0), ("N_Return_Grey", "#8E9499", 0.4, 0.3),
                           ("N_Black", "#1A1A1A", 0.5, 0), ("N_Hole", "#050505", 0.9, 0)):
        fmat(nm, hx, r, met)
    fmat("N_Glass", "#FFFFFF", 0.02, alpha=0.06)
    fmat("N_PriceRail_Dark", "#2E3033", 0.5)
    # Teil 4, Abschnitt 6: TK-Tueren mit Beschlag an den unteren 10 cm (Roughness/Weiss ueber Hoehen-Maske)
    m = principled("N_Glass_TK", "#FFFFFF", 0.02, alpha=0.06)
    if REAL:
        nt = m.node_tree; b = bsdf(m); sep = _coords(nt)
        fog = _math(nt, 'LESS_THAN', sep.outputs["Z"], 0.30)            # Tuer-Glas beginnt bei z 0.20
        nt.links.new(_math(nt, 'ADD', 0.02, _math(nt, 'MULTIPLY', fog, 0.38)), b.inputs["Roughness"])
        nt.links.new(_math(nt, 'ADD', 0.06, _math(nt, 'MULTIPLY', fog, 0.30)), b.inputs["Alpha"])
    M["N_Glass_TK"] = m
    fmat("N_Screen", "#0B0B0B", 0.3, emit="#9FC4FF", strength=0.5)
    fmat("N_LED", "#FFFFFF", 0.5, emit="#FFFFFF", strength=8)
    fmat("N_LED_Cool", "#FFFFFF", 0.5, emit="#E8F2FF", strength=3)
    fmat("N_LED_Warm", "#FFFFFF", 0.5, emit="#FFC98A", strength=3)
    fmat("N_Spot_Warm", "#FFFFFF", 0.5, emit="#FFD7A8", strength=6)
    fmat("N_Return_Screen", "#3DAA4A", 0.4, emit="#3DAA4A", strength=1)
    fmat("N_Kids_Yellow", "#F2C200", 0.5); fmat("N_Kids_Green", "#3DAA4A", 0.5)
    m = principled("N_Floor", "#D3CDC6", 0.25)
    add_brick(m, 1.2, 0.6, 0.0025, "#B9B3AC", space="World", offset=0.5)
    M["N_Floor"] = m
    m = principled("N_Back", "#D9D6D0", 0.8); add_perforation(m, 0.02, 0.007, ("X", "Z")); M["N_Back"] = m
    m = principled("N_Crate", "#3C3F44", 0.6); add_grid_alpha(m, 0.025, 0.007); M["N_Crate"] = m
    m = principled("N_Wire", "#C8CCD0", 0.35, 0.8); add_grid_alpha(m, 0.03, 0.004); M["N_Wire"] = m
    m = principled("N_Basket_Blue", "#00407F", 0.5); add_grid_alpha(m, 0.02, 0.006); M["N_Basket_Blue"] = m
    img = text_image("IMG_Sign_Aktion", 1.0, 0.30, "#FFFFFF", [("AKTION", 0.5, 0.15, 0.8, 0.15, "#FFFFFF")],
                     extra=lambda cv: cv.rect(0, 0.04, 1.0, 0.26, "#D3121C"))
    M["N_Sign_Aktion"] = image_mat("MAT_N_Sign_Aktion", img, 0.5)
    img = text_image("IMG_Sign_Vortag", 0.6, 0.2, "#FFFFFF", [("VOM VORTAG", 0.3, 0.13, 0.54, 0.06, "#D3121C"),
                                                             ("- 0,50 EUR -", 0.3, 0.05, 0.4, 0.04, "#D3121C")])
    M["N_Sign_Vortag"] = image_mat("MAT_N_Sign_Vortag", img, 0.5)
    def pfand_board(cv):
        cv.rect(0, 0.36, 0.30, 0.45, "#00407F")
        for i, y in enumerate((0.27, 0.17, 0.07)):
            cv.circle(0.04, y, 0.022, "#00407F")
        cv.rect(0.20, 0.10, 0.24, 0.28, "#3D7CC9"); cv.rect(0.211, 0.28, 0.229, 0.31, "#3D7CC9")
    img = text_image("IMG_Pfand_Anleitung", 0.30, 0.45, "#FFFFFF", [
        ("LEERGUT", 0.15, 0.405, 0.26, 0.045, "#FFFFFF"), ("1", 0.04, 0.27, 0.03, 0.03, "#FFFFFF"),
        ("2", 0.04, 0.17, 0.03, 0.03, "#FFFFFF"), ("3", 0.04, 0.07, 0.03, 0.03, "#FFFFFF"),
        ("Einlegen", 0.12, 0.27, 0.12, 0.022, "#00407F"), ("Taste", 0.12, 0.17, 0.12, 0.022, "#00407F"),
        ("Bon", 0.12, 0.07, 0.12, 0.022, "#00407F")], extra=pfand_board, nx=256)
    M["N_Pfand_Board"] = image_mat("MAT_N_Pfand_Anleitung", img, 0.5)

def tpl(name, me):
    """Vorlage: Mesh + ein Objekt in der ausgeblendeten Collection N_FIXTURE_TEMPLATES."""
    FIX_TPL[name] = me
    if name not in TPL_OBJ:
        TPL_OBJ[name] = obj(name, me, COLL["N_FIXTURE_TEMPLATES"])
    return me

def place(name, tname, coll, Wm):
    o = bpy.data.objects.new(name, FIX_TPL[tname])
    o.matrix_world = Wm
    coll.objects.link(o)
    return o

def frame_front(Wm, depth):
    """Warenrahmen einer Moebelseite: Ursprung Mitte Vorderkante (Boden), lokal +y = in das Fach,
    lokal +x = nach rechts aus Kundensicht."""
    return Wm @ Tr(0, -depth / 2, 0)

# ---------------------------------------------------------------- 3. Regale
def shelf_side(mb, L, s, y_back, levels=GZ, depth=0.47, rail=None, labels=True, slope=0.0):
    """Boeden einer Regalseite: s = -1 Front nach -Y, +1 Front nach +Y; y_back = Beginn der Boeden."""
    bd, lab = M["N_Shelf_Board"], M["N_Label"]
    rail = rail or M["N_PriceRail"]
    for i, z in enumerate(levels):
        d = depth + (0.015 if i == 0 and depth == 0.47 else 0.0)
        yc = s * (y_back + d / 2)
        mb.box((L - 0.01, d, 0.02), (0, yc, z - 0.01), bd, rot=(math.radians(-s * slope), 0, 0))
        yf = s * (y_back + d)
        zf = z - 0.02 - math.sin(math.radians(slope)) * d / 2
        mb.box((L - 0.01, 0.01, 0.04), (0, yf + s * 0.005, zf), rail)
        if labels and not REAL:          # Teil 4: Preisschilder je Sorte kommen mit der Ware
            n = max(1, int(round(L / 0.25)))
            for k in range(n):
                mb.box((0.08, 0.002, 0.04), (-L / 2 + L / n * (k + 0.5), yf + s * 0.011, zf), lab)

def gondola_mesh(name="NX_Gondola", rail=None):
    sh, back = M["N_Shelf"], M["N_Back"]
    L = 1.25
    mb = MB()
    mb.box((L, 1.0, 0.10), (0, 0, 0.05), sh, bevel=0.004)
    mb.box((L, 0.03, 1.68), (0, 0, 0.96), back)
    for x in (-L / 2 + 0.015, L / 2 - 0.015):
        mb.box((0.03, 0.06, 1.80), (x, 0, 0.90), sh)
    mb.box((L, 0.05, 0.03), (0, 0, 1.815), sh)                   # graue Abdeckleiste, keine Holzblende
    for s in (-1, 1):
        shelf_side(mb, L, s, 0.015, rail=rail)
    return mb.mesh(name)

def gondola_template(row):
    """Teil 4, Abschnitt 3: Schalter PRICE_RAIL_COLOR. 'mix30' = Reihen A1 und A3 (8 von 24 Modulen) dunkelgrau."""
    if PRICE_RAIL_COLOR == "grau" or (PRICE_RAIL_COLOR == "mix30" and row in ("A1", "A3")):
        return "NX_Gondola_Dark"
    return "NX_Gondola"

def wall_shelf_mesh():
    sh, back = M["N_Shelf"], M["N_Back"]
    L = 1.25
    mb = MB()
    mb.box((L, 0.5, 0.10), (0, 0, 0.05), sh, bevel=0.004)
    mb.box((L, 0.03, 1.68), (0, 0.235, 0.96), back)
    for x in (-L / 2 + 0.015, L / 2 - 0.015):
        mb.box((0.03, 0.06, 1.80), (x, 0.22, 0.90), sh)
    mb.box((L, 0.05, 0.03), (0, 0.225, 1.815), sh)
    # Boeden von y 0.22 nach vorn bis -0.25 (lokales s = -1 ab y_back = -0.22)
    shelf_side(mb, L, -1, -0.22)
    return mb.mesh("NX_WallShelf")

def endcap_mesh():
    sh, back, red = M["N_Shelf"], M["N_Back"], M["N_PriceRail_Promo"]
    mb = MB()
    mb.box((1.0, 0.6, 0.10), (0, 0, 0.05), sh, bevel=0.004)
    mb.box((1.0, 0.03, 1.50), (0, 0.285, 0.85), back)
    for x in (-0.485, 0.485):
        mb.box((0.03, 0.6, 1.60), (x, 0, 0.80), sh)
    shelf_side(mb, 0.94, -1, -0.27, levels=(0.12, 0.47, 0.82, 1.17), depth=0.55, rail=red)
    for x in (-0.4, 0.4):
        mb.box((0.03, 0.03, 0.12), (x, 0.0, 1.56), sh)
    sm = sign_mesh("TMP_Sign", 1.0, 0.30, 0.02, M["N_Sign_Aktion"], M["N_Shelf"])
    mb.add_mesh(sm, Tr(0, 0.0, 1.65)); bpy.data.meshes.remove(sm)
    return mb.mesh("NX_Endcap")

def wine_rack_mesh():
    wd = M["N_Wood_Dark"]
    mb = MB()
    for x in (-0.615, 0.615):
        mb.box((0.02, 0.6, 1.6), (x, 0, 0.8), wd)
    mb.box((1.25, 0.02, 1.6), (0, 0.29, 0.8), wd)
    mb.box((1.25, 0.6, 0.02), (0, 0, 1.59), wd)
    for z in (0.10, 0.48, 0.86, 1.24):
        mb.box((1.21, 0.6, 0.02), (0, 0, z), wd, rot=(math.radians(15), 0, 0))
        mb.box((1.21, 0.02, 0.05), (0, -0.29, z - 0.06), wd)
    return mb.mesh("NX_WineRack")

def wine_levels():
    """Ebenen des Weinregals: (z Mitte Brett, Neigung) im Moebel-Lokal (Front -Y)."""
    return [(z, 15.0) for z in (0.10, 0.48, 0.86, 1.24)]

# ---------------------------------------------------------------- 4. Kuehlung
def cooler_doors_mesh(name, variant="std"):
    c, fr = M["N_Cooler"], M["N_Cooler_Frame"]
    gl = M["N_Glass_TK"] if variant == "tk" else M["N_Glass"]
    mb = MB()
    mb.box((2.5, 0.05, 2.1), (0, 0.475, 1.05), c)
    for x in (-1.225, 1.225):
        mb.box((0.05, 1.0, 2.1), (x, 0, 1.05), c)
    mb.box((2.5, 1.0, 0.12), (0, 0, 2.04), c)
    mb.box((2.5, 0.95, 0.25), (0, 0.02, 0.125), fr if variant == "tk" else c)
    mb.box((2.5, 0.06, 0.16), (0, -0.47, 1.90), fr)
    mb.box((2.5, 0.06, 0.12), (0, -0.47, 0.18), fr)
    levels = FZ if variant == "tk" else CZ
    for z in levels:
        if variant == "tk":           # Gitterkorb 2.38 x 0.85 x 0.20 (Flaechen, Gitter-Alpha)
            x0, x1, y0, y1, z0, z1 = -1.19, 1.19, -0.40, 0.45, z, z + 0.18
            wv = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
                  (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
            mb.poly(wv, [(0, 1, 2, 3), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], M["N_Wire"])
            mb.box((2.38, 0.01, 0.01), (0, -0.40, z1), M["N_Steel"])
        else:
            mb.box((2.4, 0.85, 0.02), (0, 0.025, z - 0.01), M["N_Shelf_Board"])
            mb.box((2.4, 0.01, 0.04), (0, -0.405, z - 0.02), M["N_PriceRail"])
            if variant == "wurst":
                mb.box((2.36, 0.03, 0.01), (0, -0.36, z + 0.31), M["N_LED_Warm"])
    for k in range(4):
        xc = -0.93 + 0.62 * k
        mb.box((0.58, 0.01, 1.66), (xc, -0.49, 1.03), gl)
        for x in (xc - 0.29, xc + 0.29):
            mb.box((0.04, 0.03, 1.70), (x, -0.49, 1.03), fr)
        for z in (0.20, 1.86):
            mb.box((0.58, 0.03, 0.04), (xc, -0.49, z), fr)
        hx = xc + (0.22 if k % 2 == 0 else -0.22)
        mb.box((0.02, 0.03, 0.6), (hx, -0.515, 1.05), M["N_Steel"])
    for x in (-1.2, -0.62, 0.0, 0.62, 1.2):
        mb.box((0.02, 0.01, 1.62), (x, -0.44, 1.05), M["N_LED_Cool"])
    return mb.mesh(name)

def cooler_open_mesh(name, L=2.5):
    c, fr = M["N_Cooler"], M["N_Cooler_Frame"]
    mb = MB()
    mb.box((L, 0.05, 2.0), (0, 0.425, 1.0), c)
    for x in (-L / 2 + 0.02, L / 2 - 0.02):
        mb.box((0.04, 0.9, 2.0), (x, 0, 1.0), c)
    # weisse, nach vorn gerundete Sockelschale (Viertelkreis R 0.25)
    prof = [(0.45, 0.0), (-0.20, 0.0)]
    for i in range(1, 6):
        a = -math.pi / 2 - (math.pi / 2) * i / 5
        prof.append((-0.20 + 0.25 * math.cos(a), 0.25 + 0.25 * math.sin(a)))
    prof += [(-0.45, 0.42), (-0.41, 0.42), (-0.41, 0.35), (0.40, 0.35), (0.40, 0.0)]
    prof = prof[:-1]
    mb.prism_x(prof, -L / 2 + 0.04, L / 2 - 0.04, c)
    mb.box((L - 0.08, 0.01, 0.03), (0, -0.41, 0.40), M["N_PriceRail"])
    for i, z in enumerate(OZ):
        d = 0.55 if i == 0 else 0.70
        y0 = 0.42 - d
        mb.box((L - 0.08, d, 0.02), (0, (y0 + 0.42) / 2, z - 0.01), M["N_Shelf_Board"])
        mb.box((L - 0.08, 0.01, 0.04), (0, y0 - 0.005, z - 0.02), M["N_PriceRail"])
        mb.box((L - 0.12, 0.02, 0.01), (0, y0 + 0.03, z - 0.025), M["N_LED_Cool"])
    mb.box((L, 0.9, 0.08), (0, 0, 1.96), c)
    mb.box((L, 0.10, 0.10), (0, -0.40, 1.87), fr)                 # Nachtrollo-Kassette
    mb.box((L - 0.1, 0.02, 0.01), (0, -0.30, 1.91), M["N_LED_Cool"])
    return mb.mesh(name)

# ---------------------------------------------------------------- 5. O&G, Backwaren
TIER_STEPS = []
def produce_tier_mesh():
    """Stufenregal 2.10 x 1.30, hinten 1.40, vorn 0.75; 3 schraege Stufen (15 Grad). Front -Y."""
    wd = M["N_Wood"]
    ys = (-0.65, -0.2167, 0.2167, 0.65)
    zf = [0.75 + 0.2167 * k for k in range(3)]
    zb = [z + 0.4333 * math.tan(math.radians(15)) for z in zf]
    TIER_STEPS[:] = [(ys[k], ys[k + 1], zf[k], zb[k]) for k in range(3)]
    prof = [(-0.65, 0.0), (0.65, 0.0), (0.65, 1.40), (0.63, 1.40), (0.63, zb[2])]
    prof += [(ys[2], zf[2]), (ys[2], zb[1]), (ys[1], zf[1]), (ys[1], zb[0]), (ys[0], zf[0])]
    mb = MB()
    mb.prism_x(prof, -1.05, 1.05, wd)
    for i in range(14):                                              # Latten auf der Rueckseite
        mb.box((0.11, 0.02, 1.38), (-0.975 + 0.15 * i, 0.66, 0.69), wd)
    for k in range(3):                                               # Holzleisten zwischen den Kisten
        y0, y1, z0, z1 = TIER_STEPS[k]
        for x in (-0.335, 0.335):
            mb.box((0.06, 0.433, 0.05), (x, (y0 + y1) / 2, (z0 + z1) / 2 + 0.02), wd,
                   rot=(math.radians(15), 0, 0))
    mb.box((2.10, 0.03, 0.12), (0, 0.635, 1.46), M["N_Black"])
    for x in (-0.67, 0.0, 0.67):
        mb.box((0.20, 0.005, 0.10), (x, 0.617, 1.46), M["N_Label"])
    return mb.mesh("NX_Produce_Tier")

def crate_mesh():
    m = M["N_Crate"]
    mb = MB()
    w, d, h = 0.60, 0.40, 0.18
    v = [(-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (w / 2, d / 2, 0), (-w / 2, d / 2, 0),
         (-w / 2, -d / 2, h), (w / 2, -d / 2, h), (w / 2, d / 2, h), (-w / 2, d / 2, h)]
    mb.poly(v, [(0, 1, 2, 3), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], m)
    mb.box((w, 0.012, 0.03), (0, -d / 2, h - 0.015), M["N_Black"])
    mb.box((w, 0.012, 0.03), (0, d / 2, h - 0.015), M["N_Black"])
    return mb.mesh("NX_Crate")

def produce_promo_mesh(L=1.0833):
    sh, red = M["N_Shelf"], M["N_PriceRail_Promo"]
    mb = MB()
    mb.box((L, 0.5, 0.10), (0, 0, 0.05), sh)
    mb.box((L, 0.03, 1.5), (0, 0.235, 0.85), M["N_Back"])
    for x in (-L / 2 + 0.015, L / 2 - 0.015):
        mb.box((0.03, 0.06, 1.6), (x, 0.22, 0.8), sh)
    shelf_side(mb, L, -1, -0.22, levels=(0.14, 0.52, 0.90, 1.28), rail=red, slope=10)
    sm = sign_mesh("TMP_Sign", min(1.0, L), 0.30, 0.02, M["N_Sign_Aktion"], sh)
    mb.add_mesh(sm, Tr(0, 0.22, 1.75)); bpy.data.meshes.remove(sm)
    return mb.mesh("NX_Produce_Promo")

BAK_COLS = [-1.8 + 0.03 + 0.4 + 0.83 * i for i in range(4)]      # Fachmitten (x) der 4 Spalten
BAK_ROWS = [0.32 + 0.35 * j for j in range(5)]                    # Fachboden (z) der 5 Reihen

def bakery_mesh():
    wd, fr, gl = M["N_Wood"], M["N_Cooler_Frame"], M["N_Glass"]
    mb = MB()
    mb.box((3.6, 0.05, 2.1), (0, 0.325, 1.05), wd)
    mb.box((3.6, 0.7, 0.04), (0, 0, 2.08), wd)
    mb.box((3.6, 0.7, 0.05), (0, 0, 0.025), wd)
    for i in range(5):
        x = -1.8 + 0.015 + 0.83 * i
        mb.box((0.03, 0.7, 2.06), (x, 0, 1.05), wd)
    mb.box((0.03, 0.7, 2.06), (1.785, 0, 1.05), wd)
    for x in BAK_COLS:
        for j, z in enumerate(BAK_ROWS):
            mb.box((0.80, 0.62, 0.015), (x, 0.0, z), M["N_Wire"])
            mb.box((0.80, 0.66, 0.02), (x, 0.0, z - 0.02), wd)
            # Glasklappe 0.80 x 0.35, Scharnier oben, schwarzer Rahmen
            zc = z + 0.17
            mb.box((0.76, 0.008, 0.31), (x, -0.345, zc), gl)
            for xx in (x - 0.39, x + 0.39):
                mb.box((0.02, 0.02, 0.33), (xx, -0.345, zc), fr)
            for zz in (zc - 0.165, zc + 0.165):
                mb.box((0.80, 0.02, 0.02), (x, -0.345, zz), fr)
            mb.box((0.18, 0.03, 0.02), (x, -0.365, zc - 0.13), M["N_Steel"])
    mb.box((3.3, 0.02, 0.26), (-0.15, -0.34, 0.17), wd)               # unteres Fach: Tueten/Zangen
    # Tueten-/Zangenspender rechts (Edelstahl)
    mb.box((0.22, 0.4, 1.0), (1.66, -0.1, 0.9), M["N_Steel"])
    mb.box((0.18, 0.02, 0.25), (1.66, -0.31, 1.15), M["N_Cardboard"])
    return mb.mesh("NX_Bakery")

def bread_rack_mesh():
    wd = M["N_Wood"]
    mb = MB()
    for x in (-0.29, 0.29):
        mb.box((0.02, 0.3, 1.2), (x, 0, 0.6), wd)
    mb.box((0.6, 0.02, 1.2), (0, 0.14, 0.6), wd)
    for z in (0.15, 0.55, 0.95):
        mb.box((0.56, 0.28, 0.02), (0, 0, z), wd)
    sm = sign_mesh("TMP_Sign", 0.6, 0.2, 0.01, M["N_Sign_Vortag"], M["N_Label"], both=False)
    mb.add_mesh(sm, Tr(0, -0.05, 1.32)); bpy.data.meshes.remove(sm)
    for x in (-0.25, 0.25):
        mb.box((0.02, 0.02, 0.1), (x, 0.0, 1.21), wd)
    return mb.mesh("NX_Bread_Rack")

# ---------------------------------------------------------------- 6. Aktion, Kasse, Eingang
def promo_table_mesh():
    sk = M["N_Promo_Skirt"]
    mb = MB()
    mb.box((2.4, 1.2, 0.73), (0, 0, 0.365), sk, bevel=0.005)
    for y in (-0.585, 0.585):
        mb.box((2.4, 0.03, 0.12), (0, y, 0.79), sk)
        mb.box((2.3, 0.01, 0.04), (0, y * 1.03, 0.80), M["N_PriceRail_Promo"])
    for x in (-1.185, 1.185):
        mb.box((0.03, 1.14, 0.12), (x, 0, 0.79), sk)
    mb.box((2.34, 1.14, 0.01), (0, 0, 0.735), M["N_Cardboard"])
    return mb.mesh("NX_Promo_Table")

def checkout_mesh():
    """Kassentisch 1.0 (x) x 4.5 (y) x 0.9, Kunde/Kassengang im Westen (-x), Kassierplatz als
    Aussparung im Tisch (Ostseite, y -1.25..-0.25). Ursprung Mitte Grundflaeche."""
    co, st = M["N_Counter"], M["N_Steel"]
    mb = MB()
    mb.box((1.0, 1.0, 0.9), (0, -1.75, 0.45), co, bevel=0.005)             # Packablage Sued
    mb.box((0.45, 1.0, 0.9), (-0.275, -0.75, 0.45), co, bevel=0.005)        # Scannerblock (West)
    mb.box((1.0, 2.5, 0.9), (0, 1.0, 0.45), co, bevel=0.005)                # Bandteil Nord
    mb.box((0.5, 2.4, 0.02), (-0.24, 1.05, 0.91), M["N_Belt"])
    mb.box((0.03, 2.4, 0.04), (-0.505, 1.05, 0.93), st)
    mb.box((0.3, 0.3, 0.01), (-0.28, -0.75, 0.905), M["N_Glass"])           # Scannerglas
    mb.box((0.32, 0.32, 0.005), (-0.28, -0.75, 0.9), M["N_Black"])
    mb.box((0.03, 1.0, 0.25), (0.02, -0.75, 0.25), co)                      # Fussblende in der Aussparung
    mb.rod((0.15, -0.2, 0.9), (0.15, -0.35, 1.2), 0.015, st, seg=6)         # Bildschirm auf Arm
    mb.box((0.30, 0.03, 0.22), (0.15, -0.36, 1.25), M["N_Black"], rot=(0, 0, math.radians(90)))
    mb.box((0.005, 0.27, 0.19), (0.135, -0.36, 1.25), M["N_Screen"])
    mb.box((0.08, 0.16, 0.05), (-0.42, -1.15, 0.93), M["N_Black"])          # Kartenterminal
    mb.box((0.005, 0.06, 0.04), (-0.462, -1.15, 0.95), M["N_Screen"])
    # Kassen-Aufsatz ueber dem Band (Faecher mit Glasfront), auf 2 Pfosten
    for y in (0.5, 1.7):
        mb.box((0.04, 0.04, 0.5), (0.38, y, 1.15), st)
    mb.box((0.3, 1.2, 0.6), (0.3, 1.1, 1.7), M["N_Black"])
    mb.box((0.01, 1.16, 0.56), (0.145, 1.1, 1.7), M["N_Glass"])
    for z in (1.55, 1.75):
        mb.box((0.28, 1.18, 0.01), (0.3, 1.1, z), M["N_Counter"])
    # Kassennummer-Mast am Nordende
    mb.cyl(0.025, 2.4, (0.40, 2.20, 1.2), st, seg=8)
    # Quengelfach an der Westseite (im Gang): 1.25 x 0.25 x 1.0, 3 Boeden
    qx = -0.625
    mb.box((0.25, 1.25, 0.04), (qx, 1.25, 0.98), co)
    mb.box((0.02, 1.25, 1.0), (-0.51, 1.25, 0.5), co)
    for y in (0.635, 1.865):
        mb.box((0.25, 0.02, 1.0), (qx, y, 0.5), co)
    for z in (0.12, 0.42, 0.72):
        mb.box((0.23, 1.21, 0.015), (qx, 1.25, z - 0.0075), M["N_Shelf_Board"])
        mb.box((0.01, 1.21, 0.035), (-0.745, 1.25, z - 0.01), M["N_PriceRail"])
    return mb.mesh("NX_Checkout")

def chair_mesh():
    b = M["N_Black"]
    mb = MB()
    for i in range(5):
        a = 2 * math.pi * i / 5
        mb.rod((0, 0, 0.05), (0.28 * math.cos(a), 0.28 * math.sin(a), 0.03), 0.015, b, seg=4)
    mb.cyl(0.025, 0.5, (0, 0, 0.3), M["N_Steel"], seg=8)
    mb.cyl(0.22, 0.07, (0, 0, 0.58), b, seg=12)
    mb.box((0.06, 0.38, 0.32), (0.2, 0, 0.85), b)
    return mb.mesh("NX_Chair")

def bottle_return_mesh():
    """Pfandautomat in der weissen Wand: Front 0.90 x 1.90 (lokal -Y), Anleitungstafel links daneben."""
    g = M["N_Return_Grey"]
    mb = MB()
    mb.box((0.9, 0.6, 1.9), (0, 0.28, 0.95), g)
    mb.cyl(0.11, 0.03, (0, -0.02, 1.05), M["N_Hole"], seg=16, axis='Y')
    mb.cyl(0.13, 0.02, (0, -0.025, 1.05), M["N_Black"], seg=16, axis='Y')
    mb.box((0.20, 0.01, 0.15), (0.0, -0.025, 1.42), M["N_Return_Screen"])
    mb.box((0.26, 0.012, 0.2), (0.0, -0.022, 1.42), M["N_Black"])
    mb.box((0.10, 0.02, 0.02), (0.25, -0.03, 1.25), M["N_Black"])           # Bon-Ausgabe
    mb.box((0.12, 0.02, 0.06), (-0.25, -0.03, 1.25), M["N_Brand_Blue"])     # Taste
    mb.box((0.9, 0.02, 0.35), (0, -0.01, 1.72), M["N_Wall"])
    sm = sign_mesh("TMP_Sign", 0.28, 0.45, 0.01, M["N_Pfand_Board"], M["N_Label"], both=False)
    mb.add_mesh(sm, Tr(-0.61, -0.005, 1.35)); bpy.data.meshes.remove(sm)
    return mb.mesh("NX_Bottle_Return")

def basket_mesh():
    """Einkaufskorb 0.43 x 0.30 x 0.22, blau mit Gitterwaenden, 2 schwarze Griffe."""
    bl = M["N_Basket_Blue"]
    mb = MB()
    w0, d0, w1, d1, h = 0.39, 0.26, 0.43, 0.30, 0.22
    v = [(-w0 / 2, -d0 / 2, 0), (w0 / 2, -d0 / 2, 0), (w0 / 2, d0 / 2, 0), (-w0 / 2, d0 / 2, 0),
         (-w1 / 2, -d1 / 2, h), (w1 / 2, -d1 / 2, h), (w1 / 2, d1 / 2, h), (-w1 / 2, d1 / 2, h)]
    mb.poly(v, [(0, 1, 2, 3), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], bl)
    for a, b in ((4, 5), (5, 6), (6, 7), (7, 4)):
        mb.rod(v[a], v[b], 0.006, M["N_Brand_Blue"], seg=4)
    for y in (-0.06, 0.06):
        mb.rod((-0.17, y, h), (0.0, y, h + 0.05), 0.008, M["N_Black"], seg=4)
        mb.rod((0.0, y, h + 0.05), (0.17, y, h), 0.008, M["N_Black"], seg=4)
    return mb.mesh("NX_Basket")

def basket_dolly_mesh():
    mb = MB()
    mb.box((0.45, 0.32, 0.03), (0, 0, 0.07), M["N_Brand_Blue"])
    for x in (-0.18, 0.18):
        for y in (-0.12, 0.12):
            mb.cyl(0.03, 0.03, (x, y, 0.03), M["N_Black"], seg=8, axis='Y')
    mb.rod((-0.2, 0, 0.08), (-0.2, 0, 0.95), 0.012, M["N_Steel"], seg=6)
    return mb.mesh("NX_Basket_Dolly")

def pallet_mesh():
    p = M["N_Pallet"]
    mb = MB()
    for y in (-0.3375, -0.17, 0.0, 0.17, 0.3375):
        mb.box((1.2, 0.125 if abs(y) > 0.3 else 0.1, 0.022), (0, y, 0.133), p)
    for x in (-0.5275, 0.0, 0.5275):
        mb.box((0.145, 0.8, 0.022), (x, 0, 0.111), p)
        for y in (-0.3375, 0.0, 0.3375):
            mb.box((0.145, 0.1, 0.078), (x, y, 0.061), p)
    for y in (-0.3375, 0.0, 0.3375):
        mb.box((1.2, 0.1, 0.022), (0, y, 0.011), p)
    return mb.mesh("NX_Pallet")

def symbol_mesh(kind, s=0.30):
    """Flaches weisses Strich-Symbol (Ebene XZ, Front -Y), Hoehe ca. s."""
    w = M["N_Sign_Letter"]; t = 0.012
    mb = MB()
    def disc(x, z, r, sx=1.0, sz=1.0):
        mb.cyl(r, t, (0, 0, 0), w, seg=16, axis='Y', matrix=Tr(x, 0, z) @ Matrix.Diagonal((sx, 1, sz, 1)))
    def bar(x0, z0, x1, z1, r=0.02):
        mb.rod((x0, 0, z0), (x1, 0, z1), r, w, seg=4)
    if kind == "togo":
        bar(-0.08, -0.13, -0.11, 0.1, 0.025); bar(0.08, -0.13, 0.11, 0.1, 0.025); bar(-0.08, -0.13, 0.08, -0.13)
        bar(-0.13, 0.12, 0.13, 0.12, 0.025)
    elif kind == "pretzel":
        mb.torus(0.11, 0.022, (0, 0, 0), w, seg=12, rseg=4, matrix=Rx(90))
        bar(-0.1, -0.08, 0.1, 0.06); bar(0.1, -0.08, -0.1, 0.06)
    elif kind == "cup":
        bar(-0.11, 0.1, -0.09, -0.12, 0.025); bar(0.09, 0.1, 0.07, -0.12, 0.025); bar(-0.09, -0.12, 0.07, -0.12, 0.025)
        mb.torus(0.06, 0.018, (0, 0, 0), w, seg=10, rseg=4, matrix=Tr(0.13, 0, 0.0) @ Rx(90))
        bar(-0.15, -0.15, 0.15, -0.15)
    elif kind == "candy":
        disc(0, 0, 0.08, 1.4, 1.0)
        mb.poly([(-0.11, 0, 0), (-0.2, 0, 0.08), (-0.2, 0, -0.08)], [(0, 1, 2)], w)
        mb.poly([(0.11, 0, 0), (0.2, 0, -0.08), (0.2, 0, 0.08)], [(0, 1, 2)], w)
    elif kind == "fish":
        disc(0, 0, 0.1, 1.6, 0.8)
        mb.poly([(0.13, 0, 0), (0.24, 0, 0.09), (0.24, 0, -0.09)], [(0, 1, 2)], w)
    elif kind == "meat":
        disc(0, 0, 0.12, 1.3, 0.9); disc(0.12, 0.05, 0.035)
    elif kind == "sausage":
        bar(-0.14, -0.04, 0.14, 0.06, 0.05)
    elif kind == "cheese":
        mb.poly([(-0.15, 0, -0.1), (0.15, 0, -0.1), (0.15, 0, 0.1)], [(0, 1, 2)], w)
    elif kind == "snow":
        for a in (0, 60, 120):
            r = math.radians(a)
            bar(-0.14 * math.cos(r), -0.14 * math.sin(r), 0.14 * math.cos(r), 0.14 * math.sin(r), 0.018)
    return mb.mesh("NX_Symbol_" + kind)

# ---------------------------------------------------------------- Waende, Schilder
def wall_place(side, s, off, z):
    """Matrix an einer Innenwand, Front (lokal -Y) zeigt in den Raum, lokal +x = rechts aus Kundensicht.
    side 'L' (x 0.3), 'B' (y 30.3), 'R' (x 27.7); s = Lage entlang der Wand (y bzw. x)."""
    if side == 'L':
        return Tr(0.3 + off, s, z) @ Rz(90)
    if side == 'B':
        return Tr(s, 30.3 - off, z)
    return Tr(27.7 - off, s, z) @ Rz(-90)

def build_wall_signs():
    C = COLL["N_SIGNS"]
    # Wandband z 2.10-2.90, 2 cm vor der Wand; ueber Fleisch/Wurst Holzpaneel
    bands = [("L", 4.4, 29.3, "N_Band_Petrol"), ("B", 0.3, 25.3, "N_Wood_Dark"), ("B", 25.3, 27.7, "N_Band_Petrol"),
             ("R", 8.0, 30.3, "N_Band_Petrol")]
    for i, (side, s0, s1, mat) in enumerate(bands):
        me = box_mesh(f"N_Wall_Band_{i + 1}", (s1 - s0, 0.02, 0.8), M[mat])
        obj_m(f"N_Wall_Band_{i + 1}", me, C, wall_place(side, (s0 + s1) / 2 if side != 'R' else (s0 + s1) / 2,
                                                       0.03, 2.5))
    secs = [("L", 4.8, 7.3, "FRISCH & FERTIG", "togo"), ("L", 7.3, 14.65, "BACKWAREN", "pretzel"),
            ("L", 14.65, 18.4, "FRÜHSTÜCK", "cup"), ("L", 18.4, 23.4, "SÜSSWAREN", "candy"),
            ("L", 23.4, 25.9, "FRISCH & FERTIG", "togo"), ("L", 25.9, 28.4, "FISCH", "fish"),
            ("B", 0.3, 10.3, "FLEISCH", "meat"), ("B", 10.3, 25.3, "WURST", "sausage"),
            ("R", 8.0, 20.5, "TIEFKÜHL", "snow"), ("R", 20.5, 28.0, "KÄSE & MILCH", "cheese")]
    syms = {}
    cap = 0.30
    for i, (side, s0, s1, word, sym) in enumerate(secs):
        me = text_mesh(f"N_Sign_Text_{i + 1:02d}", word, cap / 0.72, M["N_Sign_Letter"], 0.025, res=3, font=font("bold"))
        xs = [v.co.x for v in me.vertices]
        tw = max(xs) - min(xs)
        avail = (s1 - s0) - 0.75
        f = min(1.0, avail / tw)
        if f < 1.0:
            me.transform(Matrix.Diagonal((f, f, 1, 1)))
        tw *= f
        mid = (s0 + s1) / 2
        # lokale x-Achse: L/B nach +s, R nach -s
        sgn = -1 if side == 'R' else 1
        base = wall_place(side, mid, 0.065, 2.5)
        obj_m(f"N_Sign_Text_{i + 1:02d}", me, C, base @ Tr(0.22, 0, 0) @ Rx(90))
        if sym not in syms:
            syms[sym] = symbol_mesh(sym)
        obj_m(f"N_Sign_Symbol_{i + 1:02d}", syms[sym], C, base @ Tr(0.22 - tw / 2 - 0.25, -0.006, 0))

# ---------------------------------------------------------------- Aufstellung
def build_fixtures():
    for n in ("N_FIXTURE_TEMPLATES",):
        new_coll(n, hidden=True)
    for n in ("N_SHELVES", "N_COOLING", "N_PRODUCE", "N_BAKERY", "N_PROMO", "N_CHECKOUT", "N_ENTRY",
              "N_CARTS", "N_CEILING"):
        new_coll(n)
    fix_materials()
    bpy.data.objects["N_Floor_Sales"].data.materials[0] = M["N_Floor"]
    TPL_OBJ["NX_Cart"] = obj("NX_Cart", FIX_TPL["NX_Cart"], COLL["N_FIXTURE_TEMPLATES"])
    tpl("NX_Gondola", gondola_mesh()); tpl("NX_WallShelf", wall_shelf_mesh()); tpl("NX_Endcap", endcap_mesh())
    if PRICE_RAIL_COLOR in ("grau", "mix30"):
        tpl("NX_Gondola_Dark", gondola_mesh("NX_Gondola_Dark", M["N_PriceRail_Dark"]))
    tpl("NX_WineRack", wine_rack_mesh())
    tpl("NX_Cooler_Doors", cooler_doors_mesh("NX_Cooler_Doors"))
    tpl("NX_Cooler_Doors_Wurst", cooler_doors_mesh("NX_Cooler_Doors_Wurst", "wurst"))
    tpl("NX_Freezer_Doors", cooler_doors_mesh("NX_Freezer_Doors", "tk"))
    tpl("NX_Cooler_Open", cooler_open_mesh("NX_Cooler_Open"))
    tpl("NX_Cooler_Open_375", cooler_open_mesh("NX_Cooler_Open_375", 3.75))
    tpl("NX_Produce_Tier", produce_tier_mesh()); tpl("NX_Crate", crate_mesh())
    tpl("NX_Produce_Promo", produce_promo_mesh()); tpl("NX_Bakery", bakery_mesh())
    tpl("NX_Bread_Rack", bread_rack_mesh()); tpl("NX_Promo_Table", promo_table_mesh())
    tpl("NX_Checkout", checkout_mesh()); tpl("NX_Chair", chair_mesh())
    tpl("NX_Bottle_Return", bottle_return_mesh()); tpl("NX_Basket", basket_mesh())
    tpl("NX_Basket_Dolly", basket_dolly_mesh()); tpl("NX_Pallet", pallet_mesh())
    tpl("NX_Cart_Kids", cart_mesh("NX_Cart_Kids", 0.5, kids=True))
    build_interior_arch()
    build_entry_checkout()
    build_wall_fixtures()
    build_middle()
    build_wall_signs()
    build_ceiling_lights()
    # Platzhalter-Innenlicht aus Teil 1 entfaellt (echte Beleuchtung)

def build_interior_arch():
    A = COLL["N_ARCH"]; w = M["N_Wall"]
    single_box("N_Lining_Left", (0.01, 30.0, 5.3), (0.305, 15.3, 2.65), w, A)
    single_box("N_Lining_Back", (27.4, 0.01, 5.3), (14.0, 30.295, 2.65), w, A)
    single_box("N_Lining_Front", (27.4, 0.01, 1.7), (14.0, 0.305, 4.45), w, A)
    single_box("N_Lining_Inner", (0.01, 30.0, 5.3), (27.695, 15.3, 2.65), w, A)

def build_entry_checkout():
    E, K, CA = COLL["N_ENTRY"], COLL["N_CHECKOUT"], COLL["N_CARTS"]
    w, fr, gl = M["N_Wall"], M["N_Cooler_Frame"], M["N_Glass"]
    # Pfandraum: weisse Wand x 1.4-1.5, Nordwand, Decke
    single_box("N_Pfand_Wall", (0.1, 4.0, 2.6), (1.45, 2.3, 1.3), w, E)
    single_box("N_Pfand_Wall_N", (1.2, 0.1, 2.6), (0.9, 4.25, 1.3), w, E)
    single_box("N_Pfand_Roof", (1.2, 4.0, 0.05), (0.9, 2.3, 2.625), w, E)
    for i, y in enumerate((1.4, 2.6)):
        place(f"N_Bottle_Return_{i + 1}", "NX_Bottle_Return", E, W((1.52, y, 0), 90))
    # Windfang aus Glaswaenden (2.6 hoch)
    mb = MB()
    def glass_wall(p0, p1, h=2.6):
        p0, p1 = Vector(p0), Vector(p1)
        d = p1 - p0; L = d.length; c = (p0 + p1) / 2
        rot = math.atan2(d.y, d.x)
        mb.box((L, 0.012, h - 0.1), (c.x, c.y, (h - 0.1) / 2 + 0.05), gl, rot=(0, 0, rot))
        mb.box((L, 0.05, 0.05), (c.x, c.y, h - 0.025), fr, rot=(0, 0, rot))
        mb.box((L, 0.05, 0.05), (c.x, c.y, 0.025), fr, rot=(0, 0, rot))
        for p in (p0, p1):
            mb.box((0.05, 0.05, h), (p.x, p.y, h / 2), fr)
    glass_wall((4.1, 4.3), (6.3, 4.3))
    glass_wall((6.3, 0.3), (6.3, 0.5)); glass_wall((6.3, 2.3), (6.3, 4.3))
    mb.box((0.06, 1.8, 0.3), (6.3, 1.4, 2.45), fr)                        # Kaempfer ueber der Ausgangstuer
    obj("N_Windfang", mb.mesh("N_Windfang"), E)
    # Eingangsklappe (2 Schwenkfluegel, nur nach innen) x 1.5-4.1
    fl = MB()
    fl.box((1.25, 0.012, 1.1), (0.625, 0, 0.75), gl)
    for z in (0.2, 1.3):
        fl.box((1.25, 0.03, 0.04), (0.625, 0, z), fr)
    fl.box((0.04, 0.04, 1.2), (0.02, 0, 0.75), fr); fl.box((0.03, 0.03, 1.1), (1.24, 0, 0.75), fr)
    flap = fl.mesh("NX_Entry_Flap")
    tpl("NX_Entry_Flap", flap)
    place("N_Entry_Flap_L", "NX_Entry_Flap", E, W((1.55, 4.3, 0), 0))
    place("N_Entry_Flap_R", "NX_Entry_Flap", E, W((4.05, 4.3, 0), 180))
    # Ausgangs-Schiebetuer (nur raus) x 6.3, y 0.5-2.3
    dm = MB(); dm.box((0.012, 0.9, 2.2), (0, 0, 1.1), gl)
    for y in (-0.43, 0.43):
        dm.box((0.04, 0.04, 2.2), (0, y, 1.1), fr)
    for z in (0.05, 2.18):
        dm.box((0.04, 0.9, 0.04), (0, 0, z), fr)
    tpl("NX_Exit_Door", dm.mesh("NX_Exit_Door"))
    place("N_Exit_Door_1", "NX_Exit_Door", E, W((6.3, 0.95, 0)))
    place("N_Exit_Door_2", "NX_Exit_Door", E, W((6.33, 1.85, 0)))
    single_box("N_Mat_Inside", (3.0, 2.6, 0.012), (3.5, 1.7, 0.016), M["Mat_Dark"], E)
    # Korbstapel und Kinderwagen im Windfang
    for i, x in enumerate((4.6, 5.2)):
        place(f"N_Basket_Dolly_{i + 1}", "NX_Basket_Dolly", CA, W((x, 4.0, 0)))
        for k in range(12):
            place(f"N_Basket_{i + 1}_{k + 1:02d}", "NX_Basket", CA, W((x, 4.0, 0.085 + 0.05 * k)))
    for i, y in enumerate((1.0, 1.8)):
        place(f"N_Cart_Kids_{i + 1}", "NX_Cart_Kids", CA, W((5.6, y, 0)))
    # Gelaender zwischen Ausgangsweg und Laden
    mb = MB(); st = M["N_Steel"]
    mb.rod((6.3, 2.5, 1.0), (18.6, 2.5, 1.0), 0.025, st, seg=8)
    mb.rod((6.3, 2.5, 0.5), (18.6, 2.5, 0.5), 0.015, st, seg=6)
    x = 6.3
    while x <= 18.61:
        mb.rod((x, 2.5, 0), (x, 2.5, 1.0), 0.02, st, seg=6)
        x += 1.5
    mb.rod((18.6, 2.5, 0), (18.6, 2.5, 1.0), 0.02, st, seg=6)
    obj("N_Railing", mb.mesh("N_Railing"), E)
    # Kassen K1-K4 (Tischmitte x), Kassierer in der Aussparung, Kassennummer-Leuchtkasten
    SLOTS["CHECKOUT"] = []
    for i, xc in enumerate((20.35, 22.6, 24.85, 27.1)):
        Wk = W((xc, 4.75, 0))
        place(f"N_Checkout_K{i + 1}", "NX_Checkout", K, Wk)
        place(f"N_Checkout_K{i + 1}_Chair", "NX_Chair", K, Wk @ Tr(0.24, -0.75, 0) @ Rz(180))
        img = text_image(f"IMG_Kasse_{i + 1}", 0.3, 0.3, "#00407F", [(str(i + 1), 0.15, 0.15, 0.2, 0.2, "#FFFFFF")],
                         nx=128)
        mt = image_mat(f"MAT_N_Kasse_{i + 1}", img, 0.4, emit=3.0)
        obj_m(f"N_Checkout_K{i + 1}_Number", sign_mesh(f"N_Checkout_Number_{i + 1}", 0.3, 0.3, 0.1, mt,
                                                         M["N_Brand_Blue"]),
              K, Wk @ Tr(0.40, 2.20, 2.4) @ Rz(90))
        quengel = Wk @ Tr(-0.75, 1.25, 0) @ Rz(-90)         # Front nach Westen (-X), lokal +y in das Fach
        aufsatz = Wk @ Tr(0.15, 1.1, 0) @ Rz(-90)
        SLOTS["CHECKOUT"].append({"quengel": quengel, "aufsatz": aufsatz})
    # Muelleimer, Packtisch
    mb = MB(); mb.cyl(0.175, 0.7, (0, 0, 0.35), M["N_Steel"], seg=12); mb.cyl(0.15, 0.01, (0, 0, 0.7), M["N_Black"], seg=12)
    obj("N_Bin_In", mb.mesh("N_Bin_In"), K, (18.3, 1.4, 0))
    single_box("N_Packtisch", (4.0, 0.5, 0.9), (14.0, 0.55, 0.45), M["N_Counter"], K)

def build_wall_fixtures():
    S, C, B = COLL["N_SHELVES"], COLL["N_COOLING"], COLL["N_BAKERY"]
    # 7.2 linke Wand (Front nach +X)
    o = place("N_Cooler_Open_FF_V", "NX_Cooler_Open", C, W((0.85, 6.05, 0), 90))
    SLOTS["FF_V"] = [frame_front(o.matrix_world, 0.9)]
    o = place("N_Bakery", "NX_Bakery", B, W((0.65, 9.1, 0), 90))
    SLOTS["BAKERY"] = o.matrix_world.copy()
    o = place("N_Bread_Rack", "NX_Bread_Rack", B, W((1.15, 7.6, 0), 90))
    SLOTS["BREAD_RACK"] = frame_front(o.matrix_world, 0.3)
    mb = MB()
    mb.cyl(0.15, 0.5, (0, 0, 0.25), M["N_Wire"], seg=12)
    mb.cyl(0.15, 0.01, (0, 0, 0.02), M["N_Steel"], seg=12)
    mb.torus(0.15, 0.006, (0, 0, 0.5), M["N_Steel"], seg=12, rseg=4)
    obj("N_Baguette_Basket", mb.mesh("NX_Baguette_Basket"), B, (1.15, 10.55, 0))
    SLOTS["BAGUETTE"] = Vector((1.15, 10.55, 0.03))
    for key, y0, n in (("WL_BACK", 10.9, 3), ("WL_FRUEH", 14.65, 3), ("WL_SUESS", 18.4, 4)):
        SLOTS[key] = []
        for i in range(n):
            o = place(f"N_WallShelf_{key[3:]}_{i + 1}", "NX_WallShelf", S, W((0.55, y0 + 0.625 + 1.25 * i, 0), 90))
            SLOTS[key].append(frame_front(o.matrix_world, 0.5))
    o = place("N_Cooler_Open_FF_H", "NX_Cooler_Open", C, W((0.85, 24.65, 0), 90))
    SLOTS["FF_H"] = [frame_front(o.matrix_world, 0.9)]
    o = place("N_Cooler_Fish", "NX_Cooler_Doors", C, W((0.8, 27.15, 0), 90))
    SLOTS["FISH"] = [frame_front(o.matrix_world, 1.0)]
    mb = MB(); mb.box((0.9, 1.0, 2.1), (0, 0, 1.05), M["N_Wall"])
    corner = mb.mesh("NX_Corner_Blende")
    obj_m("N_Corner_L", corner, C, W((0.8, 28.85, 0), 90))
    # 7.3 Rueckwand (Front nach -Y)
    SLOTS["MEAT"] = []; SLOTS["WURST"] = []
    for i in range(4):
        o = place(f"N_Cooler_Meat_{i + 1}", "NX_Cooler_Doors", C, W((0.3 + 1.25 + 2.5 * i, 29.8, 0)))
        SLOTS["MEAT"].append(frame_front(o.matrix_world, 1.0))
    for i in range(6):
        o = place(f"N_Cooler_Wurst_{i + 1}", "NX_Cooler_Doors_Wurst", C, W((10.3 + 1.25 + 2.5 * i, 29.8, 0)))
        SLOTS["WURST"].append(frame_front(o.matrix_world, 1.0))
    single_box("N_Corner_B", (1.4, 1.0, 2.1), (26.0, 29.8, 1.05), M["N_Wall"], C)
    # 7.4 rechte Wand (Front nach -X); Modul 1 = vorn (kleines y)
    SLOTS["TK"] = []; SLOTS["KM"] = []
    for i in range(5):
        o = place(f"N_Freezer_{i + 1}", "NX_Freezer_Doors", C, W((27.2, 8.0 + 1.25 + 2.5 * i, 0), -90))
        SLOTS["TK"].append(frame_front(o.matrix_world, 1.0))
    for i in range(3):
        o = place(f"N_Cooler_KM_{i + 1}", "NX_Cooler_Doors", C, W((27.2, 20.5 + 1.25 + 2.5 * i, 0), -90))
        SLOTS["KM"].append(frame_front(o.matrix_world, 1.0))
    single_box("N_Corner_R", (1.0, 2.3, 2.1), (27.2, 29.15, 1.05), M["N_Wall"], C)

def gondola_row(key, xc, y0, n, coll):
    """Gondel-Reihe in y-Richtung (Modul 1 = vorn). Seite O = Front nach +X, W = Front nach -X."""
    SLOTS[key + "O"] = []; SLOTS[key + "W"] = []
    for i in range(n):
        Wm = W((xc, y0 + 0.625 + 1.25 * i, 0), 90)
        place(f"N_Gondola_{key}_M{i + 1}", gondola_template(key), coll, Wm)
        SLOTS[key + "O"].append(Wm @ Tr(0, -0.5, 0))
        SLOTS[key + "W"].append(Wm @ Tr(0, 0.5, 0) @ Rz(180))
    # Reihenfolge: lokal +x der W-Seite zeigt nach -Y, also Module fuer Kunden von rechts nach links

def build_middle():
    S, P, PR, C = COLL["N_SHELVES"], COLL["N_PROMO"], COLL["N_PRODUCE"], COLL["N_COOLING"]
    gondola_row("A1", 4.6, 9.7, 4, S)
    o = place("N_Endcap_A1", "NX_Endcap", S, W((4.6, 9.4, 0)))
    SLOTS["ENDCAP_A1"] = frame_front(o.matrix_world, 0.6)
    gondola_row("A3", 4.6, 21.7, 4, S)
    gondola_row("C1", 13.8, 8.7, 8, S)
    gondola_row("D1", 17.6, 9.3, 8, S)
    # Aktionstische (lange Seite in y)
    SLOTS["PROMO"] = []
    k = 0
    for key, xc, y0, n in (("A2", 4.6, 15.9, 2), ("B2", 9.2, 14.6, 4), ("C2", 13.8, 19.9, 2), ("D2", 17.6, 19.9, 1)):
        for i in range(n):
            k += 1
            Wm = W((xc, y0 + 1.2 + 2.4 * i, 0), 90)
            place(f"N_Promo_Table_{key}_{i + 1}", "NX_Promo_Table", P, Wm)
            SLOTS["PROMO"].append(Wm @ Tr(0, 0, 0.74))
    # O&G: B1 (2 Reihen Ruecken an Ruecken), U-Front, U-Rechts, Aktionsseite
    SLOTS["TIERS"] = {"B1W": [], "B1O": [], "UF": [], "UR": []}
    def tier(name, Wm, group):
        place(name, "NX_Produce_Tier", PR, Wm)
        steps = []
        for k_, (y0, y1, z0, z1) in enumerate(TIER_STEPS):
            row = []
            for j, x in enumerate((-0.67, 0.0, 0.67)):
                Mc = Wm @ Tr(x, (y0 + y1) / 2, (z0 + z1) / 2 + 0.005) @ Rx(15)
                place(f"{name}_Crate_{k_ + 1}{j + 1}", "NX_Crate", PR, Mc)
                row.append(Mc)
            steps.append(row)
        SLOTS["TIERS"][group].append(steps)
    for i in range(4):
        tier(f"N_Produce_B1W_{i + 1}", W((8.55, 5.0 + 1.05 + 2.1 * i, 0), -90), "B1W")
        tier(f"N_Produce_B1O_{i + 1}", W((9.85, 5.0 + 1.05 + 2.1 * i, 0), 90), "B1O")
    for i in range(3):
        tier(f"N_Produce_UF_{i + 1}", W((10.5 + 1.05 + 2.1 * i, 5.65, 0), 180), "UF")
    tier("N_Produce_UR_1", W((17.45, 7.35, 0), -90), "UR")
    SLOTS["OG_PROMO"] = []
    for i in range(3):
        o = place(f"N_Produce_Promo_{i + 1}", "NX_Produce_Promo", PR, W((18.35, 5.0 + 0.5417 + 1.0833 * i, 0), 90))
        SLOTS["OG_PROMO"].append(frame_front(o.matrix_world, 0.5))
    single_box("N_Produce_Promo_Blende", (0.5, 0.15, 1.6), (18.35, 8.325, 0.8), M["N_Shelf"], PR)
    # D3: Weinregale (Front -X) Ruecken an Ruecken mit verkuerztem offenem Kuehlregal (Front +X)
    SLOTS["WINE"] = []
    for i in range(3):
        o = place(f"N_WineRack_{i + 1}", "NX_WineRack", S, W((17.4, 22.95 + 0.625 + 1.25 * i, 0), -90))
        SLOTS["WINE"].append(o.matrix_world.copy())
    o = place("N_Cooler_Open_D3", "NX_Cooler_Open_375", C, W((18.15, 24.825, 0), 90))
    SLOTS["D3_COOL"] = [frame_front(o.matrix_world, 0.9)]
    # E: Getraenke-Palettenblock, 2 x 17 Europaletten (lange Seite in x)
    SLOTS["PALLETS_W"] = []; SLOTS["PALLETS_O"] = []
    for i in range(17):
        y = 9.3 + 0.4 + 0.8 * i
        for key, x in (("PALLETS_W", 21.5), ("PALLETS_O", 22.7)):
            place(f"N_Pallet_{key[-1]}_{i + 1:02d}", "NX_Pallet", P, W((x, y, 0)))
            SLOTS[key].append(Tr(x, y, 0.144))

def build_ceiling_lights():
    CE, L = COLL["N_CEILING"], COLL["N_LIGHTS"]
    single_box("N_Ceiling", (27.4, 30.0, 0.02), (14.0, 15.3, 5.31), M["N_Ceiling"], CE)
    bme = box_mesh("NX_Binder", (27.4, 0.2, 0.8), M["N_Wood"])
    tpl("NX_Binder", bme)
    for i, y in enumerate((5.3, 10.3, 15.3, 20.3, 25.3)):
        place(f"N_Binder_{i + 1}", "NX_Binder", CE, W((14.0, y, 4.9)))
    # LED-Lichtlinien in y ueber jeder Gangmitte + Flaechenlicht
    lme = box_mesh("NX_LED_Line", (0.06, 24.5, 0.06), M["N_LED"])
    tpl("NX_LED_Line", lme)
    ld = None
    for i, x in enumerate((2.7, 6.5, 11.9, 15.7, 19.5, 25.0)):
        place(f"N_LED_Line_{i + 1}", "NX_LED_Line", CE, W((x, 16.75, 4.4)))
        o = add_light(f"N_Light_LED_{i + 1}", 'AREA', 800, 4000, (x, 16.75, 4.36), L, size=0.06, size_y=24.5,
                      shadow=True, data=ld)
        ld = o.data
    single_box("N_LED_Line_Front", (21.0, 0.06, 0.06), (17.0, 3.7, 4.4), M["N_LED"], CE)
    add_light("N_Light_LED_Front", 'AREA', 700, 4000, (17.0, 3.7, 4.36), L, size=21.0, size_y=0.06)
    # Spot ueber jedem Kassierplatz
    sd = None
    for i, xc in enumerate((20.35, 22.6, 24.85, 27.1)):
        o = add_light(f"N_Light_Kasse_{i + 1}", 'SPOT', 200, 4000, (xc + 0.1, 4.0, 4.3), L, spot=70,
                      shadow=False, data=sd)
        sd = o.data
    # warmweisse Spots (Ø 0.15) ueber O&G und Backwaren im 1.5-m-Raster
    mb = MB(); mb.cyl(0.075, 0.04, (0, 0, 0), M["N_Black"], seg=12); mb.cyl(0.06, 0.005, (0, 0, -0.022), M["N_Spot_Warm"], seg=12)
    tpl("NX_Spot", mb.mesh("NX_Spot"))
    pts = [(x, y) for x in np.arange(8.5, 18.6, 1.5) for y in np.arange(5.5, 13.6, 1.5)]
    pts += [(1.6, y) for y in (7.6, 9.1, 10.6)]
    wd = None
    for i, (x, y) in enumerate(pts):
        place(f"N_Spot_{i + 1:02d}", "NX_Spot", CE, W((float(x), float(y), 4.48)))
        o = add_light(f"N_Light_Spot_{i + 1:02d}", 'SPOT', 120, 3000, (float(x), float(y), 4.44), L, spot=60,
                      shadow=False, data=wd)
        wd = o.data
    # Fuelllicht unter der Decke (Reflexion der hellen Decke/Waende, in Eevee sonst zu dunkel)
    add_light("N_Light_Ceiling_Fill", 'AREA', 3000, 4000, (14.0, 15.3, 5.2), L, size=26, size_y=29, shadow=False)
    add_light("N_Light_Ceiling_Up", 'AREA', 2500, 4000, (14.0, 15.3, 4.0), L, rot=(math.pi, 0, 0),
              size=26, size_y=29, shadow=False)

# ---------------------------------------------------------------- Abnahme Teil 2
def world_bbox(o):
    vs = [o.matrix_world @ Vector(c) for c in o.bound_box]
    return (min(v.x for v in vs), max(v.x for v in vs), min(v.y for v in vs), max(v.y for v in vs),
            min(v.z for v in vs), max(v.z for v in vs))

# Neben den 1.2 m breiten Aktionstischen (A2, C2) sind die Gaenge 2.7 statt 2.8 m (Lage laut 7.5).
FREE_PATHS = [("Wandgang links", 1.3, 4.1, 4.3, 15.9), ("Wandgang links an A2", 1.3, 4.0, 15.9, 20.7),
              ("Wandgang links hinten", 1.3, 4.1, 20.7, 29.3), ("Gang A-B", 5.2, 7.9, 9.1, 26.7),
              ("Gang B-C (im U)", 10.5, 13.3, 6.3, 19.9), ("Gang B-C an C2", 10.5, 13.2, 19.9, 24.7),
              ("Gang B-C hinten", 10.5, 13.3, 24.7, 26.7), ("Gang C-D", 14.4, 17.0, 8.7, 26.7),
              ("Gang C-D am U", 14.3, 16.8, 6.3, 8.7), ("Gang D-E", 18.6, 20.9, 9.3, 26.7),
              ("Gang vor Tiefkuehl", 23.3, 26.7, 8.0, 28.0), ("Hinterer Quergang", 1.3, 26.7, 26.7, 29.3),
              ("Vorderer Quergang", 6.3, 18.6, 2.5, 5.0), ("Innen im U", 10.5, 16.8, 6.3, 8.7),
              ("Warteraum", 18.6, 26.7, 7.0, 9.3), ("Ausgangsweg", 6.3, 27.7, 0.8, 2.5),
              ("Kassengang K1", 18.6, 19.6, 2.5, 7.0), ("Kassengang K2", 20.85, 21.85, 2.5, 7.0),
              ("Kassengang K3", 23.1, 24.1, 2.5, 7.0), ("Kassengang K4", 25.35, 26.35, 2.5, 7.0)]

def layout_check():
    print("---- Freie Wege (Teil 2, Abschnitt 8) ----")
    colls = ("N_SHELVES", "N_COOLING", "N_PRODUCE", "N_BAKERY", "N_PROMO", "N_CHECKOUT", "N_ENTRY", "N_CARTS")
    allowed = ("N_Bin_In", "N_Packtisch")           # stehen laut 7.1 bewusst im Ausgangsweg/an der Glasfront
    hits = {}
    for o in bpy.data.objects:
        if o.type != 'MESH' or not o.users_collection or o.users_collection[0].name not in colls:
            continue
        if o.name in allowed:
            continue
        x0, x1, y0, y1, z0, z1 = world_bbox(o)
        if z0 > 2.0 or z1 < 0.05:
            continue
        for nm, a, b, c, d in FREE_PATHS:
            if min(x1, b) - max(x0, a) > 0.05 and min(y1, d) - max(y0, c) > 0.05:
                hits.setdefault(nm, []).append(o.name)
    for nm, a, b, c, d in FREE_PATHS:
        lst = hits.get(nm, [])
        print(f"  {'OK  ' if not lst else 'FEHL'} {nm:22s} x {a}-{b}, y {c}-{d}" + (f"  -> {lst[:5]}" if lst else ""))
    print("  Hinweis: Kassengaenge 1.25 m, davon 0.25 m Quengelfach -> 1.0 m frei geprueft.")
    return hits

def check_fixtures():
    print("---- Abnahme Teil 2 ----")
    tmeshes = {me for me in FIX_TPL.values()}
    inst = [o for o in bpy.data.objects if o.type == 'MESH' and o.data in tmeshes
            and o.users_collection and o.users_collection[0].name != "N_FIXTURE_TEMPLATES"]
    unused = [n for n, me in FIX_TPL.items() if me.users < 2]
    print(f"  {len(FIX_TPL)} Vorlagen, {len(inst)} Linked Duplicates, ungenutzt: {unused or 'keine'}")
    big = []
    for n, me in FIX_TPL.items():
        t = mesh_tris(me)
        lim = 1500 if "Cart" in n else 2000
        if t > lim and n not in ("NX_Bakery",):
            big.append((n, t))
    print("  Vorlagen ueber Dreiecks-Grenze (Modul 2000 / Wagen 1500):", big or "keine",
          f"| NX_Bakery {mesh_tris(FIX_TPL['NX_Bakery'])} (3.6-m-Station), NX_Cart {mesh_tris(FIX_TPL['NX_Cart'])}")
    t = count_tris(["N_SHELVES", "N_COOLING", "N_PRODUCE", "N_BAKERY", "N_PROMO", "N_CHECKOUT", "N_ENTRY",
                    "N_CARTS", "N_SIGNS", "N_CEILING"])
    print(f"  Dreiecke Einrichtung: {t:,} (Budget 1.500.000) {'OK' if t < 1500000 else 'ZU VIEL'}")
    layout_check()

def hide_ceiling():
    names = ("N_Roof", "N_Ceiling", "N_Rooftop_Unit", "N_Rooftop_Fans", "N_Attika_Cap", "N_LED_Line_Front")
    return [o for o in bpy.data.objects if o.name in names or
            o.name.startswith(("N_PV_", "N_Binder_", "N_LED_Line_", "N_Sign_Box_", "N_Spot_"))]

def hide_vogel():
    return hide_ceiling() + [o for o in bpy.data.objects if o.name in
                             ("N_Fascia_Front", "N_Canopy", "N_Canopy_Soffit", "N_Lining_Front",
                              "N_Wall_Inner_Top", "N_Canopy_Side_Left")]

def interior_cameras():
    cam("N_Innen_Top", (14.0, 15.3, 40), rot=(0, 0, 0), ortho=31.5)
    cam("N_Innen_Vogel", (30, -6, 14), (12, 15, 0), lens=24)
    cam("N_Innen_Eingang", (2.8, 4.6, 1.7), (2.8, 20.0, 1.3), lens=20)
    cam("N_Innen_Kasse", (15, 9.5, 1.7), (27.0, 9.5, 1.2), lens=20)
    RENDERS.append(("nord_innen_top", "N_Innen_Top", hide_ceiling, (1300, 1400)))
    RENDERS.append(("nord_innen_vogel", "N_Innen_Vogel", hide_vogel, (1600, 900)))
    RENDERS.append(("nord_innen_eingang", "N_Innen_Eingang", None, (1600, 900)))
    RENDERS.append(("nord_innen_kasse", "N_Innen_Kasse", None, (1600, 900)))

# =============================================================== TEIL 3: Waren
# Alle Waren = erfundene Nachmache-Marken (Liste Teil 3, Abschnitt 1). Jede Ware einmal als Vorlage
# (N_PRODUCT_TEMPLATES, ausgeblendet), im Regal als Geometry-Nodes-Instanz ("Instance on Points").
# Etiketten je Abteilung in einem 2048er-Atlas (256 px je Etikett), Schrift ins Bild gemalt.
import zlib

PT = {}               # Vorlagen: key -> dict(obj, dims, lod, band)
CMATS = {}
SQUEEZED = {}         # gestauchte Waren: key -> Faktor
DEPTS = {}
GN = {}

def cmat(hx, rough=0.5, metal=0.0, alpha=None, emit=None, strength=0.0):
    key = (hx.upper(), rough, metal, alpha, emit)
    if key not in CMATS:
        nm = "MAT_NP_" + hx.lstrip('#').upper() + f"_R{int(rough * 100)}" + ("_Metal" if metal else "") + \
             (f"_A{int(alpha * 100)}" if alpha is not None else "") + ("_Emit" if emit else "")
        CMATS[key] = principled(nm, hx, rough, metal, alpha=alpha, emit=emit, strength=strength)
    return CMATS[key]

def grid_mat(name, hx, pitch, wire):
    nm = "NP_" + name
    if nm not in M:
        m = principled(nm, hx, 0.6); add_grid_alpha(m, pitch, wire); M[nm] = m
    return M[nm]

class Atlas:
    """Etiketten-Atlas 2048 x 2048, 8 x 8 Felder a 256 px."""
    def __init__(self, key, n=2048, cell=256):
        self.key, self.n, self.cell, self.per = key, n, cell, n // cell
        self.cells = []                       # Teil 4: (W, H, paint, base) je Feld, gemalt erst in refine_products()
        if REAL:
            self.per = 16                     # virtuelles 16 x 16-Raster (nur Buchhaltung, kein Bild)
        self.arr = None if REAL else np.ones((n, n, 4), np.float32)
        self.i = 0
        m = bpy.data.materials.new(f"MAT_NP_{key.upper()}_Atlas")
        m.use_nodes = True
        b = bsdf(m); b.inputs["Roughness"].default_value = 0.4
        self.tex = m.node_tree.nodes.new("ShaderNodeTexImage")
        m.node_tree.links.new(self.tex.outputs["Color"], b.inputs["Base Color"])
        self.mat = m
    def add(self, W, H, paint, base="#FFFFFF"):
        if self.i >= self.per * self.per:
            raise RuntimeError(f"Atlas {self.key} voll")
        if REAL:
            self.cells.append((W, H, paint, base))
            r, c = divmod(self.i, self.per); self.i += 1
            e = 0.002 / self.per
            return (c / self.per + e, r / self.per + e, (c + 1) / self.per - e, (r + 1) / self.per - e)
        cv = Canvas(W, H, base, self.cell, self.cell)
        paint(cv)
        r, c = divmod(self.i, self.per); self.i += 1
        y0, x0 = r * self.cell, c * self.cell
        self.arr[y0:y0 + self.cell, x0:x0 + self.cell] = cv.a
        p = 1.0 / self.n
        return ((x0 + 1) * p, (y0 + 1) * p, (x0 + self.cell - 1) * p, (y0 + self.cell - 1) * p)
    def finish(self):
        if REAL:
            return
        img = canvas_image(f"IMG_NP_{self.key.upper()}_Atlas", self.arr)
        self.tex.image = img
        self.arr = None

def gn_group():
    if "group" in GN:
        return GN["group"]
    ng = bpy.data.node_groups.new("GN_NP_Instances", 'GeometryNodeTree')
    ng.interface.new_socket("Geometry", in_out='INPUT', socket_type='NodeSocketGeometry')
    so = ng.interface.new_socket("Vorlage", in_out='INPUT', socket_type='NodeSocketObject')
    ng.interface.new_socket("Geometry", in_out='OUTPUT', socket_type='NodeSocketGeometry')
    n, L = ng.nodes, ng.links
    gi = n.new('NodeGroupInput'); go = n.new('NodeGroupOutput')
    oi = n.new('GeometryNodeObjectInfo'); oi.transform_space = 'ORIGINAL'
    oi.inputs['As Instance'].default_value = True
    iop = n.new('GeometryNodeInstanceOnPoints')
    nr = n.new('GeometryNodeInputNamedAttribute'); nr.data_type = 'FLOAT_VECTOR'; nr.inputs['Name'].default_value = 'rot'
    ns = n.new('GeometryNodeInputNamedAttribute'); ns.data_type = 'FLOAT_VECTOR'; ns.inputs['Name'].default_value = 'scl'
    L.new(gi.outputs[0], iop.inputs['Points'])
    L.new(gi.outputs[1], oi.inputs['Object'])
    L.new(oi.outputs['Geometry'], iop.inputs['Instance'])
    try:
        e2r = n.new('FunctionNodeEulerToRotation')
        L.new(nr.outputs['Attribute'], e2r.inputs[0]); L.new(e2r.outputs[0], iop.inputs['Rotation'])
    except Exception:
        L.new(nr.outputs['Attribute'], iop.inputs['Rotation'])
    L.new(ns.outputs['Attribute'], iop.inputs['Scale'])
    L.new(iop.outputs['Instances'], go.inputs[0])
    GN["group"] = ng; GN["obj_id"] = so.identifier
    return ng

def gn_group_for(tobj):
    """Node-Gruppe je Vorlage (Blender 5.3 erlaubt kein Setzen des Modifier-Eingangs per md[...]):
    Kopie der Grundgruppe, Vorlage fest im Object-Info-Knoten."""
    key = "tpl_" + tobj.name
    if key not in GN:
        ng = gn_group().copy()
        ng.name = "GN_" + tobj.name
        for n in ng.nodes:
            if n.bl_idname == 'GeometryNodeObjectInfo':
                for l in list(ng.links):
                    if l.to_node == n:
                        ng.links.remove(l)
                n.inputs['Object'].default_value = tobj
        GN[key] = ng
    return GN[key]

class Dept:
    def __init__(self, key, cname):
        self.key, self.cname = key, cname
        self.coll = new_coll("NP_" + cname, COLL["N_PRODUCTS"])
        self.atlas = Atlas(key)
        self.lm = self.atlas.mat
        self.pl = {}
        self.rnd = random.Random(zlib.crc32(key.encode()))
        self.n = 0
        DEPTS[key] = self
    def lab(self, W, H, paint, base="#FFFFFF"):
        return self.atlas.add(W, H, paint, base)
    def put(self, key, Mx, scale=(1.0, 1.0, 1.0), back=False):
        """back=True: verdeckte Ware (hintere Reihe/innere Palettenlage) -> nimmt die _LOD-Vorlage, falls vorhanden."""
        if key not in PT:
            return
        self.pl.setdefault(key, []).append((Mx, scale, back))
    def finish(self, force=False):
        self.atlas.finish()
        if REAL and not force:
            return              # Teil 4: Instanzen erst nach refine_products() (Fasen-Vorlagen bekommen dann LODs)
        ng = gn_group()
        groups = {}
        for key, lst in self.pl.items():
            for Mx, s, back in lst:
                k2 = key + "_LOD" if (back and not key.endswith("_LOD") and (key + "_LOD") in PT) else key
                groups.setdefault(k2, []).append((Mx, s))
        self.pl = groups
        self.n = 0
        for key, lst in self.pl.items():
            vs, rots, scs = [], [], []
            for Mx, s in lst:
                loc, rq, _ = Mx.decompose()
                vs.append(tuple(loc)); e = rq.to_euler('XYZ'); rots += [e.x, e.y, e.z]; scs += list(s)
            me = bpy.data.meshes.new(f"NP_{self.cname}_{key}_Punkte")
            me.from_pydata(vs, [], [])
            a = me.attributes.new("rot", 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set("vector", rots)
            a = me.attributes.new("scl", 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set("vector", scs)
            o = bpy.data.objects.new(f"NP_{self.cname}_{key}", me)
            self.coll.objects.link(o)
            md = o.modifiers.new("Instanzen", 'NODES')
            md.node_group = gn_group_for(PT[key]["obj"])
            self.n += len(lst)

# ---------------------------------------------------------------- Vorlagen-Bausteine
def drop_template(key):
    """Vorlage entfernen (Teil 4 ersetzt Vorlagen aus Teil 3 durch die Form nach Foto)."""
    for k in (key, key + "_LOD"):
        t = PT.pop(k, None)
        if t:
            me = t["obj"].data
            bpy.data.objects.remove(t["obj"])
            if me.users == 0:
                bpy.data.meshes.remove(me)

def mk(D, key, mb, dims, band="#B0855A", lod=None, kind=None):
    """Vorlage registrieren. dims = (b, t, h) in m. lod = (uv, koerper-hex) -> zusaetzlich Box-Vorlage key_LOD.
    kind = 'bag' / 'bottle' (Teil 4: Grenze 500 statt 300 Dreiecke, Beutel +-4 Grad um X)."""
    drop_template(key)
    me = mb.mesh("NP_T_" + key)
    o = obj("NP_T_" + key, me, COLL["N_PRODUCT_TEMPLATES"])
    PT[key] = {"obj": o, "dims": dims, "lod": False, "band": band, "tris": mesh_tris(me), "kind": kind}
    if lod:
        uv, body = lod
        lb = MB(); box_uv(lb, dims, D.lm, uv, cmat(body))
        lme = lb.mesh("NP_T_" + key + "_LOD")
        PT[key + "_LOD"] = {"obj": obj("NP_T_" + key + "_LOD", lme, COLL["N_PRODUCT_TEMPLATES"]),
                            "dims": dims, "lod": False, "band": band, "tris": mesh_tris(lme)}
        PT[key]["lod"] = True
    return key

def box_uv(mb, dims, lm, uv, body, top_uv=None, c=(0, 0, 0), side_uv=None, front=True, back_uv=False, open_top=False):
    """Box (Ursprung unten Mitte): Vorderseite (-Y) mit Etikett uv, optional Oberseite top_uv."""
    w, d, h = dims
    x0, x1, y0, y1, z0, z1 = c[0] - w / 2, c[0] + w / 2, c[1] - d / 2, c[1] + d / 2, c[2], c[2] + h
    if front and uv:
        mb.quad_uv([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], uv, lm)
    else:
        mb.poly([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], [(0, 1, 2, 3)], body)
    if back_uv and uv:
        mb.quad_uv([(x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)], uv, lm)
    else:
        mb.poly([(x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)], [(0, 1, 2, 3)], body)
    if not open_top:
        if top_uv:
            mb.quad_uv([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], top_uv, lm)
        else:
            mb.poly([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], [(0, 1, 2, 3)], body)
    mb.poly([(x0, y1, z0), (x1, y1, z0), (x1, y0, z0), (x0, y0, z0)], [(0, 1, 2, 3)], body)
    if side_uv:
        mb.quad_uv([(x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)], side_uv, lm)
        mb.quad_uv([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], side_uv, lm)
    else:
        mb.poly([(x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)], [(0, 1, 2, 3)], body)
        mb.poly([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], [(0, 1, 2, 3)], body)

def cmv(*v):
    return tuple(x / 100.0 for x in v)

# --- Etiketten-Malhelfer (relative Koordinaten 0..1)
def R(cv, x0, y0, x1, y1, c): cv.rect(x0 * cv.W, y0 * cv.H, x1 * cv.W, y1 * cv.H, c)
def C(cv, x, y, r, c): cv.circle(x * cv.W, y * cv.H, r * min(cv.W, cv.H), c)
def E(cv, x, y, rx, ry, c): cv.ellipse(x * cv.W, y * cv.H, rx * cv.W, ry * cv.H, c)
def B(cv, x, y, rx, ry, n, cols, r0, r1, seed=1):
    m = min(cv.W, cv.H); cv.blobs(x * cv.W, y * cv.H, rx * cv.W, ry * cv.H, n, cols, r0 * m, r1 * m, seed)
def S(cv, x, y, r, c): cv.star(x * cv.W, y * cv.H, r * min(cv.W, cv.H), c)
def PL(cv, pts, w, c): cv.polyline([(x * cv.W, y * cv.H) for x, y in pts], w * min(cv.W, cv.H), c)
def PG(cv, pts, c): cv.poly([(x * cv.W, y * cv.H) for x, y in pts], c)

def plate(cv, x, y, r, cols, seed=1, rim="#FFFFFF"):
    C(cv, x, y, r, rim); C(cv, x, y, r * 0.8, "#F1F1F1"); B(cv, x, y, r * 0.55 * min(cv.W, cv.H) / cv.W,
                                                            r * 0.55 * min(cv.W, cv.H) / cv.H, 30, cols, r * 0.08, r * 0.2, seed)

def pk(bg, brand=None, bcol="#FFFFFF", name=None, ncol=None, bands=(), pic=None, bpos=0.84, npos=0.16,
       bh=0.14, nh=0.10, bkind="bold", sticker=None, texts=()):
    """Standard-Etikett: Hintergrund, Baender (y0, y1, farbe), Bild pic(cv), Marke oben, Sorte unten."""
    def paint(cv):
        for y0, y1, c in bands:
            R(cv, 0, y0, 1, y1, c)
        if pic:
            pic(cv)
        if sticker:
            C(cv, 0.80, 0.62, 0.17, "#D3121C")
            bake_texts(cv, [(sticker, 0.80 * cv.W, 0.62 * cv.H, 0.28 * cv.W, 0.09 * cv.H, "#FFFFFF")])
        if brand:
            bake_texts(cv, [(brand, cv.W / 2, bpos * cv.H, cv.W * 0.9, bh * cv.H, bcol)], bkind)
        if name:
            bake_texts(cv, [(name, cv.W / 2, npos * cv.H, cv.W * 0.9, nh * cv.H, ncol or bcol)])
        for (s, x, y, w, h, c) in texts:
            bake_texts(cv, [(s, x * cv.W, y * cv.H, w * cv.W, h * cv.H, c)])
    return paint

# --- Formen (Ursprung unten Mitte, Front -Y, Masse in cm)
def P_box(D, key, w, d, h, paint, body="#FFFFFF", top=None, band=None, side=False, lying=False, extra=None):
    """Packung als Box. lying=True: Etikett oben (paint fuer die Oberseite, Front nur Koerperfarbe+Streifen)."""
    w, d, h = cmv(w, d, h)
    mb = MB()
    if lying:
        tuv = D.lab(w, d, paint)
        fuv = D.lab(w, h, top) if top else None
        box_uv(mb, (w, d, h), D.lm, fuv, cmat(body), top_uv=tuv)
    else:
        uv = D.lab(w, h, paint)
        tuv = D.lab(w, d, top) if top else None
        box_uv(mb, (w, d, h), D.lm, uv, cmat(body), top_uv=tuv, side_uv=None, back_uv=True)
    if extra:
        extra(mb, w, d, h)
    return mk(D, key, mb, (w, d, h), band or body)

def P_cyl(D, key, dia, h, paint, body="#C8CCD0", top="#C8CCD0", lab=(0.06, 0.94), metal=0.0, band=None,
          ring=False, seg=12, lid=None, lid_h=0.0, axis_x=False, rough=0.4):
    """Dose/Becher/Rundkoerper mit Etikettband. lid = Deckel-Hex (eigener Zylinder obenauf)."""
    r, h = dia / 200, h / 100
    lid_h = lid_h / 100
    hb = h - lid_h
    W = math.pi * r
    uv = D.lab(W, hb * (lab[1] - lab[0]), paint)
    mb = MB()
    bm, tm = cmat(body, rough, metal), cmat(top, rough, metal)
    if REAL:
        seg = min(seg, 10)                       # Budget (Teil 4, Abschnitt 8); Rundung kommt ueber Smooth Shading
    if REAL and metal:
        bm = tm = pmat("Can")
        ring = False                             # Budget: Etikett-Ring statt Aufreissring
    mm = Tr(0, 0, r) @ Ry(90) @ Tr(0, 0, -h / 2) if axis_x else None
    mb.lathe([(r, 0), (r, hb * lab[0]), (r, hb * lab[1]), (r, hb)], bm, seg=seg, uv=uv, uv_rows=(1, 2),
             mats=[bm, D.lm, tm], matrix=mm, ring=REAL)
    if lid:
        mb.cyl(r * 1.03, lid_h, (0, 0, hb + lid_h / 2), cmat(lid, 0.4), seg=seg, matrix=mm)
    if ring and not axis_x:
        mb.torus(0.012, 0.0025, (0, -r * 0.35, hb + 0.002), cmat("#C8CCD0", 0.3, 1.0), seg=6, rseg=3)
    dims = (h, 2 * r, 2 * r) if axis_x else (2 * r, 2 * r, h)
    return mk(D, key, mb, dims, band or body, lod=(None if axis_x else (uv, body)))

def P_lathe(D, key, prof, paint, mats, lab_rows, dia, h, band=None, seg=12, lod_body=None, extra=None):
    """Flasche/Glas aus Profil [(r_cm, z_cm)], mats je Band (Hex oder Material), lab_rows = Etikettband."""
    prof = [(r / 100, z / 100) for r, z in prof]
    i0, i1 = lab_rows
    rr = max(p[0] for p in prof[i0:i1 + 1])
    W = math.pi * rr
    Hh = prof[i1][1] - prof[i0][1]
    uv = D.lab(W, Hh, paint)
    mm = [D.lm if m == "LAB" else (m if not isinstance(m, str) else cmat(m, 0.3)) for m in mats]
    mb = MB()
    mb.lathe(prof, mm[0], seg=seg, uv=uv, uv_rows=lab_rows, mats=mm, ring=REAL)
    if extra:
        extra(mb)
    return mk(D, key, mb, cmv(dia, dia, h), band or "#B0855A", lod=(uv, lod_body or "#888888"), kind="bottle")

def P_pillow(D, key, w, d, h, paint, edge, band=None, back=True, lying=False, frost=False):
    """Kissenbeutel (Chips, Salat, Toast): Vorder-/Rueckseite gewoelbt, oben/unten Siegelnaht.
    Teil 4: feineres Raster (wie 2x Subdivision + Cast), Knitter-Versatz bis 4 mm (Displace), Siegelnaht mit
    Zick-Zack-Rand, frost=True legt eine Raureif-Huelle (MAT_P_Frost) darueber."""
    w, d, h = cmv(w, d, h)
    uv = D.lab(w, h, paint)
    mb = MB(); em = cmat(edge, 0.35)
    nx, nz = (4, 5) if REAL else (3, 4)
    rn = random.Random(zlib.crc32(key.encode()))
    jit = {(i, j, s): (rn.uniform(-0.004, 0.004) if (0 < i < nx and 0 < j < nz) else 0.0)
           for i in range(nx + 1) for j in range(nz + 1) for s in (-1, 1)} if REAL else {}
    def pt(i, j, s):
        u, v = i / nx, j / nz
        bul = math.sin(math.pi * u) * math.sin(math.pi * v) ** 0.7
        y = s * (d * 0.15 + d * 0.35 * bul + jit.get((i, j, s), 0.0))
        return (-w / 2 + w * u, y, h * 0.04 + h * 0.92 * v)
    for s, m in ((-1, D.lm), (1, D.lm if back else em)):
        for i in range(nx):
            for j in range(nz):
                ps = [pt(i, j, s), pt(i + 1, j, s), pt(i + 1, j + 1, s), pt(i, j + 1, s)]
                if s > 0:
                    ps = ps[::-1]
                u0, u1 = uv[0] + (uv[2] - uv[0]) * i / nx, uv[0] + (uv[2] - uv[0]) * (i + 1) / nx
                v0, v1 = uv[1] + (uv[3] - uv[1]) * j / nz, uv[1] + (uv[3] - uv[1]) * (j + 1) / nz
                uvs = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
                if s > 0:
                    uvs = uvs[::-1]
                mb.poly_uv(ps, uvs, m)
    # Raender: Siegelnaehte oben/unten, Seiten
    for j, z in ((0, 0.0), (nz, h)):
        zz = h * 0.04 + h * 0.92 * j / nz
        top = [pt(i, j, -1) for i in range(nx + 1)]
        bot = [pt(i, j, 1) for i in range(nx + 1)]
        for i in range(nx):
            mb.poly([top[i], top[i + 1], bot[i + 1], bot[i]], [(0, 1, 2, 3)], em)
        if REAL:      # flache Siegelnaht mit Zick-Zack-Rand (12 Zacken)
            zs = h * 0.04 if j == 0 else h * 0.96
            ze = 0.0 if j == 0 else h
            pts = [(-w / 2, 0, zs)]
            for k in range(25):
                zz2 = ze if k % 2 == 0 else (ze + (0.004 if j == 0 else -0.004))
                pts.append((-w / 2 + w * k / 24, 0, zz2))
            pts.append((w / 2, 0, zs))
            mb.poly(pts, [tuple(range(len(pts)))], em)
        else:
            mb.box((w, 0.004, h * 0.04), (0, 0, z + (h * 0.02 if j == 0 else -h * 0.02)), em)
    for i in (0, nx):
        col_f = [pt(i, j, -1) for j in range(nz + 1)]
        col_b = [pt(i, j, 1) for j in range(nz + 1)]
        for j in range(nz):
            mb.poly([col_f[j], col_b[j], col_b[j + 1], col_f[j + 1]], [(0, 1, 2, 3)], em)
    if frost:
        fm = pmat("Frost")
        for s in (-1, 1):
            for i in range(nx):
                ps = [pt(i, 0, s), pt(i + 1, 0, s), pt(i + 1, nz, s), pt(i, nz, s)]
                ps = [(x, y + s * 0.001, z) for x, y, z in ps]
                mb.poly(ps if s < 0 else ps[::-1], [(0, 1, 2, 3)], fm)
    if lying:
        me_tmp = mb.mesh("TMP_P"); mb = MB(); mb.add_mesh(me_tmp, Tr(0, 0, d / 2) @ Rx(-90) @ Tr(0, 0, -h / 2))
        bpy.data.meshes.remove(me_tmp)
        return mk(D, key, mb, (w, h, d), band or edge, lod=None, kind="bag")
    return mk(D, key, mb, (w, d, h), band or edge, lod=(uv, edge), kind="bag")

def P_tray(D, key, w, d, h, top_paint, tray_hex="#F2F2F2", front_paint=None, band=None, extra=None):
    """Schale mit Folie (Fleisch, Fisch, Wurst): Oberseite = Bild des Inhalts + Etikett."""
    return P_box(D, key, w, d, h, top_paint, body=tray_hex, top=front_paint, band=band, lying=True, extra=extra)

def tray_tpl(D, w, d, h, band, style=None, prnt=None):
    """Offener Umkarton: Kartonboden, volle Seiten/Rueckwand, Vorderwand bis auf 4 cm abgerissen (6 Zacken),
    Markenfarbe als 5-cm-Band auf den Seiten.
    Teil 4: Wellpappe (MAT_P_Cardboard), Vorderwand schraeg abgerissen (links 6, rechts 3 cm);
    prnt = (Text, Farbe) -> Display-Karton NP_Tray_Print mit 10 cm hoher bedruckter Front;
    style 'wire' = Drahtkorb-Einsatz, 'wood' = Holzsteige."""
    w, d, h = round(w, 2), round(d, 2), round(h, 2)
    if REAL:
        return tray_tpl_real(w, d, h, band, style, prnt)
    key = f"Tray_{int(w * 100)}x{int(d * 100)}x{int(h * 100)}_{band.lstrip('#')}"
    if key in PT:
        return key
    cb = M.get("N_Cardboard") or cmat("#B0855A", 0.85)
    bm = cmat(band, 0.6)
    t = 0.003
    mb = MB()
    mb.box((w, d, t), (0, 0, t / 2), cb)
    for x in (-w / 2 + t / 2, w / 2 - t / 2):
        mb.box((t, d, h), (x, 0, h / 2), cb)
        mb.box((t * 1.2, d, min(0.05, h * 0.5)), (x, 0, h * 0.55), bm)
    mb.box((w, t, h), (0, d / 2 - t / 2, h / 2), cb)
    # gezackte Vorderwand: 6 Zacken zwischen 3 und 5 cm
    pts = [(-w / 2, -d / 2, 0)]
    for k in range(13):
        pts.append((-w / 2 + w * k / 12, -d / 2, 0.05 if k % 2 else 0.03))
    pts.append((w / 2, -d / 2, 0))
    mb.poly(pts, [tuple(range(len(pts)))], cb)
    o = obj("NP_T_" + key, mb.mesh("NP_T_" + key), COLL["N_PRODUCT_TEMPLATES"])
    PT[key] = {"obj": o, "dims": (w, d, h), "lod": False, "band": band, "tris": 0}
    return key

# ---------------------------------------------------------------- Fuellen
def fill_level(D, F, z, depth, clear, sorts, x0=-0.61, x1=0.61, tray=True, stack=1, y0=0.02, fill=0.85,
               tilt=0.0, gapx=0.01, clear_front=None, maxrows=None, tray_h=None, eye=False, aktion=False,
               tags=True, top_half=False):
    """Regalfach fuellen. F = Warenrahmen (lokal +y in das Fach), z = Bodenoberkante, depth = nutzbare Tiefe,
    clear = lichte Hoehe. sorts = Vorlagen-Keys (gleiche Abschnitte) oder (key, anteil).
    Pro Sorte ein Tray (offener Umkarton), Ware dicht, vorn 15 % Luecken, Drehung +-3 Grad."""
    sorts = [(s, 1.0) if isinstance(s, str) else s for s in sorts]
    sorts = [(k, a) for k, a in sorts if k in PT]
    if not sorts:
        return
    tot = sum(a for _, a in sorts)
    avail = (x1 - x0) - 0.03 * (len(sorts) - 1)
    Fz = F @ Tr(0, 0, z) @ Rx(tilt)
    xs = x0
    rnd = D.rnd
    if REAL and (aktion or any(k in AKTION_KEYS for k, _ in sorts)):
        sk = sign_tpl(" / ".join(tag_name(k) for k, _ in sorts[:2]).upper() + "  " + price_of(sorts[0][0]), x1 - x0)
        D.put(sk, Fz @ Tr((x0 + x1) / 2, y0 - 0.02, clear - 0.015))
    for key, a in sorts:
        sw = avail * a / tot
        t = PT[key]; w, d, h = t["dims"]
        if REAL and eye and 1.10 <= z <= 1.56:
            EYE_TPL.add(key)
        if REAL and tags:
            yellow = aktion or key in AKTION_KEYS or key in REDUCED_KEYS
            D.put(tag_tpl(key, yellow), Fz @ Tr(xs + sw / 2, y0 - 0.026, -0.02))
            STATS["tags"] += 1
        base, ix0, iw, ys, dd = 0.0, xs, sw, y0, depth - y0
        prnt = PRINT_TRAY.get(key) if REAL else None
        style = TRAY_STYLE.get(key) if REAL else None
        if tray or prnt or style:
            th = tray_h or min(0.12, max(0.03, round(h * 0.4, 2)))
            tk = tray_tpl(D, sw, depth - y0, th, t["band"], style, prnt)
            D.put(tk, Fz @ Tr(xs + sw / 2, y0 + (depth - y0) / 2, 0))
            base, ix0, iw, ys, dd = 0.004, xs + 0.006, sw - 0.012, y0 + 0.006, depth - y0 - 0.012
            if prnt:
                ys += 0.004
        nx = max(1, int((iw + gapx) // (w + gapx)))
        ny = max(1, int((dd + 0.01) // (d + 0.01)))
        if maxrows:
            ny = min(ny, maxrows)
        used = nx * w + (nx - 1) * gapx
        for iy in range(ny):
            yc = ys + d / 2 + iy * (d + 0.01)
            cl = clear_front[1] if (clear_front and yc < clear_front[0]) else clear
            room = cl - base
            nz, sc = stack, 1.0
            if h * nz > room:
                nz = max(1, int(room // h))
                if h > room:
                    sc = max(0.55, room / h)
                    SQUEEZED[key] = min(SQUEEZED.get(key, 1.0), round(sc, 2))
            for ix in range(nx):
                if iy == 0 and rnd.random() > fill:
                    continue
                xc = ix0 + (iw - used) / 2 + w / 2 + ix * (w + gapx)
                dy = rnd.uniform(-0.01, 0.01) if REAL and iy == 0 else 0.0
                if REAL and iy == 0 and nz == 1 and rnd.random() < 0.05 and h > 0.03:
                    # 5 %: umgekippt (liegt auf dem Ruecken, Etikett nach oben) oder verkehrt herum
                    if rnd.random() < 0.5 and h <= dd:
                        Mx = Fz @ Tr(xc, yc - d / 2, base + d / 2) @ Rz(rnd.uniform(-8, 8)) @ Rx(-90)
                    else:
                        Mx = Fz @ Tr(xc, yc + dy, base + h) @ Rz(rnd.uniform(-5, 5)) @ Ry(180)
                    D.put(key, Mx); STATS["topple"] += 1
                    continue
                for iz in range(nz):
                    if REAL and top_half and nz > 1 and iz == nz - 1 and rnd.random() < 0.5:
                        continue
                    k2 = key + "_LOD" if (iy > 0 and t["lod"] and not REAL) else key
                    R_ = Rz(rnd.uniform(-3, 3))
                    if REAL and t.get("kind") == "bag" and iy == 0:
                        R_ = R_ @ Rx(rnd.uniform(-4, 4))
                    Mx = Fz @ Tr(xc, yc + dy, base + iz * h * sc) @ R_
                    D.put(k2, Mx, (1.0, 1.0, sc), back=iy > 0)
        xs += sw + 0.03

def gondola_fill(D, F, plan, levels=GZ, depth=0.47, top_clear=0.36, **kw):
    """plan: je Boden (unten -> oben) eine Sortenliste oder dict(sorts=..., stack=..., tray=...)."""
    for i, z in enumerate(levels):
        if i >= len(plan) or plan[i] is None:
            continue
        p = plan[i]
        if not isinstance(p, dict):
            p = {"sorts": p}
        clear = (levels[i + 1] - 0.02 - z) if i + 1 < len(levels) else top_clear
        args = dict(kw); args.update({k: v for k, v in p.items() if k != "sorts"})
        args.setdefault("eye", True)
        fill_level(D, F, z, depth, clear, p["sorts"], **args)

def heap(D, Fc, keys, n, w, d, layers=2, z0=0.0, jitter=0.01, tilt=8):
    """Lose Ware locker gehaeuft in einem Bereich w x d (Rahmen Fc: Ursprung Mitte, z = Boden)."""
    rnd = D.rnd
    for k in range(n):
        key = keys[k % len(keys)]
        if key not in PT:
            continue
        kw, kd, kh = PT[key]["dims"]
        L = k * layers // max(1, n)
        x = rnd.uniform(-w / 2 + kw / 2, w / 2 - kw / 2) if w > kw else 0
        y = rnd.uniform(-d / 2 + kd / 2, d / 2 - kd / 2) if d > kd else 0
        Mx = Fc @ Tr(x, y, z0 + L * kh * 0.7) @ Rz(rnd.uniform(0, 360)) @ Rx(rnd.uniform(-tilt, tilt))
        D.put(key, Mx)

def crate_fill(D, Mc, key, layers=1, gap=0.005):
    """Ware in einer O&G-Kiste (60 x 40), Rahmen Mc = Kistenboden (gekippt)."""
    if key not in PT:
        return
    w, d, h = PT[key]["dims"]
    nx = max(1, int((0.57 + gap) // (w + gap))); ny = max(1, int((0.37 + gap) // (d + gap)))
    rnd = D.rnd
    for L in range(layers):
        for ix in range(nx):
            for iy in range(ny):
                if L > 0 and rnd.random() < 0.35:
                    continue
                x = -(nx * w + (nx - 1) * gap) / 2 + w / 2 + ix * (w + gap) + (L * w / 3)
                y = -(ny * d + (ny - 1) * gap) / 2 + d / 2 + iy * (d + gap)
                if abs(x) > 0.3 - w / 2 + 0.01:
                    continue
                D.put(key, Mc @ Tr(x, y, 0.012 + L * h * 0.85) @ Rz(rnd.uniform(-8, 8)))

def pallet_fill(D, Mp, key, aisle, height=1.1, foil=True):
    """Palettenladung: Ware in Lagen bis ca. 1.0-1.2 m, Etiketten zum Gang (aisle = -1: -X, +1: +X), Folie."""
    if key not in PT:
        return
    w, d, h = PT[key]["dims"]
    R_ = Rz(-90) if aisle < 0 else Rz(90)
    # im gedrehten Rahmen: Breite entlang Paletten-y (0.8), Tiefe entlang Paletten-x (1.2)
    nx = max(1, int(0.82 // (w + 0.002))); ny = max(1, int(1.22 // (d + 0.004)))     # bis 1 cm Ueberstand
    nz = max(1, int(round(height / h)))
    nz = max(1, min(nz, int(1.25 // h)))
    F = Mp @ R_
    for iz in range(nz):
        for iy in range(ny):
            for ix in range(nx):
                full = (iy == 0) or (iz == nz - 1 and iy < 2)
                k2 = key if (full or not PT[key]["lod"] or REAL) else key + "_LOD"
                x = -(nx * w) / 2 + w / 2 + ix * w
                y = -0.6 + d / 2 + iy * (d + 0.004)
                D.put(k2, F @ Tr(x, y, iz * h) @ Rz(D.rnd.uniform(-1, 1)), back=not full)
    if foil:
        fh = round(nz * h + 0.02, 2)
        fk = f"Foil_{int(fh * 100)}"
        if fk not in PT:
            mb = MB(); fm = M.get("NP_Foil") or principled("NP_Foil", "#EEF4F8", 0.08, alpha=0.18)
            M["NP_Foil"] = fm
            v = [(-0.605, -0.405, 0.02), (0.605, -0.405, 0.02), (0.605, 0.405, 0.02), (-0.605, 0.405, 0.02),
                 (-0.605, -0.405, fh), (0.605, -0.405, fh), (0.605, 0.405, fh), (-0.605, 0.405, fh)]
            mb.poly(v, [(0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], fm)
            o = obj("NP_T_" + fk, mb.mesh("NP_T_" + fk), COLL["N_PRODUCT_TEMPLATES"])
            PT[fk] = {"obj": o, "dims": (1.2, 0.8, fh), "lod": False, "band": "#FFFFFF", "tris": 8}
        D.put(fk, Mp)

# ---------------------------------------------------------------- Kleinteile (O&G, Backwaren)
def spheres(mb, pts, r, mats, seg=6, rings=4, scale=(1, 1, 1)):
    for i, p in enumerate(pts):
        mb.sphere(r, p, mats[i % len(mats)], seg=seg, rings=rings, scale=scale)

# =============================================================== 3. Obst & Gemuese
def build_produce(D):
    lm = D.lm
    # Bananen-Staude: 5 gebogene Finger
    mb = MB(); yel, brn = cmat("#F2D13A", 0.5), cmat("#6B4A1E", 0.7)
    for k in range(5):
        oy = (k - 2) * 0.03; oz = 0.018 + abs(k - 2) * 0.004
        pts = []
        for t in (0.0, 0.33, 0.66, 1.0):
            x = -0.095 + 0.19 * t
            pts.append((x, oy * (0.6 + 0.4 * t), oz + 0.045 * (2 * t - 1) ** 2 - 0.0 * t))
        for a, b in zip(pts, pts[1:]):
            mb.rod(a, b, 0.0175, yel, seg=4 if REAL else 5)
    mb.rod((-0.11, 0, 0.05), (-0.09, 0, 0.03), 0.012, brn, seg=5)
    mb.box((0.02, 0.013, 0.003), (0.0, 0.0, 0.037), cmat("#1F5AA6"))
    mk(D, "og_bananen", mb, (0.21, 0.15, 0.08), "#F2D13A")
    # Aepfel / Birnen / Bio-Aepfel in Kartonschale
    def schale(key, cols, title, bio=False, scale=(1, 1, 1)):
        uv = D.lab(0.20, 0.04, pk("#FFFFFF", None, name=title, ncol="#2E5E1E" if bio else "#B8202A", npos=0.5, nh=0.6,
                                  bands=((0.0, 0.25, "#7DBA3C"),) if bio else ()))
        mb = MB(); tr = cmat("#9A7A55", 0.8)
        box_uv(mb, (0.20, 0.15, 0.04), lm, uv, tr, open_top=True)
        pts = [(x, y, 0.045) for x in (-0.065, 0.0, 0.065) for y in (-0.036, 0.036)]
        spheres(mb, pts, 0.036, [cmat(c, 0.45) for c in cols], seg=5 if REAL else 6, rings=4, scale=scale)
        return mk(D, key, mb, (0.20, 0.15, 0.08), "#7DBA3C" if bio else "#B8202A")
    schale("og_aepfel", ("#B8202A", "#D4501E", "#C83A22"), "ÄPFEL 1 kg")
    schale("og_birnen", ("#B5B83A", "#C9C24A", "#A8AE3C"), "BIRNEN 1 kg", scale=(1, 1, 1.25))
    schale("og_bio_aepfel", ("#9DB83A", "#C83A22"), "GRÜNGUT Bio Äpfel", bio=True)
    # Netze (Clementinen, Zwiebeln, Knoblauch)
    def netz(key, w, d, h, n_r, col, net_hex, title, band_col):
        uv = D.lab(w / 100, 0.04, pk("#FFFFFF", None, name=title, ncol=band_col, npos=0.5, nh=0.55,
                                     bands=((0.0, 0.3, band_col),)))
        mb = MB(); w_, d_, h_ = cmv(w, d, h)
        r = n_r / 200
        pts = []
        nxp, nyp = max(1, int(w_ // (2 * r))), max(1, int(d_ // (2 * r)))
        z = r
        while z + r <= h_ - 0.025 and len(pts) < 9:
            for i in range(nxp):
                for j in range(nyp):
                    if len(pts) < 9:
                        pts.append((-w_ / 2 + r + i * 2 * r * 0.98, -d_ / 2 + r + j * 2 * r, z))
            z += 2 * r * 0.95
        spheres(mb, pts, r, [cmat(col, 0.45)], seg=4 if REAL else 5, rings=3)
        net = grid_mat("Net_" + net_hex.lstrip('#'), net_hex, 0.012, 0.0025)
        v = [(-w_ / 2, -d_ / 2, 0), (w_ / 2, -d_ / 2, 0), (w_ / 2, d_ / 2, 0), (-w_ / 2, d_ / 2, 0),
             (-w_ / 2, -d_ / 2, h_ - 0.03), (w_ / 2, -d_ / 2, h_ - 0.03), (w_ / 2, d_ / 2, h_ - 0.03), (-w_ / 2, d_ / 2, h_ - 0.03)]
        mb.poly(v, [(0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], net)
        box_uv(mb, (w_, d_, 0.03), lm, uv, cmat("#FFFFFF"), c=(0, 0, h_ - 0.03))
        return mk(D, key, mb, (w_, d_, h_), band_col, lod=(None, col))
    netz("og_clementinen", 18, 12, 22, 6, "#F28C1E", "#C8102E", "Clementinen 1 kg", "#3F9A3A")
    netz("og_zwiebeln", 16, 12, 22, 6, "#C58A3A", "#F2C200", "Zwiebeln 1 kg", "#C58A3A")
    netz("og_knoblauch", 8, 6, 12, 4, "#EDE8DA", "#E8E8E8", "Knoblauch", "#7A5AA0")
    # Kartoffelsack 2.5 kg (liegend, Druck oben) fuer die Gondel
    def kart(cv):
        R(cv, 0.2, 0.25, 0.8, 0.6, "#5A4128"); B(cv, 0.5, 0.42, 0.25, 0.13, 25, ["#C9A46A", "#B48A5A", "#D8B478"], 0.03, 0.06, 3)
        for k in range(8):
            R(cv, 0.2 + 0.075 * k, 0.25, 0.205 + 0.075 * k, 0.6, "#B48A5A")
        bake_texts(cv, [("Kartoffeln", cv.W / 2, cv.H * 0.80, cv.W * 0.8, cv.H * 0.12, "#2F7D32"),
                        ("festkochend 2,5 kg", cv.W / 2, cv.H * 0.12, cv.W * 0.8, cv.H * 0.07, "#2F7D32")])
    P_box(D, "og_kartoffeln", 28, 40, 12, kart, body="#B48A5A", lying=True)
    # Gurke (liegend), Paprika-Beutel, Tomaten-Schale, Salat-Mix, Champignons, Bio-Moehren
    mb = MB(); g = cmat("#2E6B2E", 0.25)
    mb.lathe([(0.008, 0), (0.02, 0.02), (0.025, 0.06), (0.025, 0.26), (0.02, 0.30), (0.006, 0.32)], g, seg=8,
             matrix=Tr(0.16, 0, 0.025) @ Ry(-90))
    mk(D, "og_gurke", mb, (0.32, 0.05, 0.05), "#2E6B2E")
    uv = D.lab(0.20, 0.03, pk("#FFFFFF", None, name="Paprika-Mix 500 g", ncol="#C8102E", npos=0.5, nh=0.6))
    mb = MB()
    spheres(mb, [(-0.055, 0, 0.042), (0.0, 0.005, 0.045), (0.055, 0, 0.042)], 0.04,
            [cmat("#C8201E", 0.3), cmat("#F2C200", 0.3), cmat("#3F8A2A", 0.3)], seg=8, rings=5, scale=(1, 1, 1.05))
    film = cmat("#F4F8FA", 0.1, alpha=0.2)
    box_uv(mb, (0.20, 0.10, 0.15), lm, None, film, front=False, open_top=False)
    box_uv(mb, (0.20, 0.102, 0.03), lm, uv, cmat("#FFFFFF"), c=(0, 0, 0.15))
    mk(D, "og_paprika", mb, (0.20, 0.10, 0.18), "#C8201E")
    uv = D.lab(0.20, 0.04, pk("#FFFFFF", None, name="Rispentomaten", ncol="#D2281E", npos=0.5, nh=0.6))
    mb = MB(); box_uv(mb, (0.20, 0.13, 0.04), lm, uv, cmat("#9A7A55", 0.8), open_top=True)
    spheres(mb, [(x, y, 0.04) for x in (-0.06, 0.0, 0.06) for y in (-0.03, 0.03)], 0.03, [cmat("#D2281E", 0.3)])
    mb.rod((-0.07, 0, 0.072), (0.07, 0, 0.072), 0.003, cmat("#3F7A2A"), seg=4)
    mk(D, "og_tomaten", mb, (0.20, 0.13, 0.08), "#D2281E")
    def salat(cv):
        cv.a[:] = _rgba("#DDEFD8"); B(cv, 0.5, 0.42, 0.42, 0.33, 60, ["#3F8A2A", "#6DB33F", "#9C2A4A", "#A6D16E"], 0.05, 0.1, 5)
        R(cv, 0, 0.82, 1, 1, "#3F9A3A")
        bake_texts(cv, [("SALAT-MIX", cv.W / 2, cv.H * 0.91, cv.W * 0.85, cv.H * 0.1, "#FFFFFF"),
                        ("200 g", cv.W * 0.8, cv.H * 0.08, cv.W * 0.3, cv.H * 0.06, "#2E5E1E")])
    P_pillow(D, "og_salat", 18, 6, 26, salat, "#E8F2E4", band="#3F9A3A")
    uv = D.lab(0.18, 0.04, pk("#FFFFFF", None, name="Champignons 400 g", ncol="#6B4A1E", npos=0.5, nh=0.6))
    mb = MB(); box_uv(mb, (0.18, 0.12, 0.04), lm, uv, cmat("#2B2B2B", 0.6), open_top=True)
    pts = [(-0.06 + 0.03 * (k % 5), -0.025 + 0.05 * (k // 5), 0.035) for k in range(10)]
    spheres(mb, pts, 0.02, [cmat("#EDE5D6", 0.6)], seg=4 if REAL else 5, rings=3, scale=(1, 1, 0.8))
    mk(D, "og_champignons", mb, (0.18, 0.12, 0.07), "#6B4A1E")
    def moehren(cv):
        cv.a[:] = _rgba("#F4F1E8")
        for k in range(10):
            x = 0.12 + 0.085 * k
            PG(cv, [(x - 0.035, 0.72), (x + 0.035, 0.72), (x, 0.12)], "#EB7A1E")
            R(cv, x - 0.01, 0.72, x + 0.01, 0.8, "#4F8A2A")
        R(cv, 0, 0.80, 1, 1, "#FFFFFF"); R(cv, 0, 0.80, 1, 0.86, "#7DBA3C")
        bake_texts(cv, [("GRÜNGUT Bio", cv.W / 2, cv.H * 0.93, cv.W * 0.85, cv.H * 0.08, "#2E5E1E"),
                        ("Möhren 1 kg", cv.W / 2, cv.H * 0.06, cv.W * 0.7, cv.H * 0.06, "#2E5E1E")])
    P_pillow(D, "og_bio_moehren", 18, 6, 30, moehren, "#F4F1E8", band="#7DBA3C")
    # lose: Zitronen, Avocados, Ananas
    mb = MB(); mb.sphere(0.03, (0, 0, 0.03), cmat("#F2E030", 0.4), seg=5 if REAL else 6, rings=4, scale=(1.1, 1, 1))
    mk(D, "og_zitrone", mb, (0.066, 0.06, 0.06), "#F2E030")
    mb = MB(); mb.sphere(0.035, (0, 0, 0.035), cmat("#2E3A1E", 0.5), seg=6, rings=4, scale=(1.43, 1, 1))
    mk(D, "og_avocado", mb, (0.10, 0.07, 0.07), "#2E3A1E")
    mb = MB(); mb.lathe([(0.03, 0), (0.06, 0.03), (0.06, 0.18), (0.035, 0.22)], cmat("#B8862E", 0.8), seg=8,
                        matrix=Tr(-0.13, 0, 0.06) @ Ry(90))
    for k in range(5):
        a = k * 72
        mb.cyl(0.02, 0.12, (0, 0, 0), cmat("#3F6A2A", 0.6), seg=3, r2=0.002,
               matrix=Tr(0.11, 0, 0.06) @ Ry(90) @ Rx(math.cos(math.radians(a)) * 20) @ Ry(math.sin(math.radians(a)) * 20) @ Tr(0, 0, 0.06))
    mk(D, "og_ananas", mb, (0.36, 0.12, 0.12), "#B8862E")

    T = SLOTS["TIERS"]
    for steps in T["B1W"]:
        for k_, key in enumerate(("og_aepfel", "og_clementinen", "og_birnen")):
            for Mc in steps[k_]:
                crate_fill(D, Mc, key)
    plans = [("og_bananen",) * 3, ("og_bananen",) * 3, ("og_tomaten",) * 3, ("og_gurke", "og_paprika", "og_paprika")]
    for steps, plan in zip(T["B1O"], plans):
        for k_, key in enumerate(plan):
            for Mc in steps[k_]:
                crate_fill(D, Mc, key, layers=2 if key == "og_gurke" else 1)
    for steps, plan in zip(T["UF"], (("og_salat",) * 3, ("og_champignons",) * 3,
                                     ("og_bio_moehren", "og_bio_aepfel", "og_bio_moehren"))):
        for k_, key in enumerate(plan):
            for Mc in steps[k_]:
                crate_fill(D, Mc, key)
    for k_, key in enumerate(("og_zitrone", "og_avocado", "og_ananas")):
        for Mc in T["UR"][0][k_]:
            crate_fill(D, Mc, key, layers=2 if key == "og_zitrone" else 1)
    # C1-O Module 1-2: Kartoffeln unten (2er-Stapel), Zwiebeln/Knoblauch oben
    for F in SLOTS["C1O"][0:2]:
        gondola_fill(D, F, [{"sorts": ["og_kartoffeln"], "stack": 2, "tray": False},
                            {"sorts": ["og_kartoffeln"], "stack": 2, "tray": False},
                            {"sorts": ["og_zwiebeln"], "tray": False}, {"sorts": ["og_zwiebeln", "og_knoblauch"], "tray": False},
                            {"sorts": ["og_knoblauch"], "tray": False}])
    # O&G-Aktion (Schraegboeden, rote Preisleisten)
    for F, plan in zip(SLOTS["OG_PROMO"], (("og_clementinen", "og_paprika"), ("og_avocado", "og_zitrone"),
                                           ("og_ananas", "og_clementinen"))):
        for i, z in enumerate((0.14, 0.52, 0.90, 1.28)):
            fill_level(D, F, z, 0.45, 0.34, [plan[i % 2]], x0=-0.52, x1=0.52, tray=True, tilt=10)

# =============================================================== 4. Frisch & Fertig
def build_fresh_to_go(D):
    lm = D.lm
    # Sandwich-Dreieck 13 x 7 x 13 (rechtwinklig): Dreiecksprisma, Front mit Etikett
    def sandwich(cv):
        cv.a[:] = _rgba("#F4F4F2")
        PG(cv, [(0.06, 0.04), (0.94, 0.04), (0.06, 0.92)], "#E9D3A3")
        PG(cv, [(0.06, 0.40), (0.62, 0.40), (0.06, 0.70)], "#6DB33F")
        PG(cv, [(0.06, 0.30), (0.75, 0.30), (0.75, 0.36), (0.06, 0.36)], "#C8202E")
        R(cv, 0.0, 0.0, 1.0, 0.18, "#F07D00"); C(cv, 0.12, 0.09, 0.06, "#FFFFFF")
        bake_texts(cv, [("SNACK O'CLOCK", cv.W * 0.58, cv.H * 0.09, cv.W * 0.7, cv.H * 0.09, "#FFFFFF")])
    uv = D.lab(0.13, 0.13, sandwich)
    mb = MB(); w, d, h = 0.13, 0.07, 0.13
    u0, v0, u1, v1 = uv
    film = cmat("#F4F4F2", 0.15)
    mb.poly_uv([(-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (-w / 2, -d / 2, h)], [(u0, v0), (u1, v0), (u0, v1)], lm)
    mb.poly([(-w / 2, d / 2, 0), (-w / 2, d / 2, h), (w / 2, d / 2, 0)], [(0, 1, 2)], film)
    mb.poly([(-w / 2, -d / 2, 0), (-w / 2, d / 2, 0), (w / 2, d / 2, 0), (w / 2, -d / 2, 0)], [(0, 1, 2, 3)], film)
    mb.poly([(-w / 2, -d / 2, 0), (-w / 2, -d / 2, h), (-w / 2, d / 2, h), (-w / 2, d / 2, 0)], [(0, 1, 2, 3)], film)
    mb.poly([(w / 2, -d / 2, 0), (w / 2, d / 2, 0), (-w / 2, d / 2, h), (-w / 2, -d / 2, h)], [(0, 1, 2, 3)], film)
    mk(D, "ff_sandwich", mb, (w, d, h), "#F07D00")
    uv = D.lab(0.15, 0.06, pk("#F4F4F2", "SNACK O'CLOCK", "#FFFFFF", "Wrap Chicken", "#F07D00",
                              bands=((0.55, 1.0, "#F07D00"),), bpos=0.78, bh=0.25, npos=0.25, nh=0.22))
    mb = MB(); box_uv(mb, (0.15, 0.06, 0.06), lm, uv, cmat("#F4F4F2", 0.15))
    mk(D, "ff_wrap", mb, (0.15, 0.06, 0.06), "#F07D00")
    def becher(key, dia, h, paint, dome=False, body="#FFFFFF", lid="#FFFFFF", band="#F07D00", lab=(0.15, 0.85)):
        r, hh = dia / 200, h / 100
        uv = D.lab(math.pi * r, hh * (lab[1] - lab[0]), paint)
        mb = MB(); bm = cmat(body, 0.35)
        mb.lathe([(r * 0.82, 0), (r * (0.82 + 0.18 * lab[0]), hh * lab[0]), (r * (0.82 + 0.18 * lab[1]), hh * lab[1]),
                  (r, hh)], bm, seg=12, uv=uv, uv_rows=(1, 2), mats=[bm, lm, bm])
        if dome:
            mb.sphere(r * 1.02, (0, 0, hh), cmat("#F4F8FA", 0.1, alpha=0.35), seg=12, rings=4, scale=(1, 1, 0.45))
        else:
            mb.cyl(r + 0.003, 0.002, (0, 0, hh + 0.001), cmat(lid, 0.4), seg=12)
        return mk(D, key, mb, (2 * r, 2 * r, hh + (r * 0.45 if dome else 0.002)), band, lod=(uv, body))
    def salatbecher(cv):
        cv.a[:] = _rgba("#F0F4EC"); B(cv, 0.5, 0.5, 0.45, 0.4, 50, ["#3F8A2A", "#C8202E", "#F2C200", "#6DB33F"], 0.04, 0.09, 7)
        R(cv, 0, 0.0, 1, 0.22, "#F07D00")
        bake_texts(cv, [("SNACK O'CLOCK", cv.W / 2, cv.H * 0.11, cv.W * 0.8, cv.H * 0.14, "#FFFFFF")])
    becher("ff_salatbecher", 14, 9, salatbecher, dome=True)
    def eimer(name, food, seed):
        def p(cv):
            cv.a[:] = _rgba("#8E1B2B"); R(cv, 0, 0.82, 1, 0.9, "#C9A24A")
            plate(cv, 0.5, 0.42, 0.3, food, seed)
            bake_texts(cv, [("WONNEBERG", cv.W / 2, cv.H * 0.92, cv.W * 0.7, cv.H * 0.1, "#C9A24A"),
                            (name, cv.W / 2, cv.H * 0.1, cv.W * 0.8, cv.H * 0.12, "#FFFFFF")])
        return p
    becher("ff_kartoffelsalat", 15, 10, eimer("Kartoffelsalat 1 kg", ["#EBD58A", "#F2E3A4", "#6DB33F"], 3), body="#FFFFFF", band="#8E1B2B")
    becher("ff_nudelsalat", 15, 10, eimer("Nudelsalat", ["#F2C94C", "#C8202E", "#6DB33F"], 4), band="#8E1B2B")
    becher("ff_fleischsalat", 15, 10, eimer("Fleischsalat", ["#E8A0A0", "#F2E3C4"], 5), band="#8E1B2B")
    def dip(cv):
        cv.a[:] = _rgba("#FFFFFF"); B(cv, 0.5, 0.5, 0.5, 0.45, 60, ["#3F9A3A", "#6DB33F"], 0.02, 0.04, 9)
        R(cv, 0.0, 0.62, 1, 0.95, "#8E1B2B")
        bake_texts(cv, [("Kräuterquark", cv.W / 2, cv.H * 0.78, cv.W * 0.85, cv.H * 0.2, "#FFFFFF")])
    becher("ff_dip", 9, 6, dip, band="#8E1B2B", lid="#3F9A3A")
    def falafel(cv):
        cv.a[:] = _rgba("#F2F2EE"); B(cv, 0.5, 0.45, 0.35, 0.3, 14, ["#8A5A2B", "#A0703A"], 0.08, 0.11, 2)
        R(cv, 0, 0.78, 1, 1, "#3F9A3A")
        bake_texts(cv, [("MEIN GRÜNER TAG", cv.W / 2, cv.H * 0.89, cv.W * 0.9, cv.H * 0.1, "#FFFFFF"),
                        ("Falafel", cv.W * 0.8, cv.H * 0.1, cv.W * 0.3, cv.H * 0.1, "#3F9A3A")])
    P_tray(D, "ff_falafel", 18, 12, 4, falafel, band="#3F9A3A")
    for nm, col in (("gruen", "#4F9A2A"), ("rot", "#B0203A"), ("gelb", "#F2B01E")):
        def sm(cv, col=col):
            cv.a[:] = _rgba(col); R(cv, 0, 0.25, 1, 0.75, "#FFFFFF")
            bake_texts(cv, [("SNACK O'CLOCK", cv.W / 2, cv.H * 0.5, cv.W * 0.9, cv.H * 0.25, "#F07D00")])
        P_lathe(D, f"ff_smoothie_{nm}", [(2.6, 0), (3.0, 0.5), (3.0, 11), (2.2, 13.5), (1.4, 14.5), (1.5, 16)],
                sm, [col, "LAB", col, col, "#FFFFFF"], (1, 2), 6, 16, band="#F07D00", lod_body=col)
    if REAL:
        real_fresh(D)
    # Belegung: vorne y 4.8-7.3, hinten y 23.4-25.9 (offenes Kuehlregal)
    Fv, Fh = SLOTS["FF_V"][0], SLOTS["FF_H"][0]
    X0, X1 = -1.19, 1.19
    def cool_open(F, plan):
        fill_level(D, F, 0.355, 0.84, 0.18, plan[0]["sorts"], X0, X1, tray=False, stack=plan[0].get("stack", 1),
                   y0=0.05, clear_front=(0.30, 0.45))
        for i, z in enumerate(OZ):
            p = plan[i + 1]
            y0 = 0.33 if i == 0 else 0.18
            fill_level(D, F, z, 0.86, 0.31 if i < 3 else 0.24, p["sorts"], X0, X1, tray=p.get("tray", False),
                       stack=p.get("stack", 1), y0=y0)
    cool_open(Fv, [{"sorts": ["ff_salatbecher"]}, {"sorts": ["ff_sandwich"], "stack": 1},
                   {"sorts": ["ff_wrap"], "stack": 2}, {"sorts": ["ff_smoothie_gruen", "ff_smoothie_rot", "ff_smoothie_gelb"]},
                   {"sorts": ["ff_dip"], "stack": 2}])
    cool_open(Fh, [{"sorts": ["ff_kartoffelsalat"], "stack": 2}, {"sorts": ["ff_nudelsalat", "ff_kartoffelsalat"]},
                   {"sorts": ["ff_fleischsalat", "ff_nudelsalat"]}, {"sorts": ["ff_falafel"], "stack": 3},
                   {"sorts": ["ff_dip"], "stack": 2}])

# =============================================================== 5. Backstation
def build_bakery(D):
    def gebaeck(key, dims, col, top=None, kind="roll", dots=None):
        mb = MB(); w, d, h = dims
        if kind == "roll":
            mb.sphere(0.5, (0, 0, h / 2), cmat(col, 0.7), seg=8, rings=5, scale=(w, d, h))
            mb.box((w * 0.6, 0.006, 0.004), (0, 0, h * 0.98), cmat(top or "#B5762F", 0.7))
        elif kind == "stick":
            mb.lathe([(0.002, 0), (d / 2, w * 0.15), (d / 2, w * 0.85), (0.002, w)], cmat(col, 0.35), seg=8,
                     matrix=Tr(-w / 2, 0, h / 2) @ Ry(90))
        elif kind == "croissant":
            pts = [(-w / 2, -d * 0.2, h * 0.3), (-w / 4, d * 0.1, h * 0.45), (0, d * 0.2, h * 0.5),
                   (w / 4, d * 0.1, h * 0.45), (w / 2, -d * 0.2, h * 0.3)]
            rs = (0.012, 0.022, 0.028, 0.022, 0.012)
            for a, b, r in zip(pts, pts[1:], rs):
                mb.rod(a, b, r * h / 0.05, cmat(col, 0.5), seg=6)
            if top:
                mb.rod(pts[1], pts[3], 0.008, cmat(top, 0.5), seg=4)
        elif kind == "pretzel":
            m_ = cmat(col, 0.3)
            mb.torus(w * 0.3, 0.012, (0, 0, 0.015), m_, seg=10, rseg=4, matrix=Matrix.Diagonal((1.0, 0.8, 1, 1)))
            mb.rod((-w * 0.25, -d * 0.1, 0.015), (w * 0.15, d * 0.35, 0.02), 0.011, m_, seg=5)
            mb.rod((w * 0.25, -d * 0.1, 0.015), (-w * 0.15, d * 0.35, 0.02), 0.011, m_, seg=5)
        elif kind == "berliner":
            mb.sphere(0.5, (0, 0, 0), cmat(col, 0.7), seg=8, rings=5, scale=(w, d, h * 2))
            mb.torus(w * 0.42, 0.006, (0, 0, h * 0.5), cmat("#F4F4F0", 0.8), seg=10, rseg=3)
            mb.sphere(0.008, (0, -w * 0.48, h * 0.5), cmat("#B0203A", 0.4), seg=5, rings=3)
        if dots:
            for k in range(6):
                a = k * 1.05
                mb.box((0.004, 0.004, 0.003), (math.cos(a) * w * 0.25, math.sin(a) * d * 0.25, h * 0.97), cmat(dots, 0.8))
        return mk(D, key, mb, dims, col)
    gebaeck("bk_broetchen", (0.10, 0.07, 0.05), "#C98A3E", "#B5762F")
    gebaeck("bk_koerner", (0.10, 0.07, 0.05), "#8E5E30", "#7A4E26", dots="#E8D8B0")
    gebaeck("bk_brezel", (0.15, 0.13, 0.03), "#6E3B1A", kind="pretzel")
    gebaeck("bk_laugenstange", (0.22, 0.03, 0.03), "#6E3B1A", kind="stick")
    gebaeck("bk_croissant", (0.15, 0.07, 0.05), "#D89A3B", kind="croissant")
    gebaeck("bk_schokocroissant", (0.12, 0.06, 0.05), "#C9883A", "#3B2416", kind="croissant")
    gebaeck("bk_berliner", (0.09, 0.09, 0.05), "#C98A3E", kind="berliner")
    mb = MB(); mb.lathe([(0.002, 0), (0.03, 0.05), (0.03, 0.50), (0.002, 0.55)], cmat("#D8A55A", 0.6), seg=8)
    for z in (0.15, 0.27, 0.39):
        mb.box((0.03, 0.062, 0.006), (0, 0, z), cmat("#E8C27A", 0.6), rot=(math.radians(30), 0, 0))
    mk(D, "bk_baguette", mb, (0.06, 0.06, 0.55), "#D8A55A")
    mb = MB(); mb.sphere(0.5, (0, 0, 0.05), cmat("#8A5A2B", 0.7), seg=8, rings=5, scale=(0.25, 0.12, 0.10))
    mk(D, "bk_brot", mb, (0.25, 0.12, 0.10), "#8A5A2B")
    mb = MB(); mb.box((0.18, 0.10, 0.12), (0, 0, 0.06), cmat("#EFE6D2", 0.9))
    mk(D, "bk_tueten", mb, (0.18, 0.10, 0.12), "#EFE6D2")
    Wb = SLOTS["BAKERY"]
    cols = [("bk_broetchen", "bk_koerner"), ("bk_brezel", "bk_laugenstange"),
            ("bk_croissant", "bk_schokocroissant"), ("bk_berliner",)]
    for ci, x in enumerate(BAK_COLS):
        for ri, z in enumerate(BAK_ROWS):
            keys = cols[ci]
            key = keys[ri % len(keys)] if len(keys) > 1 else keys[0]
            n = D.rnd.randint(8, 15)
            heap(D, Wb @ Tr(x, 0.0, z + 0.008), [key], n, 0.72, 0.5, layers=2)
    heap(D, Tr(*SLOTS["BAGUETTE"]), ["bk_baguette"], 9, 0.16, 0.16, layers=1, tilt=10)
    Fr = SLOTS["BREAD_RACK"]
    for i, z in enumerate((0.16, 0.56)):
        D.put("bk_tueten", Fr @ Tr(-0.15 + 0.3 * i, 0.15, 0.96))
    for k in range(4):
        D.put("bk_brot", Fr @ Tr(-0.14 + 0.28 * (k % 2), 0.15, 0.16 + 0.4 * (k // 2)) @ Rz(D.rnd.uniform(-10, 10)))
    for k in range(3):
        D.put("bk_tueten", Wb @ Tr(-1.3 + 0.5 * k, -0.15, 0.05))

# =============================================================== 6. Backwaren abgepackt
def build_bread_packed(D):
    def toast(key, feld, name, ncol):
        def p(cv):
            cv.a[:] = _rgba("#F6F1E4"); R(cv, 0.08, 0.12, 0.92, 0.88, feld)
            for k in range(5):
                PL(cv, [(0.12 + k * 0.05, 0.2), (0.14 + k * 0.05, 0.5)], 0.02, "#E2A925")
            bake_texts(cv, [("GOLDHALM", cv.W * 0.55, cv.H * 0.72, cv.W * 0.6, cv.H * 0.18, "#E2A925"),
                            (name, cv.W * 0.6, cv.H * 0.38, cv.W * 0.6, cv.H * 0.2, ncol)])
        return P_pillow(D, key, 26, 11, 11, p, "#F6F1E4", band="#E2A925")
    toast("brt_buttertoast", "#F3E6C4", "Buttertoast", "#C8102E")
    toast("brt_vollkorntoast", "#8E5E30", "Vollkorntoast", "#FFFFFF")
    P_pillow(D, "brt_mehrkorn", 10, 9, 22, pk("#4A3420", "GOLDHALM", "#E2A925", "Mehrkorn", "#FFFFFF",
                                              bands=((0.35, 0.6, "#3F8A2A"),), bpos=0.8, npos=0.47, bh=0.08, nh=0.08),
             "#4A3420", band="#E2A925")
    P_pillow(D, "brt_aufback", 25, 10, 18, pk("#F6F1E4", "GOLDHALM", "#E2A925", "6 Aufbackbrötchen", "#6B3E26",
                                              bands=((0.7, 1.0, "#F2C200"),), pic=lambda cv: B(cv, 0.5, 0.4, 0.35, 0.18, 6, ["#D89A50"], 0.18, 0.22, 4),
                                              bpos=0.85, npos=0.1, bh=0.12, nh=0.08), "#F6F1E4", band="#E2A925")
    def marmor(cv):
        cv.a[:] = _rgba("#E8A4B8"); R(cv, 0.55, 0.15, 0.95, 0.85, "#F4E4C8"); B(cv, 0.75, 0.5, 0.17, 0.3, 12, ["#6B3E26"], 0.05, 0.1, 2)
        bake_texts(cv, [("KUCHENZEIT", cv.W * 0.28, cv.H * 0.65, cv.W * 0.5, cv.H * 0.2, "#6B3E26"),
                        ("Marmorkuchen", cv.W * 0.28, cv.H * 0.3, cv.W * 0.5, cv.H * 0.14, "#FFFFFF")])
    P_box(D, "brt_marmorkuchen", 25, 9, 8, marmor, body="#E8A4B8")
    def donuts(cv):
        cv.a[:] = _rgba("#F4F4F2")
        for k in range(4):
            C(cv, 0.15 + 0.233 * k, 0.5, 0.42, "#E8A4B8"); C(cv, 0.15 + 0.233 * k, 0.5, 0.12, "#C9883A")
            B(cv, 0.15 + 0.233 * k, 0.5, 0.08, 0.3, 8, ["#3F9A3A", "#F2C200", "#1F5AA6", "#FFFFFF"], 0.03, 0.05, k)
    P_box(D, "brt_donuts", 22, 11, 5, donuts, body="#F4F4F2", band="#E8A4B8", lying=True,
          top=pk("#E8A4B8", "KUCHENZEIT", "#6B3E26", bpos=0.5, bh=0.6))
    P_box(D, "brt_pumpernickel", 13, 8, 9, pk("#151515", "Pumpernickel", "#C9A24A", "500 g", "#C9A24A",
                                              bands=((0.4, 0.45, "#C9A24A"),), bpos=0.7, npos=0.2, bh=0.16, nh=0.12), body="#151515")
    plan = [{"sorts": ["brt_buttertoast"], "stack": 2}, ["brt_vollkorntoast"], ["brt_mehrkorn", "brt_pumpernickel"],
            ["brt_aufback"], ["brt_donuts", "brt_marmorkuchen"]]
    if REAL:     # Teil 4: Sandwich-Toast unten, Berliner 6 St. im Holz-Tray auf z 0.45
        real_bread(D)
        plan[0] = {"sorts": ["brt_buttertoast", "brt_sandwichtoast"], "stack": 2}
        plan[1] = ["brt_vollkorntoast", "brt_berliner6"]
    for F in SLOTS["WL_BACK"]:
        gondola_fill(D, F, plan)

# =============================================================== 7. Fruehstueck
def build_breakfast(D):
    for nm, col in (("Klassisch", "#C8102E"), ("Crema", "#C9A24A"), ("Mild", "#1F5AA6")):
        def p(cv, nm=nm, col=col):
            cv.a[:] = _rgba("#151515"); R(cv, 0, 0.42, 1, 0.58, col)
            E(cv, 0.5, 0.25, 0.2, 0.08, "#F4F4F2"); R(cv, 0.49, 0.18, 0.51, 0.32, "#151515")
            bake_texts(cv, [("BARISTELLO", cv.W / 2, cv.H * 0.78, cv.W * 0.9, cv.H * 0.08, "#FFFFFF"),
                            (nm, cv.W / 2, cv.H * 0.5, cv.W * 0.85, cv.H * 0.07, "#FFFFFF")])
        P_box(D, f"fru_kaffee_{nm.lower()}", 9, 6, 17, p, body="#151515", band=col)
    P_box(D, "fru_bohnen", 13, 8, 26, pk("#151515", "BARISTELLO", "#C9A24A", "Ganze Bohne 1 kg", "#C9A24A",
                                         pic=lambda cv: (C(cv, 0.5, 0.92, 0.06, "#555555"), B(cv, 0.5, 0.45, 0.3, 0.15, 12, ["#5A3320"], 0.06, 0.08, 1)),
                                         bpos=0.75, npos=0.18, bh=0.06, nh=0.05), body="#151515", band="#C9A24A")
    for nm, col in (("Lungo", "#1F5AA6"), ("Espresso", "#8E1B2B")):
        P_box(D, f"fru_kapseln_{nm.lower()}", 11, 6, 11, pk("#151515", "BARISTELLO", "#FFFFFF", nm, "#FFFFFF",
                                                             bands=((0.3, 0.55, col),), bpos=0.78, npos=0.42, bh=0.12, nh=0.12),
              body="#151515", band=col)
    def glas(key, dia, h, paint, content, lid, lid_paint=None, band="#5A3320"):
        r = dia / 200; hh = h / 100
        uv = D.lab(math.pi * r, hh * 0.55, paint)
        mb = MB(); cm_ = cmat(content, 0.2)
        mb.lathe([(r * 0.92, 0), (r, 0.01), (r, hh * 0.18), (r, hh * 0.73), (r * 0.88, hh * 0.86), (r * 0.88, hh * 0.9)],
                 cm_, seg=12, uv=uv, uv_rows=(2, 3), mats=[cm_, cm_, lm, cm_, cm_])
        if lid_paint:
            tuv = D.lab(2 * r, 2 * r, lid_paint)
            mb.cyl(r * 0.92, hh * 0.1, (0, 0, hh * 0.95), cmat(lid, 0.4), seg=12)
            mb.quad_uv([(-r * 0.9, -r * 0.9, hh + 0.0005), (r * 0.9, -r * 0.9, hh + 0.0005), (r * 0.9, r * 0.9, hh + 0.0005),
                        (-r * 0.9, r * 0.9, hh + 0.0005)], tuv, lm)
        else:
            mb.cyl(r * 0.92, hh * 0.1, (0, 0, hh * 0.95), cmat(lid, 0.3, 0.6 if lid in ("#C9A24A",) else 0), seg=12)
        return mk(D, key, mb, (2 * r, 2 * r, hh), band, lod=(uv, content))
    lm = D.lm
    glas("fru_nougati", 10, 14, pk("#5A3320", "NOUGATI", "#FFFFFF", "Nuss-Nougat 750 g", "#FFFFFF",
                                   pic=lambda cv: B(cv, 0.5, 0.45, 0.3, 0.15, 6, ["#B07A3A"], 0.08, 0.1, 2), bh=0.18, nh=0.1),
         "#5A3320", "#FFFFFF")
    def karo(cv):
        cv.a[:] = _rgba("#FFFFFF")
        cv.fill(((np.floor(cv.x / (cv.W / 8)) + np.floor(cv.y / (cv.H / 8))) % 2) == 0, "#C8102E")
    for nm, col, fr in (("Erdbeer", "#B0203A", "#D2281E"), ("Kirsche", "#5A0F1A", "#7A1020"), ("Aprikose", "#E07A1E", "#F29A3A")):
        glas(f"fru_konfi_{nm.lower()}", 7.5, 11, pk("#F3E6C4", "KONFIHOF", "#6B3E26", nm, "#6B3E26",
                                                   pic=lambda cv, fr=fr: C(cv, 0.5, 0.48, 0.18, fr), bh=0.16, nh=0.14),
             col, "#FFFFFF", lid_paint=karo, band="#C8102E")
    glas("fru_honig", 8, 11, pk("#FFFFFF", "KONFIHOF", "#6B3E26", "Blütenhonig", "#D99A1E", bh=0.16, nh=0.14),
         "#D99A1E", "#C9A24A", band="#D99A1E")
    def flakes(cv):
        cv.a[:] = _rgba("#F4C21B"); C(cv, 0.5, 0.38, 0.28, "#FFFFFF"); B(cv, 0.5, 0.4, 0.2, 0.1, 25, ["#E8A030", "#D88A20"], 0.03, 0.05, 6)
        bake_texts(cv, [("KNUSPERLINO", cv.W / 2, cv.H * 0.86, cv.W * 0.9, cv.H * 0.09, "#D52B1E"),
                        ("Cornflakes", cv.W / 2, cv.H * 0.72, cv.W * 0.7, cv.H * 0.07, "#D52B1E")])
    P_box(D, "fru_cornflakes", 28, 8, 35, flakes, body="#F4C21B", band="#D52B1E")
    P_box(D, "fru_muesli", 20, 7, 30, pk("#6B3E26", "KNUSPERLINO", "#F4C21B", "Schoko-Müsli", "#FFFFFF",
                                         bands=((0.7, 0.8, "#F4C21B"),), pic=lambda cv: (C(cv, 0.5, 0.38, 0.25, "#FFFFFF"), B(cv, 0.5, 0.38, 0.2, 0.12, 30, ["#3B2416", "#C9A46A"], 0.02, 0.04, 8)),
                                         bpos=0.9, npos=0.63, bh=0.07, nh=0.06), body="#6B3E26", band="#F4C21B")
    P_box(D, "fru_hafer", 15, 7, 24, pk("#FFFFFF", None, name="Haferflocken", ncol="#1F5AA6",
                                        bands=((0.0, 0.35, "#1F5AA6"),), pic=lambda cv: B(cv, 0.5, 0.6, 0.3, 0.15, 30, ["#E8D8A8"], 0.03, 0.05, 2),
                                        npos=0.85, nh=0.08), body="#FFFFFF", band="#1F5AA6")
    P_box(D, "fru_tee", 14, 7, 7, pk("#1F4A35", "KENSINGWELL", "#C9A24A", "Schwarztee 25 Btl.", "#FFFFFF",
                                     pic=lambda cv: (C(cv, 0.8, 0.5, 0.18, "#F4F4F2"), C(cv, 0.8, 0.5, 0.12, "#8A4A1E")),
                                     bpos=0.7, npos=0.3, bh=0.2, nh=0.14), body="#1F4A35", band="#1F4A35")
    P_cyl(D, "fru_kakao", 12, 15, pk("#F2B01E", None, name="Kakao", ncol="#5A3320",
                                     pic=lambda cv: (C(cv, 0.5, 0.45, 0.25, "#FFFFFF"), C(cv, 0.5, 0.45, 0.18, "#6B3E26")), npos=0.85, nh=0.12),
          body="#5A3320", top="#C8CCD0", band="#F2B01E")
    wall = [["fru_kakao"], ["fru_nougati"], ["fru_konfi_erdbeer", "fru_konfi_kirsche", "fru_konfi_aprikose"],
            ["fru_honig"], ["fru_tee"]]
    a1w = [["fru_bohnen"], ["fru_kaffee_klassisch"], ["fru_kaffee_crema", "fru_kaffee_mild"],
           ["fru_kaffee_klassisch", "fru_kaffee_crema"], ["fru_kaffee_mild", "fru_kaffee_klassisch"]]
    a1o = [["fru_hafer"], ["fru_hafer"], ["fru_cornflakes"], ["fru_muesli"], ["fru_cornflakes"]]
    if REAL:     # Teil 4: Kaffee Gold (Faltschachtel) + Crema, Cornflakes im Tray auf dem untersten Boden (1 Lage)
        real_breakfast(D)
        wall[4] = ["fru_tee", "fru_tee_kraeuter"]
        a1w = [["fru_bohnen"], {"sorts": ["fru_kaffee_gold"], "top_half": True}, ["fru_kaffee_crema", "fru_kaffee_gold"],
               ["fru_kaffee_gold", "fru_kaffee_crema"], ["fru_kaffee_crema", "fru_kaffee_gold"]]
        a1o = [{"sorts": ["fru_cornflakes"], "tray": True, "top_half": True}, ["fru_hafer"], ["fru_muesli"],
               ["fru_cornflakes"], ["fru_muesli"]]
    for F in SLOTS["WL_FRUEH"]:
        gondola_fill(D, F, wall)
    for F in SLOTS["A1W"]:
        gondola_fill(D, F, a1w)
    for F in SLOTS["A1O"]:
        gondola_fill(D, F, a1o)
    Fe = SLOTS["ENDCAP_A1"]
    for i, z in enumerate((0.12, 0.47, 0.82, 1.17)):
        fill_level(D, Fe, z, 0.53, 0.32, ["fru_kapseln_lungo", "fru_kapseln_espresso"], x0=-0.46, x1=0.46, y0=0.03,
                   aktion=True)

# =============================================================== 8. Suesswaren
CHOC = (("Alpenmilch", "#8EC6E8"), ("Nuss", "#7A4E9A"), ("Zartbitter", "#B0203A"), ("Joghurt", "#E8A4B8"),
        ("Keks", "#2F7D32"), ("Karamell", "#E0901E"))

def build_sweets(D):
    for nm, col in CHOC:
        def p(cv, nm=nm, col=col):
            cv.a[:] = _rgba(col); R(cv, 0.6, 0.2, 0.95, 0.8, "#5A3320"); R(cv, 0.62, 0.22, 0.93, 0.78, "#6B3E26")
            bake_texts(cv, [("Chocamour", cv.W * 0.32, cv.H * 0.58, cv.W * 0.55, cv.H * 0.3, "#FFFFFF")], "script")
            bake_texts(cv, [(nm, cv.W * 0.32, cv.H * 0.22, cv.W * 0.5, cv.H * 0.16, "#FFFFFF")])
        P_box(D, f"sue_choc_{nm.lower()}", 16, 7.5, 1, p, body=col, lying=True, band=col)
    P_box(D, "sue_choc_mini", 10, 5, 1, pk("#8EC6E8", "Chocamour", "#FFFFFF", bkind="script", bpos=0.5, bh=0.5),
          body="#8EC6E8", lying=True)
    def mosberg(cv):
        cv.a[:] = _rgba("#6E1020"); cv.frame(0.005, 0.005, cv.W - 0.005, cv.H - 0.005, 0.004, "#C9A24A")
        bake_texts(cv, [("MOSBERG ROT", cv.W / 2, cv.H * 0.62, cv.W * 0.8, cv.H * 0.16, "#C9A24A"),
                        ("Edel-Zartbitter 70 %", cv.W / 2, cv.H * 0.3, cv.W * 0.7, cv.H * 0.1, "#F2E3C4")])
    P_box(D, "sue_mosberg", 18, 8, 1.2, mosberg, body="#6E1020", lying=True, band="#6E1020")
    def praline(cv):
        cv.a[:] = _rgba("#6E1020"); R(cv, 0.45, 0, 0.55, 1, "#C9A24A"); R(cv, 0, 0.45, 1, 0.55, "#C9A24A")
        C(cv, 0.5, 0.5, 0.12, "#C9A24A")
        bake_texts(cv, [("MOSBERG ROT", cv.W * 0.25, cv.H * 0.78, cv.W * 0.4, cv.H * 0.1, "#C9A24A")])
    P_box(D, "sue_pralinen", 20, 13, 3, praline, body="#6E1020", lying=True, band="#6E1020")
    P_box(D, "sue_butterkeks", 20, 6, 4.5, pk("#1F4E9E", "BISCOTELLO", "#F2C200", "Butterkeks", "#FFFFFF",
                                               pic=lambda cv: R(cv, 0.62, 0.1, 0.95, 0.9, "#E8C27A"), bpos=0.62, npos=0.25, bh=0.32, nh=0.2),
          body="#1F4E9E", band="#1F4E9E")
    P_cyl(D, "sue_doppelkeks", 6, 17, pk("#152A5A", "BISCOTELLO", "#FFFFFF", "Doppelkeks", "#C9883A", bh=0.3, nh=0.22,
                                         bpos=0.7, npos=0.3), body="#3B2416", top="#3B2416", axis_x=True, band="#1F4E9E")
    def fruchtix(cv):
        cv.a[:] = _rgba("#FFFFFF")
        for k, c in enumerate(("#D52B1E", "#F28C1E", "#F2C200", "#3F9A3A", "#1F5AA6")):
            cv.ring(cv.W / 2, cv.H * 0.45, cv.W * (0.42 - 0.05 * k), cv.W * (0.47 - 0.05 * k), c)
        B(cv, 0.5, 0.3, 0.3, 0.15, 12, ["#D52B1E", "#F2C200", "#3F9A3A", "#F28C1E"], 0.05, 0.07, 3)
        bake_texts(cv, [("FRUCHTIX", cv.W / 2, cv.H * 0.85, cv.W * 0.85, cv.H * 0.1, "#D52B1E")])
    P_pillow(D, "sue_fruchtix", 16, 5, 24, fruchtix, "#FFFFFF", band="#D52B1E")
    def winter(nm, col):
        def p(cv):
            cv.a[:] = _rgba(col)
            for k in range(7):
                S(cv, 0.1 + 0.13 * k, 0.9 - 0.08 * (k % 3), 0.04, "#C9A24A")
            B(cv, 0.45, 0.4, 0.25, 0.15, 6, ["#8A5A2B"], 0.1, 0.13, 3)
            bake_texts(cv, [("WINTERZAUBEREI", cv.W / 2, cv.H * 0.7, cv.W * 0.9, cv.H * 0.07, "#C9A24A"),
                            (nm, cv.W / 2, cv.H * 0.12, cv.W * 0.7, cv.H * 0.07, "#FFFFFF")])
        return p
    P_pillow(D, "sue_lebkuchen", 20, 6, 28, pk_sticker(winter("Lebkuchen", "#1B2C5A")), "#1B2C5A", band="#1B2C5A")
    P_pillow(D, "sue_spekulatius", 20, 6, 28, pk_sticker(winter("Spekulatius", "#6B3E26")), "#6B3E26", band="#1B2C5A")
    for nm, col in (("Erdnuss", "#D52B1E"), ("Kokos", "#1F5AA6"), ("Karamell", "#E0901E")):
        P_box(D, f"sue_riegel_{nm.lower()}", 15, 9, 3, pk(col, f"5 x {nm}", "#FFFFFF", bpos=0.5, bh=0.25,
                                                          pic=lambda cv: R(cv, 0.1, 0.12, 0.9, 0.28, "#5A3320")),
              body=col, lying=True, band=col)
    P_cyl(D, "sue_kaugummi", 7, 6, pk("#FFFFFF", None, name="Kaugummi", ncol="#1F5AA6", bands=((0.0, 0.3, "#1F5AA6"),),
                                      npos=0.65, nh=0.25), body="#FFFFFF", top="#1F5AA6", band="#1F5AA6")
    choc = [f"sue_choc_{n.lower()}" for n, _ in CHOC]
    kekse = ["sue_butterkeks", "sue_doppelkeks"]
    if REAL:     # Teil 4: Alpenmilch/Haselnuss/Rahm-Mandel, MOSBERG schwarz, Pralinen achteckig, Schoko-Duo
        real_sweets(D)
        choc = ["sue_choc_alpenmilch", "sue_choc_haselnuss", "sue_choc_zartbitter", "sue_choc_joghurt",
                "sue_choc_keks", "sue_choc_rahmmandel"]
        kekse = ["sue_butterkeks", "sue_schokoduo"]
    for F in SLOTS["WL_SUESS"]:
        gondola_fill(D, F, [["sue_fruchtix"], kekse,
                            {"sorts": choc, "stack": 12, "tray": True}, {"sorts": ["sue_mosberg"], "stack": 10},
                            {"sorts": ["sue_pralinen"], "stack": 4}], gapx=0.005)
    for i, F in enumerate(SLOTS["A3W"]):
        if i < 2:
            gondola_fill(D, F, [["sue_lebkuchen"], ["sue_spekulatius"], ["sue_lebkuchen"], ["sue_spekulatius"], ["sue_lebkuchen"]])
        else:
            gondola_fill(D, F, [["sue_fruchtix"], {"sorts": ["sue_riegel_erdnuss", "sue_riegel_kokos"], "stack": 5},
                                {"sorts": ["sue_riegel_karamell", "sue_riegel_erdnuss"], "stack": 5}, ["sue_fruchtix"],
                                {"sorts": ["sue_riegel_kokos"], "stack": 5}])

def pk_sticker(paint):
    """Roter Reduziert-Aufkleber (-30 %) ueber ein Etikett malen."""
    def p(cv):
        paint(cv)
        cv.circle(cv.W * 0.78, cv.H * 0.5, 0.025, "#D3121C")
        bake_texts(cv, [("-30%", cv.W * 0.78, cv.H * 0.5, 0.042, 0.012, "#FFFFFF")])
    return p

# =============================================================== 9. Trockene Lebensmittel
def italia(cv, y0=0.0, y1=0.12):
    R(cv, 0, y0, 0.333, y1, "#2F8A3A"); R(cv, 0.333, y0, 0.666, y1, "#FFFFFF"); R(cv, 0.666, y0, 1, y1, "#C8102E")

def build_dry(D):
    def spaghetti(cv):
        cv.a[:] = _rgba("#FFFFFF"); italia(cv, 0.0, 0.1); R(cv, 0.25, 0.25, 0.75, 0.62, "#F2DC9A")
        for k in range(6):
            R(cv, 0.3 + 0.08 * k, 0.25, 0.31 + 0.08 * k, 0.62, "#E8C870")
        bake_texts(cv, [("CUCINELLA", cv.W / 2, cv.H * 0.85, cv.W * 0.9, cv.H * 0.05, "#2F8A3A"),
                        ("Spaghetti", cv.W / 2, cv.H * 0.72, cv.W * 0.9, cv.H * 0.04, "#C8102E")])
    P_box(D, "tro_spaghetti", 7, 3, 27, spaghetti, body="#FFFFFF", band="#2F8A3A")
    P_pillow(D, "tro_fusilli", 14, 6, 22, pk("#FFFFFF", "CUCINELLA", "#2F8A3A", "Fusilli", "#C8102E",
                                             pic=lambda cv: (italia(cv, 0.0, 0.08), E(cv, 0.5, 0.45, 0.3, 0.18, "#F2DC9A"),
                                                             B(cv, 0.5, 0.45, 0.25, 0.14, 10, ["#E8C870"], 0.05, 0.07, 2)),
                                             bh=0.08, nh=0.07, bpos=0.86, npos=0.72), "#FFFFFF", band="#2F8A3A")
    P_lathe(D, "tro_tomatensauce", [(3.4, 0), (3.75, 0.6), (3.75, 2.5), (3.75, 9), (3.2, 10.6), (3.2, 12)],
            pk("#C8102E", "CUCINELLA", "#FFFFFF", "Tomatensauce", "#FFFFFF", pic=lambda cv: italia(cv, 0.0, 0.1), bh=0.2, nh=0.16),
            ["#B0201A", "#B0201A", "LAB", "#B0201A", "#2F8A3A"], (2, 3), 7.5, 12, band="#C8102E", lod_body="#B0201A")
    P_box(D, "tro_reis", 13, 6, 20, pk("#FFFFFF", "REISPERLE", "#1F5AA6", "Langkornreis 1 kg", "#1F5AA6",
                                       bands=((0.38, 0.62, "#1F5AA6"),), pic=lambda cv: B(cv, 0.5, 0.5, 0.35, 0.08, 30, ["#FFFFFF"], 0.015, 0.02, 3),
                                       bpos=0.82, npos=0.2, bh=0.12, nh=0.07), body="#FFFFFF", band="#1F5AA6")
    P_box(D, "tro_mehl", 11, 7, 19, pk("#FFFFFF", "MAHLGUT", "#FFFFFF", "Weizenmehl 405", "#1F5AA6",
                                       bands=((0.6, 0.95, "#1F5AA6"),), pic=lambda cv: PL(cv, [(0.5, 0.25), (0.5, 0.5)], 0.03, "#E2A925"),
                                       bpos=0.78, npos=0.12, bh=0.12, nh=0.07), body="#F4F4F2", band="#1F5AA6")
    P_box(D, "tro_zucker", 11, 7, 16, pk("#FFFFFF", "SÜSSGUT", "#1F5AA6", "Zucker 1 kg", "#1F5AA6",
                                         bpos=0.65, npos=0.3, bh=0.14, nh=0.1), body="#FFFFFF", band="#1F5AA6")
    P_lathe(D, "tro_oel", [(3.6, 0), (4.0, 1), (4.0, 7), (4.0, 19), (2.0, 24), (1.4, 26), (1.6, 28)],
            pk("#3E6B2A", "OLIVELLA", "#C9A24A", "Sonnenblumenöl", "#FFFFFF", bh=0.14, nh=0.1),
            [cmat("#E8C04A", 0.1, alpha=0.75), cmat("#E8C04A", 0.1, alpha=0.75), "LAB", cmat("#E8C04A", 0.1, alpha=0.75),
             cmat("#E8C04A", 0.1, alpha=0.75), "#2F5E1E"], (2, 3), 8, 28, band="#3E6B2A", lod_body="#E8C04A")
    def muehle(mb):
        mb.cyl(0.022, 0.035, (0, 0, 0.1025), cmat("#151515", 0.3), seg=12)
    P_lathe(D, "tro_pfeffer", [(2.5, 0), (2.5, 0.5), (2.5, 2), (2.5, 8.5), (2.2, 8.5)],
            pk("#151515", "GUSTARIA", "#C9A24A", "Pfeffer", "#FFFFFF", bh=0.18, nh=0.16),
            [cmat("#2B2B2B", 0.2, alpha=0.6), cmat("#2B2B2B", 0.2, alpha=0.6), "LAB", "#151515"], (2, 3), 5, 12,
            band="#151515", lod_body="#151515", extra=muehle)
    P_box(D, "tro_raclette_gewuerz", 10, 2, 14, pk("#151515", "GUSTARIA", "#C9A24A", "Raclette-Gewürz", "#FFFFFF",
                                                    pic=lambda cv: (E(cv, 0.5, 0.45, 0.3, 0.1, "#6B6B6B"), E(cv, 0.5, 0.48, 0.24, 0.07, "#F2C94C")),
                                                    bpos=0.82, npos=0.2, bh=0.08, nh=0.07), body="#151515", band="#151515")
    if REAL:
        real_dry_cans(D, "tro")
    for F in SLOTS["A3O"]:
        gondola_fill(D, F, [{"sorts": ["tro_mehl", "tro_zucker"], "stack": 1}, ["tro_reis"], ["tro_spaghetti", "tro_fusilli"],
                            ["tro_oel", "tro_tomatensauce"], ["tro_pfeffer", "tro_raclette_gewuerz"]])

# =============================================================== 10. Konserven
CAN = {"850": (9.9, 11.9), "425": (7.3, 11.0), "212": (7.3, 5.8)}

def build_cans(D):
    def can(key, size, paint, band):
        dia, h = CAN[size]
        return P_cyl(D, key, dia, h, paint, body="#C8CCD0", top="#C8CCD0", metal=1.0, ring=True, band=band, rough=0.3)
    def erntekorb(nm, pic):
        return pk("#2F7D32", "ERNTEKORB", "#F2C200", nm, "#FFFFFF", pic=pic, bpos=0.84, npos=0.14, bh=0.14, nh=0.12)
    can("kon_mais", "425", erntekorb("Mais", lambda cv: (E(cv, 0.4, 0.5, 0.1, 0.22, "#F2C200"), E(cv, 0.6, 0.5, 0.1, 0.22, "#F2C200"))), "#2F7D32")
    can("kon_erbsen_moehren", "850", erntekorb("Erbsen & Möhren", lambda cv: B(cv, 0.5, 0.5, 0.3, 0.2, 25, ["#5FA032", "#EB7A1E"], 0.04, 0.06, 2)), "#2F7D32")
    can("kon_kidney", "425", erntekorb("Kidneybohnen", lambda cv: B(cv, 0.5, 0.5, 0.3, 0.2, 15, ["#7A1020"], 0.05, 0.07, 3)), "#2F7D32")
    can("kon_tomaten", "425", pk("#C8102E", "CUCINELLA", "#FFFFFF", "Tomaten gehackt", "#FFFFFF",
                                 pic=lambda cv: (italia(cv, 0.0, 0.08), C(cv, 0.5, 0.5, 0.2, "#E8402E")), bh=0.14, nh=0.12), "#C8102E")
    can("kon_erbseneintopf", "850", pk("#7A3E1C", "KESSELHOF", "#F3E6C4", "Erbseneintopf", "#FFFFFF",
                                       pic=lambda cv: plate(cv, 0.5, 0.48, 0.28, ["#7FA040", "#C87A5A"], 2), bh=0.14, nh=0.12), "#7A3E1C")
    can("kon_ravioli", "850", pk("#F2C200", "KESSELHOF", "#7A3E1C", "Ravioli", "#7A3E1C", bands=((0.72, 0.78, "#7A3E1C"),),
                                 pic=lambda cv: plate(cv, 0.5, 0.45, 0.26, ["#E8C870", "#C8402E"], 3), bh=0.12, nh=0.12), "#F2C200")
    def marea(cv):
        cv.a[:] = _rgba("#0F2E5C")
        PL(cv, [(0.05, 0.3), (0.2, 0.4), (0.35, 0.3), (0.5, 0.4), (0.65, 0.3), (0.8, 0.4), (0.95, 0.3)], 0.04, "#D4A830")
        bake_texts(cv, [("GOLDEN MAREA", cv.W / 2, cv.H * 0.72, cv.W * 0.9, cv.H * 0.24, "#D4A830")])
    can("kon_thunfisch", "212", marea, "#0F2E5C")
    def glas(key, paint, content, lid, dia, h, band, stripes=None):
        r, hh = dia / 200, h / 100
        uv = D.lab(math.pi * r, hh * 0.4, paint)
        mb = MB(); cm_ = cmat(content, 0.15)
        mb.lathe([(r * 0.95, 0), (r, 0.01), (r, hh * 0.3), (r, hh * 0.7), (r * 0.85, hh * 0.88), (r * 0.85, hh * 0.92)],
                 cm_, seg=12, uv=uv, uv_rows=(2, 3), mats=[cm_, cm_, D.lm, cm_, cm_])
        mb.cyl(r * 0.88, hh * 0.08, (0, 0, hh * 0.96), cmat(lid, 0.3, 0.7), seg=12)
        return mk(D, key, mb, (2 * r, 2 * r, hh), band, lod=(uv, content))
    glas("kon_wuerstchen", pk("#2F5E2B", "GUT VIER LINDEN", "#FFFFFF", "6 Würstchen", "#FFFFFF", bh=0.16, nh=0.16),
         "#D08A5A", "#C9A24A", 8, 18, "#2F5E2B")
    glas("kon_gurken", pk("#F2C200", None, name="Gewürzgurken", ncol="#2F7D32", bands=((0.0, 0.3, "#2F7D32"),), npos=0.65, nh=0.22),
         "#5E7A2A", "#C9A24A", 9, 16, "#2F7D32")
    glas("kon_rotkohl", pk("#FFFFFF", None, name="Rotkohl", ncol="#5A1E5A", bands=((0.0, 0.3, "#5A1E5A"),), npos=0.65, nh=0.25),
         "#5A1E5A", "#C9A24A", 9, 16, "#5A1E5A")
    plans = {0: ["kon_erbsen_moehren", "kon_erbsen_moehren", "kon_mais", "kon_kidney", "kon_rotkohl"],
             3: ["kon_ravioli", "kon_ravioli", "kon_tomaten", "kon_tomaten", "kon_gurken"],
             5: ["kon_erbseneintopf", "kon_erbseneintopf", "kon_ravioli", "kon_tomaten", "kon_wuerstchen"],
             6: ["kon_thunfisch", "kon_thunfisch", "kon_thunfisch", "kon_mais", "kon_gurken"],
             7: ["kon_rotkohl", "kon_gurken", "kon_wuerstchen", "kon_wuerstchen", "kon_gurken"]}
    plans[1] = ["kon_erbsen_moehren", "kon_erbsen_moehren", "kon_kidney", "kon_mais", "kon_gurken"]
    plans[2] = ["kon_erbsen_moehren", "kon_erbsen_moehren", "kon_mais", "kon_kidney", "kon_rotkohl"]
    plans[4] = ["kon_ravioli", "kon_ravioli", "kon_tomaten", "kon_kidney", "kon_wuerstchen"]
    if REAL:     # Teil 4: Eintopf mit Papier-Etikett im bedruckten Display-Karton, oben 3 Lagen
        real_dry_cans(D, "kon")
        plans[5] = ["kon_erbseneintopf", "kon_erbseneintopf", "kon_ravioli", "kon_tomaten", "kon_erbseneintopf"]
    for i, F in enumerate(SLOTS["C1W"]):
        p = plans[i]
        top = {"sorts": [p[4]], "stack": 3} if (REAL and p[4] == "kon_erbseneintopf") else [p[4]]
        gondola_fill(D, F, [{"sorts": [p[0]], "stack": 2}, [p[1]], {"sorts": [p[2]], "stack": 2 if p[2] == "kon_thunfisch" else 1},
                            [p[3]], top])

# =============================================================== 11. Salzige Snacks
def build_snacks(D):
    def chips(nm, col, pic_col="#E8A030", bg="#FFCC00", txt="#D52B1E"):
        def p(cv):
            cv.a[:] = _rgba(bg); R(cv, 0, 0.55, 1, 0.75, col)
            B(cv, 0.5, 0.3, 0.32, 0.15, 14, [pic_col, "#F2C060"], 0.07, 0.1, 5)
            bake_texts(cv, [("SUNNY CRUNCH", cv.W / 2, cv.H * 0.88, cv.W * 0.9, cv.H * 0.08, txt),
                            (nm, cv.W / 2, cv.H * 0.65, cv.W * 0.85, cv.H * 0.08, "#FFFFFF")])
        return p
    P_pillow(D, "sna_chips_paprika", 22, 8, 30, chips("Paprika", "#D52B1E"), "#FFCC00", band="#FFCC00")
    P_pillow(D, "sna_chips_salz", 22, 8, 30, chips("Gesalzen", "#1F5AA6"), "#FFCC00", band="#FFCC00")
    P_pillow(D, "sna_flips", 20, 8, 28, chips("Erdnussflips", "#F28C1E", "#E8B050"), "#F7A21E", band="#FFCC00")
    P_pillow(D, "sna_tortilla", 20, 8, 28, chips("Tortilla", "#FFCC00", "#E8C040", "#151515", "#FFCC00"), "#151515", band="#151515")
    P_box(D, "sna_salzstangen", 8, 6, 26, pk("#FFFFFF", "SUNNY CRUNCH", "#1F5AA6", "Salzstangen", "#1F5AA6",
                                             pic=lambda cv: [R(cv, 0.2 + 0.12 * k, 0.25, 0.24 + 0.12 * k, 0.65, "#C98A3E") for k in range(6)],
                                             bpos=0.85, npos=0.12, bh=0.04, nh=0.04), body="#FFFFFF", band="#FFCC00")
    P_cyl(D, "sna_erdnuesse", 10, 13, pk("#152A5A", "NUSSPIRAT", "#F28C1E", "Erdnüsse geröstet", "#FFFFFF",
                                         bands=((0.38, 0.5, "#F28C1E"),), pic=lambda cv: B(cv, 0.5, 0.25, 0.3, 0.1, 12, ["#C98A3E"], 0.05, 0.07, 3),
                                         bh=0.14, nh=0.1, bpos=0.8, npos=0.62), body="#152A5A", top="#C8CCD0", band="#152A5A")
    P_box(D, "sna_studentenfutter", 14, 6, 20, pk("#152A5A", "NUSSPIRAT", "#F28C1E", "Studentenfutter", "#FFFFFF",
                                                  pic=lambda cv: (R(cv, 0.2, 0.25, 0.8, 0.6, "#E8E0D0"), B(cv, 0.5, 0.42, 0.25, 0.14, 25, ["#C98A3E", "#5A3320", "#7A1020"], 0.04, 0.06, 4)),
                                                  bpos=0.85, npos=0.12, bh=0.1, nh=0.07), body="#152A5A", band="#152A5A")
    P_cyl(D, "sna_salsa", 8, 9, pk("#C8102E", None, name="Salsa Dip", ncol="#FFFFFF", pic=lambda cv: E(cv, 0.8, 0.5, 0.06, 0.25, "#3F9A3A"),
                                   npos=0.5, nh=0.3), body="#A0201A", top="#151515", band="#C8102E", lid="#151515", lid_h=1.0)
    if REAL:
        real_snacks(D)
    for i, F in enumerate(SLOTS["D1O"][3:8]):
        plan = [["sna_erdnuesse"], ["sna_salzstangen", "sna_salsa"], ["sna_flips", "sna_tortilla"],
                ["sna_chips_paprika", "sna_chips_salz"], ["sna_chips_salz", "sna_chips_paprika"]]
        if REAL and i == 0:     # Teil 4: Modul 4 zuerst Stapelchips und Kartoffel-Ringe im roten Display-Karton
            plan[2] = ["sna_stapelchips_sc", "sna_stapelchips_pap"]
            plan[3] = ["sna_ringe", "sna_stapelchips_pap"]
        gondola_fill(D, F, plan)

# =============================================================== 12. Getraenke
def bottles_label(cv, n, liquid, lab, cap, txt=None, txtcol="#FFFFFF", foil="#E8F0F4"):
    """Gemalte Flaschen hinter Schrumpffolie (6er-Pack, Seitenansicht)."""
    cv.a[:] = _rgba(foil)
    for k in range(n):
        x0, x1 = k / n + 0.01, (k + 1) / n - 0.01
        R(cv, x0, 0.02, x1, 0.72, liquid)
        R(cv, x0, 0.22, x1, 0.55, lab)
    if txt:
        for k in range(n):
            bake_texts(cv, [(txt, (k + 0.5) / n * cv.W, 0.385 * cv.H, cv.W / n * 0.9, 0.08 * cv.H, txtcol)])

def build_drinks(D):
    lm = D.lm
    def sixpack(key, liquid, lab, cap, txt, txtcol="#1C63B7", band="#1C63B7", wave=None):
        w, d, h = 0.27, 0.18, 0.32
        def p(cv):
            bottles_label(cv, 3, liquid, lab, cap, txt, txtcol)
            if wave:
                for k in range(3):
                    PL(cv, [(k / 3 + 0.03, 0.3), (k / 3 + 0.12, 0.34), (k / 3 + 0.2, 0.3), (k / 3 + 0.3, 0.34)], 0.015, wave)
        uv = D.lab(w, h * 0.75, p)
        mb = MB(); fm = cmat("#E8F0F4", 0.1)
        box_uv(mb, (w, d, h * 0.75), lm, uv, fm, back_uv=True)
        lq, cp = cmat(liquid, 0.1), cmat(cap, 0.4)
        for ix in range(3):
            for iy in range(2):
                x, y = -w / 3 + w / 3 * ix, -d / 4 + d / 2 * iy
                mb.lathe([(0.044, h * 0.75), (0.02, h * 0.91), (0.015, h * 0.93), (0.015, h)], lq, seg=5 if REAL else 6,
                         mats=[lq, lq, cp], matrix=Tr(x, y, 0))
        return mk(D, key, mb, (w, d, h), band, lod=(uv, "#E8F0F4"))
    for nm, cap in (("still", "#3F9A3A"), ("medium", "#6CB4E4"), ("classic", "#C8102E")):
        sixpack(f"get_wasser_{nm}", "#DCEBF5", "#FFFFFF", cap, "QUELLGRUND", wave="#1C63B7")
    sixpack("get_cola", "#2A1408", "#C8102E", "#C8102E", "STREAM", "#FFFFFF", band="#C8102E")
    sixpack("get_limo", "#F28C1E", "#F28C1E", "#F28C1E", "STREAM", "#FFFFFF", band="#F28C1E")
    sixpack("get_sekt_af", "#1E3A1E", "#2A5A2A", "#C9A24A", "ALKOHOLFREI", "#C9A24A", band="#2A5A2A")
    def dosen_tray(key, col, txt, txtcol, band, top_col="#C8CCD0"):
        w, d, h = 0.40, 0.27, 0.12
        def side(cv):
            cv.a[:] = _rgba(col)
            for k in range(6):
                R(cv, k / 6 + 0.005, 0.0, (k + 1) / 6 - 0.005, 0.96, col)
                R(cv, k / 6 + 0.005, 0.96, (k + 1) / 6 - 0.005, 1.0, "#C8CCD0")
            bake_texts(cv, [(txt, cv.W / 2, cv.H * 0.5, cv.W * 0.8, cv.H * 0.3, txtcol)])
        def top(cv):
            cv.a[:] = _rgba("#9AA0A6")
            for ix in range(6):
                for iy in range(4):
                    C(cv, (ix + 0.5) / 6, (iy + 0.5) / 4, 0.105, top_col); C(cv, (ix + 0.5) / 6, (iy + 0.5) / 4, 0.03, "#7A8088")
        uv = D.lab(w, h, side); tuv = D.lab(w, d, top)
        mb = MB(); box_uv(mb, (w, d, h), lm, uv, cmat(col, 0.3), top_uv=tuv, back_uv=True)
        return mk(D, key, mb, (w, d, h), band)
    dosen_tray("get_cola_dosen", "#C8102E", "STREAM", "#FFFFFF", "#C8102E")
    dosen_tray("get_bier_dosen", "#FFFFFF", "KRONENKARL", "#B01E23", "#B01E23")
    def kasten():
        w, d, h = 0.40, 0.30, 0.27
        def side(cv):
            cv.a[:] = _rgba("#B01E23"); R(cv, 0.35, 0.7, 0.65, 0.9, "#8A1218")
            PG(cv, [(0.4, 0.35), (0.45, 0.55), (0.5, 0.4), (0.55, 0.55), (0.6, 0.35)], "#FFFFFF")
            bake_texts(cv, [("KRONENKARL", cv.W / 2, cv.H * 0.18, cv.W * 0.8, cv.H * 0.12, "#FFFFFF")])
        def top(cv):
            cv.a[:] = _rgba("#3A0A0A")
            for ix in range(5):
                for iy in range(4):
                    C(cv, (ix + 0.5) / 5, (iy + 0.5) / 4, 0.09, "#5A3A1A"); C(cv, (ix + 0.5) / 5, (iy + 0.5) / 4, 0.06, "#C9A24A")
        uv = D.lab(w, h, side); tuv = D.lab(w, d, top)
        mb = MB(); box_uv(mb, (w, d, h), lm, uv, cmat("#B01E23", 0.4), top_uv=tuv, back_uv=True)
        return mk(D, "get_bier_kasten", mb, (w, d, h), "#B01E23")
    kasten()
    def sekt_karton(key, col, txt, band):
        P_box(D, key, 27, 18, 32, pk(col, "PERLWERK", "#C9A24A", txt, "#FFFFFF",
                                     pic=lambda cv: [R(cv, 0.15 + 0.25 * k, 0.12, 0.22 + 0.25 * k, 0.5, "#C9A24A") for k in range(3)],
                                     bpos=0.82, npos=0.64, bh=0.1, nh=0.07), body=col, band=band)
    sekt_karton("get_sekt", "#151515", "Sekt trocken", "#C9A24A")
    for nm, pic in (("Orangensaft", lambda cv: C(cv, 0.5, 0.42, 0.25, "#F28C1E")),
                    ("Multivitamin", lambda cv: (C(cv, 0.35, 0.42, 0.15, "#F28C1E"), C(cv, 0.6, 0.45, 0.14, "#D52B1E"), C(cv, 0.5, 0.3, 0.12, "#F2C200")))):
        def extra(mb, w, d, h):
            mb.cyl(0.013, 0.02, (0, -0.012, h + 0.01), cmat("#F28C1E", 0.4), seg=8)
        P_box(D, f"get_saft_{nm[:6].lower()}", 7, 7, 21, pk("#FFFFFF", "RIO D'ARGENTO", "#8A9096", nm, "#F28C1E",
                                                             bands=((0.0, 0.1, "#B9BEC3"),), pic=pic, bpos=0.85, npos=0.15, bh=0.06, nh=0.05),
              body="#F4F4F2", band="#B9BEC3", extra=extra)
    def energy():
        uv = D.lab(math.pi * 0.0265, 0.12, pk("#B9BEC3", None, name="ENERGY", ncol="#1F5AA6",
                                                pic=lambda cv: PG(cv, [(0.5, 0.9), (0.35, 0.5), (0.5, 0.5), (0.4, 0.1), (0.65, 0.55), (0.5, 0.55)], "#1F5AA6"),
                                                npos=0.2, nh=0.12))
        mb = MB(); al = cmat("#B9BEC3", 0.3, 1.0)
        for ix in range(2):
            for iy in range(2):
                mb.lathe([(0.0265, 0), (0.0265, 0.01), (0.0265, 0.125), (0.0265, 0.134)], al, seg=8, uv=uv, uv_rows=(1, 2),
                         mats=[al, D.lm, al], matrix=Tr(-0.027 + 0.054 * ix, -0.027 + 0.054 * iy, 0))
        mb.box((0.11, 0.11, 0.02), (0, 0, 0.125), cmat("#2B2E33", 0.6))
        return mk(D, "get_energy", mb, (0.108, 0.108, 0.134), "#1F5AA6", lod=(None, "#B9BEC3"))
    energy()
    P_lathe(D, "get_sirup", [(3.4, 0), (3.5, 1), (3.5, 5), (3.5, 17), (1.5, 22), (1.6, 25)],
            pk("#FFFFFF", None, name="Sirup Himbeere", ncol="#B0203A", pic=lambda cv: C(cv, 0.5, 0.55, 0.2, "#B0203A"), npos=0.15, nh=0.1),
            [cmat("#8A1020", 0.1, alpha=0.85), cmat("#8A1020", 0.1, alpha=0.85), "LAB", cmat("#8A1020", 0.1, alpha=0.85), "#151515"],
            (2, 3), 7, 25, band="#B0203A", lod_body="#8A1020")
    shelf = [["get_sirup"], {"sorts": ["get_energy"], "stack": 2}, ["get_saft_orange", "get_saft_multiv"],
             ["get_saft_multiv", "get_saft_orange"], ["get_saft_orange"]]
    beer = "get_bier_kasten"
    if REAL:     # Teil 4: PET mit Taille, Direktsaft-Karton, Orangennektar, Pils 6er-PET statt Kasten
        real_drinks(D)
        shelf[2] = ["get_saft_orange", "get_nektar"]
        beer = "get_pils"
    for F in SLOTS["D1O"][0:3]:
        gondola_fill(D, F, shelf)
    W_ = (["get_wasser_still"] * 3 + ["get_wasser_medium"] * 3 + ["get_wasser_classic"] * 3 + ["get_cola", "get_cola", "get_limo", "get_limo"]
          + ["get_bier_dosen"] * 2 + [beer] * 2)
    O_ = (["get_sekt"] * 4 + ["get_sekt_af"] + ["get_cola_dosen"] * 2 + ["get_saft_orange", "get_saft_multiv", "get_saft_orange"]
          + ["get_wasser_still", "get_wasser_medium", "get_wasser_classic", "get_wasser_still", "get_wasser_medium",
             "get_wasser_still", "get_wasser_classic"])
    for Mp, key in zip(SLOTS["PALLETS_W"], W_):
        pallet_fill(D, Mp, key, -1, height=1.08 if key != "get_bier_kasten" else 1.08)
    for Mp, key in zip(SLOTS["PALLETS_O"], O_):
        if key.startswith("get_saft"):
            pallet_fill(D, Mp, key, 1, height=0.84)
        else:
            pallet_fill(D, Mp, key, 1, height=1.08)

# =============================================================== 13. Wein
def build_wine(D):
    def karton(key, land, col, glass, capsule, bh=30.0):
        w, d, h = 0.25, 0.17, 0.31
        def p(cv):
            cv.a[:] = _rgba("#C29A6A"); R(cv, 0.06, 0.1, 0.94, 0.9, "#D2AE7E")
            bake_texts(cv, [(land[0], cv.W / 2, cv.H * 0.64, cv.W * 0.8, cv.H * 0.18, col),
                            (land[1], cv.W / 2, cv.H * 0.36, cv.W * 0.8, cv.H * 0.12, col),
                            (land[2], cv.W / 2, cv.H * 0.16, cv.W * 0.8, cv.H * 0.07, "#3A2A1A")])
        uv = D.lab(w, h, p)
        mb = MB(); kb = cmat("#C29A6A", 0.85)
        box_uv(mb, (w, d, h), D.lm, uv, kb, open_top=True, back_uv=True)
        gm, cm_ = cmat(glass, 0.1), cmat(capsule, 0.4)
        for ix in range(3):
            for iy in range(2):
                x, y = -0.08 + 0.08 * ix, -0.04 + 0.08 * iy
                mb.lathe([(0.03, 0.20), (0.014, 0.25), (0.0145, bh / 100 - 0.03), (0.0145, bh / 100)], gm, seg=6,
                         mats=[gm, gm, cm_], matrix=Tr(x, y, 0))
        return mk(D, key, mb, (w, d, max(h, bh / 100)), col)
    karton("wei_solanero", ("SPANIEN", "ROTWEIN", "SOLANERO Tinto"), "#7A1020", "#1E3A1E", "#B0203A")
    karton("wei_riva", ("ITALIEN", "WEISSWEIN", "RIVA BIANCA"), "#2F7D32", "#9AB86A", "#F4F4F2")
    karton("wei_rheinstufe", ("DEUTSCHLAND", "RIESLING", "RHEINSTUFE"), "#1F4E9E", "#6B4A1E", "#C9A24A", bh=33.0)
    def gw(cv):
        cv.a[:] = _rgba("#5A0F1A")
        for k in range(5):
            S(cv, 0.15 + 0.18 * k, 0.8, 0.07, "#C9A24A")
        bake_texts(cv, [("Glühwein", cv.W / 2, cv.H * 0.45, cv.W * 0.8, cv.H * 0.2, "#FFFFFF")])
    P_lathe(D, "wei_gluehwein", [(3.6, 0), (4.0, 1), (4.0, 6), (4.0, 18), (1.6, 23), (1.4, 28)], pk_sticker(gw),
            ["#3A0A10", "#3A0A10", "LAB", "#3A0A10", "#3A0A10"], (2, 3), 8, 28, band="#5A0F1A", lod_body="#3A0A10")
    for Wr, key in zip(SLOTS["WINE"], ("wei_solanero", "wei_riva", "wei_rheinstufe")):
        for (z, sl) in wine_levels():
            Fl = Wr @ Tr(0, 0, z + 0.01) @ Rx(sl)
            for ix in (-0.42, 0.0, 0.42):
                for y in (-0.15, 0.13):
                    D.put(key, Fl @ Tr(ix + D.rnd.uniform(-0.01, 0.01), y, 0) @ Rz(D.rnd.uniform(-2, 2)))
    Wr = SLOTS["WINE"][2]
    for k in range(4):
        D.put("wei_gluehwein", Wr @ Tr(-0.45 + 0.3 * k, 0.1, 1.6))

# =============================================================== 14.-16. Fisch, Fleisch, Wurst (Kuehlwand mit Tueren)
def cooler_fill(D, F, plan, levels=CZ, depth=0.93, clear=0.31, top_clear=0.24, x0=-1.19, x1=1.19):
    for i, z in enumerate(levels):
        if i >= len(plan) or not plan[i]:
            continue
        p = plan[i] if isinstance(plan[i], dict) else {"sorts": plan[i]}
        cl = clear if i + 1 < len(levels) else top_clear
        fill_level(D, F, z, depth, cl, p["sorts"], x0, x1, tray=p.get("tray", False), stack=p.get("stack", 1),
                   y0=0.11, gapx=0.012, aktion=p.get("aktion", False))

def meat_pic(base, spots=None, seed=1, label="#FFFFFF", lab_txt=None, txtcol="#C8102E", brand=None, bcol="#C8102E",
             fat=None, pieces=None):
    def p(cv):
        cv.a[:] = _rgba("#E8E8E8")
        R(cv, 0.04, 0.06, 0.96, 0.94, base)
        if pieces:
            for k, (x, y, rx, ry, c) in enumerate(pieces):
                E(cv, x, y, rx, ry, c)
        if spots:
            B(cv, 0.5, 0.5, 0.42, 0.38, 40, spots, 0.02, 0.05, seed)
        if fat:
            for k in range(5):
                PL(cv, [(0.1, 0.2 + 0.15 * k), (0.9, 0.25 + 0.15 * k)], 0.012, fat)
        R(cv, 0.55, 0.62, 0.98, 0.96, label)
        t = []
        if brand:
            t.append((brand, cv.W * 0.765, cv.H * 0.86, cv.W * 0.4, cv.H * 0.1, bcol))
        if lab_txt:
            t.append((lab_txt, cv.W * 0.765, cv.H * 0.72, cv.W * 0.4, cv.H * 0.08, txtcol))
        bake_texts(cv, t)
    return p

def build_fish(D):
    P_tray(D, "fis_raeucherlachs", 25, 16, 1.5, meat_pic("#F08A4B", fat="#FBE0C8", label="#0F2E5C", brand="GOLDEN MAREA",
                                                          bcol="#D4A830", lab_txt="Räucherlachs", txtcol="#FFFFFF"),
           tray_hex="#D4A830", band="#0F2E5C")
    P_tray(D, "fis_lachsfilet", 20, 14, 4, meat_pic("#F2F2F2", pieces=[(0.3, 0.45, 0.2, 0.3, "#F29A7A"), (0.7, 0.4, 0.2, 0.28, "#F2A080")],
                                                     label="#0F2E5C", brand="GOLDEN MAREA", bcol="#D4A830", lab_txt="Lachsfilet",
                                                     txtcol="#FFFFFF"), band="#0F2E5C")
    P_tray(D, "fis_matjes", 15, 11, 5, meat_pic("#FFFFFF", pieces=[(0.4, 0.4, 0.3, 0.15, "#B8B8C0"), (0.45, 0.6, 0.3, 0.12, "#A8A8B4")],
                                                 label="#1F5AA6", brand="MÖWENKLIFF", bcol="#FFFFFF", lab_txt="Matjesfilets",
                                                 txtcol="#FFFFFF"), band="#1F5AA6")
    P_cyl(D, "fis_heringssalat", 11, 8, pk("#1F5AA6", "MÖWENKLIFF", "#FFFFFF", "Heringssalat", "#FFFFFF",
                                            pic=lambda cv: B(cv, 0.5, 0.45, 0.3, 0.12, 15, ["#D8506A", "#E88090"], 0.05, 0.07, 2), bh=0.18, nh=0.14),
          body="#FFFFFF", top="#1F5AA6", band="#1F5AA6", lab=(0.1, 0.9))
    P_tray(D, "fis_garnelen", 16, 11, 3, meat_pic("#F4F4F4", spots=["#F29A6A", "#F2B090"], seed=4, label="#0F2E5C",
                                                   brand="GOLDEN MAREA", bcol="#D4A830", lab_txt="Garnelen", txtcol="#FFFFFF"),
           band="#0F2E5C")
    if REAL:
        real_fish(D)
    cooler_fill(D, SLOTS["FISH"][0], [{"sorts": ["fis_raeucherlachs"], "stack": 8}, {"sorts": ["fis_lachsfilet"], "stack": 2},
                                      {"sorts": ["fis_matjes"], "stack": 2}, {"sorts": ["fis_heringssalat"]},
                                      {"sorts": ["fis_garnelen"], "stack": 3}])

def build_meat(D):
    def fl(key, w, d, h, base, txt, **kw):
        P_tray(D, key, w, d, h, meat_pic(base, brand="MEIN FLEISCHERHOF", lab_txt=txt, **kw), band="#C8102E")
    fl("fle_hack", 20, 14, 4, "#C45A5A", "Hackfleisch gemischt", spots=["#B04848", "#D87070", "#E8A0A0"])
    fl("fle_schnitzel", 24, 17, 3, "#F0F0F0", "Schweineschnitzel",
       pieces=[(0.28, 0.5, 0.2, 0.3, "#E3A1A1"), (0.52, 0.45, 0.18, 0.3, "#E0989A"), (0.76, 0.35, 0.18, 0.22, "#E3A1A1")])
    P_tray(D, "fle_steak", 20, 14, 3, meat_pic("#151515", pieces=[(0.32, 0.45, 0.22, 0.3, "#8E2B2B"), (0.68, 0.45, 0.22, 0.3, "#8A2828")],
                                                brand="MEIN FLEISCHERHOF", lab_txt="Rinderhüftsteak"), tray_hex="#151515", band="#C8102E")
    def fondue(cv):
        cv.a[:] = _rgba("#F2F2F2")
        for (x0, y0, c) in ((0.04, 0.06, "#B03030"), (0.5, 0.06, "#E3A1A1"), (0.04, 0.5, "#F2D0B8"), (0.5, 0.5, "#C04040")):
            R(cv, x0, y0, x0 + 0.44, y0 + 0.42, c)
            B(cv, x0 + 0.22, y0 + 0.21, 0.16, 0.15, 10, [c, "#FFFFFF"], 0.04, 0.06, int(x0 * 10 + y0 * 5))
        B(cv, 0.5, 0.5, 0.4, 0.4, 10, ["#3F8A2A"], 0.01, 0.02, 9)
        R(cv, 0.3, 0.86, 0.7, 0.98, "#151515")
        bake_texts(cv, [("FONDUE", cv.W / 2, cv.H * 0.92, cv.W * 0.35, cv.H * 0.08, "#FFFFFF")])
    P_tray(D, "fle_fondue", 30, 22, 4, fondue, band="#C8102E")
    def raclette(cv):
        cv.a[:] = _rgba("#F2F2F2")
        for k in range(9):
            E(cv, 0.15 + 0.09 * k, 0.45, 0.1, 0.3, "#E89A9A" if k % 2 else "#C04848")
        R(cv, 0.3, 0.84, 0.7, 0.98, "#151515")
        bake_texts(cv, [("RACLETTE", cv.W / 2, cv.H * 0.91, cv.W * 0.36, cv.H * 0.09, "#FFFFFF")])
    P_tray(D, "fle_raclette", 30, 22, 4, raclette, band="#C8102E")
    P_tray(D, "fle_haehnchen", 26, 18, 5, meat_pic("#F4F4F4", pieces=[(0.3, 0.45, 0.22, 0.32, "#F0C6B6"), (0.7, 0.42, 0.22, 0.32, "#F2CABA")],
                                                    label="#F2C200", brand="HOFGEFLÜGEL", bcol="#FFFFFF", lab_txt="Hähnchenbrustfilet",
                                                    txtcol="#6B4A1E"), band="#F2C200")
    P_tray(D, "fle_veggie", 18, 12, 4, meat_pic("#7A5A3A", spots=["#6B4A2A", "#8A6A4A"], label="#3F9A3A",
                                                 brand="MEIN GRÜNER TAG", bcol="#FFFFFF", lab_txt="Veggie-Hack", txtcol="#FFFFFF"),
           band="#3F9A3A")
    plans = [[{"sorts": ["fle_haehnchen"], "stack": 2}] * 5,
             [{"sorts": ["fle_hack"], "stack": 2}, {"sorts": ["fle_hack"], "stack": 2}, {"sorts": ["fle_schnitzel"], "stack": 2},
              {"sorts": ["fle_hack", "fle_schnitzel"], "stack": 2}, {"sorts": ["fle_schnitzel"], "stack": 2}],
             [{"sorts": ["fle_fondue", "fle_raclette"], "stack": 2}] * 5,
             [{"sorts": ["fle_steak"], "stack": 2}, {"sorts": ["fle_steak"], "stack": 2}, {"sorts": ["fle_veggie"], "stack": 2},
              {"sorts": ["fle_veggie", "fle_steak"], "stack": 2}, {"sorts": ["fle_veggie"], "stack": 2}]]
    if REAL:     # Teil 4: GRUENGUT Bio-Hack im Drahtkorb-Einsatz (Modul 2)
        real_meat_sausage(D, "fle")
        plans[1][3] = {"sorts": ["fle_bio_hack", "fle_hack"], "stack": 2}
    for F, plan in zip(SLOTS["MEAT"], plans):
        cooler_fill(D, F, plan)

def build_sausage(D):
    def wurst(key, base, txt, spots=None, pieces=None, w=20, d=13, h=1.5, label="#2F5E2B"):
        P_tray(D, key, w, d, h, meat_pic(base, spots=spots, pieces=pieces, label=label, brand="GUT VIER LINDEN",
                                         bcol="#FFFFFF", lab_txt=txt, txtcol="#FFFFFF"), band="#2F5E2B")
    wurst("wur_salami", "#B02A2A", "Salami", spots=["#F2E0D0", "#C84040"])
    wurst("wur_schinken", "#F0B0B0", "Kochschinken", pieces=[(0.3, 0.5, 0.25, 0.35, "#F4BCBC"), (0.55, 0.45, 0.25, 0.35, "#EBA6A6")])
    wurst("wur_wiener", "#F2F2F2", "Wiener Würstchen", pieces=[(0.08 + 0.075 * k, 0.45, 0.03, 0.38, "#C46A3A") for k in range(8)],
          w=22, d=10, h=3)
    wurst("wur_leberwurst", "#E8D8C0", "Leberwurst", w=9, d=7, h=4)
    mb = MB(); mb.torus(0.05, 0.02, (0, 0, 0.02), cmat("#B01E23", 0.35), seg=10, rseg=4)
    mb.box((0.02, 0.015, 0.03), (0.07, 0, 0.02), cmat("#C9A24A", 0.3, 1.0))
    mk(D, "wur_fleischwurst", mb, (0.14, 0.14, 0.04), "#B01E23", lod=(None, "#B01E23"))
    P_pillow(D, "wur_minisalami", 15, 4, 20, pk("#FFFFFF", "GUT VIER LINDEN", "#2F5E2B", "Mini-Salamis", "#B01E23",
                                                 bands=((0.0, 0.2, "#B01E23"),), pic=lambda cv: B(cv, 0.5, 0.5, 0.3, 0.2, 6, ["#8A2020"], 0.08, 0.1, 3),
                                                 bh=0.08, nh=0.08, bpos=0.86, npos=0.3), "#FFFFFF", band="#B01E23")
    P_tray(D, "wur_antipasti", 22, 15, 2, meat_pic("#151515", pieces=[(0.2 + 0.12 * k, 0.45, 0.1, 0.3, ("#B02A2A", "#7A1818")[k % 2]) for k in range(6)],
                                                   label="#151515", brand="Antipasti", bcol="#C9A24A", lab_txt="Party-Platte",
                                                   txtcol="#FFFFFF"), tray_hex="#151515", band="#151515")
    plans = [[{"sorts": ["wur_salami"], "stack": 4}, {"sorts": ["wur_salami"], "stack": 4}, {"sorts": ["wur_schinken"], "stack": 4},
              {"sorts": ["wur_salami", "wur_schinken"], "stack": 4}, {"sorts": ["wur_schinken"], "stack": 4}]] * 2
    plans += [[{"sorts": ["wur_wiener"], "stack": 3}] * 5, [{"sorts": ["wur_leberwurst"], "stack": 2 if REAL else 3}] * 5,
              [{"sorts": ["wur_fleischwurst"], "stack": 2}, {"sorts": ["wur_fleischwurst"], "stack": 2}, ["wur_minisalami"],
               ["wur_minisalami"], {"sorts": ["wur_fleischwurst"], "stack": 2}],
              [{"sorts": ["wur_antipasti"], "stack": 4}] * 5]
    if REAL:     # Teil 4: Wiener im gruenen Display-Karton mit rotem Aktionsschild, GRUENGUT Lyoner in Modul 1-2
        real_meat_sausage(D, "wur")
        lyo = {"sorts": ["wur_bio_lyoner"], "stack": 4}
        plans[0] = [plans[0][0], plans[0][1], lyo, plans[0][2], plans[0][4]]
        plans[1] = [plans[1][0], lyo, plans[1][2], plans[1][3], lyo]
        plans[2] = [{"sorts": ["wur_wiener"], "stack": 2, "aktion": True}] * 5
    for F, plan in zip(SLOTS["WURST"], plans):
        cooler_fill(D, F, plan)

# =============================================================== 17. Kaese & Milch
def build_dairy(D):
    lm = D.lm
    def milch(key, band_col, txt):
        w, d, h = 0.07, 0.07, 0.17
        def p(cv):
            cv.a[:] = _rgba("#FFFFFF"); R(cv, 0, 0.62, 1, 0.75, band_col)
            E(cv, 0.5, 0.35, 0.3, 0.14, "#1F5FB0"); R(cv, 0.3, 0.15, 0.35, 0.3, "#1F5FB0"); R(cv, 0.65, 0.15, 0.7, 0.3, "#1F5FB0")
            bake_texts(cv, [("MILVANO", cv.W / 2, cv.H * 0.88, cv.W * 0.9, cv.H * 0.09, "#1F5FB0"),
                            (txt, cv.W / 2, cv.H * 0.685, cv.W * 0.9, cv.H * 0.07, "#FFFFFF")])
        uv = D.lab(w, h, p)
        mb = MB(); wm = cmat("#FFFFFF", 0.4)
        box_uv(mb, (w, d, h), lm, uv, wm, back_uv=True, open_top=True)
        mb.poly([(-w / 2, -d / 2, h), (w / 2, -d / 2, h), (w / 2, 0, h + 0.03), (-w / 2, 0, h + 0.03)], [(0, 1, 2, 3)], wm)
        mb.poly([(w / 2, d / 2, h), (-w / 2, d / 2, h), (-w / 2, 0, h + 0.03), (w / 2, 0, h + 0.03)], [(0, 1, 2, 3)], wm)
        mb.poly([(-w / 2, -d / 2, h), (-w / 2, 0, h + 0.03), (-w / 2, d / 2, h)], [(0, 1, 2)], wm)
        mb.poly([(w / 2, -d / 2, h), (w / 2, d / 2, h), (w / 2, 0, h + 0.03)], [(0, 1, 2)], wm)
        mb.cyl(0.013, 0.015, (0, -0.017, h + 0.022), cmat(band_col, 0.4), seg=8, matrix=None)
        return mk(D, key, mb, (w, d, 0.20), "#1F5FB0", lod=(uv, "#FFFFFF"))
    milch("kae_milch", "#1F5FB0", "Frische Vollmilch")
    milch("kae_milch_fettarm", "#6CB4E4", "Fettarme Milch")
    for nm, col in (("Erdbeere", "#D2281E"), ("Pfirsich", "#F29A3A"), ("Heidelbeere", "#5A3A8A")):
        P_cyl(D, f"kae_joghurt_{nm.lower()}", 10, 9, pk("#FFFFFF", "MILVANO", "#1F5FB0", nm, col,
                                                         pic=lambda cv, col=col: C(cv, 0.5, 0.45, 0.17, col), bh=0.16, nh=0.14),
              body="#FFFFFF", top="#E8E8E8", band="#1F5FB0", lid="#C8CCD0", lid_h=0.3)
    P_cyl(D, "kae_quark", 11, 7, pk("#FFFFFF", "MILVANO", "#1F5FB0", "Speisequark", "#1F5FB0", bh=0.2, nh=0.18),
          body="#FFFFFF", top="#1F5FB0", band="#1F5FB0", lid="#1F5FB0", lid_h=0.4)
    P_box(D, "kae_butter", 12, 6, 3.5, pk("#F2C94C", "MILVANO", "#1F5FB0", "Markenbutter", "#1F5FB0", bpos=0.65, npos=0.3, bh=0.22, nh=0.16),
          body="#F2C94C", lying=True, band="#1F5FB0")
    P_box(D, "kae_sahne", 7, 5, 9, pk("#FFFFFF", "MILVANO", "#1F5FB0", "Schlagsahne", "#C8102E", bh=0.12, nh=0.1, bpos=0.8, npos=0.3),
          body="#FFFFFF", band="#1F5FB0")
    def kaese(key, base, txt, pic=None):
        def p(cv):
            cv.a[:] = _rgba(base); R(cv, 0, 0.72, 1, 0.9, "#152A5A")
            if pic:
                pic(cv)
            else:
                for k in range(3):
                    R(cv, 0.12 + 0.06 * k, 0.12 + 0.05 * k, 0.6 + 0.06 * k, 0.55 + 0.05 * k, "#F7D878")
            bake_texts(cv, [("KÄSEGLOCKE", cv.W / 2, cv.H * 0.81, cv.W * 0.6, cv.H * 0.1, "#F7C948"),
                            (txt, cv.W * 0.75, cv.H * 0.3, cv.W * 0.45, cv.H * 0.09, "#152A5A")])
        P_tray(D, key, 18, 12, 2, p, tray_hex=base, band="#152A5A")
    kaese("kae_gouda", "#F7C948", "Gouda")
    kaese("kae_raclette", "#F2A830", "Raclette", pic=lambda cv: (E(cv, 0.3, 0.35, 0.2, 0.12, "#555555"), E(cv, 0.3, 0.38, 0.16, 0.08, "#F7D878")))
    def camembert(cv):
        cv.a[:] = _rgba("#FFFFFF"); C(cv, 0.5, 0.5, 0.48, "#3F8A2A"); C(cv, 0.5, 0.5, 0.4, "#FFFFFF")
        bake_texts(cv, [("Camembert", cv.W / 2, cv.H * 0.5, cv.W * 0.7, cv.H * 0.14, "#3F8A2A")])
    tuv = D.lab(0.11, 0.11, camembert)
    mb = MB(); mb.cyl(0.055, 0.03, (0, 0, 0.015), cmat("#FFFFFF", 0.5), seg=12)
    mb.quad_uv([(-0.054, -0.054, 0.0305), (0.054, -0.054, 0.0305), (0.054, 0.054, 0.0305), (-0.054, 0.054, 0.0305)], tuv, lm)
    mk(D, "kae_camembert", mb, (0.11, 0.11, 0.03), "#3F8A2A")
    def keil(cv):
        cv.a[:] = _rgba("#151515"); R(cv, 0.2, 0.3, 0.8, 0.7, "#C9A24A")
        bake_texts(cv, [("Bergkäse", cv.W / 2, cv.H * 0.5, cv.W * 0.5, cv.H * 0.25, "#151515")])
    uv = D.lab(0.12, 0.05, keil)
    mb = MB(); bk = cmat("#151515", 0.3)
    v = [(-0.06, -0.035, 0), (0.06, -0.035, 0), (0.06, 0.035, 0), (-0.06, 0.035, 0), (-0.06, -0.035, 0.05), (-0.06, 0.035, 0.05)]
    mb.poly_uv([v[0], v[1], v[4]], [(uv[0], uv[1]), (uv[2], uv[1]), (uv[0], uv[3])], lm)
    mb.poly(v, [(3, 2, 1, 0), (1, 2, 5, 4), (3, 0, 4, 5), (2, 3, 5)], bk)
    mk(D, "kae_premium", mb, (0.12, 0.07, 0.05), "#C9A24A")
    def eier(cv):
        cv.a[:] = _rgba("#A8A49A")
        for k in range(5):
            C(cv, 0.1 + 0.2 * k, 0.3, 0.12, "#B8B4AA")
        R(cv, 0.25, 0.5, 0.75, 0.95, "#FFFFFF"); R(cv, 0.25, 0.5, 0.75, 0.6, "#2F5E2B")
        bake_texts(cv, [("GUT VIER LINDEN", cv.W / 2, cv.H * 0.82, cv.W * 0.45, cv.H * 0.1, "#2F5E2B"),
                        ("10 Eier", cv.W / 2, cv.H * 0.68, cv.W * 0.3, cv.H * 0.08, "#2F5E2B")])
    P_box(D, "kae_eier", 24, 11, 7, eier, body="#A8A49A", lying=True, band="#2F5E2B")
    plans = [[{"sorts": ["kae_milch"], "stack": 1}, {"sorts": ["kae_milch_fettarm"]}, {"sorts": ["kae_milch"]},
              {"sorts": ["kae_milch_fettarm"]}, {"sorts": ["kae_milch"]}],
             [{"sorts": ["kae_joghurt_erdbeere", "kae_joghurt_pfirsich", "kae_joghurt_heidelbeere"], "stack": 2},
              {"sorts": ["kae_quark"], "stack": 3}, {"sorts": ["kae_joghurt_pfirsich", "kae_joghurt_heidelbeere"], "stack": 2},
              {"sorts": ["kae_sahne"], "stack": 2}, {"sorts": ["kae_quark", "kae_sahne"], "stack": 2}],
             [{"sorts": ["kae_butter"], "stack": 5}, {"sorts": ["kae_gouda"], "stack": 6}, {"sorts": ["kae_raclette"], "stack": 8},
              {"sorts": ["kae_raclette"], "stack": 8}, {"sorts": ["kae_camembert", "kae_raclette"], "stack": 4}]]
    brie = []
    if REAL:     # Teil 4: Milch nach Foto, je Boden 1/3 GRUENGUT, H-Milch unten, Creme fraiche z 1.35 (Modul 2)
        real_dairy(D)
        g = ("kae_bio_milch", 1)
        plans[0] = [{"sorts": [("kae_hmilch", 2), g]}, {"sorts": [("kae_milch", 2), g]},
                    {"sorts": [("kae_milch_fettarm", 2), g]}, {"sorts": [("kae_milch", 2), g]},
                    {"sorts": [("kae_milch_fettarm", 2), g]}]
        plans[1] = [{"sorts": ["kae_joghurt_erdbeere", "kae_joghurt_pfirsich", "kae_joghurt_heidelbeere"], "stack": 2},
                    {"sorts": ["kae_bio_joghurt", "kae_quark"], "stack": 2},
                    {"sorts": ["kae_joghurt_pfirsich", "kae_joghurt_heidelbeere"], "stack": 2},
                    {"sorts": ["kae_cremefraiche"], "stack": 2}, {"sorts": ["kae_sahne"]}]
        brie = ["kae_brie"]
    for F, plan in zip(SLOTS["KM"], plans):
        cooler_fill(D, F, plan)
    F = SLOTS["D3_COOL"][0]
    X0, X1 = -1.81, 1.81
    fill_level(D, F, 0.355, 0.84, 0.18, ["kae_eier"], X0, X1, tray=REAL, stack=2, y0=0.05, clear_front=(0.30, 0.45))
    fill_level(D, F, 0.55, 0.86, 0.31, ["kae_raclette"], X0, X1, tray=False, stack=6, y0=0.33)
    for z in (0.90, 1.25, 1.60):
        fill_level(D, F, z, 0.86, 0.3 if z < 1.6 else 0.24, (brie if z == 0.90 else []) + ["kae_premium"], X0, X1,
                   tray=False, stack=2, y0=0.18, gapx=0.03)

# =============================================================== 18. Tiefkuehl
def build_frozen(D):
    def ay(nm, pic, w, d, h):
        P_box(D, f"tk_{nm.lower()}", w, d, h, pk("#6CB4E4", "ALL YEARS", "#FFFFFF", nm, "#FFFFFF", pic=pic,
                                                  bpos=0.85, npos=0.12, bh=0.12, nh=0.1),
              body="#6CB4E4", lying=True, band="#6CB4E4")
    ay("Erbsen", lambda cv: (B(cv, 0.5, 0.45, 0.32, 0.22, 40, ["#5FA032", "#4E8A28"], 0.04, 0.05, 3), S(cv, 0.12, 0.12, 0.1, "#FFFFFF")), 20, 30, 6)
    ay("Pommes", lambda cv: [R(cv, 0.2 + 0.05 * k, 0.25 + 0.02 * (k % 3), 0.23 + 0.05 * k, 0.6, "#F2C94C") for k in range(12)], 30, 40, 9)
    def pizza(cv):
        cv.a[:] = _rgba("#151515"); C(cv, 0.5, 0.42, 0.36, "#D89A4A"); C(cv, 0.5, 0.42, 0.31, "#C8402E")
        B(cv, 0.5, 0.42, 0.25, 0.25, 12, ["#A01818"], 0.04, 0.05, 2); B(cv, 0.5, 0.42, 0.26, 0.26, 20, ["#F2E0A0"], 0.02, 0.03, 3)
        bake_texts(cv, [("PIZZORRO", cv.W / 2, cv.H * 0.9, cv.W * 0.8, cv.H * 0.1, "#D52B1E"),
                        ("Holzofen Salami", cv.W / 2, cv.H * 0.05, cv.W * 0.7, cv.H * 0.06, "#FFFFFF")])
    P_box(D, "tk_pizza", 30, 4, 30, pizza, body="#151515", band="#D52B1E")
    P_box(D, "tk_pizza_liegend", 30, 30, 4, pizza, body="#151515", lying=True, band="#D52B1E")
    P_box(D, "tk_fischstaebchen", 22, 13, 5, pk("#0F2E5C", "GOLDEN MAREA", "#D4A830", "15 Fischstäbchen", "#FFFFFF",
                                                pic=lambda cv: [R(cv, 0.15 + 0.14 * k, 0.3, 0.27 + 0.14 * k, 0.45, "#E8A040") for k in range(5)],
                                                bh=0.14, nh=0.1), body="#0F2E5C", lying=True, band="#0F2E5C")
    def party(cv):
        cv.a[:] = _rgba("#151515")
        for k in range(8):
            S(cv, 0.08 + 0.12 * k, 0.88, 0.05, "#C9A24A")
        B(cv, 0.5, 0.45, 0.35, 0.2, 14, ["#D89A3B", "#E8B060", "#C87A2A"], 0.06, 0.08, 4)
        bake_texts(cv, [("Party-Snacks 40 St.", cv.W / 2, cv.H * 0.12, cv.W * 0.8, cv.H * 0.1, "#C9A24A")])
    P_box(D, "tk_partysnacks", 30, 20, 6, party, body="#151515", lying=True, band="#C9A24A")
    P_box(D, "tk_vanilleeis", 20, 14, 10, pk("#F4C6D6", "MUCCINO", "#1F5AA6", "Vanille 2 l", "#1F5AA6",
                                             pic=lambda cv: (C(cv, 0.5, 0.45, 0.25, "#F7EBC8"), R(cv, 0, 0, 1, 0.12, "#9AD0F0")), bh=0.14, nh=0.1),
          body="#F4C6D6", band="#E8A4B8", top=pk("#9AD0F0", "MUCCINO", "#E05A8B", bpos=0.5, bh=0.3))
    P_box(D, "tk_stieleis", 18, 12, 5, pk("#9AD0F0", "MUCCINO", "#FFFFFF", "6 Eis am Stiel", "#1F5AA6",
                                          pic=lambda cv: [E(cv, 0.2 + 0.2 * k, 0.45, 0.07, 0.2, "#E8A4B8") for k in range(4)], bh=0.14, nh=0.1),
          body="#9AD0F0", lying=True, band="#E8A4B8")
    P_box(D, "tk_kraeuterbaguette", 32, 10, 5, pk("#FFFFFF", None, name="Kräuterbaguette", ncol="#2F7D32",
                                                  bands=((0.0, 0.2, "#3F9A3A"),), pic=lambda cv: E(cv, 0.5, 0.55, 0.38, 0.18, "#D8A55A"),
                                                  npos=0.88, nh=0.12), body="#FFFFFF", lying=True, band="#3F9A3A")
    def tk_mod(F, sorts_basket, top=None, stand=False):
        for i, z in enumerate(FZ):
            s = sorts_basket if i < 4 else (top or sorts_basket)
            cl = 0.34 if i < 4 else 0.11
            fill_level(D, F, z + 0.008, 0.94, cl, s, -1.17, 1.17, tray=False, stack=3 if not stand else 1, y0=0.12, gapx=0.008)
    Fs = SLOTS["TK"]
    m3, m4, m5 = ["tk_erbsen", "tk_pommes"], ["tk_fischstaebchen"], ["tk_vanilleeis", "tk_stieleis"]
    if REAL:     # Teil 4: Steinofen-Pizza 2er (creme), Pfannengemuese/Seelachs-Beutel mit Raureif, Premium-Eis
        real_frozen(D)
        m3, m4, m5 = m3 + ["tk_pfannengemuese"], m4 + ["tk_seelachs"], m5 + ["tk_premiumeis"]
    tk_mod(Fs[0], ["tk_pizza"], ["tk_pizza_liegend"], stand=True)
    tk_mod(Fs[1], ["tk_partysnacks", "tk_kraeuterbaguette"])
    tk_mod(Fs[2], m3)
    tk_mod(Fs[3], m4)
    tk_mod(Fs[4], m5, ["tk_stieleis"])

# =============================================================== 19./20. Haushalt, Tiernahrung
def build_household(D):
    def rollen(cv):
        cv.a[:] = _rgba("#F4F6F8")
        for k in range(5):
            C(cv, 0.1 + 0.2 * k, 0.25, 0.09, "#FFFFFF"); C(cv, 0.1 + 0.2 * k, 0.25, 0.03, "#C8B89A")
            C(cv, 0.1 + 0.2 * k, 0.7, 0.09, "#FFFFFF"); C(cv, 0.1 + 0.2 * k, 0.7, 0.03, "#C8B89A")
        R(cv, 0.25, 0.4, 0.75, 0.56, "#9ACFEA")
        bake_texts(cv, [("SOFTIVO", cv.W / 2, cv.H * 0.48, cv.W * 0.45, cv.H * 0.1, "#1F5AA6")])
    P_box(D, "hau_toilettenpapier", 40, 20, 25, rollen, body="#F4F6F8", band="#9ACFEA")
    def kueche(cv):
        cv.a[:] = _rgba("#FFFFFF"); B(cv, 0.5, 0.5, 0.5, 0.5, 40, ["#6CB4E4"], 0.02, 0.03, 4)
        R(cv, 0.1, 0.7, 0.9, 0.9, "#FFFFFF")
        bake_texts(cv, [("SOFTIVO", cv.W / 2, cv.H * 0.82, cv.W * 0.6, cv.H * 0.1, "#1F5AA6"),
                        ("4 Küchenrollen", cv.W / 2, cv.H * 0.74, cv.W * 0.6, cv.H * 0.05, "#1F5AA6")])
    P_box(D, "hau_kuechenrolle", 22, 22, 24, kueche, body="#FFFFFF", band="#9ACFEA")
    def handle(mb, w, d, h):
        mb.rod((-0.04, 0, h), (-0.03, 0, h + 0.03), 0.006, cmat("#151515"), seg=4)
        mb.rod((-0.03, 0, h + 0.03), (0.03, 0, h + 0.03), 0.006, cmat("#151515"), seg=4)
        mb.rod((0.03, 0, h + 0.03), (0.04, 0, h), 0.006, cmat("#151515"), seg=4)
    P_box(D, "hau_waschmittel", 20, 9, 26, pk("#1F5AA6", "TANDEX", "#FFFFFF", "Vollwaschmittel 20 WL", "#FFFFFF",
                                              bands=((0.0, 0.25, "#3F9A3A"),), pic=lambda cv: C(cv, 0.5, 0.55, 0.18, "#6CB4E4"),
                                              bh=0.12, nh=0.06, npos=0.12), body="#1F5AA6", band="#1F5AA6", extra=handle)
    def bottle_extra(cap, trig=False):
        def ex(mb, w, d, h):
            mb.cyl(0.012, 0.03, (0, 0, h + 0.015), cmat(cap, 0.4), seg=8)
            if trig:
                mb.box((0.03, 0.06, 0.035), (0, -0.015, h + 0.045), cmat(cap, 0.4))
        return ex
    P_box(D, "hau_spuelmittel", 7, 4, 19, pk("#3F9A3A", "TANDEX", "#FFFFFF", "Spülmittel", "#FFFFFF", bh=0.08, nh=0.07,
                                             pic=lambda cv: C(cv, 0.5, 0.45, 0.2, "#9ADA6A")), body="#3F9A3A", band="#3F9A3A",
          extra=bottle_extra("#2F7D32"))
    P_box(D, "hau_reiniger", 10, 6, 22, pk("#1F5AA6", "TANDEX", "#FFFFFF", "Allzweckreiniger", "#FFFFFF", bh=0.08, nh=0.06,
                                           pic=lambda cv: S(cv, 0.5, 0.45, 0.18, "#9ACFEA")), body="#1F5AA6", band="#1F5AA6",
          extra=bottle_extra("#FFFFFF", trig=True))
    P_box(D, "hau_muellbeutel", 12, 7, 12, pk("#151515", None, name="Müllbeutel 35 l", ncol="#F2C200", bands=((0.6, 0.8, "#F2C200"),),
                                              npos=0.35, nh=0.14), body="#151515", band="#F2C200")
    P_box(D, "hau_alufolie", 30, 5, 5, pk("#C8CCD0", None, name="Alufolie 30 m", ncol="#1F5AA6", bands=((0.0, 0.25, "#1F5AA6"),),
                                          npos=0.6, nh=0.4), body="#C8CCD0", band="#1F5AA6")
    P_box(D, "hau_tuecher", 23, 11, 9, pk("#E8F2FA", "SOFTIVO", "#1F5AA6", "Kosmetiktücher", "#1F5AA6", bh=0.16, nh=0.12,
                                          pic=lambda cv: E(cv, 0.5, 0.92, 0.25, 0.06, "#FFFFFF")), body="#E8F2FA", band="#9ACFEA")
    for i, F in enumerate(SLOTS["D1W"]):
        if i < 3:
            plan = [{"sorts": ["hau_toilettenpapier"], "stack": 1, "tray": False}, ["hau_kuechenrolle"],
                    {"sorts": ["hau_toilettenpapier"], "tray": False}, ["hau_kuechenrolle"], {"sorts": ["hau_toilettenpapier"], "tray": False}]
        elif i < 6:
            plan = [["hau_waschmittel"], ["hau_waschmittel"], ["hau_waschmittel"], ["hau_waschmittel"], ["hau_waschmittel"]]
        else:
            plan = [["hau_reiniger"], ["hau_reiniger"], ["hau_spuelmittel"], ["hau_spuelmittel", "hau_reiniger"], ["hau_spuelmittel"]]
        gondola_fill(D, F, plan)
    for F in SLOTS["C1O"][4:8]:
        gondola_fill(D, F, [["hau_muellbeutel"], {"sorts": ["hau_alufolie"], "stack": 3}, ["hau_tuecher"],
                            ["hau_muellbeutel", "hau_tuecher"], {"sorts": ["hau_alufolie"], "stack": 4}])

def build_pet(D):
    def katze(cv):
        cv.a[:] = _rgba("#6A3A9A")
        C(cv, 0.3, 0.45, 0.2, "#F2F2F2"); PG(cv, [(0.15, 0.55), (0.18, 0.8), (0.27, 0.6)], "#F2F2F2")
        PG(cv, [(0.45, 0.55), (0.42, 0.8), (0.33, 0.6)], "#F2F2F2")
        bake_texts(cv, [("MIAUZO", cv.W * 0.7, cv.H * 0.65, cv.W * 0.5, cv.H * 0.2, "#FFFFFF"),
                        ("4 x 100 g", cv.W * 0.7, cv.H * 0.3, cv.W * 0.4, cv.H * 0.12, "#F2C200")])
    P_box(D, "tie_katze_nass", 21, 15, 3.5, katze, body="#6A3A9A", lying=True, band="#6A3A9A")
    P_box(D, "tie_katze_trocken", 22, 9, 32, pk("#6A3A9A", "MIAUZO", "#FFFFFF", "Trockenfutter 2 kg", "#F2C200",
                                                pic=lambda cv: (C(cv, 0.5, 0.45, 0.22, "#F2F2F2"), B(cv, 0.5, 0.2, 0.3, 0.06, 15, ["#8A5A2B"], 0.03, 0.04, 2)),
                                                bh=0.1, nh=0.06), body="#6A3A9A", band="#6A3A9A")
    P_cyl(D, "tie_hund_dose", 9.9, 11.9, pk("#6B4A2A", "WUFFIO", "#F2C200", "Rind 800 g", "#FFFFFF",
                                             pic=lambda cv: (C(cv, 0.5, 0.48, 0.22, "#C8A070"), E(cv, 0.38, 0.6, 0.06, 0.12, "#8A5A2B"),
                                                             E(cv, 0.62, 0.6, 0.06, 0.12, "#8A5A2B")), bh=0.16, nh=0.12),
          body="#C8CCD0", top="#C8CCD0", metal=1.0, ring=True, band="#6B4A2A", rough=0.3)
    P_box(D, "tie_kauknochen", 15, 3, 25, pk("#E07A1E", "WUFFIO", "#FFFFFF", "Kauknochen", "#6B4A2A",
                                             pic=lambda cv: (E(cv, 0.5, 0.45, 0.3, 0.06, "#F2E3C4"), C(cv, 0.22, 0.45, 0.08, "#F2E3C4"),
                                                             C(cv, 0.78, 0.45, 0.08, "#F2E3C4")), bh=0.1, nh=0.08), body="#E07A1E", band="#6B4A2A")
    for i, F in enumerate(SLOTS["C1O"][2:4]):
        if i == 0:
            gondola_fill(D, F, [{"sorts": ["tie_katze_trocken"], "tray": False}, ["tie_katze_nass"], {"sorts": ["tie_katze_nass"], "stack": 4},
                                {"sorts": ["tie_katze_nass"], "stack": 4}, ["tie_katze_trocken"]])
        else:
            gondola_fill(D, F, [{"sorts": ["tie_hund_dose"], "stack": 2}, ["tie_hund_dose"], ["tie_kauknochen"],
                                ["tie_hund_dose"], ["tie_kauknochen"]])

# =============================================================== 21. Kasse
def build_checkout_goods(D):
    cols = ("#D52B1E", "#1F5AA6", "#3F9A3A", "#F2C200", "#7A4E9A")
    for i, c in enumerate(cols[:4]):
        P_box(D, f"kas_karte_{i}", 8.5, 0.4, 5.4, pk(c, "Geschenkkarte" if i % 2 else "Prepaid", "#FFFFFF", bpos=0.5, bh=0.25),
              body=c, band=c)
    mb = MB(); mb.box((0.055, 0.022, 0.085), (0, 0, 0.0425), cmat("#8E9499", 0.5))
    mb.box((0.055, 0.0225, 0.02), (0, 0, 0.075), cmat("#B9BEC3", 0.4))
    mk(D, "kas_tabak", mb, (0.055, 0.022, 0.085), "#8E9499")
    for Ck in SLOTS["CHECKOUT"]:
        F = Ck["quengel"]
        for i, z in enumerate((0.12, 0.42, 0.72)):
            sorts = (["sue_riegel_erdnuss", "sue_riegel_kokos"], ["sue_kaugummi"], ["sue_choc_mini", "sue_riegel_karamell"])[i]
            fill_level(D, F, z, 0.22, 0.27, sorts, x0=-0.6, x1=0.6, tray=True, stack=3 if i != 1 else 1, y0=0.01,
                       tags=False)
        Fa = Ck["aufsatz"]
        fill_level(D, Fa, 1.405, 0.28, 0.13, ["kas_karte_0", "kas_karte_1", "kas_karte_2", "kas_karte_3"], x0=-0.58, x1=0.58,
                   tray=False, y0=0.02, gapx=0.004, maxrows=3, tags=False)
        for z in (1.56, 1.76):
            fill_level(D, Fa, z, 0.28, 0.17, ["kas_tabak"], x0=-0.58, x1=0.58, tray=False, y0=0.02, gapx=0.004, stack=1,
                       tags=False, maxrows=4)

# =============================================================== Aktionstische: Feuerwerk (Vorlagen wie Pyroaufstellung)
def build_fireworks_promo(D):
    """Silvesterware auf den 9 Aktionstischen. Kartons/Sets wie im Projekt Pyroaufstellung (FW_Box_S/M/L,
    Raketenset, Fontaene), mit gemalten, markenlosen Etiketten."""
    def fwbox(key, dims, body, accent, title, sub):
        w, d, h = dims
        def p(cv):
            cv.a[:] = _rgba(body)
            for k in range(6):
                S(cv, 0.12 + 0.15 * k, 0.82 - 0.1 * (k % 2), 0.08, accent)
            B(cv, 0.5, 0.45, 0.4, 0.2, 30, [accent, "#FFFFFF", "#F2C200"], 0.01, 0.03, len(key))
            R(cv, 0, 0, 1, 0.22, accent)
            bake_texts(cv, [(title, cv.W / 2, cv.H * 0.5, cv.W * 0.85, cv.H * 0.16, "#FFFFFF"),
                            (sub, cv.W / 2, cv.H * 0.11, cv.W * 0.8, cv.H * 0.1, body)])
        uv = D.lab(w, h, p)
        mb = MB()
        box_uv(mb, dims, D.lm, uv, cmat(body, 0.5), back_uv=True)
        mb.box((w + 0.006, d + 0.006, h * 0.12), (0, 0, h * 0.75), cmat(accent, 0.5))
        return mk(D, key, mb, dims, accent)
    fwbox("fw_box_s", (0.25, 0.25, 0.20), "#151515", "#FF2D95", "BATTERIE", "16 Schuss")
    fwbox("fw_box_m_blau", (0.35, 0.35, 0.25), "#1565C0", "#D4A017", "FEUERWERK", "25 Schuss")
    fwbox("fw_box_m_rot", (0.35, 0.35, 0.25), "#D32F2F", "#151515", "BATTERIE", "36 Schuss")
    fwbox("fw_box_l_gold", (0.60, 0.40, 0.35), "#D4A017", "#151515", "VERBUND", "100 Schuss")
    fwbox("fw_box_l_schwarz", (0.60, 0.40, 0.35), "#151515", "#FF2D95", "SORTIMENT", "Familien-Box")
    fwbox("fw_raketen", (0.90, 0.25, 0.12), "#D32F2F", "#D4A017", "RAKETEN-SET", "10 Stück")
    mb = MB(); mb.cyl(0.075, 0.35, (0, 0, 0.175), cmat("#151515", 0.5), seg=12)
    mb.cyl(0.078, 0.03, (0, 0, 0.35), cmat("#D4A017", 0.4), seg=12)
    mb.cyl(0.0785, 0.06, (0, 0, 0.15), cmat("#FF2D95", 0.5), seg=12)
    mk(D, "fw_fontaene", mb, (0.15, 0.15, 0.38), "#D4A017")
    fwbox("fw_wunderkerzen", (0.30, 0.04, 0.08), "#1B2C5A", "#D4A017", "WUNDERKERZEN", "10 Stück")
    rnd = D.rnd
    for Ft in SLOTS["PROMO"]:
        # untere Lage: grosse und mittlere Kartons, obenauf Raketensets, Fontaenen, Kleinkram
        x = -1.15
        while x < 1.1:
            big = rnd.random() < 0.45 and x + 0.6 <= 1.17
            if big:
                key = rnd.choice(("fw_box_l_gold", "fw_box_l_schwarz"))
                for y in (-0.33, 0.13):
                    D.put(key, Ft @ Tr(x + 0.3, y + 0.2, 0.0) @ Rz(rnd.uniform(-3, 3)))
                if rnd.random() < 0.6:
                    D.put("fw_raketen", Ft @ Tr(x + 0.3, -0.1, 0.35) @ Rz(90 + rnd.uniform(-5, 5)))
                x += 0.62
            else:
                key = rnd.choice(("fw_box_m_blau", "fw_box_m_rot"))
                for y in (-0.38, 0.0, 0.38):
                    if rnd.random() < 0.85:
                        D.put(key, Ft @ Tr(x + 0.18, y, 0.0) @ Rz(rnd.uniform(-4, 4)))
                        if rnd.random() < 0.5:
                            D.put("fw_box_s", Ft @ Tr(x + 0.18, y, 0.25) @ Rz(rnd.uniform(-8, 8)))
                x += 0.37
        for k in range(4):
            D.put("fw_fontaene", Ft @ Tr(rnd.uniform(-1.0, 1.0), rnd.choice((-0.48, 0.48)), 0.35 if rnd.random() < 0.3 else 0.0))
        for k in range(3):
            D.put("fw_wunderkerzen", Ft @ Tr(rnd.uniform(-0.9, 0.9), rnd.uniform(-0.3, 0.3), 0.36) @ Rz(rnd.uniform(0, 180)))
    # Haengeschild "SILVESTER" ueber den Aktionstischen B2
    C_ = D.coll
    img = text_image("IMG_Sign_Silvester", 3.0, 0.6, "#151515", [("SILVESTER", 1.5, 0.3, 2.6, 0.34, "#FFFFFF")],
                     extra=lambda cv: [cv.star(0.25 + 2.5 * k, 0.3, 0.14, "#D4A017") for k in (0, 1)])
    sm = image_mat("MAT_NP_Sign_Silvester", img, 0.5, emit=0.3)
    obj("NP_Sign_Silvester", sign_mesh("NP_Sign_Silvester", 3.0, 0.6, 0.03, sm, cmat("#151515")), C_, (9.2, 19.4, 3.3),
        (0, 0, math.radians(90)))
    mb = MB()
    for y in (-1.3, 1.3):
        mb.rod((0, y, 0.3), (0, y, 1.2), 0.003, cmat("#4A4F55", 0.4, 0.8))
    obj("NP_Sign_Silvester_Ropes", mb.mesh("NP_Sign_Silvester_Ropes"), C_, (9.2, 19.4, 3.3))

# =============================================================== TEIL 4: Waren realistischer
# Nach Anleitung "blender-nord-4-produkte-realistisch". Formaenderungen der Waren mit Foto-Vorbild (✓) greifen
# beim Bau der Vorlagen (Schalter REAL), refine_products() macht danach die Nacharbeit an allen Vorlagen:
# Fasen, Material-Rauschen, Etiketten 256/512 px in hoechstens 8 Atlanten, Entsaettigung, AgX-Look.
CHECKED = {  # Abschnitt 4, Zeilen mit ✓ (Etiketten in 512 px)
    "kae_milch", "kae_milch_fettarm", "kae_hmilch", "kae_butter", "kae_sahne", "kae_cremefraiche", "kae_bio_milch",
    "kae_bio_joghurt", "kae_brie", "kae_eier", "wur_wiener", "wur_bio_lyoner", "fle_bio_hack", "fis_lachsfilet",
    "ff_kartoffelsalat", "ff_nudelsalat", "ff_fleischsalat", "tk_pfannengemuese", "tk_pizza", "tk_pizza_liegend",
    "tk_seelachs", "tk_premiumeis", "sue_choc_alpenmilch", "sue_choc_haselnuss", "sue_choc_rahmmandel",
    "sue_mosberg", "sue_pralinen", "sue_schokoduo", "sna_stapelchips_sc", "sna_stapelchips_pap", "sna_ringe",
    "fru_cornflakes", "fru_kaffee_gold", "fru_konfi_erdbeer", "fru_tee_kraeuter", "brt_sandwichtoast",
    "brt_berliner6", "tro_spaghetti", "kon_erbseneintopf", "get_cola", "get_limo", "get_saft_orange", "get_nektar",
    "get_pils"}
EYE_TPL = set()
AKTION_KEYS = {"wur_wiener", "fru_kapseln_lungo", "fru_kapseln_espresso"}
REDUCED_KEYS = {"sue_lebkuchen", "sue_spekulatius", "wei_gluehwein"}
PRINT_TRAY = {"sna_chips_paprika": ("CHIPS", "#C8102E"), "sna_chips_salz": ("CHIPS", "#C8102E"),
              "sna_stapelchips_sc": ("STAPEL-CHIPS", "#C8102E"), "sna_stapelchips_pap": ("STAPEL-CHIPS", "#C8102E"),
              "sna_ringe": ("KARTOFFEL-RINGE", "#C8102E"), "tro_spaghetti": ("SPAGHETTI", "#1F4E9E"),
              "kon_erbseneintopf": ("FLEISCHBÄLLCHENTOPF", "#C8102E"), "sue_butterkeks": ("KEKSE", "#1F4E9E"),
              "sue_schokoduo": ("KEKSE", "#1F4E9E"), "kae_cremefraiche": ("CRÈME FRAÎCHE", "#1B2C5A"),
              "kae_brie": ("BRIE", "#F2C200"), "wur_wiener": ("WIENER WÜRSTCHEN", "#2F7D32")}
TRAY_STYLE = {"fle_bio_hack": "wire", "brt_berliner6": "wood", "kae_eier": None}
STATS = {"tags": 0, "topple": 0, "bevel": 0, "bevel_skip": 0}
PA = None

def tex_node(nt, kind, **inputs):
    n = nt.nodes.new(kind)
    for k, v in inputs.items():
        if k in n.inputs:
            n.inputs[k].default_value = v
        else:
            setattr(n, k, v)
    return n

def add_bump(m, height, strength, dist=0.002):
    nt = m.node_tree; b = bsdf(m)
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = strength; bp.inputs["Distance"].default_value = dist
    nt.links.new(height, bp.inputs["Height"])
    if b.inputs["Normal"].is_linked:
        nt.links.new(b.inputs["Normal"].links[0].from_socket, bp.inputs["Normal"])
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])

def obj_coords(nt):
    return nt.nodes.new("ShaderNodeTexCoord").outputs["Object"]

def pmat(name):
    """Material-Rezepte aus Abschnitt 5 (MAT_P_*). Transmission ist in Eevee bei Folien/Tueren unzuverlaessig,
    deshalb Alpha 'Blended' mit niedriger Roughness (wirkt durchscheinend, im Viewport wie verlangt Alpha Blend)."""
    key = "P_" + name
    if key in M:
        return M[key]
    P = principled
    if name == "Cardboard":
        m = P(key, "#B0855A", 0.85); nt = m.node_tree
        wv = tex_node(nt, "ShaderNodeTexWave", Scale=330.0, wave_type='BANDS', bands_direction='Z')
        nt.links.new(obj_coords(nt), wv.inputs["Vector"])
        nz = tex_node(nt, "ShaderNodeTexNoise", Scale=200.0)
        nt.links.new(obj_coords(nt), nz.inputs["Vector"])
        add_bump(m, _math(nt, 'ADD', _math(nt, 'MULTIPLY', wv.outputs["Fac"], 0.4), nz.outputs["Fac"]), 0.05)
    elif name == "Foil":
        m = P(key, "#F4F6F8", 0.12, alpha=0.10); nt = m.node_tree
        wv = tex_node(nt, "ShaderNodeTexWave", Scale=18.0, wave_type='BANDS')
        wv.inputs["Distortion"].default_value = 6.0
        nt.links.new(obj_coords(nt), wv.inputs["Vector"])
        add_bump(m, wv.outputs["Fac"], 0.15)
    elif name == "Glass":
        m = P(key, "#F4F6F8", 0.02, alpha=0.12)
    elif name == "Can":
        m = P(key, "#C8CCD0", 0.25, 1.0)
        b = bsdf(m)
        for nm_ in ("Anisotropic", "Specular Anisotropic"):
            if nm_ in b.inputs:
                b.inputs[nm_].default_value = 0.4
    elif name == "Meat":
        m = P(key, "#B83A3A", 0.35); b = bsdf(m)
        for k, v in (("Subsurface Weight", 0.15), ("Subsurface Radius", (1.0, 0.25, 0.15))):
            if k in b.inputs:
                b.inputs[k].default_value = v
        nt = m.node_tree; nz = tex_node(nt, "ShaderNodeTexNoise", Scale=120.0)
        nt.links.new(obj_coords(nt), nz.inputs["Vector"]); add_bump(m, nz.outputs["Fac"], 0.5)
    elif name == "Frost":
        m = P(key, "#FFFFFF", 0.5, alpha=0.10); nt = m.node_tree
        vo = nt.nodes.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = 400.0
        nt.links.new(obj_coords(nt), vo.inputs["Vector"]); add_bump(m, vo.outputs["Distance"], 0.3)
    elif name == "Sugar":
        m = P(key, "#F4F2EE", 0.9); nt = m.node_tree
        nz = tex_node(nt, "ShaderNodeTexNoise", Scale=300.0)
        nt.links.new(obj_coords(nt), nz.inputs["Vector"]); add_bump(m, nz.outputs["Fac"], 0.4)
    elif name == "Berliner":      # goldbraun, oben Puderzucker (Hoehe im Objekt)
        m = P(key, "#C98A3E", 0.85); nt = m.node_tree; b = bsdf(m)
        sep = _coords(nt)
        mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = 'RGBA'
        nt.links.new(_math(nt, 'GREATER_THAN', sep.outputs["Z"], 0.058), mix.inputs[0])
        mix.inputs[6].default_value = (*hexcol("#C98A3E"), 1); mix.inputs[7].default_value = (*hexcol("#F4F2EE"), 1)
        nt.links.new(mix.outputs[2], b.inputs["Base Color"])
        nz = tex_node(nt, "ShaderNodeTexNoise", Scale=250.0)
        nt.links.new(obj_coords(nt), nz.inputs["Vector"]); add_bump(m, nz.outputs["Fac"], 0.4)
    elif name == "Egg":           # Eierpappe-Guss mit Hoeckern
        m = P(key, "#9C9890", 0.95); nt = m.node_tree; sep = _coords(nt)
        sx = _math(nt, 'SINE', _math(nt, 'MULTIPLY', sep.outputs["X"], 2 * math.pi / 0.048))
        sy = _math(nt, 'SINE', _math(nt, 'MULTIPLY', sep.outputs["Y"], 2 * math.pi / 0.055))
        add_bump(m, _math(nt, 'MULTIPLY', sx, sy), 1.0, 0.006)
    elif name == "Wood":
        m = P(key, "#D8B888", 0.7); nt = m.node_tree
        wv = tex_node(nt, "ShaderNodeTexWave", Scale=40.0, wave_type='RINGS')
        nt.links.new(obj_coords(nt), wv.inputs["Vector"]); add_bump(m, wv.outputs["Fac"], 0.1)
    elif name == "Wire":
        m = P(key, "#C8CCD0", 0.35, 0.8); add_grid_alpha(m, 0.025, 0.003)
    elif name == "Salmon":        # Lachs mit weissen Fettlinien
        m = P(key, "#F08A4B", 0.35); nt = m.node_tree; b = bsdf(m)
        wv = tex_node(nt, "ShaderNodeTexWave", Scale=60.0, wave_type='BANDS')
        wv.inputs["Distortion"].default_value = 2.0
        nt.links.new(obj_coords(nt), wv.inputs["Vector"])
        mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = 'RGBA'
        nt.links.new(_math(nt, 'GREATER_THAN', wv.outputs["Fac"], 0.85), mix.inputs[0])
        mix.inputs[6].default_value = (*hexcol("#F08A4B"), 1); mix.inputs[7].default_value = (*hexcol("#FBE0C8"), 1)
        nt.links.new(mix.outputs[2], b.inputs["Base Color"])
    else:
        raise KeyError(name)
    if name in ("Foil", "Glass", "Frost"):
        clean_transparent(m)
    M[key] = m
    return m

def pet(hx, alpha=0.9):
    key = "P_PET_" + hx.lstrip('#')
    if key not in M:
        M[key] = principled(key, hx, 0.05, alpha=alpha)
        clean_transparent(M[key])
    return M[key]

def clean_transparent(m):
    """Durchsichtige Waren-Materialien: Rueckseiten aus, keine Ueberlagerung der Innenflaechen (ruhigeres Bild)."""
    for attr, val in (("use_backface_culling", True), ("use_transparency_overlap", False),
                      ("show_transparent_back", False)):
        try:
            setattr(m, attr, val)
        except Exception:
            pass

class PriceAtlas:
    """ATLAS_PREIS: Preisschilder, Aktionsschilder und Display-Karton-Drucke (Reihen-Packer, 2048 px)."""
    def __init__(self, n=2048):
        self.n = n; self.arr = np.ones((n, n, 4), np.float32)
        self.x = self.y = self.rowh = 0
        self.cache = {}
        m = bpy.data.materials.new("MAT_P_PriceTags"); m.use_nodes = True
        b = bsdf(m); b.inputs["Roughness"].default_value = 0.5
        self.tex = m.node_tree.nodes.new("ShaderNodeTexImage")
        m.node_tree.links.new(self.tex.outputs["Color"], b.inputs["Base Color"])
        self.mat = m
    def add(self, key, W, H, pw, ph, paint, base="#F4F2EE"):
        if key in self.cache:
            return self.cache[key]
        pw, ph = min(pw, self.n), min(ph, self.n)
        if self.x + pw > self.n:
            self.x = 0; self.y += self.rowh + 1; self.rowh = 0
        if self.y + ph > self.n:
            raise RuntimeError("ATLAS_PREIS voll")
        cv = Canvas(W, H, base, pw, ph); paint(cv)
        self.arr[self.y:self.y + ph, self.x:self.x + pw] = cv.a
        n = self.n
        uv = ((self.x + 0.5) / n, (self.y + 0.5) / n, (self.x + pw - 0.5) / n, (self.y + ph - 0.5) / n)
        self.x += pw + 1; self.rowh = max(self.rowh, ph)
        self.cache[key] = uv
        return uv
    def finish(self):
        self.tex.image = canvas_image("ATLAS_PREIS", self.arr); self.arr = None

def tag_name(key):
    s = key.split("_", 1)[1] if "_" in key else key
    s = " ".join(w.capitalize() for w in s.split("_"))
    for a, b in (("Ae", "Ä"), ("ae", "ä"), ("Oe", "Ö"), ("oe", "ö"), ("Ue", "Ü"), ("ue", "ü")):
        s = s.replace(a, b)
    return s

def price_of(key):
    c = zlib.crc32(key.encode())
    return f"{0.49 + (c % 50) * 0.1:.2f}".replace(".", ".")[:-1] + "9"

def tpl_obj(key, mb, dims, kind=None):
    drop_template(key)
    me = mb.mesh("NP_T_" + key)
    o = obj("NP_T_" + key, me, COLL["N_PRODUCT_TEMPLATES"])
    PT[key] = {"obj": o, "dims": dims, "lod": False, "band": "#FFFFFF", "tris": mesh_tris(me), "kind": kind}
    return key

def tag_tpl(key, yellow=False):
    """Preisschild 10 x 4 cm: oben grauer Streifen mit Warenname, rechts gross der Preis. Weiss oder gelb (Aktion)."""
    tk = f"Tag_{key}_{'Y' if yellow else 'W'}"
    if tk in PT:
        return tk
    name, price = tag_name(key), price_of(key)
    def paint(cv):
        cv.a[:] = _rgba("#F7D417" if yellow else "#F4F2EE")
        R(cv, 0, 0.70, 1, 1, "#C9C9C4")
        bake_texts(cv, [(name, cv.W / 2, cv.H * 0.85, cv.W * 0.92, cv.H * 0.2, "#222222"),
                        (price, cv.W * 0.64, cv.H * 0.34, cv.W * 0.62, cv.H * 0.46, "#111111"),
                        ("1 St.", cv.W * 0.14, cv.H * 0.2, cv.W * 0.2, cv.H * 0.12, "#444444")])
    uv = PA.add(tk, 1.0, 0.4, 160, 64, paint)        # Malflaeche x10 (Schild-Schrift darf kleiner als 1 cm sein)
    mb = MB()
    mb.quad_uv([(-0.05, -0.0012, -0.02), (0.05, -0.0012, -0.02), (0.05, -0.0012, 0.02), (-0.05, -0.0012, 0.02)], uv, PA.mat)
    return tpl_obj(tk, mb, (0.10, 0.002, 0.04))

def sign_tpl(text, w):
    """Rotes Aktionsschild ueber die ganze Fachbreite, 3 cm hoch, weisse Schrift."""
    w = round(w, 2)
    sk = f"Sign_{zlib.crc32(text.encode()) & 0xffff:04x}_{int(w * 100)}"
    if sk in PT:
        return sk
    def paint(cv):
        cv.a[:] = _rgba("#D3121C")
        bake_texts(cv, [(text, cv.W / 2, cv.H * 0.5, cv.W * 0.9, cv.H * 0.7, "#FFFFFF")])
    uv = PA.add(sk, w, 0.03, int(min(2048, 40 * w / 0.03)), 40, paint)
    mb = MB()
    mb.quad_uv([(-w / 2, 0, -0.015), (w / 2, 0, -0.015), (w / 2, 0, 0.015), (-w / 2, 0, 0.015)], uv, PA.mat)
    mb.box((w, 0.003, 0.03), (0, 0.002, 0), cmat("#B0101A", 0.5))
    return tpl_obj(sk, mb, (w, 0.005, 0.03))

def tray_tpl_real(w, d, h, band, style, prnt):
    """Umkarton Teil 4 (Abschnitt 2)."""
    pk_ = f"_{zlib.crc32(prnt[0].encode()) & 0xfff:03x}" if prnt else ""
    key = f"Tray_{int(w * 100)}x{int(d * 100)}x{int(h * 100)}_{band.lstrip('#')}_{style or 'k'}{pk_}"
    if key in PT:
        return key
    cb = pmat("Cardboard"); t = 0.003
    mb = MB()
    if style == "wire":
        wm = pmat("Wire")
        v = [(-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (w / 2, d / 2, 0), (-w / 2, d / 2, 0),
             (-w / 2, -d / 2, 0.06), (w / 2, -d / 2, 0.06), (w / 2, d / 2, 0.06), (-w / 2, d / 2, 0.06)]
        mb.poly(v, [(0, 1, 2, 3), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], wm)
        for a, b_ in ((4, 5), (5, 6), (6, 7), (7, 4)):
            mb.rod(v[a], v[b_], 0.002, cmat("#C8CCD0", 0.3, 1.0), seg=4)
    elif style == "wood":
        wd = pmat("Wood")
        mb.box((w, d, 0.008), (0, 0, 0.004), wd)
        for z in (0.02, 0.05):
            for y in (-d / 2 + 0.006, d / 2 - 0.006):
                mb.box((w, 0.012, 0.022), (0, y, z), wd)
            for x in (-w / 2 + 0.006, w / 2 - 0.006):
                mb.box((0.012, d, 0.022), (x, 0, z), wd)
    else:
        hs = max(h, 0.06) if prnt else h
        mb.box((w, d, t), (0, 0, t / 2), cb)
        for x in (-w / 2 + t / 2, w / 2 - t / 2):
            mb.box((t, d, hs), (x, 0, hs / 2), cb)
            if not prnt:
                mb.box((t * 1.2, d, min(0.05, hs * 0.5)), (x, 0, hs * 0.55), cmat(band, 0.6))
        mb.box((w, t, hs), (0, d / 2 - t / 2, hs / 2), cb)
        if prnt:
            txt, col = prnt
            def paint(cv, txt=txt, col=col):
                cv.a[:] = _rgba(col)
                if col == "#F2C200":       # gelber Display-Karton mit rotem Querbalken
                    R(cv, 0, 0.3, 1, 0.75, "#C8102E")
                bake_texts(cv, [(txt, cv.W / 2, cv.H * 0.52, cv.W * 0.9, cv.H * 0.42, "#FFFFFF")])
            uv = PA.add(f"Print_{txt}_{int(w * 100)}", w, 0.10, int(min(1024, 400 * w)) + 16, 48, paint)
            mb.quad_uv([(-w / 2, -d / 2 - 0.0005, 0), (w / 2, -d / 2 - 0.0005, 0), (w / 2, -d / 2 - 0.0005, 0.10),
                        (-w / 2, -d / 2 - 0.0005, 0.10)], uv, PA.mat)
            mb.box((w, t, 0.10), (0, -d / 2 + t / 2, 0.05), cb)
        else:   # schraeg abgerissen: links 6 cm, rechts 3 cm, kleine Risse
            hl, hr = min(0.06, hs), min(0.03, hs)
            rn = random.Random(zlib.crc32(key.encode()))
            pts = [(-w / 2, -d / 2, 0)]
            for k in range(13):
                f_ = k / 12
                zz = hl + (hr - hl) * f_ + (rn.uniform(-0.003, 0.003) if 0 < k < 12 else 0)
                pts.append((-w / 2 + w * f_, -d / 2, zz))
            pts.append((w / 2, -d / 2, 0))
            mb.poly(pts, [tuple(range(len(pts)))], cb)
    o = obj("NP_T_" + key, mb.mesh("NP_T_" + key), COLL["N_PRODUCT_TEMPLATES"])
    PT[key] = {"obj": o, "dims": (w, d, h), "lod": False, "band": band, "tris": 0}
    return key

# --- Formen Teil 4
def disc_uv(mb, r, z, uv, m, seg=12, cx=0.0, cy=0.0):
    u0, v0, u1, v1 = uv
    pts, uvs = [], []
    for k in range(seg):
        a = 2 * math.pi * k / seg
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a), z))
        uvs.append((u0 + (u1 - u0) * (0.5 + 0.5 * math.cos(a)), v0 + (v1 - v0) * (0.5 + 0.5 * math.sin(a))))
    mb.poly_uv(pts, uvs, m)

def carton(D, key, w, d, hb, paint, cap_hex, gable=0.0, body="#F4F2EE", side_paint=None, cap_d=3.5, band=None):
    """Getraenke-/Milchkarton: Giebel (gable > 0, Kappe auf dem Giebel) oder flach (Kappe an der Ecke)."""
    w, d, hb, g = w / 100, d / 100, hb / 100, gable / 100
    uv = D.lab(w, hb, paint)
    suv = D.lab(d, hb, side_paint) if side_paint else None
    mb = MB(); bm_ = cmat(body, 0.45)
    box_uv(mb, (w, d, hb), D.lm, uv, bm_, back_uv=True, open_top=bool(g), side_uv=suv)
    cr = cap_d / 200
    if g:
        mb.poly([(-w / 2, -d / 2, hb), (w / 2, -d / 2, hb), (w / 2, 0, hb + g), (-w / 2, 0, hb + g)], [(0, 1, 2, 3)], bm_)
        mb.poly([(w / 2, d / 2, hb), (-w / 2, d / 2, hb), (-w / 2, 0, hb + g), (w / 2, 0, hb + g)], [(0, 1, 2, 3)], bm_)
        mb.poly([(-w / 2, -d / 2, hb), (-w / 2, 0, hb + g), (-w / 2, d / 2, hb)], [(0, 1, 2)], bm_)
        mb.poly([(w / 2, -d / 2, hb), (w / 2, d / 2, hb), (w / 2, 0, hb + g)], [(0, 1, 2)], bm_)
        mb.box((w, 0.004, 0.012), (0, 0, hb + g + 0.005), bm_)
        ang = math.degrees(math.atan2(g, d / 2))
        mb.cyl(cr, 0.016, (0, 0, 0.008), cmat(cap_hex, 0.4), seg=10, matrix=Tr(0, -d / 4, hb + g / 2) @ Rx(-ang))
        top = hb + g + 0.012
    else:
        mb.cyl(cr, 0.016, (-w / 2 + cr + 0.006, -d / 2 + cr + 0.006, hb + 0.008), cmat(cap_hex, 0.4), seg=10)
        top = hb + 0.016
    return mk(D, key, mb, (w, d, top), band or body, lod=(uv, body))

def cup_clear(D, key, dia, h, content_paint, lid_hex, lid_paint, clear_lid=False, band="#F2C200"):
    """Runder Klarsichtbecher, Inhalt sichtbar, Deckel mit Etikett oben."""
    r, hh = dia / 200, h / 100
    cuv = D.lab(math.pi * r, hh * 0.8, content_paint)
    luv = D.lab(2 * r, 2 * r, lid_paint)
    mb = MB()
    cm_ = cmat("#E8E0C8", 0.6)
    mb.lathe([(r * 0.80, 0.003), (r * 0.80, 0.004), (r * 0.93, hh * 0.80)], cm_, seg=12, uv=cuv, uv_rows=(1, 2),
             mats=[cm_, D.lm])
    mb.lathe([(r * 0.84, 0), (r, hh * 0.92)], pmat("Glass"), seg=12)
    lm_ = cmat(lid_hex, 0.35, alpha=(0.3 if clear_lid else None))
    mb.cyl(r * 1.04, 0.01, (0, 0, hh * 0.92 + 0.005), lm_, seg=12)
    disc_uv(mb, r * (0.75 if clear_lid else 0.9), hh * 0.92 + 0.0105, luv, D.lm, seg=12)
    return mk(D, key, mb, (2 * r * 1.04, 2 * r * 1.04, hh * 0.92 + 0.01), band, lod=(cuv, lid_hex))

def tube(D, key, dia, h, paint, cap_hex, band):
    """Stapelchips-Roehre: Metallboden, Etikett rundum, Kunststoffkappe oben."""
    r, hh = dia / 200, h / 100
    uv = D.lab(math.pi * r, hh * 0.94, paint)
    mb = MB(); can = pmat("Can")
    mb.lathe([(r, 0), (r, hh * 0.03), (r, hh * 0.97), (r, hh)], can, seg=12, uv=uv, uv_rows=(1, 2),
             mats=[can, D.lm, can], ring=True)
    mb.cyl(r * 1.04, 0.014, (0, 0, hh + 0.005), cmat(cap_hex, 0.35), seg=12)
    return mk(D, key, mb, (2 * r * 1.04, 2 * r * 1.04, hh + 0.012), band, lod=(uv, cap_hex))

def pet_six(D, key, prof, liquid, paint, cap_hex, lab_rows, band, foil=True):
    """6er-Pack PET in Schrumpffolie mit Griff (Teil 4: echte Flaschen mit Taille, Inhalt durchscheinend)."""
    prof = [(r / 100, z / 100) for r, z in prof]
    rmax = max(p[0] for p in prof); hh = prof[-1][1]
    i0, i1 = lab_rows
    uv = D.lab(math.pi * rmax, prof[i1][1] - prof[i0][1], paint)
    lq = pet(liquid, 0.8)
    mats = [lq] * (len(prof) - 1)
    for i in range(i0, i1):
        mats[i] = D.lm
    mats[-1] = cmat(cap_hex, 0.35)
    mb = MB()
    pw, pd = 6 * rmax + 0.004, 4 * rmax + 0.002
    for ix in range(3):
        for iy in range(2):
            x, y = -pw / 2 + rmax + 0.0007 + ix * 2 * rmax, -pd / 2 + rmax + iy * 2 * rmax
            mb.lathe(prof, lq, seg=8, uv=uv, uv_rows=lab_rows, mats=mats, matrix=Tr(x, y, 0))
    if foil:
        fm = pmat("Foil"); zf = hh * 0.62
        v = [(-pw / 2 - 0.002, -pd / 2 - 0.002, 0.004), (pw / 2 + 0.002, -pd / 2 - 0.002, 0.004),
             (pw / 2 + 0.002, pd / 2 + 0.002, 0.004), (-pw / 2 - 0.002, pd / 2 + 0.002, 0.004),
             (-pw / 2 - 0.002, -pd / 2 - 0.002, zf), (pw / 2 + 0.002, -pd / 2 - 0.002, zf),
             (pw / 2 + 0.002, pd / 2 + 0.002, zf), (-pw / 2 - 0.002, pd / 2 + 0.002, zf)]
        mb.poly(v, [(0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], fm)
        mb.box((0.03, pd * 0.7, 0.002), (0, 0, hh * 0.9), cmat("#E8ECEF", 0.2))          # Tragegriff
    return mk(D, key, mb, (pw, pd, hh), band, lod=(uv, liquid), kind="bottle")

def cows(cv, y=0.14):
    for k, x in enumerate((0.22, 0.52, 0.80)):
        E(cv, x, y, 0.11, 0.045, "#F4F2EE")
        B(cv, x, y, 0.07, 0.025, 4, ["#151515"], 0.04, 0.07, k + 3)
        E(cv, x + 0.12 * (1 if k != 1 else -1), y + 0.03, 0.04, 0.025, "#151515")
        for dx in (-0.07, 0.07):
            R(cv, x + dx - 0.012, y - 0.08, x + dx + 0.012, y - 0.03, "#151515")

def red_logo(cv, x0, y0, x1, y1, txt="MILVANO"):
    R(cv, x0, y0, x1, y1, "#D3121C")
    bake_texts(cv, [(txt, (x0 + x1) / 2 * cv.W, (y0 + y1) / 2 * cv.H, (x1 - x0) * cv.W * 0.85, (y1 - y0) * cv.H * 0.6, "#FFFFFF")])

# ---------------------------------------------------------------- 4.1 Kaese & Milch
def real_dairy(D):
    def milk_front(script_col, l1, l2):
        def p(cv):
            cv.a[:] = _rgba("#F4F2EE"); R(cv, 0, 0, 1, 0.30, "#6FA63A")
            PG(cv, [(0, 0.30), (0.3, 0.34), (0.6, 0.31), (1, 0.35), (1, 0.30)], "#6FA63A"); cows(cv, 0.15)
            red_logo(cv, 0.12, 0.80, 0.88, 0.92)
            bake_texts(cv, [(l1, cv.W / 2, cv.H * 0.66, cv.W * 0.9, cv.H * 0.09, script_col),
                            (l2, cv.W / 2, cv.H * 0.53, cv.W * 0.9, cv.H * 0.09, script_col)], "script")
        return p
    carton(D, "kae_milch", 7, 7, 19.5, milk_front("#1F5FB0", "Frische", "Vollmilch"), "#1F5FB0", gable=3.5, band="#1F5FB0")
    carton(D, "kae_milch_fettarm", 7, 7, 19.5, milk_front("#6CB4E4", "Fettarme", "Milch"), "#6CB4E4", gable=3.5, band="#6CB4E4")
    def bio(cv):
        cv.a[:] = _rgba("#F4F2EE"); R(cv, 0, 0, 1, 0.25, "#E6F2D2")
        for k in range(12):
            PL(cv, [(0.05 + 0.08 * k, 0.0), (0.08 + 0.08 * k, 0.2)], 0.012, "#4F9A2A")
        R(cv, 0.3, 0.80, 0.7, 0.94, "#3F9A3A")
        bake_texts(cv, [("GRÜNGUT", cv.W / 2, cv.H * 0.87, cv.W * 0.36, cv.H * 0.05, "#FFFFFF"),
                        ("Land", cv.W / 2, cv.H * 0.64, cv.W * 0.8, cv.H * 0.13, "#7DBA3C"),
                        ("Milch", cv.W / 2, cv.H * 0.47, cv.W * 0.85, cv.H * 0.13, "#7DBA3C"),
                        ("Bio", cv.W / 2, cv.H * 0.32, cv.W * 0.4, cv.H * 0.06, "#2E5E1E")])
    carton(D, "kae_bio_milch", 7, 7, 19.5, bio, "#3F9A3A", gable=3.5, band="#7DBA3C")
    def hm(cv):
        cv.a[:] = _rgba("#1F5FB0"); red_logo(cv, 0.12, 0.82, 0.88, 0.94)
        R(cv, 0.35, 0.1, 0.65, 0.35, "#DCE8F4"); R(cv, 0.38, 0.12, 0.62, 0.28, "#F4F2EE")
        bake_texts(cv, [("Voll-", cv.W / 2, cv.H * 0.66, cv.W * 0.9, cv.H * 0.11, "#F4F2EE"),
                        ("milch", cv.W / 2, cv.H * 0.52, cv.W * 0.9, cv.H * 0.11, "#F4F2EE"),
                        ("H-Milch 3,5 %", cv.W / 2, cv.H * 0.42, cv.W * 0.8, cv.H * 0.05, "#9CCBEA")])
    carton(D, "kae_hmilch", 7, 7, 19.5, hm, "#1F5FB0", body="#1F5FB0", cap_d=3.0, side_paint=hm, band="#1F5FB0")
    def butter(cv):
        cv.a[:] = _rgba("#9CCBEA"); R(cv, 0.2, 0.15, 0.8, 0.85, "#F4F2EE")
        red_logo(cv, 0.3, 0.68, 0.7, 0.84)
        for k in range(3):
            E(cv, 0.35 + 0.15 * k, 0.28, 0.06, 0.08, "#F2D16A")
        bake_texts(cv, [("Butter", cv.W / 2, cv.H * 0.5, cv.W * 0.45, cv.H * 0.2, "#152A5A")])
    P_box(D, "kae_butter", 12, 6.5, 3.5, butter, body="#9CCBEA", lying=True, band="#9CCBEA",
          extra=lambda mb, w, d, h: [mb.poly([(s * w / 2, -d / 2, h), (s * w / 2, d / 2, h), (s * (w / 2 - 0.012), 0, h + 0.0015)],
                                             [(0, 1, 2)], cmat("#9CCBEA", 0.45)) for s in (-1, 1)])
    def sahne(cv):
        cv.a[:] = _rgba("#1B2C5A"); red_logo(cv, 0.25, 0.7, 0.75, 0.9)
        bake_texts(cv, [("Schlagsahne", cv.W / 2, cv.H * 0.45, cv.W * 0.85, cv.H * 0.14, "#F4F2EE"),
                        ("30 % Fett", cv.W / 2, cv.H * 0.22, cv.W * 0.5, cv.H * 0.09, "#9CCBEA")])
    P_lathe(D, "kae_sahne", [(3.2, 0), (3.5, 0.8), (3.5, 6), (3.5, 15), (2.0, 19), (1.6, 20), (1.7, 22)], sahne,
            [pet("#F2EEDF", 0.95), pet("#F2EEDF", 0.95), "LAB", pet("#F2EEDF", 0.95), pet("#F2EEDF", 0.95), "#F4F2EE"],
            (2, 3), 7, 22, band="#1B2C5A", lod_body="#F2EEDF")
    def cf(cv):
        cv.a[:] = _rgba("#F4F2EE"); R(cv, 0, 0.3, 1, 0.7, "#1B2C5A")
        bake_texts(cv, [("Crème fraîche", cv.W / 2, cv.H * 0.5, cv.W * 0.85, cv.H * 0.22, "#F4F2EE"),
                        ("MILVANO", cv.W / 2, cv.H * 0.85, cv.W * 0.5, cv.H * 0.14, "#1F5FB0")])
    P_cyl(D, "kae_cremefraiche", 8, 7, cf, body="#F4F2EE", top="#F4F2EE", band="#1B2C5A", lid="#F4F2EE", lid_h=0.4,
          lab=(0.1, 0.9), rough=0.35)
    # GRUENGUT Fruchtjoghurt im 4er-Traeger
    def jog(cv):
        cv.a[:] = _rgba("#F4F2EE"); C(cv, 0.5, 0.5, 0.33, "#D2281E"); C(cv, 0.42, 0.56, 0.1, "#F28C9E")
        R(cv, 0, 0.0, 1, 0.18, "#3F9A3A")
        bake_texts(cv, [("GRÜNGUT", cv.W / 2, cv.H * 0.09, cv.W * 0.7, cv.H * 0.12, "#F4F2EE")])
    r, hh = 0.045, 0.07
    uv = D.lab(math.pi * r, hh * 0.8, jog)
    mb = MB(); wm = cmat("#F4F2EE", 0.35)
    for ix in (-1, 1):
        for iy in (-1, 1):
            mb.lathe([(r * 0.82, 0), (r * 0.85, hh * 0.1), (r, hh * 0.9), (r, hh)], wm, seg=8, uv=uv, uv_rows=(1, 2),
                     mats=[wm, D.lm, wm], matrix=Tr(ix * r, iy * r, 0.0))
    mb.box((4 * r, 0.004, 0.035), (0, -2 * r, 0.0175), cmat("#3F9A3A", 0.8))
    mb.box((4 * r, 0.004, 0.035), (0, 2 * r, 0.0175), cmat("#3F9A3A", 0.8))
    mk(D, "kae_bio_joghurt", mb, (4 * r, 4 * r, hh), "#3F9A3A", lod=(uv, "#F4F2EE"))
    # Brie-Spitze VAL DE BRIE (Keil-Schachtel 18 x 9 x 4)
    def brie(cv):
        cv.a[:] = _rgba("#F4F2EE"); cv.frame(0, 0, cv.W, cv.H, 0.006, "#C8102E")
        R(cv, 0.05, 0.62, 0.95, 0.8, "#1F4E9E")
        PG(cv, [(0.35, 0.18), (0.9, 0.3), (0.9, 0.5)], "#F2E8C8"); PL(cv, [(0.35, 0.18), (0.9, 0.5)], 0.03, "#E8D8A8")
        bake_texts(cv, [("VAL DE BRIE", cv.W * 0.5, cv.H * 0.71, cv.W * 0.8, cv.H * 0.13, "#F4F2EE")])
    tuv = D.lab(0.18, 0.09, brie)
    mb = MB(); sm_ = cmat("#F4F2EE", 0.5)
    L, Wd, hh = 0.18, 0.09, 0.04
    P2 = [(-L / 2, 0), (L / 2, -Wd / 2), (L / 2, Wd / 2)]
    u0, v0, u1, v1 = tuv
    mb.poly_uv([(x, y, hh) for x, y in P2], [(u0 + (u1 - u0) * (x / L + 0.5), v0 + (v1 - v0) * (y / Wd + 0.5)) for x, y in P2], D.lm)
    mb.poly([(x, y, 0) for x, y in P2[::-1]], [(0, 1, 2)], sm_)
    for a, b_ in ((0, 1), (1, 2), (2, 0)):
        (xa, ya), (xb, yb) = P2[a], P2[b_]
        mb.poly([(xa, ya, 0), (xb, yb, 0), (xb, yb, hh), (xa, ya, hh)], [(0, 1, 2, 3)], cmat("#1F4E9E", 0.5))
    mk(D, "kae_brie", mb, (L, Wd, hh), "#F2C200")
    # Eier: Eierpappe-Guss mit Hoeckern, Banderole orange-rot
    def band_(cv):
        cv.a[:] = _rgba("#E85A1E")
        bake_texts(cv, [("GUT VIER LINDEN", cv.W / 2, cv.H * 0.72, cv.W * 0.8, cv.H * 0.16, "#F4F2EE"),
                        ("10 Eier - Bodenhaltung", cv.W / 2, cv.H * 0.35, cv.W * 0.85, cv.H * 0.16, "#F4F2EE")])
    buv = D.lab(0.09, 0.11, band_)
    mb = MB(); eg = pmat("Egg")
    mb.box((0.24, 0.11, 0.07), (0, 0, 0.035), eg, bevel=0.004)
    mb.quad_uv([(-0.045, -0.0555, 0.0705), (0.045, -0.0555, 0.0705), (0.045, 0.0555, 0.0705), (-0.045, 0.0555, 0.0705)],
               (buv[0], buv[1], buv[2], buv[3]), D.lm)
    mb.box((0.09, 0.112, 0.069), (0, 0, 0.0345), cmat("#E85A1E", 0.6))
    mk(D, "kae_eier", mb, (0.24, 0.11, 0.071), "#E85A1E")

# ---------------------------------------------------------------- 4.2 Wurst und Fleisch
def real_meat_sausage(D, part):
    if part == "wur":
        def wl(cv):
            cv.a[:] = _rgba("#2F7D32"); R(cv, 0, 0, 1, 0.25, "#A6CE39")
            bake_texts(cv, [("GUT VIER LINDEN", cv.W / 2, cv.H * 0.82, cv.W * 0.85, cv.H * 0.12, "#A6CE39"),
                            ("Wiener", cv.W / 2, cv.H * 0.52, cv.W * 0.85, cv.H * 0.26, "#F4F2EE"),
                            ("8 x 50 g", cv.W / 2, cv.H * 0.12, cv.W * 0.6, cv.H * 0.12, "#2F7D32")])
        luv = D.lab(0.066, 0.11, wl)
        mb = MB(); w, d, h = 0.22, 0.11, 0.03
        mb.box((w, d, 0.004), (0, 0, 0.002), cmat("#A6CE39", 0.6))
        sm_ = cmat("#C46A3A", 0.35)
        for k in range(8):          # 8 Wuerstchen in 2 versetzten Lagen
            lay = k // 4
            y = -0.033 + 0.022 * (k % 4) + 0.011 * lay
            mb.cyl(0.011, 0.20, (0, 0, 0), sm_, seg=6, axis='X', matrix=Tr(0.005, y, 0.0155 + 0.004 * lay))
        mb.quad_uv([(-w / 2, -d / 2, h + 0.0005), (-w / 2 + 0.066, -d / 2, h + 0.0005),
                    (-w / 2 + 0.066, d / 2, h + 0.0005), (-w / 2, d / 2, h + 0.0005)], luv, D.lm)
        fm = pmat("Foil")
        v = [(-w / 2, -d / 2, 0.004), (w / 2, -d / 2, 0.004), (w / 2, d / 2, 0.004), (-w / 2, d / 2, 0.004),
             (-w / 2, -d / 2, h), (w / 2, -d / 2, h), (w / 2, d / 2, h), (-w / 2, d / 2, h)]
        mb.poly(v, [(4, 5, 6, 7), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], fm)
        mk(D, "wur_wiener", mb, (w, d, h), "#2F7D32")
        def lyoner(cv):
            cv.a[:] = _rgba("#F2EFEA")
            for k in range(9):
                C(cv, 0.2 + 0.08 * k, 0.5, 0.36, "#E7A3A0" if k % 2 else "#DE9894")
                cv.ring(cv.W * (0.2 + 0.08 * k), cv.H * 0.5, cv.H * 0.355, cv.H * 0.37, "#C88480")
            R(cv, 0.03, 0.62, 0.38, 0.96, "#F4F2EE"); R(cv, 0.03, 0.62, 0.38, 0.74, "#A6CE39")
            R(cv, 0.05, 0.76, 0.13, 0.92, "#3F9A3A")
            bake_texts(cv, [("Lyoner", cv.W * 0.25, cv.H * 0.84, cv.W * 0.2, cv.H * 0.1, "#151515")], "script")
            bake_texts(cv, [("GRÜNGUT Bio", cv.W * 0.205, cv.H * 0.68, cv.W * 0.3, cv.H * 0.07, "#2E5E1E")])
        P_tray(D, "wur_bio_lyoner", 20, 14, 1.2, lyoner, tray_hex="#E7A3A0", band="#7DBA3C",
               extra=lambda mb, w, d, h: mb.box((w, d, 0.001), (0, 0, h + 0.0006), pmat("Foil")))
    else:
        def hack(cv):
            cv.a[:] = _rgba("#B83A3A"); B(cv, 0.5, 0.5, 0.5, 0.5, 90, ["#A02E2E", "#C85050", "#E8A0A0"], 0.015, 0.03, 7)
            R(cv, 0.6, 0.62, 0.97, 0.95, "#F4F2EE"); R(cv, 0.6, 0.62, 0.97, 0.7, "#3F9A3A")
            bake_texts(cv, [("GRÜNGUT Bio", cv.W * 0.785, cv.H * 0.86, cv.W * 0.33, cv.H * 0.1, "#2E5E1E"),
                            ("Hackfleisch", cv.W * 0.785, cv.H * 0.76, cv.W * 0.33, cv.H * 0.08, "#151515")])
        tuv = D.lab(0.19, 0.13, hack)
        mb = MB(); w, d, h = 0.19, 0.13, 0.04
        box_uv(mb, (w, d, h - 0.008), D.lm, None, cmat("#2B2B2B", 0.5), open_top=True)
        nxg, nyg = 4, 3
        rn = random.Random(5)
        zz = {(i, j): h - 0.008 + (rn.uniform(0, 0.006) if 0 < i < nxg and 0 < j < nyg else 0.0)
              for i in range(nxg + 1) for j in range(nyg + 1)}
        u0, v0, u1, v1 = tuv
        for i in range(nxg):
            for j in range(nyg):
                q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
                mb.poly_uv([(-w / 2 + w * a / nxg, -d / 2 + d * b_ / nyg, zz[(a, b_)]) for a, b_ in q],
                           [(u0 + (u1 - u0) * a / nxg, v0 + (v1 - v0) * b_ / nyg) for a, b_ in q], D.lm)
        mb.box((w, d, 0.001), (0, 0, h), pmat("Foil"))
        mk(D, "fle_bio_hack", mb, (w, d, h), "#3F9A3A")

# ---------------------------------------------------------------- 4.3 Fisch und Feinkost
def real_fish(D):
    def rand(cv):
        cv.a[:] = _rgba("#151515"); cv.frame(0, 0, cv.W, cv.H, 0.012, "#0F2E5C")
        bake_texts(cv, [("GOLDEN MAREA", cv.W / 2, cv.H * 0.1, cv.W * 0.6, cv.H * 0.08, "#D4A830"),
                        ("2 Lachsfilets", cv.W * 0.8, cv.H * 0.9, cv.W * 0.3, cv.H * 0.07, "#D4A830")])
    uv = D.lab(0.20, 0.14, rand)
    mb = MB()
    box_uv(mb, (0.20, 0.14, 0.005), D.lm, None, cmat("#151515", 0.5), top_uv=uv)
    mb.sphere(0.5, (0, 0.005, 0.005), pmat("Salmon"), seg=8, rings=4, scale=(0.15, 0.09, 0.05))
    mb.sphere(0.5, (0, 0.005, 0.005), pmat("Foil"), seg=8, rings=4, scale=(0.156, 0.096, 0.054))
    mk(D, "fis_lachsfilet", mb, (0.20, 0.14, 0.03), "#0F2E5C")

def real_fresh(D):
    def inhalt(base, dots):
        def p(cv):
            cv.a[:] = _rgba(base); B(cv, 0.5, 0.5, 0.5, 0.5, 60, dots, 0.02, 0.05, len(dots))
        return p
    def deckel(txt, bg="#F4F2EE", col="#C9A24A", bowl="#EBD58A"):
        def p(cv):
            cv.a[:] = _rgba(bg); C(cv, 0.5, 0.5, 0.48, "#F2C200" if bg == "#F4F2EE" else bg)
            C(cv, 0.5, 0.5, 0.38, bg); E(cv, 0.5, 0.4, 0.18, 0.1, bowl); E(cv, 0.5, 0.43, 0.15, 0.06, "#F4F2EE")
            bake_texts(cv, [("WONNEBERG", cv.W / 2, cv.H * 0.7, cv.W * 0.6, cv.H * 0.1, "#8E1B2B"),
                            (txt, cv.W / 2, cv.H * 0.58, cv.W * 0.6, cv.H * 0.08, col)])
        return p
    cup_clear(D, "ff_kartoffelsalat", 13, 9.8, inhalt("#EFE0A0", ["#6DB33F", "#F2E8C0"]), "#F2C200",
              deckel("Kartoffelsalat"), band="#F2C200")
    cup_clear(D, "ff_nudelsalat", 13, 9.8, inhalt("#F2D060", ["#C8202E", "#F2E8C0"]), "#F2C200",
              deckel("Nudelsalat", col="#C8202E", bowl="#F2D060"), band="#F2C200")
    def fs(cv):
        cv.a[:] = _rgba("#C8202A"); C(cv, 0.5, 0.5, 0.4, "#C8202A")
        bake_texts(cv, [("WONNEBERG", cv.W / 2, cv.H * 0.62, cv.W * 0.7, cv.H * 0.12, "#F4F2EE"),
                        ("Fleischsalat", cv.W / 2, cv.H * 0.42, cv.W * 0.7, cv.H * 0.12, "#F4F2EE")])
    cup_clear(D, "ff_fleischsalat", 11, 8.7, inhalt("#EBC8C0", ["#F4F2EE", "#E0A0A0"]), "#F4F6F8", fs, clear_lid=True,
              band="#C8202A")

# ---------------------------------------------------------------- 4.4 Tiefkuehl
def real_frozen(D):
    def gem(cv):
        cv.a[:] = _rgba("#F4F2EE"); R(cv, 0.04, 0.04, 0.96, 0.62, "#3A3A30")
        B(cv, 0.5, 0.33, 0.42, 0.26, 70, ["#C8202E", "#F2C200", "#4F9A2A", "#F28C1E", "#2F6A2A"], 0.03, 0.06, 4)
        R(cv, 0.04, 0.66, 0.96, 0.96, "#3F9A3A")
        bake_texts(cv, [("ALL YEARS", cv.W / 2, cv.H * 0.88, cv.W * 0.6, cv.H * 0.06, "#F4F2EE"),
                        ("Pfannengemüse", cv.W / 2, cv.H * 0.76, cv.W * 0.85, cv.H * 0.08, "#F4F2EE")])
    P_pillow(D, "tk_pfannengemuese", 24, 6, 32, gem, "#F4F2EE", band="#3F9A3A", lying=True, frost=True)
    def see(cv):
        cv.a[:] = _rgba("#F4F2EE"); R(cv, 0, 0.7, 1, 1, "#1F4E9E")
        for k in range(5):
            E(cv, 0.2 + 0.15 * k, 0.38, 0.07, 0.12, "#E0A040"); B(cv, 0.2 + 0.15 * k, 0.38, 0.05, 0.09, 6, ["#C88A30"], 0.04, 0.07, k)
        bake_texts(cv, [("GOLDEN MAREA", cv.W / 2, cv.H * 0.85, cv.W * 0.8, cv.H * 0.08, "#D4A830"),
                        ("Seelachs in Knusperpanade", cv.W / 2, cv.H * 0.12, cv.W * 0.9, cv.H * 0.05, "#1F4E9E")])
    P_pillow(D, "tk_seelachs", 22, 5, 30, see, "#F4F2EE", band="#1F4E9E", lying=True, frost=True)
    def pizza(cv):
        cv.a[:] = _rgba("#F1E9DA"); C(cv, 0.5, 0.4, 0.35, "#D8A050"); C(cv, 0.5, 0.4, 0.3, "#C8402E")
        B(cv, 0.5, 0.4, 0.24, 0.24, 14, ["#A01818"], 0.04, 0.05, 2); B(cv, 0.5, 0.4, 0.26, 0.26, 25, ["#F2E0A0", "#3F7A2A"], 0.015, 0.03, 3)
        R(cv, 0.2, 0.8, 0.8, 0.85, "#C8102E")
        bake_texts(cv, [("PIZZA STEINOFEN", cv.W / 2, cv.H * 0.92, cv.W * 0.8, cv.H * 0.07, "#C8102E")], "serif")
        bake_texts(cv, [("SPECIALE", cv.W / 2, cv.H * 0.825, cv.W * 0.35, cv.H * 0.04, "#F1E9DA"),
                        ("PIZZORRO - 2 Pizzen", cv.W / 2, cv.H * 0.04, cv.W * 0.5, cv.H * 0.04, "#6B3E26")])
    P_box(D, "tk_pizza", 30, 7, 30, pizza, body="#F1E9DA", band="#C8102E")
    P_box(D, "tk_pizza_liegend", 30, 30, 7, pizza, body="#F1E9DA", lying=True, band="#C8102E")
    def eis_top(cv):
        cv.a[:] = _rgba("#F2EAD6"); C(cv, 0.5, 0.5, 0.2, "#B01E23")
        bake_texts(cv, [("MUCCINO", cv.W / 2, cv.H * 0.5, cv.W * 0.32, cv.H * 0.1, "#F2EAD6"),
                        ("Premium Vanille Cookie", cv.W / 2, cv.H * 0.15, cv.W * 0.8, cv.H * 0.08, "#5A1A14")])
        B(cv, 0.5, 0.82, 0.4, 0.08, 20, ["#E8D8B0", "#6B3E26"], 0.02, 0.04, 3)
    def eis_side(cv):
        cv.a[:] = _rgba("#5A1A14")
        bake_texts(cv, [("MUCCINO PREMIUM", cv.W / 2, cv.H * 0.5, cv.W * 0.85, cv.H * 0.3, "#F2EAD6")])
    tuv, suv = D.lab(0.18, 0.12, eis_top), D.lab(0.18, 0.09, eis_side)
    mb = MB(); box_uv(mb, (0.18, 0.12, 0.088), D.lm, suv, cmat("#5A1A14", 0.4), back_uv=True, open_top=True)
    mb.quad_uv([(-0.088, -0.058, 0.0885), (0.088, -0.058, 0.0885), (0.088, 0.058, 0.0885), (-0.088, 0.058, 0.0885)], tuv, D.lm)
    mb.box((0.184, 0.124, 0.006), (0, 0, 0.088), pmat("Glass"))
    mk(D, "tk_premiumeis", mb, (0.184, 0.124, 0.091), "#B01E23")

# ---------------------------------------------------------------- 4.5 Suesswaren und Snacks
def real_sweets(D):
    def alpen(cv):
        cv.vgrad("#2B5FB0", "#9CCBEA")
        PG(cv, [(0.0, 0.25), (0.15, 0.55), (0.3, 0.35), (0.45, 0.62), (0.6, 0.38), (0.75, 0.5), (1, 0.3), (1, 0), (0, 0)], "#F4F2EE")
        R(cv, 0.72, 0.05, 0.82, 0.3, "#DDE8F2"); R(cv, 0.84, 0.08, 0.95, 0.2, "#5A3320")
        bake_texts(cv, [("Alpenmilch", cv.W / 2, cv.H * 0.70, cv.W * 0.95, cv.H * 0.28, "#F4F2EE")], "script")
        bake_texts(cv, [("Chocamour", cv.W * 0.18, cv.H * 0.92, cv.W * 0.3, cv.H * 0.1, "#F4F2EE")], "script")
    P_box(D, "sue_choc_alpenmilch", 17, 8, 1, alpen, body="#2B5FB0", lying=True, band="#2B5FB0")
    def nuss(cv):
        cv.a[:] = _rgba("#4A2A18"); R(cv, 0, 0, 1, 0.14, "#C9A24A"); B(cv, 0.8, 0.35, 0.12, 0.15, 5, ["#B07A3A"], 0.08, 0.12, 2)
        bake_texts(cv, [("Haselnuss", cv.W * 0.45, cv.H * 0.62, cv.W * 0.7, cv.H * 0.26, "#C9A24A")], "script")
        bake_texts(cv, [("Chocamour", cv.W * 0.18, cv.H * 0.92, cv.W * 0.3, cv.H * 0.1, "#F4F2EE")], "script")
    P_box(D, "sue_choc_haselnuss", 17, 8, 1, nuss, body="#4A2A18", lying=True, band="#4A2A18")
    def rahm(cv):
        cv.a[:] = _rgba("#B01E23"); B(cv, 0.78, 0.35, 0.15, 0.18, 6, ["#E8C890", "#C8A060"], 0.07, 0.1, 3)
        bake_texts(cv, [("Rahm-Mandel", cv.W * 0.42, cv.H * 0.62, cv.W * 0.7, cv.H * 0.24, "#F4F2EE")], "script")
        bake_texts(cv, [("Chocamour 200 g", cv.W * 0.25, cv.H * 0.9, cv.W * 0.4, cv.H * 0.08, "#F4F2EE")])
    P_box(D, "sue_choc_rahmmandel", 21, 10, 1.5, rahm, body="#B01E23", lying=True, band="#B01E23")
    def mos(cv):
        cv.a[:] = _rgba("#151515"); R(cv, 0.04, 0.12, 0.45, 0.88, "#B01E23"); R(cv, 0.12, 0.35, 0.37, 0.6, "#3B2416")
        cv.frame(0.002, 0.002, cv.W - 0.002, cv.H - 0.002, 0.003, "#C9A24A")
        bake_texts(cv, [("MOSBERG ROT", cv.W * 0.68, cv.H * 0.5, cv.H * 0.9, cv.W * 0.09, "#C9A24A", 90)], "serif")
        bake_texts(cv, [("Edel-Bitter", cv.W * 0.86, cv.H * 0.5, cv.H * 0.8, cv.W * 0.06, "#C9A24A", 90)], "serif")
    P_box(D, "sue_mosberg", 18, 8, 1.3, mos, body="#151515", lying=True, band="#151515")
    def oct_top(cv):
        cv.a[:] = _rgba("#B01E23"); cv.ring(cv.W / 2, cv.H / 2, cv.W * 0.42, cv.W * 0.46, "#C9A24A")
        for k in range(6):
            a = k * math.pi / 3
            C(cv, 0.5 + 0.18 * math.cos(a), 0.45 + 0.18 * math.sin(a), 0.06, "#3B2416")
        bake_texts(cv, [("MOSBERG ROT", cv.W / 2, cv.H * 0.72, cv.W * 0.55, cv.H * 0.09, "#C9A24A")], "serif")
        bake_texts(cv, [("Pralinen", cv.W / 2, cv.H * 0.2, cv.W * 0.35, cv.H * 0.07, "#C9A24A")], "serif")
    uv = D.lab(0.21, 0.21, oct_top)
    mb = MB(); rm = cmat("#B01E23", 0.4)
    r = 0.105; seg = 8
    pts = [(r * math.cos(2 * math.pi * (k + 0.5) / seg), r * math.sin(2 * math.pi * (k + 0.5) / seg)) for k in range(seg)]
    u0, v0, u1, v1 = uv
    mb.poly_uv([(x, y, 0.05) for x, y in pts], [(u0 + (u1 - u0) * (x / (2 * r) + 0.5), v0 + (v1 - v0) * (y / (2 * r) + 0.5)) for x, y in pts], D.lm)
    mb.poly([(x, y, 0) for x, y in pts[::-1]], [tuple(range(seg))], rm)
    for k in range(seg):
        (xa, ya), (xb, yb) = pts[k], pts[(k + 1) % seg]
        mb.poly([(xa, ya, 0), (xb, yb, 0), (xb, yb, 0.05), (xa, ya, 0.05)], [(0, 1, 2, 3)], rm)
        mb.poly([(xa * 1.005, ya * 1.005, 0.044), (xb * 1.005, yb * 1.005, 0.044), (xb * 1.005, yb * 1.005, 0.05),
                 (xa * 1.005, ya * 1.005, 0.05)], [(0, 1, 2, 3)], cmat("#C9A24A", 0.3, 0.8))
    mk(D, "sue_pralinen", mb, (0.21, 0.21, 0.05), "#B01E23")
    def duo(cv):
        cv.a[:] = _rgba("#1F4E9E"); R(cv, 0, 0.35, 1, 0.65, "#F4F2EE")
        E(cv, 0.22, 0.5, 0.17, 0.32, "#C8102E")
        for k in range(3):
            C(cv, 0.5 + 0.11 * k, 0.5, 0.28, "#E8C27A"); R(cv, 0.5 + 0.11 * k - 0.05, 0.38, 0.5 + 0.11 * k, 0.62, "#3B2416")
        R(cv, 0.86, 0.38, 0.95, 0.62, "#DDE8F2")
        bake_texts(cv, [("BISCOTELLO", cv.W * 0.22, cv.H * 0.5, cv.W * 0.28, cv.H * 0.14, "#F4F2EE"),
                        ("Schoko-Duo", cv.W * 0.6, cv.H * 0.82, cv.W * 0.5, cv.H * 0.18, "#F4F2EE")])
    P_box(D, "sue_schokoduo", 20, 6, 5, duo, body="#1F4E9E", band="#1F4E9E")

def real_snacks(D):
    def sc(col, txt, sub):
        def p(cv):
            cv.a[:] = _rgba(col)
            C(cv, 0.5, 0.86, 0.09, "#FFCC00"); C(cv, 0.5, 0.86, 0.06, "#D52B1E")
            E(cv, 0.5, 0.3, 0.3, 0.1, "#F2C060")
            bake_texts(cv, [("SUNNY CRUNCH", cv.W / 2, cv.H * 0.75, cv.W * 0.6, cv.H * 0.04, "#FFCC00")])
            bake_texts(cv, [(txt, cv.W / 2, cv.H * 0.56, cv.W * 0.85, cv.H * 0.13, "#F4F2EE")], "script" if txt == "chips" else "bold")
            bake_texts(cv, [(sub, cv.W / 2, cv.H * 0.12, cv.W * 0.8, cv.H * 0.05, "#F4F2EE")])
        return p
    tube(D, "sna_stapelchips_sc", 7.5, 23, sc("#3E8E3A", "chips", "Sour Cream"), "#2E6A2A", "#3E8E3A")
    tube(D, "sna_stapelchips_pap", 7.5, 23, sc("#C8102E", "chips", "Paprika"), "#A00E20", "#C8102E")
    tube(D, "sna_ringe", 7.5, 16, sc("#E8501E", "KARTOFFEL-RINGE", "100 g"), "#C8102E", "#E8501E")

# ---------------------------------------------------------------- 4.6 Fruehstueck, 4.7 Backwaren
def real_breakfast(D):
    def cf(cv):
        cv.a[:] = _rgba("#F4C21B"); R(cv, 0, 0.66, 1, 0.8, "#1F4E9E")
        C(cv, 0.5, 0.33, 0.3, "#F4F2EE"); B(cv, 0.5, 0.36, 0.22, 0.1, 30, ["#E8A030", "#D88A20", "#F2C060"], 0.03, 0.05, 6)
        bake_texts(cv, [("KNUSPERLINO", cv.W / 2, cv.H * 0.73, cv.W * 0.85, cv.H * 0.08, "#F4F2EE"),
                        ("Cornflakes", cv.W / 2, cv.H * 0.88, cv.W * 0.8, cv.H * 0.08, "#1F4E9E")])
    P_box(D, "fru_cornflakes", 19, 7, 28, cf, body="#F4C21B", band="#1F4E9E")
    def gold(cv):
        cv.vgrad("#C9781E", "#E6A33A")
        C(cv, 0.5, 0.55, 0.22, "#F4F2EE"); C(cv, 0.5, 0.57, 0.17, "#5A3320")
        B(cv, 0.5, 0.3, 0.3, 0.06, 10, ["#4A2A18"], 0.04, 0.05, 2)
        R(cv, 0, 0, 1, 0.16, "#4A2A18")
        bake_texts(cv, [("BARISTELLO", cv.W / 2, cv.H * 0.08, cv.W * 0.85, cv.H * 0.08, "#E6A33A"),
                        ("GOLD", cv.W / 2, cv.H * 0.86, cv.W * 0.6, cv.H * 0.1, "#4A2A18")])
    P_box(D, "fru_kaffee_gold", 12, 8, 18, gold, body="#C9781E", band="#C9781E")
    def erd(cv):
        cv.a[:] = _rgba("#C8102E")
        PG(cv, [(0, 0.45), (0.3, 0.55), (0.7, 0.42), (1, 0.52), (1, 0.75), (0.7, 0.62), (0.3, 0.75), (0, 0.65)], "#F4F2EE")
        for k in range(3):
            E(cv, 0.25 + 0.25 * k, 0.24, 0.07, 0.11, "#E02030"); R(cv, 0.25 + 0.25 * k - 0.03, 0.33, 0.25 + 0.25 * k + 0.03, 0.37, "#3F8A2A")
        bake_texts(cv, [("ERDBEER", cv.W / 2, cv.H * 0.6, cv.W * 0.6, cv.H * 0.12, "#C8102E"),
                        ("KONFIHOF", cv.W / 2, cv.H * 0.88, cv.W * 0.5, cv.H * 0.1, "#F4F2EE")])
    r, hh = 0.04, 0.115
    uv = D.lab(math.pi * r, hh * 0.6, erd)
    mb = MB(); fill_ = cmat("#6A0A14", 0.2)
    mb.lathe([(r * 0.95, 0.01), (r * 0.95, hh * 0.8)], fill_, seg=8)
    gl = pmat("Glass")
    mb.lathe([(r, 0), (r, hh * 0.15), (r, hh * 0.75), (r * 0.9, hh * 0.86), (r * 0.9, hh * 0.9)], gl,
             seg=12, uv=uv, uv_rows=(1, 2), mats=[gl, D.lm, gl, gl], ring=True)
    mb.cyl(r * 0.93, hh * 0.1, (0, 0, hh * 0.95), cmat("#C8102E", 0.35), seg=12)
    mb.cyl(r * 0.94, 0.004, (0, 0, hh * 0.905), cmat("#C9A24A", 0.3, 0.9), seg=12)
    mk(D, "fru_konfi_erdbeer", mb, (2 * r, 2 * r, hh), "#C8102E", lod=(uv, "#C8102E"))
    def kraeuter(cv):
        cv.vgrad("#9CCBEA", "#F4F2EE")
        for k in range(5):
            x = 0.62 + 0.07 * (k % 3); y = 0.35 + 0.12 * (k // 3)
            for j in range(8):
                a = j * math.pi / 4
                E(cv, x + 0.03 * math.cos(a), y + 0.06 * math.sin(a), 0.018, 0.035, "#F4F2EE")
            C(cv, x, y, 0.05, "#F2C200")
        bake_texts(cv, [("KENSINGWELL", cv.W * 0.3, cv.H * 0.78, cv.W * 0.5, cv.H * 0.14, "#1F4E9E"),
                        ("Kamille", cv.W * 0.3, cv.H * 0.42, cv.W * 0.45, cv.H * 0.16, "#1F4E9E")])
    P_box(D, "fru_tee_kraeuter", 14, 7, 7, kraeuter, body="#DDE8F2", band="#9CCBEA")

def real_bread(D):
    def toast(cv):
        cv.a[:] = _rgba("#C89A5A")
        for k in range(30):
            R(cv, k / 30, 0.05, k / 30 + 0.004, 0.95, "#A87A3E")
        R(cv, 0, 0, 1, 0.08, "#8A5A2B"); R(cv, 0, 0.92, 1, 1, "#8A5A2B")
        R(cv, 0.28, 0.28, 0.78, 0.74, "#F6F1E4"); R(cv, 0.28, 0.62, 0.78, 0.74, "#F2C200")
        R(cv, 0.62, 0.3, 0.76, 0.42, "#3F8A2A")
        bake_texts(cv, [("GOLDHALM", cv.W * 0.53, cv.H * 0.68, cv.W * 0.3, cv.H * 0.08, "#1F4E9E"),
                        ("SANDWICH", cv.W * 0.46, cv.H * 0.52, cv.W * 0.32, cv.H * 0.12, "#1F4E9E"),
                        ("TOAST", cv.W * 0.46, cv.H * 0.38, cv.W * 0.25, cv.H * 0.12, "#1F4E9E")])
    P_pillow(D, "brt_sandwichtoast", 34, 12, 12, toast, "#E8E0D0", band="#F2C200")
    t = PT["brt_sandwichtoast"]
    mb = MB(); mb.add_mesh(t["obj"].data, Matrix.Identity(4))
    mb.cyl(0.006, 0.012, (0.176, 0, 0.06), cmat("#1F4E9E", 0.4), seg=6, axis='X')
    mb.cyl(0.004, 0.03, (0.195, 0, 0.06), cmat("#E8E0D0", 0.2), seg=6, axis='X', r2=0.012)
    mk(D, "brt_sandwichtoast", mb, (0.37, 0.12, 0.12), "#F2C200", kind="bag")
    def eti(cv):
        cv.a[:] = _rgba("#F4F2EE"); cv.ring(cv.W / 2, cv.H / 2, cv.W * 0.42, cv.W * 0.5, "#1F4E9E")
        bake_texts(cv, [("6 Berliner", cv.W / 2, cv.H * 0.55, cv.W * 0.7, cv.H * 0.16, "#1F4E9E"),
                        ("GOLDHALM", cv.W / 2, cv.H * 0.35, cv.W * 0.6, cv.H * 0.1, "#E2A925")])
    uv = D.lab(0.07, 0.07, eti)
    mb = MB(); br = pmat("Berliner")
    box_uv(mb, (0.26, 0.17, 0.07), D.lm, None, pmat("Glass"))
    for ix in range(3):
        for iy in range(2):
            mb.sphere(0.5, (-0.085 + 0.085 * ix, -0.042 + 0.084 * iy, 0.036), br, seg=6, rings=4, scale=(0.08, 0.08, 0.06))
    disc_uv(mb, 0.035, 0.0705, uv, D.lm, seg=10)
    mk(D, "brt_berliner6", mb, (0.26, 0.17, 0.07), "#E2A925")

# ---------------------------------------------------------------- 4.8 Trockene LM, Konserven; 4.9 Getraenke
def real_dry_cans(D, part):
    if part == "tro":
        def sp(cv):
            cv.a[:] = _rgba("#1F3F8F"); R(cv, 0.15, 0.05, 0.85, 0.22, "#F2DC9A")
            for k in range(7):
                R(cv, 0.2 + 0.09 * k, 0.05, 0.215 + 0.09 * k, 0.22, "#E8C870")
            bake_texts(cv, [("SPAGHETTI", cv.W * 0.5, cv.H * 0.58, cv.H * 0.6, cv.W * 0.5, "#F4F2EE", 90)])
            bake_texts(cv, [("CUCINELLA", cv.W / 2, cv.H * 0.95, cv.W * 0.9, cv.H * 0.03, "#F4F2EE")])
            italia(cv, 0.24, 0.26)
        P_box(D, "tro_spaghetti", 7, 4, 27, sp, body="#1F3F8F", band="#1F3F8F")
    else:
        def eintopf(cv):
            cv.a[:] = _rgba("#F4F2EE"); R(cv, 0, 0.62, 1, 1, "#C8102E")
            plate(cv, 0.5, 0.33, 0.26, ["#8A4A2A", "#C8402E", "#EB7A1E", "#5FA032"], 5)
            bake_texts(cv, [("KESSELHOF", cv.W / 2, cv.H * 0.9, cv.W * 0.7, cv.H * 0.12, "#F4F2EE"),
                            ("Fleischbällchen-Topf", cv.W / 2, cv.H * 0.72, cv.W * 0.9, cv.H * 0.11, "#F4F2EE")])
        P_cyl(D, "kon_erbseneintopf", 9.9, 11.9, eintopf, body="#C8CCD0", top="#C8CCD0", metal=1.0, ring=True,
              band="#C8102E", rough=0.3, lab=(0.08, 0.92))

def real_drinks(D):
    # Abschnitt 8: Budget ueberschritten -> PET-Taille gestrichen (Profil 6 statt 7 Punkte)
    prof_cola = [(4.5, 0), (4.5, 14), (4.5, 22), (2.0, 30), (1.6, 33)]
    def cola(cv):
        cv.a[:] = _rgba("#C8102E"); R(cv, 0, 0, 1, 0.45, "#151515")
        bake_texts(cv, [("STREAM", cv.W / 2, cv.H * 0.6, cv.W * 0.75, cv.H * 0.28, "#F4F2EE", 12)], "script")
    pet_six(D, "get_cola", prof_cola, "#2A1208", cola, "#C8102E", (1, 2), "#C8102E")
    def limo(cv):
        cv.a[:] = _rgba("#F4F2EE"); C(cv, 0.8, 0.35, 0.22, "#F5A21B"); C(cv, 0.8, 0.35, 0.18, "#F8C850")
        PG(cv, [(0.85, 1), (1, 1), (1, 0.75)], "#3F9A3A")
        bake_texts(cv, [("Stream", cv.W * 0.4, cv.H * 0.62, cv.W * 0.6, cv.H * 0.3, "#1F4E9E", 12)], "script")
        bake_texts(cv, [("Orange", cv.W * 0.4, cv.H * 0.2, cv.W * 0.4, cv.H * 0.14, "#1F4E9E")])
    pet_six(D, "get_limo", prof_cola, "#F5B21B", limo, "#F28C1E", (1, 2), "#F28C1E")
    def pils(cv):
        cv.a[:] = _rgba("#4A2A10"); E(cv, 0.5, 0.5, 0.42, 0.45, "#F4F2EE"); cv.ring(cv.W / 2, cv.H / 2, cv.H * 0.36, cv.H * 0.42, "#1F4E9E")
        PG(cv, [(0.4, 0.6), (0.44, 0.75), (0.5, 0.64), (0.56, 0.75), (0.6, 0.6)], "#C9A24A")
        bake_texts(cv, [("KRONENKARL", cv.W / 2, cv.H * 0.42, cv.W * 0.5, cv.H * 0.12, "#1F4E9E"),
                        ("Pils", cv.W / 2, cv.H * 0.27, cv.W * 0.25, cv.H * 0.1, "#1F4E9E")])
    prof_pils = [(3.3, 0), (3.3, 7), (3.3, 14), (1.5, 20), (1.5, 24)]
    pet_six(D, "get_pils", prof_pils, "#5A3010", pils, "#1F4E9E", (1, 2), "#1F4E9E")
    def oj_front(cv):
        cv.a[:] = _rgba("#F2EBDA"); R(cv, 0.05, 0.86, 0.32, 0.97, "#C8102E")
        for (x, y, r) in ((0.35, 0.35, 0.22), (0.68, 0.45, 0.2), (0.5, 0.18, 0.16)):
            C(cv, x, y, r, "#F29A1E"); C(cv, x, y, r * 0.85, "#F8C850")
            for j in range(8):
                a = j * math.pi / 4
                PL(cv, [(x, y), (x + r * 0.8 * math.cos(a) * min(cv.W, cv.H) / cv.W, y + r * 0.8 * math.sin(a) * min(cv.W, cv.H) / cv.H)], 0.01, "#F29A1E")
        bake_texts(cv, [("RIO D'ARGENTO", cv.W * 0.6, cv.H * 0.91, cv.W * 0.5, cv.H * 0.04, "#151515"),
                        ("Orangensaft", cv.W / 2, cv.H * 0.75, cv.W * 0.85, cv.H * 0.07, "#151515")])
    def oj_side(cv):
        cv.a[:] = _rgba("#F2EBDA"); R(cv, 0.3, 0, 0.7, 1, "#F7D417")
        bake_texts(cv, [("Direktsaft Premium", cv.W / 2, cv.H / 2, cv.H * 0.8, cv.W * 0.3, "#151515", 90)])
    carton(D, "get_saft_orange", 7, 7, 21, oj_front, "#F29A1E", gable=0.0, body="#F2EBDA", side_paint=oj_side,
           cap_d=3.0, band="#F29A1E")
    def nek(cv):
        cv.a[:] = _rgba("#F4F2EE"); C(cv, 0.75, 0.5, 0.3, "#F29A1E"); C(cv, 0.75, 0.5, 0.24, "#F8C850")
        bake_texts(cv, [("RIO D'ARGENTO", cv.W * 0.35, cv.H * 0.7, cv.W * 0.55, cv.H * 0.14, "#152A5A"),
                        ("Orangennektar", cv.W * 0.35, cv.H * 0.35, cv.W * 0.55, cv.H * 0.14, "#152A5A")])
    P_lathe(D, "get_nektar", [(4.3, 0), (4.5, 1), (4.5, 8), (4.5, 20), (2.2, 27), (1.6, 29), (1.7, 31)], nek,
            [pet("#F29A1E", 0.85), pet("#F29A1E", 0.85), "LAB", pet("#F29A1E", 0.85), pet("#F29A1E", 0.85), "#F28C1E"],
            (2, 3), 9, 31, band="#F29A1E", lod_body="#F29A1E")

# ---------------------------------------------------------------- refine_products()
def strip_bottom(me):
    """Bodenflaeche (liegt auf dem Regal, nie sichtbar) aus LOD- und Tray-Vorlagen entfernen: spart 2 Dreiecke je Instanz."""
    bm = bmesh.new(); bm.from_mesh(me)
    zmin = min((v.co.z for v in bm.verts), default=0.0)
    dead = [f for f in bm.faces if f.normal.z < -0.99 and all(abs(v.co.z - zmin) < 0.0015 for v in f.verts)]
    if dead:
        bmesh.ops.delete(bm, geom=dead, context='FACES_ONLY')
        bm.to_mesh(me)
    bm.free()
    return len(dead)

def bevel_templates():
    """Fasen 2 mm (1 Segment) an scharfen Kanten aller Waren-Vorlagen; nur wenn die Grenze
    (300 Dreiecke, Flaschen/Beutel 500) eingehalten bleibt. Duplikate/Instanzen erben das automatisch."""
    for key, t in list(PT.items()):
        if key.endswith("_LOD") or key.startswith(("Tray_", "Foil_", "Tag_", "Sign_")):
            continue
        me = t["obj"].data
        lim = 500 if t.get("kind") in ("bag", "bottle") else 300
        if not t["lod"] and (key + "_LOD") not in PT:
            # verdeckte Reihen: einfache Form als _LOD-Vorlage (bis 40 Dreiecke ungefast mit Etikett - flache
            # Kuehlware sieht man von oben auch hinten -, sonst Box in Markenfarbe)
            if mesh_tris(me) <= 20 or (mesh_tris(me) <= 40 and t["dims"][2] <= 0.06):
                lme = me.copy()
            else:
                lb = MB(); box_uv(lb, t["dims"], None, None, cmat(t["band"], 0.5)); lme = lb.mesh("TMP_LOD")
            lme.name = "NP_T_" + key + "_LOD"
            PT[key + "_LOD"] = {"obj": obj("NP_T_" + key + "_LOD", lme, COLL["N_PRODUCT_TEMPLATES"]),
                                "dims": t["dims"], "lod": False, "band": t["band"], "tris": mesh_tris(lme)}
            t["lod"] = True
        bm = bmesh.new(); bm.from_mesh(me)
        edges = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0.0) > 1.0 and e.calc_length() > 0.008]
        if not edges:
            bm.free(); continue
        off = min(0.002, 0.15 * min(t["dims"]))
        try:
            bmesh.ops.bevel(bm, geom=edges, offset=off, offset_type='OFFSET', segments=1, profile=0.5,
                            affect='EDGES', clamp_overlap=True)
        except Exception:
            bm.free(); STATS["bevel_skip"] += 1; continue
        tris = sum(len(f.verts) - 2 for f in bm.faces)
        if tris <= lim:
            bm.to_mesh(me); t["tris"] = tris; STATS["bevel"] += 1
        else:
            STATS["bevel_skip"] += 1
        bm.free()

def upgrade_materials():
    """Roughness-Map: leichtes Rauschen (Noise Scale 80, +-0.05) auf allen Waren-Materialien."""
    mats = set()
    for t in PT.values():
        for m in t["obj"].data.materials:
            if m:
                mats.add(m)
    n = 0
    for m in mats:
        if not m.node_tree or m.get("pn_rough"):
            continue
        b = bsdf(m)
        if not b or b.inputs["Roughness"].is_linked:
            continue
        r = b.inputs["Roughness"].default_value
        nt = m.node_tree
        nz = tex_node(nt, "ShaderNodeTexNoise", Scale=80.0)
        nt.links.new(obj_coords(nt), nz.inputs["Vector"])
        nt.links.new(_math(nt, 'ADD', r - 0.05, _math(nt, 'MULTIPLY', nz.outputs["Fac"], 0.10)), b.inputs["Roughness"])
        m["pn_rough"] = 1; n += 1
    return n

WHITE_CAP = np.array([0xF4, 0xF2, 0xEE]) / 255.0

def paint_cell(W, H, paint, base, px):
    cv = Canvas(W, H, base, px, px)
    paint(cv)
    a = cv.a
    lum = (a[..., 0] * 0.2126 + a[..., 1] * 0.7152 + a[..., 2] * 0.0722)[..., None]
    a[..., :3] = a[..., :3] * 0.9 + lum * 0.1                  # 10 % entsaettigen
    a[..., :3] = np.minimum(a[..., :3], WHITE_CAP)             # Weiss nie reines #FFFFFF
    return a

def pack_atlases(max_label_atlases=7):
    """Etiketten aller Abteilungen in hoechstens 7 Atlanten (+ ATLAS_PREIS = 8). Augenhoehe (Boeden 1.15/1.50)
    und alle ✓-Waren mit 512 px (ATLAS_EYE_LEVEL_*), Rest 256 px (ATLAS_*). UVs der Vorlagen werden umgerechnet."""
    ph = {D.atlas.mat: D for D in DEPTS.values()}
    labels = {}                                   # (dept, idx) -> set(owner keys)
    for me in bpy.data.meshes:
        if not any(m in ph for m in me.materials):
            continue
        owner = me.name[5:] if me.name.startswith("NP_T_") else me.name
        owner = owner[:-4] if owner.endswith("_LOD") else owner
        uvl = me.uv_layers.active
        for p in me.polygons:
            m = me.materials[p.material_index]
            if m not in ph:
                continue
            D = ph[m]; per = D.atlas.per
            us = [uvl.data[li].uv for li in p.loop_indices]
            u = sum(x.x for x in us) / len(us); v = sum(x.y for x in us) / len(us)
            idx = int(v * per) * per + int(u * per)
            labels.setdefault((D.key, idx), set()).add(owner)
    eye = {k for k, own in labels.items() if own & (EYE_TPL | CHECKED)}
    checked = {k for k, own in labels.items() if own & CHECKED}
    cap = max_label_atlases * 64
    order = sorted(eye - checked)
    while 4 * len(eye) + (len(labels) - len(eye)) > cap and order:
        eye.discard(order.pop())
    n_eye_atl = math.ceil(len(eye) / 16)
    # Belegung: 512er-Bloecke zuerst in den EYE-Atlanten, danach 256er in freie Felder aller Atlanten
    atl = []          # [name, occupancy 8x8]
    for i in range(n_eye_atl):
        atl.append([f"ATLAS_EYE_LEVEL_{i + 1}", np.zeros((8, 8), bool)])
    place = {}
    ai = 0
    for k in sorted(eye):
        while True:
            occ = atl[ai][1]
            spot = next(((r, c) for r in range(0, 8, 2) for c in range(0, 8, 2) if not occ[r:r + 2, c:c + 2].any()), None)
            if spot:
                occ[spot[0]:spot[0] + 2, spot[1]:spot[1] + 2] = True
                place[k] = (ai, spot[0], spot[1], 2)
                break
            ai += 1
    for k in sorted(set(labels) - eye):
        spot = None
        for ai, (nm, occ) in enumerate(atl):
            free = np.argwhere(~occ)
            if len(free):
                spot = (ai, int(free[0][0]), int(free[0][1])); break
        if spot is None:
            atl.append([f"ATLAS_{len(atl) - n_eye_atl + 1}", np.zeros((8, 8), bool)])
            spot = (len(atl) - 1, 0, 0)
        atl[spot[0]][1][spot[1], spot[2]] = True
        place[k] = (spot[0], spot[1], spot[2], 1)
    if len(atl) > max_label_atlases:
        print(f"  WARNUNG: {len(atl)} Etiketten-Atlanten (Grenze {max_label_atlases})")
    arrs = [np.ones((2048, 2048, 4), np.float32) for _ in atl]
    for (dk, idx), (ai, r, c, s) in place.items():
        W, H, paint, base = DEPTS[dk].atlas.cells[idx]
        px = 256 * s
        arrs[ai][r * 256:r * 256 + px, c * 256:c * 256 + px] = paint_cell(W, H, paint, base, px)
    amats = []
    for (nm, occ), arr in zip(atl, arrs):
        img = canvas_image(nm, arr)
        m = image_mat("MAT_P_PrintCard_" + nm, img, rough=0.45)
        b = bsdf(m)
        for k in ("Specular IOR Level", "Specular"):
            if k in b.inputs:
                b.inputs[k].default_value = 0.4
                break
        amats.append(m)
    # UVs umrechnen und Material tauschen
    for me in bpy.data.meshes:
        if not any(m in ph for m in me.materials):
            continue
        uvl = me.uv_layers.active
        slot = {}
        for p in me.polygons:
            m = me.materials[p.material_index]
            if m not in ph:
                continue
            D = ph[m]; per = D.atlas.per
            us = [uvl.data[li].uv for li in p.loop_indices]
            u = sum(x.x for x in us) / len(us); v = sum(x.y for x in us) / len(us)
            cr, cc = int(v * per), int(u * per)
            ai, r, c, s = place[(D.key, cr * per + cc)]
            for li in p.loop_indices:
                uu, vv = uvl.data[li].uv
                lu, lv = uu * per - cc, vv * per - cr
                uvl.data[li].uv = ((c + lu * s) / 8, (r + lv * s) / 8)
            am = amats[ai]
            if am.name not in slot:
                if am.name not in [x.name for x in me.materials if x]:
                    me.materials.append(am)
                slot[am.name] = [x.name if x else "" for x in me.materials].index(am.name)
            p.material_index = slot[am.name]
    for m in list(ph):
        bpy.data.materials.remove(m)
    return len(atl), len(eye), len(labels) - len(eye), len(checked)

ATLAS_INFO = {}

def refine_products():
    """Teil 4: Nacharbeit an den Vorlagen (alle Instanzen aendern sich mit)."""
    bevel_templates()
    for key, t in PT.items():
        if key.endswith("_LOD") or key.startswith("Tray_"):
            strip_bottom(t["obj"].data)
    nmat = upgrade_materials()
    na, ne, nn, nc = pack_atlases()
    PA.finish()
    for D in DEPTS.values():          # jetzt erst die Instanzen (verdeckte Ware -> _LOD-Vorlagen)
        D.finish(force=True)
    sc = bpy.context.scene
    try:
        sc.view_settings.view_transform = 'AgX'
    except Exception:
        pass
    look = None
    for cand in ("AgX - Medium High Contrast", "Medium High Contrast", "AgX - Base Contrast", "Medium Contrast"):
        try:
            sc.view_settings.look = cand; look = cand; break
        except Exception:
            continue
    ATLAS_INFO.update(dict(atlases=na + 1, eye=ne, normal=nn, checked=nc, mats=nmat, look=look))
    log(f"Teil 4: {STATS['bevel']} Vorlagen gefast, {nmat} Materialien mit Roughness-Map, "
        f"{na} Etiketten-Atlanten + ATLAS_PREIS ({ne} x 512 px, {nn} x 256 px), Look {look}")

# ---------------------------------------------------------------- Ablauf Teil 3
DEPARTMENTS = [("og", "OBST_GEMUESE", build_produce), ("ff", "FRISCH_FERTIG", build_fresh_to_go),
               ("bak", "BACKSTATION", build_bakery), ("brt", "BACKWAREN", build_bread_packed),
               ("fru", "FRUEHSTUECK", build_breakfast), ("sue", "SUESSWAREN", build_sweets),
               ("tro", "TROCKENE_LM", build_dry), ("kon", "KONSERVEN", build_cans), ("sna", "SNACKS", build_snacks),
               ("get", "GETRAENKE", build_drinks), ("wei", "WEIN", build_wine), ("fis", "FISCH", build_fish),
               ("fle", "FLEISCH", build_meat), ("wur", "WURST", build_sausage), ("kae", "KAESE_MILCH", build_dairy),
               ("tk", "TIEFKUEHL", build_frozen), ("hau", "HAUSHALT", build_household), ("tie", "TIERNAHRUNG", build_pet),
               ("kas", "KASSE", build_checkout_goods), ("fw", "AKTION_FEUERWERK", build_fireworks_promo)]

def build_products():
    global PA
    new_coll("N_PRODUCT_TEMPLATES", hidden=True)
    new_coll("N_PRODUCTS")
    if REAL:
        PA = PriceAtlas()
    for key, cname, fn in DEPARTMENTS:
        if key in SKIP:
            continue
        t = time.time()
        D = Dept(key, cname)
        fn(D)
        D.finish()
        log(f"  Abteilung {cname}: {D.n} Waren ({D.atlas.i} Etiketten, {time.time() - t:.1f} s)")

def check_products():
    print("---- Abnahme Teil 3 ----")
    big = [(k, v["tris"]) for k, v in PT.items() if v["tris"] > 300]
    print(f"  {len([k for k in PT if not k.startswith(('Tray_', 'Foil_')) and not k.endswith('_LOD')])} Waren-Vorlagen, "
          f"{len([k for k in PT if k.startswith('Tray_')])} Tray-Groessen; ueber 300 Dreiecke: {big or 'keine'}")
    total = 0
    for key, D in DEPTS.items():
        t = count_tris(["NP_" + D.cname])
        total += t
        print(f"  NP_{D.cname:18s} {D.n:6d} Instanzen  {t:9,d} Dreiecke")
    print(f"  Waren gesamt: {total:,} Dreiecke (Budget 1.200.000) {'OK' if total < 1200000 else 'ZU VIEL'}")
    if SQUEEZED:
        print("  Gestaucht (Ware hoeher als das Fach):", ", ".join(f"{k} x{v}" for k, v in sorted(SQUEEZED.items())))
    def n(dk, key):
        return len(DEPTS[dk].pl.get(key, [])) if dk in DEPTS else 0
    print(f"  Silvester-Bezug: Sekt-Kartons {n('get', 'get_sekt')}, Fondue {n('fle', 'fle_fondue')}, "
          f"Raclette {n('fle', 'fle_raclette')}, Party-Snacks {n('tk', 'tk_partysnacks')}, Berliner {n('bak', 'bk_berliner')}, "
          f"Kartoffelsalat {n('ff', 'ff_kartoffelsalat') + n('ff', 'ff_kartoffelsalat_LOD')}, "
          f"Feuerwerk auf {len(SLOTS.get('PROMO', []))} Aktionstischen")

def product_cameras():
    cam("NP_Eingang", (2.7, 5.0, 1.6), (2.7, 20.0, 1.1), lens=20)
    cam("NP_OG", (11.9, 7.5, 1.6), (11.9, 0.0, 0.8), lens=20)
    cam("NP_Kuehl", (14, 27.5, 1.6), (14, 35.0, 1.0), lens=20)
    cam("NP_TK", (25.0, 12, 1.6), (35.0, 12, 1.0), lens=20)
    for f, k in (("nord_ware_eingang", "NP_Eingang"), ("nord_ware_og", "NP_OG"), ("nord_ware_kuehl", "NP_Kuehl"),
                 ("nord_ware_tk", "NP_TK")):
        RENDERS.append((f, k, None, (1600, 900)))
    if REAL:     # Teil 4: Nahaufnahmen 50 mm, 0.8 m vor dem Regal, Augenhoehe 1.6
        for f, k, loc, tgt in (("nord_nah_milch", "NP_Nah_Milch", (25.9, 21.75, 1.6), (26.7, 21.75, 1.25)),
                               ("nord_nah_chips", "NP_Nah_Chips", (18.9, 14.925, 1.6), (18.1, 14.925, 1.2)),
                               ("nord_nah_wurst", "NP_Nah_Wurst", (11.55, 28.5, 1.6), (11.55, 29.3, 1.15)),
                               ("nord_nah_getraenke", "NP_Nah_Getraenke", (20.1, 16.9, 1.6), (20.9, 16.9, 0.9))):
            cam(k, loc, tgt, lens=50)
            RENDERS.append((f, k, None, (1600, 900)))

def check_refine():
    print("---- Abnahme Teil 4 ----")
    placed = set()
    for D in DEPTS.values():
        placed |= {k[:-4] if k.endswith("_LOD") else k for k in D.pl}
    miss = sorted(k for k in CHECKED if k not in placed)
    print(f"  ✓-Waren mit neuer Form: {len(CHECKED) - len(miss)} von {len(CHECKED)} im Regal" + (f", fehlen: {miss}" if miss else ""))
    lim = [(k, v["tris"]) for k, v in PT.items() if v["tris"] > (500 if v.get("kind") in ("bag", "bottle") else 300)
           and not k.startswith(("Tray_", "Foil_", "Sign_"))]
    print(f"  Fasen: {STATS['bevel']} Vorlagen, ohne Fase (Grenze): {STATS['bevel_skip']}; ueber Grenze: {lim or 'keine'}")
    print(f"  Atlanten: {ATLAS_INFO.get('atlases')} (Grenze 8) - {ATLAS_INFO.get('eye')} Etiketten 512 px, "
          f"{ATLAS_INFO.get('normal')} Etiketten 256 px; Look: {ATLAS_INFO.get('look')}")
    signs = sum(len(v) for D in DEPTS.values() for k, v in D.pl.items() if k.startswith("Sign_"))
    disp = sum(len(v) for D in DEPTS.values() for k, v in D.pl.items() if k.startswith("Tray_") and k.count("_") == 4)
    print(f"  Preisschilder: {STATS['tags']} (je Sorte), rote Aktionsschilder: {signs}, Display-Kartons: {disp}, "
          f"umgekippte/verkehrte Einzelstuecke: {STATS['topple']}")
    print(f"  Preisleisten: {PRICE_RAIL_COLOR} (Gondeln A1/A3 dunkelgrau)" if PRICE_RAIL_COLOR == "mix30" else
          f"  Preisleisten: {PRICE_RAIL_COLOR}")

# =============================================================== Licht, Welt, Kameras, Renders
CAMS = {}
RENDERS = []      # (dateiname, kamera-key, ausblenden-funktion, aufloesung)

def cam(key, loc, tgt=None, lens=24, rot=None, ortho=None):
    cd = bpy.data.cameras.new("CAM_" + key)
    cd.clip_end = 400; cd.clip_start = 0.05
    if ortho:
        cd.type = 'ORTHO'; cd.ortho_scale = ortho
    else:
        cd.lens = lens
    c = bpy.data.objects.new("CAM_" + key, cd)
    c.location = loc
    COLL["N_LIGHTS"].objects.link(c)
    if tgt is not None:
        look_at(c, tgt)
    if rot is not None:
        c.rotation_euler = rot
    CAMS[key] = c
    return c

def setup_world_render():
    sc = bpy.context.scene
    world = bpy.data.worlds.new("World_29_12_0600")
    sc.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (*hexcol("#05070D"), 1)
    bg.inputs["Strength"].default_value = 0.3
    for eng in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
        try:
            sc.render.engine = eng
            break
        except TypeError:
            continue
    ee = sc.eevee
    for attr, val in (("taa_render_samples", 32), ("use_raytracing", True),
                      ("shadow_pool_size", '2048'), ("use_shadows", True)):
        try:
            setattr(ee, attr, val)
        except Exception:
            pass
    sc.render.resolution_x = 1600
    sc.render.resolution_y = 900
    sc.render.image_settings.file_format = 'PNG'
    try:
        sc.view_settings.view_transform = 'AgX'
    except Exception:
        pass

def exterior_cameras():
    cam("N_Front", (-12, -32, 1.7), (14, 0, 3), lens=28)
    cam("N_Entrance", (8, -9, 1.7), (8, 0, 2.4), lens=22)
    cam("N_Top", (22.0, -5.2, 90), rot=(0, 0, 0), ortho=78)
    RENDERS.append(("nord_aussen_front", "N_Front", None, (1600, 900)))
    RENDERS.append(("nord_aussen_eingang", "N_Entrance", None, (1600, 900)))
    RENDERS.append(("nord_top", "N_Top", None, (1300, 1400)))

def render_all():
    os.makedirs(RENDER_DIR, exist_ok=True)
    sc = bpy.context.scene
    only = os.environ.get("PN_RENDER_ONLY")
    only = set(only.split(",")) if only else None
    for fname, key, hide_fn, res in RENDERS:
        if only and fname not in only:
            continue
        hidden = hide_fn() if hide_fn else []
        for o in hidden:
            o.hide_render = True
        sc.camera = CAMS[key]
        sc.view_settings.exposure = -1.2 if fname == "nord_innen_top" else 0.0
        sc.render.resolution_x, sc.render.resolution_y = res
        sc.render.filepath = os.path.join(RENDER_DIR, fname + ".png")
        t = time.time()
        bpy.ops.render.render(write_still=True)
        log(f"Gerendert: {fname}.png ({time.time() - t:.0f} s)")
        for o in hidden:
            o.hide_render = False

# =============================================================== Pruefungen
def mesh_tris(me):
    return sum(len(p.vertices) - 2 for p in me.polygons)

TRI_TOTALS = {}

def count_tris(coll_names):
    """Dreiecke der sichtbaren Objekte dieser Collections inkl. Geometry-Nodes-Instanzen
    (einmal je Collection ueber alle Instanzen gezaehlt, danach aus dem Zwischenspeicher)."""
    if not TRI_TOTALS:
        dg = bpy.context.evaluated_depsgraph_get()
        cache = {}
        for inst in dg.object_instances:
            src = inst.parent if inst.is_instance else inst.object
            src = src.original if src else None
            if src is None or not src.users_collection:
                continue
            ob = inst.object
            if ob.type != 'MESH':
                continue
            key = ob.data.name if inst.is_instance else ob.name
            if key not in cache:
                cache[key] = mesh_tris(ob.data)
            cn = src.users_collection[0].name
            TRI_TOTALS[cn] = TRI_TOTALS.get(cn, 0) + cache[key]
    return sum(TRI_TOTALS.get(n, 0) for n in coll_names)

def brand_check():
    bad = []
    words = ("aldi", "lidl", "nutella", "coca", "milka", "haribo", "lindt", "barilla", "kerrygold",
             "rewe", "edeka", "penny", "netto")
    for coll in (bpy.data.objects, bpy.data.materials, bpy.data.meshes, bpy.data.images):
        for d in coll:
            if any(w in d.name.lower() for w in words):
                bad.append(d.name)
    return bad

def check_exterior():
    print("---- Abnahme Teil 1 ----")
    o = bpy.data.objects["N_Slab"]
    print(f"  Gebaeude {o.dimensions.x:.1f} x {o.dimensions.y:.1f} m, Attika-Oberkante "
          f"{max((bpy.data.objects['N_Attika_Cap'].matrix_world @ Vector(c)).z for c in bpy.data.objects['N_Attika_Cap'].bound_box):.2f} m")
    print(f"  Mullions: {len([o for o in bpy.data.objects if o.name.startswith('N_Mullion_')])}, "
          f"Fenster Lager: {len([o for o in bpy.data.objects if o.name.startswith('N_Window_Band_')])}, "
          f"PV-Module: {len([o for o in bpy.data.objects if o.name.startswith('N_PV_') and 'Rail' not in o.name])}")
    print(f"  Stellplaetze: {len(STALLS)} (Behinderte {sum(1 for s in STALLS if s[4] == 'dis')}, "
          f"Eltern-Kind {sum(1 for s in STALLS if s[4] == 'fam')}), Autos: {len(COLL['N_CARS'].objects)}")
    t = count_tris(["N_ARCH", "N_FACADE", "N_ENTRANCE", "N_SIGNS", "N_EXTERIOR", "N_CARS"])
    print(f"  Dreiecke Aussenbereich: {t:,} (Budget 300.000) {'OK' if t < 300000 else 'ZU VIEL'}")

def final_checks():
    print("---- Gesamt ----")
    print("  Echte Markennamen gefunden:", brand_check() or "keine")
    nonp = [m.name for m in bpy.data.materials if m.node_tree and
            not any(n.type == 'BSDF_PRINCIPLED' for n in m.node_tree.nodes) and m.users]
    print("  Materialien ohne Principled BSDF:", nonp or "keine")
    print("  Materialien ohne MAT_-Praefix:",
          [m.name for m in bpy.data.materials if not m.name.startswith("MAT_") and m.users] or "keine")

def viewport_shading():
    for scr in bpy.data.screens:
        for area in scr.areas:
            for sp in area.spaces:
                if sp.type == 'VIEW_3D':
                    sp.shading.type = 'MATERIAL'
                    sp.shading.use_scene_lights = False
                    sp.shading.use_scene_world = False
                    sp.clip_end = 500

def save_blend(path):
    viewport_shading()
    if TMP_MAT is not None and TMP_MAT.users == 0:
        bpy.data.materials.remove(TMP_MAT)
    bpy.ops.wm.save_as_mainfile(filepath=path, compress=True)
    log("Gespeichert:", path)

# =============================================================== Ablauf
def main():
    clear_scene(); make_collections(); make_materials()
    build_exterior(); exterior_cameras()
    log("Teil 1 fertig")
    if "2" in PARTS:
        build_fixtures(); interior_cameras()
        log("Teil 2 fertig")
    if "3" in PARTS:
        build_products(); product_cameras()
        log("Teil 3 fertig")
        if REAL:
            refine_products()
            log("Teil 4 fertig")
    setup_world_render()
    blend = os.path.join(HERE, "preisnord.blend")
    save_blend(blend)
    check_exterior()
    if "2" in PARTS:
        check_fixtures()
    if "3" in PARTS:
        check_products()
    if REAL:
        check_refine()
    final_checks()
    if RENDER:
        render_all()
    log("Fertig.")

main()
