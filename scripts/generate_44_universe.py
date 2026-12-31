"""Draw the black-hole and cosmology figures of chapter 44 from the stated models."""

from __future__ import annotations

import random
from collections.abc import Callable
from math import atan, cos, exp, hypot, pi, sin, sqrt

from figkit import TALL, WIDE, Fig, Fill, Point, span
from scipy.constants import G, c, h, hbar
from scipy.constants import k as boltzmann
from scipy.integrate import quad

SUN, YEAR = 1.98841e30, 3.15576e7
def rs(m: float):
    return 2 * G * m / c ** 2
def T_H(m: float):
    return hbar * c ** 3 / (8 * pi * G * m * boltzmann)

# 44A-01 Anatomy (left) and evaporation history (right).
f = Fig(TALL)
f.text(150, 10, "Structure outside a non-rotating black hole", 9, bold=True)
cx, cy, R = 150, 156, 36
f.circle(cx, cy, 3 * R, None, .8, 1); f.circle(cx, cy, 1.5 * R, None, .8, 2); f.circle(cx, cy, R, "k")
f.text(cx, cy - 4, "no light", 7.5); f.b[-1] = f.b[-1].replace("<text ", '<text fill="white" ')
f.text(cx, cy + 6, "escapes", 7.5); f.b[-1] = f.b[-1].replace("<text ", '<text fill="white" ')
f.line(cx + R * cos(.9), cy - R * sin(.9), 236, 62, .5); f.text(238, 60, "event horizon *r*_s", 7.5, "s")
f.line(cx + 1.5 * R * cos(.45), cy - 1.5 * R * sin(.45), 262, 92, .5); f.text(264, 90, "photon sphere\n1.5 *r*_s", 7.5, "s")
f.line(cx + 3 * R, cy, 268, 150, .5); f.text(270, 146, "innermost stable\norbit of matter\n3 *r*_s", 7.5, "s")
for t in (100, 140, 175, 215, 255, 300, 330):
    a = t * pi / 180
    f.wave(cx + 1.12 * R * cos(a), cy - 1.12 * R * sin(a), cx + 2.7 * R * cos(a), cy - 2.7 * R * sin(a), 3, 3, .7, True)
f.text(64, 34, "thermal quanta: long waves,\nabout as large as the hole", 7.5)
f.line(100, 46, 118, 82, .5)
f.bend(18, 268, 96, 252, 117, 187, 1); f.text(14, 280, "infalling matter adds mass", 7.5, "s")
f.text(232, 268, "Popular picture: a field-fluctuation pair\nis split at the horizon and one partner\nescapes. It is a sketch, not the derivation.", 7.5)
f.line(334, 4, 334, 294, .5)
f.text(438, 10, "Evaporation over time (isolated hole)", 9, bold=True)
def fr(t: float):
    return max(1 - t, 1e-9) ** (1 / 3)
evaporation_curves: tuple[tuple[str, Callable[[float], float], float, tuple[float, ...]], ...] = (
    ("mass M/M_0", fr, 1.05, (0, .5, 1)),
    ("temperature T/T_0", lambda t: 1 / fr(t), 6, (1, 3, 5)),
    ("power P/P_0", lambda t: fr(t) ** -2, 12, (1, 5, 10)),
)
for i, (name, fn, hi, ticks) in enumerate(evaporation_curves):
    a = f.axes(378, 26 + 88 * i, 150, 56, (0, 1), (0, hi), "time / lifetime" if i == 2 else "", name, (0, .25, .5, .75, 1), ticks)
    a.curve(fn, 0, .99999, count=900)
f.text(446, 62, "87.5% of the time has passed\nwhen half of the mass is left", 7.5)
f.text(438, 130, "hotter as it shrinks", 7.5); f.text(432, 222, "ends in a final burst", 7.5)
f.save("44A-01")

