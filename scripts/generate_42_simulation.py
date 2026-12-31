"""Draw the finite-element and CFD figures (42A, 42B) from small worked models."""

from __future__ import annotations

from collections.abc import Callable, Iterable
from math import atan2, cos, exp, log, pi, sin, sqrt

import numpy as np
from figkit import WIDE, Fig, Point, Tick, span


def bare(f: Fig, x: float, y: float, w: float, h: float, xr: Point, yr: Point, xt: Iterable[Tick] =()):
    """Axes with a base line only (no vertical axis)."""
    a = f.axes(x, y, w, h, xr, yr, "", "", xt, (), grid=False)
    f.b.pop(); f.line(x, y + h, x + w, y + h, .8)
    return a


def wall(f: Fig, x: float, y: float, h: float, side: float =-1):
    f.rect(x if side > 0 else x - 5, y, 5, h, "h1", 0); return f.line(x, y, x, y + h, 1.3)


# ================================ 42A  Finite elements
k = [400, 200, 100]; F = 40.0
K = np.zeros((4, 4))
for e in range(3):
    K[e:e + 2, e:e + 2] += k[e] * np.array([[1, -1], [-1, 1]])
u = np.zeros(4); u[1:] = np.linalg.solve(K[1:, 1:], [0, 0, F])
assert np.allclose(u, [0, .1, .3, .7]) and abs((K @ u)[0] + F) < 1e-9
f = Fig(WIDE)
xs, hs = [22, 74, 126, 178], [30, 20, 12]
wall(f, 22, 14, 44)
for e in range(3):
    f.rect(xs[e], 36 - hs[e] / 2, 52, hs[e], ("g", "l", "w")[e], .9); f.text(xs[e] + 26, 38.5, f"{e + 1}", 8, bold=True)
for i, x in enumerate(xs):
    f.dot(x, 36, 2.3)
    f.text(x + (5 if i == 0 else 0), 64, str(i + 1), 7.5)
f.arrow(178, 36, 204, 36, 1.5); f.text(196, 30, "40 kN", 7.5)
f.text(100, 10, "stepped bar, three elements", 7.5, bold=True)
a = bare(f, 22, 72, 156, 26, (0, 3), (0, .75))
a.data(list(enumerate(u)), 1.2); a.dots(list(enumerate(u)), 1.9); f.text(26, 82, "displacement *u*", 7.2, "s"); f.text(182, 74, "0.7 mm", 7.2, "s"); f.text(100, 107, "stiffness *EA*/*L*: 400, 200, 100 kN/mm", 7.2)
# matrix
mx, my, cw, ch = 262, 19, 31, 19
f.text(mx + 2 * cw, 10, "global stiffness *K* [kN/mm]", 7.5, bold=True)
for e in range(3):
    f.rect(mx + e * cw, my + e * ch, 2 * cw, 2 * ch, ("g", "l", "w")[e], 0)
f.rect(mx + cw, my + ch, cw, ch, "h1", 0); f.rect(mx + 2 * cw, my + 2 * ch, cw, ch, "h1", 0)
for e in range(3):
    f.rect(mx + e * cw, my + e * ch, 2 * cw, 2 * ch, None, .8)
for i in range(4):
    for j in range(4):
        f.text(mx + (j + .5) * cw, my + (i + .5) * ch + 2.7, f"{K[i, j]:.0f}".replace("-", "−"), 7.5, bg=(i == j and i in (1, 2)))
