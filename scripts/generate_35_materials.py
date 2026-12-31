"""Draw crystal, defect, phase-diagram and material-property figures (35A, 35B, 35C)."""

from __future__ import annotations

import random
from collections.abc import Iterable
from math import (
    asin,
    atan2,
    cos,
    degrees,
    erfc,
    exp,
    log,
    log10,
    pi,
    radians,
    sin,
    sqrt,
)

from figkit import TALL, WIDE, Axes, Fig, Fill, Point, span

NA, KB, R = 6.02214076e23, 8.617333e-5, 8.314462618
rnd = random.Random(7)
AZ, EL = radians(24), radians(15)


def proj(p: tuple[float, float, float], ox: float, oy: float, s: float):
    """Orthographic view: x towards the reader (left), y to the right, z up."""
    x, y, z = p
    return ox + s * (y * cos(AZ) - x * sin(AZ)), oy - s * (z * cos(EL) - (x * cos(AZ) + y * sin(AZ)) * sin(EL))


def depth(p: tuple[float, float, float]):
    return (p[0] * cos(AZ) + p[1] * sin(AZ)) * cos(EL) + p[2] * sin(EL)


GRAD = ('<defs><radialGradient id="ball" cx=".36" cy=".32" r=".75"><stop offset="0" stop-color="#fff"/><stop offset=".55" stop-color="#d9d9d9"/><stop offset="1" stop-color="#8f8f8f"/></radialGradient>'
        '<radialGradient id="dark" cx=".36" cy=".32" r=".75"><stop offset="0" stop-color="#eee"/><stop offset=".45" stop-color="#8a8a8a"/><stop offset="1" stop-color="#3c3c3c"/></radialGradient></defs>')