# 44A-02 Horizon radius for real masses.
f = Fig()
a = f.graph((1e22, 1e41), (1e-5, 1e14), "mass [kg]", "r_s [m]", [(10.0 ** e, f"10^{{{e}}}") for e in (25, 30, 35, 40)], [(10.0 ** e, f"10^{{{e}}}") for e in (0, 5, 10)], logx=True, logy=True)
a.curve(rs)
for m, s, an, dx, dy in ((5.972e24, "Earth 8.9 mm", "s", 7, 3), (SUN, "Sun 2.95 km", "s", 6, 4), (4.30e6 * SUN, "Sagittarius A∗ 0.085 au", "e", -5, -3), (6.5e9 * SUN, "M87∗ 128 au", "e", -7, 1)):
    a.dots([(m, rs(m))]); f.text(a.X(m) + dx, a.Y(rs(m)) + dy, s, 7.5, an)
f.save("44A-02")

# 44A-03 Hawking temperature.
f = Fig()
a = f.graph((1e10, 1e32), (1e-9, 1e14), "mass [kg]", "T_H [K]", [(10.0 ** e, f"10^{{{e}}}") for e in (10, 15, 20, 25, 30)], [(10.0 ** e, f"10^{{{e}}}".replace("-", "−")) for e in (-5, 0, 5, 10)], logx=True, logy=True)
a.curve(T_H); a.hline(2.725)
a.text(3e10, 30, "cosmic background 2.725 K", bg=False)
m = T_H(1) / 2.725
a.dots([(m, 2.725), (SUN, T_H(SUN))]); a.text(m * 4, 60, "4.5 × 10^{22} kg", bg=False); a.text(SUN / 6, 1e-8, "Sun: 6 × 10^{−8} K", "e", bg=False)
f.save("44A-03")

# 44A-04 Horizon tiled in Planck areas.
f = Fig()
f.circle(58, 47, 38, "l")
for i in range(-4, 5):
    y = 47 + i * 8.4
    w = sqrt(max(38 ** 2 - (i * 8.4) ** 2, 0)); f.line(58 - w, y, 58 + w, y, .4); f.line(58 + i * 8.4, 47 - w, 58 + i * 8.4, 47 + w, .4)
f.rect(58, 47, 8.4, 8.4, "k", 0)
f.line(64, 53, 112, 74, .5); f.text(114, 77, "one tile = 4 Planck areas = 1 unit of *k*_B", 7.5, "s")
f.text(114, 22, "entropy grows with area, not volume", 7.5, "s", bold=True)
f.text(114, 38, "Sun as gas: about 10^{58} *k*_B", 7.5, "s"); f.text(114, 51, "Sun as black hole: 1.0 × 10^{77} *k*_B", 7.5, "s")
f.save("44A-04")

# 44A-05 Curved space around a mass.
f = Fig()


def sheet_xy(x: float, y: float):
    z = 26 / sqrt((x / 13) ** 2 + (y / 13) ** 2 + 1)
    return 104 + x + .45 * y, 26 + .42 * y + z


for y in range(-48, 49, 12):
    f.poly([sheet_xy(x, y) for x in span(-78, 78, 60)], .55)
for x in range(-78, 79, 13):
    f.poly([sheet_xy(x, y) for y in span(-48, 48, 40)], .55)
paper_x, Y = sheet_xy(0, 0); f.circle(paper_x, Y - 6, 7, "gg")
f.bend(paper_x - 46, Y - 14, paper_x + 4, Y + 34, paper_x + 44, Y - 12, 1.3)
f.text(222, 20, "mass–energy tells\nspacetime how to curve", 7.5); f.text(222, 72, "spacetime tells\nmatter how to move", 7.5)
f.save("44A-05")

# 44B-01 Timeline of the universe.
f = Fig(WIDE)
def x_44b_01(e: float):
    return 20 + (e + 12) / 30 * 500
paper_x = x_44b_01
f.arrow(12, 58, 530, 58, 1.2)
for e in range(-12, 19, 3):
    f.line(paper_x(e), 55.5, paper_x(e), 60.5, .7); f.text(paper_x(e), 69, f"10^{{{e}}}".replace("-", "−"), 7)