f.path(f"M{mx - 3} {my - 1}h-3v{4 * ch + 2}h3M{mx + 4 * cw + 3} {my - 1}h3v{4 * ch + 2}h-3", 1)
f.line(mx - 2, my + ch / 2, mx + 4 * cw + 2, my + ch / 2, .8, 1); f.line(mx + cw / 2, my, mx + cw / 2, my + 4 * ch, .8, 1)
f.text(mx + 2 * cw, my + 4 * ch + 11, "dashed: removed, because node 1 is fixed", 7.2, ital=True)
for x, vec, w_, t_ in ((408, ("0", "*u*_2", "*u*_3", "*u*_4"), 16, "*u*"), (454, ("*R*", "0", "0", "40"), 18, "*f* [kN]")):
    f.path(f"M{x - 3} {my - 1}h-3v{4 * ch + 2}h3M{x + w_ + 3} {my - 1}h3v{4 * ch + 2}h-3", 1); f.text(x + w_ / 2, 10, t_, 7.5, bold=True)
    for i, s_ in enumerate(vec):
        f.text(x + w_ / 2, my + (i + .5) * ch + 2.7, s_, 7.8)
f.text(438, my + 2 * ch + 3, "=", 10)
f.text(486, 30, "solution", 7.5, "s", bold=True)
for i, s_ in enumerate(("*u*_2 = 0.1 mm", "*u*_3 = 0.3 mm", "*u*_4 = 0.7 mm", "*R* = −40 kN")):
    f.text(486, 44 + 14 * i, s_, 7.5, "s")
f.save("42A-01")

f = Fig()
a = f.axes(30, 7, 108, 50, (0, 1), (0, .14), "", "u", (), (0, .1), grid=False)
def ue(x: float):
    return x * (1 - x) / 2
nod = [i / 4 for i in range(5)]
Kh = 4 * (2 * np.eye(3) - np.eye(3, k=1) - np.eye(3, k=-1)); uh = np.linalg.solve(Kh, np.full(3, .25)); assert np.allclose(uh, [ue(x) for x in nod[1:4]])
a.curve(ue, dash=1, w=1); a.data(list(zip(nod, [0, *uh, 0])), 1.4); a.dots(list(zip(nod, [0, *uh, 0])), 2)
b = bare(f, 30, 68, 108, 14, (0, 1), (0, 1), ((0, "0"), (.25, ""), (.5, "*x*"), (.75, ""), (1, "*L*")))
for i in range(5):
    b.data([(max(0, nod[i] - .25), 1 if i == 0 else 0), (nod[i], 1), (min(1, nod[i] + .25), 0 if i < 4 else 1)] if 0 < i < 4 else ([(0, 1), (.25, 0)] if i == 0 else [(.75, 0), (1, 1)]), .8, 0 if i == 2 else 2)
f.text(156, 16, "dashed: exact solution", 7.5, "s"); f.text(156, 30, "solid: four linear elements,\nexact at the nodes here", 7.5, "s"); f.text(156, 56, "below: one test function\nper node (solid for the\nmiddle node)", 7.5, "s"); f.arrow(154, 70, 141, 74, .6, s=4); f.save("42A-02")

f = Fig()
shape_functions: tuple[tuple[str, tuple[Callable[[float], float], ...], tuple[int, ...]], ...] = (
    ("linear, 2 nodes", (lambda t: (1 - t) / 2, lambda t: (1 + t) / 2), (-1, 1)),
    ("quadratic, 3 nodes", (lambda t: t * (t - 1) / 2, lambda t: 1 - t * t, lambda t: t * (t + 1) / 2), (-1, 0, 1)),
)
for i, (lab, fns, nodes) in enumerate(shape_functions):
    a = f.axes(24 + 126 * i, 15, 100, 54, (-1, 1), (-.2, 1.05), "", "", ((-1, "−1"), (0, "0"), (1, "1")), ((0, "0"), (1, "1")), grid=False)
    a.hline(0, 0, .4)
    for j, g in enumerate(fns):
        a.curve(g, dash=(0, 1)[j % 2] if i == 0 else (0, 1, 3)[j]); a.dots([(nodes[j], 1)], 2)
    f.text(74 + 126 * i, 10, lab, 7.5, bold=True); f.text(74 + 126 * i, 88, "local coordinate ξ", 7.3)