def ball(f: Fig, x: float, y: float, r: float, dark: bool =False):
    f.raw(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="url(#{"dark" if dark else "ball"})" stroke="black" stroke-width=".6"/>')


def cube(f: Fig, ox: float, oy: float, s: float, w: float =.8):
    """Cube edges; the three edges that meet at the hidden corner are dashed."""
    c = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
    for i, p in enumerate(c):
        for q in c[i + 1:]:
            if sum(abs(a - b) for a, b in zip(p, q)) == 1:
                f.line(*proj(p, ox, oy, s), *proj(q, ox, oy, s), w * (.7 if (0, 0, 0) in (p, q) else 1), 1 if (0, 0, 0) in (p, q) else 0)


def sector(f: Fig, x: float, y: float, r: float, a: float, b: float, fill: Fill ="g"):
    pts = [(x + r * cos(radians(t)), y - r * sin(radians(t))) for t in span(a, b, 30)]
    f.poly([(x, y)] + pts, .7, 0, fill, True) if b - a < 360 else f.circle(x, y, r, fill, .7)


# ---- 35A-01 The four common crystal structures.
f = Fig(TALL); f.raw(GRAD)
corners = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
faces = [(.5, .5, 0), (.5, .5, 1), (.5, 0, .5), (.5, 1, .5), (0, .5, .5), (1, .5, .5)]
C = [68, 202, 336, 470]
names = ("Simple cubic (SC)", "Body-centered cubic (BCC)", "Face-centered cubic (FCC)", "Hexagonal close-packed (HCP)")
for cx, s in zip(C, names):
    f.text(cx, 9, s, 8.3, bold=True)
for cx, extra in zip(C[:3], ([], [(.5, .5, .5)], faces)):
    s = 66; ox, oy = cx - s * (cos(AZ) - sin(AZ)) / 2, 100 - s * .35 + 8
    cube(f, ox, oy, s)
    if extra == [(.5, .5, .5)]:
        for p in corners:
            f.line(*proj(p, ox, oy, s), *proj((.5, .5, .5), ox, oy, s), .4, 2)
    for p, d in sorted([(p, False) for p in corners] + [(p, True) for p in extra], key=lambda t: depth(t[0])):
        ball(f, *proj(p, ox, oy, s), 7.2, d)
s, c = 33, 1.633 * 33
def hexp(k: float, z: float): return (cos(radians(60 * k + 12)), sin(radians(60 * k + 12)), z)
ox, oy = C[3], 92
top, bot = [hexp(k, 1.633) for k in range(6)], [hexp(k, 0) for k in range(6)]
hidden = min(range(6), key=lambda k: depth(bot[k]))
for k in range(6):
    j = (k + 1) % 6
    f.line(*proj(top[k], ox, oy, s), *proj(top[j], ox, oy, s), .8); f.line(*proj(bot[k], ox, oy, s), *proj(bot[j], ox, oy, s), .8 if hidden not in (k, j) else .5, 0 if hidden not in (k, j) else 1); f.line(*proj(bot[k], ox, oy, s), *proj(top[k], ox, oy, s), .8 if k != hidden else .5, 0 if k != hidden else 1)
mid = [(cos(radians(120 * k + 42)) / sqrt(3), sin(radians(120 * k + 42)) / sqrt(3), 1.633 / 2) for k in range(3)]
assert abs(sqrt(1 / 3 + (1.633 / 2) ** 2) - 1) < 1e-3   # middle atoms touch the layers above and below
for p, d in sorted([(p, False) for p in top + bot + [(0, 0, 0), (0, 0, 1.633)]] + [(p, True) for p in mid], key=lambda t: depth(t[0])):
    ball(f, *proj(p, ox, oy, s), 6.6, d)
f.line(14, 121, 525, 121, .4)
f.text(270, 132, "Where the atoms touch (true size, equal radius *r*)", 8, ital=True)
r, y0 = 19, 176
a = 2 * r; x = C[0]                                                 # SC: cube face
f.rect(x - a / 2, y0 - a / 2, a, a, None, .9)
for i, (sx, sy, t) in enumerate(((-1, 1, 0), (1, 1, 90), (1, -1, 180), (-1, -1, 270))):
    sector(f, x + sx * a / 2, y0 + sy * a / 2, r, t, t + 90)
f.arrow(x - a / 2, y0 + a / 2 + 6, x + a / 2, y0 + a / 2 + 6, .6, both=True, s=3); f.text(x, y0 + a / 2 + 15, "face: *a* = 2*r*", 7.5)
a = 4 * r / sqrt(3); w = a * sqrt(2); x = C[1]                      # BCC: diagonal section
f.rect(x - w / 2, y0 - a / 2, w, a, None, .9)
for sx, sy, t in ((-1, 1, 0), (1, 1, 90), (1, -1, 180), (-1, -1, 270)):
    sector(f, x + sx * w / 2, y0 + sy * a / 2, r, t, t + 90)
sector(f, x, y0, r, 0, 360, "gg"); f.line(x - w / 2, y0 + a / 2, x + w / 2, y0 - a / 2, .8, 1); assert abs(sqrt(w * w + a * a) - 4 * r) < 1e-9
f.text(x, y0 + a / 2 + 13, "diagonal section: √3 *a* = 4*r*", 7.5)
a = 4 * r / sqrt(2); x = C[2]                                       # FCC: cube face
f.rect(x - a / 2, y0 - a / 2, a, a, None, .9)
for sx, sy, t in ((-1, 1, 0), (1, 1, 90), (1, -1, 180), (-1, -1, 270)):
    sector(f, x + sx * a / 2, y0 + sy * a / 2, r, t, t + 90)
sector(f, x, y0, r, 0, 360, "gg"); f.line(x - a / 2, y0 + a / 2, x + a / 2, y0 - a / 2, .8, 1); f.text(x, y0 + a / 2 + 12, "face: √2 *a* = 4*r*", 7.5)
x, a = C[3], 2 * r                                                  # HCP: basal plane
H = [(x + a * cos(radians(60 * k)), y0 - a * sin(radians(60 * k))) for k in range(6)]
for k, (hx, hy) in enumerate(H):
    sector(f, hx, hy, r, 60 * k + 120, 60 * k + 240)
sector(f, x, y0, r, 0, 360); f.poly(H, .9, 0, None, True); f.text(x, y0 + a * .87 + 12, "layer: *a* = 2*r*, height *c* = 1.633 *a*", 7.5)
f.line(14, 229, 525, 229, .4)
def apf(Z: float, vol: float):
    return Z * 4 / 3 * pi / vol
packs = (apf(1, 8), apf(2, (4 / sqrt(3)) ** 3), apf(4, (4 / sqrt(2)) ** 3), apf(6, 6 * sqrt(3) / 4 * 4 * 1.63299 * 2))
assert all(abs(v - w) < 1e-3 for v, w in zip(packs, (.5236, .6802, .7405, .7405)))
for cx, z, cn, pk, ex, note in zip(C, ("1", "2", "4", "6"), (6, 8, 12, 12), packs, ("polonium", "iron (cold), Cr, W, Mo", "Cu, Al, Ag, Au, Ni, hot iron", "Ti, Mg, Zn, Co"), ("rare: wastes space", "strong, less ductile when cold", "most ductile metals", "few easy slip planes")):
    f.text(cx, 243, f"*Z* = {z} atom{'s' if z > '1' else ''} per cell", 7.8); f.text(cx, 255, f"{cn} nearest neighbors", 7.8); f.text(cx, 267, f"{100 * pk:.0f}% filled", 7.8, bold=True); f.text(cx, 279, ex, 7.8); f.text(cx, 291, note, 7.5, ital=True)
f.save("35A-01")
assert abs(4 * .063546 / (NA * .3615e-9 ** 3) - 8935) < 1

# ---- 35A-02 Miller planes.
f = Fig()
for i, (hkl, pl) in enumerate((("(100)", [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)]), ("(110)", [(1, 0, 0), (0, 1, 0), (0, 1, 1), (1, 0, 1)]), ("(111)", [(1, 0, 0), (0, 1, 0), (0, 0, 1)]))):
    s = 42; ox, oy = 38 + 84 * i, 56
    cube(f, ox, oy, s, .7); f.poly([proj(p, ox, oy, s) for p in pl], 1.2, 0, "h1", True)
    if i == 0:
        for p, lab, dx, dy in (((1.55, 0, 0), "*x*", -5, 4), ((0, 1.42, 0), "*y*", 5, 3), ((0, 0, 1.3), "*z*", -6, 3)):
            X, paper_y = proj(p, ox, oy, s); f.arrow(*proj((0, 0, 0), ox, oy, s), X, paper_y, .6, s=3.5); f.text(X + dx, paper_y + dy, lab, 8)
    h = [int(c) for c in hkl[1:4]]; dd = 1 / sqrt(sum(v * v for v in h))
    f.text(ox + 12, 80, hkl, 8.3, bold=True); f.text(ox + 12, 90, f"*d* = {dd:.3f} *a*" if dd < 1 else "*d* = *a*", 7.5)
