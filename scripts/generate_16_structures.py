"""Draw figures for statics (16A, 16B), strength of materials (18A, 18B) and elasticity, fatigue and fracture (19A, 19B)."""

from __future__ import annotations

from collections.abc import Callable
from math import atan2, cos, degrees, exp, hypot, log, pi, radians, sin, sqrt, tan

from figkit import TALL, WIDE, Fig, Fill, Point, span


def ground(f: Fig, x: float, y: float, X: float, h: float =5):
    """Fixed surface: line with hatching below."""
    f.rect(x, y, X - x, h, "h1", 0)
    f.line(x, y, X, y, 1.1)


def wall(f: Fig, x: float, y: float, Y: float, side: float =-1, w: float =6):
    """Clamped wall: vertical line at x, hatched on the given side."""
    f.rect(x if side > 0 else x - w, y, w, Y - y, "h1", 0)
    f.line(x, y, x, Y, 1.2)


def pin(f: Fig, x: float, y: float, s: float =7, base: bool =True):
    f.poly([(x, y), (x - .6 * s, y + s), (x + .6 * s, y + s)], .9, 0, "w", True)
    if base:
        ground(f, x - s - 1, y + s, x + s + 1, 4)


def roller(f: Fig, x: float, y: float, s: float =7):
    f.poly([(x, y), (x - .6 * s, y + s - 2.6), (x + .6 * s, y + s - 2.6)], .9, 0, "w", True)
    for d in (-.38, .38):
        f.circle(x + d * s, y + s - 1.3, 1.3, "w", .7)
    ground(f, x - s - 1, y + s, x + s + 1, 4)


def dim(f: Fig, x: float, y: float, X: float, s: str, up: bool =True, size: float =7.5, tick: float =3):
    """Horizontal dimension line with end ticks and a label."""
    for q in (x, X):
        f.line(q, y - tick, q, y + tick, .5)
    f.arrow(x, y, X, y, .6, both=True, s=3.5)
    return f.text((x + X) / 2, y - 3 if up else y + 8.5, s, size)


def load(f: Fig, x: float, X: float, y: float, fn: Callable[[float], float], count: int =7, w: float =.8):
    """Distributed load pressing down on height y; fn(t) is the arrow length for t from 0 to 1."""
    f.poly([(x + (X - x) * t, y - fn(t)) for t in span(0, 1, 30)], .9)
    for i in range(count):
        t = i / (count - 1)
        if fn(t) > 4:
            f.arrow(x + (X - x) * t, y - fn(t), x + (X - x) * t, y, w, s=3.6)


def shade(f: Fig, x: float, X: float, y: float, fn: Callable[[float], float], k: float, fill: Fill ="g", w: float =1.1):
    """Filled diagram of fn(t), t from 0 to 1, drawn above (positive) the base line y with k units per value."""
    pts = [(x + (X - x) * t, y - k * fn(t)) for t in span(0, 1, 900)]
    f.poly([(x, y)] + pts + [(X, y)], 0, 0, fill, True)
    f.poly([(x, y)] + pts + [(X, y)], w)
    f.line(x, y, X, y, .7)


def curl(f: Fig, x: float, y: float, r: float, a: float, b: float, w: float =1.1):
    """Curved moment arrow."""
    f.arc(x, y, r, a, b, w, arrow=True)


def frac(f: Fig, x: float, y: float, lead: str, num: str, den: str, size: float =8.5, chars: int | None =None):
    """Set lead = num/den with a fraction bar; x is the left edge, y the height of the bar."""
    def count(s: str):
        return len(s.translate({ord(c): None for c in "_^{}* "})) * size * .46 + s.count(" ") * size * .22
    f.text(x, y + size * .3, lead, size, "s")
    x0 = x + count(lead) + 2
    w = max(count(num), count(den)) + 2
    f.text(x0 + w / 2, y - 2.6, num, size)
    f.text(x0 + w / 2, y + size * .86, den, size)
    f.line(x0, y, x0 + w, y, .6)


# ---- 16A Equilibrium
f = Fig(WIDE)
W_, T_ = 600, 600 * 3 / (4 * sin(radians(30))); Ax, Ay = T_ * cos(radians(30)), W_ - T_ * sin(radians(30)); assert abs(T_ - 900) < 1e-9 and abs(Ax - 779.4) < .1 and abs(Ay - 150) < 1e-9
f.text(12, 9, "1  real system", 8, "s", bold=True); wall(f, 26, 14, 94); m = 27; by = 80; bx = 26 + 4 * m; top = by - 4 * m * tan(radians(30))
f.rect(26, by - 3, 4 * m + 4, 6, "gg", 1); f.circle(26, by, 3.4, "w", 1); f.line(bx, by, 26, top, 1.1); f.dot(bx, by, 2); f.dot(26, top, 2.2)
f.line(26 + 3 * m, by + 3, 26 + 3 * m, 89, .9); f.rect(26 + 3 * m - 14, 89, 28, 16, "g", 1); f.text(26 + 3 * m, 100, "600 N", 7.5); f.text(33, by - 7, "A", 8, "s"); f.text(bx + 8, by + 3, "B", 8, "s"); f.arc(bx, by, 34, 150, 180, .7); f.text(bx - 39, by - 7, "30°", 7.5, "e"); f.text(84, 42, "cable", 7.5, "s")
f.line(176, 6, 176, 106, .35)
f.text(188, 10, "2  beam cut free", 8, "s", bold=True); x0, m = 218, 32; bx = x0 + 4 * m
f.rect(x0, by - 23, 4 * m, 6, "gg", 1); yb = by - 20; f.dot(x0, yb, 2.2); f.dot(bx, yb, 2.2)
f.arrow(x0 - 30, yb, x0 - 3, yb, 1.5); f.text(x0 - 17, yb - 5, "*A*_x", 8.5); f.arrow(x0, yb + 28, x0, yb + 4, 1.5); f.text(x0 - 4, yb + 24, "*A*_y", 8.5, "e"); f.arrow(x0 + 3 * m, yb + 4, x0 + 3 * m, yb + 30, 1.5); f.text(x0 + 3 * m + 4, yb + 26, "600 N", 8, "s")
f.arrow(bx, yb, bx - 46 * cos(radians(30)), yb - 46 * sin(radians(30)), 1.5); f.text(bx - 26, yb - 25, "*T*", 9, "s"); f.arc(bx, yb, 24, 150, 180, .7); f.text(bx - 29, yb - 6.5, "30°", 7.5, "e"); f.text(x0 + 6, yb - 7, "A", 8, "s")
for a_, b_, s in ((0, 3, "3 m"), (3, 4, "1 m")):
    dim(f, x0 + a_ * m, 100, x0 + b_ * m, s)
f.line(364, 6, 364, 106, .35)
f.text(376, 10, "3  three equations, three unknowns", 8, "s", bold=True)
for y, s, r in ((28, "Σ*M*_A:  *T* sin 30° · 4 m − 600 N · 3 m = 0", "*T* = 900 N"), (58, "Σ*F*_x:  *A*_x − *T* cos 30° = 0", "*A*_x = 779 N"), (88, "Σ*F*_y:  *A*_y + *T* sin 30° − 600 N = 0", "*A*_y = 150 N")):
    f.text(376, y, s, 7.8, "s"); f.text(400, y + 12, r, 8, "s", bold=True)
f.save("16A-01")

f = Fig()
O = (26, 80); k = 1.25; f.arrow(16, 80, 88, 80, .6); f.arrow(26, 88, 26, 12, .6); f.text(92, 83, "*x*", 8, "s"); f.text(20, 15, "*y*", 8, "e")
map_point = (26 + 30 * k, 80 - 40 * k); f.arrow(*O, *map_point, 1.8); f.arrow(26, 80, map_point[0], 80, 1.3); f.arrow(26, 80, 26, map_point[1], 1.3); f.line(map_point[0], 80, *map_point, .5, 1); f.line(26, map_point[1], *map_point, .5, 1)
assert abs(degrees(atan2(40, 30)) - 53.13) < .01
f.text(map_point[0] + 4, map_point[1] + 3, "*F* = 50 N", 8, "s"); f.text(map_point[0] - 3, 89, "*F*_x = 30 N", 7.5, "s"); f.text(20, 52, "*F*_y", 8, "e"); f.text(20, 61, "40 N", 7.5, "e"); f.arc(*O, 15, 0, 53, .7); f.text(43, 72, "θ", 8.5, "s")
x, y = 152, 78; f.dot(x, y, 2); xs = x
for dx, dy, s, ox, oy in ((44, -14, "*F*_1", 0, 11), (26, -36, "*F*_2", 7, 2), (-40, -14, "*F*_3", 2, -5)):
    f.arrow(x, y, x + dx, y + dy, 1.2); f.text(x + dx / 2 + ox, y + dy / 2 + oy, s, 8.5, "s" if ox == 7 else "m"); x += dx; y += dy
f.arrow(xs, 78, x, y, 1.9, 1); f.text(xs + 6, 44, "*R*", 9, "e"); f.text(202, 88, "head to tail", 7.5, "s", ital=True); f.save("16A-02")

f = Fig()
ox, oy = 28, 40; f.poly([(ox, oy - 6), (ox + 104, oy - 4), (ox + 108, oy), (ox + 104, oy + 4), (ox, oy + 6)], 1, 0, "g", True); f.circle(ox, oy, 12, "g", 1); f.poly([(ox + 7 * cos(t), oy + 7 * sin(t)) for t in span(0, 2 * pi, 6)[:-1]], 1, 0, "w", True); f.dot(ox, oy, 1.6); f.text(ox - 13, oy - 9, "O", 8, "e")
al = 115; u = (-cos(radians(180 - al)), sin(radians(180 - al))); u = (-.4226, .9063); map_point = (ox + 96, oy)
f.arrow(map_point[0], map_point[1], map_point[0] + 38 * u[0], map_point[1] + 38 * u[1], 1.8); f.text(map_point[0] - 10, map_point[1] + 40, "*F*", 9, "s"); f.dot(*map_point, 2)
t = (ox - map_point[0]) * u[0] + (oy - map_point[1]) * u[1]; Q = (map_point[0] + t * u[0], map_point[1] + t * u[1]); f.line(map_point[0] - 30 * u[0], map_point[1] - 30 * u[1], Q[0] + 9 * u[0], Q[1] + 9 * u[1], .5, 1)
f.arrow(ox, oy, *Q, .8, both=True, s=3.5); f.text((ox + Q[0]) / 2 - 8, (oy + Q[1]) / 2 + 9, "*d*_⊥", 9, "e"); f.text(112, 12, "line of action", 7.5, "e", ital=True)
f.poly([(Q[0] - 5 * u[0], Q[1] - 5 * u[1]), (Q[0] - 5 * u[0] - 5 * .9063, Q[1] - 5 * u[1] - 5 * .4226), (Q[0] - 5 * .9063, Q[1] - 5 * .4226)], .6)
cx, cy, r = 208, 46, 28; f.circle(cx, cy, r, None, 1.2); f.circle(cx, cy, r - 4, None, .7); f.circle(cx, cy, 4, "gg", .9); f.arrow(cx + r, cy + 4, cx + r, cy - 32, 1.6); f.arrow(cx - r, cy - 4, cx - r, cy + 32, 1.6); f.text(cx + r + 5, cy - 22, "*F*", 9, "s"); f.text(cx - r - 5, cy + 28, "*F*", 9, "e"); dim(f, cx - r, cy, cx + r, "", tick=0); f.text(cx, cy - 7, "*d*", 9); curl(f, cx, cy, 16, 200, 340, 1); f.text(cx, 90, "couple: *M* = *F* *d*", 7.5); f.save("16A-03")

