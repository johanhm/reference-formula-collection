"""Draw machine-element (45A) and manufacturing (45B) figures."""

from __future__ import annotations

from math import cos, exp, log, pi, sin, sqrt

from figkit import Fig, Fill, Point, span


def gear(f: Fig, cx: float, cy: float, z: int, m: float, rot: float =0.0, fill: Fill ="g"):
    """Simplified trapezoid-flank gear outline: correct pitch, addendum m and dedendum 1.25 m."""
    r, p, pts = z * m / 2, 2 * pi / z, list[Point]()
    for k in range(z):
        c = rot + k * p
        for da, rr in ((-.36, -1.25), (-.25, 0), (-.13, 1), (.13, 1), (.25, 0), (.36, -1.25)):
            pts.append((cx + (r + rr * m) * cos(c + da * p), cy + (r + rr * m) * sin(c + da * p)))
    f.poly(pts, .9, 0, fill, True); f.circle(cx, cy, r, None, .5, 3); f.circle(cx, cy, 4, "w", .9)


f = Fig()
m = 3.4
gear(f, 48, 47, 12, m, 0, "gg"); gear(f, 48 + 18 * m, 47, 24, m, pi + pi / 24, "g")
f.text(48, 91, "1: *z*_1 = 12", 7.5); f.text(172, 91, "2: *z*_2 = 24", 7.5, "s"); f.text(172, 30, "ratio *i* = 2:", 7.5, "s", bold=True); f.text(172, 43, "half the speed,\nalmost twice the torque", 7.5, "s"); f.arc(48, 47, 33, 150, 210, 1, arrow=True); f.text(172, 70, "dash-dot: pitch circles", 7.5, "s", ital=True); f.save("45A-01")

f = Fig()
f.poly([(30, 82), (50, 74), (60, 44), (69, 16), (91, 16), (100, 44), (110, 74), (130, 82)], 1.1, 0, "g"); f.line(50, 74, 110, 74, .7, 1); f.arrow(132, 26, 98, 26, 1.5); f.text(136, 29, "*F*_t", 9, "s")
f.dot(108, 71, 2.6); f.text(136, 58, "highest tension at the root,\non the loaded side:", 7.5, "s"); f.text(136, 82, "cracks start here", 7.5, "s", bold=True); f.arrow(134, 74, 112, 71, .7); f.save("45A-02")

f = Fig()
a = f.graph((.04, 1), (1, 1e4), "load ratio P/C", "life [10^6 rev]", ((.05, "0.05"), (.1, "0.1"), (.2, "0.2"), (.5, "0.5"), (1, "1")), [(10.0 ** e, f"10^{e}" if e else "1") for e in range(5)], logx=True, logy=True)
a.curve(lambda x: x ** -3); a.curve(lambda x: x ** (-10 / 3), dash=1); a.dots([(.1, 1000)], 2); a.text(.115, 1500, "P = 0.1 C: 10^9 revolutions"); a.text(.09, 45, "ball (solid)", "e"); a.text(.42, 45, "roller (dashed)"); f.save("45A-03")

f = Fig()
def x_45a_04(v: float):
    return 24 + 1.9 * v
def y_45a_04(v: float):
    return 84 - .75 * v
X, Y = x_45a_04, y_45a_04
f.arrow(24, 84, 24, 4, .8); f.arrow(24, 84, 190, 84, .8); f.text(190, 79, "length change", 7.5, "e"); f.text(28, 9, "force", 7.5, "s")
f.line(X(0), Y(0), X(48), Y(84), 1.4); f.line(X(36), Y(63), X(56), Y(0), 1.4); f.line(X(0), Y(63), X(36), Y(63), .5, 1); f.dot(X(36), Y(63), 2.2)
xb = 41; Fb = xb * 63 / 36; Fm = 63 * (1 - (xb - 36) / 20); f.arrow(X(xb), Y(Fm), X(xb), Y(Fb), 1.2, both=True); f.text(X(xb) + 7, Y((Fb + Fm) / 2) + 3, "*F*_A", 8.5, "s"); f.text(20, Y(63) + 3, "*F*_i", 8.5, "e"); f.text(X(18), Y(47), "bolt", 7.5, "e"); f.text(X(50), Y(26), "clamped parts", 7.5, "s")
f.text(180, 20, "outer load *F*_A:", 7.5, "s", bold=True); f.text(180, 32, "small part adds to the\nbolt, most only relieves\nthe clamped parts", 7.5, "s"); f.save("45A-04")

