# fw_draw.py - Etikett-Bausteine: Markenelemente, Packungs-Layouts (W, W-CBP, N, E) und vereinfachte Motive.
# Alle Motive nur aus Grundformen (Polygone, Kreise, Linien, Sterne) - kein Foto, kein KI-Bild.
import math, random
from fw_core import Label, text_w, mix, dark, light

PINK = "#E6007E"; WHITE = "#FFFFFF"; BLACK = "#0E0E0E"; GREY = "#5C5C5C"
NICO_Y = "#FFE600"; AL_BLUE = "#1E2A5A"; AL_PINK = "#FF2E9A"; AL_YEL = "#FFF200"; AL_CYAN = "#2DE2E6"
FIRE = ("#B3200E", "#F25C05", "#FFB000", "#FFE45C")

def wrap(s, size, maxw):
    words, lines, cur = s.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if text_w(t, size) > maxw and cur:
            lines.append(cur); cur = wd
        else:
            cur = t
    if cur:
        lines.append(cur)
    return "\n".join(lines), len(lines)

def para(L, s, x, y_top, w, h, col, size=None, italic=False):
    """Fliesstext in einen Kasten (oben links), Groesse passend."""
    size = size or h / 3
    for _ in range(12):
        t, n = wrap(s, size, w)
        if n * size * 1.15 <= h:
            break
        size *= 0.88
    L.text(t, x, y_top, size, col, italic=italic, valign="TOP")

# ============================================================ Grundformen
def grad(L, x, y, w, h, c0, c1, n=12, vertical=True):
    for i in range(n):
        c = mix(c0, c1, i / max(1, n - 1))
        if vertical:
            L.rect(x, y + h * i / n, w, h / n + 0.02, c)
        else:
            L.rect(x + w * i / n, y, w / n + 0.02, h, c)

def flames(L, x0, x1, y0, h, cols=FIRE, n=9, seed=1, down=False):
    rnd = random.Random(seed)
    for li, c in enumerate(cols):
        hh = h * (1 - li * 0.2)
        pts = [(x0, y0)]
        step = (x1 - x0) / n
        for i in range(n):
            xa = x0 + i * step
            pts.append((xa + step * 0.5, y0 + (-1 if down else 1) * hh * (0.55 + 0.45 * rnd.random())))
            pts.append((xa + step, y0 + (-1 if down else 1) * hh * 0.25 * rnd.random()))
        pts.append((x1, y0))
        # als Streifen von Dreiecken (nicht konvex)
        for i in range(1, len(pts) - 1, 2):
            a, b, c2 = pts[i - 1], pts[i], pts[i + 1]
            L.poly([(a[0], y0), a, b, c2, (c2[0], y0)], c)

def sparks(L, cx, cy, r, col, n=18, dot=0.15, seed=0):
    rnd = random.Random(seed)
    for i in range(n):
        a = 2 * math.pi * i / n + rnd.uniform(-0.1, 0.1)
        for f in (0.4, 0.7, 1.0):
            L.circle(cx + r * f * math.cos(a), cy + r * f * math.sin(a), dot * (1.25 - f * 0.5), col, 6)

def burst(L, cx, cy, r, cols, seed=0, n=16):
    rnd = random.Random(seed)
    for k, col in enumerate(cols):
        rr = r * (1 - 0.3 * k)
        for i in range(n):
            a = 2 * math.pi * (i + 0.5 * k) / n + rnd.uniform(-0.08, 0.08)
            L.line(cx + rr * 0.25 * math.cos(a), cy + rr * 0.25 * math.sin(a),
                   cx + rr * math.cos(a), cy + rr * math.sin(a), rr * 0.04, col)
            L.circle(cx + rr * math.cos(a), cy + rr * math.sin(a), rr * 0.06, col, 6)

def fan(L, cx, cy, r, col, n=9, spread=110, w=0.15):
    for i in range(n):
        a = math.radians(90 - spread / 2 + spread * i / max(1, n - 1))
        L.line(cx, cy, cx + r * math.cos(a), cy + r * math.sin(a), w, col)

def palm_fx(L, cx, cy, r, col):
    L.line(cx, cy - r * 1.2, cx, cy, r * 0.05, col)
    for i in range(9):
        a = math.radians(200 + 140 * i / 8 - 180)
        pts = [(cx + r * t * math.cos(a), cy + r * t * math.sin(a) - r * 0.5 * t * t) for t in (0, 0.35, 0.7, 1.0)]
        L.path(pts, r * 0.05, col)

def photo(L, x, y, w, h, cols, seed=0, kind=None, frame="#050505", border=None):
    """Effektfoto: schwarzes Fenster mit Funken."""
    if border:
        L.rect(x - 0.2, y - 0.2, w + 0.4, h + 0.4, border)
    L.rect(x, y, w, h, frame)
    kinds = ("burst", "fan", "fountain", "palm", "crackle")
    kind = kind or kinds[seed % len(kinds)]
    cx, cy, r = x + w / 2, y + h * 0.6, min(w, h) * 0.38
    c0 = cols[0]; c1 = cols[1 % len(cols)]
    if kind == "burst":
        burst(L, cx, cy, r, (c0, c1), seed)
    elif kind == "fan":
        fan(L, cx, y + h * 0.08, h * 0.85, c0, 7, 80, min(w, h) * 0.03)
        sparks(L, cx, y + h * 0.8, r * 0.5, c1, 10, r * 0.05, seed)
    elif kind == "fountain":
        fan(L, cx, y + h * 0.05, h * 0.75, c0, 9, 40, min(w, h) * 0.025)
        sparks(L, cx, y + h * 0.55, r * 0.7, c1, 12, r * 0.04, seed)
    elif kind == "palm":
        palm_fx(L, cx, cy, r, c0)
        sparks(L, cx, cy, r * 0.4, c1, 8, r * 0.05, seed)
    else:
        rnd = random.Random(seed)
        for i in range(30):
            L.circle(x + w * rnd.uniform(0.1, 0.9), y + h * rnd.uniform(0.2, 0.95), min(w, h) * 0.03, rnd.choice(cols), 6)

def round_photo(L, cx, cy, r, cols, seed=0, ring="#C8CCD0"):
    L.circle(cx, cy, r * 1.1, ring, 24)
    L.circle(cx, cy, r, "#050505", 24)
    burst(L, cx, cy, r * 0.85, cols[:2], seed, 12)

def qr(L, x, y, s, seed=3):
    rnd = random.Random(seed)
    L.rect(x, y, s, s, WHITE)
    n = 9; c = s / (n + 2)
    for i in range(n):
        for j in range(n):
            corner = (i < 3 and j < 3) or (i > 5 and j < 3) or (i < 3 and j > 5)
            if corner:
                if i in (0, 2, 6, 8) or j in (0, 2, 6, 8) or (i % 6 == 1 and j % 6 == 1):
                    L.rect(x + c + i * c, y + c + j * c, c, c, BLACK)
            elif rnd.random() < 0.5:
                L.rect(x + c + i * c, y + c + j * c, c, c, BLACK)

def scanwatch(L, x, y, s, col=PINK, seed=4):
    L.rect(x - s * 0.12, y - s * 0.12, s * 1.24, s * 1.5, "#4A4A4A")
    qr(L, x, y, s, seed)
    L.text("scan&watch", x + s / 2, y + s * 1.04, s * 0.2, col, align="CENTER", maxw=s * 1.15)

def barcode(L, x, y, w, h, seed=7):
    rnd = random.Random(seed)
    L.rect(x, y, w, h, WHITE)
    xx = x + w * 0.06
    while xx < x + w * 0.92:
        bw = w * rnd.choice((0.012, 0.02, 0.03))
        L.rect(xx, y + h * 0.18, bw, h * 0.74, BLACK)
        xx += bw + w * rnd.choice((0.012, 0.02))

def warn_lines(L, x, y, w, h, col="#9A9A9A", n=None, seed=2):
    rnd = random.Random(seed)
    n = n or max(3, int(h / 0.55))
    for i in range(n):
        L.rect(x, y + h - (i + 1) * h / n, w * rnd.uniform(0.55, 1.0), h / n * 0.45, col)