f.save("35A-02")

# ---- 35A-03 Bragg reflection, drawn to scale for Cu (111).
lam, d111 = .15406, .3615 / sqrt(3); th = asin(lam / (2 * d111)); assert abs(2 * degrees(th) - 43.3) < .1
f = Fig()
D = 32; cx, y1 = 92, 42
for k in range(2):
    f.line(14, y1 + D * k, 170, y1 + D * k, .5)
    for j in range(8):
        f.circle(cx - 78 + 22.3 * j, y1 + D * k, 2.6, "gg", .6)
u = (cos(th), sin(th)); L = 74
for k in (0, 1):
    y = y1 + D * k; Lk = L + D * k * sin(th)
    f.arrow(cx - 11.1 - Lk * u[0], y - Lk * u[1], cx - 11.1, y, .9, s=4); f.arrow(cx - 11.1, y, cx - 11.1 + Lk * u[0], y - Lk * u[1], .9, s=4)
q = D * sin(th); X0 = cx - 11.1
f.line(X0 - q * u[0], y1 + D - q * u[1], X0, y1 + D, 2.6); f.line(X0, y1 + D, X0 + q * u[0], y1 + D - q * u[1], 2.6)
f.line(X0, y1, X0 - q * u[0], y1 + D - q * u[1], .6, 1); f.line(X0, y1, X0 + q * u[0], y1 + D - q * u[1], .6, 1); assert abs(2 * q / D - lam / d111) < 1e-9
f.arrow(162, y1 + 3, 162, y1 + D - 3, .7, both=True, s=3); f.text(166, y1 + D / 2 + 2.6, "*d*", 8.5, "s"); f.arc(X0, y1, 26, 180 - degrees(th), 180, .7); f.text(X0 - 33, y1 - 4.5, "*θ*", 8.5)
f.text(188, 30, "thick: extra path", 7.5, "s"); f.text(188, 41, "2*d* sin *θ* = *λ*", 8, "s", bold=False); f.text(188, 60, "all waves in step:\nbright reflection", 7.5, "s", ital=True); f.save("35A-03")

# ---- 35A-04 Point defects and vacancy fraction.
f = Fig()
for i in range(8):
    for j in range(6):
        x, y = 16 + 13 * i, 12 + 13 * j
        if (i, j) == (2, 1):
            f.circle(x, y, 5.2, None, .8, 2); continue
        if (i, j) == (5, 3):
            f.circle(x, y, 6.4, "k", 0); continue
        f.circle(x, y, 5.2, "g", .7)
f.circle(16 + 13 * 2.5, 12 + 13 * 3.5, 2.5, "k", 0)
for (x, y), s, ty in (((42 + 5, 25), "vacancy", 17), ((81 + 6, 51), "foreign atom", 47), ((48.5 + 2.5, 57.5), "in a gap", 77)):
    f.line(x, y, 124, ty - 2.5, .6); f.text(126, ty, s, 7.5, "s")
def Nv(T: float):
    return exp(-.9 / (KB * T))
assert 4e-4 < Nv(1357) < 5e-4
a = f.axes(200, 9, 54, 62, (300, 1400), (1e-16, 1), "T [K]", "", (400, 1200), [(10.0 ** k, f"10^{{−{-k}}}" if k else "1") for k in (-15, -10, -5, 0)], logy=True)
a.curve(Nv); f.text(227, 6, "*N*_v/*N*, copper", 7.3); f.save("35A-04")

# ---- 35A-05 Edge dislocation from the elastic displacement field.
nu = 1 / 3
def shift(x: float, y: float):
    t = atan2(y, x); r2 = x * x + y * y
    ux = (t + x * y / (2 * (1 - nu) * r2)) / (2 * pi) - .25
    uy = -((1 - 2 * nu) / (4 * (1 - nu)) * log(r2) + (x * x - y * y) / (4 * (1 - nu) * r2)) / (2 * pi)
    return x + ux, y + uy
S = 13.9
def at(i: float, j: float):
    x, y = shift(i, j + .5)
    return 72 + S * x, 44 - S * y
f = Fig()
up, lo = range(-4, 5), range(-4, 6)
def ok(i: float, j: float):
    return 6 < at(i, j)[0] < 138
for j in range(-3, 3):
    row = up if j >= 0 else lo
    for i in row:
        if not ok(i, j):
            continue
        if i + 1 in row and ok(i + 1, j): f.line(*at(i, j), *at(i + 1, j), .4)
        t = (i, j + 1) if j != -1 else ((i, 0) if i >= 1 else (i - 1, 0))
        if j + 1 < 3 and (t[0] in (up if t[1] >= 0 else lo)) and ok(*t): f.line(*at(i, j), *at(*t), .4)
f.poly([at(0, 0), at(0, 1), at(0, 2)], 2.4)
circ = [(-2, 1), (-2, 0), (-1, -1), (-1, -2), (0, -2), (1, -2), (2, -2), (3, -2), (3, -1), (3, 0), (3, 1), (2, 1), (1, 1), (0, 1), (-1, 1)]
f.poly([at(*c) for c in circ], 1.5, 1); f.arrow(*at(-1, 1), *at(-2, 1), 1.8, s=5)
for j in range(-3, 3):
    for i in (up if j >= 0 else lo):
        if ok(i, j): f.circle(*at(i, j), 2.7, "k" if (i == 0 and j >= 0) else "g", .6)
