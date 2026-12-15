# fw_motifs.py - vereinfachte Packungsmotive (Signatur: motif(L, x, y, w, h)), nur Grundformen.
import math, random
from fw_draw import *
from fw_core import mix, dark, light

def ell_path(L, cx, cy, rx, ry, rot, wdt, col, n=28):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    pts = []
    for i in range(n + 1):
        a = 2 * math.pi * i / n
        px, py = rx * math.cos(a), ry * math.sin(a)
        pts.append((cx + px * c - py * s, cy + px * s + py * c))
    L.path(pts, wdt, col)

def dots(L, x, y, w, h, col, n=40, r=0.12, seed=3):
    rnd = random.Random(seed)
    for _ in range(n):
        L.circle(x + rnd.random() * w, y + rnd.random() * h, r * rnd.uniform(0.5, 1.4), col, 6)

def fire_bg(L, x, y, w, h, seed=1, top="#1A0505"):
    grad(L, x, y, w, h, "#E8501A", top, 10)
    flames(L, x, x + w, y, h * 0.75, FIRE, 9, seed)

# ------------------------------------------------------------ WECO Batterien
def m_deamon(L, x, y, w, h):
    grad(L, x, y, w, h, "#E83E8C", "#2A0710", 10)
    flames(L, x, x + w, y, h * 0.85, ("#B3200E", "#F28C1A", "#E83E8C", "#FFD23A"), 10, 4)
    L.circle(x + w * 0.85, y + h * 0.85, h * 0.2, "#FFE9A0")
    demon(L, x + w * 0.27, y + h * 0.52, h * 0.042)

def m_bigbang(L, x, y, w, h):
    L.rect(x, y, w, h, "#1E7C7A")
    swirl(L, x, y, w, h, ("#145C5A", "#0F4C4A"), 3, 5, h * 0.05)
    burst(L, x + w * 0.5, y + h * 0.55, h * 0.38, ("#E83E8C", "#F28C1A"), 2, 18)
    cx, cy = x + w * 0.62, y + h * 0.55
    for rot in (0, 60, 120):
        ell_path(L, cx, cy, h * 0.24, h * 0.08, rot, h * 0.018, "#D8DCE0")
    for a in (20, 140, 260):
        L.circle(cx + h * 0.2 * math.cos(math.radians(a)), cy + h * 0.12 * math.sin(math.radians(a)), h * 0.03, "#F2F4F6", 12)
    L.circle(cx, cy, h * 0.05, "#E8ECF0", 14)

def m_discovery(L, x, y, w, h):
    grad(L, x, y, w, h, "#0A1540", "#4FA8E8", 10)
    L.circle(x + w * 0.5, y - h * 1.1, h * 1.45, "#2E5BCC", 48)
    L.circle(x + w * 0.5, y - h * 1.1, h * 1.38, "#1A3A8A", 48)
    sparks(L, x + w * 0.25, y + h * 0.28, h * 0.15, "#FFD27A", 12, 0.12, 2)
    cx, cy = x + w * 0.62, y + h * 0.55
    L.rect(cx - h * 0.16, cy - h * 0.38, h * 0.32, h * 0.3, "#E8ECF0")
    L.circle(cx, cy, h * 0.17, "#F2F4F6", 24)
    L.ellipse(cx + h * 0.02, cy, h * 0.12, h * 0.09, "#14285A", 20)
    L.ellipse(cx + h * 0.06, cy + h * 0.03, h * 0.04, h * 0.02, "#8FD3F5", 12)
    L.rect(cx - h * 0.3, cy - h * 0.2, h * 0.12, h * 0.06, "#9AA4B0")

def m_flashback(L, x, y, w, h):
    L.rect(x, y, w, h, "#050505")
    nebula(L, x, y, w, h * 0.5, ("#0C3A18", "#0A2A12"), 4, 5)
    for k, c in enumerate(("#E02020", "#20C040", "#E02020", "#20C040", "#FF6060")):
        pts = [(x + w * t, y + h * (0.1 + 0.12 * k) + h * 0.5 * t * t) for t in [i / 12 for i in range(13)]]
        L.path(pts, h * 0.025, c)

def m_matrix(L, x, y, w, h):
    grad(L, x, y, w, h, "#050810", "#10203A", 8)
    fan(L, x + w * 0.35, y + h * 0.5, w * 0.9, "#3A3000", 12, 300, h * 0.04)
    cx, cy = x + w * 0.35, y + h * 0.55
    L.poly([(cx - h * 0.2, cy - h * 0.3), (cx - h * 0.22, cy + h * 0.15), (cx - h * 0.05, cy + h * 0.32), (cx + h * 0.18, cy + h * 0.25),
            (cx + h * 0.24, cy + h * 0.02), (cx + h * 0.2, cy - h * 0.15), (cx + h * 0.05, cy - h * 0.3)], "#8A9098")
    L.poly([(cx + h * 0.02, cy + h * 0.02), (cx + h * 0.25, cy + h * 0.06), (cx + h * 0.24, cy - h * 0.06), (cx + h * 0.02, cy - h * 0.06)], "#0A0A0A")
    for i in range(6):
        L.circle(cx + h * (0.05 + i * 0.035), cy, h * 0.012, "#FF9A1A", 8)
    L.circle(cx - h * 0.08, cy + h * 0.02, h * 0.035, "#FF7A00", 10)
    for i in range(5):
        L.line(cx - h * 0.1 + i * h * 0.04, cy - h * 0.3, cx - h * 0.12 + i * h * 0.05, y, h * 0.018, "#F2D000" if i % 2 else "#1A1A1A")
    L.poly([(cx - h * 0.35, y), (cx + h * 0.3, y), (cx + h * 0.2, y + h * 0.15), (cx - h * 0.3, y + h * 0.15)], "#5A6068")

