# fw_products.py - alle Feuerwerksartikel nach "blender-produkte-feuerwerk2.md" (13.12.2026)
# Aufruf aus build_sparfix.py:  fw_products.build_fireworks_products(ctx)
# Reine 3D-Requisiten (geschlossene Packungen, Attrappen) - keine Funktion, kein Innenleben.
import bpy, bmesh, math, os, random
from mathutils import Matrix, Vector
import fw_core
from fw_core import Label, Studio, Geo, col_mat, atlas_mat, xf, text_w, mix, dark, light, CM, GLOSS, MATT, FILM, METAL, HOLO
from fw_draw import *
from fw_motifs import *

ST = None
P_ = {}          # pid -> dict(geo, B, T, H, name, kind)
ORDER = []

def S(key, kind=GLOSS):
    return (key, kind)

def reg(pid, g, B, T, H, kind="box", **kw):
    P_[pid] = dict(geo=g, B=B, T=T, H=H, kind=kind, name=g.name, **kw)
    ORDER.append(pid)

def C(hexc, r=0.5, m=0.0, **kw):
    return col_mat(hexc, r, m, **kw)

# =================================================================== Grundbauarten
def mk_box(pid, oname, B, T, H, faces, kind=GLOSS, standfuss=False, bevel=True, extra=None):
    g = Geo("FWP_" + oname, ST)
    f2 = {k: (S(v, kind) if isinstance(v, str) else v) for k, v in faces.items()}
    z0 = 0.0
    if standfuss:
        pm = C("#B8A07A", 0.7)
        g.box(B + 2, T + 2, 0.4, {k: pm for k in "fblrtu"})
        z0 = 0.4
    g.box(B, T, H, f2, (0, 0, z0))
    if bevel:
        g.bevel(0.15)
    if extra:
        extra(g, z0)
    reg(pid, g, B + (2 if standfuss else 0), T + (2 if standfuss else 0), H + z0)
    return g

def W_bat(pid, oname, B, T, H, P):
    """WECO-Batterie, Layout W (10.14 / 10.19)."""
    L = Label(ST, pid + "_f", B, H, weight=1.0); w_front(L, P)
    Sd = Label(ST, pid + "_l", T, H, weight=0.6); w_side(Sd, P)
    Tp = Label(ST, pid + "_t", B, T, weight=0.6); w_top(Tp, P)
    return mk_box(pid, oname, B, T, H, dict(f=pid + "_f", l=pid + "_l", t=pid + "_t", r="W_right", b="W_back", u=C("#B8A07A", 0.7)),
                  standfuss=True)

def CBP(pid, oname, P, B=60, T=20, H=15):
    L = Label(ST, pid + "_f", B, H, weight=1.0); cbp_front(L, P)
    Tp = Label(ST, pid + "_t", B, T, weight=0.6); cbp_top(Tp, P)
    return mk_box(pid, oname, B, T, H, dict(f=pid + "_f", t=pid + "_t", l="CBP_left", r="CBP_left", b="CBP_back", u=C("#2A1A3A", 0.5)))

def N_bat(pid, oname, B, T, H, P):
    L = Label(ST, pid + "_f", B, H, weight=1.0); n_front(L, P)
    Sd = Label(ST, pid + "_l", T, H, weight=0.6); n_side(Sd, P)
    Tp = Label(ST, pid + "_t", B, T, weight=0.6); n_top(Tp, P)
    return mk_box(pid, oname, B, T, H, dict(f=pid + "_f", l=pid + "_l", r=pid + "_l", t=pid + "_t", b="N_back", u=C("#F2EEE2", 0.5)))

def E_bat(pid, oname, B, T, H, P):
    L = Label(ST, pid + "_f", B, H, weight=1.0); e_front(L, P)
    Sd = Label(ST, pid + "_r", T, H, weight=0.5); e_side(Sd, P)
    Tp = Label(ST, pid + "_t", B, T, weight=0.5); e_top(Tp, P)
    return mk_box(pid, oname, B, T, H, dict(f=pid + "_f", r=pid + "_r", l=pid + "_r", t=pid + "_t", b="E_back", u=C("#1E2A5A", 0.6)),
                  kind=MATT)

RAINBOW = ["#E2232A", "#F28C1A", "#FFE000", "#2BB34A", "#1FB5A8", "#3A5BD9", "#8A3FC8"]

def grad_letters(t, c0, c1):
    n = max(1, len(t) - 1)
    return [mix(c0, c1, i / n) for i in range(len(t))]

# =================================================================== WECO-Batterien
def build_weco():
    W_bat("W01", "W01_Deamon_Drums", 28, 23, 21, dict(
        motif=m_deamon, name=[("DEAMON", "#5A0A1E", WHITE), ("DRUMS", WHITE, "#5A0A1E")], nx=0.45, nsize=0.13, art="XXL-Multi-Effekt-Batterie",
        band=("#1FB57A", "#2347B8"), shots=42, sec=50, m=40, bot="#4A0A14", box="#7A1E2A", rings=(7, 6, 2.6), cal="20 mm",
        g="347 g", fan=True, side_bg="#4A1A6A", fx=(WHITE, "#F2E6C8"), seed=11,
        fxtext="Große Brokat-Buketts mit farbigen Sternen, sowie Gold-, Wirbel- und Pfeifen-Effekte"))
    W_bat("W02", "W02_Big_Bang", 10, 10, 11, dict(
        motif=m_bigbang, name=[("BIG", "#2FB5A5", WHITE), ("BANG", grad_letters("BANG", "#6B2A86", "#F28C1A"), WHITE)],
        art="Knister-Leuchtstern-Batterie", flag="#F28C1A", qr="#F28C1A", shots=16, sec=20, m=25, rings=(3, 3, 1.6), cal="14 mm",
        top_bg="#E8D8B8", ring="#1A1A1A", ring_in="#0A0A0A", acc="#1FB5A8", box="#1FB5A8", fx=("#FFD27A", "#2BB34A"), seed=12,
        fxtext="Leuchtsterne in Rot & Grün mit Knistereffekt", side_bg="#1E7C7A"))
    W_bat("W03", "W03_Discovery", 10, 10, 11, dict(
        motif=m_discovery, name=[("DISCOVERY", WHITE, "#2347B8")], art="Feuertopf-Kombinations-Batterie", shots=16, sec=20, m=35,
        rings=(3, 3, 2.4), cal="14 mm", acc="#2347B8", box="#2347B8", fx=("#E2232A", "#FFD27A"), seed=13, nrot=15,
        fxtext="Knatter-Feuertöpfe kombiniert mit Buketts in Gold, Rot, Grün und Gelb mit Popping Stars.", side_bg="#14285A"))
    W_bat("W04", "W04_Flashback", 16, 15, 11, dict(
        motif=m_flashback, name=[("FLASHBACK", ["#E2232A"] * 4 + ["#2BB34A"] * 5, WHITE)], art="Leuchtkometen-Crackling-Batterie",
        flag="#E2232A", shots=100, sec=35, m=25, rings=(10, 10, 1.2), cal="8 mm", acc="#2BB34A", box="#2BB34A", seed=14,
        fx=("#E2232A", "#2BB34A"), fxtext="Knisternde Feuertöpfe mit roten und grünen Leuchtkugeln", nrot=12))
    W_bat("W05", "W05_Matrix", 25, 18, 14, dict(
        motif=m_matrix, name=[("MATRIX", "#CFEFFF", "#2347B8")], art="Multi-Effekt-Fächer-Batterie", band="#FFE600", band_tc=BLACK,
        shots=54, sec=30, m=60, rings=(9, 6, 2.4), small=1.4, cal="15 mm", fan=True, acc="#6FB8E8", box="#2A5A8A", seed=15,
        fx=("#FFD27A", "#FFFFFF"), side_bg="#0A1020",
        fxtext="Rote & grüne Knister-Kometen, gefolgt von schrillen Pfeifen und brillanten Goldflimmer-Buketts mit Knister-Effekt."))
    W_bat("W06", "W06_Essence_of_Fire", 30, 25, 22, dict(
        motif=m_essence, name=[("ESSENCE", "#E2541E", WHITE), ("OF FIRE", WHITE, "#E2541E")], art="XXL Multi-Effekt-Fächer-Batterie",
        band="#F57C1F", shots=52, sec=45, m=45, rings=(8, 6, 2.8), cal="20 mm", g="bis 416 g", gbox="#F57C1F", fan=True,
        acc="#F57C1F", box="#F57C1F", seed=16, fx=("#E83E8C", "#2BB34A"), bot="#2A1205",
        fxtext="Herrliche Multicolor-Leuchtsternbuketts, abwechselnd mit Blinksternen in Rot und Silber, gefächerte Goldweiden und Salven aus Titanium-Gold-Palmen mit Silber-Chrysanthemen!"))
    W_bat("W07", "W07_Fire_and_Ice", 29, 22, 18, dict(
        motif=m_fireice, name=[("FIRE", "#D7192B", WHITE), ("& ICE", [WHITE, WHITE, "#8FD3F5", "#8FD3F5", "#8FD3F5"], WHITE)],
        art="XXL Multi-Effekt-Blinker-Batterie", flag="#D7192B", shots=48, sec=35, m=40, rings=(8, 6, 2.6), cal="20 mm", g="336 g",
        acc="#D7192B", box="#2E6AB8", seed=17, fx=("#2BB34A", WHITE),
        side=lambda L, x, y, w, h: (grad(L, x, y, w, h, "#B3200E", "#F28C1A", 6), flames(L, x, x + w, y, h * 0.5, FIRE, 4, 3)),
        fxtext="Silberschweif-Buketts mit Blink-Weiß, Brokat-Kronen und Blinksterne in Grün & Gold. Salve mit Chrysanthemen-Effekt"))
    W_bat("W08", "W08_Daredevil", 26, 22, 18, dict(
        motif=m_daredevil, name=[("DARE", WHITE, BLACK), ("DEVIL", "#E2541E", BLACK)], art="XXL-Knister-Bukett-Fächer-Batterie",
        shots=31, sec=35, m=40, rings=(6, 5, 3.1), cal="25 mm", g="485 g", fan=True, acc="#6B4526", box="#8A5A30", seed=18,
        nrot=15, fx=("#E2232A", "#2BB34A"), side_bg="#3A2414",
        fxtext="Leuchtintensive Knister-Kometen mit Blau, Blinkstern-Buketts in Rot und Grün sowie große Goldflimmerbuketts; teilweise in Fächerform geschossen."))
    W_bat("W09", "W09_Rainbow_Sky", 26, 22, 18, dict(
        motif=m_rainbow, name=[("RAINBOW", RAINBOW, WHITE), ("SKY", "#C8A8F8", WHITE)], art="XXL-Multi-Effekt-Fächer-Batterie",
        flag="#2347B8", band="#1FB5A8", shots=30, sec=30, m=50, rings=(6, 5, 3.1), cal="25 mm", g="381 g", fan=True, seed=19,
        fx=("#E2232A", "#3A5BD9"), side_bg="#05060C",
        fxtext="Großkalibrige Bombetten mit Farbwechsel-Leuchtsternen, Goldweiden-Salven mit Blinkrot, Buketts in Orange mit Blinkgrün und finaler Goldpalmen-Salve"))
    W_bat("W10", "W10_The_New_Beastmaster", 22, 22, 23, dict(
        motif=m_beast, name=[("THE NEW", "#D7192B", WHITE), ("BEASTMASTER", WHITE, BLACK)], art="XXL-3-Stufen-Power-Batterie",
        band="#C8201E", shots_txt=[("18", "SCHUSS"), ("54", "EFFEKTE")], shots=18, sec=30, m=55, rings=(3, 3, 3.6), cal="30 mm",
        g="432 g", fan=True, acc="#C8201E", box="#C8201E", seed=20, nrot=15, fx=(WHITE, "#8A3FC8"), side_bg="#1A2028",
        fxtext="Popping Star Feuertopf, Palmen-Effekte und Sterne, in 3-Stufen geschossen"))
    W_bat("W11", "W11_Stormy_Flash", 18, 16, 17, dict(
        motif=m_stormy, name=[("STORMY", grad_letters("STORMY", "#E8E000", "#8A8A00"), BLACK), ("FLASH", WHITE, BLACK)],
        art="Wirbel-Batterie", shots=13, sec=25, m=40, rings=(3, 3, 3.6), cal="30 mm", g="243 g", acc="#C8B800", box="#5A5A2A",
        seed=21, fx=(WHITE, "#C8CCD4"), side_bg="#8A909C",
        fxtext="Herrliche Silber-Wirbel Kometen gefolgt von Blinksterne-Buketts in Rosa, Orange und Blinkweiß."))
    W_bat("W16", "W16_Big_Surprise", 29, 22, 18, dict(
        motif=m_bigsurprise, name=[("BIG", "#D7192B", BLACK), ("SURPRISE", WHITE, BLACK)], art="XXL-Multi-Effekt-Batterie",
        band="#C8201E", shots=51, sec=35, m=40, rings=(8, 6, 2.6), cal="20 mm", g="400 g", fan=True, acc="#D7192B", box="#D7192B",
        seed=22, fx=(PINK, "#FFD27A"), side=m_bigsurprise,
        fxtext="Silber-, Grün- und Gold-Blinker, herrliche Sterne, Silber Wirbel und Silber Kronen"))
    W_bat("W17", "W17_Viking", 10, 10, 11, dict(
        motif=m_viking, name=[("VIKING", grad_letters("VIKING", "#FFE000", "#E8601A"), WHITE)], art="Multicolor-Knister-Batterie",
        flag="#2347B8", band=PINK, shots=16, sec=20, m=30, rings=(3, 3, 2.4), cal="16 mm", acc="#2347B8", box="#2347B8", seed=23,
        fx=("#2BB34A", "#FFD27A"), side_bg="#2347B8",
        fxtext="Leuchtbuketts mit roten, grünen und blauen Sternen sowie Knistereffekt"))
    W_bat("W18", "W18_Heavens_Glow", 14, 14, 13, dict(
        motif=m_heavens, name=[("HEAVEN'S", "#F28C1A", WHITE), ("GLOW", "#D8F8F8", "#3A8A8A")], art="Multicolor-Goldpalmen-Batterie",
        shots=36, sec=40, m=30, rings=(6, 6, 1.9), cal="18 mm", acc="#1FB5A8", box="#1FB5A8", seed=24, fx=("#FFD27A", "#3A5BD9"),
        side_bg="#C8E8F0", fxtext="Herrliche Goldpalmen mit blauen, gelben, roten und grünen Leuchtsternen mit finalisierender Crackling-Wolke"))
    W_bat("W19", "W19_Final_Countdown", 32, 22, 18, dict(
        motif=m_finalcd, name=[("FINAL", "#D7192B", WHITE), ("COUNTDOWN", WHITE, BLACK)], art="XXL-Multi-Effekt-Fächer-Batterie",
        band="#C8201E", shots=72, sec=60, m=40, rings=(9, 8, 2.6), cal="20 mm", g="493 g", fan=True, acc="#D7192B", box="#D7192B",
        seed=25, nrot=12, fx=(PINK, WHITE), side_bg="#2A5A60", fxtext="Große Palmen, rote und blaue Sterne"))
    W_bat("W20", "W20_Gargoyle", 12, 12, 12, dict(
        motif=m_gargoyle, name=[("GARGOYLE", "#EEF2F4", "#3A3A3A")], art="Brokat-Glitzer-Batterie", flag="#1FB5A8", band="#1FB5A8",
        shots=16, sec=20, m=40, rings=(3, 3, 2.2), cal="20 mm", top_bg="#E8D8B8", ring="#1A1A1A", ring_in="#0A0A0A",
        acc="#1FB5A8", box="#1FB5A8", seed=26, fx=("#2BB34A", PINK), side_bg="#3A5A5C", fxtext="Silber-Glitzer mit rotem Brokat",
        extra=lambda L, w, h: L.rect(w * 0.03, h * 0.44, w * 0.6, h * 0.14, "#B01A1A") if False else None))
    W_bat("W21", "W21_Skyfall", 21, 21, 24, dict(
        motif=m_skyfall, name=[("SKYFALL", WHITE, PINK)], art="XXL-Glitter-Effekt-Batterie", band="#C8201E", shots=20, sec=40,
        m=60, rings=(5, 4, 3.8), cal="30 mm", g="472 g", acc=PINK, box="#7A1E2A", seed=27, fx=(WHITE, PINK), side=m_skyfall,
        fxtext="Brokat-Kometen mit Blinksternen und goldenen Horse-Tail-Effekten"))
    W_bat("W22", "W22_Trinity_of_Fire", 19, 17, 14, dict(
        motif=m_trinity, name=[("TRINITY", "#E0201A", WHITE), ("OF FIRE", WHITE, BLACK)], art="Multi-Effekt-Fächer-Batterie",
        band="#C8201E", shots=24, sec=20, m=45, rings=(6, 4, 2.6), cal="20 mm", g="204 g", fan=True, acc="#E0201A", box="#A01A10",
        seed=28, fx=(PINK, WHITE), side=lambda L, x, y, w, h: fire_bg(L, x, y, w, h, 5),
        fxtext="Rote Blinkstern-Buketts, Wirbel Aufstieg, Gold-Glitter-Effekte und Crackling"))
    W_bat("W23", "W23_Standing_Ovation", 31, 21, 16, dict(
        motif=m_ovation, name=[("STANDING", "#E0305A", WHITE), ("OVATION", WHITE, BLACK)], art="XXL-Brokat-Effekt-Batterie",
        band="#F28C1A", shots=60, sec=60, m=55, rings=(10, 6, 2.6), cal="20 mm", g="487 g", acc=PINK, box="#8A1A5A", seed=29,
        fx=("#FFD27A", WHITE), side_bg="#7A2A8A", fxtext="Wuchtige Brokat-Buketts mit bunten Sternen, Falling Leaves und Gold-Glitter"))
    W_bat("W24", "W24_Gold_Dust", 12, 12, 14, dict(
        motif=m_golddust, name=[("GOLD", "#F2C84A", WHITE), ("DUST", WHITE, BLACK)], art="Gold-Bukett Batterie", band="#3A2A1A",
        shots=16, sec=20, m=40, rings=(4, 4, 2.2), cal="18 mm", acc="#C89A2A", box="#8A5A1E", seed=30, fx=("#FFD27A", WHITE),
        side_bg="#8A5A1E", fxtext="Große Gold-Glitter-Buketts mit Gold-Schweif Aufstieg"))
    # Fontaenen-Batterie in W-Bauart
    W_bat("F03", "F03_Outburst", 13, 13, 16, dict(
        motif=lambda L, x, y, w, h: (fire_bg(L, x, y, w, h, 9, "#5A0A05"), nebula(L, x + w * 0.5, y + h * 0.6, w * 0.5, h * 0.4, ("#8A8A8A", "#6A6A6A"), 3, 4)),
        name=[("OUTBURST", grad_letters("OUTBURST", "#FFE000", "#F28C1A"), "#6A1A0A")], art="Fontänen-Batterie", flag="#C8201E",
        band="#C8201E", shots_txt=[("80", "SEK.")], shots=80, sec=80, m=8, rings=(4, 4, 2.0), cal="15 mm", g="240 g", acc="#C8201E",
        box="#5A0A05", seed=31, fx=("#FFD27A", WHITE), side=lambda L, x, y, w, h: fire_bg(L, x, y, w, h, 8, "#5A0A05"),
        fxtext="Rote & grüne Sterne mit Knatter in Silber, violette & goldene Chrysanthemen-Effekte, blaue Sterne sowie eine Gold-Fontäne"))
    # Verbund (CBP)
    CBP("W13", "W13_Rising_Colours", dict(motif=m_rising, name=[("RISING", "#E0F0FF", "#2347B8"),
        ("COLOURS", ["#3A6FD8", "#8A3FC8", "#FFE000", PINK, "#3A6FD8", "#8A3FC8", "#FFE000"], WHITE)], shots=93, sec=110, g="993 g"))
    CBP("W14", "W14_Magic_Dance", dict(motif=m_magicdance, name=[("MAGIC", grad_letters("MAGIC", "#E6007E", "#D7192B"), WHITE),
        ("DANCE", "#E8E8F0", "#3A3A3A")], shots=82, sec=75, g="418 g"))
    CBP("W15", "W15_Daybreak", dict(motif=m_daybreak, name=[("DAYBREAK", "#8B3FC7", WHITE)], shots=153, sec=70, g="542 g", acc="#8B3FC7"))
    build_gameshow()