for x, y, s in ((50, 23, "*N*_1"), (98, 23, "*N*_2"), (171, 25, "*N*_1"), (200, 33, "*N*_2"), (229, 25, "*N*_3")):
    f.text(x, y, s, 7.5)
f.save("42A-03")
for t in span(-1, 1, 10):
    assert abs(t * (t - 1) / 2 + 1 - t * t + t * (t + 1) / 2 - 1) < 1e-12

f = Fig()
q = 1 / sqrt(3)
def ref(s: float, t: float):
    return (48 + 28 * s, 42 - 28 * t)
P4 = np.array([(152, 74), (226, 64), (240, 14), (166, 22)], float)
def N4(s: float, t: float):
    return np.array([(1 - s) * (1 - t), (1 + s) * (1 - t), (1 + s) * (1 + t), (1 - s) * (1 + t)]) / 4
def mp(s: float, t: float) -> Point:
    x, y = N4(s, t) @ P4
    return x, y
f.poly([ref(-1, -1), ref(1, -1), ref(1, 1), ref(-1, 1)], 1.1, 0, "l", True); f.poly([tuple(p) for p in P4], 1.1, 0, "l", True)
for m_ in (ref, mp):
    f.line(*m_(0, -1), *m_(0, 1), .5, 2); f.line(*m_(-1, 0), *m_(1, 0), .5, 2)
    for s in (-1, 1):
        for t in (-1, 1):
            f.circle(*m_(s, t), 2.2, "w", .9)
            x, y = m_(s * q, t * q); f.line(x - 2.6, y - 2.6, x + 2.6, y + 2.6, 1.2); f.line(x - 2.6, y + 2.6, x + 2.6, y - 2.6, 1.2)
f.bend(82, 34, 118, 18, 154, 36, .9); f.text(118, 18, "mapping *J*", 7.5)
f.text(48, 81, "reference square, ξ, η = ±1", 7.3); f.text(200, 85, "real element", 7.3); f.text(114, 52, "× integration\npoint", 7.2); f.text(114, 72, "○ node", 7.2); f.save("42A-04")
def J(s: float, t: float):
    return abs(np.linalg.det(np.array([[-(1 - t), (1 - t), (1 + t), -(1 + t)], [-(1 - s), -(1 + s), (1 + s), (1 - s)]]) / 4 @ P4))
area = .5 * abs(sum(P4[i][0] * P4[(i + 1) % 4][1] - P4[(i + 1) % 4][0] * P4[i][1] for i in range(4)))
assert abs(sum(J(s * q, t * q) for s in (-1, 1) for t in (-1, 1)) - area) < 1e-9

f = Fig()
x0, y0, r0, Wd, Hh = 30, 78, 16, 108, 66
nr = 8
def edge(th: float):
    c, s = cos(th), sin(th)
    return min(Wd / c if c > 1e-9 else 1e9, Hh / s if s > 1e-9 else 1e9)


corner = atan2(Hh, Wd); ths = [corner * i / 5 for i in range(6)] + [corner + (pi / 2 - corner) * i / 5 for i in range(1, 6)]
gr = [(1.38 ** i - 1) / (1.38 ** nr - 1) for i in range(nr + 1)]
def pt(i: int, j: int):
    return (x0 + (r0 + (edge(ths[j]) - r0) * gr[i]) * cos(ths[j]), y0 - (r0 + (edge(ths[j]) - r0) * gr[i]) * sin(ths[j]))
for i in range(nr + 1):
    f.poly([pt(i, j) for j in range(len(ths))], .9 if i in (0, nr) else .5)
for j in range(len(ths)):
    f.line(*pt(0, j), *pt(nr, j), .9 if j in (0, len(ths) - 1) else .5)
for v in (20, 38, 56):
    f.circle(x0 - 3, y0 - v, 3, "w", .8)
