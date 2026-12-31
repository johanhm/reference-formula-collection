"""Draw SI unit and dimension figures (02A, 02B)."""

from __future__ import annotations

from collections.abc import Iterable
from math import cos, log10, pi, sin

from figkit import WIDE, Fig, span

C, NA, KB, G0 = 299792458, 6.02214076e23, 1.380649e-23, 9.80665

# ---- 02A
f = Fig(WIDE)
def x_02a_01(e: float):
    return 22 + 11.0 * (e + 18)
paper_x = x_02a_01
f.arrow(12, 56, 531, 56, 1); f.text(527, 69, "length [m]", 7.5, "e")
for e in range(-18, 28):
    f.line(paper_x(e), 53 if e % 3 == 0 else 54.5, paper_x(e), 56, .6)
for e, p in zip(range(-18, 28, 3), ["am", "fm", "pm", "nm", "µm", "mm", "m", "km", "Mm", "Gm", "Tm", "Pm", "Em", "Zm", "Ym"] + [""]):
    f.text(paper_x(e), 48, p, 7.5, bold=e == 0); f.text(paper_x(e), 66, f"10^{{{e}}}".replace("-", "−") if e else "1", 7) if e < 25 else None
items = ((1.7e-15, "proton", 0), (1.06e-10, "hydrogen\natom", 0), (1e-7, "virus", 0), (7e-5, "hair\nthickness", 0), (1.7, "person", 0), (1.274e7, "Earth", 0), (1.392e9, "Sun", 1), (1.496e11, "distance\nto the Sun", 0), (9.461e15, "light-year", 0), (9e20, "Milky Way", 0), (8.8e26, "visible\nuniverse", 0),
         (5.5e-7, "visible\nlight", 1), (.02, "coin", 1), (2e-9, "DNA", 1), (8.85e3, "Mt. Everest", 1), (4.04e16, "nearest star", 1), (2.4e22, "distance to\nAndromeda", 1))
for v, s, low in items:
    x = paper_x(log10(v)); f.dot(x, 56, 2.2)
    if low:
        f.line(x, 69, x, 78, .5); f.text(x, 87, s, 7.5)
    else:
        rows = s.count("\n"); f.line(x, 38, x, 41, .5); f.line(x, 27, x, 38, .5); f.text(x, 23 - 8.5 * rows, s, 7.5)
f.save("02A-01")

f = Fig()
D = (("speed", (1, 0, -1, 0, 0, 0, 0), "m/s"), ("force", (1, 1, -2, 0, 0, 0, 0), "N"), ("pressure", (-1, 1, -2, 0, 0, 0, 0), "Pa"), ("energy", (2, 1, -2, 0, 0, 0, 0), "J"), ("voltage", (2, 1, -3, -1, 0, 0, 0), "V"), ("entropy", (2, 1, -2, 0, -1, 0, 0), "J/K"), ("illuminance", (-2, 0, 0, 0, 0, 0, 1), "lx"))
for k, (s, u) in enumerate(zip("LMTIΘNJ", ["m", "kg", "s", "A", "K", "mol", "cd"])):
    x = 80 + 22 * k; f.text(x + 11, 8, s, 8, bold=True); f.text(x + 11, 16.5, u, 7)
for i, (nm, ex, u) in enumerate(D):
    y = 20 + 10.2 * i; f.text(74, y + 7.6, nm, 7.5, "e"); f.text(242, y + 7.6, u, 7.5, "m")
    for k, e in enumerate(ex):
        f.box(80 + 22 * k, y, 22, 10.2, str(e).replace("-", "−") if e else "", "gg" if e > 0 else "h1" if e < 0 else "w", 7.5, .5)
        if e < 0:
            f.rect(80 + 22 * k + 6, y + 1.5, 10, 7.2, "w", 0); f.text(80 + 22 * k + 11, y + 7.5, f"−{-e}", 7.5)
