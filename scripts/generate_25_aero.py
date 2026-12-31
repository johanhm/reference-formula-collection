"""Draw the compressible flow and aerodynamics figures 25A and 25B."""

from __future__ import annotations

from cmath import exp as cexp
from collections.abc import Callable
from math import (
    asin,
    atan,
    cos,
    degrees,
    log10,
    pi,
    radians,
    sin,
    sqrt,
    tan,
)

from figkit import WIDE, Fig, Point, span

G, R = 1.4, 287.0
def tr(M: float):
    return 1 / (1 + .2 * M * M)                                   # T/T0
def pr(M: float):
    return tr(M) ** 3.5                                           # p/p0
def rr(M: float):
    return tr(M) ** 2.5                                           # rho/rho0
def area(M: float):
    return ((2 + .4 * M * M) / 2.4) ** 3 / M                    # A/A*


def bisect(fn: Callable[[float], float], lo: float, hi: float):
    a = fn(lo)
    for _ in range(80):
        m = (lo + hi) / 2
        if (fn(m) > 0) == (a > 0):
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def mach(A: float, sup: float):
    return 1.0 if A <= 1.000001 else bisect(lambda M: area(M) - A, 1, 20) if sup else bisect(lambda M: area(M) - A, .01, 1)
assert abs(area(3) - 4.2346) < .001 and abs(pr(1) - .5283) < .0002

# ---- 25A
f = Fig()
a = f.axes(34, 9, 108, 63, (-100, 1000), (200, 750), "air temperature [°C]", "speed of sound [m/s]", (0, 500, 1000), (200, 400, 600))
def s_(t: float):
    return sqrt(G * R * (t + 273.15))
a.curve(s_); a.dots([(20, s_(20))], 2); a.text(60, 320, "20 °C: 343 m/s"); assert abs(s_(20) - 343.2) < .2
for i, (m, t) in enumerate((("Ma < 0.3", "nearly incompressible"), ("0.3 to 0.8", "subsonic"), ("0.8 to 1.2", "transonic: mixed"), ("1.2 to 5", "supersonic: shocks"), ("> 5", "hypersonic: very hot"))):
    y = 10 + 15 * i; f.rect(153, y, 38, 13, ("w", "l", "g", "gg", "#999")[i], .7); f.text(172, y + 9, m, 7); f.text(194, y + 9, t, 7, "s")
f.save("25A-01")

f = Fig()
for x, m_value, d, s in ((36, .5, 6.0, "Ma = 0.5"), (102, 1, 5.6, "Ma = 1"), (182, 2, 4.6, "Ma = 2")):
    for k in range(1, 6):
        f.circle(x + k * d * m_value, 42, k * d, None, .7)
    f.arrow(x, 42, x - (12 if m_value > 1 else 9), 42, 1.2, s=4); f.dot(x, 42, 2.4); f.text(x + (2.5 * d if m_value == .5 else 5 * d * m_value * .55), 91, s, 8, bold=True)
    if m_value == 1:
        f.line(x, 10, x, 74, 1.4)
    if m_value == 2:
        mu = asin(1 / m_value)
        for sg in (-1, 1):
            f.line(x, 42, x + 40 * cos(mu) * 1.32, 42 + sg * 40 * sin(mu) * 1.32, 1.5)
        f.line(x, 42, x + 74, 42, .4, 3); f.arc(x, 42, 19, 0, 30, .7); f.text(x + 23, 39, "μ", 8.5, "s", bg=True)
f.save("25A-02")

f = Fig(WIDE)
xt, Ain, Aex = .35, 3.0, area(3)
def A(x: float):
    return 1 + (Ain - 1) * (cos(pi * x / xt) + 1) / 2 if x < xt else 1 + (Aex - 1) * (1 - cos(pi * (x - xt) / (1 - xt))) / 2
def X(x: float):
    return 44 + 290 * x
