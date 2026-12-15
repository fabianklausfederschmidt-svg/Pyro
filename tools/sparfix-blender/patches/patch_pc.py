P = [
('nz.inputs["Scale"].default_value = 35.0; nz.inputs["Detail"].default_value = 6.0', 'nz.inputs["Scale"].default_value = 9.0; nz.inputs["Detail"].default_value = 2.0', 1),
('bp.inputs["Strength"].default_value = 0.35; bp.inputs["Distance"].default_value = 0.003', 'bp.inputs["Strength"].default_value = 0.2; bp.inputs["Distance"].default_value = 0.004', 1),
('sl = add_light("Streif%d" % k, "AREA", (lx, ly, 0.9), 35, 0.04)', 'sl = add_light("Streif%d" % k, "AREA", (lx, ly, 0.9), 8, 0.04)', 1),
]
p = r"C:\Users\Fabian\lidl-blender\feuerwerk-test\feuerwerk_test.py"
s = open(p, encoding="utf-8", newline="").read().replace("\r\n", "\n")
for o, n, c in P:
    print("PATCH", s.count(o), c); s = s.replace(o, n)
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("PATCH FERTIG")