f.save("02A-02")


def apple(f: Fig, x: float, y: float, r: float =6):
    f.path(f"M{x} {y - r * .7}C{x + r * 1.5} {y - r * 1.5} {x + r * 1.4} {y + r} {x} {y + r * .95}C{x - r * 1.4} {y + r} {x - r * 1.5} {y - r * 1.5} {x} {y - r * .7}Z", .9, 0, "g"); f.path(f"M{x} {y - r * .7}Q{x + 1} {y - r * 1.3} {x + 3} {y - r * 1.6}", .9)


f = Fig()
assert abs(.102 * G0 - 1) < .001
apple(f, 33, 24); f.arrow(33, 31, 33, 56, 1.4); f.text(38, 50, "1 N", 7.5, "s"); f.text(33, 9, "102 g apple", 7.2)
f.poly([(74, 50), (90, 34), (128, 34), (112, 50)], .9, 0, "g", True)
for i in range(4):
    for j in range(3):
        x, y = 84 + 9.5 * i + 5.3 * j, 47 - 5.3 * j; f.arrow(x, y - 12, x, y, .6, s=2.6)
f.text(99, 9, "spread on 1 m²", 7.2); f.text(93, 59, "1 m", 7); f.text(126, 46, "1 m", 7, "s")
f.line(146, 56, 192, 56, .9); apple(f, 160, 49, 5); apple(f, 160, 21, 5); f.arrow(174, 54, 174, 21, .8, both=True, s=3.5); f.text(179, 41, "1 m", 7.5, "s"); f.arrow(160, 40, 160, 28, .8, s=3); f.text(164, 9, "lifted by 1 m", 7.2)
f.circle(231, 35, 18, "w", 1)
for k in range(12):
    a = k * pi / 6; f.line(231 + 15 * cos(a), 35 + 15 * sin(a), 231 + 17.5 * cos(a), 35 + 17.5 * sin(a), .6)
f.poly([(231, 35), (231, 20), (231 + 15 * sin(pi / 6), 35 - 15 * cos(pi / 6))], 0, 0, "gg", True); f.arrow(231, 35, 231 + 14 * sin(pi / 6), 35 - 14 * cos(pi / 6), .9, s=3.5); f.line(231, 35, 231, 20, .7); f.text(231, 9, "in 1 s", 7.2)
for x, s, n_ in ((33, "N = kg m/s²", "force"), (99, "Pa = N/m²", "pressure"), (165, "J = N m", "work, energy"), (231, "W = J/s", "power")):
    f.text(x, 74, s, 7.8, bold=True); f.text(x, 86, n_, 7.5, ital=True)
f.save("02A-03")

f = Fig()
map_point = {"W": (22, 15, "power"), "V": (92, 15, "voltage"), "Ω": (162, 15, "resistance"), "S": (232, 15, "conductance"), "Wb": (92, 46, "magnetic flux"), "H": (162, 46, "inductance"), "T": (22, 46, "flux density"), "A": (22, 77, "current"), "C": (92, 77, "charge"), "F": (162, 77, "capacitance")}
for a, b, s in (("W", "V", "÷ A"), ("V", "Ω", "÷ A"), ("Ω", "S", "1/x"), ("Wb", "H", "÷ A"), ("Wb", "T", "÷ m²"), ("A", "C", "× s"), ("C", "F", "÷ V")):
    (x, y, _), (X_, Y_, _) = map_point[a], map_point[b]; d = 1 if X_ > x else -1; f.arrow(x + 15 * d, y, X_ - 15 * d, Y_, .8, s=4); f.text((x + X_) / 2, y - 3, s, 7.5)
f.flow([(104, 22), (104, 39)], .8, s=4); f.text(108, 33, "× s", 7.5, "s")
for s, (x, y, nm) in map_point.items():
    f.box(x - 14, y - 7, 28, 14, s, "gg" if s == "A" else "g", 8.5, bold=True); f.text(x if s not in ("V",) else x - 8, y + 14.5, nm, 7, ital=True)
