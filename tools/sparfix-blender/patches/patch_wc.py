# World Champion: Tuete groesser (Fabian 14.12.2026, Masse nach Auspack-Video 198-206 s)
import shutil, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fw_products.py")
shutil.copy(P, P + ".vor_wc_14-12.bak")
s = open(P, encoding="utf-8").read()
reps = [
    ("def rocket_bag(pid, oname, Lb, w0, w1, t0, card, rockets, film_draw, card_draw, extra=None, spread=None, layers=2):",
     "def rocket_bag(pid, oname, Lb, w0, w1, t0, card, rockets, film_draw, card_draw, extra=None, spread=None, layers=2, t1=2.0):"),
    ("Wf, Tf = bag(g, Lb, w0, w1, t0, 2.0, card,", "Wf, Tf = bag(g, Lb, w0, w1, t0, t1, card,"),
    ('F.rect(0, L * 0.42, w, 3.0, "#000000"); F.rect(0, L * 0.42 + 3, w, 3.0, "#DD0000"); F.rect(0, L * 0.42 + 6, w, 3.0, "#FFCE00")',
     'F.rect(0, L * 0.42, w, 5.0, "#000000"); F.rect(0, L * 0.42 + 5, w, 5.0, "#DD0000"); F.rect(0, L * 0.42 + 10, w, 5.0, "#FFCE00")'),
    ("siegel(F, w / 2, L * 0.42 + 4.5, 6.0)", "siegel(F, w / 2, L * 0.42 + 7.5, 8.0)"),
    ('rocket_bag("R64", "R64_World_Champion", 95.0, 32.0, 18.0, 8.0, 9.0, [(R, 12.0) for R in wcr], wc_film, wc_card, wc_extra,\n               spread=26.0, layers=1)',
     'rocket_bag("R64", "R64_World_Champion", 110.0, 34.0, 26.0, 12.0, 9.0, [(R, 12.0) for R in wcr], wc_film, wc_card, wc_extra,\n               spread=29.0, layers=1, t1=9.0)'),
]
for a, b in reps:
    n = s.count(a)
    if n != 1:
        raise SystemExit("NICHT GEFUNDEN (%d): %s" % (n, a[:70]))
    s = s.replace(a, b)
open(P, "w", encoding="utf-8").write(s)
print("OK gepatcht")