def pruef(L, x, y):
    L.rect(x, y, 3.0, 2.0, "#DADADA")

def f1_badge(L, cx, cy, r=1.5):
    L.circle(cx, cy, r, "#2E9E3E", 24)
    L.text("F1", cx, cy, r * 0.9, WHITE, align="CENTER", valign="CENTER", italic=False)

def ghs(L, cx, cy, s):
    L.poly([(cx, cy - s), (cx + s, cy), (cx, cy + s), (cx - s, cy)], "#D0201A")
    L.poly([(cx, cy - s * 0.8), (cx + s * 0.8, cy), (cx, cy + s * 0.8), (cx - s * 0.8, cy)], WHITE)
    burst(L, cx, cy, s * 0.45, (BLACK,), 1, 8)

def flag_de(L, x, y, w, h):
    for i, c in enumerate(("#FFCE00", "#DD0000", "#000000")):
        L.rect(x, y + h * i / 3, w, h / 3 + 0.01, c)

# ============================================================ WECO
def weco_logo(L, x, y, w, box=True, txt_col="#9A9A9A"):
    h = w * 0.46
    if box:
        L.rect(x, y, w, h, "#0A0A0A")
    L.text("weco", x + w / 2, y + h * 0.33, h * 0.56, PINK, align="CENTER", italic=False, maxw=w * 0.9)
    L.text("f e u e r w e r k", x + w / 2, y + h * 0.1, h * 0.16, txt_col, align="CENTER", italic=False, maxw=w * 0.85)

def siegel(L, cx, cy, r):
    L.circle(cx, cy, r, "#D4D8DC", 28)
    L.circle(cx, cy, r * 0.93, "#8E949B", 28)
    L.circle(cx, cy, r * 0.70, PINK, 28)
    L.text("QUALITÄT", cx, cy + r * 0.74, r * 0.18, "#1A1A1A", align="CENTER", italic=False, maxw=r * 1.3)
    L.text("DEUTSCHLAND", cx, cy - r * 0.9, r * 0.14, "#1A1A1A", align="CENTER", italic=False, maxw=r * 1.3)
    L.rect(cx - r * 0.34, cy - r * 0.08, r * 0.17, r * 0.34, WHITE)
    L.poly([(cx - r * 0.12, cy - r * 0.08), (cx + r * 0.3, cy - r * 0.08), (cx + r * 0.32, cy + r * 0.22),
            (cx + r * 0.04, cy + r * 0.27), (cx + r * 0.0, cy + r * 0.52), (cx - r * 0.12, cy + r * 0.28)], WHITE)
    L.text("von weco", cx, cy - r * 0.48, r * 0.17, WHITE, align="CENTER", italic=False, maxw=r * 1.1)

def fan_symbol(L, cx, cy, r, ring=PINK):
    L.circle(cx, cy, r, WHITE, 24)
    L.ring(cx, cy, r * 0.92, r * 0.1, ring, 0, 360)
    L.poly([(cx - r * 0.25, cy - r * 0.45), (cx + r * 0.25, cy - r * 0.45), (cx + r * 0.35, cy - r * 0.1), (cx - r * 0.35, cy - r * 0.1)], "#9A9A9A")
    fan(L, cx, cy - r * 0.1, r * 0.6, PINK, 5, 90, r * 0.08)
    L.text("FÄCHER-BATTERIE", cx, cy - r * 0.75, r * 0.16, "#1A1A1A", align="CENTER", italic=False, maxw=r * 1.5)

def cal_dot(L, cx, cy, r, txt, col=PINK, tc=WHITE):
    L.circle(cx, cy, r, col, 20)
    L.text(txt, cx, cy, r * 0.55, tc, align="CENTER", valign="CENTER", italic=False, maxw=r * 1.7)

def rings(L, x0, y0, nx, ny, pitch, d, ring="#C8C8C8", inner="#3A3A3A", clip=None, small=None):
    k = 0
    for i in range(nx):
        for j in range(ny):
            cx, cy = x0 + pitch / 2 + i * pitch, y0 + pitch / 2 + j * pitch
            if clip and not clip(cx, cy):
                continue
            dd = d if not small or (i + j) % 2 == 0 else small
            L.circle(cx, cy, dd / 2, ring, 16)
            L.circle(cx, cy, dd / 2 - min(0.3, dd * 0.12), inner, 16)
            k += 1
    return k

# ============================================================ NICO
def nico_logo(L, x, y, w):
    h = w * 0.45
    flames(L, x, x + w, y, h * 1.25, ("#F25C05", NICO_Y), 5, 7)
    L.rect(x + w * 0.1, y + h * 0.05, w * 0.8, h * 0.6, NICO_Y)
    L.text("NICO", x + w / 2, y + h * 0.12, h * 0.48, "#111111", align="CENTER", italic=False, maxw=w * 0.75)
    L.text("Feuerwerk", x + w / 2, y + h * 0.0, h * 0.12, "#111111", align="CENTER", italic=False, maxw=w * 0.6)

def nico_dragon(L, cx, cy, r):
    L.circle(cx, cy, r, "#111111", 20)
    L.circle(cx, cy, r * 0.9, NICO_Y, 20)
    L.poly([(cx - r * 0.5, cy - r * 0.3), (cx + r * 0.5, cy - r * 0.4), (cx + r * 0.6, cy + r * 0.1), (cx + r * 0.1, cy + r * 0.45), (cx - r * 0.45, cy + r * 0.25)], "#F2B200")
    L.poly([(cx - r * 0.3, cy + r * 0.3), (cx - r * 0.55, cy + r * 0.75), (cx - r * 0.1, cy + r * 0.4)], "#111111")
    L.poly([(cx + r * 0.15, cy + r * 0.4), (cx + r * 0.3, cy + r * 0.8), (cx + r * 0.35, cy + r * 0.35)], "#111111")
    L.circle(cx + r * 0.15, cy + r * 0.05, r * 0.1, "#111111", 8)

def nico_stamp(L, cx, cy, r):
    L.circle(cx, cy, r, "#C8CCD0", 24)
    L.circle(cx, cy, r * 0.82, "#B0101A", 24)
    L.text("NICO", cx, cy + r * 0.05, r * 0.45, WHITE, align="CENTER", italic=False)
    L.text("Created in GERMANY", cx, cy - r * 0.45, r * 0.16, WHITE, align="CENTER", italic=False, maxw=r * 1.5)

def nico_band(L, w, txt, h=2.0, y=0.0):
    L.rect(0, y, w, h, NICO_Y)
    L.text(txt, w * 0.03, y + h * 0.28, h * 0.48, "#111111", maxw=w * 0.94)

def warn_tri(L, x, y, s, txt):
    L.poly([(x, y), (x + s, y), (x + s / 2, y + s * 0.87)], NICO_Y)
    L.poly([(x + s * 0.12, y + s * 0.07), (x + s * 0.88, y + s * 0.07), (x + s / 2, y + s * 0.75)], "#111111")
    L.text(txt, x + s / 2, y + s * 0.12, s * 0.12, NICO_Y, align="CENTER", italic=False, maxw=s * 0.55)

# ============================================================ ALBERT
def albert_head(L, cx, cy, s, col=AL_PINK, bg=None):
    """Kopf im Umriss: lange Haare, Schnurrbart, eckige Lamellen-Sonnenbrille."""
    L.poly([(cx - s * 0.5, cy - s * 0.6), (cx - s * 0.55, cy + s * 0.2), (cx - s * 0.3, cy + s * 0.55), (cx + s * 0.3, cy + s * 0.55), (cx + s * 0.55, cy + s * 0.2), (cx + s * 0.5, cy - s * 0.6)], col)
    face = bg or AL_BLUE
    L.poly([(cx - s * 0.3, cy - s * 0.45), (cx - s * 0.33, cy + s * 0.25), (cx + s * 0.33, cy + s * 0.25), (cx + s * 0.3, cy - s * 0.45), (cx, cy - s * 0.6)], face)
    L.rect(cx - s * 0.36, cy + s * 0.0, s * 0.72, s * 0.18, col)
    for i in range(4):
        L.rect(cx - s * 0.34, cy + s * 0.02 + i * s * 0.04, s * 0.68, s * 0.015, face)
    L.poly([(cx - s * 0.2, cy - s * 0.18), (cx + s * 0.2, cy - s * 0.18), (cx + s * 0.25, cy - s * 0.32), (cx - s * 0.25, cy - s * 0.32)], col)