f.line(x0 - 6.5, y0 - 64, x0 - 6.5, y0 - 12, .8); f.rect(x0 - 11, y0 - 64, 4.5, 52, "h1", 0)
for v in (24, 52, 80):
    f.circle(x0 + v, y0 + 3, 3, "w", .8)
f.line(x0 + 16, y0 + 6.5, x0 + 90, y0 + 6.5, .8); f.rect(x0 + 16, y0 + 6.5, 74, 4.5, "h1", 0)
for v in (6, 24, 42, 60):
    f.arrow(x0 + Wd + 1, y0 - v, x0 + Wd + 15, y0 - v, 1, s=4)
f.text(x0 + Wd + 21, y0 - 30, "σ", 9)
f.text(172, 15, "quarter model", 7.5, "s", bold=True)
f.text(172, 30, "fine mesh at the hole,\nwhere the stress changes\nquickly", 7.4, "s"); f.text(172, 62, "rollers: symmetry planes,\nfree to slide, no motion\nthrough them", 7.4, "s"); f.save("42A-05")

def Q(h: float):
    return 100 - 16 * h * h
q3, q2, q1 = Q(1), Q(.5), Q(.25); p = log((q3 - q2) / (q2 - q1)) / log(2); q0 = q1 + (q1 - q2) / (2 ** p - 1)
assert abs(p - 2) < 1e-12 and abs(q0 - 100) < 1e-12 and (q3, q2, q1) == (84, 96, 99)
f = Fig()
a = f.graph((0, 1.15), (80, 104), "element size h (coarsest mesh = 1)", "result Q", (0, .25, .5, 1), (80, 90, 100))
a.curve(Q); a.hline(100, 1, .7); a.dots([(1, 84), (.5, 96), (.25, 99)], 2.4); a.dots([(0, 100)], 2.6, "w")
a.text(.97, 82.3, "*Q*_3 = 84", "e", 7.5); a.text(.49, 92.6, "*Q*_2 = 96", "m", 7.5); a.text(.25, 95, "*Q*_1 = 99", "m", 7.5); a.text(.03, 101.3, "extrapolated *Q*_0 = 100 (dashed)", "s", 7.5); a.text(1.13, 95, "order *p* = 2", "e", 7.5, bold=True); f.save("42A-06")

f = Fig()
a = f.graph((1, 200), (0, 12), "elements along the edge, 1/h", "peak stress / nominal", ((1, "1"), (10, "10"), (100, "100")), (0, 4, 8, 12), logx=True)
def sing(n_: float):
    return 1.15 * n_ ** .4555
def fil(n_: float):
    return 2.6 - 1.45 / (1 + .06 * n_ ** 1.6)
a.curve(sing); a.dots([(n_, sing(n_)) for n_ in (2, 4, 8, 16, 32, 64, 128)], 2); a.curve(fil, dash=1); a.dots([(n_, fil(n_)) for n_ in (2, 4, 8, 16, 32, 64, 128)], 2, "w")
a.text(1.2, 10.3, "sharp corner (solid): never converges", "s", 7.5); a.text(185, .4, "real fillet (dashed): converges to 2.6", "e", 7.5)
f.path("M46 26V50H70V41H55V26", .9, fill="g"); f.path("M92 26V50H116V41H109A8 8 0 0 1 101 33V26", .9, fill="g"); f.dot(55, 41, 1.8); f.text(72, 34, "sharp", 7.2); f.text(118, 34, "fillet", 7.2)
f.save("42A-07")
lam = .5445; assert abs(sin(lam * 1.5 * pi) + lam * sin(1.5 * pi)) < 1e-3   # Williams: sin(λα) = −λ sin(α) for the 270° notch, mode I

# ================================ 42B  Fluid simulation
f = Fig()
gx, gy, cw, ch = 30, 6, 42, 26
for i in range(3):
    for j in range(3):
        f.rect(gx + i * cw, gy + j * ch, cw, ch, "g" if i == j == 1 else "w", .7)