f = Fig()
for i, (nm, un) in enumerate((("roller", "1 force"), ("pin", "2 forces"), ("fixed", "2 forces, 1 couple"), ("cable", "1 force, pull only"))):
    x = 34 + 65 * i; y = 42; f.text(x, 80, nm, 8, bold=True); f.text(x, 90, un, 7.2)
    if i == 2:
        wall(f, x - 12, 22, 62); f.rect(x - 12, y - 3, 40, 6, "gg", 1)
        f.arrow(x - 12, y, x + 10, y, 1.5, s=4.5); f.text(x + 13, y - 6, "*R*_x", 8.5, "s"); f.arrow(x - 12, y, x - 12, y - 28, 1.5, s=4.5); f.text(x - 8, y - 23, "*R*_y", 8.5, "s"); curl(f, x - 12, y, 15, -80, 60, 1.2); f.text(x + 5, y + 17, "*M*", 8.5, "s")
        continue
    if i < 3:
        f.rect(x - 4, y - 3, 34, 6, "gg", 1); (roller if i == 0 else pin)(f, x, y + 3, 11); f.arrow(x, y - 1, x, y - 30, 1.5, s=4.5); f.text(x + 4, y - 24, "*R*" if i == 0 else "*R*_y", 8.5, "s")
        if i == 1:
            f.arrow(x, y, x + 24, y, 1.5, s=4.5); f.text(x + 17, y - 7, "*R*_x", 8.5, "s")
    else:
        ground(f, x - 26, 12, x + 2, 0); f.rect(x - 26, 7, 28, 5, "h1", 0); f.rect(x - 4, y + 9, 34, 6, "gg", 1); f.line(x - 18, 12, x + 2, y + 9, 1.1); d = hypot(20, 39); f.dot(x + 2, y + 9, 2); f.arrow(x + 2, y + 9, x + 2 - 22 * 20 / d, y + 9 - 22 * 39 / d, 2); f.text(x + 1, y - 8, "*T*", 9, "s")
f.save("16A-04")

f = Fig()
distributed_loads: tuple[tuple[float, Callable[[float], float], float, str, str, str], ...] = (
    (18, lambda t: 26, .5, "*w*", "*W* = *w* *L*", "½ *L*"),
    (152, lambda t: 30 * t, 2 / 3, "*w*_0", "*W* = ½ *w*_0 *L*", "⅔ *L*"),
)
for x0, fn, q, s1, s2, s3 in distributed_loads:
    paper_x = x0 + 92; f.rect(x0, 54, 92, 5, "gg", .9); load(f, x0, paper_x, 54, fn, 9, .6); pin(f, x0 + 2, 59, 6); roller(f, paper_x - 2, 59, 6)
    xr = x0 + 92 * q; f.arrow(xr, 10, xr, 53, 2.2, s=6); f.text(xr - 5, 15, s2, 8, "e"); f.text(paper_x + 4, 34 if q == .5 else 32, s1, 8.5, "s"); dim(f, x0, 82, xr, s3)
assert abs(sum((i + .5) ** 2 for i in range(1000)) / sum(i + .5 for i in range(1000)) / 1000 - 2 / 3) < 1e-6
f.save("16A-05")

f = Fig()
ground(f, 10, 62, 92); f.rect(32, 36, 38, 26, "g", 1); f.arrow(12, 48, 31, 48, 1.4); f.text(20, 43, "*P*", 9); 
f.arrow(51, 49, 51, 84, 1.3); f.text(56, 84, "*W*", 8.5, "s"); f.arrow(44, 35, 44, 10, 1.3); f.text(48, 16, "*N*", 8.5, "s"); f.arrow(32, 58, 12, 58, 1.5); f.text(22, 78, "*F*_f", 8.5); f.arrow(58, 27, 78, 27, .8); f.text(82, 30, "*v*", 8.5, "s")
a = f.axes(134, 9, 120, 62, (0, 100), (0, 60), "push *P* [N]", "friction [N]", (0, 25, 50, 75, 100), (0, 20, 40, 60)); a.data([(0, 0), (50, 50)]); a.data([(50, 50), (52, 40)], .8, 1); a.data([(52, 40), (100, 40)]); a.dots([(50, 50)], 2); a.text(30, 14, "at rest: *F*_f = *P*", "s", 7.5); a.text(54, 51, "limit μ_s *N*", "s", 7.5); a.text(76, 30, "sliding: μ_k *N*", "m", 7.5); f.save("16A-06")

f = Fig()
ph = degrees(atan2(.5, 1)); ground(f, 10, 74, 108); f.rect(34, 44, 50, 30, "l", 1)
for s in (-1, 1):
    f.line(59, 74, 59 + s * 58 * sin(radians(ph)), 74 - 58 * cos(radians(ph)), .7, 1)
f.line(59, 74, 59, 12, .5, 3); f.arrow(59, 74, 59 + 52 * sin(radians(17)), 74 - 52 * cos(radians(17)), 1.8); f.text(80, 21, "*R*", 9, "s"); f.arc(59, 74, 34, 90, 90 + ph, .7); f.text(49, 34, "φ_s", 8.5, "m", bg=False); f.text(59, 90, "friction cone, μ_s = 0.5", 7.5)
ground(f, 142, 74, 226); f.rect(166, 14, 32, 60, "g", 1); f.dot(182, 44, 2); f.arrow(182, 44, 182, 70, 1.4); f.text(186, 58, "*W*", 8.5, "s"); f.arrow(142, 24, 165, 24, 1.6); f.text(150, 19, "*P*", 9); f.line(204, 24, 218, 24, .5); f.arrow(214, 24, 214, 74, .6, both=True, s=3.5); f.text(218, 52, "*h*", 9, "s"); f.arrow(166, 84, 198, 84, .6, both=True, s=3.5); f.text(203, 87, "*b*", 9, "s"); f.circle(198, 74, 2.6, "k", 0); f.arrow(236, 64, 202, 73, .6, s=3.5); f.text(246, 52, "tipping\nedge", 7.5); f.save("16A-07")

# ---- 16B Structural analysis
f = Fig()
x0, y0, k = 40, 82, .88; A1, A2 = 20 * 80, 60 * 20; xc = (A1 * 10 + A2 * 50) / (A1 + A2); assert abs(xc - 27.14) < .01
f.rect(x0, y0 - 80 * k, 20 * k, 80 * k, "g", 1); f.rect(x0 + 20 * k, y0 - 20 * k, 60 * k, 20 * k, "h1", 1); f.arrow(x0 - 8, y0, x0 + 98, y0, .5); f.arrow(x0, y0 + 6, x0, 4, .5); f.text(x0 + 102, y0 + 2, "*x*", 8.5, "s"); f.text(x0 - 5, 10, "*y*", 8.5, "e")
for x, y, s in ((10, 40, ""), (50, 10, "")):
    f.circle(x0 + x * k, y0 - y * k, 2.4, "w", .9)
f.dot(x0 + xc * k, y0 - xc * k, 2.8); f.line(x0 + 10 * k, y0 - 40 * k, x0 + 50 * k, y0 - 10 * k, .5, 2); f.text(x0 + xc * k + 7, y0 - xc * k - 4, "C", 9, "s", bold=True); f.text(x0 - 5, y0 - 44 * k, "*A*_1", 8.5, "e"); f.text(x0 + 60 * k, y0 - 24 * k, "*A*_2", 8.5)
f.text(156, 20, "*A*_1 = 1600 mm^2 at (10, 40)", 7.5, "s"); f.text(156, 33, "*A*_2 = 1200 mm^2 at (50, 10)", 7.5, "s"); frac(f, 156, 54, "*x̄* =", "1600 · 10 + 1200 · 50", "2800", 7.5); f.text(156, 78, "*x̄* = *ȳ* = 27.1 mm", 8, "s", bold=True); f.save("16B-01")

f = Fig()
f.rect(14, 28, 100, 7, "gg", 1); pin(f, 18, 35, 7); roller(f, 110, 35, 7); f.arrow(46, 6, 46, 27, 1.4); f.text(50, 13, "*P*", 8.5, "s"); f.arrow(84, 10, 84, 27, 1.4); f.line(66, 18, 66, 46, .9, 1); f.text(66, 14, "cut", 7.5)
f.rect(14, 70, 52, 7, "gg", 1); f.arrow(18, 90, 18, 78, 1.3, s=4); f.text(23, 89, "*R*_A", 8, "s"); f.arrow(46, 52, 46, 69, 1.4); f.text(42, 59, "*P*", 8.5, "e"); f.arrow(67, 73.5, 94, 73.5, 1.4); f.text(97, 76, "*N*", 8.5, "s"); f.arrow(69, 64, 69, 90, 1.4, s=4); f.text(64, 88, "*V*", 8.5, "e"); curl(f, 64, 73.5, 17, -40, 65, 1.2); f.text(77, 59, "*M*", 8.5, "s")
f.line(132, 8, 132, 90, .35); f.text(196, 12, "positive directions", 7.5, bold=True); f.rect(176, 36, 40, 22, "g", 1)
f.arrow(216, 47, 246, 47, 1.3); f.arrow(176, 47, 146, 47, 1.3); f.text(250, 50, "*N*", 8.5, "s"); f.text(142, 50, "*N*", 8.5, "e"); f.arrow(222, 33, 222, 64, 1.3); f.arrow(170, 61, 170, 30, 1.3); f.text(222, 73, "*V*", 8.5); f.text(170, 26, "*V*", 8.5)
curl(f, 210, 47, 25, -50, 55, 1.1); curl(f, 182, 47, 25, 230, 125, 1.1); f.text(231, 26, "*M*", 8.5, "s"); f.text(160, 30, "*M*", 8.5, "e"); f.bend(164, 80, 190, 91, 216, 80, 1.2, arrow=False); f.text(226, 88, "sagging", 7.5, "s", ital=True); f.save("16B-02")

f = Fig(WIDE)
W7 = 539 / 7
def ax(x: float, y: float, r: float =30):
    f.line(x - r, y, x + r, y, .55, 3)