def albert_logo(L, x, y, w, h):
    L.rect(x, y, w, h, "#FFE600")
    L.poly([(x + w * 0.1, y + h * 0.35), (x + w * 0.5, y + h * 0.95), (x + w * 0.9, y + h * 0.35)], AL_CYAN)
    L.poly([(x + w * 0.1, y + h * 0.85), (x + w * 0.5, y + h * 0.3), (x + w * 0.9, y + h * 0.85)], "#FFF59A")
    albert_head(L, x + w / 2, y + h * 0.62, w * 0.42, AL_PINK, "#FFE600")
    L.text("ALBERT", x + w / 2, y + h * 0.13, w * 0.2, "#FFE600", align="CENTER", italic=False, outline=AL_PINK, ow=0.12, maxw=w * 0.9)
    L.text("Feuerwerk", x + w / 2, y + h * 0.02, w * 0.12, AL_PINK, align="CENTER", maxw=w * 0.8)

def mehr_neon(L, cx, cy, r, col=AL_YEL, tc="#2DB6E6"):
    L.circle(cx, cy, r, col, 24)
    L.text("MEHR", cx, cy + r * 0.05, r * 0.42, tc, align="CENTER", italic=False, maxw=r * 1.6)
    L.text("NEON", cx, cy - r * 0.45, r * 0.42, tc, align="CENTER", italic=False, maxw=r * 1.6)

# ============================================================ Motiv-Bausteine
def stars_bg(L, x, y, w, h, n=30, col=WHITE, seed=1, r=0.08):
    rnd = random.Random(seed)
    for _ in range(n):
        L.circle(x + rnd.random() * w, y + rnd.random() * h, r * rnd.uniform(0.5, 1.5), col, 6)

def nebula(L, x, y, w, h, cols, seed=1, n=10):
    rnd = random.Random(seed)
    for i in range(n):
        L.ellipse(x + rnd.random() * w, y + rnd.random() * h, w * rnd.uniform(0.12, 0.3), h * rnd.uniform(0.1, 0.25),
                  rnd.choice(cols), 20, rnd.uniform(0, 180))

def mountains(L, x0, x1, y0, hmax, col, n=5, seed=1):
    rnd = random.Random(seed)
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    for a, b in zip(xs, xs[1:]):
        L.poly([(a - (b - a) * 0.3, y0), (b + (b - a) * 0.3, y0), ((a + b) / 2 + rnd.uniform(-0.2, 0.2) * (b - a), y0 + hmax * rnd.uniform(0.5, 1.0))], col)

def skyline(L, x0, x1, y0, hmax, col, win=None, seed=2, n=9):
    rnd = random.Random(seed)
    x = x0
    while x < x1:
        bw = (x1 - x0) / n * rnd.uniform(0.6, 1.2)
        bh = hmax * rnd.uniform(0.35, 1.0)
        L.rect(x, y0, min(bw, x1 - x) * 0.92, bh, col)
        if win:
            for k in range(int(bh / (hmax * 0.12))):
                if rnd.random() < 0.6:
                    L.rect(x + bw * 0.2, y0 + bh * 0.1 + k * hmax * 0.12, bw * 0.15, hmax * 0.05, win)
                if rnd.random() < 0.5:
                    L.rect(x + bw * 0.55, y0 + bh * 0.1 + k * hmax * 0.12, bw * 0.15, hmax * 0.05, win)
        x += bw

def palm(L, x, y, h, col="#101010"):
    L.poly([(x - h * 0.03, y), (x + h * 0.03, y), (x + h * 0.1, y + h * 0.9), (x + h * 0.06, y + h * 0.9)], col)
    tx, ty = x + h * 0.08, y + h * 0.9
    for a in (10, 40, 140, 170, 75, 105):
        r = math.radians(a)
        L.poly([(tx, ty), (tx + h * 0.35 * math.cos(r) - h * 0.04, ty + h * 0.3 * math.sin(r) - h * 0.12),
                (tx + h * 0.42 * math.cos(r), ty + h * 0.32 * math.sin(r) - h * 0.2), (tx + h * 0.04, ty + h * 0.02)], col)

def bolt(L, x0, y0, x1, y1, w, col, seed=1, n=5):
    rnd = random.Random(seed)
    pts = [(x0, y0)]
    for i in range(1, n):
        t = i / n
        pts.append((x0 + (x1 - x0) * t + rnd.uniform(-1, 1) * w * 3, y0 + (y1 - y0) * t))
    pts.append((x1, y1))
    L.path(pts, w, col)

def sun(L, cx, cy, r, cols=("#FFB000", "#FF5A8A", "#C0308C"), bands=5, bg=None):
    for i, c in enumerate(cols):
        L.circle(cx, cy, r * (1 - i * 0.18), c, 32)
    if bg:
        for i in range(bands):
            L.rect(cx - r, cy - r * 0.1 - i * r * 0.18, 2 * r, r * 0.06 + i * 0.03, bg)

def grid_floor(L, x, y, w, h, col, n=8):
    for i in range(n + 1):
        L.line(x + w * i / n, y + h, x + w / 2 + (i - n / 2) * w / n * 3, y, 0.12, col)
    for j in range(5):
        yy = y + h * (1 - (j / 5) ** 1.6)
        L.line(x, yy, x + w, yy, 0.1, col)

def swirl(L, x0, y0, w, h, cols, seed=1, n=6, thick=0.6):
    rnd = random.Random(seed)
    for k in range(n):
        col = cols[k % len(cols)]
        ph = rnd.uniform(0, 6.28); amp = h * rnd.uniform(0.08, 0.2); yy = y0 + h * rnd.random()
        pts = [(x0 + w * i / 16, yy + amp * math.sin(ph + i * 0.6)) for i in range(17)]
        L.path(pts, thick, col)