f.rect(gx + cw, gy + ch, cw, ch, None, 1.5)
cx, cy = gx + 1.5 * cw, gy + 1.5 * ch
for dx, dy, s in ((0, 0, "P"), (-1, 0, "W"), (1, 0, "E"), (0, -1, "N"), (0, 1, "S")):
    f.dot(cx + dx * cw, cy + dy * ch, 1.7); f.text(cx + dx * cw + (7 if dy == 0 else 8), cy + dy * ch + (8 if dy == 0 else 3), s, 7.5, bold=s == "P")
fl = {"w": 6, "s": 3, "e": 5, "n": 4}; assert fl["w"] + fl["s"] == fl["e"] + fl["n"]
f.arrow(cx - cw / 2 - 10, cy - 4, cx - cw / 2 + 10, cy - 4, 1.4); f.arrow(cx + cw / 2 - 10, cy - 4, cx + cw / 2 + 10, cy - 4, 1.4); f.arrow(cx - 8, cy + ch / 2 + 8, cx - 8, cy + ch / 2 - 7, 1.4); f.arrow(cx - 8, cy - ch / 2 + 7, cx - 8, cy - ch / 2 - 8, 1.4)
for x, y, s in ((cx - cw / 2 - 7, cy - 6, "6"), (cx + cw / 2 + 7, cy - 6, "5"), (cx - 14, cy + ch / 2 + 9, "3"), (cx - 14, cy - ch / 2 - 4, "4")):
    f.text(x, y, s, 7.5)
f.text(176, 18, "steady flow, no source:", 7.5, "s", bold=True); f.text(176, 32, "in 6 + 3 = out 5 + 4", 7.5, "s"); f.text(176, 52, "What leaves P through\nthe face to E enters E:\nnothing gets lost.", 7.5, "s"); f.save("42B-01")

n_, Pe = 12, 4.0
def ex(x: float):
    return (np.exp(Pe * x) - 1) / (np.exp(Pe * n_) - 1)


def cd(up: bool):
    A, b = np.zeros((n_ + 1, n_ + 1)), np.zeros(n_ + 1); A[0, 0] = A[-1, -1] = 1; b[-1] = 1
    for i in range(1, n_):
        w_, e_ = (1 + Pe, 1) if up else (1 + Pe / 2, 1 - Pe / 2); A[i, i - 1], A[i, i + 1], A[i, i] = -w_, -e_, w_ + e_
    return np.linalg.solve(A, b)


f = Fig()
a = f.graph((5, 12), (-.45, 1.1), "cell number", "φ", (6, 8, 10, 12), (0, .5, 1), grid=False)
a.hline(0, 0, .4); a.curve(lambda x: float(ex(x)), w=1.4)
for up, d_, fi in ((True, 1, "w"), (False, 2, "k")):
    y_ = cd(up); pts = [(i, y_[i]) for i in range(5, 13)]; a.data(pts, 1, d_); a.dots(pts, 1.9, fi)
a.text(5.2, .92, "flow to the right, wall value φ = 1", "s", 7.4); a.text(10.55, .5, "upwind (white):\nsmeared, stable", "e", 7.5); a.text(5.2, .28, "exact: solid line", "s", 7.5); a.text(10.6, -.36, "central (black): oscillates", "e", 7.5); f.save("42B-02")

f = Fig()
for i, (Co, lab, res) in enumerate(((.6, "Co = 0.6", "stable"), (1.5, "Co = 1.5", "unstable"))):
    x0, y1, y0, d = 24 + 128 * i, 24, 66, 34
    f.poly([(x0 + d, y0), (x0 + 2 * d, y1), (x0 + 2 * d, y0)], 0, 0, "g", True)
    for y in (y0, y1):
        f.line(x0 - 6, y, x0 + 2 * d + 10, y, .5)
        for j in range(3):
            f.circle(x0 + j * d, y, 2.4, "w" if y == y1 else "k", .9)
    f.circle(x0 + 2 * d, y1, 3.4, "w", 1.3)
    xf = x0 + 2 * d - Co * d; f.arrow(xf, y0, x0 + 2 * d - 1.4 * (Co * d) / 42, y1 + 4, 1.4)
    f.line(xf, y0, xf, y0 + 7, .6); f.text(xf, y0 + 14, "start", 7.2)
    f.text(x0 + d, 12, lab + ": " + res, 7.5, bold=True)