def m_essence(L, x, y, w, h):
    L.rect(x, y, w, h, "#161616")
    dots(L, x, y, w, h, "#262626", 60, h * 0.012)
    flames(L, x + w * 0.4, x + w, y, h * 0.7, ("#8A1E10", "#F57C1F", "#FFB000"), 8, 6)
    cx, cy = x + w * 0.25, y + h * 0.42
    L.circle(cx, cy, h * 0.2, "#E08A1E", 28)
    L.rect(cx - h * 0.05, cy + h * 0.17, h * 0.1, h * 0.1, "#E08A1E")
    L.circle(cx, cy + h * 0.32, h * 0.065, "#8A2A1A", 16)
    L.poly([(cx - h * 0.12, cy), (cx, cy + h * 0.1), (cx + h * 0.12, cy), (cx + h * 0.02, cy - h * 0.04), (cx, cy - h * 0.14), (cx - h * 0.02, cy - h * 0.04)], "#B3200E")
    L.circle(cx, cy + h * 0.05, h * 0.025, "#FFD23A", 8)
    for k in (-1, 1):
        L.poly([(cx + k * h * 0.2, cy), (cx + k * h * 0.42, cy + h * 0.2), (cx + k * h * 0.36, cy - h * 0.05)], "#0A0A0A")

def m_fireice(L, x, y, w, h):
    grad(L, x, y, w / 2, h, "#B3200E", "#F28C1A", 6)
    grad(L, x + w / 2, y, w / 2, h, "#6FB8E8", "#E8F6FF", 6)
    L.poly([(x + w * 0.45, y), (x + w * 0.55, y), (x + w * 0.5, y + h)], "#F2F2F2")
    dragon_head(L, x + w * 0.22, y + h * 0.55, h * 0.3, "#C8201E", fire="#FFB000")
    dragon_head(L, x + w * 0.8, y + h * 0.55, h * 0.3, "#6FB8E8", "#E8F6FF", face=-1, eye="#1A4AB0")
    L.rect(x + w * 0.6, y, w * 0.4, h * 0.15, "#BFE6FA")

def m_daredevil(L, x, y, w, h):
    grad(L, x, y, w, h, "#D8892E", "#3A2414", 10)
    for i in range(6):
        L.rect(x, y + i * h * 0.04, w, h * 0.035, ("#6B4526", "#8A5A30")[i % 2])
    sparks(L, x + w * 0.75, y + h * 0.75, h * 0.18, "#FFD27A", 14, 0.1, 3)
    cx = x + w * 0.42
    L.circle(cx - h * 0.18, y + h * 0.32, h * 0.1, "#1A120C", 18); L.circle(cx + h * 0.2, y + h * 0.32, h * 0.1, "#1A120C", 18)
    L.poly([(cx - h * 0.2, y + h * 0.33), (cx + h * 0.22, y + h * 0.33), (cx + h * 0.15, y + h * 0.43), (cx - h * 0.1, y + h * 0.45)], "#2A1A10")
    person(L, cx, y + h * 0.38, h * 0.45, "#C89070", "#2A1A10", "short", "#2A1A10", "#2A1A10", None, "down", shoes="#2A1A10")

def m_rainbow(L, x, y, w, h):
    L.rect(x, y, w, h, "#05060C")
    skyline(L, x, x + w, y, h * 0.22, "#1A2A4A", "#3A5A8A", 4, 10)
    for i, (cx, cy, c) in enumerate(((0.55, 0.78, "#E83E8C"), (0.8, 0.6, "#3A5BD9"), (0.35, 0.85, "#FFE000"))):
        burst(L, x + w * cx, y + h * cy, h * 0.13, (c, WHITE), i, 14)
    for k, c in enumerate(("#E2232A", "#F28C1A", "#FFE000", "#2BB34A", "#1FB5A8", "#3A5BD9", "#8A3FC8")):
        L.ring(x - w * 0.15, y - h * 0.3, h * (0.9 - k * 0.045), h * 0.045, c, 20, 80, 30)