f = Fig()
f.rect(30, 14, 200, 9, "g", .9); f.line(20, 18.5, 240, 18.5, .4, 3)
for x in (50, 210):
    f.poly([(x, 23), (x - 5, 32), (x + 5, 32)], .9, 0, "w", True)
f.rect(122, 5, 16, 27, "gg", .9); f.arrow(130, -4, 130, 5, 1); f.arc(236, 18.5, 9, -60, 60, 1, arrow=True); f.text(250, 22, "*T*", 8.5)
f.line(30, 60, 230, 60, .5); f.poly([(50, 60), (130, 40), (210, 60)], 1.1, 0, "g", True); f.text(26, 58, "*M*", 8.5, "e"); f.line(30, 86, 230, 86, .5); f.poly([(130, 86), (130, 72), (230, 72), (230, 86)], 1.1, 0, "g", True); f.text(26, 84, "*T*", 8.5, "e"); f.line(130, 32, 130, 86, .5, 1); f.text(120, 84, "critical section", 7.5, "e", ital=True); f.save("45A-05")

f = Fig()
f.line(30, 10, 80, 10, 1.4); f.line(30, 80, 80, 80, 1.4)
n = 6; pts = [(55 + 20 * cos(2 * pi * u), 16 + 58 * u / n + 3 * sin(2 * pi * u)) for u in span(0, n, 400)]
f.poly(pts, 2.6)
f.arrow(55, 0, 55, 10, 1.2); f.text(62, 7, "*F*", 8.5, "s"); f.arrow(35, 89, 75, 89, .7, both=True, s=3); f.text(84, 92, "*D*", 8.5, "s"); f.text(92, 44, "wire *d*,\n*n* coils", 7.5, "s")
a = f.axes(166, 10, 84, 62, (0, 1), (0, 1.1), "deflection", "force", (), ()); f.poly([(a.X(0), a.Y(0)), (a.X(.8), a.Y(.8)), (a.X(.8), a.Y(0))], 0, 0, "g", True)
a.curve(lambda x: x, 0, 1); a.text(.52, .2, "½ *k* *x*^2", size=8); a.text(.3, .72, "slope *k*", "m"); f.save("45A-06")

f = Fig()
f.circle(48, 46, 26, "w", 1.1); f.circle(150, 46, 15, "g", 1.1); al = 11 / 102
f.line(48 + 26 * sin(al), 46 - 26 * cos(al), 150 + 15 * sin(al), 46 - 15 * cos(al), 1.8); f.line(48 + 26 * sin(al), 46 + 26 * cos(al), 150 + 15 * sin(al), 46 + 15 * cos(al), .9); f.arc(48, 46, 26, 84, 276, 1.8); f.arc(150, 46, 15, -84, 84, 1.8)
f.dot(48, 46); f.dot(150, 46); f.text(98, 18, "loose side *F*_2", 7.5) ; f.text(98, 80, "tight side *F*_1", 7.5); f.arc(150, 46, 8, -84, 84, .6, arrow=True); f.text(150, 74, "θ", 9)
a = f.axes(196, 12, 58, 58, (0, 270), (0, 5), "θ [°]", "", (0, 180), (1, 3, 5)); a.curve(lambda q: exp(.3 * q * pi / 180)); f.text(225, 8, "*F*_1/*F*_2, μ = 0.3", 7.5); f.save("45A-07")

f = Fig()
def Yz(v: float):
    return 48 - 1.02 * v