def person(L, cx, y0, s, skin="#E8B48A", hair="#F2D26A", style="long", shirt="#7FD3F0", pants="#D0D0D0",
           glasses="#111111", arms="up", moustache=None, hat=None, back=False, shoes=WHITE, cape=None, beard=None):
    """Vereinfachte Figur (Silhouette aus Grundformen). s = Gesamthoehe."""
    hr = s * 0.075; hx, hy = cx, y0 + s * 0.87
    if cape:
        L.poly([(cx - s * 0.16, y0 + s * 0.78), (cx + s * 0.16, y0 + s * 0.78), (cx + s * 0.26, y0 + s * 0.2), (cx - s * 0.26, y0 + s * 0.2)], cape)
    if style in ("long", "mullet"):
        L.poly([(hx - hr * 1.35, hy + hr * 0.6), (hx + hr * 1.35, hy + hr * 0.6), (hx + hr * 1.6, hy - hr * (2.6 if style == "long" else 1.8)),
                (hx - hr * 1.6, hy - hr * (2.6 if style == "long" else 1.8))], hair)
    # Beine
    L.poly([(cx - s * 0.1, y0 + s * 0.5), (cx - s * 0.01, y0 + s * 0.5), (cx - s * 0.04, y0), (cx - s * 0.12, y0)], pants)
    L.poly([(cx + s * 0.01, y0 + s * 0.5), (cx + s * 0.1, y0 + s * 0.5), (cx + s * 0.13, y0), (cx + s * 0.05, y0)], pants)
    L.rect(cx - s * 0.14, y0 - s * 0.01, s * 0.11, s * 0.035, shoes); L.rect(cx + s * 0.04, y0 - s * 0.01, s * 0.11, s * 0.035, shoes)
    # Arme
    ax = s * 0.13; ay = y0 + s * 0.76
    if arms == "up":
        L.line(cx - ax, ay, cx - s * 0.32, y0 + s * 1.02, s * 0.055, skin); L.line(cx + ax, ay, cx + s * 0.3, y0 + s * 0.5, s * 0.055, skin)
    elif arms == "hips":
        L.path([(cx - ax, ay), (cx - s * 0.24, y0 + s * 0.62), (cx - s * 0.1, y0 + s * 0.52)], s * 0.05, skin)
        L.path([(cx + ax, ay), (cx + s * 0.24, y0 + s * 0.62), (cx + s * 0.1, y0 + s * 0.52)], s * 0.05, skin)
    elif arms == "point":
        L.line(cx - ax, ay, cx - s * 0.2, y0 + s * 0.48, s * 0.055, skin); L.line(cx + ax, ay, cx + s * 0.38, y0 + s * 0.8, s * 0.055, skin)
    else:
        L.line(cx - ax, ay, cx - s * 0.18, y0 + s * 0.46, s * 0.055, skin); L.line(cx + ax, ay, cx + s * 0.18, y0 + s * 0.46, s * 0.055, skin)
    # Rumpf
    L.poly([(cx - s * 0.15, y0 + s * 0.8), (cx + s * 0.15, y0 + s * 0.8), (cx + s * 0.1, y0 + s * 0.5), (cx - s * 0.1, y0 + s * 0.5)], shirt)
    L.rect(cx - s * 0.03, y0 + s * 0.78, s * 0.06, s * 0.03, skin)
    L.circle(hx, hy, hr, hair if back else skin, 20)
    if not back:
        if style in ("long", "mullet", "short"):
            L.poly([(hx - hr * 1.05, hy + hr * 0.2), (hx + hr * 1.05, hy + hr * 0.2), (hx + hr * 0.8, hy + hr * 1.15), (hx - hr * 0.8, hy + hr * 1.15)], hair)
        if glasses:
            L.rect(hx - hr * 0.9, hy - hr * 0.05, hr * 1.8, hr * 0.42, glasses)
        if moustache:
            L.rect(hx - hr * 0.5, hy - hr * 0.55, hr * 1.0, hr * 0.2, moustache)
        if beard:
            L.poly([(hx - hr * 0.8, hy - hr * 0.5), (hx + hr * 0.8, hy - hr * 0.5), (hx + hr * 0.3, hy - hr * 2.4), (hx - hr * 0.3, hy - hr * 2.4)], beard)
    if hat == "tricorn":
        L.poly([(hx - hr * 1.9, hy + hr * 0.7), (hx + hr * 1.9, hy + hr * 0.7), (hx, hy + hr * 2.0)], AL_PINK)
        L.circle(hx + hr * 0.9, hy + hr * 1.6, hr * 0.45, WHITE, 8)
    elif hat == "crown":
        for k in range(7):
            a = math.radians(40 + 100 * k / 6)
            L.poly([(hx + hr * 0.9 * math.cos(a), hy + hr * 0.6), (hx + hr * 2.9 * math.cos(a) - hr * 0.3, hy + hr * 0.6 + hr * 2.8 * math.sin(a)),
                    (hx + hr * 2.9 * math.cos(a) + hr * 0.3, hy + hr * 0.6 + hr * 2.8 * math.sin(a))], ("#FFD23A", "#E8A317", "#E2541E")[k % 3])
        L.rect(hx - hr * 1.1, hy + hr * 0.5, hr * 2.2, hr * 0.5, "#E8A317")

def dragon_head(L, cx, cy, s, col, horn="#E8DCC0", face=1, eye="#FFE000", fire=None):
    f = face
    P = lambda x, y: (cx + f * x * s, cy + y * s)
    L.poly([P(-0.5, -0.3), P(-0.1, 0.35), P(0.3, 0.3), P(0.75, 0.05), P(0.8, -0.15), P(0.2, -0.25), P(-0.2, -0.7), P(-0.55, -0.75)], col)
    L.poly([P(-0.25, 0.3), P(-0.55, 0.85), P(-0.05, 0.38)], horn)
    L.poly([P(0.05, 0.33), P(0.0, 0.8), P(0.22, 0.3)], horn)
    L.poly([P(0.3, -0.12), P(0.8, -0.15), P(0.75, -0.32), P(0.25, -0.28)], dark(col, 0.5))
    L.circle(*P(0.15, 0.12), s * 0.07, eye, 10)
    if fire:
        fan(L, *P(0.8, -0.2), s * 0.9, fire, 6, 40, s * 0.06)

def tiger_head(L, cx, cy, s, base="#F28C1A", stripe="#111111", eye="#FFE000", mouth=True, white="#F4F0E6"):
    L.circle(cx - s * 0.42, cy + s * 0.42, s * 0.18, base, 12); L.circle(cx + s * 0.42, cy + s * 0.42, s * 0.18, base, 12)
    L.poly([(cx - s * 0.55, cy + s * 0.35), (cx + s * 0.55, cy + s * 0.35), (cx + s * 0.6, cy - s * 0.1), (cx + s * 0.35, cy - s * 0.55), (cx - s * 0.35, cy - s * 0.55), (cx - s * 0.6, cy - s * 0.1)], base)
    L.poly([(cx - s * 0.3, cy - s * 0.05), (cx + s * 0.3, cy - s * 0.05), (cx + s * 0.25, cy - s * 0.55), (cx - s * 0.25, cy - s * 0.55)], white)
    for k in (-1, 1):
        for j in range(3):
            L.line(cx + k * s * (0.58 - j * 0.04), cy + s * (0.15 - j * 0.15), cx + k * s * (0.32 - j * 0.02), cy + s * (0.08 - j * 0.12), s * 0.05, stripe)
        L.line(cx + k * s * 0.08, cy + s * 0.32, cx + k * s * 0.12, cy + s * 0.12, s * 0.04, stripe)
        L.ellipse(cx + k * s * 0.22, cy + s * 0.12, s * 0.09, s * 0.06, eye, 12)
        L.circle(cx + k * s * 0.22, cy + s * 0.12, s * 0.03, BLACK, 8)
    L.poly([(cx - s * 0.08, cy - s * 0.05), (cx + s * 0.08, cy - s * 0.05), (cx, cy - s * 0.15)], "#3A1A1A")
    if mouth:
        L.poly([(cx - s * 0.2, cy - s * 0.25), (cx + s * 0.2, cy - s * 0.25), (cx + s * 0.13, cy - s * 0.5), (cx - s * 0.13, cy - s * 0.5)], "#5A0A0A")
        L.poly([(cx - s * 0.12, cy - s * 0.42), (cx + s * 0.12, cy - s * 0.42), (cx, cy - s * 0.5)], "#D0303A")
        for k in (-1, 1):
            L.poly([(cx + k * s * 0.17, cy - s * 0.25), (cx + k * s * 0.11, cy - s * 0.25), (cx + k * s * 0.14, cy - s * 0.4)], white)
            L.poly([(cx + k * s * 0.15, cy - s * 0.5), (cx + k * s * 0.09, cy - s * 0.5), (cx + k * s * 0.12, cy - s * 0.38)], white)

def skull(L, cx, cy, s, bone="#E6EEF5", eye="#FFB000"):
    L.circle(cx, cy + s * 0.1, s * 0.4, bone, 24)
    L.rect(cx - s * 0.25, cy - s * 0.45, s * 0.5, s * 0.35, bone)
    for k in (-1, 1):
        L.circle(cx + k * s * 0.15, cy + s * 0.05, s * 0.11, "#1A1A1A", 12)
        L.circle(cx + k * s * 0.15, cy + s * 0.05, s * 0.05, eye, 8)
    L.poly([(cx - s * 0.05, cy - s * 0.12), (cx + s * 0.05, cy - s * 0.12), (cx, cy - s * 0.02)], "#1A1A1A")
    for i in range(5):
        L.rect(cx - s * 0.2 + i * s * 0.09, cy - s * 0.42, s * 0.03, s * 0.12, "#7A8088")