x, y = at(-1, 1); x2, _ = at(-2, 1); f.text((x + x2) / 2, y - 4.6, "*b*", 8.5, bold=True, bg=True)
f.text(72, 91.5, "black: extra half plane", 7.5, ital=True)
G, b = 48e9, .256e-9
a = f.axes(178, 9, 74, 62, (1e10, 1e16), (0, 400), "density [1/m^2]", "added strength [MPa]", [(1e10, "10^{10}"), (1e13, "10^{13}"), (1e16, "10^{16}")], (0, 200, 400), logx=True)
a.curve(lambda q: .3 * G * b * sqrt(q) / 1e6); f.text(182, 22, "copper", 7.5, "s"); f.text(182, 32, "soft → rolled", 7.5, "s", ital=True); f.save("35A-05")

# ==== 35B-01 Fick's laws.
f = Fig()
a = f.graph((-4, 4), (0, 1.05), "position *x*", "concentration *C*", ((0, "0"),), (), grid=False)
def cg(x: float, s: float):
    return .4 / s * exp(-x * x / (2 * s * s))
a.fill([(x, cg(x, 1.4)) for x in span(-4, 4, 100)], 0, "l")
for s, d in ((.4, 2), (.75, 1), (1.4, 0)):
    a.curve(lambda x, *, s = s: cg(x, s), dash=d)
a.text(.32, .9, "early (dotted)", "s", 7.5); a.text(.75, .43, "later (dashed)", "s", 7.5); a.text(3.2, .27, "late (solid)", "s", 7.5)
for sg in (-1, 1):
    a.arrow(sg * 1.5, .27, sg * 2.8, .27, w=1.4)
a.text(-3.9, .8, "flux *J* runs downhill:\nfrom much to little", "s", 7.5, ital=True); f.save("35B-01")

# ---- 35B-02 Diffusion coefficients (Callister data).
DATA = (("C in iron (BCC)", 6.2e-7, 80e3, 300, 1185, 0), ("C in iron (FCC)", 2.3e-5, 148e3, 1185, 1700, 0), ("Cu in Al", 6.5e-5, 136e3, 500, 930, 1), ("Fe in iron (BCC)", 2.8e-4, 251e3, 700, 1185, 2))
def Df(D0: float, Q: float, T: float):
    return D0 * exp(-Q / (R * T))
f = Fig()
a = f.graph((.6, 2.1), (1e-24, 1e-8), "1000/*T* [1/K]", "*D* [m^2/s]", (.6, 1.0, 1.4, 1.8), [(10.0 ** k, f"10^{{−{-k}}}") for k in (-24, -20, -16, -12, -8)], logy=True)
for s, D0, Q, lo_, hi, d in DATA:
    a.curve(lambda q, *, D0 = D0, Q = Q: Df(D0, Q, 1000 / q), 1000 / hi, min(2.1, 1000 / lo_), dash=d)
a.text(1.35, 3e-11, "carbon in iron: fast", "s", 7.5); a.text(2.08, 4e-21, "copper in aluminum", "e", 7.5); a.text(1.08, 4e-21, "iron in iron: slow", "e", 7.5); f.save("35B-02")

# ---- 35B-03 Carburizing.
D950 = Df(2.3e-5, 148e3, 1223.15); assert abs(D950 - 1.10e-11) < 2e-13
f = Fig()
a = f.graph((0, 3), (0, 1.1), "depth below the surface [mm]", "carbon [wt%]", (0, 1, 2, 3), (0, .2, 1))
def prof(x: float, h: float):
    return .2 + .8 * erfc(x * 1e-3 / (2 * sqrt(D950 * h * 3600)))
for h, d in ((1, 2), (4, 1), (16, 0)):
    a.curve(lambda x, *, h = h: prof(x, h), dash=d)
a.text(1.25, .62, "16 h", "s", 7.5); a.text(.67, .435, "4 h", "s", 7.5); a.text(.235, .33, "1 h", "e", 7.5); a.text(2.95, .88, "four times the time:\ntwice the depth", "e", 7.5, ital=True); a.text(2.95, .06, "original steel 0.2%", "e", 7.5); f.save("35B-03")

# ---- 35B-04 Nucleation barrier.
f = Fig()
a = f.graph((0, 2), (-1.6, 2.4), "radius, in critical radii", "energy", (0, 1, 2), ((0, "0"),), grid=False)
a.hline(0, 0, .6); a.curve(lambda r: 3 * r * r, dash=1); a.curve(lambda r: -2 * r ** 3, dash=2); a.curve(lambda r: 3 * r * r - 2 * r ** 3)
a.dots([(1, 1)], 2.4); a.vline(1, 2, .6, 0, 1); a.text(.64, 2.0, "surface cost\n~ *r*^2 (dashed)", "e", 7.5); a.text(.52, -.78, "volume gain\n~ *r*^3 (dotted)", "e", 7.5); a.text(1.1, 1.18, "barrier", "s", 7.5); a.text(.99, -.42, "dissolves", "e", 7.5); a.text(1.72, .35, "grows", "s", 7.5); f.save("35B-04")