def m_beast(L, x, y, w, h):
    L.rect(x, y, w, h, "#1A2028")
    for i in range(5):
        L.rect(x + w * (0.05 + i * 0.2), y, w * 0.05, h, "#2A323C")
        L.rect(x, y + h * (0.2 + i * 0.17), w, h * 0.02, "#3A444E")
    for i in range(4):
        L.line(x, y + h * (0.9 - i * 0.18), x + w, y + h * (0.6 - i * 0.12), h * 0.008, "#FF1A1A")
    cx = x + w * 0.5
    for i in range(4):
        ell_path(L, cx, y + h * (0.35 - i * 0.05), h * 0.14 - i * h * 0.01, h * 0.025, 0, h * 0.012, "#DCE6F0", 16)
    L.rect(cx - h * 0.01, y + h * 0.15, h * 0.02, h * 0.25, "#DCE6F0")
    L.line(cx - h * 0.15, y + h * 0.4, cx + h * 0.05, y + h * 0.28, h * 0.025, "#DCE6F0")
    L.line(cx + h * 0.15, y + h * 0.4, cx - h * 0.05, y + h * 0.28, h * 0.025, "#DCE6F0")
    L.rect(cx - h * 0.06, y + h * 0.25, h * 0.12, h * 0.06, "#2A2A2A")
    for i in range(3):
        L.circle(cx - h * 0.03 + i * h * 0.03, y + h * 0.28, h * 0.008, "#FF2020", 6)
    skull(L, cx, y + h * 0.6, h * 0.3, "#E6EEF5", "#FFB000")

def m_stormy(L, x, y, w, h):
    grad(L, x, y, w, h, "#8A909C", "#E0E4EA", 8)
    nebula(L, x, y + h * 0.4, w, h * 0.6, ("#C8CCD4", "#B0B6C0", "#F0F2F4"), 7, 10)
    for i in range(5):
        bolt(L, x + w * (0.1 + i * 0.18), y + h, x + w * (0.05 + i * 0.2), y + h * 0.3, h * 0.008, WHITE, i)
    cx, cy = x + w * 0.72, y + h * 0.42
    for dx, dy, r in ((-0.12, 0, 0.14), (0.05, 0.06, 0.16), (0.2, -0.01, 0.12), (0.03, -0.08, 0.13)):
        L.circle(cx + dx * h, cy + dy * h, r * h, "#2A3550", 20)
    L.ellipse(cx - h * 0.03, cy + h * 0.02, h * 0.05, h * 0.035, "#F2D600", 14)
    L.circle(cx - h * 0.02, cy + h * 0.02, h * 0.015, BLACK, 8)
    L.poly([(cx - h * 0.1, cy + h * 0.08), (cx + h * 0.02, cy + h * 0.05), (cx - h * 0.1, cy + h * 0.04)], "#111122")
    for i in range(3):
        bolt(L, cx + h * (-0.1 + i * 0.1), cy - h * 0.12, cx + h * (-0.15 + i * 0.12), cy - h * 0.38, h * 0.015, "#F2D600", i + 7, 3)

def m_rising(L, x, y, w, h):
    L.rect(x, y, w, h, "#0A0A18")
    flames(L, x, x + w * 0.4, y, h * 0.95, FIRE, 6, 11)
    for i in range(14):
        rnd = random.Random(i)
        cx, cy = x + w * rnd.uniform(0.62, 1.0), y + h * rnd.uniform(0, 1)
        L.poly([(cx, cy - h * 0.12), (cx + h * 0.04, cy), (cx, cy + h * 0.12), (cx - h * 0.04, cy)], rnd.choice(("#3AA0E0", "#8FD3F5", "#1A5AB0")))
    sparks(L, x + w * 0.5, y + h * 0.6, h * 0.2, "#FFD27A", 14, 0.1)

def m_magicdance(L, x, y, w, h):
    L.rect(x, y, w, h, "#2A1745")
    nebula(L, x, y, w, h, ("#5A2A6A", "#8A3A5A", "#A0502A"), 3, 8)
    stars_bg(L, x, y, w, h, 40, WHITE, 2)
    for k, cx in enumerate((0.42, 0.5, 0.2)):
        person(L, x + w * cx, y + h * 0.2, h * 0.6, "#1A0A10", "#1A0A10", "short", "#1A0A10", "#1A0A10", None, "up" if k % 2 == 0 else "point", shoes="#1A0A10")
    for i in range(4):
        L.circle(x + w * (0.75 + 0.06 * i), y + h * (0.7 - 0.1 * i), h * 0.06, "#F28C1A", 16)

def m_daybreak(L, x, y, w, h):
    grad(L, x, y, w, h, "#F07A2A", "#5A1A6A", 10)
    sun(L, x + w * 0.55, y + h * 0.3, h * 0.3, ("#FFC36A", "#FF7A5A", "#B0308C"))
    for i in range(5):
        L.line(x + w * 0.55, y + h * 0.3, x + w * (0.2 + i * 0.18), y + h, h * 0.02, "#E85AB8")
    mountains(L, x, x + w, y, h * 0.45, "#120818", 6, 4)
    mountains(L, x, x + w, y, h * 0.3, "#05020A", 8, 9)