def demon(L, cx, cy, s):
    """lila Daemon, Kopf Dreiviertel nach rechts, Hoerner, rot gluehende Augen, Maul mit Zaehnen."""
    L.poly([(cx - 4.2 * s, cy + 2.5 * s), (cx - 6.8 * s, cy + 6.5 * s), (cx - 7.8 * s, cy + 9.6 * s), (cx - 6.0 * s, cy + 8.2 * s), (cx - 4.3 * s, cy + 5.2 * s), (cx - 2.6 * s, cy + 3.6 * s)], "#3E1C55")
    L.poly([(cx + 1.6 * s, cy + 3.4 * s), (cx + 3.4 * s, cy + 6.8 * s), (cx + 3.0 * s, cy + 9.8 * s), (cx + 4.6 * s, cy + 7.4 * s), (cx + 3.6 * s, cy + 4.0 * s), (cx + 2.6 * s, cy + 2.6 * s)], "#3E1C55")
    L.poly([(cx - 6.4 * s, cy + 1.0 * s), (cx - 7.6 * s, cy - 3.0 * s), (cx - 5.6 * s, cy - 6.6 * s), (cx - 4.0 * s, cy - 2.0 * s)], "#4A2266")
    L.poly([(cx - 4.6 * s, cy + 3.0 * s), (cx - 1.0 * s, cy + 4.6 * s), (cx + 2.8 * s, cy + 3.2 * s), (cx + 3.4 * s, cy - 0.4 * s),
            (cx + 2.2 * s, cy - 4.2 * s), (cx - 0.4 * s, cy - 6.6 * s), (cx - 3.6 * s, cy - 6.0 * s), (cx - 5.8 * s, cy - 2.6 * s), (cx - 5.6 * s, cy + 0.8 * s)], "#6A2C8E")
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

def monster(L, cx, cy, s, col, eye=WHITE, horns=None, teeth=True):
    L.ellipse(cx, cy, s * 0.5, s * 0.45, col, 24)
    if horns:
        L.poly([(cx - s * 0.35, cy + s * 0.3), (cx - s * 0.55, cy + s * 0.75), (cx - s * 0.15, cy + s * 0.4)], horns)
        L.poly([(cx + s * 0.35, cy + s * 0.3), (cx + s * 0.55, cy + s * 0.75), (cx + s * 0.15, cy + s * 0.4)], horns)
    for k in (-1, 1):
        L.circle(cx + k * s * 0.18, cy + s * 0.12, s * 0.13, eye, 14)
        L.circle(cx + k * s * 0.16, cy + s * 0.1, s * 0.06, BLACK, 10)
    L.ellipse(cx, cy - s * 0.2, s * 0.25, s * 0.1, "#3A0A1A", 16)
    if teeth:
        for k in (-1, 0, 1):
            L.poly([(cx + k * s * 0.1 - s * 0.04, cy - s * 0.12), (cx + k * s * 0.1 + s * 0.04, cy - s * 0.12), (cx + k * s * 0.1, cy - s * 0.22)], WHITE)

# ============================================================ Layout W (WECO-Batterien, 10.14 / 10.19)
def w_front(L, P):
    w, h = L.vw, L.vh
    P["motif"](L, 0, 0, w, h)
    s = min(w, h)
    acc = P.get("acc", PINK)
    bh = h * 0.21
    L.rect(0, 0, w, bh, P.get("bot", "#161616"))
    shots = P.get("shots_txt") or [(str(P["shots"]), P.get("unit", "SCHUSS"))]
    x = w * 0.03
    for n, unit in shots:
        ns = bh * 0.66
        L.text(n, x, bh * 0.26, ns, WHITE, outline=acc, ow=0.07)
        xx = x + text_w(n, ns) * 1.02
        L.text(unit, xx, bh * 0.28, bh * 0.19, WHITE, maxw=w * 0.16)
        x = xx + text_w(unit, bh * 0.19) + w * 0.03
    bx, bw = max(x, w * 0.38), w * 0.28
    for i, (a, b) in enumerate((("ca. %s Sek." % P["sec"], "Brenndauer"), ("ca. %s m" % P["m"], "Effekthöhe"))):
        yy = bh * 0.52 - i * bh * 0.47
        L.rect(bx, yy, bw, bh * 0.42, P.get("box", acc))
        L.text(a, bx + bw * 0.05, yy + bh * 0.16, bh * 0.21, WHITE, maxw=bw * 0.9)
        L.text(b, bx + bw * 0.05, yy + bh * 0.03, bh * 0.11, WHITE, italic=False, maxw=bw * 0.9)
    q = bh * 0.62
    scanwatch(L, w - q - w * 0.04, bh * 0.12, q, P.get("qr", PINK), P.get("seed", 3))
    # Faehnchen "1x ANZUENDEN" schraeg ueber die linke Ecke
    fl = P.get("flag", PINK)
    L.quad([(0, h * 0.84), (w * 0.46, h * 0.885), (w * 0.46, h * 0.955), (0, h * 0.91)], fl)
    L.text("1x ANZÜNDEN", w * 0.03, h * 0.852, h * 0.05, P.get("flag_tc", WHITE), rot=5.5, maxw=w * 0.38)
    # Name, schraeg ansteigend
    lines = P["name"]
    nrot = P.get("nrot", 8)
    nsz = h * P.get("nsize", 0.12)
    y = h * 0.66 - nsz
    for t, c, o in lines:
        nx = P.get("nx", 0.05)
        L.text(t, w * nx, y, nsz, c, rot=nrot, outline=o or "#111111", ow=0.09, maxw=w * (min(0.64, 0.82 - nx) if nx > 0.2 else 0.64))
        y -= nsz * 1.08
    # Artikelband (grau-schwarzes Schraegband)
    yb = y + nsz * 0.25
    bc = P.get("band", "#3A3A3A")
    slope = math.tan(math.radians(4))
    bw2 = w * 0.78
    if isinstance(bc, tuple):
        n = 8
        for i in range(n):
            xa, xb = w * 0.02 + bw2 * i / n, w * 0.02 + bw2 * (i + 1) / n
            L.quad([(xa, yb + (xa) * slope), (xb, yb + xb * slope), (xb, yb + xb * slope + h * 0.065), (xa, yb + xa * slope + h * 0.065)], mix(bc[0], bc[1], i / (n - 1)))
    else:
        L.quad([(w * 0.02, yb), (w * 0.02 + bw2, yb + bw2 * slope), (w * 0.02 + bw2, yb + bw2 * slope + h * 0.065), (w * 0.02, yb + h * 0.065)], bc)
    L.text(P["art"], w * 0.05, yb + h * 0.014, h * 0.04, P.get("band_tc", WHITE), rot=4, maxw=bw2 * 0.92)
    r = s * 0.1
    siegel(L, w - r * 1.2, h - r * 1.25, r)
    weco_logo(L, w - r * 2.5, h - r * 2.6 - r * 1.15, r * 2.3)
    if P.get("extra"):
        P["extra"](L, w, h)

def w_side(L, P):
    w, h = L.vw, L.vh
    if P.get("side"):
        P["side"](L, 0, 0, w, h)
    else:
        L.rect(0, 0, w, h, P.get("side_bg", "#161616"))
    acc = P.get("acc", PINK)
    L.rect(0, h * 0.93, w, h * 0.07, P.get("flag", PINK))
    s = min(w, h)
    q = s * 0.17
    scanwatch(L, w * 0.06, h * 0.72, q, P.get("qr", PINK), P.get("seed", 3) + 1)
    fx = P.get("fx", ("#FFFFFF", "#FFD27A"))
    pw, ph = w * 0.36, h * 0.36
    photo(L, w * 0.08 + q * 1.1 if q * 1.1 + w * 0.08 + 2 * pw < w else w * 0.08, h * 0.36, pw, ph, fx, P.get("seed", 3), border="#2A2A2A")
    photo(L, w * 0.56, h * 0.36, pw, ph, fx[::-1], P.get("seed", 3) + 2, border="#2A2A2A")
    L.quad([(0, h * 0.16), (w, h * 0.15), (w, h * 0.33), (0, h * 0.34)], GREY)
    para(L, P.get("fxtext", "Effekte siehe Abbildung"), w * 0.04, h * 0.325, w * 0.92, h * 0.16, WHITE)
    for i, t in enumerate(("ca. %s Sek." % P["sec"], "ca. %s m" % P["m"])):
        L.rect(w * 0.04 + i * w * 0.3, h * 0.02, w * 0.27, h * 0.11, P.get("box", acc))
        L.text(t, w * 0.06 + i * w * 0.3, h * 0.05, h * 0.05, WHITE, maxw=w * 0.23)
    pruef(L, w - 3.5, 0.4)