for i, (nm, I_, Z_) in enumerate((("rectangle", ("*b* *h*^3", "12"), ("*b* *h*^2", "6")), ("circle", ("π *d*^4", "64"), ("π *d*^3", "32")), ("tube", ("π (*D*^4 − *d*^4)", "64"), ("π (*D*^4 − *d*^4)", "32 *D*")), ("box", ("*B* *H*^3 − *b* *h*^3", "12"), ("*B* *H*^3 − *b* *h*^3", "6 *H*")), ("I-section", ("*B* *H*^3 − *b* *h*^3", "12"), ("*B* *H*^3 − *b* *h*^3", "6 *H*")), ("triangle", ("*b* *h*^3", "36"), ("*b* *h*^2", "24")), ("half circle", ("0.110 *r*^4", ""), ("0.191 *r*^3", "")))):
    x, y = W7 * (i + .5), 38; f.text(x, 9, nm, 7.6, bold=True)
    if i:
        f.line(W7 * i, 3, W7 * i, 108, .35)
    if i == 0:
        f.rect(x - 12, y - 22, 24, 44, "g", 1); f.arrow(x + 18, y - 22, x + 18, y + 22, .6, both=True, s=3); f.text(x + 21, y - 7, "*h*", 8.5, "s"); f.arrow(x - 12, 64, x + 12, 64, .6, both=True, s=3); f.text(x + 16, 67, "*b*", 8.5, "s")
    elif i == 1:
        f.circle(x, y, 21, "g", 1); f.arrow(x - 14.8, y + 14.8, x + 14.8, y - 14.8, .6, both=True, s=3); f.text(x - 1, y - 7, "*d*", 8.5, "e")
    elif i == 2:
        f.circle(x, y, 21, "g", 1); f.circle(x, y, 14, "w", 1); f.arrow(x - 9.9, y + 9.9, x + 9.9, y - 9.9, .6, both=True, s=3); f.text(x - 1, y - 5, "*d*", 8.5, "e"); f.text(x + 18, y - 17, "*D*", 8.5, "s")
    elif i == 3:
        f.rect(x - 15, y - 22, 30, 44, "g", 1); f.rect(x - 10, y - 16, 20, 32, "w", 1); f.arrow(x + 20, y - 22, x + 20, y + 22, .6, both=True, s=3); f.text(x + 23, y - 7, "*H*", 8.5, "s"); f.arrow(x - 15, 64, x + 15, 64, .6, both=True, s=3); f.text(x + 19, 67, "*B*", 8.5, "s"); f.arrow(x - 4, y - 16, x - 4, y + 16, .6, both=True, s=3); f.text(x - 1, y - 5, "*h*", 8.5, "s"); f.text(x, y + 13, "*b*", 7.5, "s")
    elif i == 4:
        t = 6; f.poly([(x - 15, y - 22), (x + 15, y - 22), (x + 15, y - 16), (x + 3, y - 16), (x + 3, y + 16), (x + 15, y + 16), (x + 15, y + 22), (x - 15, y + 22), (x - 15, y + 16), (x - 3, y + 16), (x - 3, y - 16), (x - 15, y - 16)], 1, 0, "g", True)
        f.arrow(x + 20, y - 22, x + 20, y + 22, .6, both=True, s=3); f.text(x + 23, y - 7, "*H*", 8.5, "s"); f.arrow(x - 15, 64, x + 15, 64, .6, both=True, s=3); f.text(x + 19, 67, "*B*", 8.5, "s"); f.arrow(x - 10, y - 16, x - 10, y + 16, .6, both=True, s=3); f.text(x - 13, y - 5, "*h*", 8.5, "e"); f.text(x + 9, y + 10, "½*b*", 7.2)
    elif i == 5:
        f.poly([(x - 18, y + 20), (x + 18, y + 20), (x - 4, y - 22)], 1, 0, "g", True); y = y + 6; f.arrow(x + 23, 16, x + 23, 58, .6, both=True, s=3); f.text(x + 26, 34, "*h*", 8.5, "s"); f.arrow(x - 18, 64, x + 18, 64, .6, both=True, s=3); f.text(x + 22, 67, "*b*", 8.5, "s"); f.text(x - 30, y + 11, "⅓*h*", 7.2, "s")
    else:
        r = 26; f.poly([(x + r * cos(t), 52 - r * sin(t)) for t in span(0, pi, 40)], 1, 0, "g", True); y = 52 - 4 * r / (3 * pi); f.text(x + 3, 63, "*r*", 8.5); f.arrow(x, 55.5, x + r, 55.5, .6, both=True, s=3); f.text(x, 21, "axis at 0.424 *r*", 7.2)
    ax(x, y)
    for yy, (n_, d_), hd in ((81, I_, "*I*_x"), (101, Z_, "*Z*")):
        if d_:
            w = max(len(n_.translate({ord(c): None for c in "*^ "})) * 3.5 + n_.count(" ") * 1.4, 12); f.text(x + 7, yy - 2.4, n_, 7.6); f.line(x + 7 - w / 2, yy, x + 7 + w / 2, yy, .6); f.text(x + 7, yy + 7, d_, 7.6); f.text(x + 4 - w / 2, yy + 2.5, hd + " =", 7.6, "e")
        else:
            f.text(x, yy + 2.5, f"{hd} = {n_}", 7.6)
hc = 4 / (3 * pi); Ihc = pi / 8 - pi / 2 * hc ** 2; assert abs(Ihc - .1098) < 1e-4 and abs(Ihc / (1 - hc) - .1907) < 1e-3
f.save("16B-03")

beam_diagrams: tuple[tuple[str, Callable[[float], float], Callable[[float], float], float, float, tuple[str, str, str]], ...] = (
    ("16B-04", lambda t: 4 if t < 1 / 3 else -2, lambda t: 24 * t if t < 1 / 3 else 12 * (1 - t), 2.3, 1.9, ("4 kN", "−2 kN", "8 kN·m")),
    ("16B-05", lambda t: 6 - 12 * t, lambda t: 36 * t * (1 - t) , 1.55, 1.75, ("6 kN", "−6 kN", "9 kN·m")),
)
for name, sh, mo, kV, kM, labs in beam_diagrams:
    f = Fig(); x0, paper_x = 62, 214
    f.rect(x0, 20, paper_x - x0, 4, "gg", .9); pin(f, x0, 24, 6); roller(f, paper_x, 24, 6)
    if name == "16B-04":
        xp = x0 + (paper_x - x0) / 3; f.arrow(xp, 2, xp, 19, 1.6); f.text(xp + 5, 10, "*P*", 8.5, "s"); f.text(x0 - 12, 27, "*R*_A", 8.5, "e"); f.text(paper_x + 12, 27, "*R*_B", 8.5, "s"); f.text((x0 + xp) / 2, 16, "*a*", 8.5)
        f.line(xp, 26, xp, 89, .4, 2)
    else:
        load(f, x0, paper_x, 20, lambda t: 11, 15, .5); f.text(paper_x + 5, 14, "*w*", 8.5, "s"); f.line((x0 + paper_x) / 2, 26, (x0 + paper_x) / 2, 89, .4, 2)
    shade(f, x0, paper_x, 50 if name == "16B-04" else 48, sh, kV); base = 87; shade(f, x0, paper_x, base, mo, kM, "gg")
    y = 50 if name == "16B-04" else 48
    f.text(x0 - 32, y + 2, "*V*", 9); f.text(x0 - 32, base - 4, "*M*", 9); f.text(x0 - 4, y - (4 if name == "16B-04" else 6), labs[0], 7.5, "e"); f.text(paper_x + 4, y + (5 if name == "16B-04" else 9), labs[1], 7.5, "s")
    xm = x0 + (paper_x - x0) * (1 / 3 if name == "16B-04" else .5); f.text(xm + (22 if name == "16B-04" else 0), base - (3.5 if name == "16B-04" else 5), labs[2], 7.5)
    f.save(name)
assert abs(6 * 2 * 4 / 6 - 8) < 1e-9 and abs(2 * 36 / 8 - 9) < 1e-9

F = 5 / sin(radians(60)); assert abs(F - 5.77) < .01 and abs(F * cos(radians(60)) - 2.89) < .01


def truss(f: Fig, x0: float, y0: float, s: float, names: bool =True):
    """Warren truss with equal sides s: joints A, C, E at the bottom and B, D on top."""
    h = s * sin(radians(60))
    return {"A": (x0, y0), "C": (x0 + s, y0), "E": (x0 + 2 * s, y0), "B": (x0 + s / 2, y0 - h), "D": (x0 + 1.5 * s, y0 - h)}


def bar(f: Fig, p: Point, q: Point, comp: bool | int):
    if comp:
        L = hypot(q[0] - p[0], q[1] - p[1]); u, v = -(q[1] - p[1]) / L * 1.5, (q[0] - p[0]) / L * 1.5
        f.line(p[0] + u, p[1] + v, q[0] + u, q[1] + v, .9); f.line(p[0] - u, p[1] - v, q[0] - u, q[1] - v, .9)
    else:
        f.line(*p, *q, 1.2)


f = Fig()
j_value = truss(f, 22, 60, 58)
pin(f, *j_value["A"], 7); roller(f, *j_value["E"], 7)
for a_, b_, c, s, dx, dy in (("A", "B", 1, "−5.77", -5, -1), ("B", "C", 0, "5.77", -5, -1), ("C", "D", 0, "5.77", 5, -1), ("D", "E", 1, "−5.77", 5, -1), ("B", "D", 1, "−5.77", 0, -5), ("A", "C", 0, "2.89", 0, 9), ("C", "E", 0, "2.89", 0, 9)):
    p, q = j_value[a_], j_value[b_]; bar(f, p, q, c); f.text((p[0] + q[0]) / 2 + dx, (p[1] + q[1]) / 2 + dy, s, 7.3, "e" if dx < 0 else "s" if dx > 0 else "m")
for nm, p in j_value.items():
    f.circle(*p, 2.6, "w", .9); f.text(p[0] + {"A": -7, "E": 7, "B": -6, "D": 6, "C": -9}[nm], p[1] + (-3 if nm in "AEBD" else 11), nm, 8, bold=True)
f.arrow(j_value["C"][0], 63, j_value["C"][0], 84, 1.6); f.text(j_value["C"][0] + 5, 83, "10", 8, "s")
f.line(166, 6, 166, 90, .35); f.text(214, 12, "joint A", 7.5, bold=True); x, y = 196, 62; l_value = 32; paper_x, Y = x + l_value * cos(radians(60)), y - l_value * sin(radians(60)); f.arrow(paper_x, Y, x + 3 * cos(radians(60)), y - 3 * sin(radians(60)), 1.5); f.arrow(x + 3, y, x + 38, y, 1.5); f.arrow(x, y + 26, x, y + 4, 1.5); f.circle(x, y, 2.8, "w", 1); f.text(paper_x + 3, Y + 4, "5.77 pushes", 7.5, "s"); f.text(x + 30, y - 5, "2.89 pulls", 7.5, "s"); f.text(x + 5, y + 21, "support 5", 7.5, "s")
f.save("16B-06")