f.text(192, 80, "dark: SI base unit", 7, "s", ital=True); f.save("02A-04")


def ruler(f: Fig, x0: float, x1: float, y: float, up: Iterable[tuple[float, str]], lo: Iterable[tuple[float, str]], name_up: str, name_lo: str):
    """Double scale: up and lo are lists of (fraction, label)."""
    f.line(x0, y, x1, y, 1)
    for t, s in up:
        x = x0 + (x1 - x0) * t; f.line(x, y, x, y - 4, .7); f.text(x, y - 6, s, 7.2)
    for t, s in lo:
        x = x0 + (x1 - x0) * t; f.line(x, y, x, y + 4, .7); f.text(x, y + 11, s, 7.2)
    f.text(x1 + 8, y - 6, name_up, 7.5, "s"); f.text(x1 + 8, y + 11, name_lo, 7.5, "s")


f = Fig()
ruler(f, 16, 222, 22, [(v / 126, str(v)) for v in range(0, 121, 20)], [(v / 35, str(v)) for v in range(0, 36, 5)], "km/h", "m/s"); f.line(16 + 206 * 90 / 126, 8, 16 + 206 * 90 / 126, 22, .6, 1); f.dot(16 + 206 * 90 / 126, 22, 2.2); f.text(16 + 206 * 90 / 126, 6, "90", 7.2)
f.text(119, 44, "one factor: both scales start at zero", 7.2, ital=True)
T0, T1 = -40, 110
def q(c: float):
    return (c - T0) / (T1 - T0)
ruler(f, 16, 222, 66, [(q(v), str(v).replace("-", "−")) for v in range(-40, 101, 20)], [(q(k - 273.15), str(k)) for k in range(240, 381, 20)], "°C", "K"); f.text(119, 89, "same step size, but the zero points differ by 273.15", 7.2, ital=True); f.save("02A-05")

f = Fig()
cols = ((26, "*s*", "m", None, "m"), (98, "*v*_0 *t*", "m/s", "s", "m"), (190, "½ *a* *t*^2", "m/s²", "s²", "m"))
for x, s, u, t, r in cols:
    f.text(x, 14, s, 10); f.rect(x - (20 if t is None else 34), 22, 40 if t is None else 68, 20, "l", .8, r=4)
    if t is None:
        f.text(x, 35, u, 8.5)
    else:
        f.text(x - 14, 35, u, 8.5); f.text(x + 5, 35, "·", 9); f.text(x + 18, 35, t, 8.5); f.line(x - 12, 37, x - 5, 27, .8); f.line(x + 13, 37, x + 24, 27, .8)
    f.arrow(x, 43, x, 54, .8, s=4); f.text(x, 64, r, 9, bold=True)
for y, sz in ((14, 10), (35, 9), (64, 9)):
    f.text(54, y, "=", sz); f.text(144, y, "+", sz)
f.text(228, 64, "✓", 9)
f.line(14, 72, 248, 72, .4); f.text(14, 86, "*v*_0 *t* + *a* *t*:  m + m/s", 8, "s"); f.text(116, 86, "cannot be added, so the formula is wrong", 7.5, "s", ital=True); f.save("02A-06")

f = Fig()
def cd(r: float):
    return 24 / r * (1 + .15 * r ** .687) + .42 / (1 + 42500 * r ** -1.16)