def w_top(L, P):
    """Oberseite: flaches bedrucktes Abdeckpapier mit gedruckten Ringen + schraege Deckpappe."""
    w, h = L.vw, L.vh
    L.rect(0, 0, w, h, P.get("top_bg", "#141414"))
    nx, ny, d = P["rings"]
    pitch = d * 1.22
    line = lambda x, y: x < w * 0.56 + (w * 0.8 - w * 0.56) * (1 - y / h) - 0.5
    gx = min(w * 0.68, nx * pitch); gy = min(h * 0.9, ny * pitch)
    pitch = min(pitch, (w * 0.68) / nx, (h * 0.9) / ny)
    rings(L, 0.7, 0.5, nx, ny, pitch, min(d, pitch * 0.85), P.get("ring", "#C8C8C8"), P.get("ring_in", "#3A3A3A"), clip=line,
          small=P.get("small"))
    deck = [(w * 0.56, h), (w, h), (w, 0), (w * 0.8, 0)]
    L.poly(deck, "#0A0A0A")
    fx = P.get("fx", ("#FFFFFF", "#FFD27A"))
    burst(L, w * 0.85, h * 0.62, min(w, h) * 0.22, fx, P.get("seed", 3))
    gb = P.get("gbox", PINK)
    L.quad([(w * 0.66, h * 0.12), (w * 0.97, h * 0.14), (w * 0.97, h * 0.30), (w * 0.66, h * 0.28)], gb)
    gtxt = P.get("g", "bis 200 g")
    L.text("insgesamt ca." if "bis" not in gtxt else "Batterie-Feuerwerk", w * 0.68, h * 0.245, h * 0.025, WHITE, italic=False, maxw=w * 0.28)
    L.text(gtxt, w * 0.68, h * 0.17, h * 0.06, WHITE, maxw=w * 0.27)
    L.text("Effektladung", w * 0.68, h * 0.135, h * 0.025, WHITE, italic=False, maxw=w * 0.28)
    r = min(w, h) * 0.08
    siegel(L, w * 0.9, h * 0.88, r)
    if P.get("fan"):
        fan_symbol(L, r * 1.4, h - r * 1.4, r * 1.1)
    cal_dot(L, w * 0.5, h * 0.82, r * 0.6, P.get("cal", "20 mm"))
    L.text("%s %s" % (P["shots"], P.get("unit", "SCHUSS")), w * 0.3, 0.4, h * 0.07, WHITE, outline=P.get("acc", PINK), ow=0.07, maxw=w * 0.32)

def w_back(st):
    """Gemeinsame Rueckseite aller WECO-Batterien (10.14): Haupt-/Ersatzanzuendung-Aufkleber."""
    L = Label(st, "W_back", 16, 11, "#3A3A3A", weight=0.8)
    photo(L, 10.5, 6.2, 5, 4.4, ("#FFD27A", "#FFFFFF"), 2)
    L.circle(2.6, 8.4, 2.0, "#111111", 20); L.ring(2.6, 8.4, 1.9, 0.2, PINK, 0, 360)
    L.text("Batterie mit Sicherheits-", 2.6, 8.6, 0.32, WHITE, align="CENTER", italic=False)
    L.text("Klapp-Standfuß", 2.6, 8.0, 0.32, WHITE, align="CENTER", italic=False)
    L.rect(5.0, 3.0, 2.5, 3.0, "#FF5A1F")
    L.text("HIER\nHAUPT-\nANZÜNDUNG", 5.15, 4.8, 0.45, "#111111", italic=False)
    L.rect(8.0, 1.8, 1.75, 3.5, "#2E5BCC")
    L.text("Ersatzanzündung unter dieser Abdeckung", 9.1, 2.0, 0.28, WHITE, rot=90, italic=False, maxw=3.2)
    L.path([(0.5, 1.2), (4, 0.8), (8, 1.1), (15.5, 0.6)], 0.3, PINK)
    weco_logo(L, 11, 1.2, 4)
    return L

def w_right(st):
    L = Label(st, "W_right", 12, 12, "#222222", weight=0.5)
    L.rect(1, 3, 10, 8, WHITE)
    warn_lines(L, 1.6, 3.8, 8.8, 6.6, "#8A8A8A")
    ghs(L, 9.6, 9.8, 0.8)
    barcode(L, 7, 0.6, 4, 2)
    return L

# ============================================================ Layout W-CBP (10.28)
def cbp_blocks(L, x, y, w, h, n=3, col="#3A3A3A", ring="#C8C8C8", heights=None):
    heights = heights or [0.75, 1.0, 0.85][:n]
    bw = w / n * 0.86
    for i in range(n):
        bh = h * heights[i % len(heights)]
        bx = x + i * w / n
        L.rect(bx, y, bw, bh, col)
        for k in range(4):
            L.line(bx, y + bh * (0.2 + 0.2 * k), bx + bw, y + bh * (0.3 + 0.2 * k), 0.05, "#2A2A2A")
        L.rect(bx, y + bh, bw, bh * 0.12, "#5A5A5A")
        for k in range(3):
            L.circle(bx + bw * (0.2 + 0.3 * k), y + bh * 1.06, bw * 0.09, ring, 10)

def cbp_front(L, P):
    w, h = L.vw, L.vh
    P["motif"](L, 0, 0, w, h)
    L.rect(0, h * 0.12, w * 0.17, h * 0.88, "#0A0A0A")
    L.text("CBP", w * 0.085, h * 0.78, h * 0.13, "#D8D8D8", align="CENTER")
    L.text("Complete Battery Power", w * 0.085, h * 0.72, h * 0.035, "#D8D8D8", align="CENTER", maxw=w * 0.15)
    fx = P.get("fx", (("#FFD27A", "#FFFFFF"), ("#E83E8C", "#FFFFFF"), ("#2BB34A", "#FFFFFF")))
    for i in range(2):
        round_photo(L, w * 0.085, h * (0.5 - i * 0.2), h * 0.08, fx[i], i)
    cbp_blocks(L, w * 0.36, h * 0.2, w * 0.24, h * 0.42)
    for i in range(3):
        round_photo(L, w * 0.78 + (i % 2) * w * 0.08, h * (0.72 - i * 0.2), h * 0.085, fx[(i + 1) % 3], i + 3)
    L.rect(0, 0, w, h * 0.12, "#B8BCC2")
    L.text("CBP-Complete Battery Power", w * 0.5, h * 0.03, h * 0.065, "#3A3A3A", align="CENTER")
    L.text(str(P["shots"]), w * 0.19, h * 0.16, h * 0.17, WHITE, outline=P.get("acc", PINK), ow=0.07)
    L.text("SCHUSS", w * 0.19 + text_w(str(P["shots"]), h * 0.17), h * 0.17, h * 0.05, WHITE)
    L.text("3 fertig verleitete Feuerwerksbatterien", w * 0.36, h * 0.14, h * 0.04, WHITE, maxw=w * 0.3)
    L.rect(w * 0.62, h * 0.13, w * 0.12, h * 0.09, P.get("acc", PINK))
    L.text("ca. %s Sek." % P["sec"], w * 0.63, h * 0.15, h * 0.045, WHITE, maxw=w * 0.1)
    lines = P["name"]
    y = h * 0.86
    for t, c, o in lines:
        L.text(t, w * 0.2, y - h * 0.11, h * 0.11, c, rot=P.get("nrot", 6), outline=o or "#111111", ow=0.08, maxw=w * 0.5)
        y -= h * 0.12
    weco_logo(L, w * 0.88, h * 0.84, w * 0.1)