f.text(20, 80, "seconds after the hot start (logarithmic)", 7, "s", ital=True)
ev = ((-12, "particles gain mass", "electroweak era", 1e15), (-5, "quarks bind into", "protons, neutrons", 1.7e12), (0, "neutrinos", "travel freely", 1e10), (2.3, "first nuclei: 75% H,", "25% He by mass", 1e9), (12.2, "matter outweighs", "radiation: 51 kyr", 9e3), (13.08, "", "", 3e3), (15.8, "first stars:", "≈ 200 Myr", 50), (17.64, "today:", "13.8 Gyr", 2.725))
for i, (e, a1, a2, period) in enumerate(ev):
    x = paper_x(e); up = 30 if i % 2 == 0 else 8
    if e == 13.08:
        continue
    xt = {0: 46, 7: 508}.get(i, x)
    f.line(x, 58, x, up + 13, .5); f.dot(x, 58, 1.9)
    f.text(xt, up, a1, 7.5, bold=True); f.text(xt, up + 9.5, a2, 7.5, bold=True)
x = paper_x(13.08); f.dot(x, 58, 1.9); f.line(x, 58, x, 82, .5); f.text(x + 2, 90, "atoms form at 380 kyr: light travels freely (CMB)", 7.5, bold=True)
for e, s in ((-12, "10^{15} K"), (-5, "2 × 10^{12} K"), (0, "10^{10} K"), (2.3, "10^9 K"), (13.08, "3000 K"), (17.64, "2.725 K")):
    f.text({-12: 34, 13.08: paper_x(13.08)}.get(e, paper_x(e)), 106, s, 7.5)
f.text(paper_x(6.8), 106, "temperature falls as 1/a", 7.5, ital=True)
f.save("44B-01")

# 44B-02 Hubble law.
f = Fig()
a = f.graph((0, 200), (0, 16000), "distance [Mpc]", "velocity [km/s]", yt=((0, "0"), (5000, "5000"), (10000, "10 000"), (15000, "15 000")))
a.curve(lambda d: 67.4 * d); a.curve(lambda d: 73 * d, dash=1)
a.text(116, 5200, "67.4 km/s per Mpc (CMB)"); a.text(110, 12300, "73 km/s per Mpc (supernovae)", "e")
f.save("44B-02")

# 44B-03 Expansion history from the Friedmann equation.
H0 = 67.4e3 / 3.0857e22; GYR = 1e9 * YEAR
f = Fig()
a = f.graph((0, 30), (0, 2.5), "time since the start [Gyr]", "scale factor a", yt=(0, 1, 2))
for Om, Ol, d in ((.315, .685, 0), (1, 0, 1)):
    pts: list[Point] = [(0, 0)]
    for s in span(.03, 2.5, 90):
        def evaluate_44b_03(u: float, *, Ol: float = Ol, Om: float = Om):
            return 1 / (u * sqrt(Om / u ** 3 + Ol))
        t = quad(evaluate_44b_03, 1e-6, s)[0] / H0 / GYR
        if t <= 30:
            pts.append((t, s))
    a.data(pts, dash=d)
def evaluate_44b_03_2(u: float):
    return 1 / (u * sqrt(.315 / u ** 3 + .685))
now = quad(evaluate_44b_03_2, 1e-6, 1)[0] / H0 / GYR
a.dots([(now, 1)]); a.text(now + 1, .86, f"today, {now:.1f} Gyr", bg=False)
a.text(1, 1.6, "matter only (dashed)"); a.text(20, .55, "with dark energy (solid)", "m")
f.save("44B-03")

# 44B-04 Stretching of a light wave.
f = Fig()
f.text(12, 13, "emitted at scale factor *a*", 7.5, "s"); f.poly([(12 + t, 28 - 7 * sin(2 * pi * t / 14)) for t in span(0, 84, 200)], 1.1)
f.text(12, 57, "received at scale factor 1", 7.5, "s"); f.poly([(12 + t, 73 - 7 * sin(2 * pi * t / 42)) for t in span(0, 236, 400)], 1.1)
f.arrow(12, 41, 26, 41, .7, both=True, s=3.5); f.text(32, 44, "λ_e", 8, "s")
f.arrow(12, 87, 54, 87, .7, both=True, s=3.5); f.text(60, 90, "λ_o = 3 λ_e, so *z* = 2 and *a* = 1/3", 8, "s")
f.arrow(112, 28, 150, 28); f.text(156, 31, "space expands on the way", 7.5, "s")
f.save("44B-04")