def build_gameshow():
    B, T, H = 48, 28, 28
    L = Label(ST, "W12_f", B, H)
    m_gameshow(L, 0, 0, B, H)
    L.text("GAME", 12, 22.5, 4.0, RAINBOW[:4], outline=WHITE, ow=0.08)
    L.text("SHOW", 24, 22.5, 4.0, WHITE, outline=PINK, ow=0.08)
    scanwatch(L, 2, 13, 3.4)
    cbp_blocks(L, 1.5, 3, 9, 7)
    flag_de(L, 40, 25.6, 2, 1.4); L.text("CREATED IN GERMANY", 42.3, 25.8, 0.6, WHITE, italic=False)
    weco_logo(L, 41, 21.6, 6, box=False, txt_col=WHITE)
    L.text("148 EFFEKTE", 2, 0.6, 1.6, WHITE, outline=PINK)
    L.rect(0, 0, B, 0.2, "#8A8A8A")
    Sd = Label(ST, "W12_l", T, H, "#5A2A6A", weight=0.6)
    flag_de(Sd, 1, 25.5, 2, 1.4); Sd.text("CREATED IN GERMANY", 3.4, 25.7, 0.55, WHITE, italic=False)
    Sd.circle(23, 24, 2.4, NICO_Y, 20); Sd.text("Zünd-Logik", 23, 23.8, 0.6, BLACK, align="CENTER", italic=False)
    for i, n in enumerate((12, 80, 16)):
        y = 18 - i * 5.0
        Sd.text("%d." % (i + 1), 1.0, y, 2.0, NICO_Y)
        Sd.text("1 × %d Schuss" % n, 3.6, y + 0.4, 1.0, WHITE)
        round_photo(Sd, 12.5, y + 1.0, 1.2, ("#FFD27A", WHITE), i)
        round_photo(Sd, 15.5, y + 1.0, 1.2, (PINK, WHITE), i + 3)
    cbp_blocks(Sd, 18, 5, 8, 9)
    barcode(Sd, 1, 0.5, 2.0, 4.0)
    Sd.text("Effekthöhe: ca. 50 m / Brenndauer: ca. 60 Sek.", 4, 1, 0.6, WHITE, italic=False)
    Tp = Label(ST, "W12_t", B, T, "#2A1240", weight=0.6)
    Tp.rect(2, 18, 9, 5, PINK); Tp.text("insgesamt ca.", 2.5, 21.3, 0.8, WHITE, italic=False); Tp.text("403 g", 2.5, 18.8, 2.0, WHITE)
    cbp_blocks(Tp, 2, 6, 9, 9, ring="#A0A0A0")
    Tp.text("GAME", 16, 12, 5, RAINBOW[:4], outline=WHITE); Tp.text("SHOW", 16, 6.5, 5, WHITE, outline=PINK)
    Tp.text("148 EFFEKTE", 15, 2, 1.8, WHITE, outline=PINK)
    siegel(Tp, 42, 22, 3.2); weco_logo(Tp, 38, 13, 7)
    for i, c in enumerate((PINK, "#7ACB2A", PINK)):
        Tp.rect(38 + i * 2.2, 4 + (i % 2) * 2.2, 2, 2, c)
    mk_box("W12", "W12_Game_Show", B, T, H, dict(f="W12_f", l="W12_l", r="W12_l", t="W12_t", b="CBP_back", u=C("#2A1240")))

# =================================================================== NICO + ALBERT
def build_nico_albert():
    N_bat("N01", "N01_Black_Moon_Burn", 33, 20, 20, dict(
        motif=m_blackmoon, name=[("BLACK", "#E9E2C8", "#5A4A20"), ("MOON", "#D8CCA0", "#5A4A20"), ("BURN", "#C8B47A", "#5A4A20")],
        nsize=0.15, ny=0.5, shots=("66", "Schuss"), band="Effektdauer ca. 40 Sek. · Effekthöhe ca. 30 m", tri="bis 500 g Explosivmasse",
        rings=(6, 4, 2.4), sec=40, m=30, seed=41, fx=("#E2232A", "#FFD27A"),
        fxtext="Rot-goldene Sterne und weiße Fontänen, gefolgt von roten Buketts mit Knister-Effekt."))
    N_bat("N02", "N02_Horizon_Shaker", 42, 20, 18, dict(
        motif=m_horizon, name=[("HORIZON", grad_letters("HORIZON", "#22C4D6", "#E83E8C"), WHITE),
                               ("SHAKER", grad_letters("SHAKER", "#E83E8C", "#FFD200"), WHITE)], nsize=0.2, ny=0.55,
        shots=("110", "Effekte"), band="Effektdauer: ca. 40 Sek. • Effekthöhe ca. 35 m", tri="bis 500 g Explosivmasse",
        rings=(6, 4, 2.4), sec=40, m=35, seed=42, fx=("#FFD27A", "#2BB34A"), fxtext="Gold-, Rot-Grün- und Weiß-Effekte in Fächerform."))
    N_bat("N03", "N03_Jokers_Inferno", 15, 15, 14, dict(
        motif=m_joker, name=[("JOKERS", WHITE, BLACK, 0.5), ("INFERNO", "#7CFF4A", BLACK)], nsize=0.17, ny=0.2,
        shots=("25", "Schuss"), band="Effektdauer ca. 35 Sek. Höhe ca. 40 m", tri="bis 250 g Explosivmasse", rings=(5, 5, 2.4),
        stamp=lambda w, h: (w * 0.86, h * 0.62), sec=35, m=40, seed=43, fx=("#2BB34A", PINK), fxtext="Grüne und pinke Leuchtsterne mit Knister-Effekt."))
    N_bat("N04", "N04_Golden_Tiger", 18, 18, 19, dict(
        motif=m_goldtiger, name=[("GOLDEN", "#F5D66B", "#5A4010"), ("TIGER", "#E0B040", "#5A4010")], nsize=0.13, ny=0.33,
        shots=("10", "Schuss"), band="Dauer: ca. 30 Sek. Höhe ca. 50 m", tri="bis 200 g Explosivmasse", rings=(5, 2, 3.4), cal="30 mm",
        stamp=lambda w, h: (w * 0.14, h * 0.3), sec=30, m=50, seed=44, fx=("#FFD27A", "#E2232A"), side_frame=True,
        fxtext="10 Schuss, nacheinander aufsteigend mit Zerlegung zu goldenen Flower-Crown-Effekten mit roten, blauen und grünen Sternen."))
    N_bat("N05", "N05_Cosmic_Treasure", 25, 19, 16, dict(
        motif=m_cosmic, name=[("COSMIC", "#BFE8FF", "#1A1A4A"), ("TREASURE", "#FFD0E8", "#1A1A4A")], nsize=0.15, ny=0.62,
        shots=("36", "Schuss"), band="Dauer: ca. 40 Sek. Höhe ca. 40 m", rings=(6, 6, 2.6), sec=40, m=40, seed=45,
        fx=(PINK, "#8A3FC8"), fxtext="36 Schuss, golden aufsteigende Leuchteffekte mit Verwandlung zu goldenen Palmen-Effekten.",
        extra=lambda L, w, h: (L.rect(w * 0.2, h * 0.3, w * 0.6, h * 0.08, BLACK),
                               L.text("umherschwirrende Sternwolken", w * 0.5, h * 0.32, h * 0.045, NICO_Y, align="CENTER", maxw=w * 0.55))))
    N_bat("N06", "N06_Fantastic_Sky", 52, 18, 18, dict(
        motif=m_fantastic, name=[("Fantastic", RAINBOW, WHITE), ("SKY", "#E8E8F0", "#3A3A5A", 1.3)], nsize=0.2, ny=0.55, nx=0.58,
        shots=("87", "Effekte"), band="Effektdauer ca. 55 Sek. · Effekthöhe ca. 30 m", rings=(8, 2, 2.2), sec=55, m=30, seed=46,
        stamp=lambda w, h: (w * 0.88, h * 0.55), fx=("#FFD27A", "#F28C1A"),
        fxtext="Verbundfeuerwerk mit 3 Batterien und 87 Effekten: Phase 1, Phase 2, Phase 3.",
        extra=lambda L, w, h: L.text("3er Batterieverbund", w * 0.04, h * 0.7, h * 0.07, NICO_Y, maxw=w * 0.3)))
    N_bat("N07", "N07_Gemini_Strike", 66, 18, 19, dict(
        motif=m_gemini, name=[("GEMINI", grad_letters("GEMINI", "#FFD200", "#F06010"), "#3A0A05"),
                              ("STRIKE", grad_letters("STRIKE", "#FFD200", "#F06010"), "#3A0A05")], nsize=0.18, ny=0.55,
        shots=("156", "Schuss"), band="Effektdauer ca. 65 Sek. · Effekthöhe ca. 35 m", tri="620 g Explosivmasse", rings=(10, 3, 2.6),
        sec=65, m=35, seed=47, fx=("#F28C1A", "#6FE0FF"), fxtext="2 verbundene Batterien mit Fächer-Effekten.",
        extra=lambda L, w, h: L.text("2er Batterieverbund", w * 0.04, h * 0.7, h * 0.07, NICO_Y, maxw=w * 0.25)))
    # ALBERT FEUERWERK (Layout E, matter Faltkarton)
    E_bat("E01", "E01_Argento_Ballerino", 21, 21, 22, dict(motif=m_ballerino, name=["BALLERINO"], code="ACM18-1",
        data="18 SCHUSS – 28 SEK. / 346,6 G NEM – 25/30 MM", ny=0.42,
        fxtext="Goldkometen, neuartige Farbwirbel und Sonnenwirbel-Aufstiege in wechselnder Fächerung zu Goldeffekten mit Leuchtsternen in Neonfarben"))
    E_bat("E02", "E02_Neon_Knight", 60, 22, 22, dict(motif=m_knight, name=["NEON Knight"], code="ACM86-1", neu=False, nx=0.35, ny=0.5,
        nsize=0.25, data="86 SCHUSS – KAL. 25/30 MM / 1438 G NEM – 83 SEK. – 35/45 METER",
        fxtext="Goldeffekte kombiniert mit Neonsternen, blauen Sternbuketts mit Neon-Sternkranz sowie imposantes Fächer-Finale mit Feuertöpfen"))
    E_bat("E03", "E03_Pink_Pirate", 13, 13, 18, dict(motif=m_pirate, name=["PINK", "PIRATE"], code="AC25-12-1", neu=False, ny=0.3,
        nsize=0.1, data="12 SCHUSS – 25 MM / 168 G NEM – 26 SEK.",
        fxtext="Neonsterne in Pink, Aqua und Violett kombiniert mit Gold- und Crackereffekten"))
    E_bat("E04", "E04_Neon_City", 21, 21, 21, dict(motif=m_neoncity, name=["Neon City"], code="AC30-25-2", neu=False, ny=0.5,
        data="25 SCHUSS – 44 SEK. / 500 G NEM – 30 MM", fxtext="Neon-Dahlien & -Verwandlungssterne mit Blütensternen & Goldcrackern"))
    E_bat("E05", "E05_Al_Dorado", 24, 21, 21, dict(motif=m_aldorado, name=["Al", "Dorado"], code="AC30-24-1", neu=False, nx=0.32,
        ny=0.42, ncol="#E6F02A", data="24 SCHUSS – 30 MM / 499,2 G NEM – 33 SEK.",
        fxtext="Goldfeuertöpfe zu langziehenden Goldeffekten, blauen Leuchtsternen & bunten Blütensternen"))
    build_lucky7()

def build_lucky7():
    s, H = 18.0, 18.0
    L = Label(ST, "N08_s", s, H)
    m_lucky(L, 0, 0, s, H)
    L.text("LUCKY", s / 2, H * 0.52, H * 0.15, "#FFE0F0", align="CENTER", outline="#C89A2A", ow=0.1, maxw=s * 0.7, italic=False)
    L.text("No. 7", s / 2, H * 0.36, H * 0.12, "#F2C84A", align="CENTER", outline="#5A2A0A")
    L.rect(0, H * 0.86, s * 0.55, H * 0.07, BLACK); L.text("7er Fontänenbatterie", 0.4, H * 0.875, H * 0.04, WHITE, maxw=s * 0.5)
    L.star(s * 0.16, H * 0.22, H * 0.11, H * 0.07, 10, NICO_Y)
    L.text("200", s * 0.16, H * 0.22, H * 0.05, BLACK, align="CENTER")
    L.text("SEKUNDEN", s * 0.16, H * 0.18, H * 0.02, BLACK, align="CENTER", italic=False)
    nico_logo(L, s * 0.68, 2.2, s * 0.28)
    nico_band(L, s, "Effektdauer ca. 200 Sek. · Effekthöhe ca. 4 m", 2.0)
    L2 = Label(ST, "N08_s2", s, H, BLACK, weight=0.5)
    for i in range(2):
        photo(L2, 1 + i * 8.3, 8, 7.5, 8, ("#FFD27A", PINK), i)
    qr(L2, 1.5, 3, 3.2); L2.text("EFFEKTVIDEO ansehen", 5.2, 4.2, 0.8, WHITE, italic=False)
    L2.text("Nur 1x zünden!", 9, 6.4, 1.0, NICO_Y, align="CENTER"); nico_band(L2, s, "", 1.2)
    pruef(L2, s - 3.5, 1.6)
    Tp = Label(ST, "N08_t", s, s, BLACK, weight=0.5)
    for i in range(7):
        a = math.radians(90 + i * 360 / 7)
        Tp.circle(s / 2 + 2.8 * math.cos(a), s / 2 + 2.8 * math.sin(a), 0.9, "#3A3A3A", 12)
    Tp.text("LUCKY No. 7", s / 2, s * 0.25, 1.2, WHITE, align="CENTER"); nico_dragon(Tp, s / 2, s / 2, 1.2)
    g = Geo("FWP_N08_Lucky_No_7", ST)
    g.prism3(s, H, [S("N08_s"), S("N08_s"), S("N08_s2")], S("N08_t"), C("#1A1A1A"))
    g.bevel(0.12)
    reg("N08", g, s, s * 0.87, H)

# =================================================================== Bodenfeuerwerk F1-F10
def tube_label(key, circ, H, bg, draw, weight=0.6):
    L = Label(ST, key, circ, H, bg, weight=weight)
    draw(L, circ, H)
    return L