# ---- 35B-05 Lead-tin diagram with the lever rule.
f = Fig(WIDE)
a = f.axes(40, 7, 214, 78, (0, 100), (50, 350), "tin [wt%]", "temperature [°C]", (0, 20, 40, 60, 80, 100), (100, 183, 300), grid=False)
def p_35b_05(q: Iterable[Point], *, a: Axes = a) -> list[Point]:
    return [(a.X(x), a.Y(y)) for x, y in q]
map_point = p_35b_05
liq1 = [(c, 327.5 - 144.5 * (c / 61.9) ** 1.283) for c in span(0, 61.9, 40)]; liq2 = [(c, 231.9 - 48.9 * (100 - c) / 38.1) for c in span(61.9, 100, 10)]
def sola(T: float):
    return 19.2 * (327.5 - T) / 144.5 if T > 183 else 19.2 * exp(-(183 - T) * .01688)
def solb(T: float):
    return 100 - 2.5 * ((231.9 - T) / 48.9 if T > 183 else exp(-(183 - T) * .02777))
assert abs(sola(150) - 11) < .05 and abs(solb(150) - 99) < .05
f.poly(map_point([(0, 327.5)] + [(sola(T), T) for T in span(327, 183, 20)] + [(sola(T), T) for T in span(183, 50, 30)] + [(0, 50)]), 0, 0, "l", True)
f.poly(map_point(liq1 + liq2), 1.3); f.poly(map_point([(sola(T), T) for T in span(327.5, 183, 20)] + [(sola(T), T) for T in span(183, 50, 30)]), 1.1); f.poly(map_point([(solb(T), T) for T in span(231.9, 50, 40)]), 1.1); f.line(a.X(19.2), a.Y(183), a.X(97.5), a.Y(183), 1.1)
a.text(3.5, 175, "α", "s", 9); a.text(70, 298, "liquid", "m", 8); a.text(20.5, 200, "α + liquid", "s", 7.5); a.text(72, 90, "α + β", "m", 8); a.text(70, 246, "eutectic: 61.9%", "m", 7.5); f.line(a.X(65), a.Y(241), a.X(62.3), a.Y(190), .5);  a.dots([(61.9, 183)], 2.2)
a.vline(40, 2, .8); f.line(a.X(11), a.Y(150), a.X(99), a.Y(150), 1.8); a.dots([(11, 150), (99, 150)], 2.4); a.dots([(40, 150)], 2.6, "w"); a.text(41.5, 320, "alloy *C*_0", "s", 7.5)
fa = (99 - 40) / (99 - 11); assert abs(fa - .670) < .001
xa, xb, x0 = 296, 390, 296 + 94 * (40 - 11) / 88
f.text(343, 12, "lever at 150 °C", 8, bold=True); f.line(xa, 46, xb, 46, 2); f.poly([(x0, 47), (x0 - 6, 57), (x0 + 6, 57)], .9, 0, "w", True)
f.box(xa - 12, 46 - 18, 24, 17, "67%", "gg", 7.5); f.box(xb - 9, 46 - 11, 18, 10, "33%", "w", 7)
f.text(xa, 25, "α", 8.5); f.text(xb, 32, "β", 8.5); f.arrow(xa, 66, x0, 66, .6, both=True, s=3); f.arrow(x0, 66, xb, 66, .6, both=True, s=3); f.text((xa + x0) / 2, 75, "29", 7.5); f.text((x0 + xb) / 2, 75, "59", 7.5)
f.text(343, 88, "the longer arm belongs to the smaller share:\nα = 59/88 = 67%, β = 29/88 = 33%", 7.5); f.text(xa, 57, "11%", 7); f.text(xb, 57, "99%", 7)
f.line(425, 5, 425, 107, .5); f.text(482, 12, "cooling the alloy with 40% tin", 7.8, bold=True)
grains = ((-7, -5, 5.2), (6, 3, 5.6), (-5, 8, 4), (8, -8, 3.6))
for k, (cx, T, s) in enumerate(((446, "300 °C", "liquid"), (482, "200 °C", "α grains\nin liquid"), (518, "150 °C", "α + layers\nof α and β"))):
    f.circle(cx, 40, 16.5, "w" if k == 0 else "l" if k == 1 else "w", 1)
    if k == 2:
        for t in range(-5, 6):
            h = sqrt(16.5 ** 2 - (t * 2.9) ** 2) - .5; f.line(cx + t * 2.9, 40 - h, cx + t * 2.9, 40 + h, 1)
    if k:
        for gx, gy, gr in grains:
            f.circle(cx + gx, 40 + gy, gr + (.6 if k == 2 else 0), "gg", .8)
    f.text(cx, 68, T, 7.5, bold=True); f.text(cx, 79, s, 7.2)
f.arrow(436, 97, 528, 97, .7); f.text(482, 106, "slow cooling", 7.5, ital=True); f.save("35B-05")

# ---- 35B-06 Iron-carbon diagram.
f = Fig()
a = f.graph((0, 6.7), (500, 1600), "carbon [wt%]", "temperature [°C]", (0, .76, 2.14, 4.3, 6.7), (727, 1147, 1538), grid=False)
def p_35b_06(q: Iterable[Point], *, a: Axes = a) -> list[Point]:
    return [(a.X(x), a.Y(y)) for x, y in q]