u = 8.2
up, dn = [(X(x), 21 - u * sqrt(A(x))) for x in span(0, 1, 120)], [(X(x), 21 + u * sqrt(A(x))) for x in span(0, 1, 120)]
f.poly(up + dn[::-1], 0, 0, "l", True); f.poly(up, 1.6); f.poly(dn, 1.6); f.arrow(48, 21, 64, 21, 1.1); f.arrow(200, 21, 226, 21, 1.1); f.arrow(268, 21, 326, 21, 1.1); f.text(92, 24, "Ma < 1", 7.5); f.text(247, 24, "Ma > 1", 7.5); f.text(X(xt), 7, "throat *A*^∗", 7.5); f.text(40, 24, "*p*_0, *T*_0", 8, "e")
a = f.axes(44, 44, 290, 46, (0, 1), (0, 3), "position along the nozzle", "Mach number", (), (0, 1, 2, 3))
sol = [(x, mach(A(x), x > xt)) for x in span(0, 1, 160)]
f.line(X(xt), 32, X(xt), 90, .5, 2); a.data(sol, 1.6); a.data([(x, 3 * pr(m)) for x, m in sol], 1.2, 1); a.data([(x, 3 * tr(m)) for x, m in sol], 1.2, 2)
for v in (0, .5, 1):
    f.text(338, a.Y(3 * v) + 2.4, f"{v:g}", 7, "s")
f.line(334, 44, 334, 90, .8); f.text(357, 67, "*p*/*p*_0, *T*/*T*_0", 7.5, rot=-90); a.text(.86, 2.42, "Ma", "m", 7.5); a.text(.15, 1.9, "*p*/*p*_0 (dashed)", "m", 7.5); a.text(.7, 1.62, "*T*/*T*_0 (dotted)", "s", 7.5); a.dots([(xt, 1)], 2)
a = f.axes(408, 8, 122, 76, (0, 3), (0, 5), "Mach number", "area ratio A/A^∗", (0, 1, 2, 3), (0, 1, 2, 3, 4, 5)); a.curve(area, .11, 3, 1.4); a.dots([(1, 1)], 2); a.text(.55, 3.9, "two solutions for\nevery area:"); a.text(.55, 2.35, "subsonic", "s", 7, ital=True); a.text(1.75, 1.0, "supersonic", "s", 7, ital=True)
f.save("25A-03")

f = Fig()
a = f.graph((0, 3), (0, 1), "Mach number", "ratio to total state", (0, .3, 1, 2, 3), (0, .5, 1)); f.rect(a.x, a.y, a.X(.3) - a.x, a.h, "l", 0)
a.curve(tr); a.curve(rr, dash=1); a.curve(pr, dash=2); a.text(2.2, .565, "*T*/*T*_0", size=8); a.text(1.45, .5, "ρ/ρ_0", size=8, bg=False); a.text(.83, .4, "*p*/*p*_0", size=8, bg=False)
f.save("25A-04"); assert 1 - rr(.3) < .05

f = Fig()
a = f.graph((0, 1), (0, 1.2), "back pressure ratio p_b/p_0", "mass flow / maximum", (0, .25, .528, .75, 1), (0, .5, 1))
def flux(r: float):
    return sqrt(2 / .4 * (r ** (2 / 1.4) - r ** (2.4 / 1.4))) / sqrt((2 / 2.4) ** 6)
f.rect(a.x, a.y, a.X(.528) - a.x, a.h, "l", 0); a.data([(0, 1), (.5283, 1)] + [(r, flux(r)) for r in span(.5283, 1, 80)], 1.5); a.dots([(.5283, 1)], 2); a.text(.26, .72, "choked: Ma = 1 in the\nsmallest section", "m"); a.text(.7, .5, "subsonic", "m")
f.save("25A-05"); k = sqrt(G / R) * (2 / 2.4) ** 3; print("choking constant", round(k, 5), "g/s:", round(k * 1e-6 * 7e5 / sqrt(293.15) * 1000, 2)); assert abs(k - .0404) < 1e-4

f = Fig()
f.line(10, 18, 98, 18, 1.2); f.line(10, 70, 98, 70, 1.2); f.rect(55, 18, 43, 52, "g", 0); f.line(55, 18, 55, 70, 2.4)
for y in (30, 44, 58):
    f.arrow(12, y, 48, y, 1.1); f.arrow(62, y, 78, y, 1.1)