def cbp_top(L, P):
    w, h = L.vw, L.vh
    P["motif"](L, 0, 0, w, h)
    L.rect(0, 0, w, h * 0.18, "#0A0A0A")
    L.text("COMPLETE BATTERY POWER", w * 0.02, h * 0.05, h * 0.09, "#D8D8D8", maxw=w * 0.45)
    lines = P["name"]
    y = h * 0.62
    for t, c, o in lines:
        L.text(t, w * 0.05, y, h * 0.22, c, rot=4, outline=o or "#111111", ow=0.08, maxw=w * 0.45)
        y -= h * 0.25
    L.quad([(w * 0.55, h * 0.3), (w * 0.72, h * 0.32), (w * 0.72, h * 0.6), (w * 0.55, h * 0.58)], PINK)
    L.text("insgesamt ca.", w * 0.56, h * 0.5, h * 0.06, WHITE, italic=False, maxw=w * 0.15)
    L.text(P.get("g", ""), w * 0.56, h * 0.38, h * 0.12, WHITE, maxw=w * 0.15)
    siegel(L, w * 0.8, h * 0.6, h * 0.22)
    weco_logo(L, w * 0.87, h * 0.22, w * 0.11)
    flag_de(L, w * 0.75, h * 0.22, w * 0.05, h * 0.15)
    L.text("CREATED IN GERMANY", w * 0.75, h * 0.19, h * 0.05, WHITE, italic=False, maxw=w * 0.1)
    L.rect(w * 0.02, h * 0.82, w * 0.2, h * 0.13, PINK)
    L.text("1x ANZÜNDEN", w * 0.03, h * 0.85, h * 0.07, WHITE, maxw=w * 0.18)

def cbp_side(st):
    L = Label(st, "CBP_left", 20, 15, "#2A1240", weight=0.5)
    flag_de(L, 1, 12.6, 2.0, 1.4); L.text("CREATED IN GERMANY", 3.4, 13.0, 0.55, WHITE, italic=False)
    L.circle(16.5, 12.8, 1.6, NICO_Y, 20); L.text("Zünd-Logik", 16.5, 12.6, 0.42, "#111111", align="CENTER", italic=False)
    for i in range(3):
        y = 9.5 - i * 3.0
        L.text("%d." % (i + 1), 1.0, y, 1.3, NICO_Y)
        round_photo(L, 5.0, y + 0.6, 1.0, ("#FFD27A", "#FFFFFF"), i)
        round_photo(L, 7.6, y + 0.6, 1.0, ("#E83E8C", "#FFFFFF"), i + 4)
    cbp_blocks(L, 10.5, 2.5, 6.5, 6)
    L.path([(11.2, 9.4), (13.4, 9.4), (13.4, 9.0), (15.6, 9.0)], 0.15, NICO_Y)
    barcode(L, 17.5, 0.4, 2.0, 4.0)
    return L

def cbp_back(st):
    L = Label(st, "CBP_back", 60, 15, "#2A1A3A", weight=0.35)
    L.rect(3, 1.5, 54, 12, "#E6E6E6")
    ghs(L, 6, 7.5, 2.2)
    for k in range(4):
        warn_lines(L, 10 + k * 10.5, 2.5, 9.5, 9.5, "#8A8A8A", 12, k)
    for k in range(4):
        L.rect(44 + k * 2.6, 11.2, 2.2, 1.6, ("#E6007E", "#2BB34A", "#3A6FD8", "#FFB000")[k])
    L.rect(49, 2.2, 6, 3, PINK)
    barcode(L, 49.6, 2.6, 4.8, 2.2)
    return L

# ============================================================ Layout N (NICO, 10.6)
def n_front(L, P):
    w, h = L.vw, L.vh
    P["motif"](L, 0, 0, w, h)
    s = min(w, h)
    bh = max(1.6, h * 0.1)
    nico_band(L, w, P["band"], bh)
    n, unit = P["shots"]
    L.text(n, w * 0.04, h * 0.84, h * 0.11, "#E8E8E8", outline="#555555", ow=0.07)
    L.text(unit, w * 0.04 + text_w(n, h * 0.11) * 1.05, h * 0.85, h * 0.05, WHITE, maxw=w * 0.25)
    nico_dragon(L, w - s * 0.12, h - s * 0.12, s * 0.09)
    nico_logo(L, w - s * 0.34, bh + 0.2, s * 0.3)
    lines = P["name"]
    nsz = h * P.get("nsize", 0.13)
    sizes = [nsz * (it[3] if len(it) > 3 else 1) for it in lines]
    y = P.get("ny", 0.52) * h + sum(sizes[1:]) * 0.55
    for i, item in enumerate(lines):
        t, c, o = item[:3]
        sz = sizes[i]
        L.text(t, w * P.get("nx", 0.5), y, sz, c, align="CENTER", rot=P.get("nrot", 4), outline=o or WHITE, ow=0.1, maxw=w * 0.86)
        if i + 1 < len(lines):
            y -= sizes[i + 1] * 1.08
    if P.get("tri"):
        warn_tri(L, w * 0.03, bh + 0.3, s * 0.16, P["tri"])
    if P.get("stamp"):
        nico_stamp(L, *P["stamp"](w, h), s * 0.09)
    if P.get("extra"):
        P["extra"](L, w, h)

def n_side(L, P):
    w, h = L.vw, L.vh
    L.rect(0, 0, w, h, "#0A0A0A")
    if P.get("side_frame"):
        L.ring(w / 2, h / 2, min(w, h) * 0.45, 0.4, "#C89A2A", 0, 360)
    L.rect(0, h * 0.88, w, h * 0.08, "#3A3A3A")
    L.text("nur 1x zünden!", w / 2, h * 0.9, h * 0.045, WHITE, align="CENTER", maxw=w * 0.9)
    fx = P.get("fx", ("#FFD27A", "#E2232A"))
    for i in range(3):
        photo(L, w * (0.05 + i * 0.31), h * 0.48, w * 0.28, h * 0.37, fx if i % 2 == 0 else fx[::-1], P.get("seed", 5) + i)
        if i:
            L.rect(w * (0.05 + i * 0.31) - w * 0.018, h * 0.48, w * 0.008, h * 0.37, NICO_Y)
    s = min(w, h) * 0.14
    qr(L, w * 0.06, h * 0.28, s, P.get("seed", 5))
    L.text("Code abscannen –\nEFFEKTVIDEO ansehen!", w * 0.06 + s * 1.15, h * 0.37, h * 0.03, WHITE, italic=False, maxw=w * 0.4)
    for i, t in enumerate(("ca. %s Sek." % P["sec"], "ca. %s Meter" % P["m"])):
        L.circle(w * (0.72 + i * 0.16), h * 0.33, s * 0.42, WHITE, 20); L.circle(w * (0.72 + i * 0.16), h * 0.33, s * 0.34, "#C8102E", 20)
        L.text(t, w * (0.72 + i * 0.16), h * 0.31, s * 0.13, WHITE, align="CENTER", maxw=s * 0.6)
    para(L, P.get("fxtext", "Effekte: siehe Abbildung."), w * 0.05, h * 0.2, w * 0.9, h * 0.08, NICO_Y)
    nico_band(L, w, "", max(1.6, h * 0.1) * 0.6)
    pruef(L, w - 3.6, h * 0.075)