f.line(26, Yz(0), 250, Yz(0), .9); f.text(22, Yz(0) + 2.5, "0", 7.5, "e"); f.line(26, 8, 26, 80, .5); f.text(10, 48, "deviation [µm]", 7.5, rot=-90)
for x, lo, hi, s, fl, lab in ((40, 0, 21, "hole H7", "h1", ""), (94, -20, -7, "g6", "g", "clearance:\nturns freely"), (148, 2, 15, "k6", "g", "transition:\nlocated"), (202, 22, 35, "p6", "g", "interference:\npressed in")):
    f.rect(x, Yz(hi), 40, Yz(lo) - Yz(hi), fl, .9); f.text(x + 20, 80 if x > 40 else 60, lab, 7.2); f.text(x + 20, Yz(hi) - 3, f"{s}: {hi:+d}/{lo:+d}".replace("-", "−").replace("+0", "0"), 7.5, bold=True, bg=True)
f.save("45A-08")

# ---- 45B
f = Fig()
f.rect(20, 14, 120, 40, "g", .9); 
f.rect(140, 22, 84, 24, "g", .9); f.line(8, 34, 240, 34, .4, 3); f.arc(14, 34, 12, 130, 230, 1, arrow=True); f.poly([(140, 46), (146, 50), (166, 50), (166, 78), (146, 78)], 1, 0, "gg", True)
f.arrow(144, 66, 118, 66, 1.2); f.text(116, 69, "feed *f*", 7.5, "e"); f.text(156, 88, "tool", 7.5); f.line(140, 54, 184, 54, .4, 1); f.arrow(178, 46, 178, 54, .7, both=True, s=2.5); f.text(184, 54, "*a*_p", 8, "s"); f.arrow(60, 14, 60, 54, .6, both=True, s=3); f.text(64, 28, "*d*", 8.5, "s"); f.save("45B-01")

f = Fig()
a = f.graph((50, 400), (1, 300), "cutting speed [m/min]", "tool life [min]", (50, 100, 200, 400), (1, 10, 100), logx=True, logy=True)
for i, (nn, C, s, x, y, an) in enumerate(((.125, 70, "high-speed steel", 68, 4, "s"), (.25, 300, "carbide", 190, 11, "s"), (.45, 900, "ceramic", 290, 30, "s"))):
    a.data([(v, (C / v) ** (1 / nn)) for v in span(50, 400, 400) if 1 <= (C / v) ** (1 / nn) <= 300], 1.2, i); a.text(x, y, s, an)
f.save("45B-02")

f = Fig()
r, ff = 40, 46
for k in range(4):
    cx = 48 + ff * k; f.poly([(cx + u, 44 + r - sqrt(r * r - u * u) - (r - sqrt(r * r - (ff / 2) ** 2)) ) for u in span(-ff / 2, ff / 2, 30)], 1.3)
h = r - sqrt(r * r - (ff / 2) ** 2)
f.line(18, 44, 216, 44, .5, 1); f.line(18, 44 - h, 216, 44 - h, .5, 1); f.arrow(210, 44 - h, 210, 44, .7, both=True, s=2.5); f.text(217, 44 - h / 2 + 3, "*R*_z", 8.5, "s"); f.arrow(71, 56, 117, 56, .7, both=True, s=3); f.text(94, 67, "feed *f*", 7.5)
f.text(120, 84, "example *f* = 0.2 mm, *r* = 0.8 mm: *R*_z ≈ 6.3 µm", 7.5); f.text(120, 18, "tool nose radius *r* leaves arcs", 7.5, ital=True); f.save("45B-03")

f = Fig()
f.rect(14, 14, 130, 74, "dots", .7); f.rect(30, 52, 100, 20, "g", .9); f.rect(92, 14, 30, 42, "g", .9)
f.text(60, 65, "part", 8, bg=False); f.text(107, 30, "riser", 8); f.rect(40, 14, 9, 38, "g", .9); f.text(44, 9, "sprue", 7.5)
f.text(154, 24, "the thickest section\nfreezes last and\nfeeds the shrinkage", 7.5, "s"); f.text(154, 64, "choose the riser:\n*V*/*A* about 1.2 times\nthat of the part", 7.5, "s"); f.save("45B-04")