f.text(30, 82, "Ma_1 > 1", 7.5); f.text(78, 82, "Ma_2 < 1", 7.5); f.text(55, 12, "shock", 7.5); f.text(90, 47, "*p*_2", 8)
def m2(M: float):
    return sqrt((2 + .4 * M * M) / (2.8 * M * M - .4))
def p2(M: float):
    return 1 + 2.8 / 2.4 * (M * M - 1)
def p0(M: float):
    return ((2.4 * M * M) / (2 + .4 * M * M)) ** 3.5 * (2.4 / (2.8 * M * M - .4)) ** 2.5
a = f.axes(136, 9, 90, 63, (1, 4), (0, 1), "Ma_1", "", (1, 2, 3, 4), (0, .5, 1)); a.curve(m2, w=1.4); a.curve(p0, dash=1); a.data([(M, p2(M) / 20) for M in span(1, 4, 60)], 1.2, 2)
f.line(226, 9, 226, 72, .8)
for v in (0, 10, 20):
    f.text(229, a.Y(v / 20) + 2.4, v, 7, "s")
f.text(252, 40, "*p*_2/*p*_1 (dotted)", 7.5, rot=-90); a.text(1.2, .5, "Ma_2", size=8); a.text(2.05, .82, "*p*_{02}/*p*_{01}", size=8)
f.save("25A-06"); assert abs(m2(2) - .5774) < 1e-3 and p2(2) == 4.5 and abs(p0(2) - .7209) < 1e-3

f = Fig()
def theta(b: float, M: float):
    return atan(2 / tan(b) * (M * M * sin(b) ** 2 - 1) / (M * M * (G + cos(2 * b)) + 2))
th = radians(15); be = bisect(lambda b: theta(b, 2) - th, asin(.5) + 1e-9, radians(64)); print("shock angle for Ma 2, 15 deg:", round(degrees(be), 1)); assert abs(degrees(be) - 45.3) < .1
x0, y0 = 44, 74
f.poly([(x0, y0), (132, y0 - 88 * tan(th)), (132, y0)], 1.1, 0, "h1", True); f.line(x0, y0, x0 + 66 / tan(be), y0 - 66, 2.2); f.line(10, y0, x0, y0, .4, 3)
for y in (58, 42, 26):
    xs = x0 + (y0 - y) / tan(be); f.line(10, y, xs, y, 1); f.arrow(xs, y, 130, y - (130 - xs) * tan(th), 1)
f.text(12, 21, "Ma_1 = 2", 7.5, "s"); f.arc(x0, y0, 30, 0, 45.3, .7); f.text(x0 + 33, y0 - 17, "β", 8.5, "s", bg=True); f.arc(x0, y0, 58, 0, 15, .7); f.text(x0 + 62, y0 - 5, "θ", 8.5, "s", bg=True); f.text(66, 91, "θ = 15°: β = 45°", 7.5)
a = f.axes(172, 9, 80, 63, (0, 45), (0, 90), "turning angle θ [°]", "shock angle β [°]", (0, 15, 30, 45), (0, 30, 60, 90))
for i, (m_value, lx) in enumerate(((1.5, 5), (2, 16), (3, 27), (5, 36))):
    c = [(degrees(theta(b, m_value)), degrees(b)) for b in span(asin(1 / m_value), pi / 2, 300)]; a.data(c, 1.1, (2, 1, 0, 3)[i]); mx = max(c); a.dots([mx], 1.7); a.text(mx[0] + 1.3 if m_value < 5 else mx[0] - 1, mx[1] - 11 if m_value < 5 else mx[1] + 12, f"{m_value:g}", "s" if m_value < 5 else "m", 7)
f.save("25A-07")

# ---- 25B
f = Fig()
a = f.graph((0, 11), (0, 1), "height above sea level [km]", "share of sea-level value", (0, 2, 4, 6, 8, 10), (0, .5, 1))
def Tz(h: float):
    return 1 - 6.5 * h / 288.15