# 44B-05 CMB spectrum.
def B(nu: float, T: float):
    return 2 * h * nu ** 3 / c ** 2 / (exp(h * nu / (boltzmann * T)) - 1) * 1e26 / 1e6
f = Fig()
a = f.graph((0, 600), (0, 420), "frequency [GHz]", "MJy per sr", yt=(0, 200, 400))
a.curve(lambda v: B(max(v, .5) * 1e9, 2.725)); a.vline(160.2)
a.text(168, 60, "peak at 160 GHz (1.9 mm)", bg=False); a.text(300, 300, "2.725 K blackbody", bg=False)
f.save("44B-05")

# 44B-06 Galaxy rotation curve: exponential disc plus isothermal halo (illustrative).
f = Fig()
a = f.graph((0, 30), (0, 260), "distance from center [kpc]", "orbital speed [km/s]", yt=(0, 100, 200))
Gk = 4.30091e-6
def disc(r: float):
    return 6e10 * (1 - exp(-r / 3) * (1 + r / 3))
def vd(r: float):
    return sqrt(Gk * disc(r) / r)
def vh(r: float):
    return 190 * sqrt(max(1 - (4 / r) * atan(r / 4), 0))
a.curve(lambda r: sqrt(vd(r) ** 2 + vh(r) ** 2), .3); a.curve(vd, .3, dash=1); a.curve(vh, .3, dash=2)
a.text(29.5, 228, "observed type: flat", "e", bg=False); a.text(29.5, 62, "visible matter only", "e", bg=False); a.text(5.2, 62, "dark halo (dotted)")
f.save("44B-06")

# 44B-07 Energy budget.
f = Fig()
x = 12
for w, s, p, fill in ((68.5, "dark energy", "68.5%", "w"), (26.5, "dark matter", "26.5%", "g"), (5.0, "", "", "k")):
    L = 238 * w / 100
    f.rect(x, 24, L, 32, fill)
    if s:
        f.text(x + L / 2, 38, s, 8, bold=True); f.text(x + L / 2, 49, p, 8)
    x += L
f.line(244, 57, 226, 70, .5); f.text(250, 80, "ordinary matter 4.9%: gas, stars, planets, us", 7.5, "e")
f.text(131, 14, "share of the energy density today", 7.5, ital=True)
f.save("44B-07")

# ---- 44C: distances from the same flat model, H0 = 67.4 km/s/Mpc.
OM, OR = .315, 9.2e-5
OL = 1 - OM - OR
def Hz(z: float):
    return sqrt(OM * (1 + z) ** 3 + OR * (1 + z) ** 4 + OL)
GLY = c / H0 / (1e9 * 9.4607e15)
def comoving(z: float):
    return GLY * quad(lambda q: 1 / Hz(q), 0, z, limit=400)[0]
def lookback(z: float):
    return 1 / H0 / GYR * quad(lambda q: 1 / ((1 + q) * Hz(q)), 0, z, limit=400)[0]
CMB, FIRST = comoving(1090), comoving(20)
def evaluate_44c_01(a: float):
    return 1 / sqrt(OR + OM * a + OL * a ** 4)
PARTICLE = GLY * quad(evaluate_44c_01, 0, 1, limit=400)[0]
def evaluate_44c_01_2(a: float):
    return 1 / sqrt(OR + OM * a + OL * a ** 4)
EVENT = GLY * quad(evaluate_44c_01_2, 1, float("inf"), limit=400)[0]
print(f"comoving distance [Gly]: CMB {CMB:.1f}, z=20 {FIRST:.1f}, particle horizon {PARTICLE:.1f}, event horizon {EVENT:.1f}")

# 44C-01 Our observable sphere and a Big Bang that happened everywhere.
f = Fig(TALL)
random.seed(11)
cx, cy, S = 146, 152, 104 / CMB
f.rect(4, 14, 312, 276, "#ececec", 0)
f.circle(cx, cy, CMB * S, "w", 2.6)
run: list[Point] = []
for t in span(0, 2 * pi, 240):
    p = (cx + 118 + CMB * S * cos(t + .9), cy - 66 + CMB * S * sin(t + .9))
    if p[0] < 316 and p[1] > 14:
        run.append(p)