def build_ground():
    # F9 Flash Bang (10.1)
    B, T, H = 23, 5.5, 11.5
    def flash_bg(L, w, h):
        L.rect(0, 0, w, h, "#111111")
        flames(L, 0, w, 0, h * 0.8, ("#B3200E", "#F28C1A", "#FFD23A"), 10, 5)
        for i in range(int(w / 0.8)):
            L.line(i * 0.8, h * 0.05, i * 0.8 + h * 0.4, h * 0.45, 0.06, "#6E6E6E")
            L.line(i * 0.8 + h * 0.4, h * 0.05, i * 0.8, h * 0.45, 0.06, "#6E6E6E")
    L = Label(ST, "F09_f", B, H); flash_bg(L, B, H)
    L.text("FLASH", 1.0, 7.4, 3.2, "#FFE000", rot=8, outline=BLACK, ow=0.08)
    L.text("BANG", 4.0, 4.2, 3.2, WHITE, rot=8, outline=BLACK, ow=0.08)
    L.text("10", 0.8, 0.9, 3.0, WHITE, outline=BLACK); L.text("STÜCK", 0.8, 0.3, 0.7, WHITE)
    L.quad([(5.0, 0.8), (14, 1.6), (14, 3.2), (5.0, 2.4)], "#C8102E"); L.text("Mit lautem Knalleffekt", 5.3, 1.2, 0.7, WHITE, rot=5)
    L.rect(16.0, 1.0, 2.4, 6.6, "#151515"); L.rect(16.0, 6.4, 2.4, 1.2, "#FFE000"); L.rect(15.9, 7.6, 2.6, 0.25, "#A8141C")
    L.rect(15.0, 0.6, 4.4, 0.5, "#1A1A1A")
    siegel(L, 21.0, 8.9, 2.1); weco_logo(L, 19.0, 5.0, 3.8)
    Tp = Label(ST, "F09_t", B, T, weight=0.5); flash_bg(Tp, B, T)
    Tp.rect(0, T * 0.7, B, T * 0.3, "#7A0E14"); Tp.text("Mit lautem Knalleffekt", B * 0.4, T * 0.75, T * 0.18, WHITE, rot=180)
    weco_logo(Tp, B - 5, 0.4, 4.5)
    Sd = Label(ST, "F09_l", T, H, weight=0.4); flash_bg(Sd, T, H)
    Sd.text("weco", T / 2, 2, 2.4, PINK, rot=90, valign="CENTER", italic=False); pruef(Sd, T - 3.2, 0.3)
    Bk = Label(ST, "F09_b", B, H, weight=0.4); flash_bg(Bk, B, H)
    Bk.rect(2, 2, 14, 6, WHITE); warn_lines(Bk, 2.5, 2.5, 13, 5, "#8A8A8A"); barcode(Bk, 18, 0.6, 4, 2.5)
    mk_box("F09", "F09_Flash_Bang", B, T, H, dict(f="F09_f", t="F09_t", l="F09_l", r="F09_l", b="F09_b", u=C("#111111")))
    # Bombette einzeln (Vorlage fuer Bild/Werbung)
    lb = tube_label("F09_bombette", 2 * math.pi * 1.2, 10.5, "#1A1A1A", lambda L, w, h: (
        [L.line(i * 0.6, 0, i * 0.6 + 3, h * 0.8, 0.05, "#555555") for i in range(-5, 14)],
        L.rect(0, h - 1.8, w, 1.8, "#FFE000"), L.text("Hier oben!", w / 2, h - 1.4, 0.4, BLACK, align="CENTER", italic=False),
        L.text("FLASH", w / 2 - 0.7, 1.0, 1.3, "#FFE000", rot=90), L.text("BANG", w / 2 + 0.7, 1.0, 1.3, WHITE, rot=90)), 0.4)
    g = Geo("FWP_F09_Bombette", ST)
    g.cyl(2.5, 2.5, 0, 0.7, C("#151515", 0.35), top=C("#9A9A9A"), bottom=C("#151515"))
    g.cyl(1.2, 1.2, 0.7, 11.2, S("F09_bombette"), segs=12)
    g.cyl(1.25, 1.25, 11.2, 11.5, C("#A8141C"), top=C("#A8141C"))
    reg("F09B", g, 5, 5, 11.5, studio_only=True)

    # F4 Yin / Yang (10.2): Zylinder + Stuelpdeckel
    for pid, nm, bgc, acc, txt, sub in (("F04A", "YIN", "#1A2A6A", BLACK, "Multi-Colour-Fontänen-Batterie", "#3A5BD9"),
                                        ("F04B", "YANG", "#C8102E", "#D0201A", "Crackling-Fontänen-Batterie", "#F8B8C8")):
        circ = 2 * math.pi * 5.0
        def side(L, w, h, nm=nm, bgc=bgc, acc=acc, txt=txt, sub=sub):
            if nm == "YIN":
                grad(L, 0, 0, w, h, "#0A0A14", "#1A2A6A", 8, False)
                for i in range(14):
                    rnd = random.Random(i)
                    L.circle(rnd.uniform(0, w), rnd.uniform(0, h), rnd.uniform(0.3, 1.2), "#3A5BD9", 10)
            else:
                grad(L, 0, 0, w, h, "#C8102E", WHITE, 8, False)
                for i in range(18):
                    rnd = random.Random(i + 40)
                    x0, y0 = rnd.uniform(0, w), rnd.uniform(0, h)
                    L.line(x0, y0, x0 + 3, y0 + 1.5, 0.15, "#3A1A1A")
                    L.circle(x0 + 3, y0 + 1.5, 0.45, rnd.choice(("#E2232A", "#F8B8C8")), 8)
            cx = w / 2
            L.circle(cx - 5.5, h * 0.5, 6, WHITE, 32)
            L.poly([(cx - 5.5, h * 0.5 + 6), (cx - 5.5 + 6, h * 0.5), (cx - 5.5, h * 0.5 - 6)], BLACK)
            L.circle(cx - 5.5, h * 0.5 + 3, 3, BLACK, 20); L.circle(cx - 5.5, h * 0.5 - 3, 3, WHITE, 20)
            L.circle(cx - 5.5, h * 0.5 + 3, 0.9, WHITE, 12); L.circle(cx - 5.5, h * 0.5 - 3, 0.9, BLACK, 12)
            L.rect(0, h - 2.0, w, 2.0, BLACK)
            L.rect(cx - 4.5, h - 1.9, 3, 0.8, PINK); L.text("1x ANZÜNDEN", cx - 4.4, h - 1.75, 0.45, WHITE, maxw=2.8)
            L.poly([(cx - 1, 2.5), (cx + 2, 2.5), (cx + 2, 11.5), (cx - 1, 11)], "#9A9A9A")
            L.text(nm, cx + 0.5, 3.2, 2.2, acc, rot=90, valign="CENTER", italic=False, maxw=7.5)
            L.text(txt, cx + 2.8, 2.6, 0.45, WHITE, rot=90, italic=False)
            weco_logo(L, cx + 3.5, h - 4.4, 4.5); siegel(L, cx + 6.5, h - 6.5, 1.6)
            L.text("45", cx + 3.3, 0.6, 2.6, WHITE); L.text("Sek.", cx + 6.3, 0.6, 0.8, WHITE)
            L.text("ca. 10 m Effekthöhe\n22 mm Kaliber", cx + 8.8, 2.0, 0.5, WHITE, italic=False)
            L.rect(cx - 10.5, 0.5, 4.5, 4.0, dark(bgc, 0.4)); warn_lines(L, cx - 10.2, 0.8, 4, 3.4, WHITE, 5)
            L.rect(w * 0.9, 5, 2.5, 2.5, WHITE); qr(L, w * 0.9, 5, 2.5)
            L.rect(2, 2, 8, 9, WHITE); warn_lines(L, 2.4, 2.4, 7, 6, "#6A6A6A"); weco_logo(L, 3, 9, 4, box=False)
            pruef(L, w * 0.9 - 3.5, 0.5)
        tube_label(pid + "_s", circ, 14.5, BLACK, side, 0.8)
        Lt = Label(ST, pid + "_lid", 10.4, 10.4, BLACK, weight=0.5)
        Lt.circle(5.2, 5.2, 4.6, WHITE if nm == "YANG" else "#1A2A6A", 32)
        Lt.circle(5.2, 5.2, 4.0, WHITE, 32); Lt.poly([(5.2, 9.2), (9.2, 5.2), (5.2, 1.2)], BLACK)
        Lt.circle(5.2, 7.2, 2.0, BLACK, 20); Lt.circle(5.2, 3.2, 2.0, WHITE, 20)
        Lt.circle(5.2, 7.2, 0.6, WHITE, 10); Lt.circle(5.2, 3.2, 0.6, BLACK, 10)
        Lr = Label(ST, pid + "_lidrim", 2 * math.pi * 5.2, 2.0, BLACK, weight=0.4)
        Lr.poly([(12, 0.2), (20, 0.2), (19, 1.8), (13, 1.8)], "#C8C8C8")
        Lr.text(nm, 16.3, 0.7, 1.0, acc if nm == "YANG" else "#1A2A6A", align="CENTER", italic=False)
        Lr.text("Deckel entfernen", 16.3, 0.25, 0.3, WHITE, align="CENTER", italic=False)
        g = Geo("FWP_" + pid + "_" + nm.capitalize(), ST)
        g.cyl(5.0, 5.0, 0, 12.5, S(pid + "_s", GLOSS), bottom=C("#1A1A1A"), segs=12, v1=12.5 / 14.5)
        g.cyl(5.2, 5.2, 12.5, 14.5, S(pid + "_lidrim"), top=S(pid + "_lid"), segs=12)
        reg(pid, g, 10.4, 10.4, 14.5)

    # F5 Goetter-Funken XXL Gold-Vulkan (10.3)
    B, T, H = 10, 10, 21
    L = Label(ST, "F05_f", B, H)
    grad(L, 0, 0, B, H, "#C8D4E0", "#8A9AB0", 8); nebula(L, 0, 0, B, H, (WHITE, "#E0E6EE"), 2, 8)
    L.poly([(2, 9), (8, 9), (8.5, 15), (5, 17.5), (1.5, 15)], "#F4F4F4")
    L.ellipse(5, 13.5, 2.0, 2.4, "#E8C8A8", 20)
    L.circle(4.2, 14.0, 0.3, "#FF8A00", 8); L.circle(5.8, 14.0, 0.3, "#FF8A00", 8)
    L.poly([(3.2, 12.6), (6.8, 12.6), (6.2, 8.8), (5, 8.0), (3.8, 8.8)], "#F8F8F8")
    fan(L, 5, 4.5, 4.5, "#FFD27A", 9, 50, 0.12); L.ellipse(7.5, 5.2, 1.3, 0.7, "#E8C8A8", 14)
    L.rect(0.4, 19.2, 3.8, 0.8, BLACK); L.text("1x ANZÜNDEN", 0.5, 19.35, 0.5, "#FFC800", maxw=3.6)
    L.text("GÖTTER-", 0.5, 16.6, 1.9, PINK, rot=6, outline=WHITE, maxw=7.0); L.text("FUNKEN", 0.6, 14.5, 1.9, PINK, rot=6, outline=WHITE, maxw=7.0)
    L.quad([(5.5, 6.5), (9.6, 6.9), (9.6, 7.9), (5.5, 7.5)], "#E07A10"); L.text("XXL", 6.6, 6.65, 0.8, WHITE)
    L.quad([(0, 4.6), (10, 5.4), (10, 6.6), (0, 5.8)], "#E07A10"); L.text("Gold-Vulkan", 1.2, 4.85, 0.9, WHITE, rot=4)
    L.rect(0, 0, 5.5, 4.2, BLACK); L.text("ca. 55 Sek.", 0.3, 2.6, 0.9, PINK); L.text("ca. 5 m Effekthöhe", 0.3, 1.2, 0.55, WHITE)
    L.rect(5.8, 0, 4.2, 4.2, BLACK); L.text("250 g", 6.0, 2.2, 1.2, WHITE); L.text("Effektladung", 6.0, 1.2, 0.5, WHITE)
    siegel(L, 8.4, 19.0, 1.5); weco_logo(L, 6.2, 16.2, 3.6)
    Sd = Label(ST, "F05_l", T, H, BLACK, weight=0.6)
    Sd.rect(0, H - 4, 4, 4, BLACK); Sd.text("XXL", 0.3, H - 2.2, 1.4, WHITE); Sd.rect(0, H - 4, 4, 1.4, "#E07A10")
    Sd.text("Gold-Vulkan", 0.2, H - 3.7, 0.55, WHITE)
    fan(Sd, 5, 2, 15, "#FFD27A", 13, 50, 0.12); sparks(Sd, 5, 14, 3, "#FFE9A0", 12, 0.12)
    Sd.quad([(4.5, 6.5), (9.8, 7), (9.8, 10.5), (4.5, 10)], PINK)
    para(Sd, "Imposanter Gold-Vulkan mit goldenen Feuerblüten und blauen Leuchtkugeln", 4.7, 10.1, 5, 3.2, WHITE)
    qr(Sd, 0.5, 0.8, 3); pruef(Sd, 6.5, 0.4)
    Tp = Label(ST, "F05_t", B, T, "#D0D8E0", weight=0.5)
    Tp.rect(0.5, 3, 3.5, 4, "#E07A10"); Tp.text("XXL\nGold-\nVulkan", 0.7, 5.8, 0.7, WHITE)
    qr(Tp, 4.3, 3.5, 2.8); weco_logo(Tp, 7, 7.5, 2.8); Tp.rect(7, 1, 2.8, 2.5, "#E07A10"); Tp.text("ca. 5 m", 7.2, 1.8, 0.7, PINK)
    mk_box("F05", "F05_Goetter_Funken_Gold_Vulkan", B, T, H, dict(f="F05_f", l="F05_l", r="F05_l", t="F05_t", b="W_right", u=C("#1A1A1A")))

    # F1 Double Feature (10.5): Karton + 4 Roehren
    tubes = (("Fury", PINK, "#E6007E", "#2BB34A", "#FFE600"), ("Freaky", "#3A6FD8", "#4FB3E8", "#2A5AB0", "#FFE600"),
             ("Force", "#2BB34A", "#F2B200", "#7A6A5A", "#E2232A"), ("Fire", "#D7192B", "#E4321E", "#8A1A0A", "#FFB000"))
    for i, (nm, c1, bg, mon, bl) in enumerate(tubes):
        def dr(L, w, h, nm=nm, c1=c1, bg=bg, mon=mon, bl=bl):
            L.rect(0, 0, w, h, bg)
            for k in range(4):
                bolt(L, w * (0.1 + k * 0.25), h, w * (0.05 + k * 0.25), h * 0.3, 0.15, bl, k, 4)
            monster(L, w / 2, h * 0.62, 4.0, mon, WHITE, "#F4F0E6")
            L.rect(0, 0, w, 3, BLACK); weco_logo(L, w / 2 - 1.5, 0.8, 3, box=False)
            L.rect(0, 3, w, 1.8, "#6E6E6E")
            L.text("DOUBLE", w / 2 - 2.4, 3.4, 0.9, c1, outline=WHITE); L.text(nm.upper(), w / 2 + 0.8, 3.4, 0.9, WHITE, outline=BLACK)
        tube_label("F01_t%d" % i, 2 * math.pi * 2.75, 13.5, bg, dr, 0.5)
        g = Geo("FWP_F01_Double_%s" % nm, ST)
        g.cyl(2.75, 2.75, 0, 13.5, S("F01_t%d" % i), bottom=C("#111111"), segs=12)
        g.cyl(2.75, 2.75, 13.5, 13.8, C("#111111"), top=C("#111111"), segs=12)
        g.box(0.3, 2.0, 0.05, {k: C("#2BB34A") for k in "fblrtu"}, (0, 0, 13.8))
        reg("F01T%d" % i, g, 5.5, 5.5, 13.8, studio_only=True)
    B, T, H = 20, 12, 15
    def df_bg(L, w, h):
        grad(L, 0, 0, w, h, "#E07A2A", "#1E1A4A", 8); L.rect(0, h * 0.25, w, h * 0.75, "#1E1A4A")
        skyline(L, 0, w, h * 0.15, h * 0.25, "#141030", "#3A3A6A", 3, 8)
        bolt(L, w * 0.6, h, w * 0.68, h * 0.35, 0.3, "#9B30D9", 2)
    L = Label(ST, "F01_f", B, H); df_bg(L, B, H)
    L.rect(0.8, 1.5, 6.4, 12.5, BLACK); L.rect(1.2, 1.9, 5.6, 11.7, "#4FB3E8"); L.circle(4, 13.6, 2.8, BLACK, 20); L.circle(4, 13.6, 2.4, "#4FB3E8", 20)
    monster(L, 4, 9, 3.5, "#2A5AB0"); L.rect(1.2, 1.9, 5.6, 2.0, BLACK)
    L.text("DOUBLE", 7.6, 8.8, 2.3, "#D7192B", rot=15, outline=WHITE); L.text("FEATURE", 7.8, 6.2, 2.3, WHITE, rot=15, outline="#D7192B")
    L.quad([(7.4, 4.4), (19.6, 5.6), (19.6, 6.6), (7.4, 5.4)], PINK); L.text("Single-Shot-Fontänen-Kombination", 7.7, 4.65, 0.55, WHITE, rot=5.5)
    siegel(L, 17.6, 12.8, 1.7); weco_logo(L, 14.2, 13.0, 2.4)
    L.circle(13.5, 9.2, 2.0, BLACK, 20); L.text("2-Stufen-\nEffekt", 13.5, 9.6, 0.45, WHITE, align="CENTER", italic=False)
    round_photo(L, 16.3, 9.6, 1.4, ("#FFD27A", WHITE), 1); round_photo(L, 18.6, 9.6, 1.0, (PINK, WHITE), 2)
    L.rect(7.4, 0.3, 4, 3.4, BLACK); L.text("4", 7.7, 1.2, 2.2, WHITE); L.text("EINZELTEILE", 9.1, 1.4, 0.4, WHITE, italic=False)
    L.rect(11.8, 0.3, 4, 3.4, BLACK); L.text("je ca. 20 Sek.", 12.0, 2.0, 0.55, WHITE); L.text("ca. 35 m", 12.0, 0.8, 0.7, WHITE)
    Sd = Label(ST, "F01_l", T, H, weight=0.5); df_bg(Sd, T, H)
    Sd.rect(3, 1.5, 6.4, 11, BLACK); Sd.rect(3.4, 1.9, 5.6, 10.2, "#F2B200"); monster(Sd, 6.2, 7, 3.2, "#7A6A5A")
    qr(Sd, 0.3, 12.0, 2.5); Sd.rect(0, 10.5, 4, 1.0, PINK); Sd.text("2-Stufen Kombi-Effekt", 0.2, 10.7, 0.5, WHITE, maxw=3.7)
    pruef(Sd, T - 3.2, 0.3)
    Tp = Label(ST, "F01_tp", B, T, "#1E1A4A", weight=0.5)
    Tp.rect(0, 0, B, 1, PINK); Tp.text("Single-Shot-Fontänen-Kombination", 0.4, 0.2, 0.55, WHITE)
    for i, (nm, c1, bg, mon, bl) in enumerate(tubes):
        Tp.circle(3 + i * 4.5, 6.5, 2.0, bg, 16)
    Tp.text("DOUBLE FEATURE", B / 2, 10.0, 1.4, WHITE, rot=180, align="CENTER")
    mk_box("F01", "F01_Double_Feature", B, T, H, dict(f="F01_f", l="F01_l", r="F01_l", t="F01_tp", b="W_right", u=C("#1E1A4A")))

    # F2 Laser (10.33): Front und rechte Seite gleich, Name senkrecht
    def laser(L, w, h):
        L.rect(0, 0, w, h, BLACK)
        for i, c in enumerate(("#E2232A", "#E6007E", "#2BB34A", "#FFE000", "#2BB34A", "#E2232A")):
            L.line(-2, h * (0.1 + i * 0.15), w + 2, h * (0.4 + i * 0.12), 0.2, c)
        sparks(L, w * 0.7, h * 0.6, 2.5, WHITE, 12, 0.1)
        L.rect(1.0, 3.5, 3, h - 7.5, "#2A2A2A")
        L.text("LASER", 3.0, 4.0, 2.2, WHITE, rot=90, outline="#2BB34A", ow=0.1, maxw=h - 8.5)
        L.text("Brillant-Fontänen-Batterie", 4.6, 4.0, 0.55, WHITE, rot=90, maxw=h - 8.5)
        L.rect(w - 4.6, h - 2.6, 4.6, 2.6, BLACK); weco_logo(L, w - 4.4, h - 2.4, 4.2)
        siegel(L, w - 2.0, h - 4.5, 1.4)
        L.rect(0, 0, w, 3.2, "#151515")
        L.text("ca. 70 Sek.", 0.4, 1.7, 1.1, WHITE, outline="#2BB34A")
        L.rect(0.4, 0.3, w * 0.55, 1.1, "#2BB34A"); L.text("ca. 3 m · 18 mm", 0.6, 0.5, 0.7, WHITE, maxw=w * 0.5)
        qr(L, w - 2.6, 0.4, 2.2)
    L = Label(ST, "F02_f", 11, 15); laser(L, 11, 15)
    Lr = Label(ST, "F02_r", 9, 15, weight=0.6); laser(Lr, 9, 15); pruef(Lr, 0.4, 3.4)
    Tp = Label(ST, "F02_t", 11, 9, "#111111", weight=0.4)
    Tp.text("LASER", 5.5, 4.6, 2.2, "#2BB34A", align="CENTER"); Tp.text("Brillant-Fontänen-Batterie", 5.5, 3.6, 0.6, WHITE, align="CENTER")
    mk_box("F02", "F02_Laser", 11, 9, 15, dict(f="F02_f", r="F02_r", l="F02_r", t="F02_t", b="W_back", u=C("#B8A07A", 0.7)), standfuss=True)

    # F6 Premium-Vulkan BUGANO (10.31), 4 Sorten: Kegel mit Glitzerfolie
    sorts = (("F06A", "COLOR STARS", "#D8D8E0", "Große Goldfontäne mit Multicolor-Stars.", "#E8F0F8"),
             ("F06B", "GOLD-SILVER STARS", "#E8C870", "Mit großer Verwandlungs-Fontäne von Gold auf Silber.", "#F0E8D0"),
             ("F06C", "SILBERBERG", "#6A5A9A", "Großes goldenes 50 Sek.-Feld.", "#4A6A8A"),
             ("F06D", "Einhorn Pups", "#F0B8D8", "Mit Regenbogen-Glitzer.", "#F8D8E8"))
    for pid, nm, base, fxt, c2 in sorts:
        circ = 2 * math.pi * 4.5
        def dr(L, w, h, nm=nm, base=base, fxt=fxt, c2=c2):
            rnd = random.Random(len(nm))
            for i in range(int(w / 0.9)):
                for j in range(int(h / 0.9)):
                    L.rect(i * 0.9, j * 0.9, 0.85, 0.85, mix(base, c2, rnd.random()))
            cx = w / 2
            L.rect(cx - 1.5, h - 3.0, 3, 1.2, "#D0201A"); L.text("+ SWISS MADE", cx, h - 2.75, 0.45, WHITE, align="CENTER", italic=False)
            if nm != "Einhorn Pups":
                weco_logo(L, cx - 1.6, h - 4.8, 3.2)
            if nm == "Einhorn Pups":
                L.text("Einhorn", cx, 9.5, 1.4, PINK); L.text("Pups", cx, 8.0, 1.4, BLACK)
                L.ellipse(cx, 12.5, 2.0, 1.3, WHITE, 20); L.circle(cx + 1.8, 13.4, 0.9, WHITE, 14)
                L.poly([(cx + 2.2, 14.1), (cx + 2.6, 15.6), (cx + 2.7, 14.0)], "#FFD23A")
                for k, c in enumerate(RAINBOW[:5]):
                    L.rect(cx - 1.2 + k * 0.4, 13.4, 0.35, 1.2, c)
                    L.circle(cx - 3.2 - k * 0.3, 12.2 + k * 0.3, 0.5, c, 10)
            else:
                L.rect(cx - 1.1, 3.0, 2.2, 11.5, BLACK if nm != "SILBERBERG" else "#8FD3F5")
                cols = RAINBOW if nm == "COLOR STARS" else ("#FFE000" if "GOLD" in nm else "#C8D0E0")
                L.text(nm, cx + 0.1, 3.4, 1.3, cols, rot=90, valign="CENTER", maxw=10.8, italic=False)
            L.text("Schweizer", cx, 1.9, 0.45, "#2A4A9A", align="CENTER", italic=False)
            L.text("BUGANO", cx, 0.6, 1.1, "#2A4A9A", align="CENTER", outline="#C8D0E0", ow=0.06)
            for k, t in enumerate(("ca. 50 Sek.", "ca. 6 m", "250 g")):
                L.rect(cx + 2.4, 6 + k * 1.6, 2.4, 1.3, "#1A1A1A"); L.text(t, cx + 2.5, 6.3 + k * 1.6, 0.5, WHITE, maxw=2.2, italic=False)
            L.rect(cx - 5.2, 7, 2.8, 2.4, PINK); para(L, fxt, cx - 5.1, 9.3, 2.6, 2.2, WHITE)
            L.poly([(cx - 4, 1.8), (cx - 3, 3.0), (cx - 2, 1.8), (cx - 3, 0.6)], "#D0201A")
            pruef(L, cx + 4.8, 0.5)
        tube_label(pid + "_s", circ, 20, base, dr, 0.6)
        g = Geo("FWP_" + pid + "_Bugano_" + nm.replace(" ", "_").replace("-", "_"), ST)
        g.cyl(4.5, 1.5, 0, 20, S(pid + "_s", HOLO), bottom=C("#1A1A1A"), segs=12)
        g.cyl(0.9, 0.9, 20, 20.6, C("#C8C8C8", 0.2, 1.0), segs=8)
        capc = C("#D0201A", 0.3) if nm == "SILBERBERG" else C("#F0F0F0", 0.1, alpha=0.5)
        g.cyl(1.6, 1.6, 20.3, 23.6, capc, top=capc, segs=12)
        reg(pid, g, 9, 9, 23.6)

    # F8 Double Crusher (10.38)
    B, T, H = 36, 14, 6
    Tp = Label(ST, "F08_t", B, T, BLACK)
    Tp.rect(1, 1.5, 19, 11, "#2A2A30")
    for i in range(10):
        c = ("#B8782A", "#8AA0C8", "#C8A050")[0 if i < 3 else 1 if i < 7 else 2]
        Tp.rect(1.5 + i * 1.85, 2, 1.6, 10, c); Tp.rect(1.5 + i * 1.85, 9.2, 1.6, 1.2, NICO_Y)
    Tp.text("3 x", 2, 12.6, 0.8, WHITE); Tp.text("4 x", 8, 12.6, 0.8, WHITE); Tp.text("3 x", 15, 12.6, 0.8, WHITE)
    swirl(Tp, 20, 3, 16, 10, ("#C04AC0", PINK, "#3A6AD8"), 5, 5, 0.3)
    Tp.text("DOUBLE", 22, 9.0, 2.0, WHITE, outline=BLACK); Tp.text("CRUSHER", 22, 6.6, 2.0, WHITE, outline=BLACK)
    Tp.text("Effekthöhe bis 35 m", 22, 5.4, 0.7, WHITE); Tp.text("3-fach sortiert", 22, 4.3, 0.8, NICO_Y)
    nico_dragon(Tp, 34, 12, 1.4); nico_band(Tp, B, "10 Single-Shots mit 2-Stufen-Effekt", 1.4)
    L = Label(ST, "F08_f", B, H, BLACK)
    swirl(L, 0, 0, B, H, ("#C04AC0", PINK, "#3A6AD8"), 6, 5, 0.25)
    L.text("DOUBLE CRUSHER", 2, 1.6, 2.6, WHITE, outline=BLACK, maxw=24); nico_logo(L, B - 7, 0.2, 6)
    Sd = Label(ST, "F08_l", T, H, BLACK, weight=0.4)
    Sd.text("10", 1, 1.2, 3.6, WHITE); para(Sd, "Feuerwerkskörper mit lautem Knall", 6, 4.6, 7.5, 3.5, WHITE); pruef(Sd, T - 3.2, 0.2)
    mk_box("F08", "F08_Double_Crusher", B, T, H, dict(f="F08_f", t="F08_t", l="F08_l", r="F08_l", b="N_back", u=C("#111111")))

    # F10 Kracherinferno (10.37)
    B, T, H = 26, 4, 28
    L = Label(ST, "F10_f", B, H)
    fire_bg(L, 0, 0, B, H, 15, "#1A0505"); L.rect(0, 0, B, 3, "#8A4A1A")
    for i in range(3):
        bolt(L, 4 + i * 8, H, 5 + i * 7, H * 0.75, 0.15, WHITE, i)
    L.quad([(0, 16.5), (B, 18.5), (B, 22), (0, 20)], "#4A4A4A")
    L.text("KRACHER", 1.5, 18.5, 3.2, grad_letters("KRACHER", "#E2232A", "#FFE000"), rot=10, outline=BLACK)
    L.text("INFERNO", 3.0, 15.2, 3.2, WHITE, rot=10, outline=BLACK)
    L.text("Ultimatives China-Knall-Sortiment", 1.5, 13.2, 0.9, WHITE, rot=4)
    L.rect(0, 25.5, 7, 1.2, "#D0201A"); L.text("4-fach sortiert", 0.3, 25.7, 0.7, WHITE)
    L.rect(0, 23.8, 9, 1.2, "#D0201A"); L.text("Inhalt siehe Rückseite", 0.3, 24.0, 0.6, WHITE)
    siegel(L, 23, 25, 2.2); weco_logo(L, 18.5, 23.4, 4)
    for i, (t, c) in enumerate((("MINI-KNALLER 30", "#2A2A2A"), ("CHINA-KNALLER 8", "#D0201A"), ("RIESEN-CHINA-BÖLLER D", "#C8C8C8"), ("SUPER BÖLLER II", "#E8E8E8"))):
        x0 = 1 + i * 6.2
        L.quad([(x0, 4), (x0 + 5.4, 4.4), (x0 + 5.2, 10.6), (x0 - 0.2, 10.2)], c)
        L.text(t, x0 + 0.3, 7, 0.55, WHITE if i < 2 else "#D0201A", rot=90, maxw=5.5)
        L.rect(x0 + 2.6, 8.4, 2.4, 1.4, NICO_Y); L.text(("4x", "2x", "2x", "2x")[i], x0 + 2.8, 8.6, 0.9, BLACK)
    L.text("über 150", 1.0, 1.6, 1.2, WHITE); L.text("EINZELTEILE", 7.2, 1.6, 1.2, "#E2232A")
    Sd = Label(ST, "F10_l", T, H, BLACK, weight=0.3)
    Sd.text("Ultimatives China-Knall-Sortiment", 2.6, 2.0, 0.9, WHITE, rot=90, maxw=24); pruef(Sd, 0.5, 0.3)
    Tp = Label(ST, "F10_t", B, T, BLACK, weight=0.3); Tp.text("KRACHERINFERNO", B / 2, 3.2, 1.6, "#FFB000", rot=180, align="CENTER")
    Bk = Label(ST, "F10_b", B, H, "#1A0505", weight=0.3)
    Bk.rect(2, 8, 22, 18, WHITE); warn_lines(Bk, 3, 9, 20, 16, "#8A8A8A", 20); barcode(Bk, 18, 1.5, 6, 3.5)
    mk_box("F10", "F10_Kracherinferno", B, T, H, dict(f="F10_f", l="F10_l", r="F10_l", t="F10_t", b="F10_b", u=C("#1A0505")))