map_point = p_35b_06
f.rect(a.X(0), a.y, a.X(2.14) - a.X(0), a.h, "l", 0)
gam = [(0, 912), (.35, 795), (.76, 727), (1.3, 890), (2.14, 1147), (1.0, 1370), (.17, 1495), (0, 1394)]
f.poly(map_point(gam), 0, 0, "gg", True); f.poly(map_point([(0, 912), (.35, 795), (.76, 727), (1.3, 890), (2.14, 1147), (1.0, 1370), (.17, 1495)]), 1.1)
f.poly(map_point([(0, 1538), (1.5, 1430), (3, 1290), (4.3, 1147), (6.7, 1340)]), 1.1); f.poly(map_point([(0, 1538), (.17, 1495)]), 1.1); f.line(a.X(2.14), a.Y(1147), a.X(6.7), a.Y(1147), 1.1); f.line(a.X(.02), a.Y(727), a.X(6.7), a.Y(727), 1.1); f.line(a.X(.76), a.Y(500), a.X(.76), a.Y(727), .6, 1); f.line(a.X(2.14), a.Y(500), a.X(2.14), a.Y(1147), .6, 1)
a.text(.86, 1050, "γ", "m", 9.5, bold=True); a.text(4.3, 1430, "liquid", "m", 7.5); a.text(2.32, 1184, "γ + liquid", "s", 7); a.text(4.4, 900, "γ + cementite Fe_3C", "m", 7.5); a.text(1.45, 610, "steel", "m", 7.5, bold=True); a.text(4.4, 610, "cast iron", "m", 7.5, bold=True); a.dots([(.76, 727), (4.3, 1147)], 2)
f.save("35B-06"); assert abs((.45 - .022) / (.76 - .022) - .58) < .001

# ---- 35B-07 Time-temperature-transformation curve from a nucleation-and-growth estimate.
Te, Tn = 1000.0, 823.0; Qa = 3 * R * Tn ** 2 / (Te - Tn)
def core(T: float):
    return 1 / ((Te - T) ** 3 * exp(-Qa / (R * T)))
def t0(T: float):
    return core(T) / core(Tn)
f = Fig()
a = f.graph((.1, 1e4), (0, 800), "time [s]", "temperature [°C]", [(.1, "0.1"), (1, "1"), (10, "10"), (100, "100"), (1000, "1000"), (1e4, "10^4")], (0, 215, 550, 727), logx=True, grid=False)
cs = [(m * t0(T + 273.15), T) for m in (1,) for T in span(705, 260, 90)]
for m, d in ((1, 0), (12, 0)):
    a.f.poly([(a.X(m * t0(T + 273.15)), a.Y(T)) for T in span(712, 250, 120) if .1 <= m * t0(T + 273.15) <= 1e4], 1.2)
f.poly([(a.X(t0(T + 273.15)), a.Y(T)) for T in span(690, 280, 80)] + [(a.X(12 * t0(T + 273.15)), a.Y(T)) for T in span(280, 690, 80)], 0, 0, "g", True)
a.hline(727, 1, .6); a.hline(215, 1, .6)
def cool(t: float, tau: float):
    return 25 + 725 * exp(-t / tau)
for tau, d, lo_t in ((.45, 0, 0), (400, 1, 0)):
    a.curve(lambda t, *, tau = tau: cool(t, tau), .1, 1e4 if tau > 1 else 6, w=1.4, dash=d)
a.text(3.7, 532, "pearlite", "m", 7.5); a.text(6.4, 48, "fast (solid): hard martensite", "s", 7.5); a.text(.8, 535, "nose", "e", 7.5, ital=True); a.text(7000, 640, "slow (dashed):\nsoft pearlite", "e", 7.5); a.text(1.6, 143, "martensite forms below 215 °C", "s", 7.5); a.text(.12, 645, "austenite", "s", 7.5)
f.save("35B-07")

# ==== 35C-01 Stress-strain comparison.
f = Fig()
a = f.graph((0, 30), (0, 1150), "strain [%]", "stress [MPa]", (0, 10, 20, 30), (0, 500, 1000))
def duct(E: float, sy: float, su: float, eu: float, ef: float, sf: float):
    """Elastic line, hardening to strength su at eu, then necking to failure at ef."""
    e0 = 100 * sy / E
    return [(0, 0), (e0, sy)] + [(e0 + (eu - e0) * q, sy + (su - sy) * sin(q * pi / 2) ** .8) for q in span(.02, 1, 40)] + [(eu + (ef - eu) * q, su - (su - sf) * q ** 1.8) for q in span(.02, 1, 30)]
crv = {"cer": [(0, 0), (.085, 320)], "hss": duct(210e3, 900, 1050, 6, 12, 820), "al": duct(70e3, 275, 310, 8, 13, 260), "pe": duct(1500, 45, 48, 6, 30, 38)}
a.data(crv["cer"], 2.6); a.data(crv["hss"]); a.data(crv["al"], dash=1); a.data(crv["pe"], dash=2)
a.data([(0, 0), (.12, 260), (.13, 240), (2, 240)] + [(2 + 16 * q, 240 + 170 * sin(q * pi / 2) ** .9) for q in span(.02, 1, 40)] + [(18 + 10 * q, 410 - 90 * q ** 1.8) for q in span(.02, 1, 20)])
for k, v in crv.items():
    f.text(a.X(v[-1][0]), a.Y(v[-1][1]) + 2.6, "×", 9)