def m_bigsurprise(L, x, y, w, h):
    L.rect(x, y, w, h, "#F2E3C8")
    for i in range(int(w / 1.2)):
        for j in range(int(h / 1.2)):
            L.circle(x + i * 1.2 + 0.6 * (j % 2), y + j * 1.2, 0.18, "#E0B8A0", 6)
    L.ellipse(x + w * 0.5, y + h * 0.78, h * 0.18, h * 0.09, WHITE, 24)
    L.circle(x + w * 0.5, y + h * 0.78, h * 0.07, "#2A6AD8", 18); L.circle(x + w * 0.5, y + h * 0.78, h * 0.03, BLACK, 10)
    L.ellipse(x + w * 0.2, y + h * 0.42, h * 0.12, h * 0.05, "#D0201A", 20); L.rect(x + w * 0.2 - h * 0.08, y + h * 0.415, h * 0.16, h * 0.01, "#5A0A0A")
    L.rect(x + w * 0.05, y + h * 0.55, h * 0.16, h * 0.18, "#F4C8A0"); L.rect(x + w * 0.05 + h * 0.13, y + h * 0.65, h * 0.05, h * 0.15, "#F4C8A0")
    cx, cy = x + w * 0.78, y + h * 0.42
    L.circle(cx, cy + h * 0.08, h * 0.17, "#111111", 24)
    L.ellipse(cx, cy, h * 0.11, h * 0.14, "#F4C8A0", 20)
    L.circle(cx - h * 0.04, cy + h * 0.03, h * 0.02, "#2BB34A", 8); L.circle(cx + h * 0.04, cy + h * 0.03, h * 0.02, "#2BB34A", 8)
    L.ellipse(cx, cy - h * 0.07, h * 0.03, h * 0.025, "#D0201A", 12)
    L.star(x + w * 0.2, y + h * 0.82, h * 0.13, h * 0.08, 10, "#E6007E")
    L.text("BOOM!", x + w * 0.2, y + h * 0.8, h * 0.07, WHITE, align="CENTER", outline=BLACK, ow=0.06)

def m_viking(L, x, y, w, h):
    L.rect(x, y, w, h, "#F28C1A")
    swirl(L, x, y, w, h, ("#2347B8", "#FFE000", "#1FB5A8", "#8A3FC8", "#E2541E"), 6, 10, h * 0.06)
    cx, cy = x + w * 0.62, y + h * 0.6
    L.poly([(cx - h * 0.2, cy), (cx + h * 0.2, cy), (cx + h * 0.15, cy + h * 0.18), (cx - h * 0.15, cy + h * 0.18)], "#8A929C")
    L.poly([(cx - h * 0.18, cy + h * 0.1), (cx - h * 0.35, cy + h * 0.32), (cx - h * 0.12, cy + h * 0.16)], "#F4F0E6")
    L.poly([(cx + h * 0.18, cy + h * 0.1), (cx + h * 0.35, cy + h * 0.32), (cx + h * 0.12, cy + h * 0.16)], "#F4F0E6")
    L.ellipse(cx, cy - h * 0.05, h * 0.13, h * 0.1, "#E8B48A", 18)
    for k in (-1, 1):
        L.path([(cx + k * h * 0.06, cy - h * 0.1), (cx + k * h * 0.08, cy - h * 0.3), (cx + k * h * 0.04, cy - h * 0.48)], h * 0.05, "#F2D26A")
    L.poly([(cx - h * 0.12, cy - h * 0.08), (cx + h * 0.12, cy - h * 0.08), (cx, cy - h * 0.4)], "#E8C25A")

def m_heavens(L, x, y, w, h):
    grad(L, x, y, w, h, "#B8E8F0", "#F8D8F0", 8)
    nebula(L, x, y, w, h, ("#8FE0E0", "#FFF2A0", "#F8B8D8", "#C8A8F0"), 5, 14)
    L.circle(x + w * 0.5, y + h * 0.55, h * 0.18, "#FFFDF0", 28)

def m_finalcd(L, x, y, w, h):
    grad(L, x, y, w, h, "#2A7A80", "#4E7C80", 6)
    skyline(L, x, x + w, y, h * 0.6, "#1A3A40", None, 6, 8)
    nebula(L, x, y + h * 0.3, w, h * 0.5, ("#6A9A9C", "#3A5A5C"), 2, 6)
    flames(L, x + w * 0.6, x + w, y, h * 0.45, FIRE, 6, 7)
    cx = x + w * 0.4
    L.rect(cx - h * 0.12, y + h * 0.25, h * 0.24, h * 0.3, "#5A8A8C")
    L.rect(cx - h * 0.07, y + h * 0.56, h * 0.14, h * 0.12, "#7AA8AA")
    L.rect(cx - h * 0.04, y + h * 0.61, h * 0.08, h * 0.025, "#FF2020")
    for k in (-1, 1):
        L.rect(cx + k * h * 0.17 - h * 0.04, y + h * 0.28, h * 0.08, h * 0.25, "#4A7A7C")
        L.rect(cx + k * h * 0.07 - h * 0.04, y, h * 0.08, h * 0.26, "#4A7A7C")

