# World Champion: Beipack 10 cm weiter zum Tuetenende (unter das Deutschland-Band, wie im Video)
P = r"C:\Users\Fabian\lidl-blender\fw_products.py"
s = open(P, encoding="utf-8").read()
a = s.index("    def wc_extra(g, Wf):")
b = s.index('    rocket_bag("R64"', a)
blk = s[a:b]
for old, new in (("lying_cyl(g, 86,", "lying_cyl(g, 96,"), ("lying_box(g, 76,", "lying_box(g, 86,"),
                 ("lying_cyl(g, 80,", "lying_cyl(g, 90,"), ("Translation((66,", "Translation((76,"),
                 ("lying_box(g, 66,", "lying_box(g, 76,"), ("lying_cyl(g, 50,", "lying_cyl(g, 60,")):
    if old not in blk:
        raise SystemExit("NICHT GEFUNDEN: " + old)
    blk = blk.replace(old, new)
s = s[:a] + blk + s[b:]
open(P, "w", encoding="utf-8").write(s)
print("OK gepatcht 2")