f.poly(run, .8, 1)


def galaxy(x: float, y: float, r: float, rot: float, fill: Fill ="k"):
    f.ellipse(x, y, r, r * .38, fill, 0 if fill == "k" else .5, 0, rot)


placed: list[Point] = []
while len(placed) < 150:
    x, y = random.uniform(10, 310), random.uniform(20, 284)
    if min((abs(x - p) + abs(y - q) for p, q in placed), default=99) < 13 or abs(hypot(x - cx, y - cy) - CMB * S) < 6 or hypot(x - cx, y - cy) < 14:
        continue
    r = hypot(x - cx, y - cy) / S
    placed.append((x, y))
    if r < FIRST:
        galaxy(x, y, 3.4 - 1.9 * r / FIRST, random.uniform(0, 180))
    elif r > CMB:
        galaxy(x, y, 2.6, random.uniform(0, 180), "#bbb")
f.circle(cx, cy, EVENT * S, None, .8, 1); f.circle(cx, cy, FIRST * S, None, .6, 2)
galaxy(cx, cy, 6, -25); f.text(cx, cy + 14, "us: the Milky Way", 7.5, bold=True, bg=True)
for t in (66, 176, 352):
    a = t * pi / 180
    f.wave(cx + (CMB * S - 3) * cos(a), cy - (CMB * S - 3) * sin(a), cx + 14 * cos(a), cy - 14 * sin(a), 7, 2, .8, True)
f.text(cx, 10, "What we can see, and what is hidden", 9, bold=True)
f.text(cx, cy - EVENT * S - 3, f"{EVENT:.0f}: light sent out there today never arrives", 7, bg=True)
f.text(cx, cy + FIRST * S - 4, f"{FIRST:.0f}: first stars", 7, bg=True)
f.text(cx, cy + CMB * S + 12, f"{CMB:.0f} billion light-years: oldest light, our edge of sight", 7.5, bold=True, bg=True)
f.text(60, 28, "BEYOND: more space,\nnever seen, size unknown", 7.5, bg=True, bold=True)
galaxy(cx + 118, cy - 66, 4.5, 30); f.text(286, 100, "another galaxy\nhas its own sphere\n(dashed)", 7, bg=True)
f.line(326, 4, 326, 294, .5)
f.text(434, 10, "The Big Bang happened everywhere", 9, bold=True)
rng = random.Random(3)
seeds = [(rng.random(), rng.random()) for _ in range(46)]
for k, (title, s1, s2) in enumerate((("first moments", "hot and dense at every point;", "no center and no edge"), ("380 000 years", "cool enough for atoms: light is", "set free from every point"), ("today, 13.8 billion years", "same places, 1090 times farther", "apart; the light still arrives"))):
    y = 24 + 91 * k
    f.rect(338, y, 78, 78, ("#8c8c8c", "#d9d9d9", "w")[k], .9)
    step = (5.2, 11, 26)[k]
    m = int(39 / step)
    for i in range(-m, m + 1):
        for q in (0, 1):
            d = 39 + i * step
            f.line(338 + d if q == 0 else 338, y if q == 0 else y + d, 338 + d if q == 0 else 416, y + 78 if q == 0 else y + d, .35)
    if k == 1:
        for t in range(0, 360, 60):
            for px, py in ((358, 24), (398, 52)):
                f.arrow(px, y + py, px + 9 * cos(t * pi / 180), y + py + 9 * sin(t * pi / 180), .7, s=3)
    if k == 2:
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                galaxy(377 + 26 * i, y + 39 + 26 * j, 5, 40 * i + 25 * j)
    f.arrow(414, y + 39, 424, y + 39, 1, s=4); f.arrow(340, y + 39, 330, y + 39, 1, s=4)
    f.text(430, y + 30, title, 8, "s", bold=True); f.text(430, y + 43, s1, 7.2, "s"); f.text(430, y + 53, s2, 7.2, "s")