def m_gargoyle(L, x, y, w, h):
    grad(L, x, y, w, h, "#3A5A5C", "#8AA8A8", 8)
    L.circle(x + w * 0.28, y + h * 0.75, h * 0.2, "#F0F0EA", 32)
    nebula(L, x, y, w, h * 0.5, ("#6A8888", "#9ABABA"), 5, 6)
    sparks(L, x + w * 0.75, y + h * 0.85, h * 0.12, "#E83E8C", 10, 0.1)
    cx, cy = x + w * 0.55, y + h * 0.45
    for k in (-1, 1):
        L.poly([(cx, cy + h * 0.05), (cx + k * h * 0.45, cy + h * 0.35), (cx + k * h * 0.38, cy + h * 0.1), (cx + k * h * 0.42, cy - h * 0.05), (cx + k * h * 0.15, cy - h * 0.05)], "#4A4E52")
    L.ellipse(cx, cy - h * 0.05, h * 0.14, h * 0.22, "#6A6E72", 20)
    L.circle(cx, cy + h * 0.2, h * 0.1, "#6A6E72", 18)
    for k in (-1, 1):
        L.poly([(cx + k * h * 0.05, cy + h * 0.27), (cx + k * h * 0.1, cy + h * 0.38), (cx + k * h * 0.09, cy + h * 0.25)], "#4A4E52")
        L.circle(cx + k * h * 0.04, cy + h * 0.21, h * 0.02, "#FF2020", 8)

def m_skyfall(L, x, y, w, h):
    grad(L, x, y, w, h, "#6B4A1E", "#E0B040", 10)
    dots(L, x, y, w, h, "#FFE9A0", 80, h * 0.008, 5)
    cx, cy = x + w * 0.5, y + h * 0.55
    L.circle(cx, cy, h * 0.3, "#8A1E10", 32)
    burst(L, cx, cy, h * 0.25, ("#FF9A1A", "#FFE0A0"), 3, 14)
    L.ring(cx, cy, h * 0.31, h * 0.03, "#F2C84A", 0, 360)
    mountains(L, x, x + w, y, h * 0.35, "#C8962A", 4, 3)
    mountains(L, x, x + w, y, h * 0.2, "#E8B848", 6, 8)

def m_trinity(L, x, y, w, h):
    fire_bg(L, x, y, w, h, 12, "#1A0505")
    cx, cy, r = x + w * 0.7, y + h * 0.55, h * 0.22
    L.ring(cx, cy, r, h * 0.035, "#FF7A1A", 0, 360)
    for k in range(3):
        a = math.radians(90 + 120 * k)
        L.ring(cx + r * 0.45 * math.cos(a), cy + r * 0.45 * math.sin(a), r * 0.55, h * 0.03, "#E0201A", 90 + 120 * k + 60, 90 + 120 * k + 300, 24)

def m_ovation(L, x, y, w, h):
    grad(L, x, y, w, h, "#5A1A6A", "#C0308C", 8)
    for i in range(4):
        L.poly([(x + w * (0.1 + i * 0.27), y + h), (x + w * (0.02 + i * 0.27), y + h * 0.2), (x + w * (0.22 + i * 0.27), y + h * 0.2)], light("#C0308C", 0.3))
    cx, cy = x + w * 0.5, y + h * 0.72
    for k in (-1, 1):
        fan(L, cx, cy, h * 0.4, "#F2B22A", 9, 70, h * 0.02) if k < 0 else None
        for i in range(7):
            a = math.radians(90 + k * (20 + i * 9))
            L.line(cx, cy, cx + h * 0.42 * math.cos(a), cy + h * 0.28 * math.sin(a), h * 0.03, ("#F2B22A", "#FF8A1A")[i % 2])
    L.ellipse(cx, cy, h * 0.05, h * 0.09, "#1A0A1A", 14)
    rnd = random.Random(4)
    for i in range(int(w / 1.6)):
        px = x + i * 1.6 + 0.8
        L.circle(px, y + h * 0.18, 0.6, "#0A0508", 12)
        L.rect(px - 0.7, y, 1.4, h * 0.17, "#0A0508")
        if rnd.random() < 0.6:
            L.line(px + 0.3, y + h * 0.14, px + rnd.uniform(-1, 1), y + h * rnd.uniform(0.3, 0.42), 0.35, "#0A0508")

def m_golddust(L, x, y, w, h):
    grad(L, x, y, w, h, "#8A5A1E", "#E09A30", 8)
    dots(L, x, y, w, h, "#FFE9A0", 90, h * 0.01, 8)
    stars_bg(L, x, y + h * 0.7, w, h * 0.3, 10, WHITE, 3, h * 0.012)
    cx, cy = x + w * 0.3, y + h * 0.5
    L.poly([(cx - h * 0.25, cy + h * 0.25), (cx + h * 0.08, cy + h * 0.28), (cx + h * 0.12, cy - h * 0.3), (cx - h * 0.3, cy - h * 0.38)], "#E8B830")
    for i in range(6):
        L.rect(cx - h * 0.28, cy - h * 0.32 + i * h * 0.1, h * 0.12, h * 0.045, "#1A2A6A")
    L.poly([(cx + h * 0.05, cy + h * 0.2), (cx + h * 0.2, cy + h * 0.1), (cx + h * 0.22, cy - h * 0.05), (cx + h * 0.16, cy - h * 0.18), (cx + h * 0.06, cy - h * 0.22)], "#F2C84A")
    L.line(cx + h * 0.12, cy + h * 0.03, cx + h * 0.19, cy + h * 0.04, h * 0.012, "#5A3A0A")
    L.poly([(cx + h * 0.06, cy + h * 0.3), (cx + h * 0.1, cy + h * 0.38), (cx + h * 0.14, cy + h * 0.28)], "#2BB34A")