a = f.graph((.1, 2e5), (.1, 1000), "Reynolds number Re = ρUD/μ", "drag coefficient", [(10.0 ** k, f"10^{{{k}}}".replace("-", "−") if k else "1") for k in range(-1, 6)], [(10.0 ** k, f"10^{k}" if k > 1 else ("0.1", "1", "10")[k + 1]) for k in range(-1, 4)], logx=True, logy=True)
a.curve(cd); a.curve(lambda r: 24 / r, .1, 60, .8, 1)
pts = ((1260 * .1 * .005 / 1.4, "5 mm ball in glycerin", 1.6, 1.25, "s"), (998 * .3 * .01 / 1.0e-3, "10 mm ball in water", .35, 4.5, "m"), (1.2 * 10 * .22 / 1.8e-5, "football in air", 1.2, 2.3, "e"))
for r, s, kx, ky, an in pts:
    a.dots([(r, cd(r))], 2.6, "w"); a.text(r * kx, cd(r) * ky, s, an)
a.text(4, 1.4, "24/Re", "e"); f.save("02A-07")

# ---- 02B
f = Fig()
f.line(10, 26, 74, 26, 1.4); f.line(10, 62, 74, 62, 1.4); f.arrow(30, 27, 30, 61, 1); f.text(42, 21, "upper level", 7.2); f.text(42, 73, "lower level", 7.2); f.text(36, 47, "Δ*E* = *h* Δν", 8, "s")
f.wave(80, 44, 112, 44, 3, 4, arrow=True); f.text(96, 34, "*ν*", 8)
pts = [(122 + x, 40 - 15 * sin(2 * pi * x / 24)) for x in span(0, 100, 260)]; f.poly(pts, 1.1); f.line(120, 40, 226, 40, .4); f.text(238, 43, "…", 10)
f.line(122, 14, 122, 62, .5, 1); f.line(146, 14, 146, 62, .5, 1); f.arrow(122, 18, 146, 18, .7, both=True, s=3); f.text(152, 20.5, "1 period", 7.2, "s"); f.arrow(122, 68, 256, 68, .9, both=True, s=4); f.text(188, 80, "9 192 631 770 periods = 1 s", 8, bold=True); f.save("02B-01")

f = Fig()
f.box(6, 28, 30, 22, "light\nsource", "g", 7)
for i, x in enumerate((60, 118, 176)):
    f.poly([(x + u, 39 - 9 * sin(u * 1.4) * (sin(pi * u / 20)) ** 2) for u in span(0, 20, 70)], .9)
f.arrow(38, 39, 226, 39, .4, s=4); f.rect(228, 24, 6, 30, "gg", .9); f.text(231, 19, "detector", 7.2); f.text(132, 19, "vacuum", 7.5, ital=True)
f.line(36, 54, 36, 68, .5); f.line(228, 54, 228, 68, .5); f.arrow(36, 64, 228, 64, .9, both=True, s=4); f.text(132, 61, "1 m", 8.5, bold=True, bg=True); f.text(132, 80, f"travel time 1/299 792 458 s ≈ {1e9 / C:.3f} ns", 8)
assert f"{1e9 / C:.3f}" == "3.336"
f.save("02B-02")

f = Fig()
for x, s, eq in ((4, "1  weighing", "*m g* = *B l I*"), (134, "2  moving", "*U* = *B l v*")):
    f.text(x + 2, 9, s, 7.8, "s", bold=True); cx = x + 58
    f.arc(cx, 34, 17, 0, 180, 1); f.dot(cx, 34, 1.6); f.line(cx, 34, cx - 17, 34, .5); f.line(cx, 34, cx + 17, 34, .5); f.line(cx - 17, 34, cx - 17, 52, .8); f.line(cx + 17, 34, cx + 17, 52, .8)
    f.poly([(cx - 29, 52), (cx - 5, 52)], 1.4)
    if x < 100:
        f.box(cx - 24, 42, 14, 10, "*m*", "gg", 7.5); f.arrow(cx - 17, 53, cx - 17, 70, 1.1, s=4); f.text(cx - 21, 66, "*m g*", 8, "e")
    else:
        f.arrow(cx - 34, 42, cx - 34, 62, .8, both=True, s=3.5); f.text(cx - 38, 55, "*v*", 8.5, "e")
    f.rect(cx + 5, 52, 24, 8, "w", .9)
    for k in range(5):
        f.line(cx + 7 + 4.4 * k, 52, cx + 9 + 4.4 * k, 60, .5)
    f.rect(cx - 1, 50, 5, 14, "h1", .7); f.rect(cx + 30, 50, 5, 14, "h1", .7); f.text(cx + 39, 60, "coil in a\nfield *B*", 7, "s")
    f.text(cx, 80, eq, 9)
