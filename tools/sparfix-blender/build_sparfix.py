# Blender-Version: 5.3 (getestet mit "blender --background --python build_sparfix.py")
"""
SPARFIX - fiktive Discounter-Filiale mit Silvester-Feuerwerksverkauf.
Gebaut nach Bauanleitung "blender-discounter-29-12".

Ausfuehren (in diesem Ordner):
    blender --background --python build_sparfix.py

Erzeugt im Skript-Ordner:
    sparfix.blend, sparfix.glb,
    renders/top.png, renders/front.png, renders/entrance_inside.png, renders/aisle.png

Konventionen: 1 BU = 1 m, Z oben. Ursprung = vordere linke Aussenecke des Gebaeudes,
Front mit Eingang bei y = 0, zeigt nach -Y. Keine echte Marke - nur "SPARFIX".

GRUNDRISS v4 (Anleitung "blender-grundriss-v4", Variante GANZ) - ersetzt Gebaeudemasse und alle
Moebel-Positionen der aelteren Anleitungen: Verkaufsraum x 0.3-42.4 / y 0.3-20.3, Lager dahinter
(y 20.6-28.6), Gondeln laufen quer (x-Richtung), Kassen rechts mit Band nach Westen, Ausgang ganz rechts.
Zonen-Collections Z_EINGANG ... Z_HINTEN; Waren-Abteilungen liegen unter WAREN.
Abweichungen (Anleitung erlaubt Anpassung der Annahmen):
  * Kassentisch gespiegelt (Personal Nord, Kunde Sued), Kassennummer-Mast als eigenes Objekt am Westende.
  * Pfandautomat nur 0.25 tief (steckt in der Trennwand), sonst ragt er in den Ausgangsgang.
  * Eingangsportal 1.5 statt 3 m vorgezogen (sonst steht die Stuetze in der Wagenreihe).
  * Wandregale fuer Getraenke mit 4 statt 6 Boeden (PET 1.5 l passt nicht unter 0.29 m), wie Gondel 07 "no045".
  * Kassenregal FX_Checkout_Rack (1.25 x 0.40 x 1.40) neu; Kaugummi-Staender stehen obendrauf.
  * Sekt-Display neben den Getraenke-Paletten (x 8.1), da die Gaenge frei bleiben muessen.
  * Warenplaene fuer 11-Modul-Gondeln werden auf die neuen Laengen umgerechnet (remap_plan).

Abweichungen von der Anleitung (dort ausdruecklich erlaubt):
  * Laengsregale 1,0 m statt 1,8 m tief: nur so ergeben sich bei 3,2 m Raster
    die geforderten 2,2 m Gaenge. Laenge 12 m (y 13.6-25.6) + Kopfgondeln,
    damit vorne Abstand zum Feuerwerk und hinten ~3 m vor der Kuehlwand bleiben.
  * Leuchtwuerfel nach x = -0.3 verschoben (bei x = 1.0 steckte er in der Portalstuetze).
  * Werbetruhen auf y = 4.6 statt 4.8 (mehr Gang vor Regalreihe B).
  * CAM_Entrance_Inside auf y = 4.0 (direkt hinter der inneren Windfangtuer),
    CAM_Aisle auf x = 19.0 (Gangmitte; x = 20 laege im Regal).
  * Seitenwaende folgen der Dachneigung, statt durch das Pultdach zu stossen.

Ladeneinrichtung nach Anleitung "blender-einrichtung" (build_fixtures). Abweichungen:
  * Aktionsbloecke auf y = 10.4 statt 11.5 (sonst nur 0.1 m vor den Kopfregalen).
  * Wuehltische auf x = 9.4 / 15.8 / 22.2 (in den Gangmuendungen statt vor den Kopfregalen).
  * Zeitschriftenstaender auf (18.5, 4.0): bei (9, 4.5) stand er in Truhe und Korbstaender.
  * Kuehlwand-Abschnitt x 33.5-43.5 heisst "FEINKOST" (die Anleitung nennt nur 3 Abschnitte).
  * Lochblech/Kistengitter sind Alpha-Muster im Material (kommen nicht mit ins GLB).

Fertiggerichte nach Anleitung "blender-fertiggerichte" (build_ready_meals). Abweichungen:
  * Regal AIS_Gondola_04 = FX_Gondola_R4: Westseite mit 1.0-m-Gondel, Boeden 0.47 statt 0.85 tief,
    Bodenkante bei x = 20.115 statt 19.7; Kuehlboeden auf z 0.65 / 1.00 / 1.35 (vorhandene Kuehlwand).
  * Jedes Produkt hat zusaetzlich eine _LOD-Vorlage ohne 3D-Schrift fuer verdeckte hintere Reihen.
  * Kamera CAM_ReadyMeals auf x = 17.95 (bei x = 17.5 steht Regal R3), Brennweite 15 mm.
"""
import bpy, bmesh, math, random, os
from mathutils import Vector, Matrix, Euler

print("Blender", bpy.app.version_string)

HERE = os.path.dirname(os.path.abspath(__file__))
RENDER_DIR = os.path.join(HERE, "renders")
RENDER = os.environ.get("SPARFIX_NORENDER") is None
random.seed(2912)

COLL = {}
M = {}

# =============================================================== Helfer
def srgb_to_lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def hexcol(h):
    h = h.lstrip("#")
    return tuple(srgb_to_lin(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4))

def principled(name, hx, rough=0.5, metal=0.0, transmission=0.0, emit=None, strength=0.0):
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
        for attr, val in (("use_raytrace_refraction", True), ("thickness_mode", 'SLAB')):
            try:
                setattr(m, attr, val)
            except Exception:
                pass
    if emit:
        s("Emission Color", (*hexcol(emit), 1)); s("Emission Strength", strength)
    m.diffuse_color = (*col, 1)
    return m

def add_tile_joints(m, size=0.6, joint_hex="#9C9488", axes="XY"):
    """Fugenraster per Brick-Texture (Objektkoordinaten) in die Base Color mischen.
    size=None + axes='YZ': Wandfliesen 0.30 x 0.60 in der YZ-Ebene."""
    nt = m.node_tree
    b = nt.nodes.get("Principled BSDF")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    br = nt.nodes.new("ShaderNodeTexBrick")
    br.offset = 0.0; br.squash = 1.0
    if size is None:
        br.inputs["Scale"].default_value = 1.0
        br.inputs["Brick Width"].default_value = 0.3
        br.inputs["Row Height"].default_value = 0.6
    else:
        br.inputs["Scale"].default_value = 1.0 / size
        br.inputs["Brick Width"].default_value = 1.0
        br.inputs["Row Height"].default_value = 1.0
    br.inputs["Mortar Size"].default_value = 0.006
    br.inputs["Color1"].default_value = b.inputs["Base Color"].default_value[:]
    br.inputs["Color2"].default_value = b.inputs["Base Color"].default_value[:]
    br.inputs["Mortar"].default_value = (*hexcol(joint_hex), 1)
    if axes == "YZ":
        sep = nt.nodes.new("ShaderNodeSeparateXYZ"); cmb = nt.nodes.new("ShaderNodeCombineXYZ")
        nt.links.new(tc.outputs["Object"], sep.inputs[0])
        nt.links.new(sep.outputs["Y"], cmb.inputs["X"]); nt.links.new(sep.outputs["Z"], cmb.inputs["Y"])
        nt.links.new(cmb.outputs[0], br.inputs["Vector"])
    else:
        nt.links.new(tc.outputs["Object"], br.inputs["Vector"])
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"])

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

def _alpha_ready(m):
    for attr, val in (("surface_render_method", 'DITHERED'), ("blend_method", 'HASHED')):
        try:
            setattr(m, attr, val)
        except Exception:
            pass

def add_perforation(m, pitch=0.015, hole_d=0.005):
    """Lochblech als Alpha-Muster: runde Loecher in der lokalen YZ-Ebene (Objektkoordinaten)."""
    nt = m.node_tree; b = nt.nodes.get("Principled BSDF")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["Object"], sep.inputs[0])
    fy = _math(nt, 'SUBTRACT', _math(nt, 'FRACT', _math(nt, 'DIVIDE', sep.outputs["Y"], pitch)), 0.5)
    fz = _math(nt, 'SUBTRACT', _math(nt, 'FRACT', _math(nt, 'DIVIDE', sep.outputs["Z"], pitch)), 0.5)
    d = _math(nt, 'SQRT', _math(nt, 'ADD', _math(nt, 'MULTIPLY', fy, fy), _math(nt, 'MULTIPLY', fz, fz)))
    nt.links.new(_math(nt, 'GREATER_THAN', d, hole_d / 2 / pitch), b.inputs["Alpha"])
    _alpha_ready(m)

def add_slot_grid(m, pitch, fill, z_lo, z_hi):
    """Gitterwaende als Alpha-Muster: Schlitze, wo frac(z/p) und frac((x+y)/p) > fill, zwischen z_lo und z_hi."""
    nt = m.node_tree; b = nt.nodes.get("Principled BSDF")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["Object"], sep.inputs[0])
    z = sep.outputs["Z"]
    a = _math(nt, 'GREATER_THAN', _math(nt, 'FRACT', _math(nt, 'DIVIDE', z, pitch)), fill)
    xy = _math(nt, 'ADD', sep.outputs["X"], sep.outputs["Y"])
    c = _math(nt, 'GREATER_THAN', _math(nt, 'FRACT', _math(nt, 'DIVIDE', xy, pitch)), fill)
    hole = _math(nt, 'MULTIPLY', _math(nt, 'MULTIPLY', a, c),
                 _math(nt, 'MULTIPLY', _math(nt, 'GREATER_THAN', z, z_lo), _math(nt, 'LESS_THAN', z, z_hi)))
    nt.links.new(_math(nt, 'SUBTRACT', 1.0, hole), b.inputs["Alpha"])
    _alpha_ready(m)


class MB:
    """Sammelt Boxen/Staebe/Zylinder in einem bmesh -> ein Mesh mit mehreren Materialien.
    bevel > 0: Boxen bekommen eine Fase (Einrichtung: 5 mm)."""
    def __init__(self, bevel=0.0):
        self.bm = bmesh.new()
        self.mats = []
        self.bevel = bevel

    def _tag(self, verts, m):
        if m not in self.mats:
            self.mats.append(m)
        mi = self.mats.index(m)
        for f in {f for v in verts for f in v.link_faces}:
            f.material_index = mi

    def _cube(self, mat4, dims, m):
        res = bmesh.ops.create_cube(self.bm, size=1.0, matrix=mat4)
        self._tag(res['verts'], m)
        if self.bevel and min(abs(d) for d in dims) >= 2.5 * self.bevel:
            edges = list({e for v in res['verts'] for e in v.link_edges})
            bmesh.ops.bevel(self.bm, geom=res['verts'] + edges, offset=self.bevel, offset_type='OFFSET',
                            segments=1, profile=0.5, affect='EDGES', clamp_overlap=True)

    def box(self, dims, center, m, rot=(0, 0, 0)):
        mat4 = Matrix.Translation(center) @ Euler(rot).to_matrix().to_4x4() @ Matrix.Diagonal((*dims, 1))
        self._cube(mat4, dims, m)

    def box_m(self, dims, matrix, m):
        self._cube(matrix @ Matrix.Diagonal((*dims, 1)), dims, m)

    def rod(self, p1, p2, r, m, seg=4):
        p1, p2 = Vector(p1), Vector(p2)
        d = p2 - p1
        if d.length < 1e-6:
            return
        mat4 = Matrix.Translation((p1 + p2) / 2) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
        res = bmesh.ops.create_cone(self.bm, cap_ends=True, cap_tris=False, segments=seg,
                                    radius1=r, radius2=r, depth=d.length, matrix=mat4)
        self._tag(res['verts'], m)

    def cyl(self, r, depth, center, m, seg=16, axis='Z', r2=None):
        R = {'Z': Matrix.Identity(4),
             'X': Matrix.Rotation(math.radians(90), 4, 'Y'),
             'Y': Matrix.Rotation(math.radians(90), 4, 'X')}[axis]
        res = bmesh.ops.create_cone(self.bm, cap_ends=True, cap_tris=False, segments=seg,
                                    radius1=r, radius2=(r if r2 is None else r2), depth=depth,
                                    matrix=Matrix.Translation(center) @ R)
        self._tag(res['verts'], m)

    def cyl_m(self, r, depth, matrix, m, seg=16):
        res = bmesh.ops.create_cone(self.bm, cap_ends=True, cap_tris=False, segments=seg,
                                    radius1=r, radius2=r, depth=depth, matrix=matrix)
        self._tag(res['verts'], m)

    def poly(self, verts, faces, m):
        vs = [self.bm.verts.new(v) for v in verts]
        for f in faces:
            self.bm.faces.new([vs[i] for i in f])
        self._tag(vs, m)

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

    def poly_uv(self, verts, uvs, faces, m):
        """Flaechen mit UV-Koordinaten (uvs je Vertex)."""
        uvl = self.bm.loops.layers.uv.verify()
        vs = [self.bm.verts.new(v) for v in verts]
        idx = {v: i for i, v in enumerate(vs)}
        for f in faces:
            face = self.bm.faces.new([vs[i] for i in f])
            for lp in face.loops:
                lp[uvl].uv = uvs[idx[lp.vert]]
        self._tag(vs, m)

    def add_mesh_fn(self, me, fn, m):
        """Mesh uebernehmen, jeden Vertex mit fn(co) -> Vector abbilden (z. B. Text um eine Dose wickeln)."""
        vs = [self.bm.verts.new(fn(v.co)) for v in me.vertices]
        for pl in me.polygons:
            try:
                self.bm.faces.new([vs[i] for i in pl.vertices])
            except ValueError:
                pass
        self._tag(vs, m)

    def add_mesh_mat(self, me, matrix):
        """Mesh mit seinen Materialien und UVs uebernehmen (z. B. Flaschen in einen 6er-Pack)."""
        vs = [self.bm.verts.new(matrix @ v.co) for v in me.vertices]
        src = me.uv_layers.active
        uvl = self.bm.loops.layers.uv.verify()
        for pl in me.polygons:
            try:
                f = self.bm.faces.new([vs[i] for i in pl.vertices])
            except ValueError:
                continue
            m = me.materials[pl.material_index]
            if m not in self.mats:
                self.mats.append(m)
            f.material_index = self.mats.index(m)
            if src:
                for lp, li in zip(f.loops, pl.loop_indices):
                    lp[uvl].uv = src.data[li].uv

    def add_mesh(self, me, matrix, m):
        vs = [self.bm.verts.new(matrix @ v.co) for v in me.vertices]
        for pl in me.polygons:
            try:
                self.bm.faces.new([vs[i] for i in pl.vertices])
            except ValueError:
                pass
        self._tag(vs, m)

    def text(self, body, size, matrix, m, extrude=0.01, res=None):
        me = text_mesh("TMP_Text", body, size, m, extrude, res=res)
        self.add_mesh(me, matrix, m)
        bpy.data.meshes.remove(me)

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

def box_mesh(name, dims, m):
    mb = MB(); mb.box(dims, (0, 0, 0), m)
    return mb.mesh(name)

def single_box(name, dims, loc, m, coll, rot=(0, 0, 0)):
    return obj(name, box_mesh(name, dims, m), coll, loc, rot)

def place(name, me, coll, W_parent, local=(0, 0, 0), rot_z=0.0):
    o = bpy.data.objects.new(name, me)
    o.matrix_world = W_parent @ Matrix.Translation(local) @ Matrix.Rotation(rot_z, 4, 'Z')
    coll.objects.link(o)
    return o

def W(loc, rot_z_deg=0.0):
    return Matrix.Translation(loc) @ Matrix.Rotation(math.radians(rot_z_deg), 4, 'Z')

def text_mesh(name, body, size, m, extrude=0.01, res=None):
    """Text als echtes Mesh (damit der GLB-Export ihn mitnimmt). res = Kurvenaufloesung (Low-Poly)."""
    cu = bpy.data.curves.new(name + "_curve", 'FONT')
    cu.body = body; cu.size = size; cu.extrude = extrude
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

FACE_NEG_Y = (math.radians(90), 0, 0)                   # lesbar von -Y
FACE_POS_Y = (math.radians(90), 0, math.radians(180))   # lesbar von +Y
FACE_NEG_X = (math.radians(90), 0, math.radians(-90))   # lesbar von -X

def look_at(o, target):
    o.rotation_euler = (Vector(target) - o.location).to_track_quat('-Z', 'Y').to_euler()

KELVIN_RGB = {3000: (1.0, 0.706, 0.420), 4000: (1.0, 0.820, 0.639),
              4500: (1.0, 0.859, 0.733), 5000: (1.0, 0.894, 0.808), 6500: (1.0, 0.976, 0.992)}

def set_kelvin(ld, k):
    ld.color = KELVIN_RGB[k]
    try:                       # neuere Blender-Versionen haben echte Farbtemperatur
        ld.use_temperature = True
        ld.temperature = k
        ld.color = (1, 1, 1)
    except Exception:
        pass

def roof_top(y):
    """Oberkante Pultdach: vorne (y=-0.5) 6.0 m, hinten (y=31.5) 5.0 m."""
    return 6.0 - (y + 0.5) / 32.0

ROOF_T = 0.4

def sloped_block(mb, x0, x1, y0, y1, z0, top_fn, m):
    t0, t1 = top_fn(y0), top_fn(y1)
    v = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
         (x0, y0, t0), (x1, y0, t0), (x1, y1, t1), (x0, y1, t1)]
    f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    mb.poly(v, f, m)

# =============================================================== 0. Szene
def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.unit_settings.system = 'METRIC'
    sc.unit_settings.scale_length = 1.0

ZONES = ("Z_EINGANG", "Z_KASSE", "Z_FRONT", "Z_KUEHL", "Z_AKTION", "Z_FEUERWERK", "Z_GONDELN", "Z_HINTEN")
DEPTS = ("READY_MEALS", "HOUSEHOLD", "DRUGSTORE", "SWEETS_SNACKS", "DRINKS")

def make_collections():
    root = bpy.context.scene.collection
    for n in ("ARCH", "FACADE") + ZONES + ("LAGER", "CARTS", "EXTERIOR", "LIGHTS", "WAREN",
                                          "FIXTURE_TEMPLATES", "PRODUCT_TEMPLATES"):
        c = bpy.data.collections.new(n)
        root.children.link(c)
        COLL[n] = c
    for n in DEPTS:                     # Waren-Abteilungen gesammelt unter WAREN
        c = bpy.data.collections.new(n)
        COLL["WAREN"].children.link(c)
        COLL[n] = c
    # alte Namen -> Zonen (Feuerwerk/Eingang/Lager)
    COLL["FIREWORKS"] = COLL["Z_FEUERWERK"]; COLL["ENTRANCE"] = COLL["Z_EINGANG"]; COLL["BACKROOM"] = COLL["LAGER"]
    # Moebel-Vorlagen: ausgeblendet, nicht gerendert, nicht exportiert
    COLL["FIXTURE_TEMPLATES"].hide_render = True
    for n in ("FIXTURE_TEMPLATES", "PRODUCT_TEMPLATES"):
        COLL[n].hide_render = True
        bpy.context.view_layer.layer_collection.children[n].exclude = True

# =============================================================== 8. Materialien
def make_materials():
    P = principled
    spec = [
        ("Alu_Panel", "#B9BEC3", 0.35, 0.7), ("Frame_DarkGrey", "#4A4F55", 0.4, 0.8),
        ("Plaster", "#E6E4DF", 0.9, 0), ("Roof_Edge", "#6B7075", 0.5, 0.5),
        ("PV", "#1B2333", 0.2, 0), ("Floor_Tile", "#CFC6B8", 0.35, 0),
        ("Wall_Inner", "#EDEDED", 0.85, 0),
        ("Shelf_DarkMetal", "#3A3D40", 0.45, 0.6),
        ("Shelf_WoodBack", "#C9B08A", 0.7, 0), ("PriceTag", "#FFFFFF", 0.6, 0),
        ("Promo_Yellow", "#F5D000", 0.6, 0),
        ("Promo_Blue", "#1F3A93", 0.6, 0), ("Promo_Red", "#D32F2F", 0.6, 0),
        ("Display_Purple", "#4B2C8F", 0.6, 0), ("Extinguisher_Red", "#C62828", 0.3, 0),
        ("Cooler_White", "#E8E8E8", 0.4, 0),
        ("Belt_Dark", "#202020", 0.6, 0), ("Mat_Dark", "#2A2A2A", 0.95, 0),
        ("Cart_Wire", "#B8BCC0", 0.3, 0.9), ("Cart_Handle", "#2F4F8F", 0.5, 0),
        ("Cardboard", "#B0855A", 0.85, 0), ("FW_Black", "#151515", 0.5, 0),
        ("FW_Pink", "#FF2D95", 0.5, 0), ("FW_Blue", "#1565C0", 0.5, 0),
        ("FW_Red", "#D32F2F", 0.5, 0), ("FW_Gold", "#D4A017", 0.5, 0),
        ("Brand_Green", "#2E7D32", 0.5, 0), ("Brand_Orange", "#FF8F00", 0.5, 0),
        ("Poster", "#F2E9D8", 0.5, 0), ("Asphalt", "#2B2B2B", 0.3, 0),
        ("Line_White", "#E0E0E0", 0.6, 0), ("Concrete", "#9A9A9A", 0.8, 0),
    ]
    for n, hx, r, mt in spec:
        M[n] = P("MAT_" + n, hx, r, mt)
    M["Glass"] = P("MAT_Glass", "#FFFFFF", 0.05, transmission=1.0)
    M["Ceiling"] = P("MAT_Ceiling", "#3C3F42", 0.85)   # abgehaengte Decke dunkelgrau (Einrichtung 7.2)
    M["Sign_Emissive"] = P("MAT_Sign_Emissive", "#FFFFFF", 0.4, emit="#FFFFFF", strength=5.0)
    add_tile_joints(M["Floor_Tile"])
    # Ergaenzungen (nicht in der Tabelle, fuer Details/Licht)
    extra = dict(
        Cooler_Light=P("MAT_Cooler_Light", "#FFFFFF", 0.5, emit="#E8F4FF", strength=3.0),
        Lamp_Lens=P("MAT_Lamp_Lens", "#FFFFFF", 0.5, emit="#FFD6A0", strength=20.0),
        Tire=P("MAT_Tire", "#111111", 0.8),
        Car_Glass=P("MAT_Car_Glass", "#0B0E12", 0.08, 0.3),
        Car_Front=P("MAT_Car_Front", "#E8E8E0", 0.3, emit="#FFF6E0", strength=2.0),
        Car_Rear=P("MAT_Car_Rear", "#8A0E0E", 0.3),
        Produce_Green=P("MAT_Produce_Green", "#5DA332", 0.7),
        Produce_Red=P("MAT_Produce_Red", "#C0281E", 0.6),
        Produce_Orange=P("MAT_Produce_Orange", "#F08A1C", 0.6),
        Produce_Yellow=P("MAT_Produce_Yellow", "#F2D43A", 0.6),
        Bread=P("MAT_Bread", "#B5762E", 0.8),
        Text_White=P("MAT_Text_White", "#FFFFFF", 0.5),
        Orange_Beam=P("MAT_Orange_Beam", "#E06A10", 0.5, 0.4),
    )
    M.update(extra)
    # --- Einrichtung (Anleitung "blender-einrichtung", Abschnitt 1)
    for n, hx, r, mt in (
            ("Shelf_Grey", "#8C9196", 0.45, 0.6), ("Shelf_Dark", "#3A3D40", 0.45, 0.6),
            ("Wood_Light", "#CDAE7E", 0.6, 0), ("Wood_Dark", "#8A6A45", 0.6, 0),
            ("Shelf_Back", "#D9D4CC", 0.8, 0), ("PriceRail", "#F4F4F4", 0.5, 0), ("ESL", "#FFFFFF", 0.5, 0),
            ("Price_Offer", "#E30613", 0.5, 0), ("Price_Week", "#FF7A00", 0.5, 0),
            ("Cooler_Body", "#E8E8E8", 0.4, 0), ("Cooler_Frame", "#1C1C1C", 0.35, 0.5),
            ("Crate_Green", "#2E8B3E", 0.6, 0), ("Pallet", "#C9A97A", 0.8, 0), ("Counter", "#4A4E52", 0.5, 0),
            ("Belt", "#1E1E1E", 0.7, 0), ("Steel", "#C8CCD0", 0.3, 1.0), ("Basket_Red", "#C8102E", 0.5, 0),
            ("Sign_Text", "#1A1A1A", 0.6, 0), ("Brand_Yellow", "#FFD200", 0.5, 0), ("Brand_Blue", "#0050AA", 0.5, 0),
            # Ergaenzungen
            ("Shelf_White", "#F2F2F2", 0.5, 0), ("Chair_Black", "#151515", 0.6, 0),
            ("Machine_Grey", "#8E9499", 0.45, 0.3), ("SCO_Grey", "#2B2B2B", 0.5, 0), ("Rim_Red", "#C8102E", 0.4, 0),
            ("Wood_Red", "#B3261E", 0.6, 0), ("Wood_Green", "#2E6B30", 0.6, 0),
            ("Graphic_Sky", "#9CCBE8", 0.7, 0), ("Graphic_Green", "#6DAA45", 0.7, 0),
            ("Graphic_Red", "#B53A2A", 0.7, 0), ("Graphic_Yellow", "#F6C945", 0.7, 0),
            ("Graphic_Brown", "#7A5A3A", 0.7, 0), ("Wall_Tile", "#F4F4F4", 0.3, 0)):
        M[n] = P("MAT_" + n, hx, r, mt)
    # Duennes Tuerglas (Kuehlung, Backstation): transparent ohne Raytrace-Brechung,
    # die zeigt bei grossen Tuerflaechen in Eevee nur Schwarz
    M["Glass_Door"] = P("MAT_Glass_Door", "#FFFFFF", 0.05)
    M["Glass_Door"].node_tree.nodes.get("Principled BSDF").inputs["Alpha"].default_value = 0.12
    for attr, val in (("surface_render_method", 'BLENDED'), ("blend_method", 'BLEND'), ("use_transparency_overlap", False)):
        try:
            setattr(M["Glass_Door"], attr, val)
        except Exception:
            pass
    for n, hx, r in (("W6_Yellow", "#FFD200", 0.6), ("W6_Red", "#D52B1E", 0.5), ("Detergent_Green", "#6CB33F", 0.5),
                     ("Canister_White", "#F5F5F5", 0.35), ("Paper_Roll", "#FAFAF7", 0.9)):
        M[n] = P("MAT_" + n, hx, r)
    M["Shrink"] = P("MAT_Shrink", "#FFFFFF", 0.2, transmission=0.85)
    M["Glass_Green"] = P("MAT_Glass_Green", "#2F5A2A", 0.08)
    M["Glass_Brown"] = P("MAT_Glass_Brown", "#5A3212", 0.08)
    M["Glass_Clear"] = P("MAT_Glass_Clear", "#FFFFFF", 0.05, transmission=1.0)
    M["PET"] = P("MAT_PET", "#E8F0F2", 0.1, transmission=0.95)
    for n, hx, r in (("Drug_EigenBlue", "#1A3A7A", 0.5), ("Bottle_White", "#F5F5F5", 0.35), ("Tube", "#FFFFFF", 0.3),
                     ("Foil_Pack", "#FFFFFF", 0.25)):
        M[n] = P("MAT_" + n, hx, r)
    M["Screen"] = P("MAT_Screen", "#0B0B0B", 0.2, emit="#9FC4FF", strength=0.5)
    M["LED"] = P("MAT_LED", "#FFFFFF", 0.5, emit="#FFFFFF", strength=8.0)
    M["LED_Cool"] = P("MAT_LED_Cool", "#FFFFFF", 0.5, emit="#E8F4FF", strength=3.0)
    M["LED_Shelf"] = P("MAT_LED_Shelf", "#FFFFFF", 0.5, emit="#FFFFFF", strength=2.0)
    M["LED_Blue"] = P("MAT_LED_Blue", "#0050AA", 0.5, emit="#2F7BFF", strength=3.0)
    M["Cooler_Light_Pink"] = P("MAT_Cooler_Light_Pink", "#FFD6DC", 0.5, emit="#FFD6DC", strength=3.0)
    M["Number_Green"] = P("MAT_Number_Green", "#3BD16F", 0.5, emit="#3BD16F", strength=4.0)
    M["Exit_Green"] = P("MAT_Exit_Green", "#1FAF4B", 0.5, emit="#1FAF4B", strength=3.0)
    M["Text_Glow"] = P("MAT_Text_Glow", "#FFFFFF", 0.5, emit="#FFFFFF", strength=1.5)
    add_perforation(M["Shelf_Back"])                          # Lochblech, Loecher Ø 5 mm
    add_slot_grid(M["Crate_Green"], 0.03, 0.45, 0.025, 0.15)   # Kistengitter
    add_slot_grid(M["Basket_Red"], 0.025, 0.4, 0.03, 0.19)     # Korbgitter
    add_tile_joints(M["Wall_Tile"], size=None, axes="YZ")      # Fliesen 0.30 x 0.60
    for i, hx in enumerate(("#1B1B1B", "#B0B4B8", "#E6E6E6", "#1E3A5F", "#7A1C1C", "#4A4F55", "#2F5D3A")):
        M[f"Car_{i + 1:02d}"] = P(f"MAT_Car_{i + 1:02d}", hx, 0.25, 0.5)
    return M

# =============================================================== 3. Huelle
# Grundriss v4: Gebaeude aussen 42.7 x 28.6 (Verkauf y 0-20.6, Lager y 20.6-28.6)
BX, BY = 42.7, 28.6
SX0, SX1, SY0, SY1 = 0.3, 42.4, 0.3, 20.3        # Verkaufsraum innen
LAGER_DOOR = (34.0, 35.6)                          # Lagertuer in der Rueckwand

def build_shell():
    C = COLL["ARCH"]
    single_box("ARCH_Slab", (BX, BY, 0.2), (BX / 2, BY / 2, -0.1), M["Concrete"], C)
    single_box("ARCH_Floor_Sales", (SX1 - SX0, SY1 - SY0, 0.01), ((SX0 + SX1) / 2, (SY0 + SY1) / 2, 0.005),
               M["Floor_Tile"], C)
    single_box("ARCH_Floor_Back", (SX1 - SX0, BY - 0.3 - 20.6, 0.01), ((SX0 + SX1) / 2, (20.6 + BY - 0.3) / 2, 0.005),
               M["Concrete"], C)
    single_box("ARCH_Wall_Back", (BX, 0.3, 5.0), (BX / 2, BY - 0.15, 2.5), M["Plaster"], C)
    under = lambda y: roof_top(y) - ROOF_T
    mb = MB(); sloped_block(mb, 0.0, 0.3, 0.0, BY - 0.3, 0.0, under, M["Plaster"])
    obj("ARCH_Wall_Left", mb.mesh("ARCH_Wall_Left"), C)
    mb = MB(); sloped_block(mb, BX - 0.3, BX, 0.0, BY - 0.3, 0.0, under, M["Alu_Panel"])
    obj("ARCH_Wall_Right", mb.mesh("ARCH_Wall_Right"), C)
    # Rueckwand Verkauf / Lager (y 20.3-20.6) mit Lagertuer x 34.0-35.6, h 2.2
    wi = M["Wall_Inner"]; a, b = LAGER_DOOR
    single_box("ARCH_Wall_Inner_A", (a - SX0, 0.3, 4.5), ((SX0 + a) / 2, 20.45, 2.25), wi, C)
    single_box("ARCH_Wall_Inner_B", (SX1 - b, 0.3, 4.5), ((b + SX1) / 2, 20.45, 2.25), wi, C)
    single_box("ARCH_Wall_Inner_Header", (b - a, 0.3, 2.3), ((a + b) / 2, 20.45, 3.35), wi, C)
    # Pultdach, 8 Ecken
    mb = MB()
    sloped_block(mb, -0.5, BX + 0.5, -0.5, BY + 0.5, 0.0, roof_top, M["Roof_Edge"])
    bm = mb.bm      # Unterseite parallel zur Oberseite legen
    for v in bm.verts:
        if v.co.z < 1.0:
            v.co.z = roof_top(v.co.y) - ROOF_T
    obj("ARCH_Roof", mb.mesh("ARCH_Roof"), C)
    single_box("ARCH_Ceiling", (SX1 - SX0, SY1 - SY0, 0.05), ((SX0 + SX1) / 2, (SY0 + SY1) / 2, 4.5), M["Ceiling"], C)
    single_box("ARCH_Ceiling_Back", (SX1 - SX0, BY - 0.3 - 20.6, 0.05), ((SX0 + SX1) / 2, (20.6 + BY - 0.3) / 2, 4.5),
               M["Ceiling"], C)

# =============================================================== 3. Fassade
DOORS_FRONT = ((35.7, 37.7), (40.2, 41.8))      # Eingang (in den Windfang), Ausgang ganz rechts

def poster_mesh(name, palette):
    mb = MB()
    mb.box((2.5, 0.02, 1.4), (0, 0, 0), M["Poster"])
    a, b, c = palette
    mb.box((2.3, 0.006, 0.45), (0, -0.012, 0.38), M[a])
    mb.box((1.0, 0.006, 0.6), (-0.55, -0.012, -0.22), M[b])
    mb.cyl(0.32, 0.006, (0.65, -0.012, -0.2), M[c], seg=24, axis='Y')
    return mb.mesh(name)

def build_facade():
    C = COLL["FACADE"]; g = M["Glass"]; fr = M["Frame_DarkGrey"]
    # Glasfront ueber die ganze Breite (x 0.3-42.4) mit Eingang und Ausgang
    edges = [0.3]
    for a, b in DOORS_FRONT:
        edges += [a, b]
    edges.append(BX - 0.3)
    k = 0
    for a, b in zip(edges[0::2], edges[1::2]):
        k += 1
        single_box(f"FAC_Glass_Front_{k:02d}", (b - a, 0.04, 4.0), ((a + b) / 2, 0.15, 2.0), g, C)
    for i, (a, b) in enumerate(DOORS_FRONT):
        single_box(f"FAC_Glass_Front_Over_{i + 1}", (b - a, 0.04, 1.58), ((a + b) / 2, 0.15, 3.21), g, C)
        for j, x in enumerate((a, b)):
            single_box(f"FAC_DoorPost_{i + 1}{j + 1}", (0.1, 0.15, 4.0), (x, 0.15, 2.0), fr, C)
        single_box(f"FAC_DoorHeader_{i + 1}", (b - a, 0.15, 0.08), ((a + b) / 2, 0.15, 2.44), fr, C)
    mull_f = box_mesh("FAC_Mullion", (0.08, 0.15, 4.0), fr)
    n = 0
    for i in range(29):
        x = 0.3 + i * 1.5
        if any(a - 0.1 < x < b + 0.1 for a, b in DOORS_FRONT) or x > BX - 0.3:
            continue
        n += 1
        obj(f"FAC_Mullion_{n:02d}", mull_f, C, (max(0.34, x), 0.15, 2.0))
    t = 0
    for z in (2.6, 4.0):
        t += 1; single_box(f"FAC_Transom_{t:02d}", (BX - 0.6, 0.15, 0.08), (BX / 2, 0.15, z), fr, C)
    single_box("FAC_Panel_Upper", (BX, 0.2, 2.0), (BX / 2, 0.1, 5.0), M["Alu_Panel"], C)
    pals = [("Promo_Red", "Promo_Yellow", "Promo_Blue"), ("Brand_Orange", "Promo_Blue", "Promo_Yellow"),
            ("Promo_Blue", "Promo_Red", "Brand_Green"), ("Brand_Green", "Brand_Orange", "Promo_Red")]
    for i, x in enumerate((2.0, 8.0, 18.9, 27.0)):      # Plakate aussen auf dem Glas
        obj(f"FAC_Poster_{i + 1:02d}", poster_mesh(f"FAC_Poster_{i + 1:02d}", pals[i]), C, (x, -0.03, 1.6))
    # Eingangsportal ueber Eingang und Ausgang (x 33.7-42.7, 7 m hoch, 1.5 m vorgezogen)
    al = M["Alu_Panel"]
    single_box("FAC_Portal_Post_L", (0.6, 1.5, 7), (PORTAL_X0 + 0.3, -0.75, 3.5), al, C)
    single_box("FAC_Portal_Post_R", (0.6, 1.5, 7), (BX - 0.3, -0.75, 3.5), al, C)
    pc = (PORTAL_X0 + BX) / 2
    single_box("FAC_Portal_Head", (BX - PORTAL_X0, 1.5, 1.2), (pc, -0.75, 6.4), al, C)
    tm = text_mesh("FAC_Portal_Text", "SPARFIX", 0.75, M["Sign_Emissive"], 0.03)
    obj("FAC_Portal_Text", tm, C, (pc, -1.53, 6.4), FACE_NEG_Y)
    # Leuchtwuerfel an der Ecke
    single_box("FAC_Sign_Cube", (1.4, 1.4, 1.4), (-0.3, -0.6, 5.2), M["Sign_Emissive"], C)
    st = text_mesh("FAC_Sign_Text", "SPARFIX", 0.3, M["Brand_Green"], 0.02)
    obj("FAC_Sign_Text_Front", st, C, (-0.3, -1.31, 5.2), FACE_NEG_Y)
    obj("FAC_Sign_Text_Side", st, C, (-1.01, -0.6, 5.2), FACE_NEG_X)
    # Oberlichter
    sky = box_mesh("FAC_Skylight", (3, 1.5, 0.3), g)
    SKY = [(x, y) for y in (7.0, 15.0, 24.0) for x in (9.0, 21.0, 33.0)]
    for i, (x, y) in enumerate(SKY):
        obj(f"FAC_Skylight_{i + 1:02d}", sky, C, (x, y, roof_top(y)), (math.atan(1 / 32), 0, 0))
    # PV-Module, 10 Grad nach Sueden (-Y) geneigt
    pv = box_mesh("FAC_PV", (1.7, 1.0, 0.04), M["PV"])
    n = 0
    for y in [1.5 + 2.2 * j for j in range(12)]:
        for x in [4.0 + 1.75 * i for i in range(21)]:
            if any(abs(x - sx) < 2.5 and abs(y - sy) < 1.6 for sx, sy in SKY):
                continue
            n += 1
            obj(f"FAC_PV_{n:03d}", pv, C, (x, y, roof_top(y) + 0.25), (math.radians(10), 0, 0))
    print("PV-Module:", n)

# =============================================================== 4. Eingang (Windfang x 34.0-39.4, y 0.3-3.8)
PORTAL_X0 = 33.7
PORTAL_DL_X = (35.2, 36.7, 38.2, 41.0)
WF_X0, WF_X1, WF_Y1 = 34.0, 39.4, 3.8          # Windfang
WF_DOOR = (1.0, 3.0)                            # innere Tuer in der Westwand (y)
BOTTLE_Y = 2.3                                  # Pfandautomat in der Ostwand

def glass_wall(C, name, p0, p1, h=2.6):
    """Glaswand 3 cm mit Rahmen (Pfosten an den Enden, Ober- und Unterholm), p0/p1 = (x, y) am Boden."""
    g, fr = M["Glass"], M["Frame_DarkGrey"]
    (x0, y0), (x1, y1) = p0, p1
    L = math.hypot(x1 - x0, y1 - y0); ang = math.atan2(y1 - y0, x1 - x0)
    mb = MB()
    mb.box((L, 0.03, h), (0, 0, h / 2), g)
    for xx in (-L / 2, L / 2):
        mb.box((0.06, 0.06, h), (xx, 0, h / 2), fr)
    mb.box((L, 0.06, 0.06), (0, 0, h - 0.03), fr)
    mb.box((L, 0.06, 0.04), (0, 0, 0.02), fr)
    obj(name, mb.mesh(name), C, ((x0 + x1) / 2, (y0 + y1) / 2, 0.0), (0, 0, ang))

def build_entrance():
    C = COLL["Z_EINGANG"]; g = M["Glass"]; fr = M["Frame_DarkGrey"]
    door = box_mesh("ENT_Door", (1.0, 0.04, 2.4), g)
    a, b = DOORS_FRONT[0]
    obj("ENT_Door_L", door, C, (a + 0.5, 0.1, 1.2)); obj("ENT_Door_R", door, C, (b - 0.5, 0.1, 1.2))
    a, b = DOORS_FRONT[1]
    exd = box_mesh("ENT_Exit_Door", ((b - a) / 2, 0.04, 2.4), g)
    obj("ENT_Exit_Door_L", exd, C, (a + (b - a) / 4, 0.1, 1.2)); obj("ENT_Exit_Door_R", exd, C, (b - (b - a) / 4, 0.1, 1.2))
    # Windfang: Nordwand, Westwand mit Innentuer, Ostwand = Trennwand zum Ausgang (x 39.4-39.6, bis y 4.3)
    glass_wall(C, "ENT_Vestibule_N", (WF_X0, WF_Y1), (WF_X1, WF_Y1))
    glass_wall(C, "ENT_Vestibule_W1", (WF_X0, SY0), (WF_X0, WF_DOOR[0]))
    glass_wall(C, "ENT_Vestibule_W2", (WF_X0, WF_DOOR[1]), (WF_X0, WF_Y1))
    single_box("ENT_Vestibule_W_Header", (0.06, WF_DOOR[1] - WF_DOOR[0], 0.2), (WF_X0, sum(WF_DOOR) / 2, 2.5), fr, C)
    for k, y in enumerate((WF_DOOR[0] + 0.5, WF_DOOR[1] - 0.5)):
        obj(f"ENT_Inner_Door_{'LR'[k]}", door, C, (WF_X0, y, 1.2), (0, 0, math.radians(90)))
    xe = WF_X1 + 0.1
    glass_wall(C, "ENT_Exit_Partition_1", (xe, SY0), (xe, BOTTLE_Y - 0.45))
    glass_wall(C, "ENT_Exit_Partition_2", (xe, BOTTLE_Y + 0.45), (xe, 4.3))
    tw = M["Wall_Tile"]       # geflieste Blende ueber dem Pfandautomaten
    single_box("ENT_Bottle_TileWall", (0.2, 0.9, 0.7), (xe, BOTTLE_Y, 2.25), tw, C)
    single_box("ENT_Vestibule_Roof", (WF_X1 - WF_X0, WF_Y1 - SY0, 0.05), ((WF_X0 + WF_X1) / 2, (SY0 + WF_Y1) / 2, 2.63),
               M["Ceiling"], C)
    single_box("ENT_Mat", (WF_X1 - WF_X0, WF_Y1 - SY0, 0.01), ((WF_X0 + WF_X1) / 2, (SY0 + WF_Y1) / 2, 0.012),
               M["Mat_Dark"], C)
    # Downlights unter dem Portal (Leuchtflaechen; Licht in setup_lights_world)
    dl = MB(); dl.cyl(0.12, 0.02, (0, 0, 0), M["Lamp_Lens"], seg=16)
    dlm = dl.mesh("ENT_Downlight")
    for i, x in enumerate(PORTAL_DL_X):
        obj(f"ENT_Downlight_{i + 1}", dlm, C, (x, -0.75, 5.79))

# =============================================================== 5. Feuerwerk
def shelf_module_mesh():
    """FW-Regalmodul 2.0 x 0.9 x 1.6, Front zeigt lokal nach +Y, Ursprung = Mitte Boden."""
    dm, wb = M["Shelf_DarkMetal"], M["Shelf_WoodBack"]
    mb = MB()
    for sx in (-0.98, 0.98):
        mb.box((0.04, 0.9, 1.6), (sx, 0, 0.8), dm)
    mb.box((2.0, 0.02, 1.5), (0, -0.44, 0.1 + 0.75), wb)
    mb.box((2.0, 0.9, 0.12), (0, 0, 0.06), dm)
    for bz in FW_BOARDS[1:]:
        mb.box((1.92, 0.85, 0.03), (0, 0, bz + 0.015), dm)
    return mb.mesh("FW_Shelf_Module")

FW_BOARDS = (0.12, 0.62, 1.12)

def basket_mesh():
    """Schraeger Drahtkorb 0.64 x 0.8, vorne 0.10, hinten 0.22 hoch, Staebe Ø 4 mm, 2 Trennstaebe."""
    m = M["Shelf_DarkMetal"]; r = 0.002; R = 0.003
    Wd, D, hf, hb = 0.64, 0.8, 0.10, 0.22
    x0, x1, y0, y1 = -Wd / 2, Wd / 2, -D / 2, D / 2      # y1 = vorne
    h = lambda y: hb + (hf - hb) * (y - y0) / (y1 - y0)
    zb = 0.004
    mb = MB()
    for i in range(9):
        x = x0 + Wd * i / 8
        mb.rod((x, y0, zb), (x, y1, zb), r, m)
        mb.rod((x, y1, zb), (x, y1, hf), r, m)
        mb.rod((x, y0, zb), (x, y0, hb), r, m)
    for j in range(5):
        y = y0 + D * j / 4
        mb.rod((x0, y, zb), (x1, y, zb), r, m)
        if 0 < j < 4:
            for x in (x0, x1):
                mb.rod((x, y, zb), (x, y, h(y)), r, m)
    mb.rod((x0, y1, hf), (x1, y1, hf), R, m)
    mb.rod((x0, y0, hb), (x1, y0, hb), R, m)
    for x in (x0, x1):
        mb.rod((x, y0, hb), (x, y1, hf), R, m)
    for x in (-Wd / 6, Wd / 6):
        mb.rod((x, y0, hb), (x, y1, hf), R, m)
        mb.rod((x, y0, zb), (x, y0, hb), r, m)
    return mb.mesh("FW_Basket")

def fw_box_meshes():
    def boxm(name, dims, body, accent):
        mb = MB()
        w, d, hh = dims
        mb.box(dims, (0, 0, hh / 2), M[body])
        mb.box((w + 0.006, d + 0.006, hh * 0.18), (0, 0, hh * 0.62), M[accent])
        mb.box((w * 0.5, 0.004, hh * 0.25), (0, -d / 2 - 0.002, hh * 0.3), M[accent])
        return mb.mesh(name)
    S = [boxm("FW_Box_S", (0.25, 0.25, 0.2), "FW_Black", "FW_Pink")]
    Mm = [boxm("FW_Box_M_Blue", (0.35, 0.35, 0.25), "FW_Blue", "FW_Gold"),
          boxm("FW_Box_M_Red", (0.35, 0.35, 0.25), "FW_Red", "FW_Black")]
    L = [boxm("FW_Box_L_Gold", (0.6, 0.4, 0.35), "FW_Gold", "FW_Black"),
         boxm("FW_Box_L_Black", (0.6, 0.4, 0.35), "FW_Black", "FW_Pink")]
    rk = boxm("FW_Rocketset", (0.9, 0.25, 0.12), "FW_Red", "FW_Gold")
    mb = MB()
    mb.cyl(0.075, 0.35, (0, 0, 0.175), M["FW_Black"], seg=16)
    mb.cyl(0.078, 0.03, (0, 0, 0.35), M["FW_Gold"], seg=16)
    ft = mb.mesh("FW_Fountain")
    return S, Mm, L, rk, ft

def fill_basket(Wb, prefix, S, Mm, C):
    """2-4 kleine + 1-2 mittlere Kartons pro Korb, von vorn nach hinten einsortiert."""
    items = ['S'] * random.randint(2, 4) + ['M'] * random.randint(1, 2)
    random.shuffle(items)
    used = {-0.16: 0.0, 0.16: 0.0}
    for k, it in enumerate(items):
        if it == 'S':
            cx = min(used, key=used.get); depth = 0.25
            if used[cx] + depth > 0.79:
                continue
            y = 0.4 - used[cx] - depth / 2 - 0.005
            used[cx] += depth + 0.01
            x = cx; me = random.choice(S)
        else:
            depth = 0.35; start = max(used.values())
            if start + depth > 0.79:
                continue
            y = 0.4 - start - depth / 2 - 0.005
            for c in used:
                used[c] = start + depth + 0.01
            x = 0.0; me = random.choice(Mm)
        place(f"{prefix}_Box{k + 1}", me, C, Wb,
              (x + random.uniform(-0.01, 0.01), y + random.uniform(-0.01, 0.01), 0.008),
              math.radians(random.uniform(-5, 5)))

def tag_mesh():
    mb = MB()
    mb.box((0.10, 0.005, 0.06), (0, 0, 0), M["PriceTag"])
    mb.box((0.06, 0.002, 0.016), (0.01, 0.0035, -0.008), M["FW_Black"])
    mb.box((0.03, 0.002, 0.008), (-0.025, 0.0035, 0.015), M["FW_Red"])
    return mb.mesh("FW_PriceTag")

FW_BASKETS = []          # (Seite 'S'/'N', Boden-z, Weltmatrix) fuer die Feuerwerk-Waren (fw_products)
FW_DISPLAYS = []         # Weltmatrizen FW_Display_01..04
FW_HOOKS = []            # je Aufsteller: Liste der oberen Haken (Weltmatrix, lokal -Y zeigt nach aussen)
FW_CHESTS = []           # Weltmatrizen FW_PromoChest_01..03

def fw_shelf_side(prefix, W_side, n, parts, C):
    module, basket, tag, S, Mm = parts
    side = prefix[-1]
    for i in range(n):
        Wm = W_side @ Matrix.Translation(((i - (n - 1) / 2) * 2.0, 0, 0))
        place(f"{prefix}_M{i + 1}", module, C, Wm)
        for bi, bz in enumerate(FW_BOARDS):
            top = bz + (0.0 if bi == 0 else 0.03)
            for k, bx in enumerate((-0.64, 0.0, 0.64)):
                nm = f"{prefix}_M{i + 1}_B{bi + 1}{k + 1}"
                Wb = Wm @ Matrix.Translation((bx, 0.02, top))
                place(nm + "_Basket", basket, C, Wb)
                FW_BASKETS.append((side, bz, Wb))     # Waren: fw_products.build_fireworks_products
                place(nm + "_PriceTag", tag, C, Wm, (bx, 0.43, top + 0.05))

def chest_mesh():
    """Werbetruhe 2.2 x 0.9 x 0.85 mit 0.15 tiefer Mulde, Front (-Y) mit blauen Kreisen."""
    y, b = M["Promo_Yellow"], M["Promo_Blue"]
    mb = MB()
    mb.box((2.2, 0.9, 0.7), (0, 0, 0.35), y)
    mb.box((2.2, 0.05, 0.15), (0, -0.425, 0.775), y)
    mb.box((2.2, 0.05, 0.15), (0, 0.425, 0.775), y)
    mb.box((0.05, 0.8, 0.15), (-1.075, 0, 0.775), y)
    mb.box((0.05, 0.8, 0.15), (1.075, 0, 0.775), y)
    for x in (-0.7, 0.0, 0.7):
        mb.cyl(0.22, 0.01, (x, -0.455, 0.4), b, seg=24, axis='Y')
    return mb.mesh("FW_PromoChest")

def display_mesh(name, body, rocket=False):
    """Karton-Aufsteller 0.6 x 0.4 x 1.6, Front -Y. Anleitung feuerwerk2: 4 Faecher, Boeden auf z 0.05 / 0.45 / 0.85 / 1.25,
    Kopfschild oben. rocket=True: Raketen-Aufsteller ohne Zwischenboeden, mit 4 Stufen (Tueten bis 98 cm stehen hochkant)."""
    mb = MB(); bm_ = M[body]
    mb.box((0.6, 0.02, 1.6), (0, 0.19, 0.8), bm_)
    for x in (-0.29, 0.29):
        mb.box((0.02, 0.4, 1.6), (x, 0, 0.8), bm_)
    mb.box((0.56, 0.38, 0.05), (0, 0, 0.025), bm_)
    if rocket:
        for r in range(1, 4):
            mb.box((0.56, 0.095, 0.08 * r), (0, -0.15 + r * 0.095, 0.05 + 0.04 * r), bm_)
        mb.box((0.56, 0.01, 0.12), (0, -0.195, 0.11), bm_)
    else:
        for z in (0.45, 0.85, 1.25):
            mb.box((0.56, 0.38, 0.015), (0, 0, z - 0.0075), bm_)
            mb.box((0.56, 0.008, 0.04), (0, -0.192, z + 0.012), bm_)
    mb.box((0.62, 0.03, 0.30), (0, 0.17, 1.75), bm_)        # Kopfschild
    mb.box((0.4, 0.005, 0.12), (0, 0.152, 1.75), M["FW_Gold"])
    return mb.mesh(name)

def hook_mesh():
    """4 Haken (Eurolochung) an der Seitenwand +X, z 1.0 / 1.25, je 15 cm lang."""
    mb = MB(); m = M["Shelf_DarkMetal"]
    for z in (1.0, 1.25):
        for y in (-0.09, 0.09):
            mb.rod((0.30, y, z), (0.45, y, z + 0.02), 0.003, m)
    return mb.mesh("FW_Display_Hooks")

FW_B = (4.3, 12.3, 12.0, 13.8)        # Reihe B (Werbetermin Montag): x0, x1, y0, y1

def build_fireworks():
    C = COLL["Z_FEUERWERK"]
    S, Mm, L, rk, ft = fw_box_meshes()
    parts = (shelf_module_mesh(), basket_mesh(), tag_mesh(), S, Mm)
    x0, x1, y0, y1 = FW_B
    xc = (x0 + x1) / 2
    # Reihe B: 4 Module a 2.0 doppelseitig (Ruecken an Ruecken), Seite S nach -Y, Seite N nach +Y
    fw_shelf_side("FW_Shelf_Row_B_S", W((xc, y0 + 0.45, 0), 180), 4, parts, C)
    fw_shelf_side("FW_Shelf_Row_B_N", W((xc, y1 - 0.45, 0), 0), 4, parts, C)
    ex = MB()
    ex.cyl(0.075, 0.55, (0, 0, 0), M["Extinguisher_Red"], seg=16)
    ex.cyl(0.03, 0.08, (0, 0, 0.31), M["FW_Black"], seg=8)
    exm = ex.mesh("FW_Extinguisher")
    ym = (y0 + y1) / 2          # zwischen den beiden Aufstellern an jedem Ende
    obj("FW_Extinguisher_01", exm, C, (x0 - 0.08, ym, 0.9))
    obj("FW_Extinguisher_02", exm, C, (x1 + 0.08, ym, 0.9))
    # Werbetruhen (Non Food aus den Vorwochen): 3 x 2.2 x 0.9, x 3.7-10.3, y 15.7-16.6
    chest = chest_mesh()
    for i, x in enumerate((4.8, 7.0, 9.2)):
        nm = f"FW_PromoChest_{i + 1:02d}"
        cy = 16.15
        obj(nm, chest, C, (x, cy, 0.0))
        FW_CHESTS.append(W((x, cy, 0.0)))       # Waren: fw_products (alte Platzhalter-Kartons entfallen)
    # Aufsteller: lila an der Westseite (Front -X), gelb an der Ostseite (Front +X), Mitte y 12.5 / 13.3
    dp = display_mesh("FW_Display_Purple", "Display_Purple")
    dpr = display_mesh("FW_Display_Purple_Rockets", "Display_Purple", rocket=True)
    dy = display_mesh("FW_Display_Yellow", "Promo_Yellow")
    hk = hook_mesh()
    k = 0
    for x, me, rz in ((x0 - 0.2, dp, -90), (x1 + 0.2, dy, 90)):
        for y in (12.5, 13.3):
            k += 1
            mesh_k = dpr if k == 2 else me
            obj(f"FW_Display_{k:02d}", mesh_k, C, (x, y, 0.0), (0, 0, math.radians(rz)))
            Wd = W((x, y, 0.0), rz)
            FW_DISPLAYS.append(Wd)
            # Haken auf der Seite, die vom Nachbar-Aufsteller weg zeigt (01/04: lokal +X, 02/03: lokal -X)
            hs = 0.0 if k in (1, 4) else 180.0
            place(f"FW_Display_{k:02d}_Hooks", hk, C, Wd @ Matrix.Rotation(math.radians(hs), 4, 'Z'))
            FW_HOOKS.append([Wd @ Matrix.Rotation(math.radians(hs), 4, 'Z') @ Matrix.Translation((0.45, yy, 1.27))
                             @ Matrix.Rotation(math.radians(90), 4, 'Z') for yy in (-0.09, 0.09)])
    # Haengeschild ueber der Gasse zwischen Reihe B und den Truhen
    sx, sy, sz = 8.3, 14.7, 3.4
    single_box("FW_Sign_Hanging", (3, 0.02, 0.6), (sx, sy, sz), M["Brand_Orange"], C)
    tx = text_mesh("FW_Sign_Text", "SILVESTER", 0.32, M["Text_White"], 0.005)
    obj("FW_Sign_Text_S", tx, C, (sx, sy - 0.015, sz), FACE_NEG_Y)
    obj("FW_Sign_Text_N", tx, C, (sx, sy + 0.015, sz), FACE_POS_Y)
    mb = MB()
    for x in (-1.3, 1.3):
        mb.rod((x, 0, 0.3), (x, 0, 1.1), 0.003, M["Frame_DarkGrey"])
    obj("FW_Sign_Ropes", mb.mesh("FW_Sign_Ropes"), C, (sx, sy, sz))

# =============================================================== EINRICHTUNG
# Nach Anleitung "blender-einrichtung": jedes Moebel einmal als Vorlage in der
# (ausgeblendeten) Collection FIXTURE_TEMPLATES, aufgestellt als Linked Duplicates.
# Waren (GOODS_*) sind eigene Objekte, damit die Moebel-Vorlagen leer bleiben.
TPL = {}
BEV = 0.005                     # 5 mm Fase an allen Moebel-Kanten

def tpl(name, me):
    o = bpy.data.objects.new(name, me)
    COLL["FIXTURE_TEMPLATES"].objects.link(o)
    TPL[name] = me
    return me

def fx(t, name, coll, loc, rot_z_deg=0.0, rot=None):
    o = bpy.data.objects.new(name, TPL[t])
    o.location = loc
    o.rotation_euler = rot if rot is not None else (0.0, 0.0, math.radians(rot_z_deg))
    coll.objects.link(o)
    return o

def goods(name, coll, me, loc, rot_z_deg=0.0, rot=None):
    return obj(name, me, coll, loc, rot if rot is not None else (0, 0, math.radians(rot_z_deg)))

def Tr(x, y, z): return Matrix.Translation((x, y, z))
def Rz(deg): return Matrix.Rotation(math.radians(deg), 4, 'Z')
def Ry(rad): return Matrix.Rotation(rad, 4, 'Y')
def Rx(rad): return Matrix.Rotation(rad, 4, 'X')
R_NEG_Y = Rx(math.radians(90))                       # Text lesbar von -Y
R_POS_Y = Rz(180) @ Rx(math.radians(90))             # lesbar von +Y
R_POS_X = Rz(90) @ Rx(math.radians(90))              # lesbar von +X
R_NEG_X = Rz(-90) @ Rx(math.radians(90))             # lesbar von -X

PROD_ACCENTS = ("Promo_Red", "Promo_Blue", "Promo_Yellow", "Brand_Green", "Brand_Orange")
PAL_MIX = ("Cardboard", "Cardboard", "Promo_Red", "Promo_Blue", "Promo_Yellow", "Brand_Green", "Brand_Orange")
PAL_DRINK = ("Brand_Green", "Promo_Blue", "Promo_Red", "Text_White", "Brand_Orange")
PAL_DRUG = ("Text_White", "FW_Pink", "Promo_Blue", "Cooler_Body", "Brand_Yellow")
PAL_COOL = ("Text_White", "Promo_Blue", "Brand_Yellow", "Promo_Red", "Brand_Green")
PAL_MEAT = ("Produce_Red", "Produce_Red", "Text_White")
PAL_FROZEN = ("Promo_Blue", "Text_White", "Brand_Orange", "Promo_Red")

def goods_row(mb, Wm, length, depth, hmax, rnd, pal=PAL_MIX, wmin=0.12, wmax=0.3):
    """Warenreihe im Rahmen Wm: Front = lokal +X, Reihe entlang Y, Ursprung = Vorderkante unten Mitte."""
    y = -length / 2
    while True:
        w = rnd.uniform(wmin, wmax)
        if y + w > length / 2:
            break
        hh = rnd.uniform(hmax * 0.55, hmax)
        cy = y + w / 2
        body = M[rnd.choice(pal)]
        mb.box_m((depth, w - 0.008, hh), Wm @ Tr(-depth / 2 - 0.005, cy, hh / 2), body)
        lab = M["Text_White"] if body is not M["Text_White"] else M[rnd.choice(PROD_ACCENTS)]
        mb.box_m((0.003, (w - 0.008) * 0.7, hh * 0.3), Wm @ Tr(-0.004, cy, hh * 0.55), lab)
        y += w

def esl_row(mb, x, y0, y1, z, s, pitch=0.25):
    """ESL-Schilder 8 x 4 x 0.8 cm auf einer Preisleiste (Leiste parallel zu Y, Front Richtung s*X)."""
    n = max(1, int(round((y1 - y0) / pitch)))
    for i in range(n):
        y = y0 + (i + 0.5) * (y1 - y0) / n
        mb.box((0.008, 0.08, 0.04), (x + s * 0.009, y, z), M["ESL"])
        mb.box((0.002, 0.055, 0.022), (x + s * 0.0135, y, z + 0.003), M["Sign_Text"])

def pallet_into(mb, Wm=Matrix.Identity(4)):
    """Europalette 1.20 x 0.80 x 0.144 (Norm): 3 Kufen, 9 Kloetze, 3 Querbretter, 5 Deckbretter."""
    P_ = M["Pallet"]
    for y in (-0.35, 0.0, 0.35):
        mb.box_m((1.2, 0.1, 0.022), Wm @ Tr(0, y, 0.011), P_)
        for x in (-0.5275, 0.0, 0.5275):
            mb.box_m((0.145, 0.1, 0.078), Wm @ Tr(x, y, 0.061), P_)
    for x in (-0.5275, 0.0, 0.5275):
        mb.box_m((0.145, 0.8, 0.022), Wm @ Tr(x, 0, 0.111), P_)
    for y in (-0.3375, -0.169, 0.0, 0.169, 0.3375):
        mb.box_m((1.2, 0.125, 0.022), Wm @ Tr(0, y, 0.133), P_)

def pallet_mesh(name):
    mb = MB(BEV); pallet_into(mb)
    return mb.mesh(name)

# ---------------------------------------------------------------- 2.1 Gondel
G_LEN = 1.25
G_Z = (0.12, 0.45, 0.80, 1.15, 1.50)
G_TILT = math.radians(3)
# Grundriss v4: Gondeln laufen in x-Richtung. name: (x Start Modul 1, Mittellinie y, Module)
# Seite S = -1 (Front bei y - 0.5, zeigt nach -Y), Seite N = +1 (Front bei y + 0.5, nach +Y).
GONDOLAS = {"G3": (21.3, 9.0, 10), "G2": (21.3, 12.6, 10), "G1": (21.3, 16.2, 10), "G0": (11.6, 16.2, 5)}
AISLE_Y = (7.2, 10.8, 14.4, 18.05)              # Gangmitten (LED-Linien)

def g_mod_x(g, m):
    """Mitte von Modul m (1-basiert) der Gondel g."""
    x0 = GONDOLAS[g][0]
    return x0 + G_LEN * (m - 0.5)

G_ZV = {"no045hi": (0.12, 0.45, 0.80, 1.17, 1.535)}   # Getraenke 07 W: Boeden 1.15/1.50 etwas hoeher (PET 1.5 l)

def g_front_z(k):
    return G_Z[k] if k == 0 else G_Z[k] - 0.235 * math.sin(G_TILT)

def gondola_module_mesh(west="std", east="std", name="FX_Gondola"):
    """Modul 1.25 (Y) x 1.0 (X, doppelseitig) x 1.80, Holzblende bis 2.05.
    Seiten-Varianten: 'std', 'no045' (Boden z 0.45 entfaellt), 'drug' (weisse Boeden + LED-Linie)."""
    mb = MB(BEV); g = M["Shelf_Grey"]; L = G_LEN
    mb.box((1.0, L, 0.12), (0, 0, 0.06), g)                         # Sockel mit Blende
    mb.box((0.03, L - 0.05, 1.68), (0, 0, 0.96), M["Shelf_Back"])   # Lochblech
    for yy in (-L / 2 + 0.0125, L / 2 - 0.0125):
        mb.box((0.06, 0.025, 1.8), (0, yy, 0.9), g)                 # Staender
    for s in (-1, 1):
        var = west if s < 0 else east
        for k, z in enumerate(G_ZV.get(var, G_Z)):
            if var in ("no045", "no045hi") and k == 1:
                continue
            if k > 0:   # 0.47 tief, 2 cm, 3 Grad nach vorn geneigt
                mb.box((0.47, L - 0.05, 0.02), (s * 0.25, 0, z - 0.01), M["Shelf_White"] if var == "drug" else g,
                       rot=(0, s * G_TILT, 0))
                if var == "drug":
                    mb.box((0.012, L - 0.06, 0.012), (s * 0.47, 0, g_front_z(k) - 0.035), M["LED_Shelf"])
            rx = s * (0.505 if k == 0 else 0.49)
            rz = 0.10 if k == 0 else z - 0.235 * math.sin(G_TILT) - 0.012
            mb.box((0.01, L - 0.05, 0.04), (rx, 0, rz), M["PriceRail"])
            esl_row(mb, rx, -L / 2 + 0.03, L / 2 - 0.03, rz, s)
        mb.box((0.03, L, 0.25), (s * 0.03, 0, 1.925), M["Wood_Light"])   # Holzblende
    return mb.mesh(name)

def gondola_goods_mesh(v, sides=(-1, 1)):
    rnd = random.Random(100 + v); mb = MB()
    for s in sides:
        for k in range(5):
            Wm = Rz(0 if s > 0 else 180) @ Tr(0.48 if k == 0 else 0.475, 0, g_front_z(k) + 0.001) \
                 @ Ry(0.0 if k == 0 else G_TILT)
            goods_row(mb, Wm, G_LEN - 0.08, 0.40, 0.26, rnd)
    return mb.mesh(f"GOODS_Gondola_V{v}")

# ---------------------------------------------------------------- 2.2 Kopfregal
E_Z = (0.12, 0.44, 0.76, 1.08)

def endcap_mesh(action):
    """1.0 x 0.6 x 1.60, Front -Y, 4 Boeden, Holzblende oben; Variante Aktion mit orangem Schild."""
    mb = MB(BEV); g = M["Shelf_Grey"]
    mb.box((1.0, 0.6, 0.12), (0, 0, 0.06), g)
    mb.box((1.0, 0.03, 1.48), (0, 0.285, 0.86), g)
    for x in (-0.4875, 0.4875):
        mb.box((0.025, 0.6, 1.6), (x, 0, 0.8), g)
    for k, z in enumerate(E_Z):
        if k > 0:
            mb.box((0.95, 0.55, 0.02), (0, 0, z - 0.01), g)
        rz = 0.10 if k == 0 else z - 0.012
        ry = -0.305 if k == 0 else -0.28
        mb.box((0.95, 0.01, 0.04), (0, ry, rz), M["PriceRail"])
        for i in range(4):
            x = -0.36 + 0.24 * i
            mb.box((0.08, 0.008, 0.04), (x, ry - 0.009, rz), M["ESL"])
            mb.box((0.055, 0.002, 0.022), (x, ry - 0.0135, rz + 0.003), M["Sign_Text"])
    mb.box((1.0, 0.03, 0.2), (0, -0.285, 1.5), M["Wood_Light"])
    name = "FX_Endcap"
    if action:
        for x in (-0.4, 0.4):
            mb.box((0.02, 0.02, 0.06), (x, -0.29, 1.63), g)
        mb.box((1.0, 0.02, 0.35), (0, -0.30, 1.825), M["Price_Week"])
        mb.text("AKTION", 0.17, Tr(0, -0.312, 1.825) @ R_NEG_Y, M["Text_White"], 0.003)
        name = "FX_Endcap_Aktion"
    return mb.mesh(name)

def endcap_goods_mesh(v):
    rnd = random.Random(200 + v); mb = MB()
    for z in E_Z:
        goods_row(mb, Tr(0, -0.27, z + 0.001) @ Rz(-90), 0.92, 0.45, 0.26, rnd)
    return mb.mesh(f"GOODS_Endcap_V{v}")

# ---------------------------------------------------------------- 2.3 Wandregal
W_Z = (0.12, 0.43, 0.74, 1.05, 1.36, 1.67)

WZ_DRINK = (0.12, 0.55, 0.98, 1.41)      # Getraenke-Wandregal: 4 Boeden (PET 1.5 l braucht > 0.32 m)
WZ_HH = (0.12, 0.47, 0.82, 1.17, 1.52)   # Haushalt-Wandregal: 5 Boeden wie die Gondel (Kanister 0.33 m)

def wall_shelf_mesh(drug, levels=W_Z, name=None):
    """1.25 (Y) x 0.55 (X) x 2.00, Front lokal +X (Lochblech liegt so in der YZ-Ebene)."""
    mb = MB(BEV); g = M["Shelf_Grey"]; L = 1.25
    bmat = M["Shelf_White"] if drug else g
    mb.box((0.55, L, 0.12), (0, 0, 0.06), g)
    mb.box((0.03, L - 0.05, 1.86), (-0.26, 0, 1.05), M["Shelf_Back"])
    for yy in (-L / 2 + 0.0125, L / 2 - 0.0125):
        mb.box((0.06, 0.025, 2.0), (-0.24, yy, 1.0), g)
    for k, z in enumerate(levels):
        if k > 0:
            mb.box((0.5, L - 0.05, 0.02), (0.0, 0, z - 0.01), bmat)
        rz = 0.10 if k == 0 else z - 0.012
        rx = 0.28 if k == 0 else 0.255
        mb.box((0.01, L - 0.05, 0.04), (rx, 0, rz), M["PriceRail"])
        esl_row(mb, rx, -L / 2 + 0.03, L / 2 - 0.03, rz, 1)
        if drug and k > 0:
            mb.box((0.012, L - 0.06, 0.012), (0.235, 0, z - 0.03), M["LED_Shelf"])
    mb.box((0.3, L, 0.03), (-0.12, 0, 1.985), g)
    return mb.mesh(name or ("FX_WallShelf_Drogerie" if drug else "FX_WallShelf"))

def wall_goods_mesh(v, pal, hmax=0.25, levels=W_Z):
    rnd = random.Random(300 + v); mb = MB()
    for z in levels:
        goods_row(mb, Tr(0.245, 0, z + 0.001), 1.17, 0.45, hmax, rnd, pal)
    return mb.mesh(f"GOODS_WallShelf_V{v}")

def drinks_stack_mesh(v):
    """Getraenkekisten auf der Palette (Ware)."""
    mb = MB(); col = M[("Brand_Green", "Promo_Blue", "Promo_Red")[v % 3]]
    for layer in range(4):
        for i in range(3):
            for j in range(3):
                cx, cy, z = -0.4 + 0.4 * i, -0.267 + 0.267 * j, 0.144 + layer * 0.29
                mb.box((0.39, 0.26, 0.27), (cx, cy, z + 0.135), col)
                mb.box((0.34, 0.22, 0.01), (cx, cy, z + 0.272), M["Belt"])
    return mb.mesh(f"GOODS_Drinks_V{v}")

# ---------------------------------------------------------------- 3.1 Kuehlwand
C_Z = (0.30, 0.65, 1.00, 1.35, 1.70)

def cooler_doors_mesh():
    """2.50 x 1.00 x 2.10, Front -Y, 4 Glastueren a 0.62, schwarze Rahmen 4 cm."""
    mb = MB(BEV); body, fr, g = M["Cooler_Body"], M["Cooler_Frame"], M["Glass_Door"]
    Wd, D, H = 2.5, 1.0, 2.1
    mb.box((Wd, 0.06, H), (0, D / 2 - 0.03, H / 2), body)
    mb.box((Wd, D, 0.15), (0, 0, 0.075), body)
    mb.box((Wd, D, 0.12), (0, 0, H - 0.06), body)
    for x in (-Wd / 2 + 0.02, Wd / 2 - 0.02):
        mb.box((0.04, D, H), (x, 0, H / 2), body)
    for z in C_Z:
        mb.box((Wd - 0.08, D - 0.25, 0.02), (0, 0.08, z - 0.01), body)
    dz0, dz1 = 0.15, H - 0.12
    dh = dz1 - dz0; yf = -D / 2 + 0.02
    for k in range(4):
        cx = -0.93 + 0.62 * k
        mb.box((0.54, 0.012, dh - 0.08), (cx, yf, dz0 + dh / 2), g)
        for xx in (cx - 0.29, cx + 0.29):
            mb.box((0.04, 0.03, dh), (xx, yf, dz0 + dh / 2), fr)
        for zz in (dz0 + 0.02, dz1 - 0.02):
            mb.box((0.62, 0.03, 0.04), (cx, yf, zz), fr)
        mb.box((0.025, 0.04, 0.5), (cx + (0.22 if k % 2 == 0 else -0.22), yf - 0.03, 1.1), fr)
    for x in (-1.22, -0.62, 0.0, 0.62, 1.22):      # LED-Linien hinter den Tuerpfosten
        mb.box((0.015, 0.01, dh - 0.12), (x, yf + 0.05, dz0 + dh / 2), M["LED_Cool"])
    return mb.mesh("FX_Cooler_Doors")

def cooler_goods_mesh(v, levels=None):
    rnd = random.Random(400 + v); mb = MB()
    for k, z in enumerate(C_Z):
        if levels is not None and k not in levels:
            continue
        goods_row(mb, Tr(0, -0.29, z + 0.001) @ Rz(-90), 2.36, 0.6, 0.25 if k < 4 else 0.23, rnd, PAL_COOL)
    return mb.mesh(f"GOODS_Cooler_V{v}")

def cooler_curved_mesh():
    """2.50 x 1.05 x 2.00, Front -Y; oben Viertelkreis-Glasschiebetueren (R 0.5), unten gerade."""
    mb = MB(BEV); body, fr, g = M["Cooler_Body"], M["Cooler_Frame"], M["Glass_Door"]
    Wd, yf, yb, H = 2.5, -0.525, 0.525, 2.0
    cy, cz, r = yf + 0.5, 1.5, 0.5
    arc = [(cy + r * math.cos(math.radians(a)), cz + r * math.sin(math.radians(a)))
           for a in range(180, 89, -15)]
    prof = [(yb, 0.0), (yf, 0.0)] + arc + [(yb, H)]
    mb.prism_x(prof, -Wd / 2, -Wd / 2 + 0.04, body)
    mb.prism_x(prof, Wd / 2 - 0.04, Wd / 2, body)
    iw = Wd - 0.08
    mb.box((iw, 1.05, 0.6), (0, 0, 0.3), body)
    mb.box((iw, 0.05, H), (0, yb - 0.025, H / 2), body)
    mb.box((iw, yb - cy, 0.05), (0, (yb + cy) / 2, H - 0.025), body)
    mb.box((iw - 0.04, 0.01, 1.2), (0, yb - 0.055, 1.25), M["Cooler_Light_Pink"])
    mb.box((iw - 0.04, 0.3, 0.01), (0, 0.3, H - 0.055), M["Cooler_Light_Pink"])
    for z in (0.95, 1.30):
        mb.box((iw, 0.55, 0.02), (0, 0.22, z), body)
    mb.box((iw, 0.012, 0.9), (0, yf + 0.006, 1.05), g)
    for x in (-Wd / 2 + 0.05, 0.0, Wd / 2 - 0.05):
        mb.box((0.03, 0.03, 0.9), (x, yf, 1.05), fr)
    for (y0, z0), (y1, z1) in zip(arc, arc[1:]):
        my, mz = (y0 + y1) / 2, (z0 + z1) / 2
        seg = math.hypot(y1 - y0, z1 - z0)
        phi = math.atan2(-(y1 - y0), (z1 - z0))
        mb.box((iw, 0.012, seg + 0.004), (0, my, mz), g, rot=(phi, 0, 0))
        for x in (-Wd / 2 + 0.05, 0.0, Wd / 2 - 0.05):
            mb.box((0.03, 0.03, seg + 0.01), (x, my, mz), fr, rot=(phi, 0, 0))
    for (yy, zz) in ((yf, 0.6), (yf, 1.5), (cy, H)):
        mb.box((iw, 0.03, 0.03), (0, yy, zz), fr)
    mb.box((Wd, 0.01, 0.15), (0, yf - 0.006, 0.075), fr)
    return mb.mesh("FX_Cooler_Curved")

def curved_goods_mesh():
    rnd = random.Random(450); mb = MB()
    goods_row(mb, Tr(0, -0.465, 0.601) @ Rz(-90), 2.36, 0.8, 0.07, rnd, PAL_MEAT, 0.15, 0.25)
    for z in (0.97, 1.32):
        goods_row(mb, Tr(0, -0.04, z) @ Rz(-90), 2.36, 0.5, 0.07, rnd, PAL_MEAT, 0.15, 0.25)
    return mb.mesh("GOODS_Cooler_Curved")

def draw_lines(mb, segs, x0, y, z0, scale=1.0, r=0.01):
    """Strichzeichnung in der XZ-Ebene (Blick von -Y)."""
    for (u0, v0), (u1, v1) in segs:
        mb.rod((x0 + u0 * scale, y, z0 + v0 * scale), (x0 + u1 * scale, y, z0 + v1 * scale),
               r, M["Sign_Text"], seg=6)

def poly_segs(pts, closed=True):
    s = list(zip(pts, pts[1:]))
    if closed:
        s.append((pts[-1], pts[0]))
    return s

def ellipse_pts(cx, cy, rx, ry, n=12):
    return [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]

COW = (poly_segs([(0, 0.1), (0.5, 0.1), (0.5, 0.32), (0, 0.32)])
       + [((0.05, 0.1), (0.05, 0)), ((0.12, 0.1), (0.12, 0)), ((0.38, 0.1), (0.38, 0)), ((0.45, 0.1), (0.45, 0)),
          ((0.5, 0.28), (0.58, 0.33))]
       + poly_segs([(0.56, 0.28), (0.7, 0.28), (0.7, 0.4), (0.56, 0.4)])
       + [((0.59, 0.4), (0.56, 0.47)), ((0.67, 0.4), (0.7, 0.47)), ((0.0, 0.3), (-0.06, 0.14)),
          ((0.27, 0.1), (0.3, 0.06)), ((0.3, 0.06), (0.34, 0.1))]
       + poly_segs(ellipse_pts(0.15, 0.24, 0.06, 0.04, 8)) + poly_segs(ellipse_pts(0.36, 0.2, 0.05, 0.035, 8)))
PIG = (poly_segs(ellipse_pts(0.28, 0.2, 0.26, 0.12, 14))
       + [((0.12, 0.1), (0.12, 0.0)), ((0.2, 0.09), (0.2, 0.0)), ((0.36, 0.09), (0.36, 0.0)), ((0.44, 0.1), (0.44, 0.0))]
       + poly_segs([(0.53, 0.16), (0.6, 0.16), (0.6, 0.25), (0.53, 0.25)])
       + [((0.44, 0.29), (0.47, 0.37)), ((0.47, 0.37), (0.5, 0.28)),
          ((0.02, 0.24), (-0.04, 0.27)), ((-0.04, 0.27), (-0.03, 0.21)), ((-0.03, 0.21), (-0.08, 0.24))])
CHEESE = (poly_segs([(0, 0), (0.55, 0), (0.55, 0.3), (0, 0.12)])
          + poly_segs(ellipse_pts(0.18, 0.08, 0.04, 0.03, 8)) + poly_segs(ellipse_pts(0.4, 0.15, 0.05, 0.04, 8))
          + poly_segs(ellipse_pts(0.32, 0.05, 0.025, 0.02, 8)))

def text_width(body, size):
    return len(body) * size * 0.62

# Kuehlwand an der linken Wand: 7 Module a 2.5, y 1.0-18.5, Rueckseite x 0.3, Front x 1.3 (nach +X)
COOL_Y0, COOL_N, COOL_FRONT_X = 1.0, 7, 1.3
COOL_SECTIONS = (("MILCHPRODUKTE", 0.0, 5.0, COW), ("FEINKOST", 5.0, 7.5, None),
                 ("FERTIGGERICHTE", 7.5, 12.5, None), ("KÄSE & BUTTER", 12.5, 17.5, CHEESE))

def cooler_blende_mesh():
    """Holzblende 0.45 hoch ueber der Kuehlwand, 3D-Buchstaben 0.25 hoch / 4 cm tief, Symbole.
    Lokal: laeuft entlang +X (0 .. 17.5), Front bei y = 0 nach -Y; aufgestellt mit Drehung 90 Grad."""
    mb = MB(BEV)
    x0, x1, yfront = 0.0, 2.5 * COOL_N, 0.0
    mb.box((x1 - x0, 0.03, 0.45), ((x0 + x1) / 2, yfront - 0.015, 2.325), M["Wood_Light"])
    size = 0.35          # Versalhoehe ca. 0.25 m
    for body, a, b, sym in COOL_SECTIONS:
        cx = (a + b) / 2
        if sym is not None:
            cx += 0.4
        mb.text(body, size, Tr(cx, yfront - 0.05, 2.325) @ R_NEG_Y, M["Sign_Text"], 0.02)
        if sym is not None:
            draw_lines(mb, sym, cx - text_width(body, size) / 2 - 0.95, yfront - 0.04, 2.15, 1.0)
    return mb.mesh("FX_Cooler_Blende")

def wall_graphic_mesh():
    """Bildstreifen 0.8 m hoch (z 2.6-3.4) ueber der Kuehlwand, fiktive Bauernhof-Motive.
    Lokal entlang +X (0 .. 17.5), Wand bei y = 0, Bild zeigt nach -Y."""
    mb = MB(); y = -0.01; x0, x1 = 0.0, 2.5 * COOL_N
    mb.box((x1 - x0, 0.01, 0.8), ((x0 + x1) / 2, y, 3.0), M["Graphic_Sky"])
    pts = [(x0, 2.6)] + [(x, 2.95 + 0.12 * math.sin(x * 0.55) + 0.05 * math.sin(x * 1.7))
                         for x in [x0 + 0.5 * i for i in range(int((x1 - x0) / 0.5) + 1)]] + [(x1, 2.6)]
    yy = y - 0.006
    mb.poly([(px, yy, pz) for px, pz in pts], [tuple(range(len(pts)))], M["Graphic_Green"])
    for bx in (2.5, 8.5, 14.5):
        yy2 = y - 0.01
        mb.poly([(bx - 0.5, yy2, 2.75), (bx + 0.5, yy2, 2.75), (bx + 0.5, yy2, 3.1), (bx - 0.5, yy2, 3.1)],
                [(0, 1, 2, 3)], M["Graphic_Red"])
        mb.poly([(bx - 0.6, yy2, 3.1), (bx + 0.6, yy2, 3.1), (bx, yy2, 3.32)], [(0, 1, 2)], M["Graphic_Brown"])
        mb.poly([(bx - 0.15, yy2 - 0.002, 2.75), (bx + 0.15, yy2 - 0.002, 2.75),
                 (bx + 0.15, yy2 - 0.002, 2.97), (bx - 0.15, yy2 - 0.002, 2.97)], [(0, 1, 2, 3)], M["Graphic_Brown"])
    for sx in (5.0, 11.0, 16.0):
        mb.cyl(0.16, 0.004, (sx, y - 0.006, 3.2), M["Graphic_Yellow"], seg=20, axis='Y')
    return mb.mesh("FX_Wall_Graphic")

# ---------------------------------------------------------------- 3.3 / 3.4 Tiefkuehl
F_Z = (0.2, 0.55, 0.9, 1.25, 1.6)

def freezer_tall_mesh():
    """0.80 x 0.95 x 2.10, Front -Y, 1 Glastuer mit beheiztem schwarzem Rahmen, 5 Drahtkoerbe."""
    mb = MB(BEV); body, fr, g, st = M["Cooler_Body"], M["Cooler_Frame"], M["Glass_Door"], M["Steel"]
    Wd, D, H = 0.8, 0.95, 2.1
    mb.box((Wd, 0.05, H), (0, D / 2 - 0.025, H / 2), body)
    mb.box((Wd, D, 0.15), (0, 0, 0.075), body)
    mb.box((Wd, D, 0.12), (0, 0, H - 0.06), body)
    for x in (-Wd / 2 + 0.015, Wd / 2 - 0.015):
        mb.box((0.03, D, H), (x, 0, H / 2), body)
    dz0, dz1 = 0.15, H - 0.12
    dh = dz1 - dz0; yf = -D / 2 + 0.02
    mb.box((Wd - 0.1, 0.012, dh - 0.1), (0, yf, dz0 + dh / 2), g)
    for x in (-Wd / 2 + 0.03, Wd / 2 - 0.03):
        mb.box((0.05, 0.035, dh), (x, yf, dz0 + dh / 2), fr)
    for z in (dz0 + 0.025, dz1 - 0.025):
        mb.box((Wd - 0.02, 0.035, 0.05), (0, yf, z), fr)
    mb.box((0.03, 0.05, 0.7), (Wd / 2 - 0.09, yf - 0.035, 1.1), fr)
    for x in (-Wd / 2 + 0.06, Wd / 2 - 0.06):
        mb.box((0.015, 0.01, dh - 0.15), (x, yf + 0.05, dz0 + dh / 2), M["LED_Cool"])
    r = 0.002
    x0, x1, y0, y1, h = -0.33, 0.33, -0.35, 0.38, 0.22
    for zb in F_Z:
        for i in range(10):
            x = x0 + (x1 - x0) * i / 9
            mb.rod((x, y0, zb), (x, y1, zb), r, st)
        for j in range(9):
            y = y0 + (y1 - y0) * j / 8
            mb.rod((x0, y, zb), (x1, y, zb), r, st)
        cs = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        for z, rr in ((zb + h / 2, r), (zb + h, 0.003)):
            for a in range(4):
                p, q = cs[a], cs[(a + 1) % 4]
                mb.rod((*p, z), (*q, z), rr, st)
        for i in range(8):
            x = x0 + (x1 - x0) * i / 7
            for y in (y0, y1):
                mb.rod((x, y, zb), (x, y, zb + h), r, st)
        for j in range(1, 7):
            y = y0 + (y1 - y0) * j / 7
            for x in (x0, x1):
                mb.rod((x, y, zb), (x, y, zb + h), r, st)
    return mb.mesh("FX_Freezer_Tall")

def freezer_goods_mesh(v):
    rnd = random.Random(500 + v); mb = MB()
    for zb in F_Z:
        goods_row(mb, Tr(0, -0.34, zb + 0.004) @ Rz(-90), 0.62, 0.68, 0.16, rnd, PAL_FROZEN, 0.1, 0.2)
    return mb.mesh(f"GOODS_Freezer_V{v}")

# Tiefkuehl-Schraenke an der Rueckwand: 20 Module a 0.8, x 3.7-19.7, Front y 19.35 nach -Y
FRZ_X0, FRZ_N, FRZ_FRONT_Y = 3.7, 20, 19.35

def freezer_blende_mesh():
    """Holzblende ueber der TK-Reihe mit 'TIEFKÜHL' (Front -Y)."""
    mb = MB(BEV); x1 = FRZ_X0 + 0.8 * FRZ_N
    mb.box((x1 - FRZ_X0, 0.03, 0.45), ((FRZ_X0 + x1) / 2, FRZ_FRONT_Y - 0.015, 2.325), M["Wood_Light"])
    for xx in (FRZ_X0 + 4.0, x1 - 4.0):
        mb.text("TIEFKÜHL", 0.35, Tr(xx, FRZ_FRONT_Y - 0.05, 2.325) @ R_NEG_Y, M["Sign_Text"], 0.02)
    return mb.mesh("FX_Freezer_Blende")

def freezer_chest_mesh():
    """2.10 (Y) x 0.90 x 0.85, Glas-Schiebedeckel, Korpus weiss, Rand rot."""
    mb = MB(BEV); body = M["Cooler_Body"]
    mb.box((0.9, 2.1, 0.7), (0, 0, 0.35), body)
    for y in (-1.025, 1.025):
        mb.box((0.9, 0.05, 0.13), (0, y, 0.765), body)
    for x in (-0.425, 0.425):
        mb.box((0.05, 2.0, 0.13), (x, 0, 0.765), body)
    for y in (-1.03, 1.03):
        mb.box((0.92, 0.06, 0.025), (0, y, 0.84), M["Rim_Red"])
    for x in (-0.43, 0.43):
        mb.box((0.06, 2.12, 0.025), (x, 0, 0.84), M["Rim_Red"])
    mb.box((0.8, 1.0, 0.008), (0, -0.48, 0.835), M["Glass_Door"])
    mb.box((0.8, 1.0, 0.008), (0, 0.48, 0.822), M["Glass_Door"])
    mb.box((0.8, 1.98, 0.01), (0, 0, 0.705), M["LED_Cool"])
    return mb.mesh("FX_Freezer_Chest")

def chest_goods_mesh():
    rnd = random.Random(550); mb = MB()
    for x in (-0.2, 0.2):
        goods_row(mb, Tr(x + 0.19, 0, 0.71), 1.95, 0.38, 0.1, rnd, PAL_FROZEN, 0.15, 0.25)
    return mb.mesh("GOODS_Chest")

# ---------------------------------------------------------------- 4. Obst, Gemuese, Brot
def crate_mesh():
    """Euro-Obstkiste 0.40 (X) x 0.60 (Y) x 0.18, Gitterwaende (Alpha-Muster im Material)."""
    mb = MB(); c = M["Crate_Green"]
    mb.box((0.4, 0.6, 0.012), (0, 0, 0.006), c)
    for y in (-0.295, 0.295):
        mb.box((0.4, 0.01, 0.18), (0, y, 0.09), c)
    for x in (-0.195, 0.195):
        mb.box((0.01, 0.58, 0.18), (x, 0, 0.09), c)
    return mb.mesh("FX_Crate")

def fruit_mesh(col):
    """Obst in der Kiste (Ware): Unterlage + Reihen runder Fruechte."""
    mb = MB(); m = M[col]
    mb.box((0.37, 0.57, 0.06), (0, 0, 0.042), m)
    for i in range(4):
        for j in range(6):
            mb.cyl(0.04, 0.07, (-0.135 + 0.09 * i, -0.225 + 0.09 * j, 0.1), m, seg=8)
    return mb.mesh(f"GOODS_Fruit_{col.split('_')[-1]}")

PT_D = 1.3
PT_TILT = math.radians(15)

def pt_steps():
    sd = PT_D / 3
    return [(PT_D / 2 - sd * i, PT_D / 2 - sd * (i + 1), 0.75 + i * 0.2167) for i in range(3)]

def produce_tier_mesh():
    """Stufenregal 2.40 (Y) x 1.30 (X) x 1.40 hinten / 0.75 vorn, 3 Stufen a 15 Grad, Front +X."""
    mb = MB(BEV); wd = M["Wood_Light"]; sd = PT_D / 3; t = math.tan(PT_TILT)
    steps = pt_steps()
    prof = [(-0.65, 0.0), (0.65, 0.0)]
    for xf, xb, zf in steps:
        prof += [(xf, zf), (xb, zf + sd * t)]
    prof[-1] = (-0.65, steps[-1][2] + sd * t)
    prof.append((-0.65, 1.4))
    mb.prism_y(prof, -1.2, -1.17, wd)
    mb.prism_y(prof, 1.17, 1.2, wd)
    mb.box((0.02, 2.34, 0.75), (0.64, 0, 0.375), wd)
    mb.box((0.03, 2.4, 1.4), (-0.635, 0, 0.7), wd)
    for i, (xf, xb, zf) in enumerate(steps):
        mb.box((sd / math.cos(PT_TILT), 2.34, 0.02), ((xf + xb) / 2, 0, zf + sd * t / 2 - 0.01), wd,
               rot=(0, PT_TILT, 0))
        if i < 2:
            z_back, z_next = zf + sd * t, steps[i + 1][2]
            mb.box((0.02, 2.34, z_next - z_back + 0.02), (xb, 0, (z_back + z_next) / 2), wd)
    mb.box((0.03, 2.4, 0.12), (-0.62, 0, 1.46), M["Sign_Text"])            # Preistafel-Leiste
    for y in (-0.9, -0.3, 0.3, 0.9):
        mb.box((0.006, 0.2, 0.1), (-0.602, y, 1.46), M["PriceTag"])
    return mb.mesh("FX_Produce_Tier")

ISL_TILT = math.radians(12)

def produce_island_mesh():
    """Obst-Insel 2.40 (Y) x 1.60 (X) x 0.90, je Seite 4 schraege Kistenfaecher."""
    mb = MB(BEV); wd = M["Wood_Light"]; t = math.tan(ISL_TILT)
    mb.box((1.4, 2.3, 0.65), (0, 0, 0.325), wd)
    prof = [(-0.8, 0.0), (0.8, 0.0), (0.8, 0.9 - 0.8 * t), (0.0, 0.9), (-0.8, 0.9 - 0.8 * t)]
    mb.prism_y(prof, -1.2, -1.17, wd)
    mb.prism_y(prof, 1.17, 1.2, wd)
    for s in (-1, 1):
        mb.box((0.8 / math.cos(ISL_TILT), 2.34, 0.02), (s * 0.4, 0, 0.9 - 0.4 * t - 0.01), wd,
               rot=(0, s * ISL_TILT, 0))
        mb.box((0.03, 2.34, 0.12), (s * 0.785, 0, 0.9 - 0.8 * t + 0.03), wd)
        for k in range(1, 4):
            mb.box((0.8, 0.02, 0.1), (s * 0.4, -1.2 + 0.6 * k, 0.9 - 0.4 * t + 0.05), wd,
                   rot=(0, s * ISL_TILT, 0))
    return mb.mesh("FX_Produce_Island")

def promo_crate_pallet_mesh():
    """Saison-Palette: Europalette + rot-gruener Holz-Aufsatzkasten 1.20 x 0.80 x 0.60."""
    mb = MB(BEV); pallet_into(mb)
    red, green = M["Wood_Red"], M["Wood_Green"]
    z0 = 0.144
    mb.box((1.16, 0.76, 0.02), (0, 0, z0 + 0.01), red)
    for k in range(4):
        z = z0 + 0.02 + k * 0.15 + 0.06
        for y in (-0.39, 0.39):
            mb.box((1.2, 0.02, 0.12), (0, y, z), red)
        for x in (-0.59, 0.59):
            mb.box((0.02, 0.76, 0.12), (x, 0, z), red)
    for x in (-0.575, 0.575):
        for y in (-0.375, 0.375):
            mb.box((0.05, 0.05, 0.6), (x, y, z0 + 0.3), green)
    for y in (-0.39, 0.39):
        mb.box((1.22, 0.04, 0.03), (0, y, z0 + 0.6), green)
    for x in (-0.59, 0.59):
        mb.box((0.04, 0.8, 0.03), (x, 0, z0 + 0.6), green)
    return mb.mesh("FX_Promo_Crate_Pallet")

def strawberries_mesh():
    mb = MB()
    mb.box((1.14, 0.74, 0.38), (0, 0, 0.144 + 0.02 + 0.19), M["Cardboard"])
    for i in range(4):
        for j in range(3):
            x, y = -0.42 + 0.28 * i, -0.24 + 0.24 * j
            mb.box((0.26, 0.22, 0.06), (x, y, 0.58), M["Brand_Green"])
            mb.box((0.24, 0.2, 0.04), (x, y, 0.62), M["Produce_Red"])
    return mb.mesh("GOODS_Strawberries")

BAK_ROWS = [0.30 + 0.35 * i for i in range(5)]

def bakery_mesh():
    """Backstation 3.60 (Y) x 0.70 (X) x 2.10, Front +X, 4 x 5 Faecher mit Glasklappen."""
    mb = MB(BEV); wd, fr, g, st = M["Wood_Light"], M["Cooler_Frame"], M["Glass_Door"], M["Steel"]
    Wy, D, H = 3.6, 0.7, 2.1
    xb, xf = -D / 2, D / 2
    mb.box((0.03, Wy, H), (xb + 0.015, 0, H / 2), wd)
    for y in (-Wy / 2 + 0.02, Wy / 2 - 0.02):
        mb.box((D, 0.04, H), (0, y, H / 2), wd)
    mb.box((D, Wy, 0.05), (0, 0, H - 0.025), wd)
    mb.box((D, Wy, 0.05), (0, 0, 0.025), wd)
    cw = (Wy - 0.08) / 4
    for z in BAK_ROWS:
        mb.box((D - 0.03, Wy - 0.08, 0.02), (0.015, 0, z - 0.01), wd)
    for c in range(1, 4):
        mb.box((D - 0.03, 0.02, 1.75), (0.015, -Wy / 2 + 0.04 + cw * c, 0.30 + 0.875), wd)
    for c in range(4):
        cy = -Wy / 2 + 0.04 + cw * (c + 0.5)
        for z0 in BAK_ROWS:
            for k in range(9):
                yy = cy - 0.38 + 0.095 * k
                mb.rod((xb + 0.05, yy, z0 + 0.03), (xf - 0.05, yy, z0 + 0.03), 0.002, st)
            mb.box((0.006, 0.8, 0.33), (xf - 0.012, cy, z0 + 0.175), g, rot=(0, math.radians(-3), 0))
            mb.box((0.02, 0.82, 0.025), (xf - 0.01, cy, z0 + 0.335), fr)      # Scharnier oben
            mb.box((0.02, 0.82, 0.02), (xf - 0.004, cy, z0 + 0.02), fr)
            for yy in (cy - 0.405, cy + 0.405):
                mb.box((0.02, 0.02, 0.33), (xf - 0.008, yy, z0 + 0.175), fr)
            mb.box((0.03, 0.12, 0.015), (xf + 0.008, cy, z0 + 0.045), st)
    # Unterfach: Tueten + Zangen
    for k in range(3):
        mb.box((0.3, 0.4, 0.12), (0.0, -1.2 + 1.2 * k, 0.11), M["Text_White"])
    for k in range(4):
        y = 0.5 + 0.08 * k
        mb.rod((0.15, y, 0.06), (0.15, y + 0.03, 0.26), 0.006, st, seg=6)
    # Leuchtschild BACKSTUBE
    mb.box((0.05, Wy, 0.35), (xf - 0.025, 0, H + 0.175), M["Wood_Dark"])
    mb.text("BACKSTUBE", 0.24, Tr(xf + 0.004, 0, H + 0.175) @ R_POS_X, M["Text_Glow"], 0.004)
    return mb.mesh("FX_Bakery")

def bakery_goods_mesh():
    rnd = random.Random(600); mb = MB(); Wy = 3.6; cw = (Wy - 0.08) / 4
    for c in range(4):
        cy = -Wy / 2 + 0.04 + cw * (c + 0.5)
        for z0 in BAK_ROWS:
            for k in range(rnd.randint(4, 7)):
                mb.box((0.11, 0.08, 0.06), (rnd.uniform(-0.25, 0.2), cy + rnd.uniform(-0.32, 0.32), z0 + 0.065),
                       M["Bread"], rot=(0, 0, rnd.uniform(0, 3.14)))
    return mb.mesh("GOODS_Bakery")

def bake_rondell_mesh():
    """Broetchen-Rondell Ø 2.4 x 1.9, 4 Ebenen mit je 8 Faechern, Glasklappen rundum."""
    wd, g = M["Wood_Light"], M["Glass_Door"]
    mb = MB(BEV)
    mb.cyl(1.2, 0.35, (0, 0, 0.175), wd, seg=32)
    mb.cyl(0.12, 1.5, (0, 0, 1.1), wd, seg=12)
    for z in (0.35, 0.75, 1.15, 1.55):
        mb.cyl(1.12, 0.03, (0, 0, z + 0.015), wd, seg=32)
        for a in range(8):
            ang = a * math.pi / 4
            mb.box((1.0, 0.02, 0.36), (0.6 * math.cos(ang), 0.6 * math.sin(ang), z + 0.21), wd, rot=(0, 0, ang))
            a2 = ang + math.pi / 8
            mb.box((0.02, 0.84, 0.34), (1.16 * math.cos(a2), 1.16 * math.sin(a2), z + 0.2), g,
                   rot=(0, math.radians(-4), a2))
            mb.box((0.025, 0.86, 0.02), (1.165 * math.cos(a2), 1.165 * math.sin(a2), z + 0.37),
                   M["Cooler_Frame"], rot=(0, 0, a2))
    mb.cyl(1.2, 0.08, (0, 0, 1.86), wd, seg=32)
    return mb.mesh("FX_Bake_Rondell")

def rondell_goods_mesh():
    mb = MB()
    for z in (0.35, 0.75, 1.15, 1.55):
        for a in range(8):
            a2 = a * math.pi / 4 + math.pi / 8
            for k in range(3):
                r = 0.45 + 0.22 * k
                mb.box((0.12, 0.08, 0.06), (r * math.cos(a2), r * math.sin(a2), z + 0.06), M["Bread"],
                       rot=(0, 0, a2))
    return mb.mesh("GOODS_Rondell")

# ---------------------------------------------------------------- 5. Aktion
def promo_block_mesh():
    """4 Europaletten im Quadrat (2.40 x 1.60)."""
    mb = MB(BEV)
    for x in (-0.6, 0.6):
        for y in (-0.4, 0.4):
            pallet_into(mb, Tr(x, y, 0))
    return mb.mesh("FX_Promo_Block")

def promo_goods_mesh():
    rnd = random.Random(700); mb = MB()
    for px in (-0.6, 0.6):
        for py in (-0.4, 0.4):
            for layer in range(5):
                for i in range(3):
                    for j in range(2):
                        z = 0.144 + layer * 0.25
                        col = M["Cardboard"]
                        mb.box((0.39, 0.39, 0.245), (px - 0.4 + 0.4 * i, py - 0.2 + 0.4 * j, z + 0.1225), col)
                        if j == 0:
                            mb.box((0.3, 0.004, 0.08), (px - 0.4 + 0.4 * i, py - 0.397, z + 0.14),
                                   M[rnd.choice(PROD_ACCENTS)])
    return mb.mesh("GOODS_Promo_Block")

def promo_sign_mesh():
    """Haengeschild 2.0 x 0.02 x 0.50 'WOCHEN-HIT' an 2 Seilen bis zur Decke (z 4.5)."""
    mb = MB(BEV)
    mb.box((2.0, 0.02, 0.5), (0, 0, 0), M["Price_Week"])
    mb.text("WOCHEN-HIT", 0.24, Tr(0, -0.013, 0) @ R_NEG_Y, M["Text_White"], 0.003)
    mb.text("WOCHEN-HIT", 0.24, Tr(0, 0.013, 0) @ R_POS_Y, M["Text_White"], 0.003)
    for x in (-0.8, 0.8):
        mb.rod((x, 0, 0.25), (x, 0, 1.5), 0.002, M["Steel"])
    return mb.mesh("FX_Promo_Sign")

def sticker_mesh():
    mb = MB()
    mb.cyl(0.25, 0.001, (0, 0, 0.0115), M["Price_Offer"], seg=32)
    mb.cyl(0.18, 0.001, (0, 0, 0.0125), M["Text_White"], seg=32)
    mb.cyl(0.10, 0.001, (0, 0, 0.0135), M["Price_Offer"], seg=32)
    return mb.mesh("FX_Floor_Sticker")

def promo_table_mesh():
    """Wuehltisch 2.00 x 1.00 x 0.80, weiss, Rand 0.15, innen Gitterkorb."""
    mb = MB(BEV); wt, st = M["Shelf_White"], M["Steel"]
    mb.box((2.0, 1.0, 0.65), (0, 0, 0.325), wt)
    for y in (-0.485, 0.485):
        mb.box((2.0, 0.03, 0.15), (0, y, 0.725), wt)
    for x in (-0.985, 0.985):
        mb.box((0.03, 0.94, 0.15), (x, 0, 0.725), wt)
    for j in range(9):
        y = -0.4 + 0.1 * j
        mb.rod((-0.95, y, 0.67), (0.95, y, 0.67), 0.002, st)
    for i in range(19):
        x = -0.9 + 0.1 * i
        mb.rod((x, -0.45, 0.668), (x, 0.45, 0.668), 0.002, st)
    return mb.mesh("FX_Promo_Table")

def table_goods_mesh():
    rnd = random.Random(750); mb = MB()
    for y in (-0.22, 0.22):         # Reihen entlang der langen Tischseite (x), sonst ragen sie ueber den Rand
        goods_row(mb, Tr(0.0, y + 0.195, 0.672) @ Rz(90), 1.85, 0.38, 0.1, rnd, PAL_MIX, 0.15, 0.3)
    return mb.mesh("GOODS_Promo_Table")

# ---------------------------------------------------------------- 6. Kasse, Service, Wagen
def checkout_mesh(mirror=False, mast=True):
    """Kassentisch 4.50 (Y) x 1.00 x 0.90; Band vorn (+Y, Kunde kommt von hinten), Personal West.
    mirror=True: an x gespiegelt (Personal Ost) - Grundriss v4 braucht Personal Nord / Kunde Sued."""
    mb = MB(BEV); c, st = M["Counter"], M["Steel"]
    mb.box((1.0, 4.5, 0.85), (0, 0, 0.425), c)
    mb.box((1.0, 4.5, 0.05), (0, 0, 0.875), c)
    mb.box((0.5, 2.4, 0.02), (0.1, 1.05, 0.91), M["Belt"])                 # Foerderband
    for x in (-0.17, 0.37):
        mb.box((0.03, 2.4, 0.05), (x, 1.05, 0.925), c)
    mb.box((0.08, 0.6, 0.03), (0.44, 1.6, 0.935), c)                       # Warentrenner-Ablage
    for k in range(2):
        mb.box((0.04, 0.35, 0.03), (0.44, 1.45 + 0.3 * k, 0.965), M["Belt"])
    mb.box((0.3, 0.3, 0.008), (0.1, -0.35, 0.904), M["Glass"])            # Scanner
    mb.box((0.32, 0.32, 0.006), (0.1, -0.35, 0.9), st)
    mb.rod((-0.3, -0.55, 0.9), (-0.3, -0.55, 1.1), 0.015, st, seg=8)      # Bildschirm-Arm
    mb.box((0.02, 0.3, 0.22), (-0.27, -0.55, 1.2), M["Screen"], rot=(0, math.radians(15), 0))
    mb.box((0.03, 0.32, 0.24), (-0.29, -0.55, 1.2), c, rot=(0, math.radians(15), 0))
    mb.box((0.09, 0.16, 0.04), (0.44, -0.75, 0.94), M["Belt"], rot=(0, math.radians(-15), 0))   # Kartenterminal
    mb.box((0.004, 0.08, 0.05), (0.48, -0.75, 0.955), M["Screen"], rot=(0, math.radians(-15), 0))
    mb.box((0.9, 1.2, 0.02), (0.0, -1.65, 0.91), st)                       # Ablage hinten
    mb.rod((0.0, -1.05, 0.93), (0.0, -2.2, 0.95), 0.012, st, seg=8)        # Trennstange (schwenkbar)
    mb.cyl(0.02, 0.06, (0.0, -1.05, 0.93), st, seg=8)
    # Drehstuhl (West)
    ch = M["Chair_Black"]
    for a in range(5):
        ang = a * 2 * math.pi / 5
        mb.rod((-0.85, -0.55, 0.06), (-0.85 + 0.28 * math.cos(ang), -0.55 + 0.28 * math.sin(ang), 0.04), 0.015, ch, seg=6)
        mb.cyl(0.025, 0.04, (-0.85 + 0.28 * math.cos(ang), -0.55 + 0.28 * math.sin(ang), 0.025), ch, seg=8)
    mb.cyl(0.025, 0.6, (-0.85, -0.55, 0.36), st, seg=10)
    mb.cyl(0.22, 0.08, (-0.85, -0.55, 0.68), ch, seg=16)
    mb.box((0.06, 0.4, 0.35), (-1.08, -0.55, 0.95), ch)
    mb.rod((-1.05, -0.55, 0.68), (-1.08, -0.55, 0.8), 0.015, st, seg=6)
    # Kassennummer: Mast Ø 0.05 x 2.4 + Leuchtkasten
    if mast:
        mb.cyl(0.025, 2.4, (-0.45, 0.0, 1.2), st, seg=10)
        mb.box((0.3, 0.1, 0.3), (-0.45, 0.0, 2.55), c)
    if mirror:
        for v in mb.bm.verts:
            v.co.x = -v.co.x
    return mb.mesh("FX_Checkout")

def checkout_mast_mesh():
    """Kassennummer-Mast Ø 0.05 x 2.4 mit Leuchtkasten 0.3 x 0.1 x 0.3 (Grundriss v4: am Westende des Tisches)."""
    mb = MB(BEV)
    mb.cyl(0.025, 2.4, (0, 0, 1.2), M["Steel"], seg=10)
    mb.box((0.1, 0.3, 0.3), (0, 0, 2.55), M["Counter"])
    return mb.mesh("FX_Checkout_Mast")

CR_Z = (0.12, 0.42, 0.72, 1.02)

def checkout_rack_mesh():
    """Kassenregal 1.25 (X) x 0.40 (Y) x 1.40, Front -Y lokal, 4 Boeden mit Preisleiste (Quengelware)."""
    mb = MB(BEV); g = M["Shelf_Grey"]; L, D = 1.25, 0.4
    mb.box((L, D, 0.12), (0, 0, 0.06), g)
    mb.box((L - 0.05, 0.03, 1.26), (0, D / 2 - 0.015, 0.75), M["Shelf_Back"])
    for xx in (-L / 2 + 0.0125, L / 2 - 0.0125):
        mb.box((0.025, D, 1.4), (xx, 0, 0.7), g)
    for k, z in enumerate(CR_Z):
        if k > 0:
            mb.box((L - 0.05, D - 0.05, 0.02), (0, 0.0, z - 0.01), g)
        rz = 0.10 if k == 0 else z - 0.012
        mb.box((L - 0.05, 0.01, 0.04), (0, -D / 2 - 0.005, rz), M["PriceRail"])
        for i in range(5):
            x = -0.5 + 0.25 * i
            mb.box((0.08, 0.008, 0.04), (x, -D / 2 - 0.014, rz), M["ESL"])
    mb.box((L, D, 0.03), (0, 0, 1.385), g)
    return mb.mesh("FX_Checkout_Rack")

def sco_mesh():
    """SB-Kasse: Saeule 0.6 x 0.6 x 1.0, Bildschirm 0.40 x 0.30 (20 Grad) auf z 1.25, Ablage mit Waage."""
    mb = MB(BEV); gr, st = M["SCO_Grey"], M["Steel"]
    mb.box((0.6, 0.6, 1.0), (0, 0, 0.5), gr)
    mb.box((0.3, 0.3, 0.008), (0, 0.1, 1.004), M["Glass"])
    mb.box((0.32, 0.32, 0.006), (0, 0.1, 1.0), st)
    mb.box((0.08, 0.06, 0.25), (0, -0.2, 1.12), gr)
    mb.box((0.42, 0.03, 0.32), (0, -0.17, 1.25), gr, rot=(math.radians(20), 0, 0))
    mb.box((0.40, 0.006, 0.30), (0, -0.152, 1.255), M["Screen"], rot=(math.radians(20), 0, 0))
    mb.box((0.45, 0.45, 0.03), (0.525, 0, 0.85), gr)
    mb.box((0.06, 0.06, 0.85), (0.525, 0, 0.425), gr)
    mb.box((0.4, 0.4, 0.01), (0.525, 0, 0.87), st)
    mb.box((0.62, 0.02, 0.03), (0, 0.31, 0.97), M["LED_Blue"])
    return mb.mesh("FX_SelfCheckout")

def bottle_return_mesh(depth=0.7):
    """Pfandautomat (in die Wand eingebaut): Front 0.90 x 1.90 in der YZ-Ebene, Front +X."""
    mb = MB(BEV); gr = M["Machine_Grey"]
    mb.box((depth, 0.9, 1.9), (-depth / 2, 0, 0.95), gr)
    mb.cyl(0.125, 0.012, (0.006, 0, 1.05), M["Steel"], seg=24, axis='X')
    mb.cyl(0.11, 0.02, (0.006, 0, 1.05), M["Sign_Text"], seg=24, axis='X')
    mb.box((0.01, 0.2, 0.15), (0.005, 0, 1.33), M["Screen"])
    mb.box((0.008, 0.3, 0.45), (0.004, 0.27, 1.2), M["Brand_Blue"])
    for z in (1.33, 1.2, 1.07):
        mb.box((0.004, 0.24, 0.04), (0.009, 0.27, z), M["Brand_Yellow"])
    mb.box((0.012, 0.1, 0.015), (0.006, -0.3, 1.25), M["Sign_Text"])
    mb.box((0.012, 0.12, 0.08), (0.006, -0.3, 1.33), M["Text_White"])
    return mb.mesh("FX_Bottle_Return")

def cart_mesh():
    """180-l-Wagen 1.032 x 0.595 x 1.025, Rollen Ø 0.125, Draht Ø 5 mm, Griff bei -X."""
    st, blue, yel, tire = M["Steel"], M["Cart_Handle"], M["Brand_Yellow"], M["Tire"]
    mb = MB(); r = 0.0025
    xh = -0.516 + 0.0175
    xb, xf, zb, zt = -0.44, 0.50, 0.50, 0.90
    hwb, hwf = 0.2875, 0.24
    hw = lambda x: hwb + (hwf - hwb) * (x - xb) / (xf - xb)
    for i in range(10):
        x = xb + (xf - xb) * i / 9
        mb.rod((x, -hw(x), zb), (x, hw(x), zb), r, st)
    for j in range(7):
        t = j / 6
        mb.rod((xb, -hw(xb) + 2 * hw(xb) * t, zb), (xf, -hw(xf) + 2 * hw(xf) * t, zb), r, st)
    cs = [(xb, -hw(xb)), (xf, -hw(xf)), (xf, hw(xf)), (xb, hw(xb))]
    for k in range(5):
        z = zb + (zt - zb) * k / 4
        rr = 0.005 if k in (0, 4) else r
        for a in range(3):                    # Seiten + Front; Rueckseite = Klappe
            p, q = cs[a], cs[a + 1]
            mb.rod((*p, z), (*q, z), rr, st, seg=6 if rr > r else 4)
    for i in range(19):
        x = xb + (xf - xb) * i / 18
        for s in (-1, 1):
            mb.rod((x, s * hw(x), zb), (x, s * hw(x), zt), r, st)
    for j in range(11):
        yy = -hwf + 2 * hwf * j / 10
        mb.rod((xf, yy, zb), (xf, yy, zt), r, st)
    for j in range(12):                       # Klappe hinten, leicht schraeg
        yy = -hw(xb) + 2 * hw(xb) * j / 11
        mb.rod((xb, yy, zb + 0.02), (xb - 0.03, yy, zt), r, st)
    mb.rod((xb - 0.03, -hw(xb), zt), (xb - 0.03, hw(xb), zt), 0.005, st, seg=6)
    mb.rod((xb, -hw(xb), zb + 0.02), (xb, hw(xb), zb + 0.02), 0.005, st, seg=6)
    mb.box((0.012, 0.36, 0.2), (xb - 0.036, 0, zt - 0.13), blue, rot=(0, math.radians(-4), 0))   # Kindersitz-Klappe
    zc = 0.14
    for s in (-1, 1):
        mb.rod((xh, s * 0.262, 1.0075), (-0.45, s * 0.25, zc), 0.012, st, seg=8)
        mb.rod((-0.45, s * 0.25, zc), (0.45, s * 0.2, zc), 0.012, st, seg=8)
        mb.rod((0.42, s * 0.2, zc), (0.45, s * 0.22, zb), 0.01, st, seg=8)
        mb.rod((xb, s * hw(xb), zt), (xh + 0.02, s * 0.262, 1.0), 0.008, st, seg=6)
    mb.rod((-0.45, -0.25, zc), (-0.45, 0.25, zc), 0.012, st, seg=8)
    mb.rod((0.45, -0.2, zc), (0.45, 0.2, zc), 0.012, st, seg=8)
    for j in range(5):
        yy = -0.2 + 0.1 * j
        mb.rod((-0.42, yy, zc + 0.012), (0.42, yy, zc + 0.012), r, st)
    mb.cyl(0.0175, 0.54, (xh, 0, 1.0075), blue, seg=12, axis='Y')          # Schiebegriff Ø 0.035
    mb.box((0.04, 0.08, 0.05), (xh + 0.03, 0, 0.99), yel)                  # Pfandschloss
    for (x, y) in ((-0.42, 0.235), (-0.42, -0.235), (0.43, 0.19), (0.43, -0.19)):
        mb.cyl(0.0625, 0.03, (x, y, 0.0625), tire, seg=14, axis='Y')
        mb.rod((x, y, 0.0625), (x, y, zc), 0.008, st, seg=6)
        mb.box((0.04, 0.05, 0.02), (x, y, 0.135), st)
    return mb.mesh("FX_Cart")

def basket_fx_mesh():
    """Einkaufskorb 0.43 x 0.30 x 0.22, rot, Gitterwaende (konisch, damit er stapelbar ist)."""
    mb = MB(); red = M["Basket_Red"]
    bx, by, tx, ty, h = 0.185, 0.125, 0.215, 0.15, 0.22
    v = [(-bx, -by, 0), (bx, -by, 0), (bx, by, 0), (-bx, by, 0),
         (-tx, -ty, h), (tx, -ty, h), (tx, ty, h), (-tx, ty, h)]
    mb.poly(v, [(0, 3, 2, 1), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], red)
    cs = [(-tx, -ty), (tx, -ty), (tx, ty), (-tx, ty)]
    for a in range(4):
        p, q = cs[a], cs[(a + 1) % 4]
        mb.rod((*p, h), (*q, h), 0.006, red, seg=6)
    for s in (-1, 1):                         # 2 schwarze Buegelgriffe (eingeklappt)
        mb.rod((-0.12, s * 0.16, h + 0.008), (0.12, s * 0.16, h + 0.008), 0.006, M["Chair_Black"], seg=6)
        for x in (-0.12, 0.12):
            mb.rod((x, s * 0.16, h + 0.008), (x * 1.3, s * 0.152, h - 0.02), 0.005, M["Chair_Black"], seg=6)
    return mb.mesh("FX_Basket")

def basket_stand_mesh():
    mb = MB(BEV)
    mb.box((0.45, 0.32, 0.04), (0, 0, 0.05), M["SCO_Grey"])
    for x in (-0.18, 0.18):
        for y in (-0.12, 0.12):
            mb.cyl(0.025, 0.02, (x, y, 0.025), M["Tire"], seg=10, axis='Y')
    return mb.mesh("FX_Basket_Stand")

def rollcontainer_mesh():
    """Gitter-Rollwagen 0.72 x 0.80 x 1.60, verzinkt, vorn offen (-Y)."""
    mb = MB(BEV); st = M["Steel"]
    mb.box((0.72, 0.8, 0.06), (0, 0, 0.13), st)
    for x in (-0.3, 0.3):
        for y in (-0.33, 0.33):
            mb.cyl(0.05, 0.04, (x, y, 0.05), M["Tire"], seg=12, axis='X')
    rr, R = 0.004, 0.012
    for (x, y) in ((-0.36, -0.4), (0.36, -0.4), (-0.36, 0.4), (0.36, 0.4)):
        mb.rod((x, y, 0.16), (x, y, 1.6), R, st, seg=6)
    for z in (0.16, 0.6, 1.1, 1.6):
        mb.rod((-0.36, 0.4, z), (0.36, 0.4, z), R if z in (0.16, 1.6) else rr, st, seg=6)
        for x in (-0.36, 0.36):
            mb.rod((x, -0.4, z), (x, 0.4, z), R if z in (0.16, 1.6) else rr, st, seg=6)
    for i in range(1, 7):
        x = -0.36 + 0.72 * i / 7
        mb.rod((x, 0.4, 0.16), (x, 0.4, 1.6), rr, st)
    for j in range(1, 8):
        y = -0.4 + 0.8 * j / 8
        for x in (-0.36, 0.36):
            mb.rod((x, y, 0.16), (x, y, 1.6), rr, st)
    return mb.mesh("FX_Rollcontainer")

def magazine_rack_mesh():
    """Zeitschriftenstaender 0.60 x 0.35 x 1.50, dunkelgrau, 4 schraege Faecher, Front -Y."""
    mb = MB(BEV); d = M["Shelf_Dark"]
    mb.box((0.6, 0.03, 1.5), (0, 0.16, 0.75), d)
    for x in (-0.29, 0.29):
        mb.box((0.02, 0.35, 1.5), (x, 0, 0.75), d)
    mb.box((0.6, 0.35, 0.08), (0, 0, 0.04), d)
    for k in range(4):
        z = 0.25 + 0.33 * k
        mb.box((0.56, 0.3, 0.015), (0, 0.0, z), d, rot=(math.radians(-25), 0, 0))
        mb.box((0.56, 0.015, 0.06), (0, -0.14, z - 0.02), d)
        for i in range(3):
            mb.box((0.17, 0.006, 0.24), (-0.19 + 0.19 * i, -0.12, z + 0.1), M[PROD_ACCENTS[(k + i) % 5]],
                   rot=(math.radians(-25), 0, 0))
    return mb.mesh("FX_Magazine_Rack")

def extinguisher_mesh():
    """Feuerloescher Ø 0.15 x 0.55 mit Wandhalter und Schild; Wand liegt lokal bei y = 0 (+Y)."""
    mb = MB(BEV)
    mb.cyl(0.075, 0.55, (0, -0.1, 0.9), M["Extinguisher_Red"], seg=16)
    mb.cyl(0.03, 0.08, (0, -0.1, 1.21), M["Sign_Text"], seg=8)
    mb.box((0.06, 0.03, 0.4), (0, -0.015, 0.9), M["Steel"])
    mb.box((0.16, 0.06, 0.02), (0, -0.05, 0.75), M["Steel"])
    mb.box((0.2, 0.01, 0.2), (0, -0.005, 1.45), M["Extinguisher_Red"])
    mb.box((0.08, 0.004, 0.12), (0, -0.012, 1.45), M["Text_White"])
    return mb.mesh("FX_Extinguisher")

def exit_sign_mesh():
    mb = MB(BEV)
    mb.box((0.4, 0.05, 0.2), (0, 0, 0), M["Exit_Green"])
    for R, y in ((R_NEG_Y, -0.027), (R_POS_Y, 0.027)):
        mb.text("AUSGANG", 0.075, Tr(0, y, 0) @ R, M["Text_White"], 0.002)
    return mb.mesh("FX_Exit_Sign")

def mirror_mesh():
    mb = MB()
    mb.cyl_m(0.3, 0.02, Rx(math.radians(90 - 45)), M["Steel"], seg=24)
    mb.cyl_m(0.31, 0.015, Tr(0, 0.006, 0.006) @ Rx(math.radians(90 - 45)), M["Sign_Text"], seg=24)
    mb.rod((0, 0.02, 0.2), (0, 0.02, 1.5), 0.01, M["Steel"], seg=6)
    return mb.mesh("FX_Mirror")

def bin_mesh():
    mb = MB(BEV)
    mb.cyl(0.175, 0.7, (0, 0, 0.35), M["Steel"], seg=20)
    mb.cyl(0.18, 0.04, (0, 0, 0.71), M["Sign_Text"], seg=20)
    return mb.mesh("FX_Bin")

# ---------------------------------------------------------------- 7. Schilder, Licht
def ring_sign_mesh():
    """Rundes Haengeschild Ø 2.0, 0.45 hoch, Wand 0.05, Text rundum, 3 Seile."""
    mb = MB(); wd = M["Wood_Light"]; n = 40; r = 0.975
    for i in range(n):
        a = 2 * math.pi * i / n
        mb.box((0.05, 2 * math.pi * r / n + 0.01, 0.45), (r * math.cos(a), r * math.sin(a), 0), wd, rot=(0, 0, a))
    body = "OBST & GEMÜSE - FRISCH VOM MARKT - "
    step = 2 * math.pi / len(body)
    for k, ch in enumerate(body):
        if ch == " ":
            continue
        a = -math.pi / 2 + k * step
        Wm = Tr(1.002 * math.cos(a), 1.002 * math.sin(a), 0) @ Rz(math.degrees(a) + 90) @ Rx(math.radians(90))
        mb.text(ch, 0.2, Wm, M["Sign_Text"], 0.003)
    for i in range(3):
        a = 2 * math.pi * i / 3
        mb.rod((r * math.cos(a), r * math.sin(a), 0.225), (r * math.cos(a), r * math.sin(a), 1.1), 0.002, M["Steel"])
    return mb.mesh("FX_Sign_Ring")

def aisle_sign_mesh():
    """Gang-Tafel 1.20 x 0.03 x 0.40 mit abgerundeten Ecken, 2 Seile bis zur Decke."""
    mb = MB(); rc = 0.06; prof = []
    for (cx, cz, a0) in ((0.54, -0.14, -90), (0.54, 0.14, 0), (-0.54, 0.14, 90), (-0.54, -0.14, 180)):
        for k in range(4):
            a = math.radians(a0 + 30 * k)
            prof.append((cx + rc * math.cos(a), cz + rc * math.sin(a)))
    mb.prism_y(prof, -0.015, 0.015, M["Wood_Light"])
    for x in (-0.45, 0.45):
        mb.rod((x, 0, 0.2), (x, 0, 1.7), 0.002, M["Steel"])
    return mb.mesh("FX_Sign_Aisle")

def spot_round_mesh():
    mb = MB()
    mb.cyl(0.075, 0.05, (0, 0, 0.0), M["Frame_DarkGrey"], seg=16)
    mb.cyl(0.06, 0.005, (0, 0, -0.026), M["Lamp_Lens"], seg=16)
    return mb.mesh("FX_Spot_Round")

PRODUCE_SPOTS = [(21.75 + 1.5 * i, 3.4 + 1.25 * j) for i in range(9) for j in range(3)]
AISLE_TEXTS = ("KONSERVEN", "FRÜHSTÜCK & BACKEN", "SÜSSWAREN", "SNACKS & GETRÄNKE")   # je Gang (AISLE_Y)
# LED-Lichtlinien (Grundriss v4, Abschnitt 4): (Richtung, feste Koordinate, Start, Segmente); x-Segmente 2.5 m, y-Segmente 2.0 m
LED_LINES = [("x", 2.05, 1.5, 13)] + [("x", y, 2.0, 13) for y in AISLE_Y] + [("y", 41.4, 4.3, 8)]
LED_SEG = {"x": 2.5, "y": 2.0}
# Kassen: 5 Tische 4.5 x 1.0, lange Seite in x (x 35.9-40.4), Band am Westende, Kunde laeuft nach +X
CHK_X0, CHK_X1 = 35.9, 40.4
CHK_Y = (6.8, 9.8, 12.8, 15.8, 18.8)
OG_X0 = 21.3                                    # Obst-Doppelreihe x 21.3-33.3
WALL_FL = (3.7, 7)                              # Wandregal Front links: Start x, Module
WALL_FR = (21.3, 10)                            # Wandregal Front rechts
WALL_BK = (21.3, 10)                            # Wandregal hinten
WALL_FRONT_Y, WALL_BACK_Y = 0.55, 20.05         # Mittellinie der Wandregale (0.55 tief)
PALLETS = [(x, y) for y in (4.0, 4.8) for x in (4.3, 5.5, 6.7)]
ISLAND = (8.9, 3.3)                             # Frischfleisch-Insel: x0, y0 (Sued) - 4 Module a 2.5

def fxm(t, name, coll, M4):
    o = bpy.data.objects.new(name, TPL[t])
    o.matrix_world = M4
    coll.objects.link(o)
    return o

def goodsm(name, coll, me, M4):
    o = bpy.data.objects.new(name, me)
    o.matrix_world = M4
    coll.objects.link(o)
    return o

def prospekt_sign_mesh():
    """Rotes Haengeschild 0.02 x 0.8 x 0.4 'AUS DEM PROSPEKT' (beidseitig, Blick +/-X), Seile zur Decke."""
    mb = MB(BEV)
    mb.box((0.02, 0.8, 0.4), (0, 0, 0), M["Price_Offer"])
    for R, x in ((R_NEG_X, -0.013), (R_POS_X, 0.013)):
        mb.text("AUS DEM\nPROSPEKT", 0.12, Tr(x, 0, 0) @ R, M["Text_White"], 0.003)
    for y in (-0.3, 0.3):
        mb.rod((0, y, 0.2), (0, y, 1.7), 0.002, M["Steel"])
    return mb.mesh("FX_Sign_Prospekt")

def build_fixtures():
    rnd = random.Random(77)
    S = COLL
    # ---- 2. Gondeln (quer) + Kopfregale, Zone GONDELN
    C = S["Z_GONDELN"]
    tpl("FX_Gondola", gondola_module_mesh())
    gv = [gondola_goods_mesh(v) for v in range(5)]
    tpl("FX_Endcap", endcap_mesh(False))
    tpl("FX_Endcap_Aktion", endcap_mesh(True))
    ev = [endcap_goods_mesh(v) for v in range(3)]
    tpl("FX_Sign_Prospekt", prospekt_sign_mesh())
    for gi, (g, (x0, yc, n)) in enumerate(GONDOLAS.items()):
        for m in range(1, n + 1):
            loc = (g_mod_x(g, m), yc, 0)
            fx("FX_Gondola", f"FX_Gondola_{g}_M{m:02d}", C, loc, 90)        # lokal West = Seite S
            goods(f"GOODS_Gondola_{g}_M{m:02d}", C, rnd.choice(gv), loc, 90)
        for end, (x, rz) in enumerate(((x0 - 0.3, -90), (x0 + n * G_LEN + 0.3, 90))):
            t = "FX_Endcap_Aktion" if (gi + end) % 2 == 0 else "FX_Endcap"
            nm = f"{g}_{'W' if end == 0 else 'O'}"
            fx(t, "FX_Endcap_" + nm, C, (x, yc, 0), rz)
            goods("GOODS_Endcap_" + nm, C, rnd.choice(ev), (x, yc, 0), rz)
        if g != "G0":                       # rote Prospekt-Schilder ueber den West-Kopfregalen
            fx("FX_Sign_Prospekt", f"FX_Sign_Prospekt_{g}", C, (21.0, yc, 2.8))

    # ---- Wandregale: Front links (Haushalt), Front rechts + hinten (Getraenke)
    tpl("FX_WallShelf_Haushalt", wall_shelf_mesh(False, WZ_HH, "FX_WallShelf_Haushalt"))
    tpl("FX_WallShelf_Getraenke", wall_shelf_mesh(False, WZ_DRINK, "FX_WallShelf_Getraenke"))
    for tag, (x0, n), y, rz, t, coll in (("FL", WALL_FL, WALL_FRONT_Y, 90, "FX_WallShelf_Haushalt", S["Z_FRONT"]),
                                         ("FR", WALL_FR, WALL_FRONT_Y, 90, "FX_WallShelf_Getraenke", S["Z_FRONT"]),
                                         ("H", WALL_BK, WALL_BACK_Y, -90, "FX_WallShelf_Getraenke", S["Z_HINTEN"])):
        for i in range(n):
            fx(t, f"FX_WallShelf_{tag}_{i + 1:02d}", coll, (x0 + G_LEN * (i + 0.5), y, 0), rz)

    # ---- Getraenke-Paletten (Zone KUEHL, vor der Kuehlwand), lange Seite in x
    C = S["Z_KUEHL"]
    tpl("FX_PalletSpot", pallet_mesh("FX_PalletSpot"))
    for i, (x, y) in enumerate(PALLETS):
        fx("FX_PalletSpot", f"FX_PalletSpot_{i + 1:02d}", C, (x, y, 0))

    # ---- 3. Kuehlung
    tpl("FX_Cooler_Doors", cooler_doors_mesh())
    tpl("FX_Cooler_Curved", cooler_curved_mesh())
    cg = [cooler_goods_mesh(v) for v in range(3)]
    mg = curved_goods_mesh()
    for i in range(COOL_N):                 # Kuehlwand an der linken Wand, Front nach +X
        loc = (COOL_FRONT_X - 0.5, COOL_Y0 + 2.5 * (i + 0.5), 0)
        fx("FX_Cooler_Doors", f"FX_Cooler_Doors_{i + 1:02d}", C, loc, 90)
        goods(f"GOODS_Cooler_{i + 1:02d}", C, cg[i % 3], loc, 90)
    obj("FX_Cooler_Blende", cooler_blende_mesh(), C, (COOL_FRONT_X, COOL_Y0, 0), (0, 0, math.radians(90)))
    obj("FX_Wall_Graphic", wall_graphic_mesh(), C, (SX0, COOL_Y0, 0), (0, 0, math.radians(90)))
    ix, iy = ISLAND                         # Frischfleisch-Insel: Sued gebogen (Fleisch), Nord Tueren (Wurst & Kaese)
    for i in range(4):
        x = ix + 2.5 * (i + 0.5)
        fx("FX_Cooler_Curved", f"FX_Cooler_Curved_{i + 1:02d}", C, (x, iy + 0.525, 0))
        goods(f"GOODS_Cooler_Curved_{i + 1:02d}", C, mg, (x, iy + 0.525, 0))
        fx("FX_Cooler_Doors", f"FX_Cooler_Island_{i + 1:02d}", C, (x, iy + 1.05 + 0.5, 0), 180)
        goods(f"GOODS_Cooler_Island_{i + 1:02d}", C, cg[(i + 1) % 3], (x, iy + 1.05 + 0.5, 0), 180)
    tpl("FX_Freezer_Tall", freezer_tall_mesh())
    fg = [freezer_goods_mesh(v) for v in range(2)]
    for i in range(FRZ_N):
        loc = (FRZ_X0 + 0.8 * (i + 0.5), FRZ_FRONT_Y + 0.475, 0)
        fx("FX_Freezer_Tall", f"FX_Freezer_{i + 1:02d}", C, loc)
        goods(f"GOODS_Freezer_{i + 1:02d}", C, fg[i % 2], loc)
    obj("FX_Freezer_Blende", freezer_blende_mesh(), C)

    # ---- 4. Obst, Gemuese, Brot (Zone FRONT)
    C = S["Z_FRONT"]
    tpl("FX_Crate", crate_mesh())
    fruit = [fruit_mesh(c) for c in ("Produce_Green", "Produce_Red", "Produce_Orange", "Produce_Yellow")]
    cnt = [0]
    def crate_at(M4):
        cnt[0] += 1
        fxm("FX_Crate", f"FX_Crate_{cnt[0]:03d}", C, M4)
        goodsm(f"GOODS_Fruit_{cnt[0]:03d}", C, fruit[rnd.randrange(4)], M4)
    tpl("FX_Produce_Tier", produce_tier_mesh())
    sd = PT_D / 3
    for row, (cy, rz) in enumerate(((3.3 + PT_D / 2, -90), (3.3 + PT_D * 1.5, 90))):   # Sued (Front -Y), Nord (+Y)
        for t in range(5):
            cx = OG_X0 + 1.2 + 2.4 * t
            Wt = Tr(cx, cy, 0) @ Rz(rz)
            fxm("FX_Produce_Tier", f"FX_Produce_Tier_{'SN'[row]}{t + 1}", C, Wt)
            for xf, xb, zf in pt_steps():
                for yy in (-0.9, -0.3, 0.3, 0.9):
                    crate_at(Wt @ Tr((xf + xb) / 2, yy, zf + sd / 2 * math.tan(PT_TILT)) @ Ry(PT_TILT))
    tpl("FX_Promo_Crate_Pallet", promo_crate_pallet_mesh())
    sb = strawberries_mesh()
    for i, x in enumerate((OG_X0 - 0.4, OG_X0 + 12.0 + 0.4)):      # Koepfe der O&G-Reihe, lange Seite in y
        fx("FX_Promo_Crate_Pallet", f"FX_Promo_Crate_Pallet_{i + 1:02d}", C, (x, 4.6, 0), 90)
        goods(f"GOODS_Strawberries_{i + 1:02d}", C, sb, (x, 4.6, 0), 90)
    tpl("FX_Bakery", bakery_mesh())
    fx("FX_Bakery", "FX_Bakery_01", C, (14.8, SY0 + 0.35, 0), 90)
    goods("GOODS_Bakery_01", C, bakery_goods_mesh(), (14.8, SY0 + 0.35, 0), 90)
    tpl("FX_Sign_Ring", ring_sign_mesh())
    fx("FX_Sign_Ring", "FX_Sign_Ring_01", C, (OG_X0 + 6.0, 4.6, 3.4))

    # ---- 5. Aktion (Werbetermin Do, Food-Aktion, Food Vorwochen)
    C = S["Z_AKTION"]
    tpl("FX_Promo_Block", promo_block_mesh())
    tpl("FX_Promo_Sign", promo_sign_mesh())
    tpl("FX_Floor_Sticker", sticker_mesh())
    pg = promo_goods_mesh()
    for i, x in enumerate((4.9, 7.3, 9.7, 12.1, 15.7, 18.1)):
        fx("FX_Promo_Block", f"FX_Promo_Block_{i + 1:02d}", C, (x, 9.3, 0))
        goods(f"GOODS_Promo_Block_{i + 1:02d}", C, pg, (x, 9.3, 0))
        fx("FX_Promo_Sign", f"FX_Promo_Sign_{i + 1:02d}", C, (x, 9.3, 3.0))
        fx("FX_Floor_Sticker", f"FX_Floor_Sticker_{i + 1:02d}", C, (x, 8.15, 0))
    tpl("FX_Promo_Table", promo_table_mesh())
    tg = table_goods_mesh()
    for i, x in enumerate((15.5, 17.5)):
        fx("FX_Promo_Table", f"FX_Promo_Table_{i + 1:02d}", C, (x, 12.9, 0))
        goods(f"GOODS_Promo_Table_{i + 1:02d}", C, tg, (x, 12.9, 0))

    # ---- 6. Kassen (5 Stueck, Personal Nord, Kunde Sued), Kassenregale, Spots
    C = S["Z_KASSE"]
    tpl("FX_Checkout", checkout_mesh(mirror=True, mast=False))
    tpl("FX_Checkout_Mast", checkout_mast_mesh())
    tpl("FX_Checkout_Rack", checkout_rack_mesh())
    xc = (CHK_X0 + CHK_X1) / 2
    for i, y in enumerate(CHK_Y):
        k = i + 1
        fx("FX_Checkout", f"FX_Checkout_K{k}", C, (xc, y, 0), 90)
        fx("FX_Checkout_Mast", f"FX_Checkout_Mast_K{k}", C, (CHK_X0 + 0.15, y + 0.3, 0))
        mb = MB()
        mb.text(str(k), 0.22, Tr(-0.054, 0, 0) @ R_NEG_X, M["Number_Green"], 0.003)
        mb.text(str(k), 0.22, Tr(0.054, 0, 0) @ R_POS_X, M["Number_Green"], 0.003)
        obj(f"FX_Checkout_Number_K{k}", mb.mesh(f"FX_Checkout_Number_K{k}"), C, (CHK_X0 + 0.15, y + 0.3, 2.55))
        fx("FX_Checkout_Rack", f"FX_Checkout_Rack_K{k}", C, (CHK_X0 + G_LEN / 2, y - 2.3, 0), 180)
    tpl("FX_Bin", bin_mesh())
    fx("FX_Bin", "FX_Bin_01", S["Z_EINGANG"], (38.9, 3.45, 0))

    # ---- Service: Pfandautomat in der Windfang-Ostwand, Feuerloescher, Notausgang, Spiegel
    C = S["Z_EINGANG"]
    tpl("FX_Bottle_Return", bottle_return_mesh(0.25))
    fx("FX_Bottle_Return", "FX_Bottle_Return_01", C, (WF_X1 - 0.05, BOTTLE_Y, 0), 180)
    tpl("FX_Rollcontainer", rollcontainer_mesh())
    for i, (x, y, deg) in enumerate(((33.2, 22.0, 4), (36.6, 22.3, -6), (37.6, 22.0, 10))):
        fx("FX_Rollcontainer", f"FX_Rollcontainer_{i + 1:02d}", S["LAGER"], (x, y, 0), deg)
    tpl("FX_Extinguisher", extinguisher_mesh())
    for i, (x, y, deg, z) in enumerate(((38.0, SY1, 0, "Z_KASSE"), (20.5, SY1, 0, "Z_HINTEN"),
                                        (SX0, 19.4, 90, "Z_KUEHL"), (21.0, BY - 0.3, 180, "LAGER"),
                                        (SX1, 24.0, -90, "LAGER"), (WF_X0 + 0.03, 0.62, 90, "Z_EINGANG"))):
        fx("FX_Extinguisher", f"FX_Extinguisher_{i + 1:02d}", S[z], (x, y, 0), deg)
    tpl("FX_Exit_Sign", exit_sign_mesh())
    fx("FX_Exit_Sign", "FX_Exit_Sign_01", C, (sum(DOORS_FRONT[1]) / 2, 0.35, 2.6))
    fx("FX_Exit_Sign", "FX_Exit_Sign_02", S["Z_HINTEN"], (sum(LAGER_DOOR) / 2, SY1 - 0.03, 2.45))
    tpl("FX_Mirror", mirror_mesh())
    k = 0
    for y in AISLE_Y[:3]:
        for x, deg in ((20.4, 90), (34.6, -90)):
            k += 1
            fx("FX_Mirror", f"FX_Mirror_{k:02d}", S["Z_GONDELN"], (x, y, 3.0), deg)

    C = S["Z_EINGANG"]
    tpl("FX_Cart", cart_mesh())
    tpl("FX_Basket", basket_fx_mesh())
    tpl("FX_Basket_Stand", basket_stand_mesh())
    for i, (x, y) in enumerate(((34.6, 3.45), (35.2, 3.45))):
        fx("FX_Basket_Stand", f"FX_Basket_Stand_{i + 1}", C, (x, y, 0), 90)
        for b in range(12):
            fx("FX_Basket", f"FX_Basket_{i + 1}_{b + 1:02d}", C, (x, y, 0.07 + 0.05 * b), 90)

    # ---- 7. Schilder: Gang-Tafeln quer ueber den Gaengen (Blick in x-Richtung)
    C = S["Z_GONDELN"]
    tpl("FX_Sign_Aisle", aisle_sign_mesh())
    def aisle_sign(nm, loc, front, back=None, rz=90, coll=C):
        fx("FX_Sign_Aisle", f"FX_Sign_Aisle_{nm}", coll, loc, rz)
        mb = MB()
        for body, y, R in ((front, -0.018, R_NEG_Y), (back or front, 0.018, R_POS_Y)):
            size = min(0.13, 1.05 / (len(body) * 0.62))
            mb.text(body, size, Tr(0, y, 0) @ R, M["Sign_Text"], 0.003)
        obj(f"FX_Sign_Aisle_Text_{nm}", mb.mesh(f"FX_Sign_Aisle_Text_{nm}"), coll, loc, (0, 0, math.radians(rz)))
    for i, (y, body) in enumerate(zip(AISLE_Y, AISLE_TEXTS)):
        aisle_sign(f"{i + 1:02d}", (20.0, y, 2.8), body)
    aisle_sign("Fleisch", (ISLAND[0] + 5.0, ISLAND[1] + 1.025, 2.8), "FLEISCH", "WURST & KÄSE", 0, S["Z_KUEHL"])
    aisle_sign("G0", (GONDOLAS["G0"][0] + 3.1, 18.05, 2.8), "BROT & DROGERIE", None, 0)

    # ---- 7.2 Licht-Hardware (Lichter selbst in setup_lights_world)
    C = S["LIGHTS"]
    tpl("FX_LED_Line", box_mesh("FX_LED_Line", (LED_SEG["x"], 0.06, 0.06), M["LED"]))
    tpl("FX_LED_Line_Y", box_mesh("FX_LED_Line_Y", (0.06, LED_SEG["y"], 0.06), M["LED"]))
    for li, (d, c, s0, n) in enumerate(LED_LINES):
        for j in range(n):
            p = s0 + LED_SEG[d] * (j + 0.5)
            loc = (p, c, 4.4) if d == "x" else (c, p, 4.4)
            fx("FX_LED_Line" if d == "x" else "FX_LED_Line_Y", f"FX_LED_Line_{li + 1:02d}_{j + 1:02d}", C, loc)
    tpl("FX_Spot_Round", spot_round_mesh())
    for i, (x, y) in enumerate(PRODUCE_SPOTS + checkout_spots()):
        fx("FX_Spot_Round", f"FX_Spot_Round_{i + 1:02d}", C, (x, y, 4.47))
    print("Einrichtung: Vorlagen", len(TPL))

def checkout_spots():
    """Je Kasse ein Spot ueber dem Kassierplatz (Stuhl lokal (0.85, -0.55) im gespiegelten Tisch, 90 Grad gedreht)."""
    xc = (CHK_X0 + CHK_X1) / 2
    return [(xc + 0.55, y + 0.85) for y in CHK_Y]

# =============================================================== FERTIGGERICHTE
# Nach Anleitung "blender-fertiggerichte": erfundene Nachmache-Marken, jedes Produkt
# einmal als Vorlage in PRODUCT_TEMPLATES (ausgeblendet), im Regal nur Linked Duplicates.
# Etiketten: 256x256-Bild pro Produkt (numpy-Pixel), Schrift als Mesh 0.5 mm vor der Packung.
# Je Produkt gibt es zusaetzlich eine "_LOD"-Vorlage ohne 3D-Schrift fuer verdeckte hintere
# Reihen - so bleibt die Abteilung unter 200.000 Dreiecken.
import numpy as np

RM_TPL = {}
RM_MATS = {}
RM_SKIPPED = []
RM_CNT = {}

def rm_mat(hx, rough=0.5, metal=0.0):
    key = (hx.upper(), rough, metal)
    if key not in RM_MATS:
        nm = f"MAT_RM_{hx.lstrip('#').upper()}" + ("_Metal" if metal else "")
        RM_MATS[key] = principled(nm, hx, rough, metal)
    return RM_MATS[key]

def _rgba(h):
    h = h.lstrip('#')
    return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)] + [1.0])

class Canvas:
    """Etikett-Pixel, gezeichnet in Metern (Breite W, Hoehe H), Ursprung unten links."""
    def __init__(self, W, H, base, nx=256, ny=256):
        self.W, self.H = W, H
        yy, xx = np.mgrid[0:ny, 0:nx]
        self.x = (xx + 0.5) / nx * W
        self.y = (yy + 0.5) / ny * H
        self.a = np.empty((ny, nx, 4)); self.a[:] = _rgba(base)
    def fill(self, mask, col): self.a[mask] = _rgba(col)
    def rect(self, x0, y0, x1, y1, col):
        self.fill((self.x >= x0) & (self.x < x1) & (self.y >= y0) & (self.y < y1), col)
    def ellipse(self, cx, cy, rx, ry, col):
        self.fill(((self.x - cx) / rx) ** 2 + ((self.y - cy) / ry) ** 2 <= 1, col)
    def circle(self, cx, cy, r, col): self.ellipse(cx, cy, r, r, col)
    def vgrad(self, c0, c1):
        t = (self.y / self.H)[..., None]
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
    def strands(self, cx, cy, rx, ry, n, col, w, ln, seed):
        r = random.Random(seed)
        for _ in range(n):
            a, d = r.uniform(0, 2 * math.pi), math.sqrt(r.random())
            x, y, b = cx + d * rx * math.cos(a), cy + d * ry * math.sin(a), r.uniform(0, math.pi)
            self.seg((x, y), (x + ln * math.cos(b), y + ln * math.sin(b)), w, col)
    def star(self, cx, cy, r, col):
        self.poly([(cx + (r if k % 2 == 0 else r * 0.42) * math.sin(k * math.pi / 5),
                    cy + (r if k % 2 == 0 else r * 0.42) * math.cos(k * math.pi / 5)) for k in range(10)], col)
    def nutri(self, x0, y0, w, h):
        for k, c in enumerate(("#038141", "#85BB2F", "#FECB02", "#EE8100", "#E63E11")):
            self.rect(x0 + k * w / 5, y0, x0 + (k + 1) * w / 5 - w * 0.02, y0 + h, c)
    def plate(self, cx, cy, r, food, sauce=None, extra=(), seed=0, rim="#FFFFFF", noodles=True):
        self.circle(cx, cy, r, rim)
        self.circle(cx, cy, r * 0.8, "#F1F1F1" if rim == "#FFFFFF" else rim)
        if noodles:
            self.strands(cx, cy, r * 0.62, r * 0.62, 80, food, r * 0.035, r * 0.45, seed)
        else:
            self.circle(cx, cy, r * 0.7, food)
        if sauce:
            self.blobs(cx, cy, r * 0.28, r * 0.28, 7, [sauce], r * 0.1, r * 0.2, seed + 1)
        for col, n, size in extra:
            self.blobs(cx, cy, r * 0.55, r * 0.55, n, [col], size * 0.7, size, seed + 2 + n)

def canvas_image(name, arr):
    img = bpy.data.images.new(name, arr.shape[1], arr.shape[0], alpha=False)
    img.pixels.foreach_set(np.clip(arr, 0, 1).astype(np.float32).ravel())
    try:
        img.pack()
    except Exception as e:
        print("Bild nicht gepackt:", name, e)
    return img

def bake_texts(cv, texts, offset=(0.0, 0.0)):
    """Schrift zusaetzlich ins Etikettbild malen (Dreiecke des Text-Meshes rastern)."""
    ny, nx = cv.a.shape[:2]
    for (body, cx, cy, mw, mh, hx) in texts:
        size = min(mh / 0.72, mw / (len(body) * 0.6))
        me = text_mesh("TMP_BK", body, size, rm_mat(hx), 0.0, res=2)
        xs = [v.co.x for v in me.vertices]
        if not xs:
            bpy.data.meshes.remove(me); continue
        w = max(xs) - min(xs)
        f = min(1.0, mw / w) if w > 0 else 1.0
        if 0.72 * size * f < 0.0098:
            bpy.data.meshes.remove(me); continue
        col = _rgba(hx)
        me.calc_loop_triangles()
        P = [(cx + offset[0] + v.co.x * f, cy + offset[1] + v.co.y * f) for v in me.vertices]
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

def label_mat(name, img):
    m = bpy.data.materials.new("MAT_RM_Label_" + name)
    m.use_nodes = True
    nt = m.node_tree; b = nt.nodes.get("Principled BSDF")
    b.inputs["Roughness"].default_value = 0.45
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = img
    nt.links.new(t.outputs["Color"], b.inputs["Base Color"])
    return m

def ptext(mb, body, cx, cy, max_w, max_h, hx, fn):
    """Text (flach, Mesh) in Etikett-Koordinaten; kleiner als 1 cm Versalhoehe -> weglassen."""
    size = min(max_h / 0.72, max_w / (len(body) * 0.6))
    me = text_mesh("TMP_PT", body, size, rm_mat(hx), 0.0, res=1)
    xs = [v.co.x for v in me.vertices]
    if not xs:
        bpy.data.meshes.remove(me); return
    w = max(xs) - min(xs)
    f = min(1.0, max_w / w) if w > 0 else 1.0
    if 0.72 * size * f < 0.0098:
        RM_SKIPPED.append(body); bpy.data.meshes.remove(me); return
    mb.add_mesh_fn(me, lambda co: fn(cx + co.x * f, cy + co.y * f), rm_mat(hx))
    bpy.data.meshes.remove(me)

def decimate_mesh(me, ratio):
    """Flache Schrift vereinfachen (Decimate/Collapse), damit die Abteilungen im Polygon-Budget bleiben."""
    if len(me.polygons) == 0:
        return me
    o = bpy.data.objects.new("TMP_Dec", me)
    bpy.context.scene.collection.objects.link(o)
    mod = o.modifiers.new("dec", 'DECIMATE'); mod.ratio = ratio
    out = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(o); bpy.data.meshes.remove(me)
    return out

def lod_shell(mb, w, d, h, side_mat, label_mat=None, z0=0.0, z1=None):
    """Verdeckte Reihen: nur Front (Etikettbild) und Deckel - 4 Dreiecke."""
    z1 = h if z1 is None else z1
    y = -d / 2
    if label_mat is not None:
        mb.poly_uv([(-w / 2, y, z0), (w / 2, y, z0), (w / 2, y, z1), (-w / 2, y, z1)],
                   [(0, 0), (1, 0), (1, 1), (0, 1)], [(0, 1, 2, 3)], label_mat)
    else:
        mb.poly([(-w / 2, y, 0), (w / 2, y, 0), (w / 2, y, h), (-w / 2, y, h)], [(0, 1, 2, 3)], side_mat)
    mb.poly([(-w / 2, y, h), (w / 2, y, h), (w / 2, -y, h), (-w / 2, -y, h)], [(0, 1, 2, 3)], side_mat)

def rm_template(name, build, mid=False):
    """Vorlage + '_LOD' (verdeckte Reihen) + '_MID' (sichtbar, ohne 3D-Schrift; sonst = LOD)."""
    for lod in (False, True) + (("mid",) if mid else ()):
        nm = name + {False: "", True: "_LOD", "mid": "_MID"}[lod]
        me = build(lod); me.name = nm
        o = bpy.data.objects.new(nm, me)
        COLL["PRODUCT_TEMPLATES"].objects.link(o)
        RM_TPL[nm] = me
    if not mid:
        RM_TPL[name + "_MID"] = RM_TPL[name + "_LOD"]

# ---------------------------------------------------------------- Bauformen
def make_box(name, W, D, H, side_hex, cv, texts, face="front", edge_texts=()):
    """Karton mit 2-mm-Fase. face='front': Etikett auf der Vorderseite, 'top': auf der Deckseite."""
    bake_texts(cv, texts)
    lm = label_mat(name, canvas_image("IMG_RM_" + name, cv.a))
    def build(lod):
        if lod and face == "front":
            mb = MB(); lod_shell(mb, W, D, H, rm_mat(side_hex), lm); return mb.mesh(name)
        mb = MB(0.002 if not lod else 0.0); e = 0.001
        mb.box((W, D, H), (0, 0, H / 2), rm_mat(side_hex))
        uv = [(0, 0), (1, 0), (1, 1), (0, 1)]
        if face == "front":
            y = -D / 2 - 0.0003
            mb.poly_uv([(-W / 2 + e, y, e), (W / 2 - e, y, e), (W / 2 - e, y, H - e), (-W / 2 + e, y, H - e)], uv, [(0, 1, 2, 3)], lm)
            fn = lambda u, v: Vector((u - W / 2, -D / 2 - 0.0005, v))
        else:
            z = H + 0.0003
            mb.poly_uv([(-W / 2 + e, -D / 2 + e, z), (W / 2 - e, -D / 2 + e, z), (W / 2 - e, D / 2 - e, z),
                        (-W / 2 + e, D / 2 - e, z)], uv, [(0, 1, 2, 3)], lm)
            fn = lambda u, v: Vector((u - W / 2, v - D / 2, H + 0.0005))
        if not lod:
            for t in texts:
                ptext(mb, *t, fn)
            efn = lambda u, v: Vector((u - W / 2, -D / 2 - 0.0005, v))
            for t in edge_texts:
                ptext(mb, *t, efn)
        return mb.mesh(name)
    rm_template("RM_" + name, build)

def make_pouch(name, W, D, H, back_hex, cv, texts, seal=0.02, handle=False):
    """Standbeutel mit Bodenfalte, oben Siegelnaht (Standard 2 cm), optional Griffloch."""
    Hb = H - seal
    bake_texts(cv, texts)
    lm = label_mat(name, canvas_image("IMG_RM_" + name, cv.a))
    hz = lambda z: (D / 2) * (1 - 0.85 * (z / Hb) ** 1.5)
    fxw = lambda x: max(0.0, 1 - (2 * x / W) ** 4) ** 0.5
    surf = lambda x, z, s: (x, s * hz(z) * fxw(x), z)
    nx, nz = 9, 5
    xs = [-W / 2 + W * i / (nx - 1) for i in range(nx)]
    zs = [Hb * j / (nz - 1) for j in range(nz)]
    def build(lod):
        mb = MB()
        if lod:              # nur Etikett-Front + Deckel
            lod_shell(mb, W, D * 0.8, H, rm_mat(back_hex), lm, 0.0, Hb)
            return mb.mesh(name)
        for s, mat in ((-1, lm), (1, rm_mat(back_hex))):
            verts, uvs = [], []
            for j, z in enumerate(zs):
                for i, x in enumerate(xs):
                    verts.append(surf(x, z, s)); uvs.append((i / (nx - 1), j / (nz - 1)))
            faces = [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i)
                     for j in range(nz - 1) for i in range(nx - 1)]
            mb.poly_uv(verts, uvs, faces, mat)
        bottom = [surf(x, 0, -1) for x in xs] + [surf(x, 0, 1) for x in reversed(xs)]
        mb.poly(bottom, [tuple(range(len(bottom)))], rm_mat(back_hex))
        mb.box((W, 0.004, seal), (0, 0, Hb + seal / 2), rm_mat(back_hex))
        if handle:
            mb.box((W * 0.35, 0.006, seal * 0.4), (0, 0, Hb + seal * 0.55), rm_mat("#1A1A1A"))
        if not lod:
            fn = lambda u, v: Vector(surf(u - W / 2, v, -1)) + Vector((0, -0.0005, 0))
            for t in texts:
                ptext(mb, *t, fn)
        return mb.mesh(name)
    rm_template("RM_" + name, build)

def can_dims(kind):
    return (0.099, 0.119) if kind == 800 else (0.073, 0.110)

def make_can(name, kind, cv, texts):
    """Dose (16 Segmente), Silberrand, Aufreissring Ø 3 cm, Etikett umlaufend (Hoehe - 1 cm)."""
    Dm, H = can_dims(kind); r = Dm / 2
    z0, z1 = 0.005, H - 0.005
    bake_texts(cv, texts)
    lm = label_mat(name, canvas_image("IMG_RM_" + name, cv.a))
    silver = rm_mat("#C8CCD0", 0.3, 1.0)
    def build(lod):
        mb = MB()
        if lod:              # verdeckt: schlichter 8-eckiger Zylinder in Etikettfarbe
            mb.cyl(r, H, (0, 0, H / 2), lm, seg=8)
            return mb.mesh(name)
        mb.cyl(r, H, (0, 0, H / 2), silver, seg=16)
        R = r + 0.0003; verts, uvs = [], []
        for i in range(17):
            a = 2 * math.pi * (i / 16 - 0.5)
            verts += [(R * math.sin(a), -R * math.cos(a), z0), (R * math.sin(a), -R * math.cos(a), z1)]
            uvs += [(i / 16, 0), (i / 16, 1)]
        mb.poly_uv(verts, uvs, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(16)], lm)
        if not lod:
            for z in (0.002, H - 0.002):
                mb.cyl(r + 0.001, 0.004, (0, 0, z), silver, seg=16)
            pts = [(0.015 * math.cos(2 * math.pi * k / 8), -0.01 + 0.015 * math.sin(2 * math.pi * k / 8), H + 0.002) for k in range(8)]
            for p, q in zip(pts, pts[1:] + pts[:1]):
                mb.rod(p, q, 0.0015, silver)
            Rt = r + 0.0006
            fn = lambda u, v: Vector((Rt * math.sin((u - cv.W / 2) / Rt), -Rt * math.cos((u - cv.W / 2) / Rt), z0 + v))
            for t in texts:
                ptext(mb, *t, fn)
        return mb.mesh(name)
    rm_template("RM_" + name, build)

CUP = dict(dt=0.11, db=0.08, h=0.09)

def make_cup(name, side_hex, side_cv, lid_cv, side_texts, lid_texts):
    """Instant-Becher (Kegelstumpf, 16 Segmente) mit Folien-Deckel; Bild = oben Seite, unten Deckel."""
    dt, db, h = CUP["dt"], CUP["db"], CUP["h"]; rt, rb = dt / 2, db / 2
    z0, z1 = 0.005, h - 0.005
    bake_texts(side_cv, side_texts); bake_texts(lid_cv, lid_texts, (dt, dt / 2))
    lm = label_mat(name, canvas_image("IMG_RM_" + name, np.concatenate([lid_cv.a, side_cv.a], axis=0)))
    rz = lambda z: rb + (rt - rb) * z / h
    def build(lod):
        mb = MB()
        mb.cyl(rb, h, (0, 0, h / 2), rm_mat(side_hex), seg=16, r2=rt)
        verts, uvs = [], []
        for i in range(17):
            a = 2 * math.pi * (i / 16 - 0.5)
            for z, v in ((z0, 0.5), (z1, 1.0)):
                R = rz(z) + 0.0003
                verts.append((R * math.sin(a), -R * math.cos(a), z)); uvs.append((i / 16, v))
        mb.poly_uv(verts, uvs, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(16)], lm)
        lv, luv = [], []
        for i in range(16):
            a = 2 * math.pi * i / 16
            x, y = (rt + 0.002) * math.cos(a), (rt + 0.002) * math.sin(a)
            lv.append((x, y, h + 0.0008)); luv.append(((dt + x) / (2 * dt), 0.5 * (dt / 2 + y) / dt))
        mb.poly_uv(lv, luv, [tuple(range(16))], lm)
        if not lod:
            Rt = lambda z: rz(z) + 0.0006
            fn = lambda u, v: Vector((Rt(z0 + v) * math.sin((u - side_cv.W / 2) / Rt(z0 + v)),
                                      -Rt(z0 + v) * math.cos((u - side_cv.W / 2) / Rt(z0 + v)), z0 + v))
            for t in side_texts:
                ptext(mb, *t, fn)
            lfn = lambda u, v: Vector((u, v, h + 0.0013))
            for t in lid_texts:
                ptext(mb, *t, lfn)
        return mb.mesh(name)
    rm_template("RM_" + name, build)

def cup_canvases(side_base, lid_base):
    dt, h = CUP["dt"], CUP["h"]
    cw = math.pi * (CUP["dt"] + CUP["db"]) / 2
    return Canvas(cw, h - 0.01, side_base, 256, 128), Canvas(2 * dt, dt, lid_base, 256, 128), cw

TRAY_W, TRAY_D, TRAY_H = 0.206, 0.307, 0.03

def tray_mesh():
    mb = MB(); c = rm_mat("#B0855A", 0.85)
    mb.box((TRAY_W, TRAY_D, 0.003), (0, 0, 0.0015), c)
    for y in (-TRAY_D / 2, TRAY_D / 2):
        mb.box((TRAY_W, 0.002, TRAY_H), (0, y, TRAY_H / 2), c)
    for x in (-TRAY_W / 2, TRAY_W / 2):
        mb.box((0.002, TRAY_D, TRAY_H), (x, 0, TRAY_H / 2), c)
    return mb.mesh("RM_Tray")

def display_mesh_rm():
    """Offener blauer Display-Karton 40 x 30 x 25, Front -Y abgesenkt."""
    mb = MB(); c = rm_mat("#1F3A93", 0.8)
    mb.box((0.4, 0.3, 0.004), (0, 0, 0.002), c)
    mb.box((0.4, 0.003, 0.25), (0, 0.1485, 0.125), c)
    for x in (-0.1985, 0.1985):
        mb.prism_x([(-0.15, 0), (0.15, 0), (0.15, 0.25), (-0.15, 0.10)], x - 0.0015, x + 0.0015, c)
    mb.box((0.4, 0.003, 0.10), (0, -0.1485, 0.05), c)
    return mb.mesh("RM_Display")

# ---------------------------------------------------------------- Produkte
def build_products():
    W, H = 0.10, 0.265                                           # COMBELLO Spaghetti
    c = Canvas(W, H, "#F2C200")
    c.rect(0, 0.215, W, H, "#D52B1E")
    c.rect(0.008, 0.222, 0.092, 0.258, "#F2C200"); c.rect(0.011, 0.225, 0.089, 0.255, "#D52B1E")
    c.plate(0.05, 0.105, 0.042, "#F3D27A", "#C1281C", (("#3C8D2F", 2, 0.006),), seed=1)
    c.circle(0.017, 0.02, 0.013, "#2E7D32")
    make_box("Combello_Spaghetti", W, 0.06, H, "#F2C200", c,
             [("COMBELLO", 0.05, 0.24, 0.074, 0.026, "#FFFFFF"), ("SPAGHETTI", 0.05, 0.185, 0.092, 0.03, "#D52B1E"),
              ("mit Tomatensauce", 0.05, 0.162, 0.09, 0.014, "#D52B1E"), ("2-3 Portionen", 0.017, 0.02, 0.024, 0.01, "#FFFFFF")])

    W, H = 0.13, 0.28                                            # MIRABELLI Spaghetti Klassiker
    c = Canvas(W, H, "#F6E27A")
    c.seg((0.083, 0.262), (0.09, 0.268), 0.0012, "#2E8B3A")
    c.rect(0.025, 0.196, 0.105, 0.222, "#C8102E")
    c.plate(0.065, 0.115, 0.05, "#F3D27A", "#C1281C", seed=2)
    c.rect(0, 0, W, 0.035, "#2E8B3A")
    make_box("Mirabelli_Spaghetti", W, 0.07, H, "#F6E27A", c,
             [("Mirabelli", 0.065, 0.245, 0.115, 0.035, "#2E8B3A"), ("Klassiker", 0.065, 0.209, 0.075, 0.022, "#FFFFFF"),
              ("5 Portionen", 0.065, 0.0175, 0.11, 0.025, "#FFFFFF")])

    for var, sauce, extra in (("Bolognese", "#B22A1A", (("#7A2E12", 6, 0.004),)),       # KANTIA Pasta al gusto
                              ("Carbonara", "#EDE0B5", (("#B0573A", 8, 0.003),)),
                              ("Pomodoro", "#C8241A", (("#FFFFFF", 5, 0.005), ("#3C8D2F", 2, 0.005)))):
        W, Hb = 0.16, 0.20
        c = Canvas(W, Hb, "#F4E9C8")
        c.rect(0.008, 0.145, 0.08, 0.192, "#C8102E"); c.rect(0.014, 0.15, 0.074, 0.155, "#2E7D32")
        c.strands(0.108, 0.055, 0.042, 0.03, 70, "#E9B85C", 0.0022, 0.012, 3)
        c.blobs(0.108, 0.058, 0.025, 0.018, 8, [sauce], 0.004, 0.008, 4)
        for col, n, s in extra:
            c.blobs(0.108, 0.058, 0.03, 0.02, n, [col], s * 0.7, s, 5)
        c.circle(0.132, 0.168, 0.02, "#C8102E")
        make_pouch(f"Kantia_Pasta_{var}", W, 0.06, 0.22, "#F4E9C8", c,
                   [("Kantia", 0.044, 0.172, 0.06, 0.02, "#FFFFFF"), ("Pasta", 0.05, 0.125, 0.09, 0.022, "#C8102E"),
                    (var, 0.05, 0.103, 0.09, 0.02, "#C8102E"), ("NEU", 0.132, 0.168, 0.03, 0.015, "#FFFFFF")])

    W, Hb = 0.15, 0.19                                           # VITASIO Gebratene Nudeln
    c = Canvas(W, Hb, "#141414")
    for k in range(7):
        x = 0.01 + 0.022 * k
        c.rect(x, 0, x + 0.005, Hb, "#2A2A2A")
        for y in (0.04, 0.09, 0.14):
            c.rect(x - 0.002, y + 0.007 * (k % 2), x + 0.007, y + 0.0025 + 0.007 * (k % 2), "#3A3A3A")
    y1 = 0.148 + 0.012 * np.sin(np.pi * c.x / W)
    c.fill((c.y > y1) & (c.y < y1 + 0.024), "#F5A300")
    c.rect(0.012, 0.07, 0.138, 0.09, "#D32F2F")
    c.ellipse(0.075, 0.032, 0.05, 0.022, "#2A2A2A")
    c.strands(0.075, 0.036, 0.04, 0.014, 50, "#E2B04A", 0.0018, 0.012, 6)
    c.blobs(0.075, 0.036, 0.036, 0.012, 10, ["#F08A1C", "#4CAF50"], 0.002, 0.004, 7)
    make_pouch("Vitasio_Gebratene_Nudeln", W, 0.05, 0.21, "#141414", c,
               [("VITASIO", 0.075, 0.172, 0.1, 0.018, "#D32F2F"), ("Gebratene", 0.075, 0.128, 0.13, 0.02, "#FFFFFF"),
                ("Nudeln", 0.075, 0.106, 0.13, 0.02, "#FFFFFF"), ("Sweet & Sour", 0.075, 0.08, 0.12, 0.016, "#FFFFFF")])

    c = Canvas(W, Hb, "#101010")                                 # MOGGI Mystic Asia
    c.strands(0.075, 0.095, 0.08, 0.1, 60, "#E8B24A", 0.0015, 0.02, 8)
    c.seg((0.01, 0.02), (0.06, 0.17), 0.002, "#8B5A2B"); c.seg((0.02, 0.015), (0.075, 0.16), 0.002, "#8B5A2B")
    c.ellipse(0.075, 0.105, 0.058, 0.03, "#FFD200"); c.ellipse(0.075, 0.105, 0.052, 0.025, "#D2001F")
    make_pouch("Moggi_Mystic_Asia", W, 0.05, 0.21, "#101010", c,
               [("MOGGI", 0.075, 0.105, 0.085, 0.03, "#FFD200"), ("MYSTIC ASIA", 0.075, 0.062, 0.12, 0.018, "#D4A017"),
                ("Gebratene", 0.105, 0.172, 0.08, 0.014, "#FFD200"), ("Nudeln", 0.105, 0.155, 0.08, 0.014, "#FFD200")])

    for var, label, food, sauce, extra in (                       # KANTIA Fix-Terrine, 4 Sorten
            ("Rahm", "Rahm-Nudeltopf", "#F3D27A", "#EFE3B8", ()),
            ("Brokkoli", "Brokkoli", "#F3D27A", "#EFE3B8", (("#3C8D2F", 9, 0.004),)),
            ("Spaghetti", "Spaghetti", "#F3D27A", "#C1281C", ()),
            ("Huehner", "Hühner-Nudel", "#F6E7A8", "#F3E3A0", (("#E8D3A8", 7, 0.004),))):
        side, lid, cw = cup_canvases("#F4C400", "#F4C400")
        side.rect(cw / 2 - 0.035, 0.045, cw / 2 + 0.035, 0.07, "#C8102E")
        side.circle(cw / 2 - 0.07, 0.025, 0.012, "#FFFFFF"); side.circle(cw / 2 - 0.07, 0.025, 0.009, sauce)
        lid.rect(0.075, 0.075, 0.145, 0.1, "#C8102E")
        lid.plate(0.11, 0.045, 0.028, food, sauce, extra, seed=9)
        make_cup(f"Kantia_Terrine_{var}", "#F4C400", side, lid,
                 [("Kantia", cw / 2, 0.0575, 0.06, 0.02, "#FFFFFF"), (label, cw / 2, 0.025, 0.125, 0.018, "#C8102E")],
                 [("Kantia", 0.0, 0.0325, 0.06, 0.018, "#FFFFFF")])

    side, lid, cw = cup_canvases("#5A6B7D", "#5A6B7D")           # McKENLEY Noodles
    side.rect(0, 0.058, cw, 0.08, "#E8711A")
    sx = cw / 2 - 0.075
    side.polyline([(sx - 0.009, 0.006), (sx + 0.009, 0.006)], 0.0009, "#FFFFFF")
    side.polyline([(sx - 0.007, 0.006), (sx - 0.004, 0.036), (sx, 0.04), (sx + 0.004, 0.036), (sx + 0.007, 0.006)], 0.0009, "#FFFFFF")
    side.polyline([(sx + 0.003, 0.036), (sx + 0.009, 0.05), (sx + 0.011, 0.054)], 0.0009, "#FFFFFF")
    for k in range(-2, 3):
        side.seg((sx, 0.044), (sx + 0.004 * k, 0.05), 0.0007, "#FFFFFF")
    side.circle(sx, 0.043, 0.003, "#FFFFFF")
    lid.circle(0.11, 0.055, 0.05, "#E8711A"); lid.circle(0.11, 0.055, 0.044, "#5A6B7D")
    make_cup("McKenley_Cheese_Herbs", "#5A6B7D", side, lid,
             [("McKENLEY AMERICAN WAY", cw / 2, 0.069, 0.2, 0.016, "#FFFFFF"),
              ("Cheese & Herbs", cw / 2 + 0.02, 0.03, 0.125, 0.018, "#FFD200")],
             [("McKENLEY", 0.0, 0.01, 0.075, 0.016, "#FFFFFF")])

    W, H = 0.19, 0.14                                            # VITASIO Thai Chicken Panong
    c = Canvas(W, H, "#151515")
    c.rect(0, 0.112, W, H, "#C8102E")
    c.polyline([(0.015 + 0.01 * k, 0.116 + 0.018 * math.sin(math.pi * k / 9)) for k in range(10)], 0.0012, "#FFD200")
    c.rect(0.02, 0.088, 0.15, 0.108, "#F08A00")
    c.ellipse(0.06, 0.045, 0.04, 0.025, "#FFFFFF"); c.blobs(0.06, 0.045, 0.035, 0.02, 30, ["#ECE8DA"], 0.001, 0.002, 10)
    c.ellipse(0.128, 0.045, 0.045, 0.027, "#C76A1E"); c.blobs(0.128, 0.045, 0.035, 0.02, 9, ["#E2B07A"], 0.004, 0.007, 11)
    for i, col in enumerate(("#C8102E", "#FFFFFF", "#1F3A93", "#FFFFFF", "#C8102E")):
        c.rect(0.006, 0.06 + i * 0.003, 0.028, 0.063 + i * 0.003, col)
    make_box("Vitasio_Thai_Panong", W, 0.05, H, "#151515", c,
             [("VITASIO", 0.06, 0.126, 0.09, 0.02, "#FFD200"), ("Thai", 0.15, 0.126, 0.05, 0.02, "#FFD200"),
              ("Chicken Panong", 0.085, 0.098, 0.125, 0.016, "#151515"), ("mit Jasminreis", 0.1, 0.075, 0.1, 0.012, "#FFFFFF")])

    for var, band, txt, tcol, food in (("Suess_Sauer", "#C8102E", "HUHN SÜSS-SAUER", "#FFFFFF", "#D9532A"),   # KANTIA Asia-Menue
                                       ("Curry", "#FFD200", "HUHN CURRY", "#C8102E", "#E0A21A")):
        c = Canvas(W, H, "#F6B200"); c.vgrad("#F6B200", "#F7D35A")
        for i in range(6):
            for j in range(3):
                cx, cy = 0.015 + 0.033 * i, 0.03 + 0.04 * j
                c.polyline([(cx + 0.008 * math.cos(t / 3), cy + 0.008 * math.sin(t / 3)) for t in range(0, 15)], 0.0005, "#E39A00")
        c.rect(0.125, 0.113, 0.186, 0.137, "#C8102E")
        c.rect(0, 0.085, W, 0.107, band)
        c.ellipse(0.055, 0.042, 0.04, 0.026, "#FFFFFF")
        c.ellipse(0.125, 0.042, 0.045, 0.027, food)
        c.blobs(0.125, 0.042, 0.035, 0.02, 7, ["#F0D2A0"], 0.004, 0.007, 12)
        c.blobs(0.125, 0.042, 0.035, 0.02, 6, ["#C8241A", "#3C8D2F"], 0.003, 0.005, 13)
        make_box(f"Kantia_Asia_{var}", W, 0.05, H, "#F6B200", c,
                 [("Kantia", 0.1555, 0.125, 0.055, 0.018, "#FFFFFF"), (txt, 0.095, 0.096, 0.175, 0.018, tcol)])

    W, H = 0.20, 0.15                                            # SOMMER WASSERMANN Koenigsberger Kloesse
    c = Canvas(W, H, "#F3E7B0")
    c.rect(0.008, 0.112, 0.105, 0.146, "#C8102E")
    c.ellipse(0.075, 0.033, 0.06, 0.028, "#FFFFFF"); c.ellipse(0.075, 0.033, 0.052, 0.022, "#EFE8D2")
    for k, (bx, by) in enumerate(((0.055, 0.04), (0.08, 0.042), (0.068, 0.025), (0.095, 0.027))):
        c.circle(bx, by, 0.0115, "#BDB6A6"); c.circle(bx, by, 0.0102, "#FBF8F0")
    c.blobs(0.075, 0.033, 0.045, 0.02, 10, ["#4E6B2A"], 0.0012, 0.0018, 14)
    c.ellipse(0.155, 0.03, 0.03, 0.018, "#FFFFFF"); c.blobs(0.155, 0.03, 0.026, 0.014, 25, ["#ECE8DA"], 0.001, 0.0018, 15)
    make_box("Sommer_Wassermann_Kloesse", W, 0.05, H, "#F3E7B0", c,
             [("Sommer", 0.0565, 0.137, 0.09, 0.012, "#FFFFFF"), ("Wassermann", 0.0565, 0.121, 0.09, 0.012, "#FFFFFF"),
              ("Meine Königsberger", 0.1, 0.097, 0.185, 0.018, "#1F5130"), ("Klöße", 0.1, 0.073, 0.12, 0.022, "#1F5130")])

    def can_canvas(kind, base):
        Dm, Hc = can_dims(kind)
        cw = math.pi * Dm
        return Canvas(cw, Hc - 0.01, base), cw

    c, cw = can_canvas(800, "#F2C200")                          # COMBELLO Ravioli
    c.rect(0, 0.085, cw, 0.109, "#D52B1E")
    c.ellipse(cw / 2, 0.032, 0.042, 0.025, "#FFFFFF"); c.ellipse(cw / 2, 0.034, 0.034, 0.018, "#C1281C")
    c.blobs(cw / 2, 0.034, 0.028, 0.013, 12, ["#E9A04A"], 0.003, 0.0045, 16)
    make_can("Combello_Ravioli", 800, c, [("COMBELLO", cw / 2, 0.097, 0.08, 0.018, "#FFFFFF"),
                                          ("Ravioli", cw / 2, 0.067, 0.08, 0.022, "#D52B1E")])

    c, cw = can_canvas(800, "#FFCC00")                          # MOGGI Ravioli
    c.ellipse(cw / 2, 0.093, 0.036, 0.013, "#D2001F")
    c.rect(cw * 0.25, 0.005, cw * 0.75, 0.05, "#C1281C")
    c.blobs(cw / 2, 0.028, cw * 0.24, 0.02, 45, ["#E9A04A", "#F0B060"], 0.0035, 0.005, 17)
    make_can("Moggi_Ravioli", 800, c, [("MOGGI", cw / 2, 0.093, 0.05, 0.018, "#FFD200"),
                                       ("Ravioli", cw / 2, 0.066, 0.08, 0.02, "#D2001F")])

    c, cw = can_canvas(800, "#EFE6C6")                          # KANTIA Erbseneintopf
    c.rect(0, 0, cw, 0.02, "#4C8C2B")
    c.rect(cw / 2 - 0.03, 0.085, cw / 2 + 0.03, 0.105, "#C8102E")
    c.circle(cw / 2, 0.042, 0.026, "#FFFFFF"); c.circle(cw / 2, 0.042, 0.021, "#7FA33A")
    c.blobs(cw / 2, 0.042, 0.014, 0.014, 5, ["#C77E6B"], 0.003, 0.004, 18)
    make_can("Kantia_Erbseneintopf", 800, c, [("Kantia", cw / 2, 0.095, 0.055, 0.017, "#FFFFFF"),
                                              ("Erbseneintopf", cw / 2, 0.07, 0.118, 0.02, "#4C8C2B")])

    c, cw = can_canvas(800, "#FAFAFA")                          # KANTIA Chili con Carne
    c.rect(0, 0.082, cw, 0.109, "#C8102E"); c.rect(0, 0, cw, 0.016, "#C8102E")
    c.circle(cw / 2, 0.04, 0.024, "#FFFFFF"); c.circle(cw / 2, 0.04, 0.02, "#8E2A14")
    c.blobs(cw / 2, 0.04, 0.015, 0.015, 9, ["#6B3A1E", "#F2C200"], 0.002, 0.0032, 19)
    make_can("Kantia_Chili", 800, c, [("Kantia", cw / 2, 0.096, 0.055, 0.017, "#FFFFFF"),
                                      ("Chili con Carne", cw / 2, 0.064, 0.136, 0.02, "#C8102E")])

    c, cw = can_canvas(800, "#C9D63A")                          # EROSKO Huehner-Nudel-Pott
    c.ellipse(cw / 2, 0.093, 0.038, 0.012, "#D52B1E")
    c.circle(cw / 2, 0.034, 0.027, "#FFFFFF"); c.circle(cw / 2, 0.034, 0.022, "#E8C870")
    c.strands(cw / 2, 0.034, 0.016, 0.016, 25, "#F6E7A8", 0.0012, 0.008, 20)
    c.blobs(cw / 2, 0.034, 0.016, 0.016, 10, ["#F08A1C", "#4CAF50"], 0.0018, 0.0028, 21)
    make_can("Erosko_Huehner_Nudel", 800, c, [("Erosko", cw / 2, 0.093, 0.05, 0.018, "#FFFFFF"),
                                              ("Hühner-Nudel-Pott", cw / 2, 0.066, 0.15, 0.02, "#1E4D2B")])

    c, cw = can_canvas(400, "#1E3B20")                          # VIERSTERN Kesselgulasch
    c.blobs(cw / 2, 0.05, cw / 2, 0.05, 60, ["#2C5A2E", "#3A6B30", "#264D28"], 0.003, 0.007, 22)
    c.blobs(cw / 2, 0.05, cw / 2, 0.05, 8, ["#6E2A1A"], 0.003, 0.005, 23)
    c.rect(cw / 2 - 0.042, 0.07, cw / 2 + 0.042, 0.098, "#C8102E")
    for k in range(4):
        c.star(cw / 2 - 0.021 + 0.014 * k, 0.0915, 0.0045, "#FFFFFF")
    c.ellipse(cw / 2, 0.014, 0.04, 0.012, "#7A2E12")
    c.blobs(cw / 2, 0.014, 0.034, 0.009, 10, ["#C8241A", "#3C8D2F", "#5A200C"], 0.002, 0.0035, 24)
    make_can("Vierstern_Kesselgulasch", 400, c, [("VIERSTERN", cw / 2, 0.0775, 0.078, 0.013, "#FFFFFF"),
                                                 ("Kessel-", cw / 2, 0.056, 0.075, 0.016, "#FFFFFF"),
                                                 ("gulasch", cw / 2, 0.039, 0.075, 0.016, "#FFFFFF"),
                                                 ("mit Kartoffeln und Paprika", cw / 2, 0.026, 0.09, 0.01, "#FFFFFF")])

    W, D = 0.25, 0.19                                            # CHIEF CHOICE Lasagne (liegend)
    c = Canvas(W, D, "#1B2F6B")
    c.rect(0.008, 0.15, 0.042, 0.184, "#0E1A3D")
    c.ellipse(0.025, 0.172, 0.009, 0.006, "#FFFFFF"); c.rect(0.019, 0.158, 0.031, 0.168, "#FFFFFF")
    for i in range(6):
        c.rect(0.14, 0.05 + 0.0117 * i, 0.23, 0.05 + 0.0117 * (i + 1), "#F2D98A" if i % 2 == 0 else "#B5301E")
    c.rect(0.14, 0.12, 0.23, 0.133, "#D9A441")
    for k in range(4):
        c.seg((0.205 + 0.004 * k, 0.03), (0.22 + 0.004 * k, 0.055), 0.0012, "#B8BCC0")
    c.seg((0.21, 0.03), (0.235, 0.0), 0.0025, "#B8BCC0")
    c.nutri(0.165, 0.008, 0.065, 0.012)
    make_box("Chief_Choice_Lasagne", W, D, 0.06, "#1B2F6B", c,
             [("LASAGNE", 0.075, 0.115, 0.12, 0.03, "#FFFFFF"), ("BOLOGNESE", 0.075, 0.08, 0.12, 0.025, "#FFFFFF")],
             face="top", edge_texts=[("LASAGNE BOLOGNESE", 0.125, 0.03, 0.23, 0.03, "#FFFFFF")])

    W, H = 0.22, 0.16                                            # CHIEF CHOICE Haehnchen-Geschnetzeltes
    c = Canvas(W, H, "#D8B26A")
    c.rect(0, 0.12, W, 0.155, "#151515")
    c.rect(0.008, 0.082, 0.04, 0.114, "#2A2A2A")
    c.ellipse(0.12, 0.05, 0.075, 0.042, "#2B2B2B")
    c.strands(0.12, 0.05, 0.05, 0.026, 60, "#F0D58C", 0.0016, 0.014, 25)
    c.blobs(0.12, 0.05, 0.03, 0.016, 6, ["#F3E9CF"], 0.005, 0.009, 26)
    c.blobs(0.12, 0.05, 0.045, 0.024, 7, ["#E8E0D0"], 0.004, 0.006, 27)
    c.nutri(0.15, 0.006, 0.065, 0.01)
    make_box("Chief_Choice_Geschnetzeltes", W, 0.045, H, "#D8B26A", c,
             [("Hähnchen-Geschnetzeltes", 0.11, 0.1375, 0.205, 0.022, "#FFFFFF")])

    for nm, me in (("RM_Tray", tray_mesh()), ("RM_Display", display_mesh_rm())):
        o = bpy.data.objects.new(nm, me); COLL["PRODUCT_TEMPLATES"].objects.link(o); RM_TPL[nm] = me

# ---------------------------------------------------------------- Regalbelegung
RM_G, RM_SIDE = "G2", 1             # Grundriss v4: Fertiggerichte (trocken) = Gondel G2 Seite N, Module 1-4
RM_COOL = (4, 5)                     # Fertiggerichte gekuehlt = Kuehlwand-Module 4 und 5 (von vorn)

def rm_put(tname, M4, rnd=None):
    RM_CNT[tname] = RM_CNT.get(tname, 0) + 1
    o = bpy.data.objects.new(f"{tname}_{RM_CNT[tname]:03d}", RM_TPL[tname])
    o.matrix_world = M4
    COLL["READY_MEALS"].objects.link(o)
    return o

def jit(rnd):
    return Rz(rnd.uniform(-3, 3))

def shelf_frame(k, pos):
    """Rahmen an der Bodenkante: lokal +X = in die Tiefe, Z = Bodenoberseite (geneigt)."""
    return gframe(RM_G, RM_SIDE)(k)[0](pos)

def shelf_depth(k):
    return 0.48 if k == 0 else 0.465

SPEC = dict(
    Combello_Spaghetti=(0.10, 0.06, 0.265), Mirabelli_Spaghetti=(0.13, 0.07, 0.28),
    Kantia_Pasta_Bolognese=(0.16, 0.06, 0.22), Kantia_Pasta_Carbonara=(0.16, 0.06, 0.22),
    Kantia_Pasta_Pomodoro=(0.16, 0.06, 0.22), Vitasio_Gebratene_Nudeln=(0.15, 0.05, 0.21),
    Moggi_Mystic_Asia=(0.15, 0.05, 0.21), McKenley_Cheese_Herbs=(0.11, 0.11, 0.0915),
    Kantia_Terrine_Rahm=(0.11, 0.11, 0.0915), Kantia_Terrine_Brokkoli=(0.11, 0.11, 0.0915),
    Kantia_Terrine_Spaghetti=(0.11, 0.11, 0.0915), Kantia_Terrine_Huehner=(0.11, 0.11, 0.0915),
    Vitasio_Thai_Panong=(0.19, 0.05, 0.14), Kantia_Asia_Suess_Sauer=(0.19, 0.05, 0.14),
    Kantia_Asia_Curry=(0.19, 0.05, 0.14), Sommer_Wassermann_Kloesse=(0.20, 0.05, 0.15),
    Combello_Ravioli=(0.099, 0.099, 0.119), Moggi_Ravioli=(0.099, 0.099, 0.119),
    Kantia_Erbseneintopf=(0.099, 0.099, 0.119), Kantia_Chili=(0.099, 0.099, 0.119),
    Erosko_Huehner_Nudel=(0.099, 0.099, 0.119), Vierstern_Kesselgulasch=(0.073, 0.073, 0.11),
)

def item(n, stack=1): return ("item", n, stack)
def tray(n, stack=1): return ("tray", n, stack)
def display(n): return ("display", n, 1)

SHELF_PLAN = {   # Boden-Index: [Spalte = Modul 1..4 der Gondel RM_G]
    4: [[item("Mirabelli_Spaghetti")], [item("Combello_Spaghetti")],
        [item("Kantia_Pasta_Bolognese"), item("Kantia_Pasta_Carbonara"), item("Kantia_Pasta_Pomodoro")],
        [item("Moggi_Mystic_Asia"), item("Vitasio_Gebratene_Nudeln")]],
    3: [[item("Kantia_Terrine_Rahm", 2), item("Kantia_Terrine_Brokkoli", 2),
         item("Kantia_Terrine_Spaghetti", 2), item("Kantia_Terrine_Huehner", 2)],
        [item("McKenley_Cheese_Herbs")], [item("Vitasio_Thai_Panong")],
        [item("Kantia_Asia_Suess_Sauer"), item("Kantia_Asia_Curry")]],
    2: [[item("Sommer_Wassermann_Kloesse")], [item("Vierstern_Kesselgulasch", 2)],
        [item("Erosko_Huehner_Nudel")], [item("Kantia_Chili")]],
    1: [[tray("Combello_Ravioli")], [item("Moggi_Ravioli")], [tray("Kantia_Erbseneintopf")], [tray("Kantia_Erbseneintopf")]],
    0: [[display("Combello_Spaghetti")], [tray("Combello_Ravioli", 2)], [tray("Erosko_Huehner_Nudel")],
        [item("Kantia_Erbseneintopf", 2)]],
}

def fill_column_items(F, name, stack, depth, rnd):
    w, d, h = SPEC[name]
    r, first = 0, True
    while 0.02 + (r + 1) * d + r * 0.01 <= depth:
        xr = 0.02 + d / 2 + r * (d + 0.01)
        if r == 0 and rnd.random() < 0.15:          # vorne fehlt eins, dahinter steht eins
            r += 1; continue
        t = "RM_" + name + ("" if first else "_LOD")
        for s in range(stack):
            rm_put(t, F @ Tr(xr, 0, s * (h + 0.001)) @ Rz(-90) @ jit(rnd))
        first = False; r += 1

def fill_column_tray(F, name, stack, depth, rnd):
    w, d, h = SPEC[name]
    xr = 0.02 + TRAY_D / 2
    for s in range(stack):
        z0 = s * (h + 0.004)
        rm_put("RM_Tray", F @ Tr(xr, 0, z0) @ Rz(-90) @ jit(rnd))
        for i, dx in enumerate((-0.101, 0.0, 0.101)):
            for dy in (-0.0505, 0.0505):
                if i == 0 and rnd.random() < 0.15:
                    continue
                t = "RM_" + name + ("" if i == 0 else "_LOD")
                rm_put(t, F @ Tr(xr + dx, dy, z0 + 0.003) @ Rz(-90) @ jit(rnd))
    x = 0.02 + TRAY_D + 0.01 + d / 2                  # lose Dosen hinter dem Tray
    while x + d / 2 <= depth:
        for dy in (-0.0505, 0.0505):
            for s in range(stack):
                rm_put("RM_" + name + "_LOD", F @ Tr(x, dy, s * (h + 0.004)) @ Rz(-90) @ jit(rnd))
        x += d + 0.01

def fill_column_display(F, name, rnd):
    w, d, h = SPEC[name]
    Fd = F @ Tr(0.02 + 0.15, 0, 0) @ Rz(-90) @ jit(rnd)
    rm_put("RM_Display", Fd)
    for j, yo in enumerate((-0.0975, -0.0325, 0.0325, 0.0975)):
        for xo in (-0.11, 0.0, 0.11):
            rm_put("RM_" + name + ("" if j == 0 else "_LOD"), Fd @ Tr(xo, yo, 0.004) @ jit(rnd))

def fill_dry_shelf(rnd):
    for k, cells in SHELF_PLAN.items():
        depth = shelf_depth(k)
        for ci, sorts in enumerate(cells):
            y0 = GONDOLAS[RM_G][0] + ci * G_LEN; y1 = y0 + G_LEN
            n = len(sorts); reg = (y1 - y0 - 0.04 - 0.03 * (n - 1)) / n
            for si, (kind, name, stack) in enumerate(sorts):
                ys = y0 + 0.02 + si * (reg + 0.03)
                uw = {"item": SPEC[name][0], "tray": TRAY_W, "display": 0.40}[kind]
                ncol = max(1, int((reg + 0.01) // (uw + 0.01)))
                used = ncol * uw + (ncol - 1) * 0.01
                for c in range(ncol):
                    yc = ys + (reg - used) / 2 + uw / 2 + c * (uw + 0.01)
                    F = shelf_frame(k, yc)
                    if kind == "item":
                        fill_column_items(F, name, stack, depth, rnd)
                    elif kind == "tray":
                        fill_column_tray(F, name, stack, depth, rnd)
                    else:
                        fill_column_display(F, name, rnd)

def cool_frame(n):
    """Kuehlwand-Modul n (1 = vorn): lokale Koordinaten des Moebels (Front -Y), aufgestellt mit Front +X."""
    return Tr(COOL_FRONT_X - 0.5, COOL_Y0 + 2.5 * (n - 0.5), 0) @ Rz(90)

def fill_cooler(rnd):
    """Kuehlmodul RM_COOL[0]: Lasagne liegend 2-fach; RM_COOL[1]: Geschnetzeltes stehend, 10 Grad gelehnt."""
    y_front = -0.295
    for n, name in zip(RM_COOL, ("Chief_Choice_Lasagne", "Chief_Choice_Geschnetzeltes")):
        Wc, mx = cool_frame(n), 0.0
        for z in C_Z[1:4]:
            if name.endswith("Lasagne"):
                w, d, h, stack, pitch = 0.25, 0.19, 0.06, 2, 0.20
            else:
                w, d, h, stack, pitch = 0.22, 0.045, 0.16, 1, 0.065
            ncol = int((2.34 + 0.01) // (w + 0.01))
            used = ncol * w + (ncol - 1) * 0.01
            for c in range(ncol):
                xc = mx - used / 2 + w / 2 + c * (w + 0.01)
                r, first = 0, True
                while 0.02 + r * pitch + d <= 0.73:
                    yr = y_front + 0.02 + d / 2 + r * pitch
                    if r == 0 and rnd.random() < 0.15:
                        r += 1; continue
                    t = "RM_" + name + ("" if first else "_LOD")
                    for s in range(stack):
                        if stack == 2:   # unten nur LOD: dessen Deckel-Etikett ist verdeckt
                            M4 = Wc @ Tr(xc, yr, z + s * (h + 0.001)) @ jit(rnd)
                            rm_put(t if s == stack - 1 else "RM_" + name + "_LOD", M4)
                            continue
                        else:
                            M4 = Wc @ Tr(xc, yr, z + 0.004) @ Rx(math.radians(-10)) @ jit(rnd)
                        rm_put(t, M4)
                    first = False; r += 1

def build_ready_meals():
    rnd = random.Random(2912)
    # Platzhalter-Ware an den betroffenen Stellen ersetzen
    clear_goods(RM_G, range(1, 5), RM_SIDE)
    keep_cool = cooler_goods_mesh(10, levels=(0, 4))
    for i in RM_COOL:
        o = bpy.data.objects.get(f"GOODS_Cooler_{i:02d}")
        if o:
            M4 = o.matrix_world.copy(); bpy.data.objects.remove(o)
            goodsm(f"GOODS_Cooler_{i:02d}", COLL["Z_KUEHL"], keep_cool, M4)
    build_products()
    fill_dry_shelf(rnd)
    fill_cooler(rnd)
    print("Fertiggerichte:", len([k for k in RM_TPL if not k.endswith("_LOD")]), "Vorlagen,",
          len(COLL["READY_MEALS"].objects), "Objekte | weggelassene Texte (< 1 cm):", sorted(set(RM_SKIPPED)))

# =============================================================== PRODUKT-BAUKASTEN
# Gemeinsame Bauformen und Regalbelegung fuer Haushalt, Drogerie, Suesses & Snacks, Getraenke.
# Etiketten werden normiert beschrieben (u, v in 0..1 der Etikettflaeche):
#   ops   = [("rect", u0, v0, u1, v1, farbe), ("circ", u, v, r, farbe), ...]   (r relativ zur kurzen Seite)
#   texts = [(text, u, v, max_breite, max_hoehe, farbe), ...]                  (Breite/Hoehe relativ)
PR_SPEC = {}
PR_INFO = {}

def pack_bottle(mb, name, M4, seg=6):
    """Sehr schlichte Flasche/Dose fuer Packs und Trays: 4 Ringe, Etikettband, Deckel."""
    inf = PR_INFO[name]; prof = inf["prof"]; sy = inf["sy"]
    rmax = max(r for r, z in prof); top = prof[-1][1]
    simple = [(rmax * 0.95, 0.0), (rmax, inf["z1"]), (prof[-1][0], top * 0.93), (prof[-1][0], top)]
    pts = [(r, z) for r, z in simple]
    n = seg; verts = []
    for r, z in pts:
        for i in range(n):
            a = 2 * math.pi * i / n
            verts.append(M4 @ Vector((r * math.sin(a), -r * sy * math.cos(a), z)))
    faces = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(pts) - 1) for i in range(n)]
    faces.append(tuple(range((len(pts) - 1) * n, len(pts) * n)))
    mb.poly([tuple(v) for v in verts], faces, inf["body"])
    R, z0, z1, arc = inf["R"], inf["z0"], inf["z1"], inf["arc"]
    k = max(2, int(round(seg * arc))); bv, buv = [], []
    for i in range(k + 1):
        t = i / k; a = (t - 0.5) * 2 * math.pi * arc
        for z, v in ((z0, 0.0), (z1, 1.0)):
            bv.append(tuple(M4 @ Vector((R * math.sin(a), -R * sy * math.cos(a), z)))); buv.append((t, v))
    mb.poly_uv(bv, buv, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(k)], inf["lm"])
    if inf["cap"]:
        c = inf["cap"]
        mb.cyl_m(c[0], c[1], M4 @ Tr(0, 0, top + c[1] / 2), pmat(c[2], 0.45), seg=6)

def film_mat(hx, alpha):
    """Duenne Schrumpffolie: klar (Alpha statt Brechung, die in Eevee milchig wird)."""
    key = ("F", hx.upper(), alpha)
    if key not in RM_MATS:
        m = principled(f"MAT_Film_{hx.lstrip('#').upper()}_A{int(alpha * 100)}", hx, 0.08)
        m.node_tree.nodes.get("Principled BSDF").inputs["Alpha"].default_value = alpha
        for attr, val in (("surface_render_method", 'BLENDED'), ("blend_method", 'BLEND'), ("use_transparency_overlap", False)):
            try:
                setattr(m, attr, val)
            except Exception:
                pass
        RM_MATS[key] = m
    return RM_MATS[key]

def paint(c, ops):
    W, H = c.W, c.H; S = min(W, H)
    for op in ops:
        k = op[0]
        if k == "rect":
            c.rect(op[1] * W, op[2] * H, op[3] * W, op[4] * H, op[5])
        elif k == "ell":
            c.ellipse(op[1] * W, op[2] * H, op[3] * W, op[4] * H, op[5])
        elif k == "circ":
            c.circle(op[1] * W, op[2] * H, op[3] * S, op[4])
        elif k == "grad":
            c.vgrad(op[1], op[2])
        elif k == "hgrad":
            t = (c.x / W)[..., None]
            c.a[:] = _rgba(op[1]) * (1 - t) + _rgba(op[2]) * t
        elif k == "blobs":
            c.blobs(op[1] * W, op[2] * H, op[3] * W, op[4] * H, op[5], op[6], op[7] * S, op[8] * S, op[9] if len(op) > 9 else 1)
        elif k == "strands":
            c.strands(op[1] * W, op[2] * H, op[3] * W, op[4] * H, op[5], op[6], op[7] * S, op[8] * S, 3)
        elif k == "seg":
            c.seg((op[1][0] * W, op[1][1] * H), (op[2][0] * W, op[2][1] * H), op[3] * S, op[4])
        elif k == "line":
            c.polyline([(u * W, v * H) for u, v in op[1]], op[2] * S, op[3])
        elif k == "poly":
            c.poly([(u * W, v * H) for u, v in op[1]], op[2])
        elif k == "star":
            c.star(op[1] * W, op[2] * H, op[3] * S, op[4])
        elif k == "wave":      # Wellenband: v0, Amplitude, Perioden, Dicke, Farbe
            yc = (op[1] + op[2] * np.sin(2 * np.pi * op[3] * c.x / W)) * H
            c.fill(np.abs(c.y - yc) < op[4] * H / 2, op[5])
        elif k == "rays":      # Strahlen: u, v, Anzahl, Breite(rad), Farbe
            ang = np.arctan2(c.y - op[2] * H, c.x - op[1] * W)
            c.fill((np.mod(ang * op[3] / (2 * np.pi), 1.0) < op[4]), op[5])
        elif k == "diamonds":  # Rautenmuster: Groesse, Farbe
            s = op[1] * S
            c.fill((np.mod(np.floor(c.x / s + c.y / s) + np.floor(c.x / s - c.y / s), 2) == 0), op[2])
        elif k == "stripesv":  # senkrechte Streifen: Abstand, Breite, Farbe
            c.fill(np.mod(c.x, op[1] * W) < op[2] * W, op[3])
        elif k == "nutri":
            c.nutri(op[1] * W, op[2] * H, op[3] * W, op[4] * H)

def mk_canvas(W, H, lab, nx=256, ny=256):
    c = Canvas(W, H, lab.get("base", "#FFFFFF"), nx, ny)
    paint(c, lab.get("ops", []))
    return c

def mk_texts(W, H, lab):
    return [(b, u * W, v * H, wf * W, hf * H, col) for (b, u, v, wf, hf, col) in lab.get("texts", [])]

def tex_mat(name, cv, texts=()):
    bake_texts(cv, texts)
    return label_mat(name, canvas_image("IMG_RM_" + name, cv.a))

def pmat(hx, rough=0.35, trans=0.0):
    """Kunststoff/Folie; trans > 0 = durchscheinend (Transmission)."""
    key = ("P", hx.upper(), rough, trans)
    if key not in RM_MATS:
        nm = f"MAT_Plastic_{hx.lstrip('#').upper()}" + (f"_T{int(trans * 100)}" if trans else "")
        RM_MATS[key] = principled(nm, hx, rough, 0.0, transmission=trans)
    return RM_MATS[key]

# ---------------------------------------------------------------- Bauformen
def pr_box(name, w, d, h, side, lab, face="front", edge=None):
    lw, lh = (w, d) if face == "top" else (w, h)
    cv = mk_canvas(lw, lh, lab)
    edge_t = mk_texts(w, h, edge) if edge else ()
    make_box(name, w, d, h, side, cv, mk_texts(lw, lh, lab), face, edge_t)
    PR_SPEC[name] = (w, d, h)

def revolve(mb, prof, m, seg=16, sy=1.0, caps=(True, True)):
    """Rotationskoerper aus Profil [(r, z)], Front bei -Y, Querschnitt in Y um sy gestaucht."""
    n = seg; verts = []
    for r, z in prof:
        for i in range(n):
            a = 2 * math.pi * i / n
            verts.append((r * math.sin(a), -r * sy * math.cos(a), z))
    faces = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i)
             for j in range(len(prof) - 1) for i in range(n)]
    if caps[0]:
        faces.append(tuple(range(n))[::-1])
    if caps[1]:
        faces.append(tuple(range((len(prof) - 1) * n, len(prof) * n)))
    mb.poly(verts, faces, m)

def prof_r(prof, z):
    for (r0, z0), (r1, z1) in zip(prof, prof[1:]):
        if z0 <= z <= z1 and z1 > z0:
            return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
    return prof[-1][0]

def label_band(mb, R, sy, z0, z1, mat, arc=1.0, seg=16):
    n = max(2, int(round(seg * arc))); verts, uvs = [], []
    for i in range(n + 1):
        t = i / n; a = (t - 0.5) * 2 * math.pi * arc
        for z, v in ((z0, 0.0), (z1, 1.0)):
            verts.append((R * math.sin(a), -R * sy * math.cos(a), z)); uvs.append((t, v))
    mb.poly_uv(verts, uvs, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], mat)

def band_len(R, sy, arc):
    return math.pi * R * (1 + sy) * arc

def wrap_fn(R, sy, arc, z0, L):
    def f(u, v):
        a = (u / L - 0.5) * 2 * math.pi * arc
        return Vector((R * math.sin(a), -R * sy * math.cos(a), z0 + v))
    return f

BOT_STD = [(0.9, 0.0), (1.0, 0.03), (1.0, 0.74), (0.88, 0.84), (0.42, 0.93), (0.38, 1.0)]
BOT_SHAMPOO = [(0.92, 0.0), (1.0, 0.04), (1.0, 0.88), (0.8, 0.97), (0.55, 1.0)]
BOT_ROUND = [(0.95, 0.0), (1.0, 0.02), (1.0, 0.98), (0.95, 1.0)]

def pr_bottle(name, w, d, h, prof_n, body, lab, label_z=(0.2, 0.7), arc=1.0, cap=None, cap_bottom=None,
              liquid=None, extra=None, extra_h=0.0, seg=16):
    """Flasche/Dose als Rotationskoerper. prof_n normiert auf (w/2, Koerperhoehe h).
    cap = (Radius, Hoehe, Farbe) oben; cap_bottom = (Hoehe, Farbe): Flasche steht auf dem Deckel.
    liquid = Material fuer den Innenkoerper (2 mm kleiner, bis 90 %). extra(mb, lod, z_base)."""
    r0, sy = w / 2, d / w
    zb = cap_bottom[0] if cap_bottom else 0.0
    prof = [(rn * r0, zb + zn * h) for rn, zn in prof_n]
    z0, z1 = zb + label_z[0] * h, zb + label_z[1] * h
    R = max(prof_r(prof, z0), prof_r(prof, z1), prof_r(prof, (z0 + z1) / 2)) + 0.0004
    L = band_len(R, sy, arc)
    cv = mk_canvas(L, z1 - z0, lab); texts = mk_texts(L, z1 - z0, lab)
    lm = tex_mat(name, cv, texts)
    def build(lod):
        mb = MB()
        if lod is True:      # verdeckte hintere Reihen: Prisma ohne Deckel/Anbauten
            rmax = max(r for r, z in prof)
            revolve(mb, [(rmax, 0.0), (rmax, prof[-1][1] + (cap[1] if cap else 0))], body, 3, sy, caps=(False, True))
            return mb.mesh(name)
        mid = (lod == "mid")  # sichtbar, aber ohne 3D-Schrift/Fluessigkeit
        revolve(mb, prof, body, seg if not mid else 8, sy)
        label_band(mb, R, sy, z0, z1, lm, arc, seg if not mid else 8)
        top = prof[-1][1]
        if cap:
            mb.cyl(cap[0], cap[1], (0, 0, top + cap[1] / 2), pmat(cap[2], 0.45), seg=12 if not mid else 6)
        if cap_bottom:
            ch, chx = cap_bottom
            revolve(mb, [(r0 * 0.9, 0.0), (r0 * 0.95, ch)], pmat(chx, 0.45), 12 if not mid else 6, sy)
        if liquid and not mid:
            zt = zb + 0.9 * h
            inner = [(max(0.002, r - 0.002), z) for r, z in prof if z < zt] + [(max(0.002, prof_r(prof, zt) - 0.002), zt)]
            inner[0] = (inner[0][0], inner[0][1] + 0.002)
            revolve(mb, inner, liquid, 6, sy)
        if extra:
            extra(mb, mid, top)
        if not mid:
            fn = wrap_fn(R, sy, arc, z0, L)
            for t in texts:
                ptext(mb, *t, fn)
        return mb.mesh(name)
    rm_template("RM_" + name, build, mid=True)
    PR_INFO[name] = dict(lm=lm, R=R, sy=sy, z0=z0, z1=z1, arc=arc, prof=prof, cap=cap, body=body)
    PR_SPEC[name] = (w, d, zb + h + (cap[1] if cap else 0) + extra_h)

def pr_cyl(name, dia, h, body, lab, label_z=(0.05, 0.95), arc=1.0, top=None):
    """Zylinder-Produkt (Rolle, Dose ohne Rand); top = Farbe der Deckflaeche."""
    pr_bottle(name, dia, dia, h, BOT_ROUND, body, lab, label_z, arc,
              extra=(lambda mb, lod, t: None if lod else mb.cyl(dia / 2 * 0.96, 0.004, (0, 0, t + 0.002), pmat(top, 0.4), seg=16)) if top else None,
              extra_h=0.004 if top else 0.0)

def boolean_diff(me, cutter_me):
    a = bpy.data.objects.new("TMP_BoolA", me); b = bpy.data.objects.new("TMP_BoolB", cutter_me)
    sc = bpy.context.scene.collection; sc.objects.link(a); sc.objects.link(b)
    mod = a.modifiers.new("cut", 'BOOLEAN'); mod.operation = 'DIFFERENCE'; mod.object = b
    try:
        mod.solver = 'EXACT'
    except Exception:
        pass
    dg = bpy.context.evaluated_depsgraph_get()
    out = bpy.data.meshes.new_from_object(a.evaluated_get(dg))
    bpy.data.objects.remove(a); bpy.data.objects.remove(b)
    bpy.data.meshes.remove(me); bpy.data.meshes.remove(cutter_me)
    return out

def pr_canister(name, w, d, h, body_hex, cap_hex, lab, label_z=(0.15, 0.75)):
    """Kanister: Box mit 1 cm Fase, Griffloch oben hinten (Boolean), Deckel vorn oben, Etikett vorn."""
    z0, z1 = label_z[0] * h, label_z[1] * h
    lw = w * 0.8
    cv = mk_canvas(lw, z1 - z0, lab); texts = mk_texts(lw, z1 - z0, lab)
    lm = tex_mat(name, cv, texts)
    def build(lod):
        mb = MB(0.01); mb.box((w, d, h), (0, 0, h / 2), pmat(body_hex, 0.35))
        body = mb.mesh(name + "_tmp")
        cb = MB(); cb.box((w * 0.55, d * 0.38, h * 0.16), (w * 0.12, d / 2 - d * 0.19 - 0.014, h - h * 0.13), pmat(body_hex))
        me = boolean_diff(body, cb.mesh("TMP_Cutter"))
        mb = MB(); mb.bm.from_mesh(me); mb.mats = list(me.materials); bpy.data.meshes.remove(me)
        mb.cyl(0.035, 0.03, (-w * 0.28, -d * 0.15, h + 0.015), pmat(cap_hex, 0.45), seg=12)
        y = -d / 2 - 0.0003
        mb.poly_uv([(-lw / 2, y, z0), (lw / 2, y, z0), (lw / 2, y, z1), (-lw / 2, y, z1)],
                   [(0, 0), (1, 0), (1, 1), (0, 1)], [(0, 1, 2, 3)], lm)
        if not lod:
            fn = lambda u, v: Vector((u - lw / 2, -d / 2 - 0.0005, z0 + v))
            for t in texts:
                ptext(mb, *t, fn)
        return mb.mesh(name)
    rm_template("RM_" + name, build)
    PR_SPEC[name] = (w, d, h + 0.03)

def pr_rollpack(name, nx, ny, nz, dia, rh, lab, band=(0.3, 0.7)):
    """Rollen-Pack: Zylinder unter Schrumpffolie, bedrucktes Band vorn."""
    W, D, H = nx * dia + 0.006, ny * dia + 0.006, nz * rh + 0.006
    z0, z1 = band[0] * H, band[1] * H
    cv = mk_canvas(W, z1 - z0, lab); texts = mk_texts(W, z1 - z0, lab)
    lm = tex_mat(name, cv, texts)
    def build(lod):
        mb = MB()
        for i in range(nx):
            for j in range(ny):
                for k in range(nz):
                    x, y = -W / 2 + 0.003 + dia * (i + 0.5), -D / 2 + 0.003 + dia * (j + 0.5)
                    mb.cyl(dia / 2 - 0.001, rh - 0.002, (x, y, 0.003 + rh * (k + 0.5)), M["Paper_Roll"], seg=12 if not lod else 6)
        mb.box((W, D, H), (0, 0, H / 2), M["Shrink"])
        y = -D / 2 - 0.0004
        mb.poly_uv([(-W / 2, y, z0), (W / 2, y, z0), (W / 2, y, z1), (-W / 2, y, z1)],
                   [(0, 0), (1, 0), (1, 1), (0, 1)], [(0, 1, 2, 3)], lm)
        if not lod:
            fn = lambda u, v: Vector((u - W / 2, -D / 2 - 0.0007, z0 + v))
            for t in texts:
                ptext(mb, *t, fn)
        return mb.mesh(name)
    rm_template("RM_" + name, build)
    PR_SPEC[name] = (W, D, H)

def pr_pouch(name, w, d, h, back_hex, lab, seal=0.02, handle=False):
    cv = mk_canvas(w, h - seal, lab)
    make_pouch(name, w, d, h, back_hex, cv, mk_texts(w, h - seal, lab), seal=seal, handle=handle)
    PR_SPEC[name] = (w, d, h)

def pr_can(name, kind, lab):
    Dm, Hc = can_dims(kind)
    cw = math.pi * Dm
    make_can(name, kind, mk_canvas(cw, Hc - 0.01, lab), mk_texts(cw, Hc - 0.01, lab))
    PR_SPEC[name] = (Dm, Dm, Hc)

def pr_tray(name, w, d, h, col, rim=None, back_h=None, sign=None):
    """Offene Papp-Schale (Front -Y). back_h: hochgezogene Rueckwand. sign = (Text, Textfarbe, Schildfarbe)."""
    def build(lod):
        mb = MB(); c = rm_mat(col, 0.8); bh = back_h or h
        mb.box((w, d, 0.003), (0, 0, 0.0015), c)
        mb.box((w, 0.003, h), (0, -d / 2, h / 2), c)
        mb.box((w, 0.003, bh), (0, d / 2, bh / 2), c)
        for x in (-w / 2, w / 2):
            mb.prism_x([(-d / 2, 0), (d / 2, 0), (d / 2, bh), (-d / 2, h)], x - 0.0015, x + 0.0015, c)
            if rim and not lod:
                mb.box((0.004, d, 0.012), (x, 0, h - 0.006 + (bh - h) * 0.5), rm_mat(rim, 0.6), rot=(math.atan2(bh - h, d), 0, 0))
        if rim and not lod:
            mb.box((w, 0.004, 0.012), (0, -d / 2 - 0.001, h - 0.006), rm_mat(rim, 0.6))
        if sign and not lod:
            txt, tcol, scol = sign
            mb.box((w * 0.8, 0.003, h * 0.8), (0, -d / 2 - 0.002, h * 0.5), rm_mat(scol, 0.6))
            if txt:
                mb.text(txt, min(0.03, h * 0.6 / 0.72), Tr(0, -d / 2 - 0.0045, h * 0.5) @ R_NEG_Y, rm_mat(tcol, 0.5), 0.0, res=2)
        return mb.mesh(name)
    rm_template("RM_" + name, build)
    PR_SPEC[name] = (w, d, h)

def pr_peg_mesh():
    def build(lod):
        mb = MB(); mb.rod((0, 0, 0), (0.45, 0, 0), 0.003, M["Steel"], seg=6); return mb.mesh("RM_Peg")
    rm_template("RM_Peg", build)

# ---------------------------------------------------------------- Regal-Rahmen
def gframe(g, side, var="std"):
    """Gondel-Seite (Gondeln laufen in x): side -1 = S (Front nach -Y), +1 = N (Front nach +Y).
    Rahmen: lokal +X = Tiefe (vom Kunden weg), Z = Boden; pos = x-Position entlang der Gondel."""
    yc = GONDOLAS[g][1]
    zl = G_ZV.get(var, G_Z)
    def at(k):
        def F(pos):
            if k == 0:
                base, tilt = Tr(pos, yc + side * 0.5, 0.12), Matrix.Identity(4)
            else:
                base, tilt = Tr(pos, yc + side * 0.485, zl[k] - 0.235 * math.sin(G_TILT)), Ry(-G_TILT)
            return base @ (Rz(90) if side < 0 else Rz(-90)) @ tilt
        return F, (0.48 if k == 0 else 0.465)
    return at

def wframe(yc, face, levels=W_Z):
    """Wandregal mit Mittellinie yc, Front nach face*Y (+1 = +Y, -1 = -Y); pos = x."""
    def at(k):
        def F(pos):
            if k == 0:
                return Tr(pos, yc + face * 0.275, 0.12) @ Rz(-90 * face)
            return Tr(pos, yc + face * 0.255, levels[k]) @ Rz(-90 * face)
        return F, 0.45
    return at

def rackframe(yc):
    """Kassenregal (Front +Y, Mittellinie yc): pos = x."""
    def at(k):
        def F(pos):
            return Tr(pos, yc + 0.2 + (0.01 if k == 0 else 0.0), CR_Z[k]) @ Rz(-90)
        return F, 0.35
    return at

def remap_plan(plan, old_n, new_n, offset=0, levels=None):
    """Warenplan fuer old_n Module auf new_n Module (ab Modul offset + 1) umrechnen.
    Modulgrenzen werden gerundet; Eintraege, die dabei auf 0 Module schrumpfen, entfallen.
    levels: Zuordnung alter Boden -> neuer Boden (fehlender Schluessel = Eintrag entfaellt)."""
    rd = lambda v: int(math.floor(v + 0.5))
    out = []
    for (k, m0, m1, sorts) in plan:
        if levels is not None:
            if k not in levels:
                continue
            k = levels[k]
        a, b = rd((m0 - 1) * new_n / old_n), rd(m1 * new_n / old_n)
        if b > a:
            out.append((k, offset + a + 1, offset + b, sorts))
    return out

def S(t, mode="stand", stack=1, **kw):
    d = dict(t=t, mode=mode, stack=stack); d.update(kw); return d

def unit_w(sp):
    if sp["mode"] == "tray":
        return PR_SPEC[sp["tray"]][0]
    if sp["mode"] == "roll":
        return PR_SPEC[sp["t"]][2]
    return PR_SPEC[sp["t"]][0]

def put(coll, tname, M4):
    RM_CNT[tname] = RM_CNT.get(tname, 0) + 1
    o = bpy.data.objects.new(f"{tname}_{RM_CNT[tname]:03d}", RM_TPL[tname])
    o.matrix_world = M4
    coll.objects.link(o)
    return o

def item_local(sp):
    """Lage des Produkts im Rahmen; liefert (Matrix, Tiefe, Hoehe)."""
    w, d, h = PR_SPEC[sp["t"]]
    if sp["mode"] == "lie":
        return Rz(-90) @ Tr(0, -h / 2, d / 2) @ Rx(math.radians(-90)), h, d
    if sp["mode"] == "roll":   # liegende Rolle, Achse entlang des Regals
        R = Matrix(((0, 1, 0, 0), (0, 0, 1, 0), (1, 0, 0, 0), (0, 0, 0, 1)))
        return Tr(0, -h / 2, d / 2) @ R, d, d
    return Rz(-90), d, h

def place_unit(coll, F, depth, sp, rnd, fill, jit, full_ok=True, turn=0.0):
    t, mode, stack = sp["t"], sp["mode"], sp["stack"]
    J = lambda: Rz(rnd.uniform(-jit, jit))
    if mode in ("stand", "lie", "lean", "roll"):
        L, dd, hh = item_local(sp)
        lean = math.radians(sp.get("lean", 0.0))
        pitch = dd + 0.01 + (hh * math.sin(lean) * 0.6 if lean else 0.0)
        r, first = 0, True
        while (r == 0 or 0.02 + r * pitch + dd <= depth + 0.005) and r < sp.get("rows", 99):   # mind. 1 Reihe
            xr = 0.02 + dd / 2 + r * pitch
            if r == 0 and rnd.random() > fill:
                r += 1; continue
            for s in range(stack):
                if first:
                    tn = "RM_" + t + ("" if (s == stack - 1 and full_ok) else "_MID")
                else:
                    tn = "RM_" + t + "_LOD"
                back = Rz(180) if (first and turn and rnd.random() < turn) else Matrix.Identity(4)
                M4 = F @ Tr(xr, 0, s * (hh + 0.001) + (0.004 if lean else 0)) @ (Ry(lean) if lean else Matrix.Identity(4)) @ J() @ L @ back
                put(coll, tn, M4)
            first = False; r += 1
    elif mode == "tray":
        tw, td, th = PR_SPEC[sp["tray"]]
        w, d, h = PR_SPEC[t]
        nx = max(1, int((tw - 0.008 + 0.005) // (w + 0.005)))
        ny = min(sp.get("ny_max", 99), max(1, int((td - 0.008 + 0.005) // (d + 0.005))))
        reps = sp.get("reps", 99)
        r = 0
        while 0.02 + (r + 1) * td + r * 0.01 <= depth + 0.01 and r < reps:
            xr = 0.02 + td / 2 + r * (td + 0.01)
            for s in range(stack):
                z0 = s * (h + 0.006)
                Ft = F @ Tr(xr, 0, z0) @ J()
                put(coll, "RM_" + sp["tray"] + ("" if r == 0 else "_LOD"), Ft @ Rz(-90))
                for j in range(ny):
                    for i in range(nx):
                        if r == 0 and j == 0 and rnd.random() > fill:
                            continue
                        dx = -td / 2 + 0.004 + (d + 0.005) * (j + 0.5) if "ny_max" in sp else -td / 2 + 0.004 + (td - 0.008) * (j + 0.5) / ny
                        dy = -(tw - 0.008) / 2 + (tw - 0.008) * (i + 0.5) / nx
                        tn = "RM_" + t + (("" if (full_ok and s == stack - 1) else "_MID") if (r == 0 and j == 0) else "_LOD")
                        put(coll, tn, Ft @ Tr(dx, dy, 0.003) @ Rz(rnd.uniform(-jit, jit)) @ Rz(-90))
            r += 1
    elif mode == "hook":
        w, d, h = PR_SPEC[t]
        zt = sp.get("z", 0.30)
        put(coll, "RM_Peg", F @ Tr(min(0.48, depth + 0.015), 0, zt + 0.01) @ Rz(180))
        for r in range(sp.get("n", 4)):
            if r == 0 and rnd.random() > fill:
                continue
            put(coll, "RM_" + t + ("" if r == 0 else "_LOD"), F @ Tr(0.03 + d / 2 + r * (d + 0.006), 0, zt - h + 0.02) @ Rz(-90))

FIT_LOG = []

def fit_stack(sp, room, where):
    """Stapelhoehe an die lichte Hoehe 'room' anpassen (Grundriss v4: Ware zieht in niedrigere Wandregale)."""
    mode = sp["mode"]
    if mode in ("hook", "display") or room is None:
        return sp
    if mode == "tray":
        h = PR_SPEC[sp["t"]][2] + 0.006
    else:
        _, _, h = item_local(sp)
        if mode == "lean":
            h *= math.cos(math.radians(sp.get("lean", 0.0)))
        h += 0.001
    n = max(1, min(sp["stack"], int((room + 0.005) // h)))
    if h > room + 0.005:
        FIT_LOG.append(f"{where}: {sp['t']} {h:.2f} m > {room:.2f} m")
    if n != sp["stack"]:
        FIT_LOG.append(f"{where}: {sp['t']} Stapel {sp['stack']} -> {n}")
        sp = dict(sp, stack=n)
    return sp

def fill_plan(coll, at, pos0, mod_len, plan, fill, jit, seed, full_every=1, turn=0.0, room=None):
    """room: lichte Hoehe je Boden (Liste) - Stapel werden darauf begrenzt."""
    rnd = random.Random(seed)
    for (k, m0, m1, sorts) in plan:
        F, depth = at(k)
        a, b = pos0 + (m0 - 1) * mod_len, pos0 + m1 * mod_len
        n = len(sorts)
        reg = (b - a - 0.04 - 0.03 * (n - 1)) / n
        if room is not None:
            sorts = [fit_stack(sp, room[k], f"{coll.name} Boden {k}") for sp in sorts]
        for si, sp in enumerate(sorts):
            s0 = a + 0.02 + si * (reg + 0.03)
            uw = unit_w(sp)
            ncol = max(1, int((reg + 0.01) // (uw + 0.01)))
            used = ncol * uw + (ncol - 1) * 0.01
            for c in range(ncol):
                place_unit(coll, F(s0 + (reg - used) / 2 + uw / 2 + c * (uw + 0.01)), depth, sp, rnd, fill, jit,
                           full_ok=(c % full_every == 0), turn=turn)

# ---------------------------------------------------------------- Umbau Regale / Platzhalter-Ware
GOODS_SIDES = {}
_GG_CACHE = {}
GVAR = {}

def clear_goods(row, mods, side):
    """Platzhalter-Kartons einer Gondelseite entfernen (die andere Seite bleibt). row = Gondelname (G0-G3)."""
    for m in mods:
        sides = GOODS_SIDES.setdefault((row, m), {-1, 1}); sides.discard(side)
        nm = f"GOODS_Gondola_{row}_M{m:02d}"
        o = bpy.data.objects.get(nm)
        if not o:
            continue
        M4 = o.matrix_world.copy(); coll = o.users_collection[0]; bpy.data.objects.remove(o)
        if sides:
            sk = tuple(sorted(sides))
            if sk not in _GG_CACHE:
                _GG_CACHE[sk] = gondola_goods_mesh(30 + len(_GG_CACHE), sides=sk)
            goodsm(nm, coll, _GG_CACHE[sk], M4)

def set_gondola_variant(row, mods, side, var):
    """Gondelseite umbauen: 'no045' (Boden 0.45 entfaellt) oder 'drug' (weisse Boeden + LED)."""
    for m in mods:
        v = GVAR.setdefault((row, m), {-1: "std", 1: "std"}); v[side] = var
        name = "FX_Gondola" if v[-1] == v[1] == "std" else f"FX_Gondola_{v[-1]}_{v[1]}"
        if name not in TPL:
            tpl(name, gondola_module_mesh(v[-1], v[1], name))
        bpy.data.objects[f"FX_Gondola_{row}_M{m:02d}"].data = TPL[name]

def umkarton(name, print_hex, txt=None, txt_col="#FFFFFF", w=0.40, d=0.30, h=0.25):
    ops = [("rect", 0, 0.62, 1, 0.9, print_hex), ("rect", 0.05, 0.08, 0.3, 0.2, "#8A6440")]
    texts = [(txt, 0.5, 0.76, 0.8, 0.2, txt_col)] if txt else []
    pr_box(name, w, d, h, "#B0855A", dict(base="#B0855A", ops=ops, texts=texts))

def dept_stats(cname):
    objs = list(COLL[cname].objects); tm = set(RM_TPL.values())
    tris = 0
    for o in objs:
        o.data.calc_loop_triangles(); tris += len(o.data.loop_triangles)
    bad = [o.name for o in objs if o.data not in tm]
    return len(objs), tris, bad

# =============================================================== HAUSHALT
# Nach Anleitung "blender-produkte-haushalt": Gondel 08 Ost (Front x = 33.9), erfundene Marken.
W6_LOGO = [("rect", 0.3, 0.72, 0.7, 0.95, "#FFD200")]
W6_TXT = ("W6", 0.5, 0.835, 0.3, 0.2, "#D52B1E")

def duck_extra(cap_hex):
    def ex(mb, lod, top):
        n = 12 if not lod else 8
        M4 = Tr(0, -0.012, top - 0.004) @ Rx(math.radians(35)) @ Tr(0, 0, 0.03)
        mb.cyl_m(0.011, 0.06, M4, pmat("#FFFFFF", 0.3, 0.5), seg=n)
        mb.cyl_m(0.013, 0.025, M4 @ Tr(0, 0, 0.042), pmat(cap_hex, 0.45), seg=n)
    return ex

def spray_extra(head_hex):
    def ex(mb, lod, top):
        mb.cyl(0.012, 0.02, (0, 0, top + 0.01), pmat(head_hex, 0.45), seg=10)
        mb.box((0.03, 0.06, 0.045), (0, -0.012, top + 0.042), pmat(head_hex, 0.45))
        mb.box((0.012, 0.012, 0.035), (0, -0.035, top + 0.005), pmat(head_hex, 0.45))
        mb.cyl(0.004, 0.006, (0, -0.043, top + 0.05), pmat("#333333", 0.5), seg=6, axis='Y')
    return ex

def build_household_products():
    for nm, col in (("Blau", "#1F4FA8"), ("Gruen", "#3BA34A"), ("Gelb", "#F6D000"), ("Orange", "#F28C00")):
        pr_bottle(f"W6_WC_{nm}", 0.09, 0.06, 0.22, BOT_SHAMPOO, pmat(col, 0.35),
                  dict(base="#FFFFFF", ops=W6_LOGO + [("rect", 0, 0, 1, 0.12, col), ("circ", 0.5, 0.4, 0.22, col)],
                       texts=[W6_TXT, ("WC-Reiniger", 0.5, 0.62, 0.92, 0.14, "#1F4FA8")]),
                  label_z=(0.18, 0.72), arc=0.42, extra=duck_extra("#D52B1E"), extra_h=0.05)
    for nm, col, fruit in (("Orange", "#F28C00", "#F7A21B"), ("Zitrone", "#F6D000", "#FFE45C"), ("Berg", "#3BA34A", "#8FD06A")):
        ops = W6_LOGO + [("circ", 0.5, 0.33, 0.25, fruit), ("circ", 0.5, 0.33, 0.2, "#FFF4C2")]
        if nm == "Berg":
            ops = W6_LOGO + [("poly", [(0.1, 0.12), (0.4, 0.5), (0.6, 0.25), (0.75, 0.42), (0.95, 0.12)], "#3BA34A")]
        else:
            ops += [("seg", (0.5, 0.33), (0.5 + 0.15 * math.cos(a), 0.33 + 0.15 * math.sin(a) * 1.6), 0.01, fruit) for a in [i * math.pi / 4 for i in range(8)]]
        pr_bottle(f"W6_Allzweck_{nm}", 0.09, 0.06, 0.26, BOT_STD, pmat(col, 0.25, 0.5),
                  dict(base="#FFFFFF", ops=ops, texts=[W6_TXT, ("Allzweck", 0.5, 0.62, 0.92, 0.12, "#333333")]),
                  label_z=(0.15, 0.62), arc=0.42, cap=(0.016, 0.022, "#FFFFFF"))
    pr_bottle("W6_Glasreiniger", 0.10, 0.06, 0.24, BOT_STD, pmat("#2B8FD6", 0.2, 0.5),
              dict(base="#FFFFFF", ops=W6_LOGO + [("star", 0.5, 0.33, 0.28, "#2B8FD6"), ("star", 0.5, 0.33, 0.16, "#FFFFFF")],
                   texts=[W6_TXT, ("Glasreiniger", 0.5, 0.61, 0.92, 0.12, "#1F4FA8")]),
              label_z=(0.15, 0.62), arc=0.42, extra=spray_extra("#FFFFFF"), extra_h=0.065)
    pr_box("W6_Geschirr_Tabs", 0.25, 0.12, 0.15, "#FFD200",
           dict(base="#FFD200", ops=[("rect", 0, 0.75, 1, 1, "#1F4FA8"), ("rect", 0.04, 0.3, 0.32, 0.66, "#FFD200"),
                                     ("rect", 0.6, 0.12, 0.9, 0.42, "#FFFFFF"), ("rect", 0.6, 0.27, 0.9, 0.42, "#1F4FA8"),
                                     ("circ", 0.75, 0.27, 0.12, "#D52B1E")],
                texts=[("Family-Pack 60x", 0.5, 0.875, 0.9, 0.16, "#FFFFFF"), ("W6", 0.18, 0.48, 0.28, 0.3, "#D52B1E"),
                       ("CLASSIC", 0.24, 0.17, 0.4, 0.14, "#1F4FA8")]))
    for nm, col in (("Blau", "#1F3FA8"), ("Zitrone", "#3BA34A")):
        pr_bottle(f"Prall_{nm}", 0.07, 0.045, 0.21, BOT_SHAMPOO, pmat(col, 0.2, 0.55),
                  dict(base=col, ops=[("ell", 0.5, 0.62, 0.42, 0.2, "#D52B1E"), ("circ", 0.5, 0.22, 0.2, "#FFE45C" if nm == "Zitrone" else "#7FB8E6")],
                       texts=[("Prall", 0.5, 0.62, 0.7, 0.24, "#FFFFFF")]),
                  label_z=(0.25, 0.75), arc=0.45, cap=(0.01, 0.02, "#FFFFFF"))
    pr_bottle("Cilly_Baeng", 0.10, 0.06, 0.22, BOT_STD, pmat("#FFFFFF", 0.35),
              dict(base="#FFFFFF", ops=[("star", 0.5, 0.42, 0.42, "#F28C00"), ("star", 0.5, 0.42, 0.24, "#FFD200")],
                   texts=[("Cilly Bäng", 0.5, 0.82, 0.95, 0.18, "#D52B1E")]),
              label_z=(0.15, 0.7), arc=0.42, extra=spray_extra("#D52B1E"), extra_h=0.065)
    pr_bottle("Danklora", 0.10, 0.07, 0.25, BOT_STD, pmat("#FFFFFF", 0.35),
              dict(base="#1E4FA0", ops=[("wave", 0.3, 0.05, 1.5, 0.08, "#FFFFFF")],
                   texts=[("Danklora", 0.5, 0.65, 0.9, 0.2, "#FFFFFF")]),
              label_z=(0.15, 0.65), arc=0.45, cap=(0.018, 0.025, "#1E4FA0"))
    pr_pouch("Formel_Pulver", 0.25, 0.09, 0.32, "#6CB33F",
             dict(base="#6CB33F", ops=[("poly", [(0.35, 1), (0.65, 1), (0.9, 0.55), (0.1, 0.55)], "#A8D88A"),
                                       ("rect", 0.08, 0.6, 0.92, 0.8, "#FFFFFF"), ("rect", 0.62, 0.05, 0.94, 0.3, "#1F4FA8")],
                  texts=[("FORMEL", 0.5, 0.7, 0.8, 0.16, "#D52B1E"), ("ULTRA PLUS", 0.5, 0.48, 0.8, 0.1, "#1F4FA8"),
                         ("30", 0.78, 0.175, 0.25, 0.18, "#FFFFFF")]), seal=0.04, handle=True)
    for nm, band in (("Color", "#2B6FC0"), ("Voll", "#3BA34A")):
        pr_canister(f"Formel_Kanister_{nm}", 0.28, 0.14, 0.30, "#F5F5F5", "#1F4FA8",
                    dict(base="#2B6FC0", ops=[("poly", [(0, 0.3), (0.3, 0.75), (0.5, 0.45), (0.72, 0.8), (1, 0.35), (1, 0), (0, 0)], "#7FB0E6"),
                                              ("rect", 0, 0, 1, 0.15, band), ("circ", 0.83, 0.82, 0.13, "#FFD200")],
                         texts=[("FORMEL", 0.45, 0.6, 0.7, 0.2, "#D52B1E"), (nm.upper(), 0.45, 0.075, 0.6, 0.12, "#FFFFFF"),
                                ("XXL", 0.83, 0.82, 0.14, 0.12, "#D52B1E")]))
    pr_box("Formel_Tabs", 0.20, 0.10, 0.18, "#FFFFFF",
           dict(base="#FFFFFF", ops=[("rect", 0, 0, 1, 0.45, "#6CB33F"), ("rect", 0.3, 0.12, 0.7, 0.36, "#FFFFFF"),
                                     ("rect", 0.3, 0.12, 0.7, 0.2, "#1F4FA8")],
                texts=[("FORMEL", 0.5, 0.78, 0.8, 0.18, "#D52B1E"), ("Tabs Aktiv", 0.5, 0.56, 0.8, 0.12, "#3BA34A")]))
    pr_box("Arielle_Pulver", 0.28, 0.10, 0.30, "#00843D",
           dict(base="#00843D", ops=[("circ", 0.5, 0.58, 0.32, "#00592A"), ("circ", 0.5, 0.58, 0.27, "#00843D"), ("rect", 0, 0, 1, 0.12, "#FFFFFF")],
                texts=[("Arielle", 0.5, 0.58, 0.5, 0.15, "#FFFFFF"), ("Klassik", 0.5, 0.06, 0.6, 0.09, "#00843D")]))
    pr_bottle("Lenora", 0.12, 0.08, 0.26, BOT_STD, pmat("#7FB8E6", 0.2, 0.55),
              dict(base="#FFFFFF", ops=[("circ", 0.3, 0.32, 0.14, "#E7A1B8"), ("circ", 0.55, 0.25, 0.12, "#B9A3E0"),
                                        ("circ", 0.72, 0.38, 0.1, "#F7D35A"), ("rect", 0, 0.7, 1, 1, "#1F4FA8")],
                   texts=[("Lenora", 0.5, 0.85, 0.8, 0.22, "#FFFFFF"), ("Aprilfrisch", 0.5, 0.58, 0.9, 0.13, "#1F4FA8")]),
              label_z=(0.2, 0.7), arc=0.45, cap=(0.03, 0.03, "#1F4FA8"))
    for nm, band in (("Supersoft", "#E7A1B8"), ("Recycling", "#9AA0A6")):
        pr_rollpack(f"Floralis_TP_{nm}", 5, 1, 2, 0.11, 0.10,
                    dict(base="#FFFFFF", ops=[("rect", 0, 0, 1, 0.42, band)],
                         texts=[("Floralis", 0.32, 0.72, 0.4, 0.4, "#1F4FA8"), (nm.lower(), 0.5, 0.21, 0.5, 0.3, "#FFFFFF"),
                                ("4-lagig", 0.82, 0.72, 0.25, 0.25, band)]), band=(0.35, 0.75))
    pr_rollpack("Floralis_Kuechentuecher", 2, 2, 1, 0.12, 0.23,
                dict(base="#FFFFFF", ops=[("rect", 0, 0, 1, 0.45, "#1F4FA8")],
                     texts=[("Floralis", 0.5, 0.74, 0.8, 0.4, "#1F4FA8"), ("Küchentücher", 0.5, 0.22, 0.9, 0.3, "#FFFFFF")]),
                band=(0.3, 0.7))
    for nm, band, txt in (("Alu", "#1F4FA8", "Aluminiumfolie"), ("Frisch", "#3BA34A", "Frischhaltefolie"), ("Back", "#8A5A2C", "Backpapier")):
        pr_box(f"Aromia_{nm}", 0.31, 0.05, 0.05, "#C8CCD0",
               dict(base="#C8CCD0", ops=[("rect", 0.25, 0.15, 1, 0.85, band), ("ell", 0.12, 0.5, 0.1, 0.38, "#D52B1E")],
                    texts=[("Aromia", 0.12, 0.5, 0.17, 0.4, "#FFFFFF"), (txt, 0.62, 0.5, 0.7, 0.55, "#FFFFFF")]))
    for nm, col, txt in (("25l", "#F28C00", "25 l"), ("60l", "#2B6FC0", "60 l"), ("120l", "#4A4F55", "120 l")):
        pr_cyl(f"Vela_{nm}", 0.06, 0.26, pmat(col, 0.3),
               dict(base=col, ops=[("ell", 0.5, 0.7, 0.18, 0.14, "#1F4FA8")],
                    texts=[("vela", 0.5, 0.7, 0.3, 0.2, "#FFFFFF"), ("Müllbeutel", 0.5, 0.42, 0.42, 0.12, "#1F4FA8"),
                           (txt, 0.5, 0.2, 0.3, 0.14, "#FFFFFF")]), label_z=(0.3, 0.75), top=col)
    for nm, col in (("Huhn", "#F6C600"), ("Rind", "#C8102E"), ("Thunfisch", "#2B6FC0")):
        pr_can(f"Coshira_{nm}", 400,
               dict(base=col, ops=[("rect", 0, 0.78, 1, 1, "#1F4FA8"), ("circ", 0.5, 0.42, 0.2, "#FFFFFF"),
                                   ("poly", [(0.44, 0.52), (0.46, 0.66), (0.485, 0.55)], "#FFFFFF"),
                                   ("poly", [(0.515, 0.55), (0.54, 0.66), (0.56, 0.52)], "#FFFFFF"),
                                   ("circ", 0.48, 0.44, 0.02, "#333333"), ("circ", 0.52, 0.44, 0.02, "#333333"),
                                   ("blobs", 0.5, 0.12, 0.12, 0.07, 8, ["#8A4B20", "#B5651D"], 0.03, 0.05)],
                    texts=[("COSHIRA", 0.5, 0.89, 0.34, 0.16, "#FFFFFF"), (nm, 0.5, 0.67, 0.3, 0.12, "#1F4FA8")]))
    for nm, band in (("Classic", "#2B6FC0"), ("Natur", "#3BA34A")):
        pr_pouch(f"Coshira_Streu_{nm}", 0.30, 0.12, 0.45, "#2B6FC0",
                 dict(base="#2B6FC0", ops=[("ell", 0.5, 0.45, 0.32, 0.1, "#FFFFFF"), ("circ", 0.78, 0.5, 0.08, "#FFFFFF"),
                                           ("rect", 0.15, 0.12, 0.85, 0.26, "#FFD200"), ("rect", 0, 0, 1, 0.08, band)],
                      texts=[("COSHIRA", 0.5, 0.84, 0.8, 0.12, "#FFFFFF"), ("Katzenstreu", 0.5, 0.19, 0.65, 0.1, "#1F4FA8")]),
                 seal=0.05, handle=True)
    pr_box("Feliks", 0.20, 0.10, 0.12, "#6C3A8C",
           dict(base="#6C3A8C", ops=[("circ", 0.3, 0.45, 0.32, "#FFFFFF"), ("circ", 0.3, 0.52, 0.22, "#111111"),
                                     ("poly", [(0.18, 0.7), (0.2, 0.92), (0.27, 0.74)], "#111111"),
                                     ("poly", [(0.33, 0.74), (0.4, 0.92), (0.42, 0.7)], "#111111"),
                                     ("circ", 0.26, 0.52, 0.05, "#FFFFFF"), ("circ", 0.34, 0.52, 0.05, "#FFFFFF")],
                texts=[("Feliks", 0.7, 0.62, 0.5, 0.25, "#FFFFFF"), ("in Gelee", 0.7, 0.32, 0.5, 0.15, "#F6D000")]))
    pr_pouch("Belloso", 0.30, 0.12, 0.50, "#1E7A3A",
             dict(base="#1E7A3A", ops=[("ell", 0.5, 0.4, 0.22, 0.14, "#8A5A2C"), ("ell", 0.36, 0.48, 0.06, 0.1, "#5A3A1C"),
                                       ("ell", 0.64, 0.48, 0.06, 0.1, "#5A3A1C"), ("circ", 0.5, 0.35, 0.04, "#222222")],
                  texts=[("Belloso", 0.5, 0.8, 0.75, 0.12, "#FFFFFF"), ("4 kg", 0.5, 0.12, 0.3, 0.07, "#FFFFFF")]), seal=0.04)
    pr_pouch("Bonso", 0.15, 0.05, 0.22, "#D52B1E",
             dict(base="#D52B1E", ops=[("rect", 0, 0, 1, 0.4, "#FFD200"), ("ell", 0.5, 0.25, 0.3, 0.08, "#8A5A2C")],
                  texts=[("Bonso", 0.5, 0.72, 0.8, 0.2, "#FFD200"), ("Leckerle", 0.5, 0.5, 0.8, 0.1, "#FFFFFF")]))
    pr_tray("Tray_W", 0.30, 0.40, 0.12, "#FFD200", rim="#D52B1E", back_h=0.25)
    pr_tray("Tray_Pet", 0.40, 0.30, 0.08, "#D52B1E", sign=("COSHIRA", "#FFFFFF", "#1F4FA8"))
    umkarton("Umkarton_W6", "#FFD200", "W6", "#D52B1E")
    umkarton("Umkarton_Formel", "#6CB33F", "FORMEL", "#D52B1E")
    umkarton("Umkarton_Haushalt", "#1F4FA8", "SPARFIX", "#FFFFFF")

HOUSEHOLD_PLAN = [
    (4, 1, 2, [S("Cilly_Baeng"), S("Danklora")]), (4, 3, 3, [S("Prall_Blau"), S("Prall_Zitrone")]),
    (4, 4, 5, [S("Lenora")]), (4, 6, 6, [S("Formel_Tabs")]),
    (4, 7, 8, [S("Aromia_Alu", stack=3), S("Aromia_Frisch", stack=3), S("Aromia_Back", stack=3)]),
    (4, 9, 10, [S("Floralis_Kuechentuecher")]), (4, 11, 11, [S("Bonso"), S("Feliks", stack=2)]),
    (3, 1, 2, [S("W6_Allzweck_Orange", "tray", tray="Tray_W"), S("W6_Allzweck_Zitrone", "tray", tray="Tray_W"),
               S("W6_Allzweck_Berg", "tray", tray="Tray_W")]),
    (3, 3, 3, [S("W6_Glasreiniger", "tray", tray="Tray_W")]), (3, 4, 5, [S("Arielle_Pulver")]),
    (3, 6, 6, [S("W6_Geschirr_Tabs", stack=2)]), (3, 7, 8, [S("Vela_25l"), S("Vela_60l"), S("Vela_120l")]),
    (3, 9, 10, [S("Floralis_Kuechentuecher")]), (3, 11, 11, [S("Coshira_Huhn", "tray", tray="Tray_Pet", stack=2)]),
    (2, 1, 2, [S("W6_WC_Blau", "tray", tray="Tray_W"), S("W6_WC_Gruen", "tray", tray="Tray_W"),
               S("W6_WC_Gelb", "tray", tray="Tray_W"), S("W6_WC_Orange", "tray", tray="Tray_W")]),
    (2, 3, 3, [S("W6_Geschirr_Tabs", stack=2)]), (2, 4, 6, [S("Formel_Pulver")]),
    (2, 7, 8, [S("Vela_25l"), S("Vela_60l")]), (2, 9, 10, [S("Floralis_TP_Supersoft"), S("Floralis_TP_Recycling")]),
    (2, 11, 11, [S("Coshira_Rind", stack=2), S("Coshira_Thunfisch", stack=2)]),
    (1, 1, 2, [S("W6_WC_Blau", "tray", tray="Tray_W"), S("W6_WC_Gruen", "tray", tray="Tray_W")]),
    (1, 3, 3, [S("Prall_Blau"), S("Prall_Zitrone")]), (1, 4, 6, [S("Formel_Kanister_Color"), S("Formel_Kanister_Voll")]),
    (1, 7, 8, [S("Umkarton_Haushalt")]), (1, 11, 11, [S("Belloso", "lie")]),
    (0, 1, 2, [S("Umkarton_W6")]), (0, 3, 3, [S("Umkarton_W6")]), (0, 4, 5, [S("Formel_Kanister_Color")]),
    (0, 6, 6, [S("Arielle_Pulver")]), (0, 7, 8, [S("Umkarton_Formel")]),
    (0, 9, 10, [S("Floralis_TP_Supersoft", stack=2), S("Floralis_TP_Recycling", stack=2)]),
    (0, 11, 11, [S("Coshira_Streu_Classic", "lie", stack=2), S("Coshira_Streu_Natur", "lie", stack=2)]),
]

ROOM_WH = [0.33, 0.33, 0.33, 0.33, 0.44]     # Haushalt-Wandregal WZ_HH: lichte Hoehe je Boden
ROOM_WD = [0.41, 0.41, 0.41, 0.54]           # Getraenke-Wandregal WZ_DRINK
ROOM_CR = [0.28, 0.28, 0.28, 0.33]           # Kassenregal CR_Z
LV_DRINK = {0: 0, 2: 1, 3: 2, 4: 3}          # Gondelboden -> Getraenke-Wandregalboden (Boden 0.45 entfaellt)

def build_household():
    """Grundriss v4: Haushalt im Wandregal Front links (7 Module, 5 Boeden wie die Gondel)."""
    if "RM_Peg" not in RM_TPL:
        pr_peg_mesh()
    build_household_products()
    n = WALL_FL[1]
    fill_plan(COLL["HOUSEHOLD"], wframe(WALL_FRONT_Y, 1, WZ_HH), WALL_FL[0], G_LEN, remap_plan(HOUSEHOLD_PLAN, 11, n),
              0.85, 3, 808, room=ROOM_WH)
    n, tris, bad = dept_stats("HOUSEHOLD")
    print(f"Haushalt: {n} Objekte, {tris} Dreiecke, nicht verlinkt: {bad or 'keine'}")

# =============================================================== DROGERIE
# Nach Anleitung "blender-produkte-drogerie": Gondel 08 West (Front x = 32.9), weisse Boeden mit LED.
EIGEN = "#1A3A7A"

def pump_extra(mb, lod, top):
    n = 10 if not lod else 6
    mb.cyl(0.012, 0.02, (0, 0, top + 0.01), pmat("#FFFFFF", 0.4), seg=n)
    mb.cyl(0.006, 0.012, (0, 0, top + 0.026), pmat("#FFFFFF", 0.4), seg=n)
    mb.box((0.02, 0.045, 0.012), (0, -0.012, top + 0.036), pmat("#FFFFFF", 0.4))

def crimp_extra(mb, lod, top):
    mb.box((0.04, 0.005, 0.016), (0, 0, top + 0.006), pmat("#FFFFFF", 0.4))

def cienna_head(ops=None):
    return [("rect", 0, 0.72, 1, 1, EIGEN)] + (ops or [])

def build_drugstore_products():
    for nm, band, leaf in (("Mint", "#3BA34A", "#3BA34A"), ("Kraeuter", "#4C8C2B", "#2E6B2A"), ("Sensitive", "#7FB8E6", "#3BA34A")):
        pr_box(f"Dentalix_Zahncreme_{nm}", 0.20, 0.045, 0.04, "#FFFFFF",
               dict(base="#FFFFFF", ops=[("rect", 0, 0.82, 1, 1, band), ("ell", 0.85, 0.45, 0.07, 0.3, leaf),
                                         ("seg", (0.8, 0.3), (0.9, 0.62), 0.03, "#FFFFFF")] + ([("rect", 0.62, 0, 0.75, 0.82, band)] if nm != "Mint" else []),
                    texts=[("dentalix", 0.32, 0.45, 0.55, 0.55, "#1D4F9C")]))
    for nm, col in (("Mint", "#2FA36B"), ("Xtra", "#2B6FD6")):
        pr_bottle(f"Dentalix_Mundspuelung_{nm}", 0.08, 0.055, 0.19, BOT_STD, pmat(col, 0.2, 0.6),
                  dict(base="#FFFFFF", ops=[("circ", 0.5, 0.35, 0.22, "#3BA34A"), ("circ", 0.5, 0.35, 0.16, "#FFFFFF"),
                                            ("poly", [(0.43, 0.42), (0.57, 0.42), (0.55, 0.25), (0.5, 0.32), (0.45, 0.25)], "#3BA34A")],
                       texts=[("dentalix", 0.5, 0.78, 0.9, 0.2, "#1D4F9C")]),
                  label_z=(0.2, 0.65), arc=0.45, cap=(0.02, 0.03, "#FFFFFF"))
    for nm, col in (("Orange", "#F28C00"), ("Waldbeere", "#8E4FB5"), ("Dschungel", "#3BA34A")):
        pr_bottle(f"Dentalix_Kids_{nm}", 0.04, 0.03, 0.12, BOT_SHAMPOO, pmat(col, 0.3),
                  dict(base=col, ops=[("circ", 0.5, 0.4, 0.3, "#FFFFFF"), ("circ", 0.42, 0.45, 0.06, "#222222"),
                                      ("circ", 0.58, 0.45, 0.06, "#222222")],
                       texts=[("Kids", 0.5, 0.82, 0.9, 0.25, "#FFFFFF")]),
                  label_z=(0.15, 0.85), arc=0.5, cap_bottom=(0.02, "#FFFFFF"), extra=crimp_extra, extra_h=0.012)
    for nm, col, sub in (("Frucht", "#F2B42A", ["#F28C00", "#7AC143", "#F7A07A"]), ("Kraeuter", "#6FAE3A", ["#3C8D2F", "#9FD06A", "#2E6B2A"]),
                         ("AntiSchuppen", "#3A78C9", ["#FFFFFF", "#9CC7EA", "#1F4FA8"]), ("Men", "#3A3D40", ["#8A9096", "#C8CCD0", "#1F4FA8"])):
        pr_bottle(f"Cienna_Shampoo_{nm}", 0.075, 0.045, 0.19, BOT_SHAMPOO, pmat(col, 0.2, 0.6),
                  dict(base="#FFFFFF", ops=cienna_head([("circ", 0.3, 0.32, 0.12, sub[0]), ("circ", 0.5, 0.25, 0.12, sub[1]),
                                                        ("circ", 0.7, 0.32, 0.12, sub[2])]),
                       texts=[("Cienna", 0.5, 0.86, 0.8, 0.2, "#FFFFFF"), ("Shampoo", 0.5, 0.58, 0.9, 0.14, EIGEN)]),
                  label_z=(0.25, 0.8), arc=0.45, cap_bottom=(0.02, "#FFFFFF"))
    pr_bottle("Garnisch_Fructa", 0.07, 0.04, 0.18, BOT_SHAMPOO, pmat("#7AC143", 0.35),
              dict(base="#7AC143", ops=[("circ", 0.5, 0.3, 0.22, "#F6D000")], texts=[("Fructa", 0.5, 0.72, 0.9, 0.22, "#111111")]),
              label_z=(0.25, 0.8), arc=0.45, cap=(0.02, 0.02, "#7AC143"))
    pr_bottle("Schaumia_7Kraeuter", 0.075, 0.045, 0.19, BOT_SHAMPOO, pmat("#FFFFFF", 0.35),
              dict(base="#FFFFFF", ops=[("rect", 0, 0.1, 1, 0.38, "#4C8C2B")],
                   texts=[("Schaumia", 0.5, 0.7, 0.9, 0.2, "#1A3A7A"), ("7 Kräuter", 0.5, 0.24, 0.8, 0.18, "#FFFFFF")]),
              label_z=(0.25, 0.8), arc=0.45, cap=(0.02, 0.02, "#4C8C2B"))
    for nm, col in (("Pfirsich", "#F7C69A"), ("Mint", "#A8DCC8"), ("Lila", "#C9B3DE"), ("Gelb", "#F6E27A"), ("Blau", "#9CC7EA")):
        pr_bottle(f"Cienna_Duschgel_{nm}", 0.07, 0.04, 0.17, BOT_SHAMPOO, pmat(col, 0.3),
                  dict(base=col, ops=cienna_head([("wave", 0.35, 0.06, 1.0, 0.08, "#FFFFFF")]),
                       texts=[("Cienna", 0.5, 0.86, 0.8, 0.2, "#FFFFFF"), ("Dusche", 0.5, 0.58, 0.8, 0.14, EIGEN)]),
                  label_z=(0.25, 0.8), arc=0.5, cap_bottom=(0.02, "#FFFFFF"))
    for nm, col, pic in (("MilchHonig", "#F3E2A6", ["#E3A21A", "#FFFFFF"]), ("Aloe", "#FFFFFF", ["#3BA34A", "#9FD06A"]),
                         ("Wasserlilie", "#3A6EB5", ["#FFFFFF", "#C9B3DE"])):
        pr_bottle(f"Cienna_Seife_{nm}", 0.08, 0.05, 0.14, BOT_SHAMPOO, pmat(col, 0.35),
                  dict(base=col, ops=cienna_head([("circ", 0.38, 0.3, 0.16, pic[0]), ("circ", 0.62, 0.3, 0.16, pic[1])]),
                       texts=[("Cienna", 0.5, 0.86, 0.8, 0.2, "#FFFFFF"), ("Cremeseife", 0.5, 0.58, 0.9, 0.14, EIGEN)]),
                  label_z=(0.2, 0.8), arc=0.45, extra=pump_extra, extra_h=0.042)
    pr_pouch("Cienna_Seife_Nachfueller", 0.14, 0.04, 0.22, "#F3E2A6",
             dict(base="#F3E2A6", ops=cienna_head([("circ", 0.38, 0.35, 0.14, "#E3A21A"), ("circ", 0.62, 0.35, 0.14, "#FFFFFF")]),
                  texts=[("Cienna", 0.5, 0.86, 0.8, 0.12, "#FFFFFF"), ("Nachfüller", 0.5, 0.62, 0.9, 0.08, EIGEN)]))
    for nm, col in (("Weiss", "#FFFFFF"), ("Blau", "#8FC6E8"), ("Gelb", "#F6D64E")):
        pr_bottle(f"Cienna_Deo_{nm}", 0.045, 0.045, 0.07, BOT_ROUND, pmat(col, 0.35),
                  dict(base=col, ops=[("rect", 0, 0.55, 1, 0.85, EIGEN)], texts=[("Cienna", 0.5, 0.7, 0.35, 0.28, "#FFFFFF")]),
                  label_z=(0.1, 0.95), cap=(0.0225, 0.04, col))
    pr_bottle("Nivella_Deo", 0.045, 0.045, 0.07, BOT_ROUND, pmat("#1F2F6B", 0.35),
              dict(base="#1F2F6B", texts=[("Nivella", 0.5, 0.55, 0.35, 0.3, "#FFFFFF")]), label_z=(0.1, 0.95), cap=(0.0225, 0.04, "#1F2F6B"))
    pr_bottle("Belloni_Rasierschaum", 0.053, 0.053, 0.16, BOT_ROUND, rm_mat("#C0C4C8", 0.3, 1.0),
              dict(base="#C0C4C8", ops=[("rect", 0, 0.35, 1, 0.65, "#1F4F9E")], texts=[("G. Belloni", 0.5, 0.5, 0.4, 0.22, "#FFFFFF")]),
              label_z=(0.1, 0.9), cap=(0.025, 0.03, "#1F4F9E"))
    pr_box("Belloni_Rasierer", 0.12, 0.03, 0.20, "#111111",
           dict(base="#111111", ops=[("rect", 0.12, 0.12, 0.88, 0.72, "#9AA4AC"), ("rect", 0.4, 0.18, 0.6, 0.6, "#2A2A2A"),
                                     ("rect", 0.28, 0.55, 0.72, 0.66, "#C0C4C8"), ("circ", 0.5, 0.9, 0.06, "#C0C4C8")],
                texts=[("G. Belloni", 0.5, 0.8, 0.85, 0.08, "#FFFFFF")]))
    pr_box("Siempra_Tampons", 0.09, 0.05, 0.08, "#E7457A",
           dict(base="#E7457A", ops=[("circ", 0.75, 0.62, 0.12, "#F6B7CC"), ("ell", 0.75, 0.3, 0.1, 0.22, "#F6B7CC")],
                texts=[("Siempra", 0.38, 0.62, 0.7, 0.25, "#FFFFFF"), ("normal", 0.38, 0.3, 0.6, 0.18, "#FFFFFF")]))
    pr_box("Siempra_Slipeinlagen", 0.10, 0.07, 0.15, "#9CC7EA",
           dict(base="#9CC7EA", ops=[("grad", "#9CC7EA", "#F6B7CC")], texts=[("Siempra", 0.5, 0.7, 0.85, 0.15, "#FFFFFF")]))
    pr_box("Iseri_Wattepads", 0.08, 0.08, 0.14, "#FFFFFF",
           dict(base="#FFFFFF", ops=[("rect", 0, 0.62, 1, 0.82, "#E7A1B8"), ("circ", 0.35, 0.3, 0.18, "#F2F2F2"),
                                     ("circ", 0.65, 0.3, 0.18, "#EAEAEA")], texts=[("Iseri", 0.5, 0.72, 0.8, 0.16, "#FFFFFF")]))
    pr_box("Floralis_Taschentuecher", 0.30, 0.11, 0.20, EIGEN,
           dict(base=EIGEN, ops=[("ell", 0.5, 0.78, 0.36, 0.14, "#7FB8E6"), ("ell", 0.5, 0.75, 0.32, 0.1, EIGEN),
                                 ("circ", 0.88, 0.14, 0.13, "#FFFFFF")],
                texts=[("Floralis", 0.5, 0.8, 0.5, 0.15, "#FFFFFF"), ("soft", 0.5, 0.5, 0.5, 0.28, "#FFD200"),
                       ("30 x 10 TASCHENTÜCHER", 0.42, 0.14, 0.75, 0.08, "#FFFFFF"), ("4", 0.88, 0.14, 0.1, 0.14, EIGEN)]))
    for nm, col, size in (("Gr3", "#3BA34A", "3"), ("Gr4", "#D52B1E", "4"), ("Gr5", "#2B6FC0", "5")):
        pr_box(f"Toujoura_Windeln_{nm}", 0.25, 0.12, 0.30, "#FFFFFF",
               dict(base="#FFFFFF", ops=[("poly", [(1, 0), (1, 1), (0.25, 1), (0.95, 0)], col), ("circ", 0.45, 0.42, 0.2, "#FBE3D2"),
                                         ("circ", 0.38, 0.38, 0.04, "#F2A0A8"), ("rect", 0.7, 0.05, 0.95, 0.28, col)],
                    texts=[("toujoura", 0.4, 0.82, 0.55, 0.1, "#1F4F9E"), (size, 0.825, 0.165, 0.2, 0.2, "#FFFFFF")]))
    pr_box("Toujoura_Pants", 0.22, 0.12, 0.30, "#FFFFFF",
           dict(base="#FFFFFF", ops=[("rect", 0, 0.12, 1, 0.3, "#7A3FA0"), ("circ", 0.5, 0.58, 0.18, "#FBE3D2")],
                texts=[("toujoura", 0.5, 0.86, 0.7, 0.1, "#1F4F9E"), ("Pants 5", 0.5, 0.21, 0.6, 0.14, "#FFFFFF")]))
    pr_tray("Tray_Drug", 0.16, 0.20, 0.04, "#FFFFFF", rim=EIGEN)
    pr_tray("Tray_Deo", 0.30, 0.20, 0.06, EIGEN, sign=("Cienna", "#FFFFFF", EIGEN))
    pr_tray("Tray_Siempra", 0.30, 0.26, 0.07, "#F6B7CC", sign=("Siempra", "#FFFFFF", "#E7457A"))
    umkarton("Umkarton_Dentalix", "#1D4F9C", "dentalix")
    umkarton("Umkarton_Cienna", EIGEN, "Cienna")

DRUGSTORE_PLAN = [
    (4, 1, 2, [S("Dentalix_Kids_Orange"), S("Dentalix_Kids_Waldbeere"), S("Dentalix_Kids_Dschungel")]),
    (4, 3, 4, [S("Garnisch_Fructa"), S("Schaumia_7Kraeuter")]), (4, 5, 6, [S("Cienna_Seife_Nachfueller")]),
    (4, 7, 7, [S("Belloni_Rasierer", "hook", n=4, z=0.27)]), (4, 8, 8, [S("Iseri_Wattepads", stack=2)]),
    (4, 9, 9, [S("Siempra_Slipeinlagen")]), (4, 10, 11, [S("Toujoura_Pants")]),
    (3, 1, 2, [S("Dentalix_Zahncreme_Mint", stack=5), S("Dentalix_Zahncreme_Kraeuter", stack=5), S("Dentalix_Zahncreme_Sensitive", stack=5)]),
    (3, 3, 4, [S("Cienna_Shampoo_Frucht"), S("Cienna_Shampoo_Kraeuter"), S("Cienna_Shampoo_AntiSchuppen"), S("Cienna_Shampoo_Men")]),
    (3, 5, 6, [S(f"Cienna_Duschgel_{n}", "tray", tray="Tray_Drug") for n in ("Pfirsich", "Mint", "Lila", "Gelb", "Blau")]),
    (3, 7, 7, [S("Nivella_Deo"), S("Cienna_Deo_Weiss")]), (3, 8, 8, [S("Belloni_Rasierschaum")]),
    (3, 9, 9, [S("Siempra_Tampons", "tray", tray="Tray_Siempra", stack=2)]), (3, 10, 11, [S("Toujoura_Windeln_Gr3")]),
    (2, 1, 2, [S("Dentalix_Zahncreme_Mint", stack=5), S("Dentalix_Zahncreme_Sensitive", stack=5)]),
    (2, 3, 4, [S("Cienna_Shampoo_Frucht"), S("Cienna_Shampoo_Kraeuter")]),
    (2, 5, 6, [S("Cienna_Seife_MilchHonig"), S("Cienna_Seife_Aloe"), S("Cienna_Seife_Wasserlilie")]),
    (2, 7, 7, [S("Cienna_Deo_Blau", "tray", tray="Tray_Deo"), S("Cienna_Deo_Gelb", "tray", tray="Tray_Deo")]),
    (2, 8, 8, [S("Cienna_Deo_Weiss"), S("Cienna_Deo_Blau")]), (2, 9, 9, [S("Siempra_Tampons", "tray", tray="Tray_Siempra", stack=2)]),
    (2, 10, 11, [S("Toujoura_Windeln_Gr4")]),
    (1, 1, 2, [S("Dentalix_Mundspuelung_Mint"), S("Dentalix_Mundspuelung_Xtra")]),
    (1, 3, 4, [S("Cienna_Shampoo_AntiSchuppen", "tray", tray="Tray_Drug"), S("Cienna_Shampoo_Men", "tray", tray="Tray_Drug")]),
    (1, 5, 6, [S("Cienna_Duschgel_Pfirsich", "tray", tray="Tray_Drug"), S("Cienna_Duschgel_Mint", "tray", tray="Tray_Drug"),
               S("Cienna_Duschgel_Blau", "tray", tray="Tray_Drug")]),
    (1, 7, 8, [S("Umkarton_Cienna")]), (1, 9, 9, [S("Floralis_Taschentuecher")]), (1, 10, 11, [S("Toujoura_Windeln_Gr4")]),
    (0, 1, 2, [S("Umkarton_Dentalix")]), (0, 3, 6, [S("Umkarton_Cienna")]), (0, 7, 8, [S("Umkarton_Dentalix")]),
    (0, 9, 9, [S("Floralis_Taschentuecher", "lie", stack=2)]), (0, 10, 11, [S("Toujoura_Windeln_Gr5")]),
]

def build_drugstore():
    """Grundriss v4: Drogerie auf Gondel G0 Seite N (5 Module, weisse Boeden mit LED)."""
    n = GONDOLAS["G0"][2]
    set_gondola_variant("G0", range(1, n + 1), 1, "drug")
    clear_goods("G0", range(1, n + 1), 1)
    if "RM_Peg" not in RM_TPL:
        pr_peg_mesh()
    build_drugstore_products()
    fill_plan(COLL["DRUGSTORE"], gframe("G0", 1), GONDOLAS["G0"][0], G_LEN, remap_plan(DRUGSTORE_PLAN, 11, n),
              0.90, 2, 818)
    n, tris, bad = dept_stats("DRUGSTORE")
    print(f"Drogerie: {n} Objekte, {tris} Dreiecke, nicht verlinkt: {bad or 'keine'}")

# =============================================================== SUESSES & SNACKS
# Nach Anleitung "blender-produkte-suesses-snacks": Gondel 05 W/O, Gondel 06 W, Wandregal y 10, Kassen.

def pr_pillow(name, w, d, h, edge_hex, lab, seal=0.015):
    """Tuete als Kissen: Mitte dicker als die Raender, oben/unten flache Siegelnaht mit 12 Zacken."""
    Hb = h - 2 * seal
    cv = mk_canvas(w, Hb, lab); texts = mk_texts(w, Hb, lab)
    lm = tex_mat(name, cv, texts)
    f = lambda x: max(0.0, 1 - abs(2 * x / w) ** 3) ** 0.5
    g = lambda z: max(0.0, 1 - abs(2 * (z - seal - Hb / 2) / Hb) ** 3) ** 0.5
    surf = lambda x, z, s: (x, s * (d / 2) * (0.25 + 0.75 * f(x) * g(z)) * min(1.0, 4 * f(x) * g(z)), z)
    nx, nz = 5, 4
    xs = [-w / 2 + w * i / (nx - 1) for i in range(nx)]
    zs = [seal + Hb * j / (nz - 1) for j in range(nz)]
    em = pmat(edge_hex, 0.25)
    def build(lod):
        mb = MB()
        if lod:              # nur Etikett-Front + Deckel
            lod_shell(mb, w, d * 0.7, h, em, lm, seal, h - seal)
            return mb.mesh(name)
        for s, mat in ((-1, lm), (1, em)):
            verts, uvs = [], []
            for j, z in enumerate(zs):
                for i, x in enumerate(xs):
                    verts.append(surf(x, z, s)); uvs.append((i / (nx - 1), j / (nz - 1)))
            faces = [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i)
                     for j in range(nz - 1) for i in range(nx - 1)]
            mb.poly_uv(verts, uvs, faces, mat)
        for zb, zt, up in ((h - seal, h, True), (0.0, seal, False)):
            teeth = [(-w / 2 + w * k / 24, (zt if up else zb) - (0.0 if k % 2 == 0 else 0.006) * (1 if up else -1)) for k in range(25)]
            base = zb if up else zt
            pts = [(-w / 2, base), (w / 2, base)] + list(reversed(teeth)) if up else [(-w / 2, base), (w / 2, base)] + list(reversed(teeth))
            mb.poly([(x, 0.0, z) for x, z in pts], [tuple(range(len(pts)))], em)
        fn = lambda u, v: Vector(surf(u - w / 2, seal + v, -1)) + Vector((0, -0.0005, 0))
        for t in texts:
            ptext(mb, *t, fn)
        return mb.mesh(name)
    rm_template("RM_" + name, build)
    PR_SPEC[name] = (w, d, h)

def pr_egg(name):
    img_c = Canvas(1, 1, "#FFFFFF")
    paint(img_c, [("rect", 0, 0.55, 1, 0.75, "#F28C00"), ("rect", 0, 0.25, 1, 0.4, "#D52B1E"),
                  ("rect", 0.3, 0.42, 0.7, 0.53, "#F28C00")])
    lm = tex_mat(name, img_c)
    def build(lod):
        mb = MB()
        if lod:
            mb.box((0.04, 0.04, 0.065), (0, 0, 0.0325), lm); return mb.mesh(name)
        mb.bm.loops.layers.uv.verify()
        res = bmesh.ops.create_uvsphere(mb.bm, u_segments=10, v_segments=6, radius=0.5,
                                        matrix=Tr(0, 0, 0.0325) @ Matrix.Diagonal((0.045, 0.045, 0.065, 1)), calc_uvs=True)
        mb._tag(res['verts'], lm)
        return mb.mesh(name)
    rm_template("RM_" + name, build)
    PR_SPEC[name] = (0.045, 0.045, 0.065)

def pr_gumrack():
    """Kaugummi-Staender: Drahtgestell 40 x 12 x 50, 4 schraege Faecher (je 8 cm tief), Front -Y."""
    def build(lod):
        mb = MB(); wm = rm_mat("#222222", 0.4); r = 0.002
        for x in (-0.2, 0.2):
            mb.rod((x, 0.06, 0.0), (x, 0.06, 0.5), 0.004, wm, seg=6)
            mb.rod((x, -0.06, 0.0), (x, -0.06, 0.1), 0.004, wm, seg=6)
            mb.rod((x, -0.06, 0.0), (x, 0.06, 0.0), 0.004, wm, seg=6)
        for i in range(4):
            z = 0.04 + 0.12 * i; yf, yb = -0.06 + 0.025 * i, -0.06 + 0.025 * i + 0.08
            for x in (-0.2, 0.2):
                mb.rod((x, yf, z), (x, yb, z + 0.03), r, wm)
            for k in range(9):
                x = -0.2 + 0.05 * k
                mb.rod((x, yf, z), (x, yb, z + 0.03), r, wm)
            mb.rod((-0.2, yf, z), (0.2, yf, z), r, wm); mb.rod((-0.2, yf, z + 0.025), (0.2, yf, z + 0.025), r, wm)
            mb.rod((-0.2, yb, z + 0.03), (0.2, yb, z + 0.03), r, wm)
        return mb.mesh("RM_GumRack")
    rm_template("RM_GumRack", build)
    PR_SPEC["GumRack"] = (0.40, 0.12, 0.50)

def place_gumrack(coll, M4, rnd, fill_names):
    put(coll, "RM_GumRack", M4)
    for i in range(4):
        t = fill_names[i % len(fill_names)]
        w, d, h = PR_SPEC[t]
        z = 0.04 + 0.12 * i; yf = -0.06 + 0.025 * i
        n = int(0.39 // (w + 0.006))
        for k in range(n):
            if rnd.random() > 0.85:
                continue
            x = -0.195 + (w + 0.006) * (k + 0.5)
            put(coll, "RM_" + t, M4 @ Tr(x, yf + 0.012 + d / 2, z + 0.004) @ Rx(math.radians(-20)))

FC = "fein carreau"

def choco_tray(name, col):
    pr_tray(name, 0.18, 0.40, 0.06, "#B0855A", sign=(None, None, col))

def build_sweets_products():
    # ---- Schokolade
    for nm, col, food, txt in (("Alpenmilch", "#1C4E9A", ["#5A2D14", "#FFFFFF"], "Alpenmilch"),
                               ("Haselnuss", "#3D8B2F", ["#A8662A", "#5A2D14"], "Haselnuss"),
                               ("Zartbitter", "#7A1420", ["#3A1E10", "#5A2D14"], "Zartbitter")):
        pr_box(f"FC_{nm}", 0.08, 0.012, 0.165, col,
               dict(base=col, ops=[("rect", 0.15, 0.72, 0.85, 0.95, "#D0021B"), ("blobs", 0.5, 0.18, 0.4, 0.13, 10, food, 0.06, 0.12, 5)],
                    texts=[("fein", 0.5, 0.875, 0.6, 0.08, "#FFFFFF"), ("carreau", 0.5, 0.79, 0.65, 0.07, "#FFFFFF"),
                           (txt, 0.5, 0.5, 0.92, 0.1, "#FFFFFF")]))
    pr_box("FC_Nussknacker", 0.08, 0.018, 0.165, "#3A1E10",
           dict(base="#3A1E10", ops=[("rect", 0, 0, 1, 0.22, "#C8102E"), ("rect", 0.15, 0.72, 0.85, 0.95, "#D0021B"),
                                     ("blobs", 0.5, 0.42, 0.35, 0.12, 6, ["#A8662A"], 0.09, 0.13, 6)],
                texts=[("fein", 0.5, 0.875, 0.6, 0.08, "#FFFFFF"), ("carreau", 0.5, 0.79, 0.65, 0.07, "#FFFFFF"),
                       ("NUSS", 0.5, 0.11, 0.85, 0.14, "#D9A441")]))
    pr_box("FC_Bubble", 0.09, 0.015, 0.16, "#9CC7EA",
           dict(base="#9CC7EA", ops=[("blobs", 0.5, 0.5, 0.5, 0.5, 18, ["#FFFFFF"], 0.04, 0.1, 7),
                                     ("rect", 0.15, 0.72, 0.85, 0.95, "#D0021B"), ("rect", 0.15, 0.08, 0.85, 0.3, "#5A2D14"),
                                     ("blobs", 0.5, 0.19, 0.3, 0.08, 8, ["#3A1E10"], 0.03, 0.05, 8)],
                texts=[("fein", 0.5, 0.875, 0.6, 0.08, "#FFFFFF"), ("Bubble", 0.5, 0.5, 0.85, 0.14, "#3A1E10")]))
    pr_box("Viola_Alpenmilch", 0.085, 0.012, 0.18, "#8E6BB5",
           dict(base="#8E6BB5", ops=[("poly", [(0, 0.85), (0.3, 0.97), (0.5, 0.88), (0.7, 1), (1, 0.86), (1, 1), (0, 1)], "#FFFFFF"),
                                     ("ell", 0.5, 0.25, 0.3, 0.1, "#FFFFFF"), ("circ", 0.42, 0.25, 0.08, "#8E6BB5"),
                                     ("circ", 0.6, 0.27, 0.06, "#8E6BB5")],
                texts=[("Viola", 0.5, 0.6, 0.85, 0.14, "#FFFFFF")]))
    for nm, col in (("Alpenmilch", "#6CC4E6"), ("Marzipan", "#C8102E"), ("VollNuss", "#1E5B2A")):
        pr_box(f"ReiterSport_{nm}", 0.095, 0.018, 0.095, col,
               dict(base=col, ops=[("rect", 0.1, 0.62, 0.9, 0.9, "#FFFFFF"), ("rect", 0.55, 0.12, 0.9, 0.42, "#5A2D14")],
                    texts=[("Reiter", 0.5, 0.82, 0.75, 0.12, "#C8102E"), ("Sport", 0.5, 0.7, 0.75, 0.12, "#C8102E")]))
    pr_box("Bellacor_Nuss", 0.08, 0.015, 0.17, "#FFFFFF",
           dict(base="#FFFFFF", ops=[("rect", 0, 0, 1, 0.45, "#2E6B3A"), ("poly", [(0.35, 0.82), (0.4, 0.92), (0.5, 0.85), (0.6, 0.92), (0.65, 0.82)], "#D9A441"),
                                     ("circ", 0.7, 0.2, 0.18, "#A8662A")],
                texts=[("Bellacor", 0.5, 0.74, 0.85, 0.1, "#C8102E"), ("Edel-Herbe", 0.5, 0.58, 0.9, 0.07, "#222222")]))
    pr_box("Fairwelt_Bitter", 0.08, 0.012, 0.165, "#8A4B20",
           dict(base="#8A4B20", ops=[("rect", 0.08, 0.35, 0.92, 0.75, "#3A1E10"), ("circ", 0.5, 0.15, 0.22, "#3BA34A")],
                texts=[("BITTER-", 0.5, 0.63, 0.8, 0.09, "#FFFFFF"), ("SCHOKOLADE", 0.5, 0.48, 0.84, 0.07, "#FFFFFF")]))
    pr_pillow("Twex_6er", 0.18, 0.05, 0.14, "#E3A92B",
              dict(base="#E3A92B", ops=[("rect", 0.12, 0.2, 0.62, 0.38, "#8A4B20"), ("rect", 0.15, 0.42, 0.65, 0.58, "#8A4B20"),
                                        ("circ", 0.82, 0.72, 0.22, "#C8102E")],
                   texts=[("TWEX", 0.4, 0.78, 0.5, 0.28, "#C8102E"), ("6+1", 0.82, 0.72, 0.2, 0.2, "#FFFFFF")]))
    pr_pillow("Snackers_10er", 0.26, 0.05, 0.12, "#3A1E10",
              dict(base="#3A1E10", ops=[("rect", 0.1, 0.35, 0.9, 0.75, "#FFFFFF"), ("rect", 0.12, 0.38, 0.88, 0.72, "#3A1E10")],
                   texts=[("SNACKERS", 0.5, 0.55, 0.72, 0.3, "#1F4F9E")]))
    pr_box("Kindle_Schoko", 0.20, 0.02, 0.095, "#FFFFFF",
           dict(base="#FFFFFF", ops=[("rect", 0, 0, 1, 0.45, "#F28C00"), ("circ", 0.82, 0.6, 0.25, "#FBE3D2"),
                                     ("ell", 0.82, 0.78, 0.09, 0.1, "#7A4A2A")],
                texts=[("kindle", 0.38, 0.7, 0.55, 0.35, "#111111"), ("Schokolade", 0.4, 0.22, 0.7, 0.25, "#FFFFFF")]))
    pr_box("JD_Grosso_Pralinen", 0.30, 0.04, 0.20, "#141414",
           dict(base="#141414", ops=[("rect", 0.03, 0.04, 0.97, 0.96, "#D9A441"), ("rect", 0.05, 0.07, 0.95, 0.93, "#141414"),
                                     ("rect", 0.12, 0.12, 0.88, 0.68, "#2A2A2A")] +
                    [("circ", 0.2 + 0.12 * i, 0.22 + 0.2 * j, 0.07, ("#5A2D14", "#F2EBD3", "#D9A441")[(i + j) % 3]) for i in range(6) for j in range(3)],
                texts=[("JD GROSSO", 0.5, 0.82, 0.6, 0.12, "#D9A441")]))
    for nm, col in (("FC_Alpenmilch", "#1C4E9A"), ("FC_Haselnuss", "#3D8B2F"), ("FC_Zartbitter", "#7A1420"), ("FC_Nussknacker", "#3A1E10"),
                    ("FC_Bubble", "#9CC7EA"), ("Viola_Alpenmilch", "#8E6BB5"), ("Bellacor_Nuss", "#2E6B3A"), ("Fairwelt_Bitter", "#8A4B20"),
                    ("ReiterSport_Alpenmilch", "#6CC4E6"), ("ReiterSport_Marzipan", "#C8102E"), ("ReiterSport_VollNuss", "#1E5B2A")):
        choco_tray("ChocoTray_" + nm, col)
    # ---- Kekse, Fruchtgummi
    pr_box("Sonday_Butterkeks", 0.12, 0.06, 0.19, "#FFD400",
           dict(base="#FFD400", ops=[("rect", 0, 0.72, 1, 1, "#1F4F9E"), ("rect", 0.15, 0.76, 0.85, 0.94, "#C8102E"),
                                     ("rect", 0.12, 0.15, 0.62, 0.45, "#E6B35A"), ("rect", 0.38, 0.22, 0.88, 0.52, "#E6B35A")],
                texts=[("Sonday", 0.5, 0.85, 0.65, 0.14, "#FFFFFF"), ("Butterkeks", 0.5, 0.62, 0.9, 0.1, "#1F4F9E")]))
    for nm, col in (("Himbeer", "#C8102E"), ("Kirsche", "#7A1420"), ("Orange", "#F28C00")):
        pr_box(f"Sonday_SoftCake_{nm}", 0.23, 0.06, 0.16, "#FFFFFF",
               dict(base="#FFFFFF", ops=[("blobs", 0.5, 0.5, 0.5, 0.5, 30, ["#F28C00", "#3BA34A", "#1F6FC0", "#FFD400", "#C8102E"], 0.01, 0.025, 9),
                                         ("rect", 0.06, 0.08, 0.94, 0.92, "#FFFFFF"), ("rect", 0.08, 0.72, 0.32, 0.9, "#C8102E"),
                                         ("circ", 0.72, 0.38, 0.28, "#E6B35A"), ("circ", 0.72, 0.4, 0.22, "#3A1E10")],
                    texts=[("Sonday", 0.2, 0.81, 0.22, 0.12, "#FFFFFF"), ("Soft Cake", 0.32, 0.55, 0.45, 0.16, "#1F6FC0"),
                           (nm, 0.32, 0.3, 0.42, 0.14, col)]))
    pr_cyl("Sonday_Doppelkeks", 0.06, 0.24, pmat("#E8431B", 0.3),
           dict(base="#E8431B", ops=[("rect", 0.38, 0.85, 0.62, 0.97, "#C8102E"), ("circ", 0.5, 0.2, 0.12, "#FBE3D2"),
                                     ("ell", 0.5, 0.26, 0.08, 0.06, "#FFD200")],
                texts=[("Doppelkeks", 0.5, 0.62, 0.42, 0.16, "#FFD200"), ("Rolle", 0.5, 0.44, 0.3, 0.12, "#FFD200")]),
           label_z=(0.02, 0.98), top="#3A1E10")
    pr_pillow("Sonday_Cookies", 0.20, 0.05, 0.18, "#1E2F5C",
              dict(base="#1E2F5C", ops=[("circ", 0.3, 0.35, 0.22, "#C6873E"), ("circ", 0.68, 0.3, 0.2, "#C6873E"),
                                        ("blobs", 0.3, 0.35, 0.12, 0.12, 6, ["#3A1E10"], 0.02, 0.03, 4),
                                        ("blobs", 0.68, 0.3, 0.1, 0.1, 6, ["#3A1E10"], 0.02, 0.03, 5)],
                   texts=[("Sonday", 0.5, 0.82, 0.6, 0.14, "#FFFFFF"), ("Cookies", 0.5, 0.66, 0.7, 0.12, "#FFD200")]))
    pr_box("Sonday_Neapolitaner", 0.15, 0.09, 0.06, "#F6D7DF",
           dict(base="#F6D7DF", ops=[("rect", 0.55, 0.15, 0.95, 0.3, "#A8662A"), ("rect", 0.55, 0.42, 0.95, 0.57, "#A8662A"),
                                     ("rect", 0.55, 0.69, 0.95, 0.84, "#A8662A")],
                texts=[("Neapolitaner", 0.28, 0.5, 0.5, 0.3, "#7A4A2A")]))
    pr_box("MisterChock_Kuesse", 0.27, 0.18, 0.06, "#FFFFFF",
           dict(base="#FFFFFF", ops=[("rect", 0.04, 0.06, 0.82, 0.74, "#E8E8E8")] +
                [("circ", 0.12 + 0.13 * i, 0.17 + 0.18 * j, 0.075, "#3A1E10") for i in range(6) for j in range(3)][:12] +
                [("circ", 0.91, 0.4, 0.07, "#3BA34A")],
                texts=[("SCHOKO KÜSSE", 0.45, 0.87, 0.8, 0.16, "#C8102E"), ("12x", 0.91, 0.4, 0.1, 0.08, "#FFFFFF")]),
           face="top", edge=dict(texts=[("SCHOKO KÜSSE", 0.5, 0.5, 0.85, 0.5, "#C8102E")]))
    pr_pillow("MisterChock_Toffee", 0.14, 0.04, 0.20, "#F07D1A",
              dict(base="#F07D1A", ops=[("rect", 0, 0.78, 1, 1, "#C8102E"), ("rect", 0.15, 0.12, 0.35, 0.28, "#8A4B20"),
                                        ("rect", 0.45, 0.15, 0.65, 0.31, "#8A4B20"), ("circ", 0.75, 0.2, 0.08, "#A8662A")],
                   texts=[("Toffee", 0.5, 0.6, 0.8, 0.14, "#5A2D14"), ("& Nuts", 0.5, 0.45, 0.7, 0.12, "#5A2D14")]))
    BEARS = ["#D8232A", "#FFD400", "#3BA34A", "#F28C00", "#FFFFFF"]
    pr_pillow("Zuckerland_Baerchen", 0.15, 0.04, 0.22, "#FFE14D",
              dict(base="#FFE14D", ops=[("ell", 0.5, 0.82, 0.35, 0.1, "#3A9A2F"), ("ell", 0.5, 0.3, 0.38, 0.2, "#F6F0D0"),
                                        ("blobs", 0.5, 0.3, 0.32, 0.16, 16, BEARS, 0.05, 0.08, 11)],
                   texts=[("Zuckerland", 0.5, 0.82, 0.62, 0.1, "#FFE14D"), ("GUMMIBÄRCHEN", 0.5, 0.62, 0.9, 0.1, "#3A9A2F")]))
    pr_pillow("Zuckerland_MegaBaer", 0.25, 0.07, 0.33, "#F28C00",
              dict(base="#F28C00", ops=[("ell", 0.5, 0.86, 0.3, 0.07, "#3A9A2F"), ("blobs", 0.5, 0.3, 0.42, 0.22, 30, BEARS, 0.04, 0.07, 12)],
                   texts=[("Zuckerland", 0.5, 0.86, 0.5, 0.07, "#FFE14D"), ("MEGA BÄR", 0.5, 0.66, 0.85, 0.14, "#FFFFFF")]))
    pr_pillow("Haribraun_Goldbaerchen", 0.15, 0.04, 0.22, "#F8C21C",
              dict(base="#F8C21C", ops=[("circ", 0.72, 0.32, 0.22, "#FFD400"), ("circ", 0.72, 0.48, 0.12, "#FFD400"),
                                        ("poly", [(0.62, 0.38), (0.82, 0.38), (0.72, 0.42)], "#C8102E")],
                   texts=[("HARIBRAUN", 0.5, 0.84, 0.9, 0.12, "#C8102E"), ("Goldbärchen", 0.45, 0.64, 0.85, 0.11, "#C8102E")]))
    for nm, col in (("Orange", "#F28C00"), ("Zitrone", "#FFD400"), ("Erdbeere", "#D8232A")):
        pr_box(f"Frutt_{nm}", 0.13, 0.02, 0.022, col, dict(base=col, texts=[("Frutt", 0.3, 0.5, 0.4, 0.7, "#FFFFFF")]))
    # ---- Salzig
    def chips_lab(col, txt, txt2=None, pic="#F2C14E", extra=()):
        ops = [("circ", 0.3, 0.86, 0.1, "#FFD200"), ("rays", 0.3, 0.86, 12, 0.3, "#FFE680"), ("rect", 0, 0.76, 1, 0.78, col),
               ("ell", 0.5, 0.18, 0.42, 0.14, pic), ("wave", 0.2, 0.03, 4, 0.03, "#E2A93A"), ("wave", 0.13, 0.03, 3, 0.03, "#E2A93A")] + list(extra)
        texts = [("Snacky Day", 0.6, 0.86, 0.6, 0.1, "#FFFFFF"), (txt, 0.5, 0.58, 0.85, 0.16, "#FFD200")]
        if txt2:
            texts.append((txt2, 0.5, 0.42, 0.8, 0.1, "#FFFFFF"))
        return dict(base=col, ops=ops, texts=texts)
    for nm, col in (("Paprika", "#D52B1E"), ("Salz", "#1F4F9E"), ("Crinkel", "#2E7D32")):
        pr_pillow(f"SnackyDay_Chips_{nm}", 0.23, 0.08, 0.33, col,
                  chips_lab(col, "CHIPS", nm, extra=[("ell", 0.8, 0.28, 0.08, 0.06, "#C8102E")] if nm == "Paprika" else []))
    for nm, col in (("SweetChili", "#6E1A2A"), ("SaltVinegar", "#1E2F5C")):
        pr_pillow(f"SnackyDay_Kessel_{nm}", 0.20, 0.07, 0.29, col,
                  chips_lab(col, "KESSEL CHIPS", "Sweet Chili" if nm == "SweetChili" else "Salt & Vinegar", extra=[("ell", 0.5, 0.3, 0.2, 0.1, "#E8B24A")]))
    for nm, col in (("Original", "#D52B1E"), ("SourCream", "#4CAF50"), ("Paprika", "#F28C00")):
        pr_bottle(f"SnackyDay_Stapel_{nm}", 0.075, 0.075, 0.22, BOT_ROUND, pmat(col, 0.35),
                  dict(base=col, ops=[("circ", 0.5, 0.88, 0.08, "#FFD200")],
                       texts=[("Snacky Day", 0.5, 0.78, 0.4, 0.07, "#FFFFFF"), ("ORIGINAL" if nm == "Original" else nm.upper(), 0.5, 0.45, 0.42, 0.12, "#FFFFFF")]),
                  label_z=(0.03, 0.97), cap=(0.039, 0.012, col))
    for nm, col in (("Original", "#C8102E"), ("SourCream", "#2E8B3A")):
        pr_bottle(f"Prangles_{nm}", 0.075, 0.075, 0.24, BOT_ROUND, pmat(col, 0.35),
                  dict(base=col, ops=[("circ", 0.5, 0.55, 0.22, "#FFFFFF"), ("ell", 0.5, 0.5, 0.06, 0.03, "#111111"),
                                      ("circ", 0.47, 0.6, 0.025, "#111111"), ("circ", 0.53, 0.6, 0.025, "#111111")],
                       texts=[("Prangles", 0.5, 0.82, 0.42, 0.1, "#FFFFFF"), ("Original" if nm == "Original" else "Sour Cream", 0.5, 0.25, 0.4, 0.07, "#FFFFFF")]),
                  label_z=(0.03, 0.97), cap=(0.039, 0.012, "#C8CCD0"))
    pr_pillow("Crunchies_Paprika", 0.22, 0.08, 0.32, "#D52B1E",
              dict(base="#D52B1E", ops=[("poly", [(0, 0.28), (1, 0.42), (1, 0.55), (0, 0.4)], "#2E7D32"), ("rect", 0.05, 0.86, 0.22, 0.95, "#8A0E0E"),
                                        ("ell", 0.5, 0.15, 0.4, 0.12, "#F2C14E"), ("ell", 0.82, 0.2, 0.08, 0.07, "#C8102E")],
                   texts=[("Crunchies", 0.5, 0.68, 0.9, 0.16, "#FFFFFF"), ("Paprika", 0.5, 0.41, 0.5, 0.08, "#FFFFFF")]))
    pr_pillow("Loranz_Saltlitts", 0.18, 0.06, 0.34, "#E8431B",
              dict(base="#E8431B", ops=[("rect", 0, 0.8, 1, 1, "#FFD200")] + [("seg", (0.1 + 0.08 * i, 0.05), (0.3 + 0.08 * i, 0.55), 0.012, "#C68A3E") for i in range(9)],
                   texts=[("Saltlitts", 0.5, 0.68, 0.9, 0.12, "#FFFFFF"), ("Sticks", 0.5, 0.9, 0.6, 0.1, "#E8431B")]))
    pr_pillow("SnackyDay_Popcorn", 0.20, 0.07, 0.30, "#1F5FB0",
              dict(base="#1F5FB0", ops=[("blobs", 0.5, 0.15, 0.4, 0.12, 25, ["#E8B860", "#F6E7A8"], 0.03, 0.05, 13)],
                   texts=[("POPCORN", 0.5, 0.58, 0.9, 0.18, "#FFFFFF"), ("Toffee", 0.5, 0.38, 0.5, 0.1, "#FFFFFF"),
                          ("Snacky Day", 0.5, 0.86, 0.7, 0.08, "#FFFFFF")]))
    for nm, extra, txt in (("HonigSalz", [], "Cashew Erdnuss Mix"), ("HotChili", [("rect", 0, 0, 1, 0.16, "#C8102E")], "Hot Chili Mix"),
                           ("Studentenfutter", [("blobs", 0.5, 0.32, 0.25, 0.1, 8, ["#3A1E10"], 0.02, 0.03, 14)], "Studentenfutter")):
        pr_pouch(f"Alesta_{nm}", 0.15, 0.05, 0.22, "#4A9BD8",
                 dict(base="#4A9BD8", ops=[("rect", 0, 0.8, 1, 0.95, "#C8102E"), ("ell", 0.5, 0.3, 0.32, 0.12, "#FFFFFF"),
                                           ("blobs", 0.5, 0.33, 0.26, 0.09, 14, ["#E3B672", "#C6873E"], 0.03, 0.05, 15)] + extra,
                      texts=[("ALESTA", 0.5, 0.875, 0.7, 0.12, "#FFFFFF"), (txt, 0.5, 0.62, 0.92, 0.09, "#5A2D14")]))
    pr_box("SnackyDay_Cracks", 0.18, 0.06, 0.20, "#FFD400",
           dict(base="#FFD400", ops=[("rect", 0.15 + 0.25 * i, 0.12 + 0.2 * j, 0.33 + 0.25 * i, 0.27 + 0.2 * j, "#E3A85A") for i in range(3) for j in range(2)],
                texts=[("Snacky Day", 0.5, 0.86, 0.8, 0.1, "#D52B1E"), ("Cracks", 0.5, 0.68, 0.7, 0.14, "#D52B1E")]))
    umkarton("Karton_Chips", "#D52B1E", "CHIPS", "#FFFFFF", h=0.30)
    umkarton("Karton_Crunchies", "#D52B1E", "Crunchies", "#FFFFFF", h=0.30)
    umkarton("Karton_Saltlitts", "#E8431B", "Saltlitts", "#FFFFFF", h=0.30)
    umkarton("Umkarton_FC", "#1C4E9A", "fein carreau", "#FFFFFF")
    umkarton("Umkarton_Riegel", "#3A1E10", "Riegel", "#FFFFFF")
    umkarton("Umkarton_Viola", "#8E6BB5", "Viola", "#FFFFFF")
    umkarton("Umkarton_Kekse", "#FFD400", "Sonday", "#C8102E")
    umkarton("Umkarton_Kuesse", "#FFFFFF", "Schokoküsse", "#C8102E")
    umkarton("Umkarton_Fruchtgummi", "#3A9A2F", "Zuckerland", "#FFE14D")
    pr_tray("Tray_Toffee", 0.30, 0.26, 0.08, "#F07D1A", sign=("Toffee", "#FFFFFF", "#C8102E"))
    # ---- Kassenware
    pr_box("Xtra_3er", 0.08, 0.02, 0.13, "#1F6FC0",
           dict(base="#1F6FC0", ops=[("grad", "#FFFFFF", "#1F6FC0"), ("poly", [(0.1, 0.15), (0.9, 0.3), (0.9, 0.42), (0.1, 0.27)], "#D52B1E")],
                texts=[("Xtra", 0.5, 0.7, 0.8, 0.2, "#FFFFFF"), ("3 PACK", 0.5, 0.28, 0.6, 0.08, "#FFFFFF")]))
    pr_cyl("Xtra_Dose", 0.07, 0.09, pmat("#FFFFFF", 0.35),
           dict(base="#FFFFFF", texts=[("Xtra", 0.5, 0.62, 0.3, 0.25, "#1F6FC0"), ("Professional", 0.5, 0.32, 0.45, 0.14, "#1F6FC0")]),
           label_z=(0.05, 0.85), top="#C8CCD0")
    pr_box("Orbito", 0.07, 0.02, 0.09, "#2E8B3A", dict(base="#2E8B3A", texts=[("Orbito", 0.5, 0.55, 0.85, 0.2, "#FFFFFF")]))
    for nm, col, tc in (("Twex", "#E3A92B", "#C8102E"), ("Snackers", "#3A1E10", "#1F4F9E"), ("Kindle", "#F28C00", "#111111")):
        pr_box(f"Riegel_{nm}", 0.13, 0.025, 0.03, col, dict(base=col, texts=[(nm.upper(), 0.5, 0.5, 0.7, 0.6, tc)]))
    pr_egg("Ueberraschungsei")
    for nm, col in (("Gruen", "#1E5B2A"), ("Braun", "#5A2A0C"), ("Klar", "#E8EEF0")):
        pr_bottle(f"Kurzer_{nm}", 0.022, 0.022, 0.08, [(1.0, 0.0), (1.0, 0.68), (0.42, 0.88), (0.38, 1.0)], pmat(col, 0.1, 0.0 if nm != "Klar" else 0.8),
                  dict(base="#FFFFFF", ops=[("rect", 0, 0.3, 1, 0.7, col)]), label_z=(0.25, 0.65), cap=(0.007, 0.015, "#C9A44A"), seg=8)
    for nm in ("AA", "AAA"):
        pr_box(f"Powercell_{nm}", 0.10, 0.02, 0.16, "#111111",
               dict(base="#111111", ops=[("rect", 0, 0.72, 1, 0.88, "#FFD200")] + [("rect", 0.12 + 0.2 * i, 0.1, 0.28 + 0.2 * i, 0.62, "#C8CCD0") for i in range(4)] +
                    [("rect", 0.12 + 0.2 * i, 0.55, 0.28 + 0.2 * i, 0.62, "#D9A441") for i in range(4)],
                    texts=[("POWERCELL", 0.5, 0.8, 0.9, 0.12, "#111111"), (nm, 0.5, 0.94, 0.4, 0.08, "#FFFFFF")]))
    pr_box("Feuerzeuge", 0.10, 0.02, 0.14, "#D8E4EA",
           dict(base="#D8E4EA", ops=[("rect", 0.08 + 0.17 * i, 0.08, 0.2 + 0.17 * i, 0.8, c) for i, c in enumerate(("#D52B1E", "#1F4F9E", "#3BA34A", "#FFD200", "#F28C00"))]))
    pr_tray("Karton_Riegel", 0.20, 0.15, 0.08, "#B0855A")
    pr_tray("Karton_Ei", 0.30, 0.20, 0.05, "#F28C00", sign=(None, None, "#D52B1E"))
    pr_tray("Karton_Kurze", 0.12, 0.10, 0.10, "#B0855A")
    umkarton("Umkarton_Xtra", "#1F6FC0", "Xtra", "#FFFFFF", w=0.30, d=0.25, h=0.2)
    umkarton("Umkarton_Kasse", "#D52B1E", "SPARFIX", "#FFFFFF")
    pr_gumrack()

CT = lambda nm: S(nm, "tray", tray="ChocoTray_" + nm, reps=1, ny_max=10)
LEAN = dict(lean=12)
SWEETS_W_PLAN = [   # Gondel 05 West: Schokolade
    (4, 1, 3, [S("JD_Grosso_Pralinen")]), (4, 4, 6, [CT("Bellacor_Nuss"), CT("Fairwelt_Bitter")]),
    (4, 7, 9, [CT("ReiterSport_Alpenmilch"), CT("ReiterSport_Marzipan"), CT("ReiterSport_VollNuss")]), (4, 10, 11, [S("Kindle_Schoko", rows=8)]),
    (3, 1, 3, [CT("FC_Alpenmilch"), CT("FC_Haselnuss")]), (3, 4, 6, [CT("FC_Zartbitter"), CT("FC_Nussknacker")]),
    (3, 7, 9, [CT("FC_Bubble")]), (3, 10, 11, [CT("Viola_Alpenmilch")]),
    (2, 1, 3, [CT("FC_Alpenmilch")]), (2, 4, 6, [CT("FC_Haselnuss")]), (2, 7, 9, [CT("Viola_Alpenmilch")]), (2, 10, 11, [S("Twex_6er", stack=2)]),
    (1, 1, 3, [S("Twex_6er", stack=2)]), (1, 4, 6, [S("Snackers_10er", stack=2)]), (1, 7, 9, [S("Kindle_Schoko", rows=8)]), (1, 10, 11, [S("JD_Grosso_Pralinen")]),
    (0, 1, 3, [S("Umkarton_FC")]), (0, 4, 6, [S("Umkarton_Riegel")]), (0, 7, 9, [S("Umkarton_Viola")]),
]
SWEETS_E_PLAN = [   # Gondel 05 Ost: Kekse, Fruchtgummi
    (4, 1, 3, [S("Sonday_Doppelkeks", "roll", stack=3)]), (4, 4, 6, [S("Sonday_Cookies", "lean", lean=5)]),
    (4, 7, 9, [S("Frutt_Orange", stack=3, rows=6), S("Frutt_Zitrone", stack=3, rows=6), S("Frutt_Erdbeere", stack=3, rows=6)]),
    (4, 10, 11, [S("MisterChock_Toffee", "lean", lean=5)]),
    (3, 1, 3, [S("Sonday_Butterkeks")]), (3, 4, 6, [S("Sonday_SoftCake_Himbeer"), S("Sonday_SoftCake_Kirsche"), S("Sonday_SoftCake_Orange")]),
    (3, 7, 9, [S("Zuckerland_Baerchen", "lean", lean=5)]), (3, 10, 11, [S("Haribraun_Goldbaerchen", "lean", lean=5)]),
    (2, 1, 3, [S("Sonday_Neapolitaner", stack=3)]), (2, 4, 6, [S("MisterChock_Kuesse", stack=3)]),
    (2, 7, 9, [S("Zuckerland_Baerchen", "lean", lean=5)]), (2, 10, 11, [S("Haribraun_Goldbaerchen", "lean", lean=5)]),
    (1, 1, 3, [S("MisterChock_Kuesse", stack=2)]), (1, 4, 6, [S("Sonday_Butterkeks")]), (1, 7, 9, [S("Zuckerland_MegaBaer", "lean", lean=15)]),
    (1, 10, 11, [S("MisterChock_Toffee", "tray", tray="Tray_Toffee", reps=1)]),
    (0, 1, 3, [S("Umkarton_Kekse")]), (0, 4, 6, [S("Umkarton_Kuesse")]), (0, 7, 9, [S("Zuckerland_MegaBaer", "lean", lean=15)]),
    (0, 10, 11, [S("Umkarton_Fruchtgummi")]),
]
SNACKS_PLAN = [     # Gondel 06 West: Salzig
    (4, 1, 3, [S("Alesta_HonigSalz"), S("Alesta_HotChili"), S("Alesta_Studentenfutter")]), (4, 4, 6, [S("SnackyDay_Popcorn", "lean", lean=8)]),
    (4, 7, 9, [S("SnackyDay_Cracks")]), (4, 10, 11, [S("Loranz_Saltlitts", "lean", lean=8)]),
    (3, 1, 3, [S("SnackyDay_Stapel_Original"), S("SnackyDay_Stapel_SourCream"), S("SnackyDay_Stapel_Paprika")]),
    (3, 4, 6, [S("Prangles_Original"), S("Prangles_SourCream")]),
    (3, 7, 9, [S("SnackyDay_Kessel_SweetChili", "lean", lean=8), S("SnackyDay_Kessel_SaltVinegar", "lean", lean=8)]),
    (3, 10, 11, [S("Alesta_HonigSalz"), S("Alesta_HotChili")]),
    (2, 1, 3, [S("SnackyDay_Chips_Paprika", "lean", **LEAN)]), (2, 4, 6, [S("SnackyDay_Chips_Salz", "lean", **LEAN)]),
    (2, 7, 9, [S("Crunchies_Paprika", "lean", **LEAN)]), (2, 10, 11, [S("SnackyDay_Chips_Crinkel", "lean", **LEAN)]),
    (1, 1, 3, [S("SnackyDay_Chips_Paprika", "lean", **LEAN)]), (1, 4, 6, [S("SnackyDay_Chips_Salz", "lean", **LEAN)]),
    (1, 7, 9, [S("Crunchies_Paprika", "lean", **LEAN)]), (1, 10, 11, [S("Loranz_Saltlitts", "lean", lean=15)]),
    (0, 1, 3, [S("Karton_Chips")]), (0, 4, 6, [S("Karton_Chips")]), (0, 7, 9, [S("Karton_Crunchies")]), (0, 10, 11, [S("Karton_Saltlitts")]),
]
KASSE_PLAN = [      # Wandregal hinter den Kassen, Module ab x 36.5 (Boden 5 = 1.67 m; Spirituosen folgen in build_drinks)
    (5, 1, 1, [S("Kurzer_Gruen", "tray", tray="Karton_Kurze", reps=2)]), (5, 2, 2, [S("Kurzer_Braun", "tray", tray="Karton_Kurze", reps=2)]),
    (5, 3, 3, [S("Kurzer_Klar", "tray", tray="Karton_Kurze", reps=2)]),
    (4, 1, 1, [S("Xtra_Dose")]), (4, 3, 3, [S("Orbito", stack=2, rows=6)]),
    (4, 4, 4, [S("Ueberraschungsei", "tray", tray="Karton_Ei", reps=1)]),
    (4, 5, 5, [S("Riegel_Twex", "tray", tray="Karton_Riegel")]), (4, 6, 6, [S("Riegel_Snackers", "tray", tray="Karton_Riegel")]),
    (3, 1, 1, [S("Powercell_AA", "hook", n=4, z=0.26)]), (3, 2, 2, [S("Powercell_AAA", "hook", n=4, z=0.26)]),
    (3, 3, 3, [S("Feuerzeuge", "hook", n=4, z=0.24)]), (3, 4, 4, [S("Riegel_Kindle", "tray", tray="Karton_Riegel")]),
    (3, 5, 5, [CT("FC_Alpenmilch")]), (3, 6, 6, [CT("Viola_Alpenmilch")]),
    (2, 1, 2, [S("Kurzer_Gruen", "tray", tray="Karton_Kurze", reps=2), S("Kurzer_Braun", "tray", tray="Karton_Kurze", reps=2)]),
    (2, 3, 3, [S("Umkarton_Xtra")]), (2, 4, 4, [S("Twex_6er", stack=2)]), (2, 5, 5, [S("Snackers_10er", stack=2)]),
    (2, 6, 6, [S("Zuckerland_Baerchen", "lean", lean=5)]),
    (1, 1, 6, [S("Umkarton_Kasse")]), (0, 1, 6, [S("Umkarton_Kasse")]),
]

KASSE_LV = {5: 3, 4: 2, 3: 1, 2: 0}         # alter Wandregal-Boden -> Kassenregal-Boden (Umkartons unten entfallen)

def rack_plan(r):
    """Kassenregal r (1-5) bekommt die Ware von Modul r des alten Kassen-Wandregals."""
    return [(KASSE_LV[k], 1, 1, sorts) for (k, m0, m1, sorts) in KASSE_PLAN if k in KASSE_LV and m0 <= r <= m1]

def build_sweets_snacks():
    """Grundriss v4: Suesswaren G1 S (Module 1-5 Schokolade, 6-10 Kekse/Fruchtgummi), Salzig G1 N, Kassenregale."""
    n = GONDOLAS["G1"][2]
    for side in (-1, 1):
        clear_goods("G1", range(1, n + 1), side)
    if "RM_Peg" not in RM_TPL:
        pr_peg_mesh()
    build_sweets_products()
    C = COLL["SWEETS_SNACKS"]; x0 = GONDOLAS["G1"][0]
    sweets = remap_plan(SWEETS_W_PLAN, 11, n // 2) + remap_plan(SWEETS_E_PLAN, 11, n - n // 2, offset=n // 2)
    fill_plan(C, gframe("G1", -1), x0, G_LEN, sweets, 0.85, 3, 505, full_every=2)
    fill_plan(C, gframe("G1", 1), x0, G_LEN, remap_plan(SNACKS_PLAN, 11, n), 0.85, 3, 606, full_every=2)
    rnd = random.Random(99)
    for i, y in enumerate(CHK_Y):                   # Kassenregale + Kaugummi-Staender obendrauf
        yr = y - 2.3
        fill_plan(C, rackframe(yr), CHK_X0, G_LEN, rack_plan(i + 1), 0.85, 3, 707 + i, full_every=2, room=ROOM_CR)
        place_gumrack(C, Tr(CHK_X0 + G_LEN / 2, yr, 1.40) @ Rz(180), rnd,
                      ["Xtra_3er", "Orbito", "Riegel_Snackers", "Riegel_Twex"])
    n, tris, bad = dept_stats("SWEETS_SNACKS")
    print(f"Suesses & Snacks: {n} Objekte, {tris} Dreiecke, nicht verlinkt: {bad or 'keine'}")

# =============================================================== GETRAENKE
# Nach Anleitung "blender-produkte-getraenke": Gondel 06 O, 07 W, 07 O, Paletten x 36.5, Sekt-Display.
PET_DIMS = {"1.5": (0.0944, 0.317), "1.0": (0.08, 0.28), "0.5": (0.065, 0.21)}
CAN_DIMS = {"0.33": (0.0666, 0.1152), "0.5": (0.0666, 0.168), "slim": (0.0534, 0.134)}
PROF_PET = [(0.85, 0.0), (1.0, 0.05), (1.0, 0.7), (0.82, 0.82), (0.36, 0.93), (0.32, 1.0)]
PROF_CAN = [(0.85, 0.0), (0.95, 0.01), (1.0, 0.045), (1.0, 0.9), (0.81, 0.97), (0.81, 1.0)]
PROF_NRW = [(0.9, 0.0), (1.0, 0.02), (1.0, 0.55), (0.9, 0.62), (0.42, 0.78), (0.37, 0.94), (0.4, 0.97), (0.38, 1.0)]
PROF_EURO = [(0.9, 0.0), (1.0, 0.02), (1.0, 0.6), (0.86, 0.7), (0.42, 0.85), (0.38, 0.97), (0.4, 1.0)]
PROF_WINE = [(0.9, 0.0), (1.0, 0.02), (1.0, 0.62), (0.9, 0.68), (0.42, 0.77), (0.38, 1.0)]
PROF_SEKT = [(0.9, 0.0), (1.0, 0.02), (1.0, 0.55), (0.85, 0.65), (0.38, 0.82), (0.34, 0.97), (0.38, 1.0)]
PROF_SPIRIT = [(0.95, 0.0), (1.0, 0.02), (1.0, 0.76), (0.82, 0.83), (0.32, 0.9), (0.3, 1.0)]

def glass(hx, trans=0.0):
    named = {"#2F5A2A": "Glass_Green", "#5A3212": "Glass_Brown"}
    if hx in named and not trans:
        return M[named[hx]]
    if hx == "#E8EEF0" and trans >= 0.9:
        return M["Glass_Clear"]
    return pmat(hx, 0.08, trans)

def liq(hx):
    return pmat(hx, 0.1, 0.8)

def pr_pet(name, kind, pet, liquid_hex, cap_hex, lab):
    dia, h = PET_DIMS[kind]
    capH = 0.018
    def petaloid(mb, lod, top):
        if lod:
            return
        for k in range(5):
            a = 2 * math.pi * k / 5
            mb.cyl_m(dia * 0.11, 0.012, Tr(dia * 0.3 * math.sin(a), -dia * 0.3 * math.cos(a), 0.004), pet, seg=3)
    pr_bottle(name, dia, dia, h - capH, PROF_PET, pet, lab, label_z=(0.45, 0.75), cap=(0.015, capH, cap_hex),
              liquid=liq(liquid_hex) if liquid_hex else None, extra=petaloid)

def pr_drinkcan(name, kind, lab):
    dia, h = CAN_DIMS[kind]
    def tab(mb, lod, top):
        if lod:
            return
        mb.box((0.012, 0.02, 0.001), (0, -0.008, top + 0.0005), rm_mat("#C8CCD0", 0.3, 1.0))
    pr_bottle(name, dia, dia, h, PROF_CAN, rm_mat("#C8CCD0", 0.3, 1.0), lab, label_z=(0.045, 0.9), extra=tab)

def neck_ring(hx, z0f, z1f, rf):
    def ex(mb, lod, top):
        if lod:
            return
        mb.cyl(rf + 0.0006, (z1f - z0f) * top, (0, 0, (z0f + z1f) / 2 * top), pmat(hx, 0.4), seg=12)
    return ex

def capsule(hx, prof_n, w, h, z_from):
    """Folienkapsel (Sekt/Wein) ab z_from (relativ) bis oben, 0.5 mm ueber dem Glas."""
    pts = [(rn * w / 2 + 0.0006, zn * h) for rn, zn in prof_n if zn >= z_from]
    pts = [(prof_r([(rn * w / 2, zn * h) for rn, zn in prof_n], z_from * h) + 0.0006, z_from * h)] + pts
    def ex(mb, lod, top):
        revolve(mb, pts, pmat(hx, 0.3), 12 if not lod else 6)
    return ex

def pr_beer(name, kind, glass_hex, lab, neck_hex, cap_hex):
    dia, h = (0.0675, 0.26) if kind == "NRW" else (0.0705, 0.228)
    prof = PROF_NRW if kind == "NRW" else PROF_EURO
    rneck = 0.38 * dia / 2
    pr_bottle(name, dia, dia, h - 0.006, prof, glass(glass_hex), lab, label_z=(0.12, 0.45), arc=0.42,
              cap=(0.013, 0.006, cap_hex), extra=neck_ring(neck_hex, 0.8, 0.9, rneck))

def pr_wine(name, glass_hex, lab, cap_hex, prof=PROF_WINE, dia=0.076, h=0.30, cap_from=0.82, liquid=None, arc=0.42, lz=(0.15, 0.5)):
    pr_bottle(name, dia, dia, h, prof, glass(glass_hex, 0.0 if not liquid else 0.9), lab, label_z=lz, arc=arc,
              extra=capsule(cap_hex, prof, dia, h, cap_from), liquid=liq(liquid) if liquid else None)

def pr_spirit(name, lab, liquid_hex, cap_hex, glass_hex="#E8EEF0", dia=0.08, h=0.28, flat=None, straw=False):
    w, d = (flat if flat else (dia, dia))
    capH = 0.025
    def ex(mb, lod, top):
        if straw and not lod:
            mb.cyl(0.0015, h * 0.75, (0.008, 0.0, h * 0.42), pmat("#6A8A2A", 0.5), seg=4)
    pr_bottle(name, w, d, h - capH, PROF_SPIRIT if not flat else BOT_SHAMPOO, glass(glass_hex, 0.9),
              lab, label_z=(0.15, 0.6), arc=0.45, cap=(0.016, capH, cap_hex), liquid=liq(liquid_hex), extra=ex)

def pr_carton(name, w, d, h, side_hex, lab, top="slant", cap_hex="#2E8B3A"):
    """Getraenkekarton: 'slant' (schraege Oberseite), 'gable' (Giebel 4 cm), Schraubdeckel vorn oben."""
    hb = h - (0.04 if top == "gable" else 0.015)
    cv = mk_canvas(w, hb, lab); texts = mk_texts(w, hb, lab)
    lm = tex_mat(name, cv, texts)
    def build(lod):
        mb = MB(); sm = rm_mat(side_hex, 0.5)
        if lod is True:
            lod_shell(mb, w, d, hb, sm, lm); return mb.mesh(name)
        if top == "slant":
            mb.prism_x([(-d / 2, 0), (d / 2, 0), (d / 2, hb), (-d / 2, h)], -w / 2, w / 2, sm)
            mb.cyl_m(0.0175, 0.012, Tr(0, -d * 0.2, hb + (h - hb) * 0.7) @ Rx(math.atan2(h - hb, d)), pmat(cap_hex, 0.45), seg=10)
        else:
            mb.box((w, d, hb), (0, 0, hb / 2), sm)
            mb.prism_y([(-w / 2, hb), (w / 2, hb), (0, h - 0.008)], -d / 2, d / 2, sm)
            mb.box((w, 0.004, 0.012), (0, 0, h - 0.006), sm)
            mb.cyl_m(0.0175, 0.012, Tr(-w * 0.2, -d * 0.18, hb + 0.012), pmat(cap_hex, 0.45), seg=10)
        y = -d / 2 - 0.0003
        mb.poly_uv([(-w / 2, y, 0.001), (w / 2, y, 0.001), (w / 2, y, hb), (-w / 2, y, hb)],
                   [(0, 0), (1, 0), (1, 1), (0, 1)], [(0, 1, 2, 3)], lm)
        if not lod:
            fn = lambda u, v: Vector((u - w / 2, -d / 2 - 0.0005, v))
            for t in texts:
                ptext(mb, *t, fn)
        return mb.mesh(name)
    rm_template("RM_" + name, build, mid=True)
    PR_SPEC[name] = (w, d, h)

def pr_pack(name, bottle, nx, ny, film_hex="#FFFFFF", film_trans=0.9, handle=True, print_lab=None, tray_hex=None):
    """Mehrfachpack: nx x ny Flaschen (Mittel-Detail) + Schrumpffolie (3 mm groesser) + Tragegriff; oder Papp-Tray."""
    bw, bd, bh = PR_SPEC[bottle]
    W, D, H = nx * bw + 0.006, ny * bd + 0.006, bh + 0.003
    film = film_mat(film_hex, 0.12 if film_trans >= 0.85 else (0.45 if film_trans > 0 else 1.0))
    lm = None
    if print_lab:
        cv = mk_canvas(W, H * 0.25, print_lab); texts = mk_texts(W, H * 0.25, print_lab)
        lm = tex_mat(name, cv, texts)
    src = RM_TPL["RM_" + bottle + "_MID"]
    def build(lod):
        mb = MB()
        if lod is True:
            lod_shell(mb, W, D, H, film, lm)
            return mb.mesh(name)
        inf = PR_INFO[bottle]; rmax = max(r for r, z in inf["prof"]); top = inf["prof"][-1][1]
        for i in range(nx):
            for j in range(ny):
                M4 = Tr(-W / 2 + 0.003 + bw * (i + 0.5), -D / 2 + 0.003 + bd * (j + 0.5), 0.0015)
                if j == 0:       # vordere Reihe mit Etikett
                    pack_bottle(mb, bottle, M4)
                else:            # dahinter schlicht
                    rv = MB(); revolve(rv, [(rmax, 0.0), (rmax, top)], inf["body"], 4, inf["sy"], caps=(False, True))
                    tmp = rv.mesh("TMP_PB"); mb.add_mesh_mat(tmp, M4); bpy.data.meshes.remove(tmp)
        if tray_hex:
            mb.box((W, D, 0.003), (0, 0, 0.0015), rm_mat(tray_hex, 0.8))
            for y in (-D / 2, D / 2):
                mb.box((W, 0.003, 0.05), (0, y, 0.025), rm_mat(tray_hex, 0.8))
            for x in (-W / 2, W / 2):
                mb.box((0.003, D, 0.05), (x, 0, 0.025), rm_mat(tray_hex, 0.8))
        else:
            mb.box((W, D, H), (0, 0, H / 2), film)
            if handle:
                pts = [(-0.05, 0, H), (-0.04, 0, H + 0.025), (0.0, 0, H + 0.03), (0.04, 0, H + 0.025), (0.05, 0, H)]
                for p, q in zip(pts, pts[1:]):
                    mb.rod(p, q, 0.004, film, seg=4)
        if lm is not None:
            y = -D / 2 - 0.0006
            mb.poly_uv([(-W / 2, y, H * 0.05), (W / 2, y, H * 0.05), (W / 2, y, H * 0.3), (-W / 2, y, H * 0.3)],
                       [(0, 0), (1, 0), (1, 1), (0, 1)], [(0, 1, 2, 3)], lm)
        return mb.mesh(name)
    rm_template("RM_" + name, build)
    PR_SPEC[name] = (W, D, H + (0.03 if handle and not tray_hex else 0))

def solavida(base, top, fruit_ops, txt, txt_col="#EE7300"):
    return dict(base=base, ops=[("rect", 0, 0.8, 1, 1, top), ("ell", 0.24, 0.89, 0.2, 0.07, "#3C9A2F"), ("rect", 0, 0, 1, 0.09, "#2E8B3A")] + fruit_ops,
                texts=[("Solavida", 0.24, 0.89, 0.36, 0.07, "#FFFFFF"), (txt, 0.5, 0.62, 0.92, 0.12, txt_col)])

def orange_slices(u, v):
    return [("circ", u, v, 0.32, "#F39200"), ("circ", u, v, 0.27, "#FFD27A")] + \
           [("seg", (u, v), (u + 0.12 * math.cos(a), v + 0.12 * math.sin(a) * 0.3), 0.012, "#F39200") for a in [k * math.pi / 4 for k in range(8)]]

def build_drinks_products():
    # ---- Saefte (06 O)
    pr_carton("Solavida_Orange", 0.07, 0.07, 0.23, "#F7B500", solavida("#F7B500", "#FFD400", orange_slices(0.5, 0.28), "Orange"))
    pr_carton("Solavida_Apfel", 0.07, 0.07, 0.25, "#CFE38A",
              dict(base="#CFE38A", ops=[("rect", 0, 0.82, 1, 1, "#FFFFFF"), ("ell", 0.26, 0.9, 0.2, 0.06, "#3C9A2F"),
                                        ("circ", 0.35, 0.25, 0.3, "#C8262C"), ("circ", 0.66, 0.28, 0.28, "#C8262C"),
                                        ("circ", 0.3, 0.3, 0.07, "#F08A8A"), ("circ", 0.8, 0.62, 0.15, "#FFD400")],
                   texts=[("Solavida", 0.26, 0.9, 0.36, 0.06, "#FFFFFF"), ("Premium", 0.45, 0.7, 0.8, 0.1, "#2E6B2A"),
                          ("Direktsaft", 0.45, 0.58, 0.85, 0.08, "#2E6B2A")]), top="gable")
    for nm, col, fruit in (("Sauerkirsch", "#8E1B2A", "#C8102E"), ("Johannisbeere", "#4B1E4F", "#2A0E2E"), ("Mango", "#F6A800", "#F28C00")):
        pr_carton(f"Solavida_Nektar_{nm}", 0.07, 0.07, 0.23, col,
                  solavida(col, "#FFD400" if nm == "Mango" else col, [("blobs", 0.5, 0.28, 0.32, 0.12, 7, [fruit, "#3C9A2F"], 0.05, 0.1, 3)],
                           "Nektar", "#FFFFFF"))
    pr_box("Solavida_MultiVitamin", 0.30, 0.13, 0.11, "#FFD400",
           dict(base="#FFD400", ops=[("hgrad", "#FFD400", "#F28C00"), ("blobs", 0.4, 0.4, 0.35, 0.35, 12, ["#D8232A", "#3BA34A", "#FFE45C"], 0.04, 0.08, 4),
                                     ("circ", 0.8, 0.5, 0.18, "#FFD400"), ("circ", 0.8, 0.5, 0.12, "#F28C00"), ("circ", 0.12, 0.78, 0.13, "#D8232A")],
                texts=[("Multi-Vitamin", 0.42, 0.75, 0.6, 0.2, "#D8232A"), ("14 Stück", 0.12, 0.78, 0.12, 0.08, "#FFFFFF")]))
    pr_carton("Vitafix_Orange", 0.07, 0.07, 0.23, "#FFFFFF",
              dict(base="#FFFFFF", ops=[("rect", 0, 0.55, 1, 1, "#0057A8"), ("wave", 0.55, 0.03, 1.0, 0.06, "#FFD200"),
                                        ("circ", 0.5, 0.32, 0.3, "#F39200")],
                   texts=[("Vitafix", 0.5, 0.82, 0.8, 0.1, "#FFFFFF"), ("Orange", 0.5, 0.65, 0.7, 0.07, "#FFFFFF")]))
    for nm, col, fruit in (("Pfirsich", "#F59A1B", ["#F3A25B", "#D9452B"]), ("Zitrone", "#FFD400", ["#FFE45C", "#F2C200"]),
                           ("Mango", "#F6B000", ["#F28C00", "#FFD400"]), ("Erdbeere", "#D8232A", ["#B5172B", "#F06A6A"])):
        pr_carton(f"Patayo_{nm}", 0.095, 0.065, 0.24, col,
                  dict(base=col, ops=[("rect", 0, 0.8, 1, 1, "#1D4F9C"), ("ell", 0.5, 0.9, 0.38, 0.07, "#3C9A2F"), ("ell", 0.5, 0.9, 0.34, 0.055, "#1D4F9C"),
                                      ("circ", 0.35, 0.22, 0.28, fruit[0]), ("circ", 0.66, 0.24, 0.26, fruit[0]), ("circ", 0.4, 0.25, 0.08, fruit[1]),
                                      ("ell", 0.8, 0.38, 0.1, 0.04, "#3C9A2F")],
                       texts=[("PATAYO", 0.5, 0.9, 0.6, 0.07, "#FFFFFF"), ("Eistee", 0.5, 0.62, 0.85, 0.13, "#FFFFFF"),
                              (nm, 0.5, 0.48, 0.8, 0.07, "#1D4F9C")]))
    pr_tray("Tray_Saft12", 0.22, 0.29, 0.05, "#B0855A")
    umkarton("Umkarton_Saft", "#F7B500", "Solavida", "#2E8B3A")
    umkarton("Umkarton_Patayo", "#F59A1B", "PATAYO", "#1D4F9C")
    umkarton("Umkarton_Vitafix", "#0057A8", "Vitafix", "#FFFFFF")
    umkarton("Umkarton_Nektar", "#8E1B2A", "Nektar", "#FFFFFF")
    # ---- Limo, Cola, Schorle, Energy (07 W)
    PET = M["PET"]
    pr_pet("Freewave_Cola", "1.5", PET, "#2A1208", "#D71920",
           dict(base="#D71920", ops=[("wave", 0.3, 0.06, 1.0, 0.07, "#FFFFFF")],
                texts=[("FREEWAVE", 0.5, 0.68, 0.42, 0.32, "#FFFFFF"), ("Cola", 0.5, 0.42, 0.2, 0.22, "#FFFFFF")]))
    pr_pet("Freewave_Light", "1.5", PET, "#2A1208", "#C8CCD0",
           dict(base="#E9ECEF", texts=[("FREEWAVE light", 0.5, 0.8, 0.35, 0.18, "#D71920"), ("Cola", 0.5, 0.42, 0.3, 0.42, "#D71920")]))
    pr_pet("Freewave_Orange", "1.5", PET, "#F7B733", "#1E5AA8",
           dict(base="#1E5AA8", ops=[("rect", 0.38, 0.15, 0.62, 0.45, "#FFFFFF")],
                texts=[("FREEWAVE", 0.5, 0.72, 0.42, 0.3, "#FFFFFF"), ("Orange", 0.5, 0.3, 0.2, 0.2, "#F28C00")]))
    pr_pet("Freewave_Lemon", "1.5", pmat("#4CAF2A", 0.1, 0.9), "#E8F070", "#FFE000",
           dict(base="#FFE000", texts=[("FREEWAVE", 0.5, 0.7, 0.42, 0.3, "#1E5AA8"), ("Lemon", 0.5, 0.32, 0.2, 0.25, "#3BA34A")]))
    for nm, pet, liq_hex, tcol, word in (("Gruen", pmat("#1E7A2E", 0.1, 0.9), "#3BA34A", "#1E5B2A", "GRÜNE"),
                                          ("Rot", PET, "#C8102E", "#B5172B", "ROTE")):
        pr_pet(f"Freewave_Brause_{nm}", "1.0", pet, liq_hex, "#FFFFFF",
               dict(base="#F2EBD3", ops=[("rect", 0.02, 0.05, 0.98, 0.95, tcol), ("rect", 0.025, 0.08, 0.975, 0.92, "#F2EBD3"),
                                         ("circ", 0.5, 0.82, 0.08, tcol)],
                    texts=[(word, 0.5, 0.52, 0.3, 0.3, tcol), ("Brause", 0.5, 0.24, 0.25, 0.2, tcol)]))
    pr_pet("Freewave_Apfelschorle", "1.5", PET, "#E6A93A", "#1F7AC9",
           dict(base="#1F7AC9", ops=[("circ", 0.42, 0.3, 0.2, "#3BA34A"), ("circ", 0.58, 0.3, 0.2, "#C8262C"),
                                     ("blobs", 0.5, 0.35, 0.2, 0.3, 8, ["#FFFFFF"], 0.03, 0.06, 5)],
                texts=[("FREEWAVE", 0.5, 0.75, 0.42, 0.28, "#FFD400"), ("Apfelschorle", 0.5, 0.08, 0.3, 0.13, "#FFFFFF")]))
    pr_pet("Koko_Kola", "1.5", PET, "#2A1208", "#E41E2B",
           dict(base="#E41E2B", ops=[("wave", 0.28, 0.08, 1.0, 0.08, "#FFFFFF")], texts=[("Koko-Kola", 0.5, 0.62, 0.42, 0.35, "#FFFFFF")]))
    for nm in ("Classic", "Medium", "Still"):
        col = {"Classic": "#1565C0", "Medium": "#43A047", "Still": "#E7457A"}[nm]
        pr_pet(f"Saskina_{nm}", "1.5", pmat("#DCEBF5", 0.1, 0.95), "#EAF4FA", col,
               dict(base="#0B3C7D", ops=[("poly", [(0.25, 0.1), (0.4, 0.45), (0.5, 0.3), (0.62, 0.55), (0.78, 0.1)], "#FFFFFF"), ("rect", 0, 0, 1, 0.1, col)],
                    texts=[("SASKINA", 0.5, 0.75, 0.42, 0.3, "#FFFFFF"), (nm, 0.5, 0.28, 0.15, 0.12, "#FFFFFF")]))
    pr_drinkcan("Freewave_Zero", "0.33", dict(base="#111111", texts=[("FREEWAVE", 0.5, 0.62, 0.42, 0.16, "#D71920"), ("ZERO", 0.5, 0.38, 0.25, 0.14, "#FFFFFF")]))
    pr_drinkcan("Koko_Kola_Dose", "0.33", dict(base="#E41E2B", ops=[("wave", 0.3, 0.08, 1.0, 0.07, "#FFFFFF")], texts=[("Koko-Kola", 0.5, 0.62, 0.42, 0.18, "#FFFFFF")]))
    pr_drinkcan("Maxxed_Up", "0.5", dict(base="#121212", ops=[("rays", 0.5, 0.5, 16, 0.35, "#D7F000"), ("rect", 0.32, 0.42, 0.68, 0.62, "#D2232A")],
                                         texts=[("MAXXED UP", 0.5, 0.52, 0.32, 0.12, "#FFFFFF"), ("energy drink", 0.5, 0.32, 0.3, 0.08, "#D7F000")]))
    for nm, col in (("Classic", "#F07D1A"), ("Sugarfree", "#C8CCD0")):
        pr_drinkcan(f"Gong_Strong_{nm}", "0.5",
                    dict(base=col, ops=[("rect", 0, 0.85, 1, 0.97, "#FFD200"),
                                        ("poly", [(0.62, 0.25), (0.7, 0.62), (0.78, 0.7), (0.86, 0.62), (0.94, 0.25), (0.78, 0.15)], "#111111")],
                         texts=[("GONG", 0.38, 0.5, 0.12, 0.5, "#111111"), ("URBAN CLASSIC", 0.5, 0.91, 0.42, 0.1, "#111111")]))
    pr_drinkcan("Roter_Stier", "slim", dict(base="#1B2A5E", ops=[("diamonds", 0.18, "#C8CCD0"), ("circ", 0.5, 0.5, 0.3, "#FFC20E"),
                                                                ("poly", [(0.4, 0.45), (0.48, 0.55), (0.46, 0.45)], "#D2232A"),
                                                                ("poly", [(0.6, 0.45), (0.52, 0.55), (0.54, 0.45)], "#D2232A")],
                                            texts=[("Roter Stier", 0.5, 0.18, 0.42, 0.12, "#D2232A")]))
    pr_drinkcan("Western_Goldie", "0.33", dict(base="#111111", ops=[("rect", 0.3, 0.3, 0.7, 0.7, "#C9A44A")],
                                               texts=[("Bourbon", 0.5, 0.58, 0.3, 0.12, "#C8102E"), ("& Cola", 0.5, 0.42, 0.3, 0.12, "#C8102E")]))
    pr_drinkcan("Grafentaler_Dose", "0.5", dict(base="#FFFFFF", ops=[("rect", 0, 0.35, 1, 0.55, "#1E6B34"), ("ell", 0.5, 0.7, 0.14, 0.1, "#1E6B34")],
                                                texts=[("GRAFENTALER", 0.5, 0.45, 0.42, 0.12, "#FFFFFF")]))
    pr_tray("Tray_Drink", 0.28, 0.41, 0.04, "#B0855A")
    pr_tray("Tray_Drink4", 0.14, 0.14, 0.04, "#111111", sign=(None, None, "#FFD200"))
    pr_tray("Tray_Zero", 0.28, 0.41, 0.04, "#D71920")
    pr_pack("Roter_Stier_4er", "Roter_Stier", 2, 2, film_hex="#1B2A5E", film_trans=0.0, handle=False, tray_hex="#1B2A5E")
    for nm, bottle in (("Cola", "Freewave_Cola"), ("Orange", "Freewave_Orange"), ("Schorle", "Freewave_Apfelschorle")):
        pr_pack(f"Freewave_6er_{nm}", bottle, 3, 2)
    for nm in ("Classic", "Medium", "Still"):
        pr_pack(f"Saskina_6er_{nm}", f"Saskina_{nm}", 3, 2,
                print_lab=dict(base="#FFFFFF", ops=[("rect", 0, 0, 1, 1, "#0B3C7D")], texts=[("6 x 1,5 L", 0.5, 0.5, 0.5, 0.6, "#FFFFFF")]))
    # ---- Alkohol (07 O)
    pr_beer("Perlensteiner_Pils", "NRW", "#5A3212", dict(base="#1F5E2C", ops=[("ell", 0.5, 0.5, 0.48, 0.47, "#C9A44A"), ("ell", 0.5, 0.5, 0.45, 0.43, "#1F5E2C")],
                                                        texts=[("Perlensteiner", 0.5, 0.6, 0.8, 0.18, "#FFFFFF"), ("Pils", 0.5, 0.35, 0.4, 0.18, "#C9A44A")]), "#C9A44A", "#1F5E2C")
    pr_beer("Perlensteiner_Hefe", "EURO", "#5A3212", dict(base="#FFFFFF", ops=[("diamonds", 0.12, "#2D6CB5"), ("rect", 0, 0.3, 1, 1, "#FFFFFF"),
                                                                              ("seg", (0.5, 0.35), (0.5, 0.75), 0.03, "#C9A44A")],
                                                         texts=[("Hefe", 0.5, 0.82, 0.5, 0.16, "#2D6CB5")]), "#2D6CB5", "#C9A44A")
    pr_beer("Perlensteiner_Radler", "NRW", "#2F5A2A", dict(base="#FFD400", ops=[("ell", 0.5, 0.35, 0.18, 0.14, "#3BA34A")],
                                                          texts=[("Radler 0,0 %", 0.5, 0.75, 0.9, 0.18, "#2E6B2A")]), "#FFD400", "#3BA34A")
    pr_beer("Grafentaler_Pils", "EURO", "#5A3212", dict(base="#FFFFFF", ops=[("ell", 0.5, 0.6, 0.45, 0.25, "#1E6B34"), ("rect", 0, 0.1, 1, 0.3, "#C8102E")],
                                                       texts=[("GRAFENTALER", 0.5, 0.6, 0.8, 0.16, "#FFFFFF"), ("Pils", 0.5, 0.2, 0.4, 0.16, "#FFFFFF")]), "#1E6B34", "#1E6B34")
    pr_pack("Perlensteiner_6er_Pils", "Perlensteiner_Pils", 3, 2, film_hex="#1F5E2C", film_trans=0.5)
    pr_pack("Perlensteiner_6er_Hefe", "Perlensteiner_Hefe", 3, 2, film_hex="#2D6CB5", film_trans=0.6)
    pr_pack("Perlensteiner_6er_Radler", "Perlensteiner_Radler", 3, 2, film_hex="#FFD400", film_trans=0.6)
    pr_pack("Grafentaler_6er", "Grafentaler_Pils", 3, 2)
    pr_pack("Grafentaler_Tray24", "Grafentaler_Dose", 6, 4, handle=False, tray_hex="#B0855A")
    pr_bottle("Grafentaler_Partydose", 0.16, 0.16, 0.24, BOT_ROUND, rm_mat("#C0C4C8", 0.3, 1.0),
              dict(base="#C0C4C8", ops=[("ell", 0.5, 0.5, 0.2, 0.3, "#1E6B34")], texts=[("GRAFENTALER", 0.5, 0.56, 0.28, 0.14, "#FFFFFF"), ("PILS", 0.5, 0.38, 0.15, 0.12, "#FFFFFF")]),
              label_z=(0.1, 0.9), cap=(0.025, 0.012, "#111111"))
    pr_tray("Tray_Fass", 0.17, 0.17, 0.03, "#FFD200")
    for nm, col in (("Rot", "#B3122E"), ("Weiss", "#EFE3A1"), ("Rose", "#E9A1B3")):
        pr_carton(f"Tafelwein_{nm}", 0.095, 0.095, 0.22, col,
                  dict(base=col, ops=[("rect", 0.08, 0.66, 0.92, 0.86, "#FFFFFF"), ("blobs", 0.5, 0.32, 0.18, 0.14, 12, ["#5B1A4A", "#7A2A6A"], 0.05, 0.07, 6)],
                       texts=[("Tafelwein", 0.5, 0.76, 0.78, 0.12, "#222222"), (nm.replace("Rose", "Rosé").replace("Weiss", "Weiß"), 0.5, 0.56, 0.6, 0.09, "#FFFFFF")]),
                  top="slant", cap_hex="#FFFFFF")
    pr_wine("Cimarona_Shiraz", "#1A1A1A", dict(base="#F1EADB", ops=[("star", 0.5, 0.72, 0.18, "#111111"), ("star", 0.5, 0.72, 0.1, "#F1EADB")],
                                               texts=[("CIMARONA", 0.5, 0.42, 0.8, 0.14, "#111111"), ("SHIRAZ", 0.5, 0.18, 0.6, 0.12, "#111111")]), "#111111")
    for nm, neck in (("Halbtrocken", "#7A1420"), ("Trocken", "#1F3A93")):
        def ex_neck(prev=capsule("#C9A44A", PROF_SEKT, 0.088, 0.30, 0.63), nk=neck):
            def ex(mb, lod, top):
                prev(mb, lod, top)
                if not lod:
                    mb.cyl(0.088 * 0.36 / 2 + 0.0012, 0.03, (0, 0, 0.3 * 0.72), pmat(nk, 0.4), seg=12)
            return ex
        pr_bottle(f"Burg_Schoenfels_{nm}", 0.088, 0.088, 0.30, PROF_SEKT, glass("#2F5A2A"),
                  dict(base="#FFFFFF", ops=[("rect", 0.02, 0.04, 0.98, 0.96, "#C9A44A"), ("rect", 0.04, 0.08, 0.96, 0.92, "#FFFFFF"),
                                            ("poly", [(0.3, 0.45), (0.3, 0.7), (0.36, 0.7), (0.36, 0.78), (0.42, 0.7), (0.58, 0.7), (0.64, 0.78), (0.64, 0.7), (0.7, 0.7), (0.7, 0.45)], "#7A1420")],
                       texts=[("Burg Schönfels", 0.5, 0.25, 0.85, 0.14, "#7A1420")]), label_z=(0.12, 0.5), arc=0.42, extra=ex_neck())
    pr_wine("Rotkaeppi", "#2F5A2A", dict(base="#FFFFFF", ops=[("poly", [(0.42, 0.7), (0.5, 0.88), (0.58, 0.7)], "#C8102E")],
                                         texts=[("Rotkäppi", 0.5, 0.42, 0.8, 0.18, "#C8102E")]), "#C8102E", prof=PROF_SEKT, dia=0.088, cap_from=0.63, lz=(0.12, 0.5))
    pr_wine("Allino_Prosecco", "#1F2A1F", dict(base="#111111", ops=[("wave", 0.25, 0.04, 2.0, 0.03, "#C9A44A"), ("wave", 0.82, 0.04, 2.0, 0.03, "#C9A44A")],
                                               texts=[("ALLINO", 0.5, 0.6, 0.7, 0.18, "#C9A44A"), ("Prosecco DOC", 0.5, 0.4, 0.85, 0.11, "#FFFFFF")]),
            "#C9A44A", prof=PROF_SEKT, dia=0.088, cap_from=0.63, lz=(0.12, 0.5))
    pr_wine("Winzergluehwein", "#2F5A2A", dict(base="#7A1420", ops=[("star", 0.3, 0.75, 0.1, "#C9A44A"), ("star", 0.7, 0.72, 0.08, "#C9A44A")],
                                               texts=[("Glühwein", 0.5, 0.4, 0.85, 0.18, "#C9A44A")]), "#7A1420", dia=0.08)
    pr_spirit("Gold_Advokat", dict(base="#141414", ops=[("rect", 0.03, 0.05, 0.97, 0.95, "#C9A44A"), ("rect", 0.05, 0.08, 0.95, 0.92, "#141414")],
                                   texts=[("Gold", 0.5, 0.62, 0.6, 0.18, "#C9A44A"), ("Advokat", 0.5, 0.36, 0.8, 0.16, "#C9A44A")]), "#F3D25C", "#C9A44A")
    pr_spirit("Grassova", dict(base="#FFFFFF", ops=[("ell", 0.5, 0.6, 0.18, 0.2, "#1E4D2B"), ("poly", [(0.36, 0.72), (0.3, 0.86), (0.42, 0.76)], "#1E4D2B"),
                                                    ("poly", [(0.64, 0.72), (0.7, 0.86), (0.58, 0.76)], "#1E4D2B")],
                               texts=[("GRASSOVA", 0.5, 0.22, 0.85, 0.14, "#1E4D2B")]), "#E8EDB0", "#1E4D2B", dia=0.07, h=0.24, straw=True)
    pr_spirit("Korolev", dict(base="#FFFFFF", ops=[("rect", 0, 0.35, 1, 0.55, "#C8102E"), ("poly", [(0.4, 0.62), (0.4, 0.78), (0.45, 0.7), (0.5, 0.8), (0.55, 0.7), (0.6, 0.78), (0.6, 0.62)], "#C9A44A")],
                              texts=[("KOROLEV", 0.5, 0.45, 0.8, 0.14, "#FFFFFF")]), "#F4F8FA", "#C8102E", dia=0.07, h=0.24)
    pr_spirit("Queen_Margret", dict(base="#F1EADB", ops=[("rect", 0.03, 0.05, 0.97, 0.95, "#111111"), ("rect", 0.05, 0.08, 0.95, 0.92, "#F1EADB"),
                                                         ("circ", 0.5, 0.75, 0.08, "#C8102E")],
                                    texts=[("Queen", 0.5, 0.48, 0.7, 0.16, "#111111"), ("Margret", 0.5, 0.26, 0.8, 0.16, "#111111")]),
              "#B5651D", "#111111", h=0.26, flat=(0.09, 0.06))
    pr_spirit("James_Coast", dict(base="#D8A64A", ops=[("poly", [(0.3, 0.3), (0.7, 0.3), (0.62, 0.22), (0.38, 0.22)], "#5A2A0C"),
                                                       ("poly", [(0.48, 0.32), (0.48, 0.75), (0.68, 0.34)], "#5A2A0C")],
                                  texts=[("James Coast", 0.5, 0.85, 0.9, 0.14, "#5A2A0C")]), "#5A2A0C", "#5A2A0C")
    pr_spirit("Castelbry_Gin", dict(base="#FFFFFF", ops=[("blobs", 0.5, 0.65, 0.3, 0.2, 9, ["#5B3A8C"], 0.04, 0.06, 7), ("ell", 0.3, 0.6, 0.08, 0.04, "#3BA34A"),
                                                         ("ell", 0.7, 0.6, 0.08, 0.04, "#3BA34A")],
                                    texts=[("CASTELBRY", 0.5, 0.32, 0.85, 0.14, "#1F3A93"), ("London Dry Gin", 0.5, 0.14, 0.9, 0.1, "#1F3A93")]), "#F4F8FA", "#1F3A93")
    pr_tray("Karton_Sekt6", 0.27, 0.18, 0.20, "#7A1420", sign=(None, None, "#C9A44A"))
    pr_box("Burg_Karton6", 0.27, 0.18, 0.31, "#7A1420",
           dict(base="#7A1420", ops=[("rect", 0, 0.7, 1, 0.78, "#C9A44A"),
                                     ("poly", [(0.35, 0.25), (0.35, 0.55), (0.42, 0.55), (0.42, 0.62), (0.48, 0.55), (0.52, 0.55), (0.58, 0.62), (0.58, 0.55), (0.65, 0.55), (0.65, 0.25)], "#C9A44A")],
                texts=[("Burg Schönfels", 0.5, 0.88, 0.85, 0.12, "#FFFFFF")]))
    umkarton("Umkarton_Getraenke", "#1F3A93", "SPARFIX", "#FFFFFF")
    # Sekt-Display: 4 offene Kartons uebereinander (60 x 40 x 140)
    def build_disp(lod):
        mb = MB(); c = rm_mat("#7A1420", 0.7); gold = rm_mat("#C9A44A", 0.5)
        for k in range(4):
            z = k * 0.35
            mb.box((0.6, 0.4, 0.004), (0, 0, z + 0.002), c)
            mb.box((0.6, 0.004, 0.3), (0, 0.198, z + 0.15), c)
            for x in (-0.298, 0.298):
                mb.prism_x([(-0.2, z), (0.2, z), (0.2, z + 0.3), (-0.2, z + 0.12)], x - 0.002, x + 0.002, c)
            mb.box((0.6, 0.004, 0.12), (0, -0.198, z + 0.06), c)
            mb.box((0.6, 0.005, 0.025), (0, -0.2, z + 0.1), gold)
        mb.box((0.6, 0.006, 0.08), (0, -0.2, 1.3 + 0.12), c)
        if not lod:
            mb.text("Prost Neujahr", 0.06, Tr(0, -0.204, 1.42) @ R_NEG_Y, rm_mat("#FFFFFF", 0.5), 0.0, res=2)
        mb.box((0.6, 0.004, 0.4), (0, 0.198, 1.2), c)
        return mb.mesh("RM_SektDisplay")
    rm_template("RM_SektDisplay", build_disp)

def place_pallets(rnd):
    C = COLL["DRINKS"]
    plan = [("Saskina_6er_Classic", 4, 2), ("Saskina_6er_Medium", 4, 2), ("Saskina_6er_Still", 4, 2),
            ("Freewave_6er_Cola", 4, 0), ("Grafentaler_Tray24", 6, 0), ("Burg_Karton6", 5, 0)]
    for i, (t, layers, missing) in enumerate(plan):
        px, py = PALLETS[i]
        w, d, h = PR_SPEC[t]
        nxp, nyp = int(1.2 // (w + 0.004)), int(0.8 // (d + 0.004))
        for L in range(layers):
            for a in range(nxp):
                for b in range(nyp):
                    if L == layers - 1 and a * nyp + b >= nxp * nyp - missing:
                        continue
                    x = px - 0.6 + (w + 0.004) * (a + 0.5) + (1.2 - nxp * (w + 0.004)) / 2
                    y = py - 0.4 + (d + 0.004) * (b + 0.5) + (0.8 - nyp * (d + 0.004)) / 2
                    visible = (a == 0 or b == 0)      # Grundriss v4: sichtbar vom Kuehlgang (-X) und Frontgang (-Y)
                    put(C, "RM_" + t + ("" if visible else "_LOD"),
                        Tr(x, y, 0.144 + L * (h + 0.002)) @ Rz(-90 + rnd.uniform(-2, 2)))

def place_sekt_display(rnd):
    C = COLL["DRINKS"]
    M0 = Tr(8.1, 4.4, 0)            # Grundriss v4: zwischen Getraenke-Paletten und Fleisch-Insel, Front -Y
    put(C, "RM_SektDisplay", M0)
    for k in range(4):
        for i in range(3):
            for j in range(2):
                if rnd.random() < 0.2:
                    continue
                t = ("Burg_Schoenfels_Halbtrocken", "Allino_Prosecco")[(k + i) % 2]
                put(C, "RM_" + t + ("_MID" if j == 0 else "_LOD"), M0 @ Tr(-0.2 + 0.2 * i, -0.08 + 0.17 * j, k * 0.35 + 0.004) @ Rz(rnd.uniform(-5, 5)))

CARTON_TRAY = lambda nm: S(nm, "tray", tray="Tray_Saft12")
DRINKS_06O = [
    (4, 1, 3, [S("Solavida_Nektar_Sauerkirsch"), S("Solavida_Nektar_Johannisbeere"), S("Solavida_Nektar_Mango")]),
    (4, 4, 6, [S("Solavida_Apfel")]), (4, 7, 9, [S("Vitafix_Orange")]), (4, 10, 11, [S("Solavida_MultiVitamin", stack=2)]),
    (3, 1, 6, [S("Solavida_Orange")]), (3, 7, 9, [S("Patayo_Zitrone"), S("Patayo_Mango")]), (3, 10, 11, [S("Patayo_Erdbeere")]),
    (2, 1, 6, [S("Patayo_Pfirsich")]), (2, 7, 9, [S("Vitafix_Orange")]), (2, 10, 11, [S("Solavida_Apfel")]),
    (1, 1, 3, [CARTON_TRAY("Solavida_Orange")]), (1, 4, 6, [CARTON_TRAY("Patayo_Pfirsich")]), (1, 7, 9, [CARTON_TRAY("Vitafix_Orange")]),
    (1, 10, 11, [S("Solavida_MultiVitamin", stack=2)]),
    (0, 1, 3, [S("Umkarton_Saft")]), (0, 4, 6, [S("Umkarton_Patayo")]), (0, 7, 9, [S("Umkarton_Vitafix")]), (0, 10, 11, [S("Umkarton_Nektar")]),
]
DRINKS_07W = [
    (4, 1, 3, [S("Roter_Stier_4er", stack=2)]), (4, 4, 6, [S("Gong_Strong_Classic", stack=2), S("Gong_Strong_Sugarfree", stack=2)]),
    (4, 7, 9, [S("Maxxed_Up", "tray", tray="Tray_Drink4", stack=2)]), (4, 10, 11, [S("Freewave_Zero", "tray", tray="Tray_Zero", stack=2)]),
    (3, 1, 3, [S("Freewave_Brause_Gruen"), S("Freewave_Brause_Rot")]), (3, 4, 6, [S("Freewave_Lemon")]),
    (3, 7, 9, [S("Freewave_Orange")]), (3, 10, 11, [S("Koko_Kola")]),
    (2, 1, 3, [S("Freewave_Cola")]), (2, 4, 6, [S("Freewave_Light")]), (2, 7, 9, [S("Freewave_Apfelschorle")]),
    (2, 10, 11, [S("Koko_Kola_Dose", "tray", tray="Tray_Drink", stack=2)]),
    (0, 1, 3, [S("Freewave_6er_Cola")]), (0, 4, 6, [S("Freewave_6er_Orange")]), (0, 7, 9, [S("Freewave_6er_Schorle")]),
    (0, 10, 11, [S("Saskina_6er_Still")]),
]
DRINKS_07O = [
    (4, 1, 3, [S("Queen_Margret"), S("James_Coast")]), (4, 4, 6, [S("Grassova"), S("Korolev")]),
    (4, 7, 9, [S("Castelbry_Gin"), S("Gold_Advokat")]), (4, 10, 11, [S("Western_Goldie", stack=2), S("Winzergluehwein", rows=2)]),
    (3, 1, 3, [S("Cimarona_Shiraz")]), (3, 4, 6, [S("Tafelwein_Rot"), S("Tafelwein_Weiss"), S("Tafelwein_Rose")]),
    (3, 7, 9, [S("Allino_Prosecco")]), (3, 10, 11, [S("Rotkaeppi")]),
    (2, 1, 3, [S("Burg_Schoenfels_Halbtrocken", "tray", tray="Karton_Sekt6")]), (2, 4, 6, [S("Burg_Schoenfels_Trocken", "tray", tray="Karton_Sekt6")]),
    (2, 7, 9, [S("Tafelwein_Rot")]), (2, 10, 11, [S("Grafentaler_Partydose", "tray", tray="Tray_Fass")]),
    (0, 1, 3, [S("Perlensteiner_6er_Pils", stack=2)]), (0, 4, 6, [S("Perlensteiner_6er_Hefe", stack=2), S("Perlensteiner_6er_Radler", stack=2)]),
    (0, 7, 9, [S("Grafentaler_6er", stack=2)]), (0, 10, 11, [S("Grafentaler_Tray24", stack=3)]),
]
KASSE_SPIRITS = [(5, 4, 4, [S("Gold_Advokat")]), (5, 5, 5, [S("Castelbry_Gin")]), (5, 6, 6, [S("Queen_Margret")])]

def build_drinks():
    """Grundriss v4: Wandregal Front rechts = Wasser/Saft/Limo (Module 1-5 Saft, 6-10 Limo/Wasser),
    Wandregal hinten = Bier/Wein/Sekt/Spirituosen, Paletten vor der Kuehlwand."""
    build_drinks_products()
    C = COLL["DRINKS"]; n = WALL_FR[1]
    front = remap_plan(DRINKS_06O, 11, n // 2, levels=LV_DRINK) + \
        remap_plan(DRINKS_07W, 11, n - n // 2, offset=n // 2, levels=LV_DRINK)
    fill_plan(C, wframe(WALL_FRONT_Y, 1, WZ_DRINK), WALL_FR[0], G_LEN, front, 0.80, 3, 616, full_every=4, turn=0.05,
              room=ROOM_WD)
    back = remap_plan(DRINKS_07O, 11, WALL_BK[1], levels=LV_DRINK)
    fill_plan(C, wframe(WALL_BACK_Y, -1, WZ_DRINK), WALL_BK[0], G_LEN, back, 0.80, 3, 717, full_every=4, turn=0.05,
              room=ROOM_WD)
    rnd = random.Random(2912)
    place_pallets(rnd)
    place_sekt_display(rnd)
    n, tris, bad = dept_stats("DRINKS")
    print(f"Getraenke: {n} Objekte, {tris} Dreiecke, nicht verlinkt: {bad or 'keine'}")

# =============================================================== Lager
def rack_mesh(seed):
    rnd = random.Random(seed)
    mb = MB()
    for x in (-3.0, -1.0, 1.0, 3.0):
        for y in (-0.5, 0.5):
            mb.box((0.08, 0.08, 3.5), (x, y, 1.75), M["Shelf_DarkMetal"])
    for z in (0.15, 1.3, 2.45):
        for y in (-0.5, 0.5):
            mb.box((6.0, 0.06, 0.1), (0, y, z), M["Orange_Beam"])
        for k in range(3):
            if rnd.random() < 0.15:
                continue
            cx = -2.0 + 2.0 * k
            mb.box((1.2, 0.8, 0.14), (cx, 0, z + 0.12), M["Pallet"])
            hh = rnd.uniform(0.5, 0.95)
            mb.box((1.15, 0.78, hh), (cx, 0, z + 0.19 + hh / 2), M["Cardboard"])
    return mb.mesh(f"BCK_Rack_V{seed}")

def build_backroom():
    """Lager hinter der Rueckwand (y 20.6-28.3); Schwingtuer x 34.0-35.6 gehoert zur Zone HINTEN."""
    a, b = LAGER_DOOR
    flap = box_mesh("BCK_Door_Flap", ((b - a) / 2 - 0.02, 0.05, 2.2), M["Frame_DarkGrey"])
    obj("BCK_Door", flap, COLL["Z_HINTEN"], (a + (b - a) / 4, 20.45, 1.1))
    obj("BCK_Door_2", flap, COLL["Z_HINTEN"], (b - (b - a) / 4, 20.45, 1.1))
    C = COLL["LAGER"]
    rv = [rack_mesh(s) for s in (1, 2)]
    k = 0
    for y in (27.6, 23.6):
        for x in (4.5, 11.5, 18.5, 25.5):
            k += 1
            obj(f"BCK_Rack_{k:02d}", rv[k % 2], C, (x, y, 0.0))

# =============================================================== 7. Aussen + Wagen
def build_carts():
    C = COLL["CARTS"]; fr = M["Frame_DarkGrey"]
    # Unterstand ueber der Wagenreihe: Dach 6 x 2.5 auf 4 Stuetzen, 2.4 m
    sx0, sx1 = 29.6, 35.6
    single_box("CART_Shelter_Roof", (sx1 - sx0 + 0.4, 2.5, 0.08), ((sx0 + sx1) / 2, -2.5, 2.44), M["Glass"], C)
    mb = MB()
    for x in (sx0, sx1):
        for y in (-3.6, -1.4):
            mb.box((0.1, 0.1, 2.4), (x, y, 1.2), fr)
    mb.box((sx1 - sx0 + 0.4, 0.1, 0.12), ((sx0 + sx1) / 2, -3.7, 2.36), fr)
    mb.box((sx1 - sx0 + 0.4, 0.1, 0.12), ((sx0 + sx1) / 2, -1.3, 2.36), fr)
    obj("CART_Shelter", mb.mesh("CART_Shelter"), C)
    # FX_Cart (Vorlage aus build_fixtures): Reihe vor der Front ab (35.0, -2.5) nach -X, Stapeltiefe 0.187 m
    for i in range(24):
        fx("FX_Cart", f"CART_Row_{i + 1:02d}", C, (35.0 - i * 0.187, -2.5, 0.0))
    for i, (x, y, deg) in enumerate([(12.0, 2.2, 176), (27.0, 7.4, -4), (2.5, 9.5, 85)]):
        fx("FX_Cart", f"CART_Inside_{i + 1:02d}", C, (x, y, 0.01), deg)

# Parkplatz: 4 Reihen a 30 Plaetze (2.5 x 5), Fahrgassen 6.5 m
PARK_X0 = -4.0
PARK_ROWS = [(-14.0, -9.0), (-19.0, -14.0), (-30.5, -25.5), (-35.5, -30.5)]   # (y0, y1)
LAMP_POS = [(x, y) for y in (-14.0, -30.5) for x in (0.0, 15.0, 30.0, 45.0, 60.0)]
LAMP_ARM = 0.4

def car_mesh(name, body):
    mb = MB()
    mb.box((1.8, 4.4, 0.7), (0, 0, 0.55), M[body])
    mb.box((1.6, 2.2, 0.5), (0, -0.2, 1.15), M[body])
    mb.box((1.62, 2.0, 0.36), (0, -0.2, 1.15), M["Car_Glass"])
    mb.box((1.82, 0.05, 0.12), (0, -2.2, 0.75), M["Car_Front"])
    mb.box((1.82, 0.05, 0.12), (0, 2.2, 0.75), M["Car_Rear"])
    for x in (-0.8, 0.8):
        for y in (-1.4, 1.4):
            mb.cyl(0.32, 0.22, (x, y, 0.32), M["Tire"], seg=14, axis='X')
    return mb.mesh(name)

def build_exterior():
    C = COLL["EXTERIOR"]
    single_box("EXT_Parking", (90, 40, 0.02), (31.5, -22, -0.01), M["Asphalt"], C)   # Parkplatz vor der Front
    # Parkplatzlinien (ein Mesh)
    mb = MB(); lw = M["Line_White"]
    spaces = []
    for (y0, y1) in PARK_ROWS:
        for i in range(31):
            x = PARK_X0 + i * 2.5
            mb.box((0.12, 5.0, 0.004), (x, (y0 + y1) / 2, 0.002), lw)
        for i in range(30):
            spaces.append((PARK_X0 + 1.25 + i * 2.5, (y0 + y1) / 2, y0 < -20))
    for yy in (-14.0, -30.5):
        mb.box((75.0, 0.12, 0.004), (PARK_X0 + 37.5, yy, 0.002), lw)
    obj("EXT_ParkSpaces", mb.mesh("EXT_ParkSpaces"), C)
    print("Parkplaetze:", len(spaces))
    # E-Ladesaeule
    mb = MB()
    mb.box((0.5, 0.3, 1.8), (0, 0, 0.9), M["Counter"])
    mb.box((0.3, 0.02, 0.25), (0, -0.16, 1.4), M["Screen"])
    mb.box((0.52, 0.32, 0.08), (0, 0, 1.84), M["Brand_Green"])
    obj("EXT_EV_Charger", mb.mesh("EXT_EV_Charger"), C, (60, -6, 0))
    # Fahrradbuegel
    mb = MB(); fr = M["Frame_DarkGrey"]
    for i in range(8):
        x = -2.8 + i * 0.8
        mb.rod((x, -0.35, 0), (x, -0.35, 0.75), 0.024, fr, seg=8)
        mb.rod((x, 0.35, 0), (x, 0.35, 0.75), 0.024, fr, seg=8)
        mb.rod((x, -0.35, 0.75), (x, 0.35, 0.75), 0.024, fr, seg=8)
    obj("EXT_BikeRack", mb.mesh("EXT_BikeRack"), C, (12, -2, 0))
    # Laternen
    mb = MB()
    mb.cyl(0.06, 6.0, (0, 0, 3.0), fr, seg=10)
    mb.box((0.6, 0.25, 0.15), (LAMP_ARM, 0, 6.0), fr)
    mb.box((0.5, 0.2, 0.01), (LAMP_ARM, 0, 5.92), M["Lamp_Lens"])
    lm = mb.mesh("EXT_Lamp")
    for i, (x, y) in enumerate(LAMP_POS):
        obj(f"EXT_Lamp_{i + 1:02d}", lm, C, (x, y, 0))
    # Pylon
    mb = MB()
    mb.box((1.2, 0.4, 7.0), (0, 0, 0), M["Brand_Green"])
    for s in (-1, 1):
        mb.box((1.05, 0.02, 1.3), (0, s * 0.205, 2.6), M["Sign_Emissive"])
    obj("EXT_Pylon_Sign", mb.mesh("EXT_Pylon_Sign"), C, (80, -40, 3.5))
    pt = text_mesh("EXT_Pylon_Text", "SPARFIX", 0.25, M["Brand_Green"], 0.01)
    obj("EXT_Pylon_Text_S", pt, C, (80, -40.22, 6.1), FACE_NEG_Y)
    obj("EXT_Pylon_Text_N", pt, C, (80, -39.78, 6.1), FACE_POS_Y)
    # Autos: 40 auf zufaelligen Plaetzen (nicht direkt an CAM_Front)
    cars = [car_mesh(f"EXT_Car_V{i + 1}", f"Car_{i + 1:02d}") for i in range(7)]
    free = [s for s in spaces if not (abs(s[0] - 20) < 4.0 and -36 < s[1] < -24)]
    for i, (x, y, back) in enumerate(random.sample(free, 40)):
        rz = math.radians((0 if back else 180) + random.uniform(-3, 3))
        obj(f"EXT_Car_{i + 1:02d}", random.choice(cars), C, (x + random.uniform(-0.1, 0.1), y, 0.0), (0, 0, rz))

# =============================================================== 9. Licht, Welt, Kameras
def setup_lights_world():
    sc = bpy.context.scene; C = COLL["LIGHTS"]
    cool = bpy.data.lights.new("LIGHT_Spot", 'SPOT')
    warm = bpy.data.lights.new("LIGHT_Spot_Warm", 'SPOT')
    for ld, k in ((cool, 4500), (warm, 3000)):
        ld.energy = 300 if ld is cool else 120; ld.spot_size = math.radians(90); ld.spot_blend = 0.6   # Anleitung ~60 W: in Eevee zu dunkel
        ld.shadow_soft_size = 0.15
        ld.use_shadow = False      # 150 Spots mit Schatten sprengen den Eevee-Shadow-Pool
        set_kelvin(ld, k)
    n = 0
    for ix in range(14):
        for iy in range(7):
            x, y = 1.5 + ix * 3.0, 1.5 + iy * 3.0
            if 19.5 < x < 35.0 and 6.0 < y < 20.0:     # Gondelgaenge: LED-Lichtlinien
                continue
            if 20.5 < x < 34.5 and 2.5 < y < 6.5:      # Obst & Gemuese: runde Spots
                continue
            n += 1
            o = bpy.data.objects.new(f"LIGHT_Spot_{n:03d}", cool)
            o.location = (x, y, 4.45); C.objects.link(o)
    # LED-Lichtlinien (Grundriss v4: in x-Richtung ueber jedem Gang + eine in y ueber dem Ausgangsgang), 4000 K
    for i, (d, c, s0, nseg) in enumerate(LED_LINES):
        L = LED_SEG[d] * nseg
        led = bpy.data.lights.new(f"LIGHT_LED_Line_{i + 1:02d}", 'AREA')
        led.shape = 'RECTANGLE'
        led.size, led.size_y = (L, 0.06) if d == "x" else (0.06, L)
        led.energy = 50 * L; led.use_shadow = False; set_kelvin(led, 4000)
        o = bpy.data.objects.new(f"LIGHT_LED_Line_{i + 1:02d}", led)
        o.location = (s0 + L / 2, c, 4.36) if d == "x" else (c, s0 + L / 2, 4.36)
        C.objects.link(o)
    # Obst/Gemuese: runde Spots, 3000 K; Kassen: je ein Spot ueber dem Kassierplatz
    for i, (x, y) in enumerate(PRODUCE_SPOTS):
        o = bpy.data.objects.new(f"LIGHT_Spot_Produce_{i + 1:02d}", warm)
        o.location = (x, y, 4.42); C.objects.link(o)
    for i, (x, y) in enumerate(checkout_spots()):
        o = bpy.data.objects.new(f"LIGHT_Spot_Kasse_{i + 1:02d}", cool)
        o.location = (x, y, 4.42); C.objects.link(o)
    # Lager
    bl = bpy.data.lights.new("LIGHT_Back", 'AREA'); bl.size = 2.0; bl.energy = 300; bl.use_shadow = False
    set_kelvin(bl, 5000)
    for i, (x, y) in enumerate(((8, 24.4), (20, 24.4), (32, 24.4), (39, 24.4))):
        o = bpy.data.objects.new(f"LIGHT_Back_{i + 1}", bl); o.location = (x, y, 4.4); C.objects.link(o)
    # Laternen
    ll = bpy.data.lights.new("LIGHT_Lamp", 'SPOT')
    ll.energy = 3000   # Anleitung ~800 W, zu dunkel
    ll.spot_size = math.radians(100); ll.spot_blend = 0.5; ll.shadow_soft_size = 0.2
    set_kelvin(ll, 3000)
    for i, (x, y) in enumerate(LAMP_POS):
        o = bpy.data.objects.new(f"LIGHT_Lamp_{i + 1:02d}", ll)
        o.location = (x + LAMP_ARM, y, 5.85); C.objects.link(o)
    # Portal-Downlights
    pd = bpy.data.lights.new("LIGHT_Portal", 'SPOT')
    pd.energy = 150; pd.spot_size = math.radians(80); pd.spot_blend = 0.5
    set_kelvin(pd, 4000)
    for i, x in enumerate(PORTAL_DL_X):
        o = bpy.data.objects.new(f"LIGHT_Portal_{i + 1}", pd); o.location = (x, -0.75, 5.75); C.objects.link(o)

    world = bpy.data.worlds.new("World_Night")
    sc.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (*hexcol("#05070D"), 1)
    bg.inputs["Strength"].default_value = 0.3
    # Fassaden-Aufheller (Streulicht vom Parkplatz)
    fw_ = bpy.data.lights.new("LIGHT_Facade_Fill", 'AREA'); fw_.shape = 'RECTANGLE'
    fw_.size = 60; fw_.size_y = 6; fw_.energy = 6000; fw_.use_shadow = False; set_kelvin(fw_, 4000)
    o = bpy.data.objects.new("LIGHT_Facade_Fill", fw_); o.location = (BX / 2, -14, 6)
    o.rotation_euler = (math.radians(70), 0, 0); C.objects.link(o)

    for eng in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
        try:
            sc.render.engine = eng
            break
        except TypeError:
            continue
    ee = sc.eevee
    for attr, val in (("taa_render_samples", 48), ("use_raytracing", True),
                      ("shadow_pool_size", '1024'), ("use_shadows", True)):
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

CAMS = {}
DEFAULT_RENDERS = ("top", "eingang", "feuerwerk")      # die 3 Kontrollbilder der Anleitung (Abschnitt 0, Punkt 3)

def add_cameras():
    sc = bpy.context.scene; C = COLL["LIGHTS"]
    cd = bpy.data.cameras.new("CAM_Top"); cd.type = 'ORTHO'; cd.ortho_scale = 54; cd.clip_end = 300
    c = bpy.data.objects.new("CAM_Top", cd); c.location = (BX / 2, BY / 2, 80); C.objects.link(c)
    CAMS["top"] = c
    def cam(key, nm, loc, tgt, lens):
        cd = bpy.data.cameras.new(nm); cd.lens = lens; cd.clip_end = 300
        c = bpy.data.objects.new(nm, cd); c.location = loc; C.objects.link(c)
        look_at(c, tgt); CAMS[key] = c
    # Kontrollbilder: aus dem Windfang den Frontgang entlang (-X), in den Feuerwerk-Bereich (+X)
    cam("eingang", "CAM_Eingang", (33.5, 2.0, 1.7), (0.0, 2.0, 1.4), 18)
    cam("feuerwerk", "CAM_Feuerwerk", (2.5, 12.9, 1.7), (14.0, 12.9, 1.0), 18)
    cam("front", "CAM_Front", (BX / 2, -30, 1.7), (BX / 2, 0, 3.5), 24)
    cam("gang", "CAM_Gang", (34.2, 10.8, 1.7), (20.0, 10.8, 1.2), 24)
    cam("kassen", "CAM_Kassen", (35.0, 4.4, 1.8), (40.0, 12.0, 1.0), 18)
    cam("feuerwerk_gang", "CAM_Feuerwerk_Gang", (2.5, 14.75, 1.7), (14.0, 14.75, 0.9), 18)
    # Kontrollbilder der Anleitung "blender-produkte-feuerwerk2"
    cam("feuerwerk_sued", "CAM_Feuerwerk_Sued", (8.3, 10.6, 1.55), (8.3, 12.6, 0.80), 16)
    cam("feuerwerk_nord", "CAM_Feuerwerk_Nord", (8.3, 15.2, 1.55), (8.3, 13.2, 0.80), 16)
    a = math.radians(35)
    cam("feuerwerk_truhen", "CAM_Feuerwerk_Truhen", (7.0, 14.2, 1.9), (7.0, 14.2 + math.cos(a), 1.9 - math.sin(a)), 20)
    for key, nm, loc, tgt in (("fertiggerichte", "CAM_ReadyMeals", (23.8, 14.4, 1.5), (23.8, 13.1, 0.95)),
                              ("fertiggerichte_kuehl", "CAM_ReadyMeals_Cool", (3.2, 11.0, 1.5), (1.0, 11.0, 1.0)),
                              ("haushalt", "CAM_Haushalt", (8.1, 2.6, 1.5), (8.1, 0.5, 0.95)),
                              ("drogerie", "CAM_Drogerie", (14.7, 18.3, 1.5), (14.7, 16.7, 0.95)),
                              ("suesses", "CAM_Suesses", (27.55, 14.4, 1.5), (27.55, 15.7, 0.95)),
                              ("snacks", "CAM_Snacks", (27.55, 18.2, 1.5), (27.55, 16.7, 0.95)),
                              ("kassenware", "CAM_Kassenware", (37.0, 6.0, 1.5), (36.5, 4.5, 0.8)),
                              ("getraenke_front", "CAM_Getraenke_Front", (27.55, 2.6, 1.6), (27.55, 0.5, 0.9)),
                              ("getraenke_hinten", "CAM_Getraenke_Hinten", (27.55, 18.2, 1.6), (27.55, 20.3, 0.9)),
                              ("getraenke_paletten", "CAM_Getraenke_Paletten", (6.0, 2.2, 1.7), (6.5, 4.6, 0.6))):
        cam(key, nm, loc, tgt, 15)
    sc.camera = CAMS["eingang"]

# =============================================================== Ausgabe
def viewport_light_shading():
    """Material-Vorschau ohne die >300 Szenenlichter (Studio-HDRI statt Szenenlicht) - deutlich fluessiger."""
    for scr in bpy.data.screens:
        for area in scr.areas:
            for sp in area.spaces:
                if sp.type == 'VIEW_3D':
                    sp.shading.type = 'MATERIAL'
                    sp.shading.use_scene_lights = False
                    sp.shading.use_scene_world = False
                    sp.clip_end = 500

def embed_rundgang():
    """rundgang.py als Text in die .blend legen (Register: laeuft beim Oeffnen, wenn Skripte erlaubt sind)."""
    src = os.path.join(HERE, "rundgang.py")
    if not os.path.exists(src):
        return
    t = bpy.data.texts.get("sparfix_rundgang.py") or bpy.data.texts.new("sparfix_rundgang.py")
    t.from_string(open(src, encoding="utf-8").read())
    t.use_module = True
    print("Rundgang eingebettet (F5 im 3D-Fenster)")

def save_blend(path):
    viewport_light_shading()
    bpy.ops.wm.save_as_mainfile(filepath=path)
    print("Gespeichert:", path)

def render_previews(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    sc = bpy.context.scene
    hide_top = [o for o in bpy.data.objects
                if o.name in ("ARCH_Roof", "ARCH_Ceiling", "ARCH_Ceiling_Back", "ENT_Vestibule_Roof",
                              "FW_Sign_Hanging", "FW_Sign_Text_S", "FW_Sign_Text_N", "FW_Sign_Ropes")
                or o.name.startswith(("FAC_PV_", "FAC_Skylight_", "FAC_Portal_", "FX_LED_Line", "FX_Sign_",
                                      "FX_Promo_Sign", "FX_Mirror", "FX_Spot_Round", "FX_Cooler_Blende",
                                      "FX_Freezer_Blende", "FX_Wall_Graphic", "FX_Checkout_Number",
                                      "ENT_Vestibule_Roof", "ENT_Downlight"))]
    only = os.environ.get("SPARFIX_RENDER_ONLY")
    if only == "alle":
        keys = list(CAMS)
    else:
        keys = [k for k in CAMS if k in (only.split(",") if only else DEFAULT_RENDERS)]
    for key in keys:
        for o in hide_top:
            o.hide_render = (key == "top")
        sc.camera = CAMS[key]
        sc.render.filepath = os.path.join(out_dir, f"{key}.png")
        bpy.ops.render.render(write_still=True)
        print("Gerendert:", sc.render.filepath)
    for o in hide_top:
        o.hide_render = False
    sc.camera = CAMS["eingang"]

def apply_scale():
    """Alle Skalierungen sind 1 - zur Sicherheit trotzdem anwenden (nur Single-User-Meshes)."""
    for o in bpy.data.objects:
        if o.type == 'MESH' and tuple(o.scale) != (1.0, 1.0, 1.0) and o.data.users == 1:
            o.data.transform(Matrix.Diagonal((*o.scale, 1)))
            o.scale = (1, 1, 1)

def export_glb(path):
    vl = bpy.context.view_layer
    for o in vl.objects:
        o.select_set(o.type == 'MESH' and not o.hide_render and o.visible_get())
    kw = dict(filepath=path, export_format='GLB', use_selection=True, export_apply=True,
              export_lights=False, export_cameras=False)
    try:
        bpy.ops.export_scene.gltf(**kw)
    except TypeError:
        bpy.ops.export_scene.gltf(filepath=path, export_format='GLB', use_selection=True)
    print("Exportiert:", path)

def self_check():
    print("---- Abnahme-Selbstcheck ----")
    bad = [o.name for o in bpy.data.objects if "lidl" in o.name.lower()]
    bad += [m.name for m in bpy.data.materials if "lidl" in m.name.lower()]
    for cu in bpy.data.curves:
        if getattr(cu, "body", "") and "lidl" in cu.body.lower():
            bad.append(cu.name)
    print("Markennamen gefunden:", bad or "keine")
    seen = set()
    for n, c in COLL.items():
        if c.name in seen:
            continue
        seen.add(c.name)
        print(f"  {c.name:18s} {len(c.objects):6d} Objekte")
    bb = [Vector(v) for o in bpy.data.objects if o.name in ("ARCH_Slab",)
          for v in o.bound_box]
    print("  Gebaeude-Bodenplatte:", round(max(v.x for v in bb) - min(v.x for v in bb), 2), "x",
          round(max(v.y for v in bb) - min(v.y for v in bb), 2), "m")
    nonp = [m.name for m in bpy.data.materials if m.use_nodes and
            not any(n.type == 'BSDF_PRINCIPLED' for n in m.node_tree.nodes)]
    print("  Materialien ohne Principled BSDF:", nonp or "keine")
    tmeshes = set(TPL.values())
    inst = [o for o in bpy.data.objects if o.type == 'MESH' and o.data in tmeshes
            and o.users_collection[0].name != "FIXTURE_TEMPLATES"]
    unused = [n for n, me in TPL.items() if me.users < 2]
    print(f"  Einrichtung: {len(TPL)} Vorlagen, {len(inst)} Linked Duplicates, ungenutzte Vorlagen: {unused or 'keine'}")
    rm_meshes = set(RM_TPL.values())
    rm_objs = list(COLL["READY_MEALS"].objects)
    not_linked = [o.name for o in rm_objs if o.data not in rm_meshes]
    tris = 0
    for o in rm_objs:
        o.data.calc_loop_triangles(); tris += len(o.data.loop_triangles)
    print(f"  Fertiggerichte: {len(rm_objs)} Objekte, nicht verlinkt: {not_linked or 'keine'}, Dreiecke: {tris}")
    for cname in ("HOUSEHOLD", "DRUGSTORE", "SWEETS_SNACKS", "DRINKS"):
        n, t, bad = dept_stats(cname)
        if n:
            print(f"  {cname}: {n} Objekte, nicht verlinkt: {bad or 'keine'}, Dreiecke: {t}")
    fwp = FW_STATS.get("mod")
    if fwp:
        fw_objs = list(COLL["FIREWORKS_PRODUCTS"].objects)
        tmeshes = {p["geo"].mesh for p in fwp.P_.values()}
        notl = [o.name for o in fw_objs if o.data not in tmeshes]
        unused = [pid for pid, p in fwp.P_.items() if p["geo"].mesh.users < 2 + (0 if p.get("studio_only") else 1)]
        print(f"  Feuerwerk: {len(fwp.P_)} Vorlagen, {len(fw_objs)} Linked Duplicates, nicht verlinkt: {notl or 'keine'}, "
              f"Dreiecke: {FW_STATS['tris']} (Budget 250000), Vorlagen ohne Ladenplatz: {unused or 'keine'}")
    print("  Materialien ohne MAT_-Praefix:", [m.name for m in bpy.data.materials
                                              if not m.name.startswith("MAT_")] or "keine")

# =============================================================== Grundriss-Abnahme (Abschnitt 7 / 8)
def free_paths():
    """Freie Wege nach Abschnitt 7: (Name, x0, x1, y0, y1)."""
    P = [("Frontgang", 1.3, 34.0, 1.0, 3.3),
         ("Gang Kuehlwand", 1.3, 3.7, 1.0, FRZ_FRONT_Y),
         ("Gang O&G/G3", 3.7, 34.4, 5.9, 8.5),
         ("Gang G3/G2", 20.7, 34.4, 9.5, 12.1),
         ("Gang G2/G1", 20.7, 34.4, 13.1, 15.7),
         ("Gang G1/hinten", 11.0, 19.7, 16.7, FRZ_FRONT_Y),
         ("Gang G1/hinten rechts", 19.7, 34.4, 16.7, 19.8),
         ("Warteraum", 34.4, CHK_X0, 4.3, 19.8),
         ("Ausgangsgang vorn", 39.6, SX1, SY0, 4.3),
         ("Ausgangsgang", CHK_X1, SX1, 4.3, SY1)]
    for i, y in enumerate(CHK_Y):
        P.append((f"Kassengang K{i + 1}", CHK_X0, CHK_X1, y - 2.1, y - 0.5))          # 1.6 m am Kassenregal
        P.append((f"Kassengang K{i + 1} (2.0)", CHK_X0 + G_LEN, CHK_X1, y - 2.5, y - 0.5))
    return P

def world_bbox(o):
    vs = [o.matrix_world @ Vector(c) for c in o.bound_box]
    return (min(v.x for v in vs), max(v.x for v in vs), min(v.y for v in vs), max(v.y for v in vs),
            min(v.z for v in vs), max(v.z for v in vs))

def layout_check():
    """Bounding-Box-Pruefung: nichts Stehendes (Unterkante < 2.0 m) in den freien Wegen. Toleranz 5 cm."""
    print("---- Grundriss v4: Abnahme ----")
    skip_coll = {"ARCH", "FACADE", "EXTERIOR", "LIGHTS", "FIXTURE_TEMPLATES", "PRODUCT_TEMPLATES", "LAGER"}
    tol = 0.05
    hits = {}
    paths = free_paths()
    for o in bpy.data.objects:
        if o.type != 'MESH' or not o.users_collection:
            continue
        cn = o.users_collection[0].name
        if cn in skip_coll or o.name.startswith(("CART_", "FX_Floor_Sticker")):
            continue
        x0, x1, y0, y1, z0, z1 = world_bbox(o)
        if z0 > 2.0 or z1 < 0.05:
            continue
        for nm, a, b, c, d in paths:
            if min(x1, b) - max(x0, a) > tol and min(y1, d) - max(y0, c) > tol:
                hits.setdefault(nm, []).append(o.name)
    for nm, *_ in paths:
        lst = hits.get(nm, [])
        if lst and all(n.startswith("FX_Checkout_K") for n in lst):
            print(f"  HINW {nm:26s} Kassierplatz (Stuhl) von {lst[0][-2:]} ragt ~0.65 m hinein - die Karte hat "
                  f"keine Tiefe fuer den Kassierplatz (Tisch 1.0 + Gang 2.0 = Raster 3.0)")
            continue
        print(f"  {'OK  ' if not lst else 'FEHL'} {nm:26s}" + ("" if not lst else f" {len(lst)}: {lst[:6]}"))
    f = bpy.data.objects["ARCH_Floor_Sales"]
    x0, x1, y0, y1, _, _ = world_bbox(f)
    print(f"  Verkaufsraum {x1 - x0:.1f} x {y1 - y0:.1f} m ({(x1 - x0) * (y1 - y0):.0f} m2)")
    print(f"  Eingang Front x {DOORS_FRONT[0]}, Ausgang Front x {DOORS_FRONT[1]} (ganz rechts), "
          f"Kassen x {CHK_X0}-{CHK_X1}, Band am Westende")
    gaps = [round(b - a, 2) for a, b in zip([5.9, 9.5, 13.1, 16.7], [8.5, 12.1, 15.7, FRZ_FRONT_Y])]
    print(f"  Gondeln quer (x): {', '.join(GONDOLAS)}; Gangbreiten {gaps} m")
    print(f"  Zonen: " + ", ".join(f"{z} {len(COLL[z].objects)}" for z in ZONES))
    if FIT_LOG:
        print(f"  Stapel an niedrigere Boeden angepasst ({len(FIT_LOG)}):")
        for l in FIT_LOG[:40]:
            print("    ", l)
    return hits

# =============================================================== 10. Ablauf
def build_fw_products():
    """Feuerwerksartikel nach Anleitung 'blender-produkte-feuerwerk2' (Module fw_core / fw_draw / fw_motifs / fw_products):
    Etiketten in der Szene LABEL_STUDIO (Eevee), ein Texture-Atlas 4096 x 4096, Vorlagen in PRODUCT_TEMPLATES,
    im Laden nur Linked Duplicates in der Collection FIREWORKS_PRODUCTS."""
    import sys
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    import fw_products
    c = bpy.data.collections.new("FIREWORKS_PRODUCTS")
    COLL["WAREN"].children.link(c)
    COLL["FIREWORKS_PRODUCTS"] = c
    ctx = dict(coll=c, template_coll=COLL["PRODUCT_TEMPLATES"], baskets=FW_BASKETS, displays=FW_DISPLAYS, hooks=FW_HOOKS,
               chests=FW_CHESTS, label_dir=os.path.join(HERE, "fw_labels"), atlas_path=os.path.join(HERE, "fw_atlas.png"))
    FW_STATS["tris"] = fw_products.build_fireworks_products(ctx)
    FW_STATS["mod"] = fw_products
    return c

FW_STATS = {}

clear_scene(); make_collections(); mats = make_materials()
build_shell(); build_fixtures(); build_ready_meals(); build_household(); build_drugstore(); build_sweets_snacks(); build_drinks(); build_facade(); build_entrance(); build_fireworks()
build_fw_products()
build_backroom(); build_carts(); build_exterior()
setup_lights_world(); add_cameras(); embed_rundgang()
blend_path = os.path.join(HERE, "sparfix.blend")
save_blend(blend_path)
if RENDER:
    render_previews(RENDER_DIR)
    if os.environ.get("FW_NOSTUDIO") is None:
        FW_STATS["mod"].build_studio(os.path.join(RENDER_DIR, "feuerwerk_studio.png"))
else:
    FW_STATS["mod"].build_studio(os.path.join(RENDER_DIR, "feuerwerk_studio.png"), render=False)
apply_scale()
export_glb(os.path.join(HERE, "sparfix.glb"))
save_blend(blend_path)
self_check()
layout_check()
print("Objekte:", len(bpy.data.objects), "| Meshes:", len(bpy.data.meshes))
print("FERTIG")