# =================================================================== Sortimente + Jugendfeuerwerk (Kartons)
def mini_pack(L, x, y, w, h, bg, title, col=WHITE, rot=0.0, sub=None):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    P = lambda dx, dy: (x + dx * c - dy * s, y + dx * s + dy * c)
    L.poly([P(0, 0), P(w, 0), P(w, h), P(0, h)], bg)
    L.poly([P(0, h * 0.72), P(w, h * 0.72), P(w, h * 0.92), P(0, h * 0.92)], dark(bg, 0.35))
    tx, ty = P(w * 0.06, h * 0.76)
    L.text(title, tx, ty, h * 0.12, col, rot=rot, maxw=w * 0.88)
    if sub:
        sx, sy = P(w * 0.06, h * 0.1)
        L.text(sub, sx, sy, h * 0.1, col, rot=rot, italic=False, maxw=w * 0.88)
    cx, cy = P(w * 0.5, h * 0.42)
    sparks(L, cx, cy, min(w, h) * 0.22, light(bg, 0.6), 8, min(w, h) * 0.02)

def build_assort():
    # X2 Magic Box (10.35)
    B, T, H = 38, 8, 28
    L = Label(ST, "X02_f", B, H, BLACK)
    packs = (("METEORITE", "#1FB5A8", 1, 18, 8, 6, -8), ("KNALL-ERBSEN", "#2BB34A", 10, 15, 8, 6, 6), ("2 × 10 Stück", PINK, 19, 17, 7, 5, -4),
             ("SONNEN-VOGEL", "#F28C1A", 1, 9, 7, 6, 5), ("QUATTRO", "#3A6FD8", 9, 4, 8, 6, -6), ("CHRYSANTHEMEN FONTÄNE", "#2A5AB0", 18, 5, 9, 6, 4),
             ("RÖMISCHES LICHT", PINK, 6, 0.6, 18, 3, 1))
    for t, c, x, y, w, h, r in packs:
        mini_pack(L, x, y, w, h, c, t, WHITE, r)
    for i, c in enumerate(("#8A3FC8", "#3A6FD8", "#FFE000", PINK, "#2BB34A", "#F28C1A", "#8A3FC8", "#FFE000")):
        L.star(3 + i * 4.6, 25 - i * 1.3, 1.6 + (i % 3) * 0.6, 0.8, 5, c, i * 0.3)
    L.quad([(4, 19.5), (33, 23.0), (33, 25.0), (4, 21.5)], PINK); L.text("Zauberhaftes Leuchtsortiment", 6, 19.9, 1.0, WHITE, rot=7)
    L.text("MAGIC BOX", 4.5, 22.3, 3.8, "#E8E8F0", rot=7, outline="#C8102E", ow=0.08)
    siegel(L, 35.3, 25.3, 2.2); weco_logo(L, 30.5, 25.3, 3.0)
    L.star(4.5, 4.5, 4.0, 2.4, 12, "#FFE000"); L.text("über 50", 4.5, 4.6, 0.9, BLACK, align="CENTER"); L.text("EINZELTEILE", 4.5, 3.6, 0.55, BLACK, align="CENTER")
    Sd = Label(ST, "X02_l", T, H, weight=0.4); grad(Sd, 0, 0, T, H, "#F28C1A", BLACK, 8)
    Sd.text("über 50 EINZELTEILE", 3.0, 2, 1.4, "#FFE000", rot=90, maxw=24)
    para(Sd, "Mit Vulkan-Fontänen, Sonnenvögeln, Römischen Lichtern, Silber-Krachern und farbigem Jugendfeuerwerk!", 4.5, 26, 3.2, 24, WHITE)
    pruef(Sd, 0.3, 0.3)
    Tp = Label(ST, "X02_t", B, T, "#5A4A5A", weight=0.3); Tp.text("MAGIC BOX", B / 2, 3, 2.6, WHITE, rot=180, align="CENTER")
    mk_box("X02", "X02_Magic_Box", B, T, H, dict(f="X02_f", l="X02_l", r="X02_l", t="X02_t", b="W_right", u=C("#111111")))

    # X4 Skyfire Collection (10.46)
    B, T, H = 44, 14, 33
    L = Label(ST, "X04_f", B, H, "#141418")
    names = ("DICKE BERTA", "FEUER-STURM", "Römische-Lichter-Batterie 60", "Multi-Fontäne", "HIGHRISER 15", "CALIMBRO",
             "POWER 12 SCHUSS", "CHICO-CHICO", "DOMINO", "LUFTIKUS", "15 SCHUSS", "10 SCHUSS")
    for i, t in enumerate(names):
        mini_pack(L, 1 + (i % 4) * 10.6, 2 + (i // 4) * 7.6, 9.6, 6.8, ("#3A2A6A", "#8A1A1A", "#1A5A3A", "#1A3A8A", "#5A1A5A", "#7A4A0A")[i % 6], t, WHITE, (i % 3 - 1) * 3)
    for k in range(4):
        bolt(L, 0, 30 - k * 6, B, 20 - k * 5, 0.25, ("#FF9A1A", WHITE)[k % 2], k, 7)
    L.text("SKYFIRE", 9, 26.5, 4.4, WHITE, rot=8, outline=PINK, ow=0.08)
    L.text("COLLECTION", 10, 22.5, 3.0, "#D8D8E0", rot=8, outline=BLACK)
    L.rect(0, 30.6, 9, 1.4, "#F28C1A"); L.text("15-fach sortiert", 0.3, 30.85, 0.9, WHITE)
    L.rect(0, 28.8, 10, 1.4, "#4A4A4A"); L.text("Mega-Selection-Pack", 0.3, 29.05, 0.9, WHITE)
    barcode(L, 0.4, 24, 4, 4)
    L.rect(33, 12, 10, 8, PINK); para(L, "Brillante Fontänen-Effekte, knisternde Vulkane, Knatterstern-Batterien, Mini Vulkane u.v.m.", 33.4, 19.6, 9.2, 7.2, WHITE)
    siegel(L, 41, 30, 2.4); weco_logo(L, 35, 30, 3.6)
    Sd = Label(ST, "X04_l", T, H, weight=0.4); grad(Sd, 0, 0, T, H, "#F28C1A", "#4A4A4A", 6)
    Sd.text("Inhaltsartikel", 2.4, 3, 1.4, WHITE, rot=90)
    for i in range(8):
        mini_pack(Sd, 4.5, 2 + i * 3.8, 8.5, 3.2, ("#3A2A6A", "#8A1A1A", "#1A5A3A")[i % 3], names[i], WHITE)
    pruef(Sd, T - 3.2, 0.3)
    Tp = Label(ST, "X04_t", B, T, BLACK, weight=0.4)
    Tp.text("SKYFIRE COLLECTION", 22, 8, 2.6, WHITE, rot=180, align="CENTER"); Tp.text("19", 6, 4, 5, "#F28C1A", rot=180)
    mk_box("X04", "X04_Skyfire_Collection", B, T, H, dict(f="X04_f", l="X04_l", r="X04_l", t="X04_t", b="W_right", u=C("#141418")))

    # X5 Jewels of the Sky (10.50): flacher Karton, Oberseite = Bild der 8 Batterien
    B, T, H = 48, 38, 13
    Tp = Label(ST, "X05_t", B, T, BLACK, weight=0.8)
    gems = (("SAPHIR", "#2A5AC8", 1, 20, 11, 8), ("SAPHIR", "#2A5AC8", 12.5, 20, 11, 8), ("AQUAMARIN", "#1FA0B0", 1, 30, 22.5, 3.2),
            ("AQUAMARIN", "#1FA0B0", 1, 34, 22.5, 3.2), ("SMARAGD", "#1A9A4A", 25, 20, 11, 8.5), ("RUBIN", "#C8102E", 36.5, 20, 10.5, 8.5),
            ("ACHAT", "#B86A2A", 25, 29.5, 11, 7.5), ("GRANAT", "#D0305A", 36.5, 29.5, 10.5, 7.5))
    for nm, c, x, y, w, h in gems:
        Tp.rect(x, y, w, h, c)
        Tp.poly([(x + w * 0.1, y + h * 0.5), (x + w * 0.18, y + h * 0.7), (x + w * 0.26, y + h * 0.5), (x + w * 0.18, y + h * 0.3)], "#D8D8E0")
        Tp.text(nm, x + w * 0.32, y + h * 0.4, min(h * 0.32, 1.6), WHITE, maxw=w * 0.6)
        Tp.rect(x + w * 0.62, y + h * 0.08, w * 0.34, h * 0.2, PINK); Tp.text("1x ANZÜNDEN", x + w * 0.63, y + h * 0.1, h * 0.12, WHITE, maxw=w * 0.32)
    Tp.text("JEWELS", 3, 9, 4.6, grad_letters("JEWELS", "#2BB34A", "#F28C1A"), outline=BLACK)
    Tp.text("of the", 23, 10.5, 1.6, "#1FB5A8"); Tp.text("Sky", 23, 6, 4.6, "#D8E8FF", outline="#2A5AC8")
    Tp.text("253 SCHUSS", 3, 2, 2.2, WHITE, outline="#2BB34A"); Tp.text("8 TEILIG", 26, 2, 2.2, "#3A8AE8", outline=WHITE)
    siegel(Tp, 42.5, 12.5, 3); weco_logo(Tp, 38, 4, 8)
    L = Label(ST, "X05_f", B, H, BLACK, weight=0.7)
    sparks(L, 40, 8, 3, "#3A8AE8", 12, 0.15); sparks(L, 6, 9, 2.5, "#2BB34A", 12, 0.15)
    L.poly([(10, 7), (12, 9.5), (14, 7), (12, 3.5)], "#1FB5A8")
    L.text("JEWELS", 15, 6.8, 3.0, grad_letters("JEWELS", "#2BB34A", "#F28C1A"), outline=BLACK); L.text("of the Sky", 28, 6.8, 2.2, "#D8E8FF")
    L.text("253 SCHUSS", 1, 1.0, 1.6, WHITE, outline="#2BB34A"); L.text("8 TEILIG", 12, 1.0, 1.6, "#3A8AE8")
    L.text("Brillant-Batteriefeuerwerk-Sortiment", 22, 1.2, 1.0, WHITE)
    siegel(L, 45.5, 10.2, 2.0); weco_logo(L, 40, 2, 4)
    Sd = Label(ST, "X05_l", T, H, weight=0.4); L2 = Sd
    grad(L2, 0, 0, T, H, "#1A5A9A", "#1FB5A8", 6, False)
    for yy in (0.4, 11.0):
        L2.rect(1, yy, 9, 1.4, PINK); L2.text("JE NUR 1x ANZÜNDEN", 1.2, yy + 0.3, 0.7, WHITE, maxw=8.5)
    L2.text("8 TEILIG", 12, 4.5, 3.0, WHITE); L2.rect(24, 2, 13, 8, GREY)
    para(L2, "Brillante Power-Effekt-Batterien inklusive 2 imposanten Leuchtkugel-Batterien.", 24.4, 9.6, 12.2, 7.2, WHITE)
    pruef(L2, 1, 2.5)
    mk_box("X05", "X05_Jewels_of_the_Sky", B, T, H, dict(f="X05_f", l="X05_l", r="X05_l", t="X05_t", b="W_right", u=C("#111111")))

    # J2 Little Monster (10.42) - F1
    B, T, H = 28, 5, 38
    L = Label(ST, "J02_f", B, H, "#F2B200")
    L.rect(1.5, 1.5, B - 3, H - 3, "#1A1030")
    L.rect(2, 31, 16, 4.6, BLACK); L.text("Helios Premium-Wunderkerzen", 2.4, 33.6, 0.9, "#E8C870"); L.text("je ca. 35 Sekunden, 40 St.", 2.4, 32.0, 0.7, "#E8C870")
    monster(L, 22, 32, 6, "#8A3FC8", WHITE, None)
    L.rect(19, 28.5, 7, 1.4, PINK); L.text("8-fach sortiert", 19.3, 28.8, 0.8, WHITE)
    monster(L, 8, 20, 9, "#2BB34A", WHITE, None)
    L.poly([(4, 24), (6, 27), (8, 24.5), (10, 27.4), (12, 24)], PINK)
    L.text("LITTLE", 12, 21, 3.4, ["#2BB34A", "#FFE000", PINK, "#8A3FC8", "#2BB34A", "#FFE000"], outline=WHITE, rot=8)
    L.text("MONSTER", 12, 17.2, 3.4, WHITE, outline="#8A3FC8", rot=8, maxw=14)
    L.quad([(3, 13), (25, 14.5), (25, 16.2), (3, 14.7)], PINK); L.text("Monstermäßiges-Jugendfeuerwerk-Sortiment", 3.4, 13.4, 0.75, WHITE, rot=4, maxw=21)
    mini_pack(L, 15, 5, 9, 6.5, "#2A5AB0", "FUNKEN-WIRBEL", WHITE, 4, "Bodenwirbel, 6 Stück")
    mini_pack(L, 3, 5.5, 8, 5.5, "#F28C1A", "PARTY KNALLER", WHITE, -5, "4 Stück")
    L.text("über 180", 3, 2.4, 1.6, WHITE); L.text("EINZELTEILE · Mit tollen Pyro-Highlights", 11, 2.6, 0.75, WHITE, maxw=14)
    siegel(L, 4, 28, 2.2); weco_logo(L, 22.5, 24.5, 3.5)
    f1_badge(L, 25.0, 35.6, 1.5)
    Sd = Label(ST, "J02_l", T, H, "#F2B200", weight=0.3)
    Sd.text("Monstermäßiges-Jugendfeuerwerk-Sortiment", 3.0, 2, 1.1, "#8A3FC8", rot=90, maxw=34); monster(Sd, 2.5, 35, 3, "#2BB34A")
    Tp = Label(ST, "J02_t", B, T, PINK, weight=0.3); Tp.text("LITTLE MONSTER", B / 2, 1.5, 2.2, "#FFE000", rot=180, align="CENTER")
    mk_box("J02", "J02_Little_Monster", B, T, H, dict(f="J02_f", l="J02_l", r="J02_l", t="J02_t", b="W_right", u=C("#F2B200")))

    # J3 Funkenritter (10.60) - F1
    B, T, H = 42, 8, 34
    L = Label(ST, "J03_f", B, H, "#101028")
    L.rect(0, 0, B, 1.2, "#1FB5A8"); L.rect(0, H - 1.2, B, 1.2, "#D0201A")
    for k in range(4):
        bolt(L, 12 + k * 8, H, 10 + k * 8, 2, 0.25, ("#FF9A1A", "#FFE000")[k % 2], k + 3, 6)
    packs = (("40 WUNDERKERZEN", "#2A1A4A"), ("FLITZE Feuerstein", "#E2741A"), ("KNATTER-KEGEL", "#8A1A1A"), ("CARAT", "#1FB5A8"),
             ("HEXE Mini-Blitze 8", "#6A2A9A"), ("KNIRPSE 50", "#1A8A6A"), ("STERNENTANZ", PINK), ("POWER FLASH 8", "#8AC81A"),
             ("BOY 6 Stück", "#2A5AB0"), ("KNALLTEUFEL", "#C8102E"), ("FEUER-KREISEL", "#E8A317"))
    for i, (t, c) in enumerate(packs):
        mini_pack(L, 15 + (i % 4) * 6.7, 3 + (i // 4) * 6.8, 6.2, 5.8, c, t, WHITE, (i % 3 - 1) * 5)
    cx = 7
    L.ellipse(cx, 13, 4.5, 6.5, "#1A1A1A", 20); L.poly([(cx - 5, 16), (cx + 5, 16), (cx + 6, 4), (cx - 6, 4)], "#B01A1A")
    L.circle(cx, 22, 5, "#F4F4F4", 24)
    for k in range(7):
        a = math.radians(30 + k * 20)
        L.poly([(cx + 4 * math.cos(a), 22 + 4 * math.sin(a)), (cx + 8 * math.cos(a), 22 + 8.5 * math.sin(a)), (cx + 4.5 * math.cos(a + 0.3), 22 + 4.5 * math.sin(a + 0.3))], ("#F28C1A", "#FFE000")[k % 2])
    L.circle(cx - 1.6, 22, 0.8, "#E2232A", 10); L.circle(cx + 1.6, 22, 0.8, "#E2232A", 10)
    L.circle(cx + 6, 12, 2.2, "#F28C1A", 16); L.circle(cx + 6, 12, 1.3, "#FFE000", 12)
    L.text("FUNKEN", 14, 27.5, 4.2, grad_letters("FUNKEN", "#3A6FD8", PINK), outline=WHITE, rot=6)
    L.text("RITTER", 17, 23.6, 4.2, WHITE, outline="#2347B8", rot=6)
    L.rect(15, 22, 22, 1.4, BLACK); L.text("FEURIGES-Jugendfeuerwerk-Sortiment", 15.4, 22.2, 0.85, WHITE, maxw=21)
    L.rect(0.8, 31, 8, 1.4, "#2347B8"); L.text("14-fach sortiert", 1.0, 31.25, 0.85, WHITE)
    siegel(L, 39.5, 30.0, 2.2); weco_logo(L, 34, 30.0, 3.6)
    L.text("395", 1.0, 1.8, 3.4, "#E2232A", outline=WHITE); L.text("EINZELTEILE", 8.0, 2.0, 0.9, WHITE)
    f1_badge(L, 39.5, 25.6, 1.5)
    Sd = Label(ST, "J03_l", T, H, weight=0.3); grad(Sd, 0, 0, T, H, PINK, "#F28C1A", 6)
    Sd.text("FEURIGES-Jugendfeuerwerk-Sortiment", 4.5, 2, 1.1, WHITE, rot=90, maxw=30)
    Tp = Label(ST, "J03_t", B, T, "#101028", weight=0.3); Tp.text("FUNKENRITTER", B / 2, 2.8, 2.6, WHITE, rot=180, align="CENTER")
    mk_box("J03", "J03_Funkenritter", B, T, H, dict(f="J03_f", l="J03_l", r="J03_l", t="J03_t", b="W_right", u=C("#101028")))

    # J4 Tischfeuerwerk, 5 Motive (10.43) - F1
    motifs = (("J04A", "PARTY BOMB", "#F2B22A", "#2347B8", "Mit fetziger Party-Füllung"), ("J04B", "FUNNY BOMB", "#2A6AD8", "#2BB34A", "Mit Humor-Füllung"),
              ("J04C", "PARTY GAG", "#8FD3F5", "#D0201A", "Mit ultimativer Party-Stimmungs-Füllung"), ("J04D", "PARTY STAR", "#F28C1A", PINK, "Mit Gute-Laune-Füllung"),
              ("J04E", "HAPPY NEW YEAR", "#1A2A6A", "#F28C1A", "Mit fetziger Party-Füllung"))
    for k, (pid, nm, bg, nc, sub) in enumerate(motifs):
        circ = 2 * math.pi * 3.5
        def dr(L, w, h, nm=nm, bg=bg, nc=nc, sub=sub, k=k):
            fan(L, w / 2, h * 0.4, w, light(bg, 0.25), 14, 360, 0.8)
            for p in range(2 + (k == 4)):
                person(L, w / 2 - 3 + p * 3, 3.5, 9, "#F4C8A0", ("#C8401A", "#6A3A1A", "#1A1A1A")[p], "short",
                       ("#2347B8", PINK, "#2BB34A")[p], "#2A2A2A", None, ("up", "point", "hips")[p], shoes=BLACK)
            if k == 1:
                L.circle(w / 2, 10, 0.5, "#E2232A", 10)
            L.text(nm, w / 2, h - 3.4, 2.4, nc, align="CENTER", outline=BLACK, ow=0.08, maxw=w * 0.95, italic=False)
            L.rect(0, h - 4.8, w, 1.0, dark(bg, 0.3)); L.text(sub, w / 2, h - 4.6, 0.5, WHITE, align="CENTER", maxw=w * 0.9)
            L.rect(w / 2 - 2, 0.3, 4, 2, BLACK); weco_logo(L, w / 2 - 1.8, 0.45, 3.6, box=False)
            f1_badge(L, w / 2 + 4.5, h - 6.5, 1.3)
        tube_label(pid + "_s", circ, 19, bg, dr, 0.5)
        g = Geo("FWP_" + pid + "_Tisch_" + nm.title().replace(" ", "_"), ST)
        g.cyl(4.0, 4.0, 0, 0.8, C("#111111"), top=C("#111111"), bottom=C("#111111"), segs=12)
        g.cyl(3.5, 3.5, 0.8, 19.8, S(pid + "_s"), segs=12)
        g.cyl(3.6, 3.2, 19.8, 20.6, C("#111111", 0.3), top=C("#111111", 0.3), segs=12)
        reg(pid, g, 8, 8, 20.6)

    # J5 Party-Fun-Bag (10.47) - F1
    B, T, H = 24, 6, 11
    L = Label(ST, "J05_f", B, H, "#8A2AA0")
    for i in range(30):
        rnd = random.Random(i)
        L.circle(rnd.uniform(0, B), rnd.uniform(0, H), 0.25, rnd.choice(RAINBOW), 6)
    swirl(L, 0, 0, B, H, ("#FFE000", "#2BB34A", PINK), 3, 4, 0.2)
    L.text("PARTY-", 7, 6.6, 2.0, "#9AE02A", rot=8, outline=BLACK); L.text("FUN-BAG", 8.5, 4.4, 2.0, WHITE, rot=8, outline=BLACK)
    L.text("Fetziges Tischfeuerwerk-Sortiment", 8, 3.0, 0.6, WHITE)
    L.rect(0, 8.4, 7, 1.2, PINK); L.text("Mit lustiger Party-Füllung", 0.2, 8.6, 0.5, WHITE, maxw=6.6)
    L.rect(0.6, 1.0, 5, 4.6, PINK); L.text("4", 1.0, 2.0, 2.8, WHITE); L.text("TEILIG", 3.0, 2.4, 0.7, WHITE)
    siegel(L, 21.8, 8.6, 1.6); weco_logo(L, 18.5, 1.0, 3.2)
    f1_badge(L, 16.0, 9.2, 1.3)
    Tp = Label(ST, "J05_t", B, T, "#8A2AA0", weight=0.4)
    Tp.rect(5, 0.5, 14, 5, "#C8D0E0")
    for i, c in enumerate(("#3A6FD8", "#E2232A", "#2BB34A", PINK)):
        Tp.circle(6.8 + i * 3.4, 3, 1.9, "#D0201A", 16); Tp.circle(6.8 + i * 3.4, 3, 1.6, c, 16)
    Sd = Label(ST, "J05_l", T, H, "#8A2AA0", weight=0.3); Sd.text("4-fach sortiert", 3, 1, 0.7, WHITE, rot=90)
    mk_box("J05", "J05_Party_Fun_Bag", B, T, H, dict(f="J05_f", l="J05_l", r="J05_l", t="J05_t", b="W_right", u=C("#8A2AA0")))
    for i, (nm, c) in enumerate((("PROSIT NEUJAHR", "#3A6FD8"), ("PARTY STAR", "#E2232A"), ("PROSIT NEUJAHR", "#2BB34A"), ("PARTY STAR", PINK))):
        pass   # die 4 Roehrchen sind nur durch das Sichtfenster (Druck auf der Oberseite) zu sehen

# =================================================================== Raketen (1.3)
def rocket(g, M, R):
    """Rakete laut 1.3, Achse +Z, Ursprung Stab-Unterkante, Masse in cm. Etikett-Front (u = 0.5) zeigt nach -Y."""
    g.M = M
    hr, hl = R["head_r"], R["head_l"]
    br, bl = R.get("body_r", hr * 0.6), R.get("body_l", 9.0)
    nl, sl = R.get("noz_l", 2.5), R["stick_l"]
    z0 = sl + 1.0
    z1 = z0 + hl
    head = R["head"]
    g.cyl(hr, hr, z0, z1, head, segs=12)
    tip = R.get("tip", "cone"); th = R.get("tip_h", 3.0); ts = R.get("tip_s", C("#0E0E0E", 0.3))
    if tip == "cone":
        g.cyl(hr, hr * 0.92, z1, z1 + 0.15, ts, segs=12); g.cyl(hr * 0.92, 0, z1 + 0.15, z1 + th, ts, segs=12)
    elif tip == "blunt":
        g.cyl(hr, hr * 0.85, z1, z1 + th * 0.55, ts, segs=12); g.cyl(hr * 0.85, hr * 0.4, z1 + th * 0.55, z1 + th, ts, top=ts, segs=12)
    elif tip == "ogive":
        g.cyl(hr, hr * 0.78, z1, z1 + th * 0.45, ts, segs=12); g.cyl(hr * 0.78, hr * 0.12, z1 + th * 0.45, z1 + th, ts, top=ts, segs=12)
    elif tip == "ball":
        r = R.get("ball_r", hr)
        zc = z1 + r * 0.85
        rings_ = [(-0.85, 0.53), (-0.4, 0.92), (0.2, 0.98), (0.7, 0.71), (1.0, 0.0)]
        prev = (z1, hr * 0.6)
        for dz, rr in rings_[1:]:
            g.cyl(prev[1], rr * r, prev[0], zc + dz * r, ts, segs=12)
            prev = (zc + dz * r, rr * r)
    else:   # flach
        g.cyl(hr, hr, z1, z1 + 0.05, head, top=C("#1A1A1A"), segs=12)
    zb1 = z0 - R.get("trans", 1.2)
    g.cyl(br, hr, zb1, z0, R.get("body_s", S("R_motor", MATT)), segs=12)
    zb0 = zb1 - bl
    if bl > 0:
        g.cyl(br, br, zb0, zb1, R.get("body_s", S("R_motor", MATT)), segs=12)
    ncol = R.get("noz", C("#F2701A", 0.45))
    g.cyl(br * 0.6, br, zb0 - nl, zb0, ncol, bottom=ncol, segs=10)
    if R.get("fin"):
        g.box(0.2, 2.0, 3.0, {k: ncol for k in "fblrtu"}, (br + 0.9, 0, zb0 - nl))
    # Holzstab 6 x 9 mm, seitlich am Motor, Oberkante 1 cm unter dem Kopf
    wood = S("R_wood", MATT)
    g.box(0.6, 0.9, sl, {k: wood for k in "fblrtu"}, (br + 0.6, 0, 0))
    g.M = None
    return sl + 1.0 + hl + th

def rocket_len(R):
    return R["stick_l"] + 1.0 + R["head_l"] + (R.get("tip_h", 3.0) if R.get("tip", "cone") != "flat" else 0.05)

def head_label(key, R, bg, draw, weight=0.5):
    circ = 2 * math.pi * R["head_r"]
    L = Label(ST, key, circ, R["head_l"], bg, weight=weight)
    draw(L, circ, R["head_l"])
    return S(key, GLOSS)

def vword(L, circ, h, word, col, outline=None, size=None, y0=None, font_rot=90):
    """Schrift laengs zur Achse (von unten nach oben lesbar), mittig vorn (u = 0.5)."""
    size = size or circ * 0.3
    L.text(word, circ * 0.5 + size * 0.35, y0 if y0 is not None else h * 0.08, size, col, rot=font_rot, outline=outline, ow=0.09, maxw=h * 0.86)

# =================================================================== Folientueten mit Kopfkarte
def bag(g, Lb, w0, w1, t0, t1, card, film_key, card_key, bottom=None, flat=11.5, bulge_x=None):
    """Klare Folientuete. x: 0 = Kopfkarten-Ende .. Lb; Breite w0 -> w1, Dicke t0 -> t1 (gerade verjuengt).
    Oberseite bedruckt (Etikett film_key, Druckart FILM), Unterseite klar. Kopfkarte (card x card_w) liegt flach oben auf."""
    bx = bulge_x if bulge_x is not None else card + 3.0
    W = lambda x: w0 if x <= bx else w0 + (w1 - w0) * (x - bx) / (Lb - bx)
    def Tz(x):
        if x <= flat:
            return 0.3
        if x <= bx:
            return 0.3 + (t0 - 0.3) * (x - flat) / max(0.01, bx - flat)
        return t0 + (t1 - t0) * (x - bx) / (Lb - bx)
    xs = [0, flat * 0.5, flat] + [flat + (Lb - flat) * i / 14 for i in range(1, 15)]
    ny = 8
    top, bot = [], []
    film = S(film_key, FILM)
    clear = bottom or C("#E8ECF0", 0.05, alpha=0.22)
    for x in xs:
        w, t = W(x), Tz(x)
        rt, rb = [], []
        for j in range(ny + 1):
            s = -1 + 2 * j / ny
            rt.append((x, s * w / 2, 0.05 + t * max(0.0, 1 - s * s) ** 0.35))
            rb.append((x, s * w / 2, 0.05))
        top.append(rt); bot.append(rb)
    for i in range(len(xs) - 1):
        for j in range(ny):
            q = [top[i][j], top[i + 1][j], top[i + 1][j + 1], top[i][j + 1]]
            uv = [(p[0] / Lb, (p[1] + w0 / 2) / w0) for p in q]
            g.face(q, uv, film, smooth=True)
            qb = [bot[i][j], bot[i][j + 1], bot[i + 1][j + 1], bot[i + 1][j]]
            g.face(qb, [(0, 0)] * 4, clear)
    # Schweissraender (klar, 1,2 cm) und Ende
    weld = C("#E8ECF0", 0.05, alpha=0.3)
    for side, sg in ((0, -1), (ny, 1)):
        for i in range(len(xs) - 1):
            xa, xb = xs[i], xs[i + 1]
            a = top[i][side]; b = top[i + 1][side]
            oa = (xa, sg * (W(xa) / 2 + 1.2), 0.05); ob = (xb, sg * (W(xb) / 2 + 1.2), 0.05)
            g.face([a, b, ob, oa] if sg < 0 else [b, a, oa, ob], [(0, 0)] * 4, weld)
    e = len(xs) - 1
    g.face([top[e][j] for j in range(ny + 1)], [(0, 0)] * (ny + 1), weld)
    # Kopfkarte (Karton 1,2 mm) flach auf dem verschweissten Ende
    if card_key:
        g.box(card, w0, 0.12, {"t": S(card_key, GLOSS), "f": C("#E0E0E0"), "b": C("#E0E0E0"), "l": C("#E0E0E0"), "r": C("#E0E0E0"),
                               "u": C("#F0F0F0", 0.6)}, (card / 2, 0, 0.36))
    return W, Tz

def place_rockets(g, rockets, W, Tz, x_tip0, spread=None, layers=2, converge=0.35):
    """rockets: Liste (R, x_tip). Spitzen zur Kopfkarte (-X), Etikett nach oben, Staebe laufen zusammen."""
    n = len(rockets)
    for i, (R, xt) in enumerate(rockets):
        tot = rocket_len(R)
        w = (spread or W(xt) - 4.0)
        y = (w / 2 - i * w / max(1, n - 1)) if n > 1 else 0.0
        upper = layers > 1 and i % 2 == 1
        z = R["head_r"] + 0.15 + (R["head_r"] * 1.7 if upper else 0.0)
        yaw = math.atan2(y * (1 - converge), tot)
        pitch = math.atan2(z - 0.9, tot)
        M = (Matrix.Translation((xt, y, z)) @ Matrix.Rotation(-yaw, 4, "Z") @ Matrix.Rotation(pitch, 4, "Y")
             @ Matrix.Rotation(math.radians(-90), 4, "Y") @ Matrix.Rotation(math.radians(90), 4, "Z") @ Matrix.Translation((0, 0, -tot)))
        rocket(g, M, R)

def lying_box(g, x, y, B, T, H, faces, rz=0.0):
    """Kleine Schachtel liegend in der Tuete: Front nach oben."""
    g.M = Matrix.Translation((x, y, T / 2 + 0.1)) @ Matrix.Rotation(math.radians(rz), 4, "Z") @ Matrix.Rotation(math.radians(-90), 4, "X") @ Matrix.Translation((0, 0, -H / 2))
    g.box(B, T, H, faces)
    g.M = None

def lying_cyl(g, x, y, r, L, surf, rz=0.0, cap=None):
    g.M = Matrix.Translation((x, y, r + 0.1)) @ Matrix.Rotation(math.radians(rz), 4, "Z") @ Matrix.Rotation(math.radians(90), 4, "Y") @ Matrix.Rotation(math.radians(-90), 4, "Z") @ Matrix.Translation((0, 0, -L / 2))
    g.cyl(r, r, 0, L, surf, top=cap, bottom=cap, segs=10)
    g.M = None

def small_pack_label(key, B, H, bg, title, col=WHITE, sub=None, deco=None, weight=0.5):
    L = Label(ST, key, B, H, bg, weight=weight)
    if deco:
        deco(L, B, H)
    L.text(title, B / 2, H * 0.62, min(H * 0.22, 1.6), col, align="CENTER", outline=BLACK, ow=0.07, maxw=B * 0.9)
    if sub:
        L.text(sub, B / 2, H * 0.12, min(H * 0.1, 0.8), col, align="CENTER", italic=False, maxw=B * 0.9)
    return S(key)

def build_rocketsets():
    st = ST
    Label(st, "R_motor", 2 * math.pi * 1.2, 10, "#111111", weight=0.3)
    Lm = st.labels[st.index["R_motor"]]
    for i in range(6):
        Lm.rect(1.0 + i * 1.1, 2.0, 0.1, 4.5 + (i % 3), "#8A8A8A")
    Lm.rect(0, 0.6, 7.6, 0.15, WHITE); Lm.rect(0, 1.0, 7.6, 0.15, WHITE); Lm.rect(0, 1.4, 7.6, 0.25, "#D0201A")
    Lw = Label(st, "R_wood", 3, 20, "#C9A26B", weight=0.2)
    for i in range(10):
        Lw.rect(0, i * 2 + 0.3, 3, 0.25, "#B08A55")

    # ---------------------------------------------------- 6.1 Phantoms and Ghosts (nach Fabians Foto, klare Tuete)
    GH = dict(head_r=1.7, head_l=11.0, body_r=1.0, body_l=9.0, noz_l=2.5, stick_l=55.0, tip="blunt", tip_h=3.0, noz=C("#D3121B", 0.4))
    PH = dict(head_r=1.3, head_l=16.0, body_r=1.1, body_l=0.0, noz_l=2.0, stick_l=45.0, tip="flat", tip_h=0.05, noz=C("#D3121B", 0.4))
    gcols = {"blau": ("#3E7FD6", "#F2E600", "#F2E600"), "schwarz": ("#111111", "#E0218A", "#F2E600"),
             "magenta": ("#B3197F", "#111111", "#F2E600"), "gelb": ("#F2E600", "#3E7FD6", "#3A6FD0")}
    heads = {}
    for k, (bg, bu, nk) in gcols.items():
        def d(L, c, h, bu=bu, nk=nk):
            L.star(c * 0.5, h * 0.62, h * 0.3, h * 0.14, 12, bu, 0.2)
            vword(L, c, h, "Ghost", WHITE, BLACK, c * 0.3, h * 0.24)
            L.text("NICO", c * 0.5 + c * 0.04, h * 0.02, c * 0.11, nk, rot=90, italic=False)
            for i in range(5):
                L.rect(c * (0.05 + i * 0.04), h * 0.15, c * 0.015, h * 0.6, "#888888")
        heads["G" + k] = dict(GH, head=head_label("R61_ghost_" + k, GH, bg, d))
    for k, bg in (("blau", "#3E7FD6"), ("schwarz", "#111111")):
        def d(L, c, h):
            L.star(c * 0.5, h * 0.7, h * 0.2, h * 0.1, 12, WHITE, 0.2)
            vword(L, c, h, "Phantom", "#C21A8C", WHITE, c * 0.32, h * 0.12)
            L.text("NICO", c * 0.55, h * 0.02, c * 0.12, "#F2E600", rot=90, italic=False)
        heads["P" + k] = dict(PH, head=head_label("R61_phantom_" + k, PH, bg, d))
    order = [("G", "gelb"), ("G", "schwarz"), ("P", "blau"), ("G", "magenta"), ("P", "schwarz"), ("G", "blau"),
             ("P", "blau"), ("G", "schwarz"), ("P", "schwarz"), ("G", "blau"), ("P", "blau")]
    # Folie: oben einzelne Motive, ab x = 58 Magenta-Band (Betrachter-Koordinaten: Kopfkarte oben)
    Lb, w0 = 90.0, 29.0
    F = Label(st, "R61_film", w0, Lb, None, weight=0.5, rot90=True)
    Y = lambda x: Lb - x       # Tueten-x -> Betrachter-Hoehe
    F.poly([(10, Y(18)), (14, Y(16)), (18, Y(18)), (17, Y(23)), (11, Y(23))], "#EDEDED")
    F.circle(12.5, Y(19.5), 0.7, BLACK, 10); F.circle(15.5, Y(19.5), 0.7, BLACK, 10); F.poly([(13.2, Y(21.5)), (14.8, Y(21.5)), (14, Y(22.5))], BLACK)
    F.star(20, Y(30), 4.0, 1.6, 12, WHITE, 0.3); F.star(20, Y(30), 1.6, 0.7, 9, BLACK, 0.6)
    F.path([(4, Y(44)), (6, Y(38)), (9, Y(35)), (12, Y(38)), (14, Y(44))], 0.35, "#2E63C9")
    F.rect(0, 0, w0, Y(58), "#C61C8C")
    F.text("Phantoms", w0 / 2, Y(64), 3.4, "#C61C8C", align="CENTER", outline=WHITE, ow=0.1)
    F.text("and Ghosts", w0 / 2, Y(68.5), 2.6, WHITE, align="CENTER")
    F.poly([(3, Y(72)), (6, Y(70)), (9, Y(73)), (8, Y(80)), (3.5, Y(80))], "#2A0A2C")
    F.circle(5, Y(74), 0.45, "#E35FB4", 8); F.circle(7, Y(74), 0.45, "#E35FB4", 8)
    F.text("CATCH ME", 6, Y(82), 0.8, "#E35FB4", align="CENTER", italic=False)
    F.star(20, Y(80), 5.5, 2.6, 12, "#FFE600", 0.25); F.text("11", 20, Y(81.5), 3.6, BLACK, align="CENTER")
    K = Label(st, "R61_card", w0, 12.0, BLACK, weight=0.8, rot90=True)
    K.poly([(0, 3.0), (w0, 6.0), (w0, 9.5), (0, 6.5)], "#A81E80")
    K.rect(0, 0, w0, 0.6, "#FFE600"); K.text("11-teiliges Raketensortiment", w0 / 2, 0.08, 0.42, BLACK, align="CENTER", italic=False)
    K.text("Phantoms", 3, 5.0, 3.0, "#C61C8C", outline=WHITE, ow=0.1); K.text("and Ghosts", 6, 2.4, 2.2, WHITE)
    K.text("11 Sound-Raketen", 17.5, 1.2, 0.8, WHITE)
    K.rect(23, 9.2, 5.5, 2.6, "#FFE600"); flames(K, 23, 28.5, 9.2, 1.5, ("#F25C05",), 4, 5); K.text("NICO", 25.75, 10.3, 1.2, BLACK, align="CENTER", italic=False)
    K.circle(19.5, 10.5, 1.1, "#F2B200", 14); K.star(1.6, 10.6, 1.2, 0.5, 10, WHITE)
    qr(K, 25.5, 1.0, 2.6)
    g = Geo("FWP_R61_Phantoms_and_Ghosts", st)
    Wf, Tf = bag(g, Lb, w0, 12.0, 7.5, 2.0, 12.0, "R61_film", "R61_card")
    rk = []
    for i, (t, k) in enumerate(order):
        R = heads[t + k]
        rk.append((R, 16.0 + 0.6 * (i % 3) if t == "G" else 23.5 + 0.4 * (i % 3)))
    place_rockets(g, rk, Wf, Tf, 16.0, spread=21.0)
    reg("R61", g, Lb, w0 + 2.4, 7.6, kind="bag")

    # ---------------------------------------------------- generische Raketen-Tuete
    def rocket_bag(pid, oname, Lb, w0, w1, t0, card, rockets, film_draw, card_draw, extra=None, spread=None, layers=2, t1=2.0):
        F = Label(st, pid + "_film", w0, Lb, None, weight=0.45, rot90=True)
        film_draw(F, w0, Lb)
        K = Label(st, pid + "_card", w0, card, weight=0.8, rot90=True)
        card_draw(K, w0, card)
        g = Geo("FWP_" + oname, st)
        Wf, Tf = bag(g, Lb, w0, w1, t0, t1, card, pid + "_film", pid + "_card", flat=card - 0.5)
        place_rockets(g, rockets, Wf, Tf, card + 3, spread=spread, layers=layers)
        if extra:
            extra(g, Wf)
        reg(pid, g, Lb, w0 + 2.4, t0 + 0.2, kind="bag")

    def stars_film(F, w, L, cols, seed):
        rnd = random.Random(seed)
        for i in range(10):
            F.star(rnd.uniform(2, w - 2), rnd.uniform(4, L * 0.55), rnd.uniform(1, 2.2), 0.6, 5, rnd.choice(cols), rnd.random())

    # 6.2 Heroes of Fire: 27 Raketen in 3 Groessen
    hcols = ["#8B3FC7", "#6BD425", "#3A7BD5", "#F2E600", "#E83E8C"]
    sizes = (("gross", 1.7, 11.0, 1.0, 55.0), ("mittel", 1.4, 9.0, 0.85, 48.0), ("klein", 1.1, 7.0, 0.7, 40.0))
    hero = {}
    for sn, hr, hl, brr, sl in sizes:
        for ci, c in enumerate(hcols):
            R0 = dict(head_r=hr, head_l=hl, body_r=brr, body_l=hl * 0.8, stick_l=sl, tip="cone", tip_h=hr * 1.6)
            def d(L, cc, h, c=c):
                vword(L, cc, h, "Power-Effekt", "#1A1A1A", None, cc * 0.2, h * 0.1)
                L.rect(0, 0, cc, h * 0.06, BLACK)
            hero[(sn, ci)] = dict(R0, head=head_label("R62_%s_%d" % (sn, ci), R0, c, d, 0.35))
    rk = []
    for i in range(27):
        sn = sizes[i % 3][0]
        rk.append((hero[(sn, i % 5)], 13.0 + (i % 3) * 1.5))
    def hof_card(K, w, h):
        grad(K, 0, 0, w, h, "#F28C1A", "#C8102E", 6); flames(K, 0, w, 0, h * 0.4, ("#FFB000", "#FFE45C"), 10, 2)
        K.text("HEROES OF FIRE", w / 2, h * 0.4, h * 0.3, "#FFE000", align="CENTER", outline=BLACK, maxw=w * 0.75)
        K.text("27-teiliges Raketensortiment", w / 2, h * 0.12, h * 0.1, WHITE, align="CENTER", italic=False)
        nico_logo(K, w - 7, h * 0.55, 6); nico_dragon(K, 3, h * 0.7, 1.8)
    rocket_bag("R62", "R62_Heroes_of_Fire", 90.0, 39.0, 16.0, 9.0, 10.0, rk,
               lambda F, w, L: (stars_film(F, w, L, ("#F28C1A", "#FFE000"), 3), F.rect(0, 0, w, L * 0.25, "#C8102E"),
                                F.text("HEROES OF FIRE", w / 2, L * 0.12, 2.6, "#FFE000", align="CENTER", outline=BLACK)),
               hof_card, spread=33.0, layers=3)

    # 6.3 Golden Hero: 5 Raketen, goldene Spitzen, 2 Etiketten-Sorten
    gold_tip = C("#E8A317", 0.25, 0.8)
    GHR = dict(head_r=2.0, head_l=10.0, body_r=1.2, body_l=12.0, noz_l=6.0, stick_l=60.0, tip="cone", tip_h=6.5, tip_s=gold_tip)
    def brocade(L, c, h):
        L.rect(0, 0, c, h, "#3A2410"); sparks(L, c * 0.5, h * 0.6, h * 0.3, "#F2C84A", 14, 0.1)
        L.text("GOLDEN", c * 0.32, h * 0.15, c * 0.09, WHITE, rot=90, italic=False)
        vword(L, c, h, "Brocade", "#F2C84A", BLACK, c * 0.2, h * 0.12)
        L.rect(0, 0, c, 1.0, "#FFE000"); L.text("NICO", c * 0.5, 0.2, 0.6, BLACK, align="CENTER", italic=False)
    def willow(L, c, h):
        L.rect(0, 0, c, h, "#E8C040"); dots(L, 0, 0, c, h, "#FFF6C8", 40, 0.1, 4)
        L.text("GOLDEN", c * 0.32, h * 0.15, c * 0.09, WHITE, rot=90, italic=False)
        vword(L, c, h, "Willow", "#2A1A0A", "#F2C84A", c * 0.2, h * 0.12)
        L.rect(0, 0, c, 1.0, "#FFE000"); L.text("NICO", c * 0.5, 0.2, 0.6, BLACK, align="CENTER", italic=False)
    hb = dict(GHR, head=head_label("R63_brocade", GHR, "#3A2410", brocade))
    hw = dict(GHR, head=head_label("R63_willow", GHR, "#E8C040", willow))
    def gh_card(K, w, h):
        grad(K, 0, 0, w, h, "#E8A317", "#FFE066", 6); K.rect(0, h * 0.85, w, h * 0.15, "#3A2410")
        K.text("GOLDEN HERO", w * 0.45, h * 0.38, h * 0.3, "#F28C1A", align="CENTER", outline="#5A3A0A", maxw=w * 0.7)
        nico_dragon(K, w - 2.5, h * 0.62, 1.6); nico_logo(K, w - 7, 0.2, 5.5)
        K.rect(0, 0, w * 0.6, h * 0.18, "#FFE000"); K.text("Ausgewählte Gold-Stern-Effekte", 0.4, 0.3, h * 0.09, BLACK, italic=False)
    rocket_bag("R63", "R63_Golden_Hero", 98.0, 30.0, 12.0, 6.0, 10.0, [(R, 13.0) for R in (hb, hw, hb, hw, hb)],
               lambda F, w, L: (stars_film(F, w, L, ("#F2C84A",), 5), F.rect(0, 0, w, L * 0.2, "#E8A317"),
                                F.text("GOLDEN HERO", w / 2, L * 0.08, 2.4, "#5A3A0A", align="CENTER")),
               gh_card, spread=22.0, layers=1)

    # 6.4 World Champion: 7 Ogiven-Raketen + Fontaenen, Vulkan, Stab-Batterien, Boeller
    wcol = (("#FFE000", ""), ("#D0201A", "DEVIL"), ("#8AA8D0", ""), ("#2BB34A", ""), (PINK, ""), ("#1FB5A8", ""), ("#E8A040", ""))
    WCR = dict(head_r=2.25, head_l=14.0, body_r=1.1, body_l=8.0, stick_l=55.0, tip="ogive", tip_h=4.5)
    wcr = []
    for i, (c, t) in enumerate(wcol):
        def d(L, cc, h, c=c, t=t):
            L.rect(0, 0, cc, h, "#0A0A0A")
            for k in range(8):
                L.rect(cc * k / 8, 0, cc * 0.01, h, "#2A2A2A")
            L.rect(0, h * 0.2, cc, h * 0.35, c); L.circle(cc * 0.5, h * 0.45, cc * 0.06, WHITE, 12)
            if t:
                L.text(t, cc * 0.5, h * 0.24, cc * 0.07, WHITE, align="CENTER", italic=False)
            L.rect(0, 0, cc, h * 0.12, BLACK); L.text("weco", cc * 0.5, h * 0.02, cc * 0.06, PINK, align="CENTER", italic=False)
        wcr.append(dict(WCR, head=head_label("R64_%d" % i, WCR, "#0A0A0A", d, 0.35), tip_s=C("#0E0E0E", 0.2)))
    def wc_film(F, w, L):
        F.rect(0, L * 0.42, w, 5.0, "#000000"); F.rect(0, L * 0.42 + 5, w, 5.0, "#DD0000"); F.rect(0, L * 0.42 + 10, w, 5.0, "#FFCE00")
        siegel(F, w / 2, L * 0.42 + 7.5, 8.0)
        F.text("RAKETEN – MADE IN GERMANY", w / 2, L * 0.42 - 1.6, 1.0, WHITE, align="CENTER", outline=BLACK)
    def wc_card(K, w, h):
        flames(K, 0, w, 0, h, FIRE, 12, 4)
        K.text("WORLD", 3, h * 0.55, h * 0.3, WHITE, rot=5, outline="#C8102E"); K.text("CHAMPION", 9, h * 0.22, h * 0.3, WHITE, rot=5, outline="#C8102E")
        K.text("Innovatives-Familien-Sortiment", w * 0.42, 0.3, h * 0.09, WHITE)
        K.circle(w - 3, h / 2, 2.6, "#C8CCD0", 20); flag_de(K, w - 4.6, h / 2 - 1, 3.2, 2); weco_logo(K, w - 4.6, h / 2 - 2.4, 3.2, box=False)
        K.rect(0.4, h - 2, 6, 1.6, BLACK); K.text("über 20 EINZELTEILE", 0.6, h - 1.7, 0.6, WHITE, maxw=5.6)
    fb = small_pack_label("R64_firebees", 2 * math.pi * 3.5, 13, "#F2B22A", "Fire Bees", BLACK, deco=lambda L, w, h: sparks(L, w / 2, h * 0.4, 3, "#2A1A0A", 10, 0.2))
    cb = small_pack_label("R64_crazybees", 2 * math.pi * 3.5, 13, PINK, "Crazy Bees", WHITE, deco=lambda L, w, h: sparks(L, w / 2, h * 0.4, 3, "#FFE000", 10, 0.2))
    vu = small_pack_label("R64_vulkan", 15, 9, "#C87AC8", "Überraschungs-Vulkan", WHITE)
    sb1 = small_pack_label("R64_superb", 7, 4, "#D0201A", "Super-Böller I", WHITE, weight=0.3)
    sb2 = small_pack_label("R64_china", 7, 5, "#E8E8E8", "Riesen-China-Böller D", "#D0201A", weight=0.3)
    def wc_extra(g, Wf):
        lying_cyl(g, 60, -7, 3.5, 13, fb, 90, C("#2A2A2A")); lying_cyl(g, 60, 7, 3.5, 13, cb, 90, C("#2A2A2A"))
        lying_box(g, 76, -5, 15, 9, 9, dict(f=vu, b=C("#C87AC8"), l=C("#C87AC8"), r=C("#C87AC8"), t=C("#C87AC8"), u=C("#C87AC8")), 90)
        g.M = Matrix.Translation((76, 7, 0.1)); g.cyl(3.5, 0.5, 0, 7, C("#8A3FC8"), bottom=C("#8A3FC8")); g.M = None
        for k in (-1, 1):
            lying_cyl(g, 90, k * 3.5, 1.5, 22, C("#8A3FC8", 0.4), 0, C("#1A1A1A"))
        lying_box(g, 86, -1, 7, 2, 4, dict(f=sb1, b=C("#D0201A"), l=C("#D0201A"), r=C("#D0201A"), t=C("#D0201A"), u=C("#D0201A")))
        lying_box(g, 86, 4, 7, 2, 5, dict(f=sb2, b=C("#E8E8E8"), l=C("#E8E8E8"), r=C("#E8E8E8"), t=C("#E8E8E8"), u=C("#E8E8E8")))
        for k in (-1, 1):
            lying_cyl(g, 96, k * 2.5, 0.8, 5, C("#D0201A", 0.5), 0, C("#D0201A"))
    rocket_bag("R64", "R64_World_Champion", 110.0, 34.0, 26.0, 12.0, 9.0, [(R, 12.0) for R in wcr], wc_film, wc_card, wc_extra,
               spread=29.0, layers=1, t1=9.0)

    # 6.5 Rocket Clash: 8 Effektraketen + 4 Kugelraketen
    ecols = ("#E2232A", "#2BB34A", "#2BB34A", "#F28C1A", "#FFE000", "#2BB34A", "#F2B22A", "#FFE000")
    ER = dict(head_r=2.0, head_l=9.0, body_r=1.2, body_l=12.0, stick_l=60.0, tip="cone", tip_h=7.0, tip_s=C("#0E0E0E", 0.15))
    erk = []
    for i, c in enumerate(ecols):
        def d(L, cc, h, c=c, i=i):
            dots(L, 0, 0, cc, h, light(c, 0.5), 30, 0.12, i); L.rect(0, 0, cc, h * 0.18, BLACK)
            L.text("weco", cc * 0.5, h * 0.03, cc * 0.06, PINK, align="CENTER", italic=False)
        erk.append(dict(ER, head=head_label("R65_e%d" % i, ER, c, d, 0.3)))
    kcols = ("#D0201A", "#1A9A3A", "#7A2AB0", "#E8A317")
    krk = []
    for i, c in enumerate(kcols):
        KR = dict(head_r=0.9, head_l=10.0, body_r=0.7, body_l=3.0, stick_l=50.0, tip="ball", ball_r=2.25, tip_s=C(c, 0.3, 0.9))
        krk.append(dict(KR, head=S("R65_kopf", GLOSS)))
    Label(st, "R65_kopf", 2 * math.pi * 0.9, 10, "#2A2A2A", weight=0.2)
    def rc_card(K, w, h):
        K.rect(0, 0, w, h, "#101828"); burst(K, w * 0.2, h * 0.5, h * 0.5, ("#E2232A", "#FFE000"), 2)
        K.text("ROCKET CLASH", w * 0.55, h * 0.4, h * 0.3, WHITE, align="CENTER", outline="#E2232A", maxw=w * 0.6)
        K.text("Kugel- und Effektraketen", w * 0.55, h * 0.12, h * 0.1, "#FFE000", align="CENTER"); weco_logo(K, w - 6, h * 0.3, 5.4)
    rocket_bag("R65", "R65_Rocket_Clash", 90.0, 38.0, 16.0, 9.0, 10.0, [(R, 13.0) for R in (erk[:4] + krk[:2] + erk[4:] + krk[2:])],
               lambda F, w, L: (F.circle(w / 2, L * 0.5, 4, "#111111", 24), F.ring(w / 2, L * 0.5, 4, 0.5, "#E8A317", 0, 360),
                                F.text("Qualität", w / 2, L * 0.5, 0.9, WHITE, align="CENTER")),
               rc_card, spread=32.0, layers=2)

    # 6.6 Prestige: 5 Premium-Gold-Raketen, Sorte I / II
    PRR = dict(head_r=2.3, head_l=10.0, body_r=1.4, body_l=14.0, stick_l=60.0, tip="blunt", tip_h=6.0, fin=True)
    pr = {}
    for nm, bg, gb, rb in (("I", "#2A0A3A", "#FFE000", PINK), ("II", "#0A3A4A", "#C8782A", "#8FD3F5")):
        def d(L, cc, h, bg=bg, gb=gb, rb=rb, nm=nm):
            for k in range(6):
                L.ring(cc * (0.2 + 0.15 * k), h * (0.3 + 0.08 * (k % 3)), 1.2, 0.08, "#C89A2A", 0, 300, 16)
            L.quad([(0, h * 0.72), (cc, h * 0.62), (cc, h * 0.74), (0, h * 0.84)], gb); L.text("GOLD", cc * 0.5, h * 0.7, h * 0.08, WHITE, align="CENTER", outline=BLACK)
            L.quad([(0, h * 0.52), (cc, h * 0.44), (cc, h * 0.56), (0, h * 0.64)], rb); L.text("RAKETE", cc * 0.5, h * 0.5, h * 0.08, WHITE, align="CENTER")
            L.text(nm, cc * 0.5, h * 0.22, h * 0.18, WHITE, align="CENTER", italic=False)
            L.rect(0, 0, cc, h * 0.16, "#F2A21A"); weco_logo(L, cc * 0.4, h * 0.01, cc * 0.2, box=False, txt_col=WHITE)
        pr[nm] = dict(PRR, head=head_label("R66_" + nm, PRR, bg, d), tip_s=C("#1A1A1A", 0.6))
    def pr_card(K, w, h):
        K.rect(0, 0, w, h, "#111111"); K.rect(0, 0, w, 0.5, "#C89A2A"); K.rect(0, h - 0.5, w, 0.5, "#C89A2A")
        K.text("PRESTIGE", w / 2, h * 0.38, h * 0.32, "#E8C060", align="CENTER", maxw=w * 0.7)
        K.text("Premium-Gold-Raketen", w / 2, h * 0.14, h * 0.1, WHITE, align="CENTER", italic=False); weco_logo(K, w - 6, h * 0.3, 5.4)
    rocket_bag("R66", "R66_Prestige", 97.0, 32.0, 13.0, 7.0, 10.0, [(pr[n], 13.0) for n in ("I", "II", "I", "II", "I")],
               lambda F, w, L: (F.circle(w / 2, L * 0.5, 4, "#111111", 24), F.ring(w / 2, L * 0.5, 4, 0.5, "#C89A2A", 0, 360), F.text("Qualität", w / 2, L * 0.5, 0.9, WHITE, align="CENTER")),
               pr_card, spread=24.0, layers=1)

    # 6.7 Super Sonic: 7 Raketen + Kleinteile-Schachteln
    SSR = dict(head_r=2.0, head_l=8.0, body_r=1.1, body_l=7.0, stick_l=40.0, tip="blunt", tip_h=3.5, tip_s=C("#141414", 0.6))
    ssr = []
    for i in range(7):
        outer = i in (0, 6)
        def d(L, cc, h, outer=outer):
            L.text("BURST ROCKET" if outer else "RED STAR ROCKET", cc * 0.5 + 0.3, h * 0.08, cc * 0.12, WHITE if not outer else "#FFE000", rot=90, maxw=h * 0.85)
        ssr.append(dict(SSR, head=head_label("R67_%s" % ("o" if outer else "i"), SSR, "#E2541E" if outer else "#4A3AB8", d, 0.3) if i in (0, 1) else None))
    ssr = [dict(R, head=ssr[0]["head"] if i in (0, 6) else ssr[1]["head"]) for i, R in enumerate(ssr)]
    packs = (("KNATTER-FRITZE 20", "#2A5AD8", 9, 6), ("Knallteufel 50", "#D0201A", 8, 5), ("Knallteufel 50", "#D0201A", 8, 5),
             ("Knallerbsen 10", "#2A5AD8", 7, 5), ("Wunderkerzen", "#1A9A3A", 18, 4), ("Color-Sprüher", "#E83E8C", 18, 4),
             ("Funkenwirbel 6", "#3A6FD8", 8, 5), ("Dicke Brummer 3", "#F2D000", 8, 5), ("Feuer-Wirbel 10", "#D0201A", 8, 5),
             ("Meteorite 6", "#111111", 8, 5), ("Meteorite 6", "#111111", 8, 5))
    pl = {}
    for t, c, B, H in packs:
        if t not in pl:
            pl[t] = small_pack_label("R67_" + t.split()[0].replace("-", "_").lower(), B, H, c, t, WHITE if c != "#F2D000" else BLACK, weight=0.35)
    inh = small_pack_label("R67_inhalt", 7, 9, WHITE, "INHALT", BLACK, weight=0.3, deco=lambda L, w, h: warn_lines(L, 0.8, 0.8, 5.4, 4.5, "#8A8A8A"))
    def ss_extra(g, Wf):
        pos = [(30, -6), (30, 5), (38, -5), (38, 5), (46, 0), (54, 0), (61, -4), (61, 5), (68, -3), (68, 4), (74, 0)]
        for (t, c, B, H), (x, y) in zip(packs, pos):
            cm_ = C(c)
            lying_box(g, x, y, B, 3, H, dict(f=pl[t], b=cm_, l=cm_, r=cm_, t=cm_, u=cm_), 90 if B > 10 else (8 if x % 2 else -6))
        lying_box(g, 20, 0, 7, 0.2, 9, dict(f=inh, b=C(WHITE), l=C(WHITE), r=C(WHITE), t=C(WHITE), u=C(WHITE)), 15)
    def ss_card(K, w, h):
        K.rect(0, 0, w, h, "#0A1030")
        for k in range(6):
            K.path([(0, h * (0.2 + k * 0.12)), (w * 0.5, h * (0.4 + k * 0.08)), (w, h * (0.1 + k * 0.14))], 0.25, ("#3A6FE0", "#8A3FC8")[k % 2])
        K.rect(0.4, 1.0, 5, 4.6, WHITE); K.text("220", 0.7, 2.6, 1.8, BLACK); K.text("EINZELTEILE", 0.7, 1.4, 0.55, BLACK, italic=False)
        K.text("SUPER", 7, h * 0.52, h * 0.28, "#3A6FE0", outline=BLACK); K.text("SONIC", 8, h * 0.22, h * 0.28, WHITE, outline=BLACK)
        K.rect(0, h - 1.4, 11, 1.4, "#8FD3F5"); K.text("Inkl. 7 Super-Effekt-Raketen", 0.2, h - 1.15, 0.55, BLACK)
        siegel(K, w - 3, h * 0.6, 2.2); K.rect(0, 0, w, 0.9, "#1FB5A8"); K.text("Mega-Familien-Sortiment", w * 0.4, 0.15, 0.6, WHITE)
        weco_logo(K, w - 6, 0.95, 3.4, box=False)
    rocket_bag("R67", "R67_Super_Sonic", 70.0, 24.0, 14.0, 7.0, 9.0, [(R, 12.0) for R in ssr], lambda F, w, L: None, ss_card, ss_extra,
               spread=19.0, layers=1)

    # X1 Snap & Sparkle (10.61)
    BLR = dict(head_r=2.0, head_l=9.0, body_r=1.3, body_l=12.0, stick_l=50.0, tip="cone", tip_h=5.0)
    def blaze(L, cc, h):
        flames(L, 0, cc, 0, h * 0.6, ("#B3200E", "#F28C1A"), 6, 3); monster(L, cc * 0.3, h * 0.6, 2.0, "#E2541E")
        vword(L, cc, h, "BLAZE", "#FFD200", BLACK, cc * 0.22, h * 0.1)
    def spark(L, cc, h):
        bolt(L, cc * 0.3, h, cc * 0.25, 0, 0.2, WHITE, 2); vword(L, cc, h, "SPARK", "#2A5AD8", WHITE, cc * 0.22, h * 0.1)
    rb = dict(BLR, head=head_label("X01_blaze", BLR, "#E2541E", blaze, 0.35))
    rs = dict(BLR, head=head_label("X01_spark", BLR, "#8FD3F5", spark, 0.35))
    GGR = dict(head_r=1.75, head_l=14.0, body_r=1.0, body_l=0.0, stick_l=50.0, tip="flat", noz=C("#F2701A", 0.45),
               head=S("X01_glitter", METAL))
    Label(st, "X01_glitter", 2 * math.pi * 1.75, 14, "#E8B830", weight=0.3)
    Lg = st.labels[st.index["X01_glitter"]]
    dots(Lg, 0, 0, 11, 14, "#FFF2B0", 50, 0.12, 2); Lg.text("GOLD GLITTER", 5.5, 1, 1.0, "#D8D8E0", rot=90, maxw=12)
    ks = small_pack_label("X01_knallschote", 8, 15, "#D0201A", "KNALL SCHOTE", "#FFE000", "6 Crackling-Peitschen",
                          deco=lambda L, w, h: (L.ellipse(w / 2, h * 0.35, 1.6, 3.2, "#2BB34A", 16), L.poly([(w / 2 - 3, h * 0.45), (w / 2 + 3, h * 0.45), (w / 2, h * 0.55)], "#E8C070")))
    bi = small_pack_label("X01_biene", 10, 7, "#2BB34A", "NICO BIENE", WHITE, "5x NICO Biene", deco=lambda L, w, h: L.star(w * 0.75, h * 0.4, 1.5, 0.8, 6, PINK))
    kt = small_pack_label("X01_knallteufel", 10, 7, "#A8A8B0", "SILBER KNALLTEUFEL", "#D0201A", "50 lustige Trickknaller")
    bc = small_pack_label("X01_blitzcracker", 10, 7, "#D0201A", "BLITZ CRACKER", WHITE, "10 Stück Blitzcracker")
    def snap_extra(g, Wf):
        for (lab, col, x, y, B, H) in ((bc, "#D0201A", 30, -3, 10, 7), (kt, "#A8A8B0", 40, 3, 10, 7), (bi, "#2BB34A", 50, -2, 10, 7), (ks, "#D0201A", 62, 0, 8, 15)):
            cm_ = C(col)
            lying_box(g, x, y, B, 3, H, dict(f=lab, b=cm_, l=cm_, r=cm_, t=cm_, u=cm_), 90 if H > 10 else 0)
        lying_cyl(g, 24, 6, 1.25, 18, C("#D8C8A0"), 0, C("#E83E8C"))
        g.M = Matrix.Translation((22, -7, 0.1)); g.box(4, 12, 0.3, {k: C("#F28C1A") for k in "fblrtu"}); g.cyl(0.75, 0.75, 0.3, 1.8, C("#D0201A")); g.M = None
    def snap_card(K, w, h):
        K.rect(0, 0, w, h, "#2A5AD8"); sparks(K, w * 0.3, h * 0.5, h * 0.4, WHITE, 12, 0.12)
        K.rect(0, h - 0.6, w, 0.6, NICO_Y)
        K.text("Snap &", 1, h * 0.5, h * 0.3, "#FFB000", outline="#C8102E"); K.text("Sparkle", 3, h * 0.12, h * 0.3, "#FFB000", outline="#C8102E")
        nico_logo(K, w - 6, 0.3, 5.4)
    rocket_bag("X01", "X01_Snap_and_Sparkle", 75.0, 20.0, 12.0, 6.0, 7.0, [(rb, 10.0), (GGR, 10.0), (rs, 10.0), (GGR, 10.0), (rb, 10.0)],
               lambda F, w, L: None, snap_card, snap_extra, spread=15.0, layers=1)

# =================================================================== Haengebeutel (Kopfkarte oben)
def hang_bag(pid, oname, w0, Lb, card, film_draw, card_draw, content, t0=2.5, bottom=None):
    F = Label(ST, pid + "_film", w0, Lb, None, weight=0.4, rot90=True)
    film_draw(F, w0, Lb)
    K = Label(ST, pid + "_card", w0, card, weight=0.8, rot90=True)
    card_draw(K, w0, card)
    K.circle(w0 / 2, card - 0.9, 0.35, "#F0F0F0", 12)
    g = Geo("FWP_" + oname, ST)
    W, Tz = bag(g, Lb, w0, w0, t0, t0, card, pid + "_film", pid + "_card", bottom=bottom, flat=card - 0.3, bulge_x=card + 1.5)
    content(g)
    reg(pid, g, Lb, w0 + 2.4, t0 + 0.2, kind="hang")

def build_hangbags():
    # J1 Zauberlichter (10.23): 10 Staebe, Kopfkarte mit Zauberer
    def zl_card(K, w, h):
        grad(K, 0, 0, w, h, "#E6007E", "#7A2A8A", 6); stars_bg(K, 0, 0, w, h, 12, WHITE, 3, 0.1)
        K.text("ZAUBER-\nLICHTER", 0.4, h * 0.42, h * 0.16, "#FFE000", outline="#C8102E", maxw=w * 0.62)
        K.circle(1.4, 1.2, 1.0, "#7A2A8A", 14); K.text("10", 1.4, 1.2, 0.7, WHITE, align="CENTER", valign="CENTER"); K.text("STÜCK", 2.6, 0.9, 0.35, WHITE)
        person(K, w * 0.78, 0.2, h * 0.75, "#F4C8A0", "#111111", "short", "#C8102E", "#2A2A6A", "#3A3A3A", "point")
        K.text("ca. 70 Sek. Brenndauer", w / 2, h - 2.0, 0.4, WHITE, align="CENTER", italic=False)
        weco_logo(K, w - 2.6, h - 1.4, 2.4, box=False, txt_col=WHITE); f1_badge(K, 1.2, h - 2.4, 0.8)
    def zl_content(g):
        cols = ("#F2D200", "#F2D200", "#2BB34A", "#2BB34A", "#E2232A", "#E2232A", "#7A3FC8", "#7A3FC8", "#4A3AB0", "#4A3AB0")
        for i, c in enumerate(cols):
            y = -3.15 + i * 0.7
            M = Matrix.Translation((6.5, y, 0.7)) @ Matrix.Rotation(math.radians(90), 4, "Y")
            g.M = M
            g.cyl(0.125, 0.125, 0, 36, C(c, 0.4, 0.6), segs=6)
            g.cyl(0.25, 0.25, 36, 37, C("#C8C8C8", 0.3, 1.0), segs=6)
            g.cyl(0.3, 0.3, 37, 56, C(c, 0.8), top=C(c, 0.8), segs=6)
            g.M = None
    hang_bag("J01", "J01_Zauberlichter", 9.0, 63.0, 5.0, lambda F, w, L: None, zl_card, zl_content, 1.6, bottom=C("#2A1240", 0.6))
    # F7 Beast Shots (10.34)
    def bs_card(K, w, h):
        K.rect(0, 0, w, h, "#1E4A2A"); flames(K, 0, w, 0, h * 0.5, ("#B3200E", "#F28C1A"), 8, 5)
        monster(K, w * 0.25, h * 0.55, 6, "#2BB34A", "#FF2020", "#E8E8E8")
        K.text("BEAST", w * 0.45, h * 0.58, h * 0.2, grad_letters("BEAST", "#FFD200", "#F28C1A"), outline=BLACK, rot=6)
        K.text("SHOTS", w * 0.5, h * 0.36, h * 0.2, grad_letters("SHOTS", "#FFD200", "#F28C1A"), outline=BLACK, rot=6)
        K.rect(0.4, h - 3.4, 6, 2.2, PINK); K.text("4 Premium-Effekt BOMBENROHRE", 0.6, h - 2.6, 0.5, WHITE, maxw=5.6)
        nico_dragon(K, w - 1.8, h - 2.4, 1.2); nico_band(K, w, "25 mm Singleshot-Bombetten", 1.8)
    tl = {}
    for i, (nm, c, cap) in enumerate((("HELL HOUND", "#1A6A5A", "#2BB34A"), ("FIRE SNAKE", "#4A2A8A", "#8A3FC8"), ("MAGMA GOLEM", "#2A4A8A", "#3A6FD8"), ("RED DRACO", "#8A1A1A", "#E85AB8"))):
        def d(L, w, h, nm=nm, c=c):
            flames(L, 0, w, 0, h * 0.6, (dark(c, 0.3), "#F28C1A"), 5, i)
            L.text(nm.split()[0], w * 0.35, 3, 1.0, "#FFE000", rot=90, outline=BLACK, maxw=16)
            L.text(nm.split()[1], w * 0.7, 3, 1.0, "#FFE000", rot=90, outline=BLACK, maxw=16)
            L.rect(0, 0, w, 2.5, "#FFE000"); L.text("NICO", w / 2, 0.6, 1.0, BLACK, align="CENTER", italic=False)
        tube_label("F07_r%d" % i, 2 * math.pi * 1.75, 23, c, d, 0.35)
        tl[i] = (S("F07_r%d" % i), C(cap, 0.4))
    def bs_content(g):
        for i in range(4):
            y = -7.5 + i * 5.0
            g.M = Matrix.Translation((14.5 + 31.6, y, 1.85)) @ Matrix.Rotation(math.radians(-90), 4, "Y")
            g.cyl(1.75, 1.75, 8, 31, tl[i][0], top=tl[i][1], segs=12)
            g.cyl(1.75, 1.75, 31, 31.6, tl[i][1], top=tl[i][1], segs=12)
            g.cyl(0.2, 1.1, 0, 8, C("#111111", 0.8), segs=8)
            g.M = None
    hang_bag("F07", "F07_Beast_Shots", 21.0, 53.0, 13.0, lambda F, w, L: None, bs_card, bs_content, 4.0)
    # X3 Leuchtspektakel (10.36): Beutel 30 x 32 + Kopfkarte 30 x 9, Inhalt lose
    def ls_card(K, w, h):
        K.rect(0, 0, w, h, BLACK); stars_bg(K, 0, 0, w, h, 20, "#FFD27A", 4, 0.12)
        K.circle(2.6, h * 0.55, 2.2, WHITE, 20); K.text("9", 2.6, h * 0.55, 1.6, BLACK, align="CENTER", valign="CENTER"); K.text("TEILIG", 2.6, h * 0.55 - 1.5, 0.45, BLACK, align="CENTER", italic=False)
        K.text("LEUCHT-", 6, h * 0.52, h * 0.22, grad_letters("LEUCHT-", PINK, "#F28C1A"), rot=4)
        K.text("SPEKTAKEL", 7, h * 0.24, h * 0.22, "#C8F0C0", outline="#2BB34A", rot=4)
        siegel(K, w - 2.4, h * 0.62, 1.8); weco_logo(K, w - 7.4, h * 0.55, 3.6)
        K.rect(0, 0, w, 1.2, "#2BB34A"); K.text("Leuchtfeuerwerk-Sortiment", w / 2, 0.25, 0.65, WHITE, align="CENTER")
    items = (("CHICO-CHICO", "#5A7A5A", 20, 6, 4), ("Feuer-Batterie", "#D0401A", 8, 6, 9), ("QUATTRO", "#2A5AD8", 7, 7, 12),
             ("CHRYSANTHEMEN FONTÄNE", "#2A6AB0", 16, 6, 4), ("Zauber-Hütte", "#E2541E", 8, 8, 7))
    lab = {t: small_pack_label("X03_" + t.split()[0].replace("-", "_").lower(), B, H, c, t, WHITE, weight=0.35) for t, c, B, T, H in items}
    def ls_content(g):
        pos = ((18, -5, 0), (22, 8, 10), (28, 0, -8), (33, -7, 5), (35, 7, -4))
        for (t, c, B, T, H), (x, y, r) in zip(items, pos):
            cm_ = C(c)
            lying_box(g, x, y, B, min(T, 3.5), H, dict(f=lab[t], b=cm_, l=cm_, r=cm_, t=cm_, u=cm_), r + (90 if B > 12 else 0))
        g.M = Matrix.Translation((25, -10, 3.6)) @ Matrix.Rotation(math.radians(90), 4, "Y"); g.cyl(3.5, 0.6, 0, 12, C("#E2541E"), bottom=C("#E2541E")); g.M = None
        lying_cyl(g, 38, 0, 1.25, 28, C(PINK, 0.4), 90, C("#111111"))
        lying_cyl(g, 14, 9, 1.5, 14, C("#1A1A1A", 0.4), 0, C("#D0201A"))
    hang_bag("X03", "X03_Leuchtspektakel", 30.0, 41.0, 9.0, lambda F, w, L: None, ls_card, ls_content, 7.0)

# =================================================================== Aufbau
FW_PRODUCT_TRIS = 0

def build_templates(label_dir, atlas_path):
    global ST
    ST = Studio(label_dir)
    w_back(ST); w_right(ST); cbp_side(ST); cbp_back(ST); n_back(ST); e_back(ST)
    build_weco(); build_nico_albert(); build_ground(); build_assort(); build_rocketsets(); build_hangbags()
    ST.render_all()
    atlas = ST.build_atlas(atlas_path)
    rects = [ST.rects[i] for i in range(len(ST.labels))]
    for pid in ORDER:
        P_[pid]["geo"].finish(atlas, rects)
    return atlas

# --------------------------------------------------------------- Aufstellung
SEC8_S = {  # Seite S (WECO), Boden -> Modul -> 3 Koerbe
    1.12: {1: ("W02", "W03", "W17"), 2: ("W20", "W24", "W04"), 3: ("F02", "F03", ("F04A", "F04B")), 4: ("W11", "W05", "W22")},
    0.62: {1: ("W07", "W08", "W09"), 2: ("W10", "W21", "W18"), 3: ("W06", "W16", "W01"), 4: ("W01", "W23", "W19")},
    0.12: {1: ("W12", "W13", "W14"), 2: ("W15", "W19", "W23"), 3: ("F05", "F01", "F09"), 4: ("X04+", None, "X05")},
}
SEC8_N = {  # Seite N (NICO, ALBERT, Bodenfeuerwerk, Sortimente)
    1.12: {1: ("N03", "N04", "E03"), 2: ("N08", "F09", "F08"), 3: ("F05", ("F06A", "F06B"), ("F06C", "F06D")), 4: ("F10", "X03", "F01")},
    0.62: {1: ("N01", "N02", "N05"), 2: ("E01", "E04", "E05"), 3: ("F10", "X02", "X03"), 4: ("X01", "N02", "N01")},
    0.12: {1: ("N06", "N07+", None), 2: ("E02+", None, "N04"), 3: ("R64", "R67", "X01"), 4: ("X02", "X04+", None)},
}

def _jit(rnd, a=4.0):
    return math.radians(rnd.uniform(-a, a))

def place_obj(coll, pid, Mw, name):
    o = bpy.data.objects.new(name, P_[pid]["geo"].mesh)
    o.matrix_world = Mw
    coll.objects.link(o)
    return o

COUNT = {}
def nm(pid):
    COUNT[pid] = COUNT.get(pid, 0) + 1
    return "%s.%03d" % (P_[pid]["name"].replace("FWP_", "FW_"), COUNT[pid])

def fill_basket(coll, Wb, pids, rnd, width=0.64, depth=0.78, maxh=0.22, x_off=0.0):
    """Ware bis 2 cm hinter die Korbkante (Korb-Front = lokal +Y), nach hinten mit derselben Sorte auffuellen."""
    if isinstance(pids, str):
        pids = (pids,)
    n = len(pids)
    for k, pid in enumerate(pids):
        p = P_[pid]
        sub_w = width / n
        cx = x_off - width / 2 + sub_w * (k + 0.5)
        if p["kind"] in ("bag", "hang"):
            # Tuete liegend, Kopfkarte nach vorn, Laenge in die Tiefe
            L, Wd, Hh = p["B"] * CM, p["T"] * CM, p["H"] * CM
            cols = max(1, int((sub_w + 0.01) // (Wd * 0.85)))
            for layer in range(2):
                for c in range(cols):
                    x = cx - (cols - 1) * Wd * 0.85 / 2 + c * Wd * 0.85
                    M = Wb @ Matrix.Translation((x, 0.40 + max(0.0, L - depth) * 0.5, 0.006 + layer * Hh * 0.8)) @ Matrix.Rotation(-math.pi / 2 + _jit(rnd, 3), 4, "Z")
                    place_obj(coll, pid, M, nm(pid))
            continue
        B, T, H = p["B"] * CM, p["T"] * CM, p["H"] * CM
        rot = 0.0
        if B > sub_w + 0.005 and T <= sub_w and B <= depth:
            B, T, rot = T, B, math.pi / 2
        cols = max(1, int((sub_w + 0.01) // (B + 0.01)))
        rows = max(1, min(4, int((depth + 0.01) // (T + 0.01))))
        stack = 2 if max(p["B"], p["T"], p["H"]) <= 14 and n == 1 else 1
        x0 = cx - (cols * (B + 0.01) - 0.01) / 2 + B / 2
        for r in range(rows):
            for c in range(cols):
                for s in range(stack):
                    y = 0.40 - 0.02 - T / 2 - r * (T + 0.01)
                    M = Wb @ Matrix.Translation((x0 + c * (B + 0.01), y, 0.006 + s * (H + 0.002))) @ Matrix.Rotation(math.pi + rot + _jit(rnd), 4, "Z")
                    place_obj(coll, pid, M, nm(pid))

def fill_shelves(coll, baskets, rnd):
    """baskets: Liste (side 'S'/'N', z_boden, Weltmatrix des Korbs). K1 links vom Gang aus gesehen."""
    groups = {}
    for side, bz, Wb in baskets:
        x = Wb.translation.x
        mod = int((x - 4.3) // 2.0) + 1
        groups.setdefault((side, round(bz, 2), mod), []).append(Wb)
    for (side, bz, mod), lst in groups.items():
        lst.sort(key=lambda M: M.translation.x, reverse=(side == "N"))
        plan = (SEC8_S if side == "S" else SEC8_N)[bz][mod]
        for k, item in enumerate(plan):
            if item is None:
                continue
            if isinstance(item, str) and item.endswith("+"):
                # lange Ware quer ueber 2 Koerbe (Trennstab dort weglassen)
                pid = item[:-1]
                Wa, Wn = lst[k], lst[k + 1]
                mid = Matrix.Translation((Wa.translation + Wn.translation) / 2) @ Wa.to_3x3().to_4x4()
                fill_basket(coll, mid, pid, rnd, width=1.28)
                continue
            fill_basket(coll, lst[k], item, rnd)

def fill_display(coll, Wd, slots, rnd, hook=None, hook_items=None):
    """Aufsteller: Front lokal -Y, Faecher-Boeden auf z 0.05 / 0.45 / 0.85 / 1.25, innen 0.56 x 0.36."""
    for fi, pids in slots.items():
        z = (0.05, 0.45, 0.85, 1.25)[fi - 1]
        if isinstance(pids, str):
            pids = (pids,)
        n = len(pids)
        for k, pid in enumerate(pids):
            p = P_[pid]
            sw = 0.54 / n
            cx = -0.27 + sw * (k + 0.5)
            if p["kind"] in ("bag", "hang"):
                M = Wd @ Matrix.Translation((cx, 0.17, z + 0.005)) @ Matrix.Rotation(-math.pi / 2 + _jit(rnd, 6), 4, "Z")
                place_obj(coll, pid, M, nm(pid))
                continue
            B, T, H = p["B"] * CM, p["T"] * CM, p["H"] * CM
            cols = max(1, int((sw + 0.005) // (B + 0.005)))
            rows = max(1, int(0.34 // (T + 0.005)))
            stack = 2 if H < 0.16 else 1
            x0 = cx - (cols * (B + 0.005)) / 2 + B / 2
            for r in range(rows):
                for c in range(cols):
                    for s in range(stack):
                        M = Wd @ Matrix.Translation((x0 + c * (B + 0.005), -0.17 + T / 2 + r * (T + 0.005), z + 0.002 + s * (H + 0.002))) @ Matrix.Rotation(_jit(rnd, 3), 4, "Z")
                        place_obj(coll, pid, M, nm(pid))
    if hook and hook_items:
        for k, hm in enumerate(hook):
            pid = hook_items[k % len(hook_items)]
            for s in range(2):      # 2 Beutel hintereinander je Haken
                M = (hm @ Matrix.Translation((0, -s * P_[pid]["H"] * CM * 1.1, -s * 0.01)) @ Matrix.Rotation(math.radians(-90), 4, "Z")
                     @ Matrix.Rotation(math.radians(90), 4, "Y"))
                place_obj(coll, pid, M, nm(pid))

def fill_rocket_display(coll, Wd, rnd):
    """FW_Display_02: Raketensortimente hochkant (Abweichung: ohne Zwischenboeden, Tueten bis 98 cm)."""
    rows = (("R66", 2), ("R63", 2), ("R61", 2), ("R62", 1))
    for r, (pid, n) in enumerate(rows):
        p = P_[pid]
        for k in range(n):
            x = 0.0 if n == 1 else (-0.13 + 0.26 * k)
            y = -0.15 + r * 0.095
            M = (Wd @ Matrix.Translation((x, y, 0.05 + p["B"] * CM + r * 0.08)) @ Matrix.Rotation(_jit(rnd, 3), 4, "Z")
                 @ Matrix.Rotation(math.radians(-90), 4, "Z") @ Matrix.Rotation(math.radians(90), 4, "Y"))
            place_obj(coll, pid, M, nm(pid))

def fill_chests(coll, chests, rnd):
    """Truhen: Ursprung Mitte Boden, Mulde innen 2.1 x 0.8, Muldenboden z 0.70."""
    T1, T2, T3 = chests
    def put(Wc, pid, x, y, z, rz=0.0, tilt=0.0):
        M = (Wc @ Matrix.Translation((x, y, 0.70 + z)) @ Matrix.Rotation(rz + _jit(rnd, 3), 4, "Z")
             @ Matrix.Rotation(math.radians(rnd.uniform(-tilt, tilt)), 4, "X") @ Matrix.Rotation(math.radians(rnd.uniform(-tilt, tilt)), 4, "Y"))
        place_obj(coll, pid, M, nm(pid))
    # T01: Raketensortimente liegend in 2-3 Lagen, leicht verrutscht
    seq = ["R61"] * 6 + ["R62"] * 4 + ["R63"] * 3 + ["R65"] * 3 + ["R66"] * 3
    rnd.shuffle(seq)
    slots = [(-1.02, -0.22), (0.05, -0.22), (-1.02, 0.12), (0.05, 0.12), (-0.98, 0.0), (0.08, 0.0)]
    for i, pid in enumerate(seq):
        x, y = slots[i % 6]
        put(T1, pid, x, y, 0.004 + (i // 6) * 0.075, 0.0, 8)
    # T02: Verbund-Batterien, lange Seite in x
    seq = ["W13", "W13", "W14", "W14", "W15", "W15", "W12", "N06", "N07", "E02"]
    pos = [(-0.68, -0.28), (0.0, -0.28), (0.68, -0.28), (-0.68, -0.07), (0.0, -0.07), (0.68, -0.07), (-0.72, 0.22), (0.0, 0.17), (0.7, 0.25), (0.0, 0.17)]
    for i, (pid, (x, y)) in enumerate(zip(seq, pos)):
        z = 0.004 + (0.2 if i == 9 else 0.0)
        put(T2, pid, x, y, z, 0.0, 2)
    # T03: grosse Sortimente, obenauf 4 x Deamon Drums
    for i in range(4):
        put(T3, "R64", -1.05 + (i % 2) * 0.0, -0.25 + i * 0.16, 0.004 + (i // 2) * 0.02, 0.0, 4)
    for i in range(3):
        put(T3, "R67", 0.0, -0.25 + i * 0.22, 0.004, 0.0, 4)
    put(T3, "X05", 0.75, -0.15, 0.004)
    put(T3, "X04", 0.75, 0.2, 0.004 + 0.07, math.pi / 2)
    M = None
    for i in range(4):
        put(T3, "W01", -0.55 + i * 0.36, 0.05 + (i % 2) * 0.1, 0.13, 0.0, 2)

def build_fireworks_products(ctx):
    """ctx: dict(coll, baskets, displays, chests, hooks, label_dir, atlas_path)."""
    atlas = build_templates(ctx["label_dir"], ctx["atlas_path"])
    tcoll = ctx["template_coll"]
    for pid in ORDER:
        o = bpy.data.objects.new(P_[pid]["name"], P_[pid]["geo"].mesh)
        tcoll.objects.link(o)
    coll = ctx["coll"]
    rnd = random.Random(2912)
    fill_shelves(coll, ctx["baskets"], rnd)
    D = ctx["displays"]
    H = ctx["hooks"]
    fill_display(coll, D[0], {1: "J03", 2: "J02", 3: ("J04A", "J04B", "J04C", "J04D", "J04E"), 4: "J05"}, rnd, H[0], ["J01"])
    fill_rocket_display(coll, D[1], rnd)
    fill_display(coll, D[2], {1: "F05", 2: "X02", 3: ("F06A", "F06B", "F06C", "F06D"), 4: ("F04A", "F04B")}, rnd)
    fill_display(coll, D[3], {1: "F05", 2: ("X03", "F10"), 3: ("F06A", "F06B", "F06C", "F06D"), 4: ("F04A", "F04B")}, rnd, H[3], ["F07"])
    fill_chests(coll, ctx["chests"], rnd)
    tris = 0
    for o in coll.objects:
        o.data.calc_loop_triangles(); tris += len(o.data.loop_triangles)
    print("FEUERWERK: %d Vorlagen, %d Waren (Linked Duplicates), %d Dreiecke (Budget 250.000)" % (len(ORDER), len(coll.objects), tris))
    return tris

# --------------------------------------------------------------- Studio-Bild
def build_studio(out_path, render=True):
    sc = bpy.data.scenes.get("FW_STUDIO") or bpy.data.scenes.new("FW_STUDIO")
    for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
        try:
            sc.render.engine = eng; break
        except TypeError:
            pass
    sc.eevee.taa_render_samples = 32
    try:
        sc.view_settings.view_transform = "AgX"
    except Exception:
        pass
    sc.render.resolution_x, sc.render.resolution_y = 3200, 2400
    w = bpy.data.worlds.new("FW_Studio_World"); sc.world = w
    w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.5, 0.5, 0.52, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.35
    col = sc.collection
    items = [pid for pid in ORDER]
    items.sort(key=lambda pid: (P_[pid]["kind"] != "box", P_[pid]["H"] > 30, P_[pid]["B"] * P_[pid]["T"]))
    ncol = 8
    pos = {}
    rows = [items[i:i + ncol] for i in range(0, len(items), ncol)]
    y = 0.0; xs = []
    for row in rows:
        x = 0.0
        # Raster 8 Spalten; Tueten liegen mit der Kopfkarte nach hinten (+Y), damit die Karte lesbar ist
        foot = [((P_[p]["B"], P_[p]["T"]) if P_[p]["kind"] == "box" else (P_[p]["T"], P_[p]["B"])) for p in row]
        rowd = max(f[1] for f in foot) * CM
        for pid, (fx, fy) in zip(row, foot):
            wx = max(fx * CM, 0.1)
            if P_[pid]["kind"] == "box":
                pos[pid] = (x + wx / 2, y - rowd + fy * CM / 2, 0.0)
            else:
                pos[pid] = (x + wx / 2, y - rowd + fy * CM, -math.pi / 2)
            x += wx + 0.06
        xs.append(x)
        y -= rowd + 0.10
    xmax, ymin = max(xs), y
    cx, cy = xmax / 2, ymin / 2
    for pid, (px, py, rz) in pos.items():
        o = bpy.data.objects.new("ST_" + P_[pid]["name"], P_[pid]["geo"].mesh)
        o.location = (px - cx, py - cy, 0.0); o.rotation_euler.z = rz
        col.objects.link(o)
    me = bpy.data.meshes.new("ST_Floor")
    me.from_pydata([(-20, -20, 0), (20, -20, 0), (20, 20, 0), (-20, 20, 0)], [], [(0, 1, 2, 3)])
    fl = bpy.data.objects.new("ST_Floor", me); fl.data.materials.append(col_mat("#8A8A8A", 0.6)); col.objects.link(fl)
    span = max(xmax, -ymin)
    cd = bpy.data.cameras.new("ST_Cam"); cd.lens = 50; cd.clip_end = 100
    cd.sensor_fit = "HORIZONTAL"
    cam = bpy.data.objects.new("ST_Cam", cd); col.objects.link(cam)
    # schraeg von vorn oben (ca. 50 Grad), Abstand so, dass die ganze Flaeche ins Bild passt
    d = max(xmax * 1.05, -ymin * 1.25) * 50 / 36
    a = math.radians(52)
    cam.location = (0, -d * math.cos(a), d * math.sin(a))
    cam.rotation_euler = (Vector((0, 0.0, 0.0)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    sc.camera = cam
    for nm_, loc, en, sz in (("ST_Key", (-span * 0.4, -span * 0.6, span * 0.9), 55 * span * span, span), ("ST_Fill", (span * 0.6, -span * 0.3, span * 0.7), 20 * span * span, span),
                             ("ST_Top", (0, span * 0.2, span), 30 * span * span, span * 1.5)):
        ld = bpy.data.lights.new(nm_, "AREA"); ld.energy = en; ld.size = sz
        lo = bpy.data.objects.new(nm_, ld); lo.location = loc
        lo.rotation_euler = (Vector((0, 0, 0)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        col.objects.link(lo)
    if render:
        sc.render.filepath = out_path
        bpy.ops.render.render(write_still=True, scene=sc.name)
        print("Gerendert:", out_path)
    return sc