f.text(131, 91, "both together: *m g v* = *U I*", 7.8, bold=True); f.save("02B-03")

f = Fig()
f.rect(14, 28, 226, 30, "l", 1); f.ellipse(240, 43, 5, 15, "g", 1); f.path("M14 28A5 15 0 0 0 14 58", 1)
f.path("M126 28A5 15 0 0 1 126 58A5 15 0 0 1 126 28Z", 1.1, 1, "w")
for x, y in ((34, 37), (62, 50), (88, 36), (108, 49), (150, 38), (176, 51), (200, 37), (222, 49)):
    f.node(x, y, 4.6, "−", "w", 8, .8); f.arrow(x - 5, y, x - 14, y, .7, s=3)
f.arrow(74, 18, 178, 18, 1.3); f.text(126, 13, "current *I* = Δ*Q*/Δ*t* (direction of positive charge)", 7.5); f.arrow(178, 69, 74, 69, .9, 1); f.text(126, 80, "electrons move the other way", 7.5, ital=True)
assert round(1 / 1.602176634e-19 / 1e18, 2) == 6.24
f.save("02B-04")

f = Fig()
for x0, s, L in ((4, "cold: slow", 7), (64, "hot: fast", 17)):
    f.rect(x0, 18, 52, 52, "l", .9); f.text(x0 + 26, 12, s, 7.5)
    for x, y, u, v in ((12, 14, 1, .1), (36, 12, -.7, .7), (40, 34, -.3, -1), (13, 40, .6, -.8), (30, 42, .8, .6 if L < 10 else -.5)):
        f.dot(x0 + x, 18 + y, 2.4); f.arrow(x0 + x, 18 + y, x0 + x + L * u, 18 + y + L * v, .8, s=3.2)
f.text(60, 84, "mean energy per atom 3/2 *k*_B*T*", 7.5)
def x_02b_05(T: float):
    return 136 + .285 * T
paper_x = x_02b_05
f.arrow(136, 46, 256, 46, 1)
for T, s, up in ((0, "0 K\nnothing colder", 1), (77.4, "77 K\nnitrogen boils", 0), (273.15, "273.15 K\nwater freezes", 1), (373.12, "373.1 K\nwater boils", 0)):
    f.line(paper_x(T), 42, paper_x(T), 50, 1); f.text(max(paper_x(T), 160) if T == 0 else paper_x(T) - (8 if T > 300 else 0), 26 if up else 62, s, 7.2)
f.text(196, 88, "absolute temperature", 7.2, ital=True); f.save("02B-05")

f = Fig()
k = 2.0  # units per cm
gas = (8.314462618 * 273.15 / 1e5 * 1e6) ** (1 / 3)
assert abs(gas ** 3 / 1000 - 22.71) < .01
for x, edge, s, m, fl in ((14, (12.011 / 2.26) ** (1 / 3), "graphite", "12.0 g", "gg"), (64, (18.015 / .998) ** (1 / 3), "water", "18.0 g", "l"), (110, (55.845 / 7.874) ** (1 / 3), "iron", "55.8 g", "gg"), (166, gas, "any ideal gas", "at 0 °C, 100 kPa:\n22.7 L", "w")):
    e = edge * k; d = e * .3; y = 77
    f.poly([(x, y - e), (x + d, y - e - d), (x + e + d, y - e - d), (x + e + d, y - d), (x + e, y), (x, y)], .8, 0, fl, True); f.line(x, y - e, x + e, y - e, .7); f.line(x + e, y - e, x + e, y, .7); f.line(x + e, y - e, x + e + d, y - e - d, .7)
    if edge < 10:
        f.text(x + e / 2, 64, m, 7.5); f.text(x + e / 2, 89, s, 7.5)
    else:
        f.text(x + e / 2, 47, s + "\n" + m, 7.2)
        for px, py in ((7, 7), (30, 5), (50, 9), (8, 46), (49, 45), (28, 51), (40, 14), (18, 14)):
            f.circle(x + px, y - e + py, 1.3, "k", 0)