f = Fig()
j_value = truss(f, 26, 66, 66); cx = 26 + 66 * .66
A, matrix_b, C, d_value = j_value["A"], j_value["B"], j_value["C"], j_value["D"]
bar(f, A, matrix_b, 1)
def pt(p: Point, q: Point, t: float):
    return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
c1, c2, c3 = pt(matrix_b, d_value, .16), pt(matrix_b, C, .32), pt(A, C, .66); f.line(*A, *c3, 1.2); f.line(*matrix_b, *c1, 1.2); f.line(*matrix_b, *c2, 1.2); f.line(*c2, *C, .5, 1); f.line(*c3, *C, .5, 1); f.line(*c1, *d_value, .5, 1); f.line(cx + 1, 1, cx + 1, 76, .9, 3)
for p, q, s, dx, dy, an, l_value in ((c1, d_value, "*F*_{BD}", 3, 10, "s", 30), (c2, C, "*F*_{BC}", 6, 1, "s", 24), (c3, C, "*F*_{AC}", -6, 11, "m", 16)):
    e = pt(p, q, l_value / hypot(q[0] - p[0], q[1] - p[1])); f.arrow(*p, *e, 1.8); f.text(e[0] + dx, e[1] + dy, s, 8.5, an)
f.circle(*A, 2.6, "w", .9); f.circle(*matrix_b, 2.6, "w", .9); f.dot(*C, 2.2); f.text(C[0] + 6, C[1] - 3, "C", 8, "s", bold=True); f.text(A[0] - 6, A[1] - 3, "A", 8, bold=True); f.text(matrix_b[0] - 6, matrix_b[1] + 2, "B", 8, "e", bold=True); f.arrow(A[0], 90, A[0], 70, 1.5); f.text(A[0] + 5, 86, "5 kN", 7.5, "s")
f.text(160, 20, "moments about C:", 7.5, "s"); f.text(160, 31, "5 · 4 m + *F*_{BD} · 3.46 m = 0", 7.5, "s"); f.text(160, 43, "*F*_{BD} = −5.77 kN", 8, "s", bold=True); f.text(160, 62, "vertical forces:", 7.5, "s"); f.text(160, 73, "5 − *F*_{BC} sin 60° = 0", 7.5, "s"); f.text(160, 85, "*F*_{BC} = 5.77 kN", 8, "s", bold=True)
assert abs(5 * 4 / (4 * sin(radians(60))) - F) < 1e-9
f.save("16B-07")

# ---- 18A Stress and strain
f = Fig()
sig = 10e3 / (pi / 4 * 10 ** 2); assert abs(sig - 127.3) < .1 and abs(sig / 210e3 * 1000 - .606) < .001
f.rect(46, 12, 96, 22, "g", 1.1); f.arrow(46, 23, 16, 23, 1.6); f.arrow(142, 23, 172, 23, 1.6); f.text(22, 17, "*N*", 9); f.text(168, 17, "*N*", 9); f.line(94, 6, 94, 40, .8, 1)
f.line(136, 34, 136, 46, .5); f.line(142, 34, 142, 46, .5); f.line(46, 34, 46, 46, .5); f.arrow(46, 42, 136, 42, .6, both=True, s=3.5); f.text(91, 51, "*L*_0", 8.5, bg=False); f.text(145, 45, "Δ*L*", 8.5, "s")
f.rect(46, 62, 48, 22, "g", 1.1); f.arrow(46, 73, 16, 73, 1.6); f.text(22, 67, "*N*", 9)
for i in range(5):
    f.arrow(94, 64.2 + 4.4 * i, 116, 64.2 + 4.4 * i, .8, s=3.5)
f.text(121, 76, "σ, evenly spread over *A*", 7.5, "s"); f.ellipse(218, 23, 9, 11, "h1", 1); f.text(231, 26, "*A*", 9, "s"); f.save("18A-01")

f = Fig()
f.rect(16, 14, 74, 14, "g", 1); f.rect(16, 58, 74, 14, "g", 1); f.rect(46, 30, 78, 26, "l", 1); f.rect(58, 6, 14, 74, "h1", 1); f.line(54, 29, 76, 29, 1.6); f.line(54, 57, 76, 57, 1.6)
f.arrow(16, 21, 4, 21, 1.2, s=4); f.arrow(16, 65, 4, 65, 1.2, s=4); f.arrow(124, 43, 144, 43, 1.6); f.text(134, 38, "*P*", 9); f.text(9, 15, "½*P*", 8.5); f.text(9, 59, "½*P*", 8.5); f.text(98, 24, "two cuts", 7.5, "s"); f.text(65, 90, "τ = *P*/(2 *A*_{pin})", 7.8)
x, y, a_, d = 176, 74, 46, 14; f.rect(x, y - a_, a_, a_, None, .7, 1); f.poly([(x, y), (x + a_, y), (x + a_ + d, y - a_), (x + d, y - a_)], 1.1, 0, "g", True)
f.arrow(x + 12, y - a_ - 5, x + a_ + d - 4, y - a_ - 5, 1.2, s=4); f.arrow(x + a_ - 4, y + 5, x + 4, y + 5, 1.2, s=4); f.arrow(x - 6, y - 38, x - 6, y - 2, 1.2, s=4); f.arrow(x + a_ + 13, y - 8, x + a_ + d + 2.5, y - a_ + 4, 1.2, s=4); f.text(x + 35, y - a_ - 9, "τ", 9.5); f.text(x - 11, y - 20, "τ", 9.5, "e")
f.arc(x, y, 32, 90, 90 - degrees(atan2(d, a_)), .8); f.text(x + 12, y - 28, "γ", 9.5, "s"); f.save("18A-02")

f = Fig(WIDE)
a = f.axes(40, 14, 206, 72, (0, 100), (0, 500), "strain", "stress [MPa]", ((0, "0"), (8, "0.15%"), (22, "2%"), (66, "18%"), (92, "28%")), (0, 200, 400))
pts = [(0, 0), (8, 280), (9.5, 252)] + [(9.5 + 12.5 * t, 252 + 3 * sin(t * 25)) for t in span(0, 1, 40)] + [(22 + 44 * t, 252 + 168 * (1 - (1 - t) ** 2.4)) for t in span(0, 1, 40)][1:] + [(66 + 26 * t, 420 - 110 * t ** 2) for t in span(0, 1, 30)][1:]
for x, paper_x, fl in ((0, 8, "gg"), (66, 92, "l")):
    q = [(u, v) for u, v in pts if x <= u <= paper_x]; a.fill(q, 0, fl)
a.data(pts, 1.5); a.dots([(8, 280), (66, 420)], 2); a.f.line(a.X(92) - 3, a.Y(310) - 3, a.X(92) + 3, a.Y(310) + 3, 1.3); a.f.line(a.X(92) - 3, a.Y(310) + 3, a.X(92) + 3, a.Y(310) - 3, 1.3)
for x in (22, 66):
    a.vline(x, 1, .5, 0, 420 if x == 66 else 252)
a.text(6, 300, "*R*_e", "e", 8.5); a.text(66, 462, "*R*_m", "m", 8.5); f.text(a.X(95), a.Y(310) + 2, "break", 7.3, "s")
f.text(a.X(15.8), a.Y(186), "yielding", 6.8); f.text(a.X(44), a.Y(110), "strain hardening", 7.3); f.text(a.X(79), a.Y(110), "necking", 7.3); f.text(a.X(12), a.Y(110), "elastic", 7.3, "s"); f.arrow(a.X(11.3), a.Y(122), a.X(6), a.Y(122), .6, s=3.5)
f.text(143, 8, "low-carbon steel", 8, bold=True)
b = f.axes(300, 14, 88, 72, (0, .9), (0, 340), "strain [%]", "", (0, .2, .4, .6, .8), (0, 100, 200, 300)); f.text(344, 8, "0.2% proof stress", 8, bold=True)
def ro(s_: float):
    return 100 * (s_ / 70e3 + .002 * (s_ / 270) ** 14)
c_ = [(ro(s_), s_) for s_ in span(0, 292, 200)]; b.data([p for p in c_ if p[0] <= .9], 1.5); b.data([(.2, 0), (.2 + 270 / 700, 270)], .8, 1); b.dots([(ro(270), 270)], 2.2); b.hline(270, 2, .7, 0, ro(270)); assert abs(ro(270) - .2 - 270 / 700) < 1e-9
b.text(.03, 303, "*R*_{p0.2}", "s", 8.5); b.text(.5, 120, "slope *E*,", "s", 7.3); b.text(.5, 88, "same as start", "s", 7.3)
c = f.axes(432, 14, 98, 72, (0, 30), (0, 1300), "strain [%]", "", (0, 10, 20, 30), (0, 500, 1000)); f.text(481, 8, "materials compared", 8, bold=True)
c.data([(0, 0), (.45, 950)] + [(.45 + 9.5 * t, 950 + 200 * sin(pi * .62 * t)) for t in span(0, 1, 30)], 1.3); c.data([(0, 0), (.13, 270)] + [(.13 + 27 * t, 270 + 150 * sin(pi * .62 * t)) for t in span(0, 1, 30)], 1.3); c.data([(0, 0), (.4, 270)] + [(.4 + 11 * t, 270 + 55 * sin(pi * .55 * t)) for t in span(0, 1, 30)], 1.3, 1); c.data([(0, 0), (.6, 250)], 1.8); c.data([(0, 0), (3, 45), (6, 58), (30, 50)], 1.3, 2)
c.text(11, 1080, "hardened steel", "s", 7.2); c.text(13, 500, "low-carbon steel", "s", 7.2); c.text(12.5, 285, "aluminum", "s", 7.2); c.text(14, 112, "plastic", "s", 7.2); c.text(1.6, 130, "gray iron", "s", 7.2); f.save("18A-03")

f = Fig()
wall(f, 28, 8, 40); f.rect(28, 17, 100, 14, "l", 1); f.rect(128, 17, 16, 14, "h1", 1); f.text(78, 26.5, "heated by Δ*T*", 7.5); f.line(128, 31, 128, 42, .5); f.line(144, 31, 144, 42, .5); f.arrow(116, 38, 127, 38, .6, s=3); f.arrow(156, 38, 145, 38, .6, s=3); f.text(160, 41, "Δ*L*", 8.5, "s"); f.text(160, 27, "free: longer, no stress", 7.5, "s")
wall(f, 28, 54, 86); wall(f, 128, 54, 86, 1); f.rect(28, 63, 100, 14, "gg", 1)
f.arrow(8, 70, 21, 70, 1.5); f.arrow(148, 70, 135, 70, 1.5); f.text(14, 64, "*N*", 8.5); f.text(146, 64, "*N*", 8.5); f.text(78, 72.5, "σ = −*E* α Δ*T*", 7.5); f.text(160, 69, "blocked: no strain,", 7.5, "s"); f.text(160, 78, "high compression", 7.5, "s"); assert abs(210e3 * 12e-6 * 50 - 126) < 1e-9; f.save("18A-04")