f.save("44C-01")

# 44C-02 The three uniform geometries.
f = Fig(WIDE)
f.ellipse(74, 48, 44, 44, "l"); f.ellipse(74, 48, 44, 12, None, .5, 1); f.ellipse(74, 48, 14, 44, None, .4, 1)
f.bend(74, 10, 48, 26, 44, 58, 1.5, arrow=False); f.bend(74, 10, 100, 26, 104, 58, 1.5, arrow=False); f.bend(44, 58, 74, 74, 104, 58, 1.5, arrow=False)
f.text(74, 104, "sphere-like: finite, no edge", 8, bold=True); f.text(124, 20, "angles add to\nmore than 180°", 7.5, "s"); f.text(124, 46, "Ω_{total} > 1", 8, "s"); f.text(124, 66, "straight ahead brings\nyou back home", 7.5, "s")
f.poly([(222, 76), (250, 24), (352, 24), (324, 76)], .9, 0, "l", True)
for t in (.25, .5, .75):
    f.line(222 + 28 * t, 76 - 52 * t, 324 + 28 * t, 76 - 52 * t, .4); f.line(222 + 102 * t, 76, 250 + 102 * t, 24, .4)
f.poly([(250, 66), (326, 66), (292, 32)], 1.5, 0, None, True)
f.text(287, 104, "flat: infinite in the simplest case", 8, bold=True); f.text(287, 90, "angles add to 180°, Ω_{total} = 1", 7.5); f.text(287, 14, "measured: flat within 0.2%", 8, ital=True)


def saddle(x: float, y: float):
    return 440 + x + .25 * y, 50 + .62 * y - .010 * (x * x - 1.3 * y * y)


for v in range(-32, 33, 16):
    f.poly([saddle(x, v) for x in span(-42, 42, 30)], .5); f.poly([saddle(v * 1.3, y) for y in span(-32, 32, 30)], .5)
V = ((-36, -8), (36, -8), (0, 28))
for (ax, ay), (bx, by) in zip(V, V[1:] + V[:1]):
    qx, qy = .45 * (ax + bx) / 2, .45 * (ay + by) / 2
    f.poly([saddle((1 - t) ** 2 * ax + 2 * t * (1 - t) * qx + t * t * bx, (1 - t) ** 2 * ay + 2 * t * (1 - t) * qy + t * t * by) for t in span(0, 1, 30)], 1.5)
f.text(440, 104, "saddle-like: infinite in the simplest case", 8, bold=True); f.text(508, 20, "angles add to\nless than 180°", 7.5); f.text(508, 46, "Ω_{total} < 1", 8)
f.save("44C-02")

# 44C-03 Distance measures.
f = Fig()
a = f.graph((.1, 1100), (0, 50), "redshift z", "10^9 light-years", ((.1, "0.1"), (1, "1"), (10, "10"), (100, "100"), (1090, "1090")), (0, 20, 40), logx=True)
a.curve(comoving, count=60); a.curve(lookback, dash=1, count=60)
a.text(7, 33, "distance today", "e"); a.text(28, 6, "travel time of the light × c"); a.dots([(1090, CMB), (1090, lookback(1090))])
f.save("44C-03")

# 44C-04 From braking to accelerating.
f = Fig()
a = f.graph((0, 25), (.8, 2), "time since the start [Gyr]", "stretch speed", (0, 7.7, 13.8, 20), (1, 1.5, 2))
period = [(quad(lambda u: 1 / sqrt(OR / u ** 2 + OM / u + OL * u * u), 1e-9, s)[0] / H0 / GYR, sqrt(OR / s ** 2 + OM / s + OL * s * s)) for s in span(.02, 2.2, 160)]
a.data([p for p in period if p[0] < 25]); a.vline(13.8, 1, .5); a.text(2.2, 1.6, "matter and radiation\nslow it down"); a.text(13.4, 1.8, "today", "e"); a.text(24.6, 1.02, "dark energy\nspeeds it up", "e")
def evaluate_44c_04(p: Point):
    return p[1]
a.dots([(min(period, key=evaluate_44c_04))])
f.save("44C-04")