f.text(66, 16, "each block holds\n6.022 × 10^{23} atoms or molecules", 7.8); f.text(66, 40, "(drawn to the same scale)", 7.2, ital=True); f.save("02B-06")

f = Fig()
th = 32.77 * pi / 180  # half angle of a cone with 1 sr
assert abs(2 * pi * (1 - cos(th)) - 1) < 1e-3
R = 74; x0, y0 = 12, 46
xe, ye = x0 + R * cos(th), R * sin(th)
f.poly([(x0, y0), (xe, y0 - ye)] + [(x0 + R * cos(t), y0 - R * sin(t)) for t in span(th, -th, 30)] , .9, 0, "l", True); f.ellipse(xe, y0, 9, ye, "g", .8); f.dot(x0, y0, 3); f.arrow(x0, y0, x0 + R + 26, y0, .9); f.arc(x0, y0, 20, -32.77, 32.77, .7); f.text(x0 + 22, y0 - 4, "Ω = 1 sr", 7.2, "s"); f.text(xe, y0 - 14, "area\n*r*^2", 7) ; f.text(40, 22, "*r*", 8.5)
V = dict(zip(range(400, 710, 10), (.0004, .0012, .004, .0116, .023, .038, .060, .091, .139, .208, .323, .503, .710, .862, .954, .995, .995, .952, .870, .757, .631, .503, .381, .265, .175, .107, .061, .032, .017, .0082, .0041)))
a = f.axes(158, 10, 94, 54, (400, 700), (0, 1.05), "wavelength [nm]", "", (400, 500, 600, 700), (0, 1)); a.fill(list(V.items()), 0, "g"); a.data(list(V.items()), 1.1); f.line(a.X(555), a.Y(0), a.X(555), a.Y(1), .7, 1); a.text(614, .93, "555 nm =\n540 THz", "s", 7.2); f.text(146, 38, "eye response", 7.2, rot=-90)
assert round(C / 540e12 * 1e9) == 555
f.save("02B-07")

f = Fig()
f.rect(6, 4, 146, 58, None, .7, 1, r=6)
map_point = {"s": (28, 36, "Δν_{Cs}"), "m": (78, 36, "*c*"), "kg": (128, 36, "*h*"), "K": (190, 19, "*k*_B"), "cd": (190, 51, "*K*_{cd}"), "A": (28, 80, "*e*"), "mol": (100, 80, "*N*_A")}
f.arrow(39, 36, 66, 36, 1); f.arrow(89, 36, 116, 36, 1); f.bend(34, 26, 78, 0, 121, 26, 1); f.arrow(28, 47, 28, 68, 1); f.arrow(152, 27, 178, 20.5, 1); f.arrow(152, 43, 178, 49.5, 1)
for u, (x, y, c) in map_point.items():
    f.node(x, y, 11, u, "gg" if u == "s" else "w", 9, 1, bold=True)
    if u in "ms kg":
        f.text(x + (14 if u == "s" else 0), y + (18 if u == "s" else 20), c, 8.5)
    else:
        f.text(x + 15, y + 3, c, 8.5, "s")
f.text(218, 38, "both need\ns, m and kg", 7.2, "s", ital=True); f.text(132, 83, "only a number, needs no other unit", 7.2, "s", ital=True); f.save("02B-08")