f = Fig()
R, t, cx, cy = 26, 18, 128, 16; section_angles = [pi / 2 + q * pi / 180 for q in range(0, 91, 3)]
def A_(rr: float):
    return [(cx + 70, cy + rr)] + [(cx + rr * cos(q), cy + rr * sin(q)) for q in section_angles] + [(cx - rr, cy - 12)]
f.poly(A_(R) + A_(R + t)[::-1], 1, 0, "g", True); f.poly(A_(R + .42 * t), .8, 1); f.arrow(cx, cy, cx - R * cos(pi / 4), cy + R * sin(pi / 4), .8, s=3); f.text(cx - 5, cy + 16, "*R*", 8.5, "s"); f.dot(cx, cy, 1.5)
f.arrow(cx + 56, cy + R, cx + 56, cy + R + t, .7, both=True, s=2.5); f.text(cx + 60, cy + R + t / 2 + 3, "*t*", 8.5, "s"); f.text(78, 78, "stretched", 7.5, "e", ital=True); f.text(cx + 6, 32, "compressed", 7.5, "s", ital=True); f.text(cx + 40, 72, "dashed: neutral line\nkeeps its length", 7.5, "s"); f.save("45B-05")

f = Fig()
f.rect(24, 38, 214, 26, "w", .9); f.poly([(102, 38), (112, 64), (150, 64), (160, 38)], .6, 0, "l", True); f.poly([(112, 38), (124, 32), (138, 32), (150, 38), (138, 64), (124, 64)], .9, 0, "gg", True)
f.poly([(120, 8), (142, 8), (133, 22), (129, 22)], .8, 0, "w", True); f.line(131, 22, 131, 32, .8, 2); f.arrow(150, 14, 184, 14, 1); f.text(190, 17, "speed *v*", 7.5, "s")
f.arrow(80, 82, 116, 58, .6, s=3); f.text(76, 86, "molten zone", 7.5, "e"); f.arrow(180, 82, 154, 54, .6, s=3); f.text(184, 86, "heat-affected zone", 7.5, "s"); f.save("45B-06")

f = Fig()
a = f.graph((0, 5), (0, 50), "wall thickness [mm]", "cooling time [s]", yt=(0, 10, 20, 30, 40, 50))
def ct(s: float):
    return s * s / (pi ** 2 * .1) * log(4 / pi * (230 - 50) / (90 - 50))
a.curve(ct); a.dots([(2, ct(2)), (4, ct(4))], 2); a.text(2.1, ct(2) - 5, f"2 mm: {ct(2):.0f} s"); a.text(3.85, ct(4) + 1, f"4 mm: {ct(4):.0f} s", "e"); a.text(.2, 41, "melt 230 °C, mold 50 °C,\nremoval 90 °C, α = 0.1 mm²/s"); f.save("45B-07")

f = Fig()
cx, cy, r = 58, 46, 34; q = r / sqrt(2)
f.circle(cx, cy, r, "g", 1.1); f.rect(cx - q, cy - q, 2 * q, 2 * q, "w", .9, 1); f.line(cx - 42, cy, cx + 42, cy, .4, 3); f.line(cx, cy - 42, cx, cy + 42, .4, 3); f.dot(cx + 14, cy - 11, 2); f.line(cx, cy, cx + 14, cy - 11, .8); f.text(cx + 4, cy - 14, "δ", 9)
x = 124; f.rect(x, 12, 24, 16, "w", .9); f.circle(x + 12, 20, 4.6, None, .9); f.line(x + 5, 20, x + 19, 20, .7); f.line(x + 12, 13, x + 12, 27, .7); f.rect(x + 24, 12, 34, 16, "w", .9); f.text(x + 41, 23, "⌀0.2", 8.5); 
for i, s in enumerate("ABC"):
    f.rect(x + 58 + 18 * i, 12, 18, 16, "w", .9); f.text(x + 67 + 18 * i, 23, s, 8.5)
f.text(x, 43, "position within ⌀0.2 mm of the\nexact place, datums A, B, C", 7.5, "s"); f.text(x, 71, "the round zone has 57% more\narea than the inscribed square", 7.5, "s", bold=True); f.save("45B-08")