f.text(a.X(28), a.Y(320) + 2.6, "×", 9)
a.text(12, 930, "high-strength steel", "s", 7.5); a.text(18, 455, "mild steel", "m", 7.5); a.text(13.6, 215, "aluminum (dashed)", "s", 7.5); a.text(29.8, 80, "plastic (dotted)", "e", 7.5); a.text(1.1, 480, "ceramic: stiff, brittle", "s", 7.5); f.line(a.X(1), a.Y(470), a.X(.2), a.Y(340), .5); f.save("35C-01")

# ---- 35C-02 Hall-Petch.
f = Fig()
hx = 14
V: dict[tuple[int, int], Point] = {}
def vert(k: tuple[int, int]):
    if k not in V: V[k] = (rnd.uniform(-3, 3), rnd.uniform(-3, 3))
    return V[k]
for q in range(4):
    for r_ in range(3):
        cx, cy = 22 + 1.5 * hx * q, 20 + sqrt(3) * hx * (r_ + .5 * (q % 2)); pts = list[Point]()
        for k in range(6):
            x, y = cx + hx * cos(pi / 3 * k), cy + hx * sin(pi / 3 * k); d = vert((round(x), round(y))); pts.append((x + d[0], y + d[1]))
        if cy > 74: continue
        f.poly(pts, 1.1, 0, "w", True); t = rnd.uniform(0, pi); nx, ny = -sin(t), cos(t)
        for o in (-8, -4, 0, 4, 8):
            hits: list[Point] = []
            for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
                d1, d2 = (x1 - cx) * nx + (y1 - cy) * ny - o, (x2 - cx) * nx + (y2 - cy) * ny - o
                if d1 * d2 < 0:
                    s = d1 / (d1 - d2); hits.append((x1 + s * (x2 - x1), y1 + s * (y2 - y1)))
            if len(hits) == 2:
                (x1, y1), (x2, y2) = hits; f.line(x1 + .12 * (x2 - x1), y1 + .12 * (y2 - y1), x2 - .12 * (x2 - x1), y2 - .12 * (y2 - y1), .45)
f.text(52, 92, "slip stops at every border", 7.5, ital=True)
a = f.axes(148, 9, 104, 60, (0, 500), (0, 480), "1/√*d* [1/√m]", "yield stress [MPa]", (0, 200, 400), (0, 200, 400))
def hp(q: float):
    return 70 + .74 * q
a.curve(hp); a.dots([(1 / sqrt(1e-4), hp(100)), (1 / sqrt(1e-5), hp(316.2))], 2); a.text(118, 100, "100 µm", "s", 7.5); a.text(330, 250, "10 µm", "s", 7.5); a.text(20, 425, "mild steel", "s", 7.5); assert abs(hp(316.2) - 304) < 1
f.save("35C-02")

# ---- 35C-03 Material selection chart.
f = Fig(WIDE)
a = f.axes(40, 15, 300, 71, (80, 22000), (.01, 1500), "density [kg/m^3]", "stiffness *E* [GPa]", [(100, "100"), (300, "300"), (1000, "1000"), (3000, "3000"), (10000, "10 000")], [(.01, "0.01"), (.1, "0.1"), (1, "1"), (10, "10"), (100, "100"), (1000, "1000")], logx=True, logy=True)
top = {"carbon-fiber": 170, "aluminum": 212, "ceramics": 248, "titanium": 282, "steel": 312}
def clip(pts: Iterable[Point]) -> list[Point]:
    return [(x, y) for x, y in pts if .01 <= y <= 1500]
g1, g2 = 210 / 7850, sqrt(210) / 7850
a.data(clip([(x, g1 * x) for x in [10 ** t for t in span(log10(80), log10(22000), 60)]]), .7, 1); a.data(clip([(x, (g2 * x) ** 2) for x in [10 ** t for t in span(log10(80), log10(22000), 60)]]), .7, 2)
for lab, r1, r2, e1, e2, dx, dy, an, fl in (("foams", 90, 300, .012, .3, 0, 2.5, "m", "w"), ("rubber", 900, 1300, .011, .06, 14, 2, "s", "w"), ("plastics", 900, 1450, .8, 4, 14, 3, "s", "l"), ("wood", 350, 800, 7, 18, 0, -9, "m", "g"), ("glass-fiber", 1750, 2050, 15, 45, 20, 17, "s", "l"), ("carbon-fiber", 1500, 1650, 70, 190, -7, 1, "e", "gg"), ("aluminum", 2600, 2900, 68, 82, 0, 0, "m", "gg"), ("titanium", 4400, 4800, 100, 120, 0, 0, "m", "gg"), ("steel", 7700, 8100, 190, 215, 0, 0, "m", "k"), ("ceramics", 3100, 4000, 300, 480, -9, -1, "e", "l"), ("solder", 7300, 8600, 35, 55, 0, 12, "m", "w"), ("copper", 8500, 9000, 105, 130, 6, 5, "s", "gg")):
    x, y = (a.X(r1) + a.X(r2)) / 2, (a.Y(e1) + a.Y(e2)) / 2
    f.ellipse(x, y, max(2.4, (a.X(r2) - a.X(r1)) / 2), max(2.4, (a.Y(e1) - a.Y(e2)) / 2), fl, .8)
    if lab in top:
        f.text(top[lab], 7.5, lab, 7.2); f.line(top[lab], 9.5, x, y - 3, .5)
    else:
        f.text(x + dx, y + dy, lab, 7.2, an)
    if lab == "glass-fiber":
        f.line(x + 5, y + 3, x + 19, y + 13, .5)