a.curve(Tz); a.curve(lambda h: Tz(h) ** 4.256, dash=1); a.curve(lambda h: Tz(h) ** 5.256, dash=2)
a.text(7.2, .88, "temperature [K]", "s"); a.text(8.6, .46, "density"); a.text(4.7, .4, "pressure", "e"); a.dots([(8.85, Tz(8.85) ** 5.256)], 2); a.text(8.7, .15, "Mount Everest: 31%", "e")
f.save("25B-01"); assert abs(Tz(8.85) ** 5.256 - .31) < .003 and abs(Tz(5.5) ** 5.256 - .5) < .005

f = Fig()
cx, cy, r = 70, 42, 15
f.circle(cx, cy, r, "g", 1.1)
for c in (4, 13, 23, 33):
    pts = list[Point]()
    for x in span(-58, 58, 90):
        y = bisect(lambda y, *, c = c, x = x: y * (1 - r * r / (x * x + y * y)) - c, sqrt(max(0, r * r - x * x)) + 1e-6, 80); pts.append((cx + x, y))
    for sg in (-1, 1):
        f.poly([(x, cy + sg * y) for x, y in pts], .8)
f.arrow(4, cy, cx - r - 1, cy, .8); f.dot(cx - r, cy, 1.8); f.text(30, 90, "ideal flow around a cylinder", 7.2, "s", ital=True)
a = f.axes(170, 9, 84, 63, (0, 180), (-3, 1), "angle from the front [°]", "C_p", (0, 90, 180), (-3, -2, -1, 0, 1))
a.curve(lambda t: 1 - 4 * sin(radians(t)) ** 2); a.data([(0, 1), (10, .9), (20, .58), (30, .1), (40, -.38), (50, -.8), (60, -1.08), (70, -1.18), (80, -1.12), (90, -1.08), (110, -1.1), (140, -1.12), (180, -1.15)], 1.25, 1); a.text(135, -2.7, "ideal"); a.text(150, -1.65, "real", "m")
f.save("25B-02")

f = Fig()
al = radians(9); mu = complex(-.09, 0); Rc = 1.09
Gam = 4 * pi * Rc * sin(al)


def vel(z: complex):
    q = z - mu
    w = cexp(-1j * al) - cexp(1j * al) * Rc ** 2 / q ** 2 + 1j * Gam / (2 * pi * q)
    return w.conjugate()


def J(z: complex):
    return (z + 1 / z) * cexp(-1j * al)
sc, ox, oy = 21.5, 72, 46
def P(w: complex):
    return (ox + sc * w.real, oy - sc * w.imag)
def inv(w: complex) -> complex:
    root = (w * w - 4) ** .5
    plus, minus = (w + root) / 2, (w - root) / 2
    return plus if abs(plus - mu) >= abs(minus - mu) else minus
for y0 in (-1.2, -.85, -.5, -.15, .2, .55, .9, 1.25):
    z = inv(complex(-2.95, y0 - .25) * cexp(1j * al)); pts = list[Point]()
    for _ in range(1500):
        w = J(z); pts.append(P(w))
        if w.real > 2.6:
            break
        # advance with the physical velocity direction so that steps are even in the airfoil plane
        def dz(z: complex):
            v = vel(z); return v / abs(v) * min(1, .9)
        h = .02; k1 = dz(z); k2 = dz(z + h / 2 * k1); z = z + h * k2
        if abs(z - mu) < Rc:
            z = mu + (z - mu) / abs(z - mu) * Rc * 1.0005
    f.poly(pts[::3] + [pts[-1]], .7)
f.poly([P(J(mu + Rc * cexp(1j * t))) for t in span(0, 2 * pi, 160)], 1.1, 0, "g", True)
f.arrow(56, 42, 56, 9, 2, s=6); f.text(62, 13, "*L*", 9, "s", bg=True); f.text(30, 91, "streamlines, α = 9°", 7.2, "s", ital=True)
a = f.axes(178, 9, 74, 63, (-5, 20), (-.5, 1.6), "angle of attack [°]", "lift coefficient", (0, 10, 20), (0, .5, 1, 1.5))
a.curve(lambda t: 2 * pi * radians(t), -4.5, 11, 1.4); a.data([(11, 1.206), (12, 1.29), (13, 1.36), (14, 1.39), (15, 1.36), (16, 1.22), (17, 1.05), (18, .95), (20, .88)], 1.2, 1); a.text(7.6, .2, "slope 2π\nper radian"); a.text(19.6, 1.42, "stall", "e")
f.save("25B-03")