def m_gameshow(L, x, y, w, h):
    L.rect(x, y, w, h, "#2A1240")
    grid_floor(L, x, y, w, h * 0.35, "#E85AB8", 10)
    cx = x + w * 0.45
    L.circle(cx, y + h * 0.75, h * 0.16, "#C04AC0", 24)
    L.ellipse(cx, y + h * 0.7, h * 0.09, h * 0.11, "#F4C8A0", 20)
    L.ellipse(cx, y + h * 0.63, h * 0.04, h * 0.02, "#E6007E", 12)
    for i, c in enumerate(("#FFE600", PINK, "#7ACB2A", "#8A3FC8", "#3AA0E0", "#E2232A")):
        bx, by = x + w * (0.62 + (i % 3) * 0.12), y + h * (0.55 - (i // 3) * 0.24)
        L.rect(bx, by, h * 0.2, h * 0.2, c)
        photo(L, bx + h * 0.025, by + h * 0.025, h * 0.15, h * 0.15, (WHITE, c), i)
    L.ellipse(x + w * 0.92, y + h * 0.15, h * 0.1, h * 0.06, "#8A3FC8", 16)
    for k in range(3):
        L.circle(x + w * 0.93 + k * h * 0.025, y + h * 0.15, h * 0.012, "#FF5A1F", 6)

# ------------------------------------------------------------ NICO
def m_blackmoon(L, x, y, w, h):
    grad(L, x, y, w, h, "#E8501A", "#3A0505", 10)
    cx, cy, r = x + w * 0.5, y + h * 0.55, h * 0.38
    for i in range(20):
        a = math.radians(i * 18)
        L.poly([(cx + r * 0.9 * math.cos(a - 0.15), cy + r * 0.9 * math.sin(a - 0.15)), (cx + r * 1.25 * math.cos(a), cy + r * 1.25 * math.sin(a)),
                (cx + r * 0.9 * math.cos(a + 0.15), cy + r * 0.9 * math.sin(a + 0.15))], ("#FFB000", "#F25C05")[i % 2])
    L.circle(cx, cy, r * 0.92, "#F25C05", 32)
    L.circle(cx - r * 0.05, cy - r * 0.05, r * 0.85, "#0A0505", 32)

def m_horizon(L, x, y, w, h):
    grad(L, x, y, w, h, "#7A3FC8", "#E85AB8", 10)
    L.circle(x + w * 0.5, y + h * 0.55, h * 0.22, WHITE, 32)
    L.rect(x, y, w, h * 0.5, "#9A4AC0")
    nebula(L, x, y, w, h * 0.55, ("#F8C8E8", "#E8A0D8", WHITE), 6, 10)
    for i, c in enumerate(("#FFE000", "#E83E8C", "#22C4D6", "#F28C1A")):
        sparks(L, x + w * (0.15 + i * 0.23), y + h * 0.78, h * 0.1, c, 10, 0.1, i)
    for k, c in enumerate(("#E2232A", "#FFE000", "#2BB34A", "#3A5BD9")):
        pts = [(x + w * (0.6 + 0.4 * t), y + h * (0.12 + 0.03 * k) + h * 0.05 * math.sin(t * 9)) for t in [i / 10 for i in range(11)]]
        L.path(pts, h * 0.03, c)

def m_joker(L, x, y, w, h):
    L.rect(x, y, w, h, "#101010")
    for i, c in enumerate(("#2BB34A", "#E83E8C", "#FFE000", "#3A6FD8")):
        fan(L, x + w * (0.1 + i * 0.27), y, h, c, 4, 40, h * 0.02)
    cx, cy = x + w * 0.5, y + h * 0.52
    for i in range(9):
        a = math.radians(30 + i * 15)
        L.poly([(cx + h * 0.2 * math.cos(a), cy + h * 0.25 * math.sin(a)), (cx + h * 0.42 * math.cos(a), cy + h * 0.45 * math.sin(a)), (cx + h * 0.25 * math.cos(a + 0.2), cy + h * 0.3 * math.sin(a + 0.2))], "#2BB34A")
    L.ellipse(cx, cy, h * 0.26, h * 0.32, "#F4F4F0", 28)
    for k in (-1, 1):
        L.line(cx + k * h * 0.1, cy + h * 0.2, cx + k * h * 0.14, cy - h * 0.05, h * 0.03, "#D0201A")
        L.ellipse(cx + k * h * 0.1, cy + h * 0.08, h * 0.05, h * 0.03, "#FFB000", 12)
    L.poly([(cx - h * 0.2, cy - h * 0.1), (cx + h * 0.2, cy - h * 0.1), (cx + h * 0.12, cy - h * 0.22), (cx - h * 0.12, cy - h * 0.22)], "#C8102E")
    for i in range(6):
        L.rect(cx - h * 0.15 + i * h * 0.05, cy - h * 0.15, h * 0.04, h * 0.04, "#F2D84A")

def m_goldtiger(L, x, y, w, h):
    L.rect(x, y, w, h, "#050505")
    for i in range(3):
        L.ring(x, y + h * 0.5, h * (0.35 + i * 0.06), h * 0.02, "#C89A2A", -80, 80, 20)
    tiger_head(L, x + w * 0.55, y + h * 0.5, h * 0.45)

def m_cosmic(L, x, y, w, h):
    L.rect(x, y, w, h, "#3A2A8C")
    nebula(L, x, y, w, h, ("#C04AA0", "#3A6AD8", "#5A3AB0"), 9, 8)
    stars_bg(L, x, y, w, h, 40, WHITE, 3)
    L.circle(x + w * 0.85, y + h * 0.8, h * 0.1, "#E2541E", 20); L.ring(x + w * 0.85, y + h * 0.8, h * 0.14, h * 0.015, "#F2C84A", 160, 380, 20)
    L.circle(x + w * 0.88, y + h * 0.45, h * 0.07, "#6AA8F0", 18)
    cx, cy = x + w * 0.5, y + h * 0.18
    L.rect(cx - h * 0.2, cy - h * 0.06, h * 0.4, h * 0.16, "#6B4526")
    L.poly([(cx - h * 0.2, cy + h * 0.1), (cx + h * 0.2, cy + h * 0.1), (cx + h * 0.24, cy + h * 0.25), (cx - h * 0.16, cy + h * 0.25)], "#8A5A30")
    L.rect(cx - h * 0.2, cy + h * 0.02, h * 0.4, h * 0.025, "#F2C84A")
    fan(L, cx, cy + h * 0.1, h * 0.35, "#FFE9A0", 7, 60, h * 0.012)

def m_fantastic(L, x, y, w, h):
    L.rect(x, y, w, h, "#1A1040")
    nebula(L, x, y, w, h, ("#5A2A8C", "#2A5AC8", "#D0308C", "#E8701A"), 11, 12)
    stars_bg(L, x, y, w, h, 60, WHITE, 5)
    for i in range(3):
        bx = x + w * (0.08 + i * 0.07)
        L.rect(bx, y + h * 0.2, w * 0.06, h * (0.2 + 0.05 * i), "#0A0A0A")
        L.circle(bx + w * 0.03, y + h * (0.43 + 0.05 * i), h * 0.035, NICO_Y, 12)
        L.text(str(i + 1), bx + w * 0.03, y + h * (0.43 + 0.05 * i), h * 0.04, BLACK, align="CENTER", valign="CENTER", italic=False)

def m_gemini(L, x, y, w, h):
    grad(L, x, y, w / 2, h, "#B3200E", "#F28C1A", 6, False)
    grad(L, x + w / 2, y, w / 2, h, "#8FD3F5", "#1A6A9A", 6, False)
    for i in range(4):
        bolt(L, x + w * 0.5, y + h, x + w * (0.45 + i * 0.03), y, h * 0.01, "#E8F8FF", i)
    tiger_head(L, x + w * 0.27, y + h * 0.5, h * 0.42, eye="#FF4A1A")
    tiger_head(L, x + w * 0.73, y + h * 0.5, h * 0.42, "#E8E8EC", "#4A4E58", "#6FE0FF")

def m_lucky(L, x, y, w, h):
    L.rect(x, y, w, h, "#5A1E8C")
    sparks(L, x + w * 0.2, y + h * 0.8, h * 0.1, "#E85AB8", 10, 0.08)
    cx, cy = x + w * 0.5, y + h * 0.55
    pts = [(cx, cy + h * 0.32), (cx + w * 0.38, cy), (cx, cy - h * 0.3), (cx - w * 0.38, cy)]
    L.poly(pts, "#D02A5A")
    for a, b in zip(pts, pts[1:] + pts[:1]):
        for t in range(7):
            L.circle(a[0] + (b[0] - a[0]) * t / 7, a[1] + (b[1] - a[1]) * t / 7, 0.3, "#FFF6C8", 8)

# ------------------------------------------------------------ ALBERT
def synth_sky(L, x, y, w, h, top="#5A1A8A", mid="#E83E8C", sunc=True):
    grad(L, x, y, w, h, mid, top, 10)
    if sunc:
        sun(L, x + w * 0.5, y + h * 0.28, h * 0.22, ("#FFB000", "#FF6A3A", "#E83E8C"), 5, None)
    skyline(L, x, x + w, y + h * 0.15, h * 0.25, "#3A1A5A", "#FF9A3A", 9, 9)
    L.rect(x, y, w, h * 0.16, "#1A0A2A")
    grid_floor(L, x, y, w, h * 0.16, "#E83E8C", 8)
    palm(L, x + w * 0.1, y + h * 0.12, h * 0.55)
    palm(L, x + w * 0.88, y + h * 0.12, h * 0.45)

def m_ballerino(L, x, y, w, h):
    synth_sky(L, x, y, w, h)
    swirl(L, x, y + h * 0.3, w, h * 0.5, ("#3CFF6A", "#FF3B3B", WHITE), 8, 5, h * 0.015)
    person(L, x + w * 0.5, y + h * 0.18, h * 0.62, "#E8B48A", "#F2D26A", "long", "#8FD8FF", "#D0D0D0", "#111111", "up", moustache="#C8A04A")

def m_knight(L, x, y, w, h):
    grad(L, x, y, w, h, "#1A6A80", "#3A1A6A", 10)
    for i in range(7):
        tx = x + w * (0.05 + i * 0.09)
        th = h * (0.35 + 0.15 * ((i * 7) % 3))
        L.rect(tx, y, w * 0.06, th, "#1A1030")
        L.poly([(tx - w * 0.005, y + th), (tx + w * 0.065, y + th), (tx + w * 0.03, y + th + h * 0.12)], "#1A1030")
        L.rect(tx + w * 0.02, y + th * 0.6, w * 0.015, h * 0.04, "#FF9A3A")
    bolt(L, x + w * 0.5, y + h, x + w * 0.45, y + h * 0.5, h * 0.01, WHITE, 2)
    for i in range(5):
        L.poly([(x + w * (0.1 + i * 0.12), y + h * 0.85), (x + w * (0.12 + i * 0.12), y + h * 0.88), (x + w * (0.14 + i * 0.12), y + h * 0.85), (x + w * (0.12 + i * 0.12), y + h * 0.86)], BLACK)
    burst(L, x + w * 0.65, y + h * 0.8, h * 0.12, (PINK, "#F2C84A"), 4)
    flames(L, x, x + w, y, h * 0.2, ("#F25C05", "#FFB000"), 12, 3)
    L.line(x + w * 0.12, y + h * 0.2, x + w * 0.12, y + h * 0.6, h * 0.02, "#8FFFF0")
    person(L, x + w * 0.82, y + h * 0.12, h * 0.75, "#E8B48A", "#E2541E", "long", "#B08A4A", "#8A6A3A", AL_PINK, "point", moustache="#C8501A", cape="#6A2A8A", shoes="#5A4A3A")

def m_pirate(L, x, y, w, h):
    grad(L, x, y, w, h, "#1FB5A8", "#E85AB8", 8)
    L.rect(x, y, w, h * 0.15, "#1FB5A8"); L.rect(x, y, w, h * 0.06, "#F2D8A0")
    palm(L, x + w * 0.08, y + h * 0.05, h * 0.7)
    L.rect(x + w * 0.12, y + h * 0.5, w * 0.2, h * 0.14, "#111111")
    L.circle(x + w * 0.22, y + h * 0.57, h * 0.03, WHITE, 10)
    L.poly([(x + w * 0.75, y + h * 0.08), (x + w * 0.95, y + h * 0.08), (x + w * 0.92, y + h * 0.13), (x + w * 0.78, y + h * 0.13)], AL_PINK)
    L.poly([(x + w * 0.85, y + h * 0.13), (x + w * 0.85, y + h * 0.28), (x + w * 0.93, y + h * 0.14)], WHITE)
    burst(L, x + w * 0.7, y + h * 0.85, h * 0.1, (AL_PINK, WHITE), 2)
    person(L, x + w * 0.52, y + h * 0.1, h * 0.72, "#E8B48A", "#F2D26A", "long", AL_PINK, "#2A2A2A", "#FFE000", "point", hat="tricorn", moustache="#C8A04A")

def m_neoncity(L, x, y, w, h):
    grad(L, x, y, w, h, "#E83E8C", "#4A1A7A", 10)
    burst(L, x + w * 0.75, y + h * 0.82, h * 0.1, (AL_PINK, "#FFE000"), 3)
    skyline(L, x, x + w, y, h * 0.5, "#3A1A6A", "#FF9A3A", 5, 8)
    for i in range(3):
        L.line(x, y + h * (0.06 + i * 0.05), x + w, y + h * (0.1 + i * 0.03), h * 0.012, "#FFB000")
    person(L, x + w * 0.35, y - h * 0.1, h * 0.95, "#E8B48A", "#F2D26A", "mullet", AL_PINK, "#3A5A9A", None, "down", back=True)

def m_aldorado(L, x, y, w, h):
    grad(L, x, y, w, h, "#C86A10", "#FFD23A", 8)
    for i in range(5):
        palm(L, x + w * (0.05 + i * 0.22), y + h * 0.3, h * 0.5, "#C8A010")
    L.rect(x, y, w, h * 0.22, "#C8962A")
    for i in range(4):
        L.ring(x + w * (0.15 + i * 0.22), y + h * 0.05, w * 0.07, w * 0.02, "#8A5A10", 0, 180, 12)
    fan(L, x + w * 0.22, y + h * 0.35, h * 0.5, WHITE, 9, 70, h * 0.012)
    person(L, x + w * 0.7, y + h * 0.2, h * 0.62, "#8A5A3A", "#111111", "short", "#E8A317", "#E8A317", "#FFE000", "hips", moustache="#111111", hat="crown")