f.text(462, 10, "mass of a beam with equal stiffness", 8, bold=True); f.text(462, 20, "solid square section, steel = 1", 7.5, ital=True)
mats = (("steel", 7850, 210), ("titanium", 4430, 114), ("aluminum", 2700, 70), ("wood, along grain", 500, 10), ("carbon-fiber, one way", 1550, 135))
for i, (s, rho, E) in enumerate(mats):
    m = (rho / sqrt(E)) / (7850 / sqrt(210)); y = 28 + 15.5 * i
    f.text(438, y + 7.5, s, 7.5, "e"); f.rect(442, y, 70 * m, 10, "gg" if i else "k", .8); f.text(446 + 70 * m, y + 7.5, f"{m:.2f}" if i else "1", 7.5, "s")
f.save("35C-03")

# ---- 35C-04 Fiber composite.
f = Fig(); Ef, Em = 72.0, 3.5
for x, ang, s in ((34, 0, "along"), (98, 90, "across")):
    f.rect(x - 22, 24, 44, 36, "l", .9)
    for k in range(5):
        if ang == 0: f.rect(x - 22, 27.5 + 7 * k, 44, 2.6, "gg", .5)
        else: f.rect(x - 18.5 + 8.6 * k, 24, 2.6, 36, "gg", .5)
    f.arrow(x - 22, 42, x - 31, 42, 1.1, s=4); f.arrow(x + 22, 42, x + 31, 42, 1.1, s=4); f.text(x, 74, s, 7.5)
f.text(66, 88, "load and fiber direction", 7.5, ital=True)
a = f.axes(166, 9, 86, 62, (0, .7), (0, 55), "fiber share *v*_f", "stiffness [GPa]", (0, .3, .6), (0, 25, 50)); a.curve(lambda v: v * Ef + (1 - v) * Em); a.curve(lambda v: 1 / (v / Ef + (1 - v) / Em), dash=1); a.text(.03, 34, "along", "s", 7.5); a.text(.68, 14.5, "across (dashed)", "e", 7.5); f.save("35C-04")

# ---- 35C-05 Fatigue.
f = Fig()
a = f.graph((1e3, 1e9), (0, 500), "cycles to failure *N*_f", "stress amplitude [MPa]", [(10.0 ** k, f"10^{k}") for k in (3, 5, 7, 9)], (0, 230, 500), logx=True)
def st_35c_05(N: float):
    return 850 * (2 * N) ** -.09
def al_35c_05(N: float):
    return 1100 * (2 * N) ** -.124
st, al = st_35c_05, al_35c_05
a.curve(lambda N: max(st(N), st(1e6))); a.curve(al, dash=1); a.dots([(1e6, st(1e6))], 2); assert abs(st(1e6) - 230) < 2
a.text(3e6, 262, "steel: endurance limit", "s", 7.5); a.text(1.6e3, 110, "aluminum: no limit (dashed)", "s", 7.5); a.text(5e4, 420, "finite life", "s", 7.5, ital=True); f.save("35C-05")

# ---- 35C-06 Creep.
f = Fig()
a = f.graph((0, 10), (0, 5.4), "time", "strain", (), (), grid=False)
def cr(t: float):
    return .5 + .75 * (1 - exp(-2.2 * t)) + .2 * t + .0115 * exp(.69 * t)
a.curve(cr, 0, 7.5, w=1.4); f.text(a.X(7.5), a.Y(cr(7.5)) + 3, "×", 11); a.curve(lambda t: .3 + .4 * (1 - exp(-1.6 * t)) + .06 * t, dash=1)
for x in (1.6, 5.4):
    a.vline(x, 2, .6, 0, 4.3)
a.text(.8, 4.5, "1 slows", "m", 7.5); a.text(3.5, 4.5, "2 steady rate", "m", 7.5); a.text(6.25, 4.5, "3 faster", "m", 7.5); a.text(9.9, .42, "cooler or less stress (dashed)", "e", 7.5); a.text(7.8, cr(7.5) - .1, "fracture", "s", 7.5)
f.save("35C-06")

# ---- 35C-07 Band gaps.
f = Fig()
def y_35c_07(e: float):
    return 66 - 8.2 * e
paper_y = y_35c_07
f.text(12, 42, "energy [eV]", 7.3, rot=-90)
for e in (0, 2, 4, 6):
    f.text(28, paper_y(e) + 2.5, e, 7, "e"); f.line(30, paper_y(e), 33, paper_y(e), .6)
f.line(33, 78, 33, 10, .8)
for i, (s, g) in enumerate((("copper", 0), ("Ge", .66), ("Si", 1.12), ("GaAs", 1.42), ("SiC", 3.26), ("GaN", 3.4), ("diamond", 5.5))):
    x = 42 + 31 * i
    f.rect(x, paper_y(0), 23, 12, "gg", .8); f.rect(x, 10, 23, paper_y(g) - 10, "w", .8)
    if g:
        f.text(x + 11.5, paper_y(g) - 3 if paper_y(g) - 10 > 11 else paper_y(g) + 9, g, 7)
    else:
        f.rect(x, 48, 23, 30, "gg", .8); f.text(x + 11.5, 34, "half\nfull", 7)
    if g > 3:
        f.arrow(x + 11.5, paper_y(0), x + 11.5, paper_y(g) + (11 if g > 5 else 0), .6, both=True, s=3)
    f.text(x + 11.5, 88, s, 7.5)
f.save("35C-07")