f = Fig()
f.poly([(20, 24), (118, 24), (118, 60), (20, 60)], 0, 0, "l", True); f.line(20, 24, 118, 24, 1); f.line(20, 60, 118, 60, 1); f.ellipse(20, 42, 7, 18, "h1", 1); f.ellipse(118, 42, 7, 18, "g", 1)
f.line(20, 42, 118, 42, .4, 3); f.line(27, 42, 125, 42, .7, 1); tw = [(27 + 98 * t - 7 * (1 - cos(t * .75)) * 1, 42 - 18 * sin(t * .75)) for t in span(0, 1, 30)]; f.poly(tw, 1.3); f.line(118, 42, *tw[-1], .8); f.line(118, 42, 125, 42, .8)
f.text(129, 35, "φ", 9.5, "s"); f.arc(118, 42, 26, -42, 42, 1.2, arrow=True); f.text(148, 45, "*T*", 9, "s"); dim(f, 20, 74, 118, "*L*", False, 8.5)
for cx, d, s in ((180, 0, "solid"), (236, 11, "hollow")):
    f.circle(cx, 42, 22, "g", 1)
    if d:
        f.circle(cx, 42, d, "w", 1)
    f.line(cx - 22, 42, cx + 22, 42, .6)
    for sg in (-1, 1):
        for r in ((7, 12, 17, 22) if not d else (11, 14.7, 18.3, 22)):
            f.arrow(cx + sg * r, 42, cx + sg * r, 42 - sg * 20 * r / 22, .8, s=3)
        f.line(cx + sg * d, 42 - sg * 20 * d / 22, cx + sg * 22, 42 - sg * 20, .5, 1)
    f.text(cx, 80, s, 7.5)
assert abs(1 - .5 ** 4 - .9375) < 1e-9; f.text(208, 90, "τ grows with the radius", 7.5, ital=True); f.save("18A-05")

f = Fig()
f.line(34, 16, 128, 16, 1.1); f.line(34, 72, 128, 72, 1.1); f.ellipse(34, 44, 10, 28, "l", 1.1); f.ellipse(34, 44, 8, 25, "w", .7); f.raw('<path d="M128 16A16 28 0 0 1 128 72" fill="none" stroke="black" stroke-width="1.1"/>')
for q in (60, 0, -60):
    f.arrow(34, 44, 34 + 7 * cos(radians(q)), 44 - 20 * sin(radians(q)), .7, s=3)
f.text(18, 47, "*p*", 9, "e"); x, y = 84, 44; f.rect(x - 10, y - 10, 20, 20, "gg", 1)
for dx, dy in ((0, -1), (0, 1)):
    f.arrow(x, y + 10 * dy, x, y + 26 * dy, 1.8)
for dx in (-1, 1):
    f.arrow(x + 10 * dx, y, x + 24 * dx, y, 1.1)
f.text(x + 5, y - 17, "σ_h", 9, "s"); f.text(x + 27, y + 3, "σ_a", 9, "s"); f.text(82, 90, "stresses in the wall", 7.5, ital=True)
f.raw('<path d="M176 46A30 30 0 0 1 236 46L230 46A24 24 0 0 0 182 46Z" fill="#bbb" stroke="black" stroke-width="1"/>')
for i in range(6):
    xx = 185 + 8.4 * i; f.arrow(xx, 46, xx, 46 - max(sqrt(max(0, 24 ** 2 - (xx - 206) ** 2)) - 4, 5), .7, s=3)
for xx in (179, 233):
    f.arrow(xx, 47, xx, 68, 1.6)
f.text(173, 64, "σ_h *t*", 8.5, "e"); f.text(206, 58, "2 *r* *p*", 8.5); f.arrow(188, 63.5, 224, 63.5, .5, both=True, s=3); f.text(206, 90, "half ring: 2 σ_h *t* = 2 *r* *p*", 7.5); assert 1 * 250 / 5 == 50; f.save("18A-06")

f = Fig()
def N_(x: float, m: float, s_: float):
    return exp(-.5 * ((x - m) / s_) ** 2) / s_
for x0, s1, s2, tl in ((14, 9, 12, "small scatter"), (140, 26, 32, "large scatter")):
    a = f.axes(x0, 16, 110, 52, (100, 400), (0, .12), "", "", (200, 300), ()); f.text(x0 + 55, 10, tl, 7.5, bold=True)
    a.fill([(x, N_(x, 200, s1)) for x in span(100, 400, 150)], 0, "g"); a.curve(lambda x, *, s1 = s1: N_(x, 200, s1)); a.curve(lambda x, *, s2 = s2: N_(x, 300, s2), dash=1)
    if s1 > 20:
        a.fill([(x, min(N_(x, 200, s1), N_(x, 300, s2))) for x in span(180, 330, 100)], 0, "k"); a.text(262, .035, "failures", "m", 7.5); a.arrow(255, .032, 249, .012, w=.6, s=3)
    a.text(184 if s1 < 20 else 163, .085 if s1 < 20 else .03, "stress", "e", 7.5); a.text(312 if s1 < 20 else 330, .078 if s1 < 20 else .03, "strength", "s", 7.5)
f.text(132, 89, "stress or strength [MPa]", 7.3); f.save("18A-07")

# ---- 18B Beams
f = Fig()
f.bend(14, 30, 58, 46, 102, 30, 1, arrow=False); f.bend(14, 54, 58, 70, 102, 54, 1, arrow=False); f.line(14, 30, 14, 54, 1); f.line(102, 30, 102, 54, 1); f.bend(14, 42, 58, 58, 102, 42, .7, 3, arrow=False); curl(f, 16, 42, 14, 235, 125, 1.3); curl(f, 100, 42, 14, -55, 55, 1.3); f.text(6, 24, "*M*", 9); f.text(111, 24, "*M*", 9)
f.text(58, 28, "shorter: compression", 7.3); f.text(58, 78, "longer: tension", 7.3)
f.rect(140, 14, 26, 60, "g", 1); f.line(132, 44, 250, 44, .6, 3); f.text(153, 86, "section", 7.5)
f.poly([(212, 14), (184, 14), (240, 74), (212, 74)], 0, 0, "l", True); f.line(212, 14, 212, 74, .8)
for i in range(7):
    y = 14 + 10 * i; paper_x = 212 + 28 * (y - 44) / 30
    if abs(paper_x - 212) > 5:
        f.arrow(212, y, paper_x, y, .9, s=3.5) if y > 44 else f.arrow(paper_x, y, 212, y, .9, s=3.5)
f.line(184, 14, 240, 74, 1.1); f.text(216, 20, "−*M*/*Z*", 8, "s"); f.text(208, 73, "+*M*/*Z*", 8, "e"); f.text(251, 40.5, "neutral axis", 7.3, "e"); f.text(212, 86, "stress σ", 7.5); f.save("18B-01")

f = Fig()
H = 60; matrix_b, tf, tw_ = 46, 7, 5; A_r = 26 * H
f.rect(18, 12, 26, H, "g", 1); f.poly([(66, 72)] + [(66 + 48 * (1 - (y / 30) ** 2), 42 - y) for y in span(-30, 30, 60)] + [(66, 12)], 1.2, 0, "l", True); f.text(69, 38, "1.5 *V*/*A*", 7.5, "s"); f.line(10, 42, 126, 42, .5, 3); f.text(66, 86, "rectangle", 7.5)
x0 = 146; xm = x0 + matrix_b / 2; f.poly([(x0, 12), (x0 + matrix_b, 12), (x0 + matrix_b, 12 + tf), (xm + tw_ / 2, 12 + tf), (xm + tw_ / 2, 72 - tf), (x0 + matrix_b, 72 - tf), (x0 + matrix_b, 72), (x0, 72), (x0, 72 - tf), (xm - tw_ / 2, 72 - tf), (xm - tw_ / 2, 12 + tf), (x0, 12 + tf)], 1, 0, "g", True)
Ii = (matrix_b * H ** 3 - (matrix_b - tw_) * (H - 2 * tf) ** 3) / 12; hw = H / 2 - tf
def tau_(y: float, *, width: float = matrix_b):
    y = abs(y); Q = width * ((H / 2) ** 2 - y * y) / 2 if y >= hw else width * ((H / 2) ** 2 - hw ** 2) / 2 + tw_ * (hw ** 2 - y * y) / 2
    return Q / (Ii * (width if y >= hw - 1e-9 and y > hw - 1e-9 else tw_))
S = sum(tau_(y) * (matrix_b if abs(y) >= hw else tw_) for y in [-30 + .01 * (i + .5) for i in range(6000)]) * .01; assert abs(S - 1) < 1e-3
ys = [-30 + .05 * i for i in range(1201)]; mx = tau_(0); k = 40 / mx; x0_value = 208; f.line(x0_value, 12, x0_value, 72, .8); f.poly([(x0_value, 72)] + [(x0_value + k * tau_(y), 42 - y) for y in ys] + [(x0_value, 12)], 1.2, 0, "l", True); f.line(138, 42, 254, 42, .5, 3); f.text(x0_value + 20, 38.5, "web", 7.5); f.text(x0_value + 4, 9, "flange", 7.3, "s"); f.text(200, 86, "I-section", 7.5); f.save("18B-02")


def solve(M: Callable[[float], float], L: float =1.0, left: str ="s", right: str ="s", N: int =2000):
    """Deflection from E I y'' = M: clamped left end ("c") or zero deflection at both ends ("s")."""
    h = L / N; th, y, out = 0.0, 0.0, [0.0]; m = [M(i * h) for i in range(N + 1)]
    for i in range(N):
        y += th * h + (2 * m[i] + m[i + 1]) * h * h / 6; th += (m[i] + m[i + 1]) * h / 2; out.append(y)
    return out if left == "c" else [v - out[-1] * i / N for i, v in enumerate(out)]


f = Fig(TALL)
aa = .65; bb = 1 - aa
def R_(x: float):
    return (3 / 8, 5 / 8)
def evaluate_18b_03(x: float):
    return -(1 - x)
def evaluate_18b_03_2(x: float):
    return -(1 - x) ** 2 / 2
def evaluate_18b_03_3(x: float):
    return -1
def evaluate_18b_03_4(x: float):
    return -1 / 8 + 5 * x / 8 - x * x / 2
def evaluate_18b_03_5(x: float):
    return (4 * min(x, 1 - x) - 1) / 8
def evaluate_18b_03_6(x: float):
    return min(x, 1 - x) / 2
def evaluate_18b_03_7(x: float):
    return x * (1 - x) / 2
def evaluate_18b_03_8(x: float):
    return bb * x if x < aa else aa * (1 - x)
def evaluate_18b_03_9(x: float):
    return x