def n_top(L, P):
    w, h = L.vw, L.vh
    L.rect(0, 0, w, h, "#0A0A0A")
    nx, ny, d = P.get("rings", (5, 4, 2.4))
    pitch = min(d * 1.17, w * 0.5 / nx, h * 0.85 / ny)
    rings(L, 0.6, 0.6, nx, ny, pitch, pitch * 0.85, P.get("ring", "#D8D8D8"), "#202020")
    n, unit = P["shots"]
    L.text("%s %s" % (n, unit), w * 0.03, h * 0.88, h * 0.07, NICO_Y, maxw=w * 0.4)
    cal_dot(L, w * 0.5, h * 0.84, min(w, h) * 0.07, P.get("cal", "20 mm"), "#111111", NICO_Y)
    lines = P["name"]
    y = h * 0.62
    for item in lines:
        L.text(item[0], w * 0.75, y, h * 0.09, item[1], align="CENTER", outline=item[2] or WHITE, ow=0.08, maxw=w * 0.4)
        y -= h * 0.1
    photo(L, w * 0.6, h * 0.05, w * 0.32, h * 0.3, P.get("fx", ("#FFFFFF", "#E2232A")), P.get("seed", 5))
    warn_tri(L, w * 0.52, h * 0.06, min(w, h) * 0.16, P.get("tri", "bis 500 g Explosivmasse"))
    L.text("nur 1x zünden!", w * 0.75, h * 0.92, h * 0.05, NICO_Y, align="CENTER", maxw=w * 0.4)
    nico_logo(L, w - min(w, h) * 0.32, 0.2, min(w, h) * 0.28)

def n_back(st):
    L = Label(st, "N_back", 20, 18, "#F2EEE2", weight=0.4)
    warn_lines(L, 2, 6, 12, 9, "#9A9A9A", 14)
    nico_logo(L, 14.5, 13.2, 4.5)
    ghs(L, 16.5, 9.5, 1.5)
    barcode(L, 14, 1.5, 5, 3)
    return L

# ============================================================ Layout E (ALBERT, 10.9)
def e_front(L, P):
    w, h = L.vw, L.vh
    L.rect(0, 0, w, h, AL_BLUE)
    fx0, fy0, fw, fh = 1.0, 1.0, w - 2.0, h - 2.0
    P["motif"](L, fx0, fy0, fw, fh)
    for (x, y, ww, hh) in ((0, 0, w, 1.0), (0, h - 1.0, w, 1.0), (0, 0, 1.0, h), (w - 1.0, 0, 1.0, h)):
        L.rect(x, y, ww, hh, AL_BLUE)
    for (x, y, ww, hh) in ((0.85, 0.85, w - 1.7, 0.3), (0.85, h - 1.15, w - 1.7, 0.3), (0.85, 0.85, 0.3, h - 1.7), (w - 1.15, 0.85, 0.3, h - 1.7)):
        L.rect(x, y, ww, hh, AL_PINK)
    lw, lh = (6, 7) if w < 40 else (4, 6)
    sc = min(1.0, w / 22)
    lw, lh = lw * sc, lh * sc
    albert_logo(L, 1.6, h - 1.6 - lh, lw, lh)
    cw = w * 0.32
    L.rect(w - 1.6 - cw, h - 3.2 * sc, cw, 1.4 * sc, AL_PINK)
    L.text(P["code"], w - 1.6 - cw / 2, h - 2.95 * sc, 1.0 * sc, AL_YEL, align="CENTER", maxw=cw * 0.9)
    if P.get("neu", True):
        L.rect(w - 1.6 - cw * 0.5, h - 5.0 * sc, cw * 0.5, 1.4 * sc, AL_YEL)
        L.text("NEU", w - 1.6 - cw * 0.25, h - 4.75 * sc, 1.0 * sc, AL_PINK, align="CENTER")
    nm = P["name"]
    ny = P.get("ny", 0.36)
    for i, t in enumerate(nm):
        sz = h * P.get("nsize", 0.16) * (1 if len(nm) == 1 else 0.85)
        yy = h * ny + (len(nm) - 1 - i) * sz * 1.05
        L.text(t, w * P.get("nx", 0.5) + 0.25, yy - 0.25, sz, AL_PINK, align="CENTER", maxw=w * 0.84)
        L.text(t, w * P.get("nx", 0.5), yy, sz, P.get("ncol", AL_YEL), align="CENTER", maxw=w * 0.84)
    by = h * 0.17
    L.quad([(1.2, by), (w * 0.72, by + 0.8), (w * 0.72, by + 0.8 + h * 0.07), (1.2, by + h * 0.07)], AL_PINK)
    L.text(P["data"], 1.6, by + h * 0.015, h * 0.04, AL_YEL, rot=1.5, maxw=w * 0.66)
    L.rect(1.2, 1.3, w * 0.75, h * 0.1, AL_YEL)
    para(L, P["fxtext"].upper(), 1.5, 1.3 + h * 0.095, w * 0.72, h * 0.09, AL_PINK)
    mehr_neon(L, w - 1.4 - min(w, h) * 0.12, 1.4 + min(w, h) * 0.14, min(w, h) * 0.12)

def e_side(L, P):
    w, h = L.vw, L.vh
    L.rect(0, 0, w, h, AL_BLUE)
    for (x, y, ww, hh) in ((0.85, 0.85, w - 1.7, 0.3), (0.85, h - 1.15, w - 1.7, 0.3), (0.85, 0.85, 0.3, h - 1.7), (w - 1.15, 0.85, 0.3, h - 1.7)):
        L.rect(x, y, ww, hh, AL_PINK)
    L.text("Effekte:", 1.6, h - 2.8, 0.9, "#8FD8FF", italic=False)
    warn_lines(L, 1.6, h * 0.55, w * 0.55, h * 0.3, "#8FD8FF", 6, 3)
    albert_head(L, w * 0.75, h * 0.6, min(w, h) * 0.2, "#8FD8FF")
    L.text(P["name"][0] if len(P["name"]) == 1 else " ".join(P["name"]), w * 0.75, h * 0.42, min(w, h) * 0.07, AL_PINK, align="CENTER", maxw=w * 0.4)
    mehr_neon(L, w * 0.75, h * 0.25, min(w, h) * 0.08)
    L.text("CE 2806", 1.6, h * 0.42, 0.7, WHITE, italic=False)
    L.rect(1.6, h * 0.3, w * 0.3, 1.0, WHITE)
    L.text(P["code"] + "-26", 1.8, h * 0.3 + 0.25, 0.55, "#111111", italic=False)
    warn_lines(L, 1.6, 2.0, w * 0.45, h * 0.18, WHITE, 5, 5)
    for i in range(3):
        L.circle(w * 0.55 + i * 2.8, 2.6, 1.2, ("#DADADA", AL_PINK, "#8FD8FF")[i], 16)
    barcode(L, w - 3.2, 1.6, 1.6, 4)
    pruef(L, w * 0.32, 1.4)

def e_top(L, P):
    w, h = L.vw, L.vh
    L.rect(0, 0, w, h, AL_BLUE)
    nx, ny = 8, 8
    for i in range(nx):
        for j in range(ny):
            cx = (i + 0.5 + (0.5 if j % 2 else 0)) * w / nx
            cy = (j + 0.5) * h / ny
            if cx < w:
                albert_head(L, cx, cy, min(w / nx, h / ny) * 0.5, AL_PINK)
    L.rect(0, 1.4, w, 0.1, "#101540")   # Falz der Deckellasche
    L.rect(w * 0.2, 0.2, w * 0.6, 1.1, AL_BLUE)
    L.text(" ".join(P["name"]), w / 2, 0.35, 0.8, "#8FD8FF", align="CENTER", maxw=w * 0.55)

def e_back(st):
    L = Label(st, "E_back", 21, 21, AL_BLUE, weight=0.4)
    for (x, y, ww, hh) in ((0.85, 0.85, 19.3, 0.3), (0.85, 19.85, 19.3, 0.3), (0.85, 0.85, 0.3, 19.3), (19.85, 0.85, 0.3, 19.3)):
        L.rect(x, y, ww, hh, AL_PINK)
    albert_logo(L, 7, 9, 7, 8)
    warn_lines(L, 2, 2, 17, 5.5, WHITE, 8)
    return L