f.arrow(14, 25, 14, 65, .6, both=True, s=3.5); f.text(8, 47.5, "Δ*t*", 7.5); f.arrow(25, 74, 57, 74, .6, both=True, s=3.5); f.text(41, 82, "Δ*x*", 7.5)
f.text(150, 90, "gray: data used by the upwind scheme", 7.2, ital=True); f.save("42B-03")

f = Fig()
a = f.axes(30, 5, 214, 47, (1, 2e4), (1e-9, 3), "", "energy", (), (), grid=False, logx=True, logy=True)
eta = 2e-4
def E_(kk: float):
    return (kk / 6) ** (-5 / 3) * ((kk / 6) / sqrt((kk / 6) ** 2 + .8)) ** (5 / 3 + 2) * exp(-5.2 * (((kk * eta) ** 4 + .4 ** 4) ** .25 - .4)) * 1.6
a.curve(E_); f.line(a.X(40), a.Y(E_(40) * 6), a.X(900), a.Y(E_(40) * 6 * (900 / 40) ** (-5 / 3)), .8, 1); f.text(a.X(260), a.Y(E_(260) * 22), "slope −5/3", 7.3, "s")
f.text(34, 48, "large eddies carry the energy", 7.2, "s"); f.text(136, 48, "small eddies turn it to heat", 7.2, "s")
for j, (s, cut) in enumerate((("RANS", 0), ("LES", .52), ("DNS", 1))):
    y = 56 + 11.5 * j; f.text(27, y + 7.6, s, 7.5, "e", bold=True)
    if cut: f.rect(30, y, 214 * cut, 9.5, "gg", .7)
    if cut < 1: f.rect(30 + 214 * cut, y, 214 * (1 - cut), 9.5, "w", .7)
    if cut > 0: f.text(30 + 107 * cut, y + 7.3, "calculated" if cut < 1 else "everything calculated", 7.2)
    if cut < 1: f.text(30 + 214 * cut + 107 * (1 - cut), y + 7.3, "modeled" if cut else "everything modeled", 7.2)
f.save("42B-04")

f = Fig()
a = f.graph((.5, 1000), (0, 26), "distance from the wall y^{+}", "speed u^{+}", ((1, "1"), (5, "5"), (30, "30"), (300, "300")), (0, 10, 20), logx=True)
kap, B = .41, 5.0
def rei(y: float):
    return log(1 + kap * y) / kap + 7.8 * (1 - exp(-y / 11) - y / 11 * exp(-y / 3))
f.rect(a.X(5), a.y, a.X(30) - a.X(5), a.h, "l", 0)
a.curve(rei); a.curve(lambda y: y, .5, 24, dash=1, w=.9); a.curve(lambda y: log(y) / kap + B, 6, 1000, dash=1, w=.9)
f.text((a.X(.5) + a.X(5)) / 2, 17, "viscous layer\n*u*^+ = *y*^+", 7.4); f.text((a.X(5) + a.X(30)) / 2, 17, "buffer:\navoid", 7.4); f.text(a.X(190), 50, "logarithmic layer:\nwall function", 7.4)
f.arrow(a.X(1), 52, a.X(1), 69, .9, s=4); f.text(a.X(1), 48, "resolve", 7.3); f.save("42B-05")
Re = 20 * 1.0 / 1.5e-5; cf = .026 / Re ** (1 / 7); ut = 20 * sqrt(cf / 2); y1p = 1.5e-5 / ut
assert abs(y1p - 1.8e-5) < 5e-7, y1p
print(f"flat plate: Re {Re:.3g}, cf {cf:.5f}, u_tau {ut:.3f} m/s, y(y+=1) = {y1p * 1e6:.1f} um")