def evaluate_18b_03_10(x: float):
    return (6 * x - 6 * x * x - 1) / 12
cases = (
    ("cantilever, tip load", "c", None, "tip", evaluate_18b_03, ("*P* *L*", ""), ("*P* *L*^3", "3 *E* *I*"), 1 / 3, "at the wall"),
    ("cantilever, uniform load", "c", None, "w", evaluate_18b_03_2, ("*w* *L*^2", "2"), ("*w* *L*^4", "8 *E* *I*"), 1 / 8, "at the wall"),
    ("cantilever, end couple", "c", None, "m", evaluate_18b_03_3, ("*M*_0", ""), ("*M*_0 *L*^2", "2 *E* *I*"), 1 / 2, "everywhere"),
    ("fixed and supported", "c", "s", "w", evaluate_18b_03_4, ("*w* *L*^2", "8"), ("*w* *L*^4", "185 *E* *I*"), 1 / 184.6, "at the wall"),
    ("fixed ends, center load", "c", "c", "mid", evaluate_18b_03_5, ("*P* *L*", "8"), ("*P* *L*^3", "192 *E* *I*"), 1 / 192, "ends and middle"),
    ("simple, center load", "s", "s", "mid", evaluate_18b_03_6, ("*P* *L*", "4"), ("*P* *L*^3", "48 *E* *I*"), 1 / 48, "in the middle"),
    ("simple, uniform load", "s", "s", "w", evaluate_18b_03_7, ("*w* *L*^2", "8"), ("5 *w* *L*^4", "384 *E* *I*"), 5 / 384, "in the middle"),
    ("simple, load at *a*", "s", "s", "a", evaluate_18b_03_8, ("*P* *a* *b*", "*L*"), ("*P* *b* (*L*^2 − *b*^2)^{3/2}", "9√3 *L* *E* *I*"), bb * (1 - bb * bb) ** 1.5 / (9 * sqrt(3)), "under the load"),
    ("simple, end couple", "s", "s", "me", evaluate_18b_03_9, ("*M*_0", ""), ("*M*_0 *L*^2", "9√3 *E* *I*"), 1 / (9 * sqrt(3)), "at the couple"),
    ("fixed ends, uniform load", "c", "c", "w", evaluate_18b_03_10, ("*w* *L*^2", "12"), ("*w* *L*^4", "384 *E* *I*"), 1 / 384, "at the ends"))