f = Fig()
k = 1 / (pi * .8 * 8)
def cd(c: float):
    return .025 + k * c * c
copt = sqrt(.025 / k); best = copt / cd(copt); print("best L/D", round(best, 1), "at C_L", round(copt, 2)); assert abs(best - 14.2) < .05
a = f.axes(34, 9, 86, 63, (0, .1), (0, 1.25), "drag coefficient C_D", "C_L", (0, .05, .1), (0, .5, 1))
a.data([(cd(c), c) for c in span(0, 1.22, 60)], 1.4); a.curve(lambda x: best * x, 0, 1.25 / best, .8, 1); a.dots([(cd(copt), copt)], 2.2); a.text(.057, .62, "best L/D");
def q_25b_04(v: float):
    return .5 * 1.225 * v * v / 1000
q = q_25b_04
a = f.axes(166, 9, 86, 63, (25, 100), (0, .2), "speed [m/s]", "drag / weight", (25, 50, 75, 100), (0, .1, .2))
a.curve(lambda v: .025 * q(v), dash=1); a.curve(lambda v: k / q(v), dash=2); a.curve(lambda v: .025 * q(v) + k / q(v), w=1.4); a.text(66, .152, "total", "e"); a.text(99, .055, "friction", "e", 7); a.text(84, .023, "induced", "m", 7); vo = sqrt(2000 / 1.225 / copt); a.dots([(vo, 1 / best)], 2)
f.save("25B-04")

f = Fig()
a = f.graph((1e4, 1e9), (.001, .02), "Reynolds number Re_L", "mean friction coefficient", [(10.0 ** e, f"10^{e}") for e in range(4, 10)], ((.001, "0.001"), (.002, "0.002"), (.005, "0.005"), (.01, "0.01"), (.02, "0.02")), logx=True, logy=True)
def lam_25b_05(r: float):
    return 1.328 / sqrt(r)
def tu_25b_05(r: float):
    return .074 / r ** .2
def ps_25b_05(r: float):
    return .455 / log10(r) ** 2.58
lam, tu, ps = lam_25b_05, tu_25b_05, ps_25b_05
a.curve(lam, 1e4, 1e6, 1.4); a.curve(tu, 5e5, 1e7, 1.4); a.curve(ps, 1e7, 1e9, 1.2, 1); a.data([(5e5, lam(5e5)), (1.2e6, .0028), (3e6, .0033), (8e6, .0029)], .7, 2); a.text(3.2e4, .0036, "laminar", "m"); a.text(3e6, .0052, "turbulent"); a.text(1.4e6, .00138, "transition (dotted)")
f.save("25B-05"); assert abs(tu(1e7) - ps(1e7)) < 1e-4

f = Fig()
cy = 40
for y in (18, 40, 62):
    f.arrow(2, y, 12, y, .7, s=3)
def eddy(x: float, y: float, r: float, s: float):
    f.poly([(x + r * (1 - t / 9.5) * cos(s * t), y + r * (1 - t / 9.5) * sin(s * t)) for t in span(0, 8, 40)], .6)
f.rect(26, cy - 14, 4, 28, "gg", .9); [eddy(38, cy + d, 6, 1 if d < 0 else -1) for d in (-7, 7)]
f.circle(74, cy, 14, "gg", .9); [eddy(94, cy + d, 5, 1 if d < 0 else -1) for d in (-6, 6)]
def xx(s: float):
    return 112 + 52 * s
def th_(s: float):
    return 14 * 2.0 * 1.7 * (.2969 * sqrt(s) - .126 * s - .3516 * s * s + .2843 * s ** 3 - .1015 * s ** 4) * 1.96 / 1.0 / 2