m = 40; T = np.zeros(m + 2); src = 1.0; hist, val = list[float](), list[float]()
exact = max(i * (m + 1 - i) / 2 for i in range(m + 2))
A_ = 2 * np.eye(m) - np.eye(m, k=1) - np.eye(m, k=-1)
for it in range(3001):
    hist.append(float(np.linalg.norm(np.ones(m) - A_ @ T[1:-1]) / sqrt(m))); val.append(float(T.max() / exact))
    for i in range(1, m + 1):
        T[i] = .5 * (T[i - 1] + T[i + 1] + src)
i1 = next(i for i, r in enumerate(hist) if r < 1e-1); i3 = next(i for i, r in enumerate(hist) if r < 1e-3)
print(f"Gauss-Seidel: residual 1e-1 at {i1}, value {val[i1]:.3f}; 1e-3 at {i3}, value {val[i3]:.4f}")
f = Fig()
a = f.axes(36, 8, 86, 60, (0, 1500), (1e-4, 1), "iteration", "relative residual", (0, 500, 1000, 1500), ((1e-4, "10^{−4}"), (1e-2, "10^{−2}"), (1, "1")), logy=True)
a.data([(i, hist[i]) for i in range(0, 1501, 10)]); a.dots([(i1, hist[i1]), (i3, hist[i3])], 2.2)
b = f.axes(168, 8, 86, 60, (0, 1500), (0, 1.1), "iteration", "maximum / final value", (0, 500, 1000, 1500), (0, .5, 1))
b.data([(i, val[i]) for i in range(0, 1501, 10)]); b.hline(1, 1, .5); b.dots([(i1, val[i1]), (i3, val[i3])], 2.2); b.text(i1 + 70, .70, f"at 10^{{−1}}: still {100 * (1 - val[i1]):.0f}% low", "s", 7.3); b.text(1480, .45, f"at 10^{{−3}}: {100 * (1 - val[i3]):.1f}% low", "e", 7.3); f.save("42B-06")

f = Fig(WIDE)
f.box(6, 10, 78, 28, "real part,\ntest", "g", 7.5, r=4); f.box(146, 10, 88, 28, "model equations,\nloads, material", "w", 7.5); f.box(296, 10, 78, 28, "numerical result", "l", 7.5)
f.arrow(84, 20, 146, 20); f.text(115, 16, "simplify", 7.3, ital=True); f.arrow(234, 20, 296, 20); f.text(265, 16, "mesh, solve", 7.3, ital=True)
f.flow([(318, 46), (318, 57), (190, 57), (190, 38)], 1.1); f.arrow(318, 48, 318, 38, 1.1); f.text(254, 53, "Verification: solved correctly?", 7.5, bold=True); f.text(254, 67, "code test, mesh study, small residual", 7.4)
f.flow([(352, 46), (352, 86), (45, 86), (45, 38)], 1.1); f.arrow(352, 48, 352, 38, 1.1); f.text(198, 82, "Validation: are these the right equations?", 7.5, bold=True); f.text(198, 97, "compare with a test, both values with their uncertainty", 7.4)
f.line(388, 4, 388, 107, .5); f.text(398, 11, "Questions for every report", 7.8, "s", bold=True)
for i, s in enumerate(("three meshes compared?", "sum of reactions = loads, mass in = out?", "units, material, supports listed?", "peak at a sharp corner or point load?", "hand estimate of the same size?", "assumptions: steady, linear, no contact?")):
    y = 24 + 14.5 * i; f.rect(398, y - 6.5, 7, 7, "w", .8); f.text(410, y, s, 7.4, "s")
f.save("42B-07")