for i, (nm, le, ri, ld, M, mm, dd, co, wh) in enumerate(cases):
    cw = 539 / 5; cx, cy = cw * (i % 5), 152 * (i // 5); x0, paper_x = cx + 16, cx + cw - 14; l_value = paper_x - x0; yb = cy + 44
    ds = solve(M, left=le); y_ = [(-v) for v in ds]; pk = max(abs(v) for v in ds); assert abs(pk - co) / co < .004, (nm, pk, co)
    f.text(cx + cw / 2, cy + 10, nm, 7.8, bold=True)
    if i % 5:
        f.line(cx, cy + 4, cx, cy + 140, .35)
    f.line(x0, yb, paper_x, yb, 2.4)
    f.poly([(x0 + l_value * j / 2000, yb - ds[j] / pk * 13) for j in range(0, 2001, 40)], .9, 1)
    if le == "c":
        wall(f, x0, yb - 13, yb + 15, -1, 5)
    else:
        pin(f, x0, yb + 1.2, 6)
    if ri == "c":
        wall(f, paper_x, yb - 13, yb + 15, 1, 5)
    elif ri == "s":
        roller(f, paper_x, yb + 1.2, 6)
    if ld == "w":
        load(f, x0, paper_x, yb - 2, lambda t: 11, 9, .6); f.text(cx + cw / 2, yb - 16, "*w*", 8.5)
    elif ld in ("m", "me"):
        if ld == "m":
            curl(f, paper_x - 2, yb, 11, 60, -60, 1.3)
        else:
            curl(f, paper_x - 1, yb, 12, -50, 60, 1.3)
        f.text(paper_x - 9, yb - 15, "*M*_0", 8.5)
    else:
        t = {"tip": 1, "mid": .5, "a": aa}[ld]; f.arrow(x0 + l_value * t, yb - 21, x0 + l_value * t, yb - 2, 1.5); f.text(x0 + l_value * t + (5 if t < 1 else -5), yb - 14, "*P*", 8.5, "s" if t < 1 else "e")
        if ld == "a":
            f.text(x0 + l_value * t / 2, yb - 5, "*a*", 8); f.text(x0 + l_value * (1 + t) / 2, yb - 5, "*b*", 8)
    mv = [M(q) for q in span(0, 1, 100)] + [0]; mk = 18 / (max(mv) - min(mv)); ym = cy + 74 + mk * max(mv)
    shade(f, x0, paper_x, ym, M, mk, "gg", .9)
    yy = cy + 112
    for lab, (nu, de), dy in (("*M*_{max}", mm, 0), ("δ_{max}", dd, 22)):
        w = max(len(nu.translate({ord(c): None for c in "*^_{} "})) * 3.6 + nu.count(" ") * 1.5, len(de.translate({ord(c): None for c in "*^_{} "})) * 3.9 + de.count(" ") * 1.5) + 2; xl = cx + 40
        f.text(xl - 2, yy + dy + 2.5, lab + " =", 8, "e")
        if de:
            f.text(xl + 2 + w / 2, yy + dy - 2.6, nu, 8); f.line(xl + 2, yy + dy, xl + 2 + w, yy + dy, .6); f.text(xl + 2 + w / 2, yy + dy + 7.2, de, 8)
        else:
            f.text(xl + 2, yy + dy + 2.5, nu, 8, "s")
        if dy == 0:
            f.text(cx + cw - 3, yy + 2.5, wh, 6.8, "e", ital=True)
f.line(6, 149, 533, 149, .35); f.save("18B-03")

f = Fig()
buckling_shapes: tuple[tuple[float, str, str, Callable[[float], float] | None], ...] = (
    (2, "c", "f", lambda t: 1 - cos(pi * t / 2)),
    (1, "p", "p", lambda t: sin(pi * t)),
    (.7, "c", "p", None),
    (.5, "c", "c", lambda t: (1 - cos(2 * pi * t)) / 2),
)
for i, (K, le, up, fn) in enumerate(buckling_shapes):
    x = 26 + 30 * i; y0, y1 = 72, 16
    if fn is None:
        kk = 4.4934
        def g_(t: float, *, kk: float = kk):
            return (kk * (1 - cos(kk * t)) - (kk * t - sin(kk * t)))
        mx = max(abs(g_(t)) for t in span(0, 1, 200))
        def fn_18b_04(t: float, *, mx: float = mx):
            return g_(t) / mx
        fn = fn_18b_04
    f.line(x, y0, x, y1, .5, 1); f.poly([(x + 9 * fn(t), y0 + (y1 - y0) * t) for t in span(0, 1, 60)], 1.6)
    if le == "c":
        ground(f, x - 8, y0, x + 8, 4)
    else:
        f.circle(x, y0, 2, "w", .9); ground(f, x - 8, y0 + 2, x + 8, 4)
    if up == "p":
        f.circle(x, y1, 2, "w", .9); f.line(x - 4.5, y1 - 3, x - 4.5, y1 + 3, 1); f.line(x + 4.5, y1 - 3, x + 4.5, y1 + 3, 1)
    if up == "c":
        f.line(x - 5, y1, x + 5, y1, 1.6); f.line(x - 5, y1 - 4, x - 5, y1 + 4, 1); f.line(x + 5, y1 - 4, x + 5, y1 + 4, 1)
    tx = x + 9 * fn(1); f.arrow(tx, 2, tx, 13, 1.2, s=4); f.text(x, 88, f"{K:g}", 8)
f.text(2, 88, "*K* =", 7.5, "s")
a = f.axes(164, 9, 90, 60, (0, 200), (0, 480), "slenderness λ", "σ_{cr} [MPa]", (0, 50, 100, 150, 200), (0, 200, 400))
def eu(l: float):
    return pi ** 2 * 210e3 / l ** 2
lp = pi * sqrt(210e3 / 235); a.data([(0, 235), (lp, 235)]); a.curve(eu, lp, 200); a.curve(eu, 66, lp, 1, 1); assert abs(lp - 93.9) < .1
a.text(8, 250, "yield 235", "s", 7.3); a.text(98, 330, "Euler", "s", 7.5); f.save("18B-04")

f = Fig()
wall(f, 24, 14, 62); f.rect(24, 34, 92, 6, "g", 1); ds = solve(lambda x: -(1 - x), left="c"); f.poly([(24 + 92 * j / 2000, 37 - ds[j] * 3 * 24) for j in range(0, 2001, 50)], 1, 1); f.arrow(116, 10, 116, 33, 1.6); f.text(110, 18, "*P*", 9, "e"); f.line(118, 37, 132, 37, .5); f.line(118, 61, 132, 61, .5); f.arrow(128, 37, 128, 61, .6, both=True, s=3.5); f.text(133, 52, "δ", 9.5, "s"); dim(f, 24, 74, 116, "*L*", False, 8.5)
a = f.axes(180, 9, 74, 62, (0, 1.15), (0, 1.15), "deflection δ", "load *P*", (), ()); a.fill([(0, 0), (1, 1)], 0, "g"); a.curve(lambda x: x, 0, 1); a.vline(1, 1, .7, 0, 1); a.hline(1, 1, .7, 0, 1); a.text(.96, .28, "*U* = ½ *P* δ", "e", 7.8); f.save("18B-05")

# ---- 19A Elasticity and plasticity
f = Fig()
f.rect(30, 28, 70, 34, None, .8, 1); f.rect(30, 32, 88, 26, "g", 1.1); f.arrow(30, 45, 8, 45, 1.6); f.arrow(118, 45, 140, 45, 1.6); f.text(14, 40, "σ_x", 8.5); f.text(135, 40, "σ_x", 8.5); f.arrow(88, 20, 88, 31, .7, s=3); f.arrow(88, 70, 88, 59, .7, s=3); f.text(88, 16, "thinner: ε_y = −ν ε_x", 7.5)
f.line(100, 63, 100, 78, .5); f.line(118, 59, 118, 78, .5); f.arrow(89, 74, 99, 74, .6, s=3); f.arrow(129, 74, 119, 74, .6, s=3); f.text(74, 87, "longer: ε_x = σ_x/*E*", 7.5)
for x, s in ((210, "*E*"), (232, "*G*"), (254, "ν")):
    f.text(x, 12, s, 8.5, "e")
f.line(154, 16, 256, 16, .6)
for i, (nm, E_, nu) in enumerate((("steel", 210, .3), ("copper", 125, .34), ("aluminum", 70, .33), ("glass", 70, .22), ("concrete", 30, .2), ("rubber", .01, .5))):
    G_ = E_ / (2 * (1 + nu)); y = 26 + 10.6 * i; f.text(154, y, nm, 7.4, "s"); f.text(210, y, f"{E_:g}", 7.4, "e"); f.text(232, y, f"{G_:.0f}" if G_ > 1 else f"{G_:.3f}", 7.4, "e"); f.text(254, y, f"{nu:.2f}", 7.4, "e")
f.text(256, 91, "*E* and *G* in GPa", 7, "e", ital=False); f.save("19A-01")

f = Fig()
x, y, a_, dx, dy = 88, 38, 44, 32, -20
f.poly([(x, y), (x + a_, y), (x + a_, y + a_), (x, y + a_)], 1.1, 0, "g", True); f.poly([(x, y), (x + dx, y + dy), (x + a_ + dx, y + dy), (x + a_, y)], 1.1, 0, "l", True); f.poly([(x + a_, y), (x + a_ + dx, y + dy), (x + a_ + dx, y + a_ + dy), (x + a_, y + a_)], 1.1, 0, "gg", True)
rx, ry = x + a_ + dx / 2, y + a_ / 2 + dy / 2; f.arrow(rx, ry, rx + 42, ry, 1.6); f.text(rx + 46, ry + 3, "σ_x", 9, "s"); f.arrow(rx, ry, rx, ry - 19, 1.1, s=4); f.text(rx + 19, ry - 13, "τ_{xy}", 8, "s"); f.arrow(rx, ry, rx - 12, ry + 13, 1.1, s=4); f.text(rx + 19, ry + 16, "τ_{xz}", 8, "s")
tx, ty = x + a_ / 2 + dx / 2, y + dy / 2; f.arrow(tx, ty, tx, ty - 25, 1.6); f.text(tx + 5, ty - 14, "σ_y", 9, "s")
fx, fy = x + a_ / 2, y + a_ / 2; f.arrow(fx, fy, fx - 38, fy + 25, 1.6); f.text(fx - 41, fy + 29, "σ_z", 9, "e")
ox, oy = 26, 40; f.arrow(ox, oy, ox + 20, oy, .7, s=4); f.arrow(ox, oy, ox, oy - 20, .7, s=4); f.arrow(ox, oy, ox - 12, oy + 8.2, .7, s=4); f.text(ox + 24, oy + 3, "*x*", 8.5, "s"); f.text(ox + 4, oy - 16, "*y*", 8.5, "s"); f.text(ox - 14, oy + 15, "*z*", 8.5, "e")
f.text(228, 20, "equal shear:", 7.5); f.text(228, 32, "τ_{xy} = τ_{yx}", 8); f.save("19A-02")

f = Fig(WIDE)
sx, sy, tt = 100, 20, 30; c0, R0 = (sx + sy) / 2, hypot((sx - sy) / 2, tt); s1, s2, tp = c0 + R0, c0 - R0, .5 * degrees(atan2(2 * tt, sx - sy)); assert (s1, s2) == (110, 10) and abs(tp - 18.43) < .01


def element(cx: float, cy: float, q: float, nx: float, ny: float, sh: float):
    """Stress element turned by q degrees with normal stress arrows nx, ny and shear arrow length sh."""
    h = 15; c, s_ = cos(radians(q)), sin(radians(q))
    def t_19a_03(u: float, v: float):
        return (cx + u * c - v * s_, cy - u * s_ - v * c)
    T = t_19a_03
    f.poly([T(-h, -h), T(h, -h), T(h, h), T(-h, h)], 1.1, 0, "g", True)
    for sg in (-1, 1):
        f.arrow(*T(sg * h, 0), *T(sg * (h + nx), 0), 1.6); f.arrow(*T(0, sg * h), *T(0, sg * (h + ny)), 1.6)
        if sh:
            f.arrow(*T(sg * (h + 4), -sg * sh), *T(sg * (h + 4), sg * sh), 1, s=4); f.arrow(*T(-sg * sh, sg * (h + 4)), *T(sg * sh, sg * (h + 4)), 1, s=4)
    return T


f.text(74, 9, "given stresses", 8, bold=True); element(74, 58, 0, 28, 14, 11); f.text(121, 61, "100", 8, "s"); f.text(27, 61, "100", 8, "e"); f.text(74, 25, "20", 8); f.text(74, 97, "20", 8); f.text(98, 41, "30", 8, "s")
f.text(222, 9, "principal directions", 8, bold=True); T = element(222, 58, tp, 32, 9, 0); f.line(222, 58, 276, 58, .5, 2); f.arc(222, 58, 38, 0, tp, .7, arrow=True); p_ = T(52, 0); f.text(p_[0] + 3, p_[1] + 1, "110", 8, "s", bold=True); f.text(281, 61, "θ_p = 18.4°", 7.5, "s"); p_ = T(0, 30); f.text(p_[0], p_[1] - 1, "10", 8, bold=True); f.text(222, 104, "no shear", 7.5, ital=True)
mohr_scale, cx, mohr_y = .84, 424, 55; mohr_origin = cx - c0 * mohr_scale; f.arrow(mohr_origin - 10, mohr_y, cx + 74, mohr_y, .8); f.text(cx + 78, mohr_y + 3, "σ", 9, "s"); f.arrow(mohr_origin, 6, mohr_origin, 108, .8); f.text(mohr_origin - 5, 106, "τ", 9, "e"); f.circle(cx, mohr_y, R0 * mohr_scale, None, 1.4)
def mohr_point(stress: float, shear: float) -> Point:
    return mohr_origin + stress * mohr_scale, mohr_y + shear * mohr_scale
f.line(*mohr_point(sx, tt), *mohr_point(sy, -tt), .8, 1)
for (s_, t), lab, dx, dy, an in (((sx, tt), "X (100, 30)", 6, 8, "s"), ((s1, 0), "σ_1 = 110", 5, -5, "s"), ((s2, 0), "σ_2 = 10", 4, 10, "s"), ((c0, -R0), "τ_{max} = 50", 24, 3, "s"), ((c0, 0), "60", 0, 10, "m")):
    p_ = mohr_point(s_, t); f.dot(*p_, 2.1); f.text(p_[0] + dx, p_[1] + dy, lab, 7.8, an)
p_ = mohr_point(sy, -tt); f.dot(*p_, 2.1); f.text(mohr_origin - 8, 22, "Y (20, −30)", 7.8, "e"); f.arrow(mohr_origin - 6, 20, p_[0] - 2.5, p_[1] - 1, .5, s=3); f.arc(cx, mohr_y, 24, -2 * tp, 0, .8, arrow=True); f.text(cx + 27, mohr_y + 12, "2θ_p", 7.5, "s", bg=False); f.save("19A-03")

f = Fig()
cx, cy, k = 74, 46, 31; f.arrow(cx - 46, cy, cx + 50, cy, .6); f.arrow(cx, 91, cx, 4, .6); f.text(cx + 54, cy + 3, "σ_1", 9, "s"); f.text(cx - 5, 9, "σ_2", 9, "e")
f.poly([(cx + k * (cos(t) + sin(t) / sqrt(3)), cy - k * (cos(t) - sin(t) / sqrt(3))) for t in span(0, 2 * pi, 120)], 1.3, 0, "l"); f.poly([(cx + k * u, cy - k * v) for u, v in ((1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1))], 1.1, 1, None, True)
f.line(cx, cy, cx + 28, cy + 28, .5, 2)
f.arrow(146, 72, cx + .577 * k + 2, cy + .577 * k + .5, .6, s=3.5); f.text(149, 70, "pure shear yields at", 7.5, "s"); f.text(149, 80, "0.577 σ_y (von Mises)", 7.5, "s"); f.text(149, 90, "0.5 σ_y (Tresca)", 7.5, "s")
f.text(149, 20, "solid: von Mises", 7.5, "s"); f.text(149, 31, "dashed: Tresca", 7.5, "s"); assert abs(1 / sqrt(3) - .577) < .001 and abs(1 / sqrt(3) / .5 - 1.155) < .001; f.save("19A-04")

f = Fig()
Em = 70e3
def hy(e_: float):
    return 250 + 9000 * (e_ / 100 - 250 / Em) if e_ > 100 * 250 / Em else Em * e_ / 100
a = f.graph((0, 1.8), (0, 420), "strain [%]", "stress [MPa]", (0, .5, 1, 1.5), (0, 100, 200, 300, 400)); s_ = hy(1.2); ep = 1.2 - 100 * s_ / Em; a.data([(e_, hy(e_)) for e_ in span(0, 1.2, 200)], 1.5); a.data([(e_, hy(e_)) for e_ in span(1.2, 1.75, 40)], 1.2, 1); a.data([(1.2, s_), (ep, 0)], 1.1, 1); a.dots([(1.2, s_), (100 * 250 / Em, 250)], 2.1); a.vline(1.2, 2, .7, 0, s_)
yy = a.Y(34); f.arrow(a.X(0) + 1, yy, a.X(ep), yy, .7, both=True, s=3.5); f.arrow(a.X(ep), yy, a.X(1.2), yy, .7, both=True, s=3.5); f.text(a.X(ep / 2), yy - 3, "ε_p stays", 7.5); f.text(a.X((ep + 1.2) / 2) + 5, yy - 3, "ε_e", 8.5); a.text(.4, 215, "first yield 250", "s", 7.5); a.text(1.2, s_ + 26, f"new yield {s_:.0f}", "m", 7.5); a.text(.87, 130, "slope *E*", "e", 7.5); f.save("19A-05")

f = Fig()
Kn, nn = 600, .2; a = f.graph((0, .5), (0, 560), "strain", "stress [MPa]", (0, .1, .2, .3, .4, .5), (0, 200, 400))
def eng(e_: float):
    return Kn * log(1 + e_) ** nn / (1 + e_) if e_ > 0 else 0
en = exp(nn) - 1; assert abs(eng(en) - max(eng(.0005 * i) for i in range(1, 1000))) < .01
a.curve(lambda e_: Kn * e_ ** nn if e_ > 0 else 0, count=600); a.curve(eng, 0, en, dash=1, count=600); a.curve(eng, en, .5, dash=2); a.dots([(en, eng(en)), (nn, Kn * nn ** nn)], 2.1); a.text(.3, 505, "true", "e", 7.5); a.text(.06, 250, "engineering", "s", 7.5); a.text(en + .01, eng(en) - 75, f"tensile strength {eng(en):.0f} MPa", "s", 7.5); a.text(nn + .005, Kn * nn ** nn + 28, "", "s", 7.5); f.save("19A-06")

f = Fig()
f.rect(24, 16, 96, 62, "l", 1); cx, cy, r = 72, 60, 9
def ks(q: float):
    return .5 * (2 + q ** -2 + 3 * q ** -4)
assert ks(1) == 3
for sg in (-1, 1):
    pts = [(cx + sg * (r + u), cy - 11 * ks((r + u) / r)) for u in span(0, 48 - r, 40)]; f.poly([(cx + sg * r, cy)] + pts + [(cx + sg * 48, cy)], .9, 0, "gg", True)
f.circle(cx, cy, r, "w", 1.1); f.line(24, cy - 11, 120, cy - 11, .6, 1); f.line(24, cy, 120, cy, .6)
for i in range(6):
    paper_x = 31 + 16.4 * i; f.arrow(paper_x, 16, paper_x, 5, .8, s=3.5); f.arrow(paper_x, 78, paper_x, 89, .8, s=3.5)
f.text(cx + 14, 30, "3 σ", 8, "s"); f.text(124, cy - 8, "σ", 9, "s")
a = f.axes(172, 12, 82, 58, (0, 16), (0, 10), "sharpness *a*/ρ", "*K*_t", (0, 4, 8, 12, 16), (0, 3, 6, 9)); a.curve(lambda q: 1 + 2 * sqrt(q), 0, 16); a.dots([(1, 3)], 2.1); a.text(2.4, 1.8, "round hole", "s", 7.5); f.save("19A-07")

# ---- 19B Fracture, fatigue, creep
f = Fig()
f.poly([(24, 14), (104, 14), (104, 80), (24, 80), (24, 48.5), (58, 47), (24, 45.5)], 1.1, 0, "g", True)
for i in range(6):
    paper_x = 31 + 13.2 * i; f.arrow(paper_x, 14, paper_x, 3, .9, s=3.5); f.arrow(paper_x, 80, paper_x, 91, .9, s=3.5)
f.text(110, 11, "σ", 9, "s"); f.arrow(24, 57, 58, 57, .6, both=True, s=3.5); f.line(58, 49, 58, 60, .5); f.text(41, 66, "*a*", 9)
a = f.axes(150, 9, 104, 62, (0, 10), (0, 5), "distance from the tip *r*", "stress σ_y", (), ()); a.curve(lambda r_: 2 / sqrt(r_), .02, 10, 1, 1, 600); cut = (2 / 3.1) ** 2; a.data([(0, 3.1), (2 * cut, 3.1)] + [(r_ + cut, 2 / sqrt(r_)) for r_ in span(cut, 9.5, 100)], 1.4); a.text(2.6, 3.7, "plastic zone", "s", 7.5); a.arrow(2.5, 3.8, .75, 3.2, w=.6, s=3.5); a.text(4.6, 1.5, "∼ 1/√*r*", "s", 8); f.save("19B-01")


def slab(f: Fig, x: float, y: float, w: float, h: float, tilt: float =0, fill: Fill ="g", dx: float =15, dy: float =-10):
    """Oblique prism; tilt moves the left end up."""
    A_ = [(x, y - tilt), (x + w, y), (x + w, y + h), (x, y + h - tilt)]
    f.poly([A_[0], A_[1], (A_[1][0] + dx, A_[1][1] + dy), (A_[0][0] + dx, A_[0][1] + dy)], .9, 0, "l", True); f.poly([A_[1], A_[2], (A_[2][0] + dx, A_[2][1] + dy), (A_[1][0] + dx, A_[1][1] + dy)], .9, 0, "gg", True); f.poly(A_, .9, 0, fill, True)


f = Fig()
for i, (nm, s) in enumerate((("I", "opening"), ("II", "sliding"), ("III", "tearing"))):
    x = 16 + 86 * i; w = 44
    if i == 0:
        slab(f, x, 48, w, 16, -6); slab(f, x, 32, w, 16, 6); f.arrow(x + 12, 14, x + 12, 0.5, 1.6, s=4.5); f.arrow(x + 8, 70, x + 8, 84, 1.6, s=4.5)
    elif i == 1:
        slab(f, x + 6, 48, w, 16); slab(f, x - 4, 32, w, 16); f.arrow(x + 34, 40, x + 8, 40, 1.6, s=4.5); f.arrow(x + 16, 56, x + 42, 56, 1.6, s=4.5)
    else:
        slab(f, x + 6, 44, w, 16); slab(f, x - 3, 34, w, 16); f.arrow(x + 27, 25, x + 15, 33, 1.6, s=4.5); f.arrow(x + w + 14, 53, x + w + 26, 45, 1.6, s=4.5)
    f.text(x + 28, 92 - 1, f"{nm}  {s}", 7.8, bold=True)
f.save("19B-02")

f = Fig()
def sc_(K: float, a_: float):
    return K / (1.12 * sqrt(pi * a_ / 1000))
def ac(K: float, s: float):
    return (K / (1.12 * s)) ** 2 / pi * 1000
assert abs(ac(29, 200) - 5.3) < .05 and abs(ac(100, 200) - 63.4) < .1
a = f.graph((0, 80), (0, 600), "crack length *a* [mm]", "failure stress [MPa]", (0, 20, 40, 60, 80), (0, 200, 400, 600)); a.curve(lambda q: sc_(29, q), .1, 80, 1.3, 1, 900); a.curve(lambda q: sc_(100, q), .1, 80, 1.3, 0, 900); a.hline(200, 2, .8); a.dots([(ac(29, 200), 200), (ac(100, 200), 200)], 2.2); a.text(27, 400, "tough steel, *K*_{Ic} = 100", "s", 7.5); a.text(23, 126, "strong aluminum, *K*_{Ic} = 29", "s", 7.5); a.text(7, 215, "5 mm", "s", 7.5); a.text(64, 224, "63 mm", "s", 7.5); f.save("19B-03")

f = Fig()
a = f.graph((1e3, 1e9), (50, 1000), "cycles to failure *N*_f", "stress amplitude [MPa]", None, ((50, "50"), (100, "100"), (200, "200"), (500, "500"), (1000, "1000")), logx=True, logy=True)
def st(N: float):
    return 1000 * (2 * N) ** -.09
Ne = .5 * .25 ** (-1 / .09)
def al_(N: float):
    return 700 * (2 * N) ** -.11
assert abs(st(Ne) - 250) < .01 and 2e6 < Ne < 3e6
a.curve(st, 1e3, Ne); a.data([(Ne, 250), (1e9, 250)]); a.curve(al_, 1e3, 1e9, dash=1); a.dots([(Ne, 250)], 2.1); a.text(6e6, 285, "steel: endurance limit", "s", 7.5); a.text(1.1e4, 105, "aluminum: no limit", "m", 7.5); a.text(3e5, 620, "finite life", "m", 7.5, ital=True); f.save("19B-04")

f = Fig()
Se, Sy, Su = 200, 400, 600; a = f.graph((0, 640), (0, 260), "mean stress σ_m [MPa]", "amplitude σ_a [MPa]", (0, 100, 200, 300, 400, 500, 600), (0, 100, 200)); xi = (Sy - Se) / (1 - Se / Su); a.fill([(0, Se), (xi, Sy - xi), (Sy, 0)], 0, "l")
a.data([(0, Se), (Su, 0)], 1.4); a.curve(lambda m_: Se * (1 - (m_ / Su) ** 2), 0, Su, 1.1, 1); a.data([(Sy - 260, 260), (Sy, 0)], 1, 2); assert abs(xi - 300) < 1e-9
a.dots([(150, 75)], 2.3); a.text(158, 66, "working point", "s", 7.5); a.text(50, 118, "Goodman", "s", 7.5); a.text(395, 130, "Gerber", "s", 7.5); a.text(165, 238, "yield line", "s", 7.5); a.text(6, 212, "*S*_e", "s", 8.5); f.save("19B-05")

f = Fig()
lv = ((3, 2e4, 1e5), (2.2, 3e5, 1e6), (1.6, 2e6, 1e7)); d_value = [n_ / N for _, n_, N in lv]; assert abs(sum(d_value) - .7) < 1e-9
x = 16; f.line(12, 47, 116, 47, .5)
for (am, _, _), w, c in zip(lv, (24, 33, 42), (4, 5, 6)):
    f.poly([(x + w * t, 47 - 11 * am * sin(2 * pi * c * t)) for t in span(0, 1, 40 * c)], .9); x += w
f.text(66, 91, "loads in service", 7.5)
for i, ((am, n_, N), s) in enumerate(zip(lv, ("20 000 of 100 000", "300 000 of 1 million", "2 million of 10 million"))):
    f.text(130, 18 + 11 * i, s, 7.5, "s"); f.text(254, 18 + 11 * i, f"{n_ / N:.1f}", 7.5, "e")
x = 130
for d, fl in zip(d_value + [.3], ("gg", "h1", "l", "w")):
    f.rect(x, 56, 124 * d, 14, fl, .9); x += 124 * d
f.text(130 + 124 * .35, 82, "used: *D* = 0.7", 7.5); f.text(130 + 124 * .85, 82, "left", 7.5); f.save("19B-06")

f = Fig()
a = f.graph((2, 200), (1e-11, 1e-3), "stress intensity range Δ*K* [MPa√m]", "growth [m/cycle]", ((2, "2"), (5, "5"), (10, "10"), (20, "20"), (50, "50"), (100, "100"), (200, "200")), ((1e-10, "10^{−10}"), (1e-8, "10^{−8}"), (1e-6, "10^{−6}"), (1e-4, "10^{−4}")), logx=True, logy=True)
C_, m_, Kth, Kc = 6.9e-12, 3, 5, 120
def gr(q: float):
    return C_ * q ** m_ * (1 - (Kth / q) ** 2) / (1 - q / Kc)
a.curve(gr, 5.002, 119.5, 1.4, 0, 1500); a.curve(lambda q: C_ * q ** 3, 3.2, 180, .9, 1)
a.vline(8, 2, .6); a.vline(80, 2, .6); a.text(4, 2e-4, "I threshold", "m", 7.5); a.text(25, 2e-4, "II slope *m* = 3", "m", 7.5); a.text(130, 6e-9, "III fast", "m", 7.5); f.save("19B-07")

f = Fig()
a = f.graph((0, 10), (0, 6), "time", "strain", (), ())
for tr, k_, d in ((4.4, 1.6, 1), (9.4, 1, 0)):
    a.data([(t, .35 * k_ + .75 * k_ * (1 - exp(-3 * t / tr * 2)) + 1.6 * t / tr + 2.1 * (t / tr) ** 14) for t in span(0, tr, 200)], 1.4, d); xx, yy = a.X(tr), a.Y(.35 * k_ + .75 * k_ + 3.7); f.line(xx - 3, yy - 3, xx + 3, yy + 3, 1.2); f.line(xx - 3, yy + 3, xx + 3, yy - 3, 1.2)
a.text(4.8, 5.1, "hotter or higher stress", "s", 7.5); a.vline(1.6, 2, .6, 0, 1.6); a.vline(7.9, 2, .6, 0, 3.2); f.text(a.X(.8), a.Y(0) + 9, "primary", 7.3); f.text(a.X(4.8), a.Y(0) + 9, "steady: constant rate", 7.3); f.text(a.X(8.9), a.Y(0) + 9, "tertiary", 7.3); a.text(9.2, 4.3, "rupture", "e", 7.5); f.save("19B-08")
