# Testlauf nur fuer die Feuerwerk-Vorlagen (ohne Laden):
#   blender --background --python fw_test.py
# Erzeugt fw_labels/*.png, fw_atlas.png, feuerwerk-test/fw_templates.blend und (ohne FW_NOSTUDIO) renders/feuerwerk_studio.png
import bpy, sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
bpy.ops.wm.read_factory_settings(use_empty=True)
t0 = time.time()
import fw_products as F
F.build_templates(os.path.join(HERE, "fw_labels"), os.path.join(HERE, "fw_atlas.png"))
print("Vorlagen fertig nach %.0f s" % (time.time() - t0))
tc = bpy.data.collections.new("PRODUCT_TEMPLATES")
bpy.context.scene.collection.children.link(tc)
tris = 0
for pid in F.ORDER:
    me = F.P_[pid]["geo"].mesh
    o = bpy.data.objects.new(F.P_[pid]["name"], me)
    tc.objects.link(o)
    me.calc_loop_triangles()
    n = len(me.loop_triangles); tris += n
    print("  %-6s %-42s %6d Dreiecke  %5.1f x %5.1f x %5.1f cm" % (pid, F.P_[pid]["name"], n, F.P_[pid]["B"], F.P_[pid]["T"], F.P_[pid]["H"]))
print("Vorlagen: %d, Dreiecke gesamt %d" % (len(F.ORDER), tris))
os.makedirs(os.path.join(HERE, "renders"), exist_ok=True)
F.build_studio(os.path.join(HERE, "renders", "feuerwerk_studio.png"), render=os.environ.get("FW_NOSTUDIO") is None)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "feuerwerk-test", "fw_templates.blend"))
print("FERTIG nach %.0f s" % (time.time() - t0))