m_ = max(th_(s) for s in span(0, 1, 100)); f.poly([(xx(s * s), cy - 14 * th_(s * s) / m_) for s in span(0, 1, 50)] + [(xx(s * s), cy + 14 * th_(s * s) / m_) for s in span(1, 0, 50)], .9, 0, "gg", True)
x = 176; f.path(f"M{x} {cy + 9}V{cy + 1}Q{x + 1} {cy - 3} {x + 8} {cy - 4}L{x + 14} {cy - 12}Q{x + 16} {cy - 14} {x + 22} {cy - 14}Q{x + 32} {cy - 13} {x + 38} {cy - 5}V{cy + 9}Z", .9, 0, "gg"); [f.circle(x + dx, cy + 10, 4, "w", 1.2) for dx in (8, 30)]
x = 222; f.path(f"M{x} {cy + 9}V{cy - 8}Q{x} {cy - 14} {x + 6} {cy - 14}H{x + 11}V{cy + 9}Z", .9, 0, "gg"); f.rect(x + 12, cy - 14, 23, 21, "gg", .9); [f.circle(x + dx, cy + 11, 3.2, "w", 1.2) for dx in (6, 22, 30)]
for x, s, c in ((29, "disk", "1.17"), (74, "sphere", "0.47"), (138, "streamlined", "0.04"), (195, "car", "0.25–0.35"), (240, "truck", "0.5–0.7")):
    f.text(x, 73, s, 7.5); f.text(x, 85, c, 8.5, bold=True)
f.text(131, 12, "same speed, same frontal area", 7.5, ital=True); f.save("25B-06")

f = Fig()
for y in (22, 34, 46, 58):
    f.arrow(4, y, 24, y, .8, s=4)
f.text(14, 14, "*U*", 9); f.circle(42, 40, 9, "gg", 1.1); f.text(42, 43, "*D*", 8.5); f.arrow(42, 28, 42, 10, 1.2); f.arrow(42, 52, 42, 70, 1.2, 1); f.text(48, 12, "side force", 7.5, "s")
for i in range(5):
    x, y, s = 76 + 38 * i, 32 if i % 2 == 0 else 50, 1 if i % 2 == 0 else -1
    pts = [(x + (3 + 1.35 * t) * cos(s * t + (pi)), y + (3 + 1.35 * t) * .8 * sin(s * t + pi)) for t in span(0, 6.8, 60)]; f.poly(pts, 1.1); f.head(*pts[4], *pts[0], 5)
f.arrow(76, 78, 152, 78, .7, both=True, s=4); f.text(114, 90, "one period 1/*f*", 7.5); f.line(76, 44, 76, 82, .4, 2); f.line(152, 44, 152, 82, .4, 2)
f.save("25B-07"); assert .2 * 10 / .02 == 100

f = Fig()
a = f.graph((0, 100), (0, 250), "speed [km/h]", "power [kW]", (0, 20, 40, 60, 80, 100), (0, 100, 200))
def roll(v: float):
    return .0055 * 40000 * 9.81 * v / 3.6 / 1000
def air(v: float):
    return 5.5 * .6125 * (v / 3.6) ** 3 / 1000
def sl(v: float):
    return .01 * 40000 * 9.81 * v / 3.6 / 1000
def S(v: float):
    return roll(v)
a.fill([(v, roll(v) + air(v)) for v in span(0, 100, 50)], 0, "l"); a.fill([(v, roll(v)) for v in span(0, 100, 20)], 0, "g"); a.curve(roll, w=1); a.curve(lambda v: roll(v) + air(v), w=1.3); a.curve(lambda v: roll(v) + air(v) + sl(v), w=1.2, dash=1)
a.text(88, 14, "rolling", "e"); a.text(97, 74, "air", "e"); a.text(58, 160, "with 1% uphill (dashed)", "e"); a.dots([(80, roll(80) + air(80)), (80, roll(80) + air(80) + sl(80))], 2); a.text(79, 96, f"{roll(80) + air(80):.0f} kW", "e"); a.text(79, 182, f"{roll(80) + air(80) + sl(80):.0f} kW", "e")
f.save("25B-08"); print("truck at 80 km/h:", [round(z(80)) for z in (roll, air, sl)])
