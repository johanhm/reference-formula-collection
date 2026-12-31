"""Draw trigonometry, plane and solid geometry figures (05A, 05B, 05C)."""

from __future__ import annotations

from math import (
    acos,
    asin,
    atan,
    atan2,
    cos,
    degrees,
    hypot,
    pi,
    radians,
    sin,
    sqrt,
    tan,
)

from figkit import WIDE, Fig, Fill, Point, span


def right(f: Fig, x: float, y: float, u: Point, v: Point, s: float =5):
    """Right-angle mark at (x, y) between unit directions u and v (paper coordinates)."""
    f.poly([(x + s * u[0], y + s * u[1]), (x + s * u[0] + s * v[0], y + s * u[1] + s * v[1]), (x + s * v[0], y + s * v[1])], .7)


# ---- 05A trigonometry
f = Fig()
x, y, k = 14, 74, 20
f.poly([(x, y), (x + 4 * k, y), (x + 4 * k, y - 3 * k)], 1.2, 0, "l", True); right(f, x + 4 * k, y, (-1, 0), (0, -1)); f.arc(x, y, 20, 0, degrees(atan(.75)), .8); f.text(x + 27, y - 5, "*θ*", 9); f.text(x + 2 * k, y + 11, "adjacent *a* = 4", 7.5); f.text(x + 4 * k + 4, y - 1.5 * k + 6, "opposite\n*b* = 3", 7.5, "s"); f.text(x + 21, y - 2 * k + 2, "hypotenuse\n*c* = 5", 7.5, "m")
A, B, x, y = 46.0, 27.0, 170, 10; scale = A + B
f.rect(x, y, scale, scale, "g", 1); f.poly([(x + B, y), (x + scale, y + B), (x + A, y + scale), (x, y + A)], 1, 0, "w", True); f.text(x + scale / 2, y + scale / 2 + 3, "*c*^2", 10); f.text(x + B + A / 2, y - 3, "*a*", 8); f.text(x + B / 2, y - 3, "*b*", 8); f.text(x - 6, y + A / 2 + 3, "*a*", 8); f.text(x - 6, y + A + B / 2 + 3, "*b*", 8)
assert abs(scale * scale - 4 * A * B / 2 - (A * A + B * B)) < 1e-9
f.save("05A-01")

f = Fig()
cx, cy, r = 50, 47, 35
f.line(cx - 43, cy, cx + 45, cy, .6); f.line(cx, cy + 41, cx, cy - 43, .6); f.circle(cx, cy, r)
for t in (30, 45, 90, 0):
    f.dot(cx + r * cos(radians(t)), cy - r * sin(radians(t)), 1.6)
t = radians(60); X, Y = cx + r * cos(t), cy - r * sin(t)
f.line(cx, cy, X, Y, 1.2); f.line(X, Y, X, cy, 1.6); f.line(cx, cy, X, cy, 1.6); f.dot(X, Y, 2.4); f.arc(cx, cy, 11, 0, 60, .8); f.text(cx + 11.5, cy + 9, "cos *θ*", 7.5); f.text(X + 6.8, cy - 12.5, "sin *θ*", 7.5, rot=-90); f.text(X + 4, Y - 3, "(*x*, *y*)", 7.5, "s"); f.text(cx + 13.2, cy - 3, "*θ*", 7.5)
rows = (("*θ*", "0°", "30°", "45°", "60°", "90°"), ("rad", "0", "π/6", "π/4", "π/3", "π/2"), ("sin", "0", "½", "√2/2", "√3/2", "1"), ("cos", "1", "√3/2", "√2/2", "½", "0"), ("tan", "0", "1/√3", "1", "√3", "–"))
for i, row in enumerate(rows):
    for j, s in enumerate(row):
        f.box(112 + (0 if j == 0 else 22 + 25 * (j - 1)), 10 + 14.5 * i, 22 if j == 0 else 25, 14.5, s, "g" if i == 0 or j == 0 else "w", 7.5, .6)
f.save("05A-02")

f = Fig()
cx, cy, r = 38, 42, 28; t = radians(50); f.circle(cx, cy, r, "l"); f.line(cx - r - 3, cy, cx + r + 3, cy, .5); f.line(cx, cy - r - 3, cx, cy + r + 3, .5)
a = f.axes(92, cy - r * 1.2, 160, 2 * r * 1.2, (0, 2 * pi), (-1.2, 1.2), "", "", ((0, "0"), (pi / 2, "π/2"), (pi, "π"), (3 * pi / 2, "3π/2"), (2 * pi, "2π")), (-1, 0, 1)); a.hline(0, 0, .6); a.curve(sin, w=1.4); a.curve(cos, dash=1)
f.arrow(cx, cy, cx + r * cos(t), cy - r * sin(t), 1.3); f.line(cx + r * cos(t), cy - r * sin(t), a.X(t), cy - r * sin(t), .7, 2); f.dot(a.X(t), a.Y(sin(t)), 2.4); f.arc(cx, cy, 11, 0, 50, .8); f.text(cx + 15, cy - 4, "*θ*", 8); f.arc(cx, cy, r + 5, 100, 140, .8, arrow=True)
a.text(2.35, .83, "sin *θ*", "s", 7.8); a.text(4.6, .22, "cos *θ*", "e", 7.8); f.text(172, 91, "angle *θ* [rad]", 7.3); f.text(cx, 88, "rotating pointer", 7.3, ital=True); f.save("05A-03")

f = Fig()
cx, cy, r = 14, 70, 44; t = radians(52); f.arc(cx, cy, r, 0, 90, 1); f.line(cx, cy, cx + r + 6, cy, .6); f.line(cx, cy, cx, cy - r - 4, .6); f.line(cx, cy, cx + r, cy - r * tan(t), 1); f.line(cx + r, cy, cx + r, cy - r * tan(t), 2); f.line(cx + r * cos(t), cy, cx + r * cos(t), cy - r * sin(t), .8, 1); f.arc(cx, cy, 13, 0, 52, .8); f.text(cx + 18, cy - 6, "*θ*", 8); f.text(cx + r + 5, cy - 24, "tan *θ*", 8, "s"); f.text(cx + r / 2, cy + 10, "1", 8); right(f, cx + r, cy, (-1, 0), (0, -1), 4)
a = f.axes(122, 9, 130, 62, (-pi / 2, 3 * pi / 2), (-5, 5), "*θ* [rad]", "", ((-pi / 2, "−π/2"), (0, "0"), (pi / 2, "π/2"), (pi, "π"), (3 * pi / 2, "3π/2")), (-4, 0, 4)); a.hline(0, 0, .6)
for c in (0, pi):
    a.curve(tan, c - 1.44, c + 1.44, 1.3)
for c in (-pi / 2, pi / 2, 3 * pi / 2):
    a.vline(c, 1, .8)
a.curve(lambda v: v, -1.2, 1.2, .8, 2); f.save("05A-04")

f = Fig()
a = f.axes(26, 12, 56, 62, (-1, 1), (-pi / 2, pi), "", "", (-1, 0, 1), ((-pi / 2, "−π/2"), (0, "0"), (pi / 2, "π/2"), (pi, "π"))); a.curve(asin, w=1.4); a.curve(acos, dash=1); a.text(.2, -.62, "arcsin", "s", 7.5); a.text(-.55, 2.45, "arccos", "s", 7.5); a.hline(0, 0, .5)
a = f.axes(110, 12, 66, 62, (-6, 6), (-pi / 2, pi / 2), "", "", (-5, 0, 5), ((-pi / 2, "−π/2"), (0, "0"), (pi / 2, "π/2"))); a.curve(atan, w=1.4); a.hline(0, 0, .5); a.text(.9, .1, "arctan", "s", 7.5)
cx, cy, r = 222, 43, 20
f.line(cx - 30, cy, cx + 32, cy, .6); f.line(cx, cy - 30, cx, cy + 30, .6); px, py = cx - 21, cy - 16; f.arrow(cx, cy, px, py, 1.2); f.dot(px, py, 2); f.arc(cx, cy, 11, 0, degrees(atan2(16, -21)), .8, arrow=True); f.text(px, py - 5, "(*x*, *y*)", 7.5); f.text(cx + 14, cy - 11, "atan2", 7.5, "s"); f.text(cx, 84, "all four quadrants", 7.2, ital=True); f.text(cx + 16, cy + 18, "0 to −π", 7.2); f.save("05A-05")

f = Fig()
al, be, k = radians(33), radians(27), 82; ox, oy = 24, 80
Q = (cos(be) * cos(al), cos(be) * sin(al)); map_point = (cos(al + be), sin(al + be))
def t_05a_06(p: Point):
    return (ox + k * p[0], oy - k * p[1])
period = t_05a_06
r_value, scale = (Q[0], 0), (Q[0], map_point[1]); f.poly([period((0, 0)), period(r_value), period(scale), period((0, map_point[1]))], .6, 1, None, True); f.poly([period((0, 0)), period(r_value), period(Q)], 1, 0, "l", True); f.poly([period(map_point), period(scale), period(Q)], 1, 0, "gg", True); f.line(*period((0, 0)), *period(map_point), 1.4); f.dot(*period(map_point), 2)
assert abs(map_point[1] - (sin(al) * cos(be) + cos(al) * sin(be))) < 1e-12 and abs(map_point[0] - (Q[0] - sin(al) * sin(be))) < 1e-12
f.arc(ox, oy, 24, 0, 33, .8); f.arc(ox, oy, 28, 33, 60, .8); f.text(ox + 30, oy - 6, "*α*", 8); f.text(ox + 26, oy - 24, "*β*", 8); mx, my = period((map_point[0] / 2, map_point[1] / 2)); f.text(mx - 5, my - 2, "1", 8.5); ux, uy = period(Q); f.text(ox + .72 * (ux - ox) + 3.5, oy + .72 * (uy - oy) + 7, "cos *β*", 7.2, rot=-33)
f.text(period(r_value)[0] + 5, (period(r_value)[1] + uy) / 2 + 3, "sin *α* cos *β*", 7.5, "s"); f.text(period(r_value)[0] + 5, (period(scale)[1] + uy) / 2 + 3, "cos *α* sin *β*", 7.5, "s"); f.text((period(map_point)[0] + period(scale)[0]) / 2 + 9, period(scale)[1] - 3.5, "sin *α* sin *β*", 7.2); f.text((ox + period(r_value)[0]) / 2, oy + 10, "cos *α* cos *β*", 7.5)
f.text(174, 34, "height of the point:\nsum of two parts", 7.5, "s", ital=True); f.text(174, 62, "distance from the left:\ndifference of two parts", 7.5, "s", ital=True); f.save("05A-06")

f = Fig()
a = f.graph((0, 4 * pi), (-2.2, 3.6), "*t*", "cos 10*t* + cos 11*t*", ((0, "0"), (2 * pi, "2π"), (4 * pi, "4π")), (-2, 0, 2)); a.curve(lambda t: cos(10 * t) + cos(11 * t), w=.9, count=1500)
for s in (1, -1):
    a.curve(lambda t, *, s=s: s * 2 * abs(cos(t / 2)), dash=1, w=1.1)
a.text(pi, 2.7, "dashed: envelope 2 |cos ½*t*|", "m", 7.5); a.text(3 * pi, 2.7, "inside: fast cos 10.5*t*", "m", 7.5); f.save("05A-07")

f = Fig()
a__value, b_, C_ = (14, 74), (118, 74), (50, 16)
f.poly([a__value, b_, C_], 1.2, 0, "l", True); f.line(C_[0], C_[1], C_[0], 74, .8, 1); right(f, C_[0], 74, (1, 0), (0, -1), 4); f.text(C_[0] + 4, 52, "*h*", 8, "s")
def ang(p: Point, q: Point):
    return degrees(atan2(p[1] - q[1], q[0] - p[0]))
f.arc(*a__value, 15, 0, ang(a__value, C_), .8); f.arc(*b_, 17, ang(b_, C_), 180, .8); f.arc(*C_, 11, ang(C_, a__value) , ang(C_, b_), .8); f.text(a__value[0] + 21, a__value[1] - 6, "*α*", 8); f.text(b_[0] - 24, b_[1] - 4, "*β*", 8); f.text(C_[0] + 6, C_[1] + 20, "*γ*", 8)
f.text(66, 86, "*c*", 9); f.text(25, 42, "*b*", 9); f.text(92, 42, "*a*", 9)
cx, cy, r = 204, 46, 37; f.circle(cx, cy, r, None, .8, 1); voltage = [(cx + r * cos(radians(q)), cy - r * sin(radians(q))) for q in (205, -25, 110)]; f.poly(voltage, 1.2, 0, None, True); f.dot(cx, cy, 1.8); f.line(cx, cy, *voltage[1], .8); f.text(cx + 12, cy + 13.5, "*R*", 8.5); f.arc(*voltage[0], 13, 0, degrees(atan2(voltage[0][1] - voltage[2][1], voltage[2][0] - voltage[0][0])), .8); f.text(voltage[0][0] + 18, voltage[0][1] - 5, "*α*", 8); f.text(cx + 14, cy - 17, "*a*", 9); f.text(157, 14, "*a* = 2*R* sin *α*", 7.8, "m"); f.save("05A-08")

# ---- 05B plane geometry and conics
f = Fig(WIDE)
y0, h = 74, 46
x = 12; f.poly([(x, y0), (x + 84, y0), (x + 30, y0 - h)], 1.1, 0, "g", True); f.line(x + 30, y0 - h, x + 30, y0, .7, 1); right(f, x + 30, y0, (1, 0), (0, -1), 4); f.text(x + 34, y0 - 14, "*h*", 8.5, "s"); f.text(x + 42, y0 + 10, "*b*", 8.5); f.text(x + 42, 15, "triangle", 8.5, bold=True); f.text(x + 42, 104, "*A* = ½ *b h*", 9)
x = 122; f.poly([(x, y0), (x + 66, y0), (x + 88, y0 - h), (x + 22, y0 - h)], 1.1, 0, "g", True); f.line(x + 22, y0 - h, x + 22, y0, .7, 1); right(f, x + 22, y0, (1, 0), (0, -1), 4); f.text(x + 26, y0 - 20, "*h*", 8.5, "s"); f.text(x + 34, y0 + 10, "*b*", 8.5); f.text(x + 44, 15, "parallelogram", 8.5, bold=True); f.text(x + 44, 104, "*A* = *b h*", 9)
x = 234; f.poly([(x, y0), (x + 88, y0), (x + 66, y0 - h), (x + 18, y0 - h)], 1.1, 0, "g", True); f.line(x + 18, y0 - h, x + 18, y0, .7, 1); right(f, x + 18, y0, (1, 0), (0, -1), 4); f.text(x + 22, y0 - 20, "*h*", 8.5, "s"); f.text(x + 44, y0 + 10, "*a*", 8.5); f.text(x + 42, y0 - h + 10, "*b*", 8.5); f.text(x + 44, 15, "trapezoid", 8.5, bold=True); f.text(x + 44, 104, "*A* = ½ (*a* + *b*) *h*", 9)
cx, cy, r = 390, 50, 29; voltage = [(cx + r * cos(radians(60 * k)), cy - r * sin(radians(60 * k))) for k in range(6)]; f.poly(voltage, 1.1, 0, "g", True); f.poly([(cx, cy), voltage[4], voltage[5]], .8, 0, "gg", True); f.text(cx, cy + r + 6, "*l*", 8.5); f.dot(cx, cy, 1.5); f.text(cx, 15, "regular *n*-gon", 8.5, bold=True); f.text(cx, 104, "*A* = *n l*^2/(4 tan(π/*n*))", 9)
assert abs(6 / (4 * tan(pi / 6)) - 1.5 * sqrt(3)) < 1e-12
cx = 489; f.circle(cx, cy, 30, "g", 1.1); f.circle(cx, cy, 14, "w", 1.1); f.arrow(cx, cy, cx - 13.5, cy, .8, s=3.5); f.arrow(cx, cy, cx + 30 * cos(radians(40)), cy - 30 * sin(radians(40)), .8, s=3.5); f.text(cx - 6, cy - 3, "*r*", 8.5); f.text(cx + 13, cy - 16, "*R*", 8.5, "e"); f.text(cx, 15, "circle and ring", 8.5, bold=True); f.text(cx, 104, "*A* = π *R*^2 − π *r*^2", 9); f.save("05B-01")

f = Fig()
def arcpts(cx: float, cy: float, r: float, a: float, b: float):
    return [(cx + r * cos(radians(q)), cy - r * sin(radians(q))) for q in span(a, b, 40)]
cx, cy, r = 54, 46, 38; f.circle(cx, cy, r); f.poly([(cx, cy)] + arcpts(cx, cy, r, 10, 80), 1.1, 0, "g", True); f.dot(cx, cy, 1.6); f.arc(cx, cy, 11, 10, 80, .8); f.text(cx + 14, cy - 10, "*θ*", 8.5); f.text(cx + 34, cy - 30, "*s*", 9); f.text(cx + 18, cy + 7, "*r*", 9); f.text(cx - 14, cy + 18, "sector", 7.8, ital=True)
cx = 172; map_point = arcpts(cx, cy, r, 35, 145); f.circle(cx, cy, r); f.poly(map_point, 1.1, 0, "h1", True); f.line(cx, cy, *map_point[0], .7, 1); f.line(cx, cy, *map_point[-1], .7, 1); f.dot(cx, cy, 1.6); f.arc(cx, cy, 9, 35, 145, .8); f.text(cx, cy + 12, "*θ*", 8.5); f.text(cx, cy + 27, "segment", 7.8, ital=True); f.text(218, 38, "chord\n2*r* sin ½*θ*", 7.5, "s"); f.arrow(216, 36, 193, 26, .6, s=3); f.save("05B-02")

f = Fig()
a = f.axes(20, 8, 106, 68, (0, 5.4), (0, 3.6), "", "", ((1, "*x*_1"), (4, "*x*_2")), ((1, "*y*_1"), (3, "*y*_2"))); f.line(a.X(1), a.Y(1), a.X(4), a.Y(3), 1.5); f.line(a.X(1), a.Y(1), a.X(4), a.Y(1), .8, 1); f.line(a.X(4), a.Y(1), a.X(4), a.Y(3), .8, 1); a.dots([(1, 1), (4, 3)], 2.3); a.dots([(2.5, 2)], 2.2, "w"); a.text(2.3, 2.35, "midpoint", "e", 7.2); a.text(2.6, .5, "Δ*x*", "m", 8); a.text(4.12, 1.85, "Δ*y*", "s", 8); a.text(3.25, 2.75, "*d*", "e", 9)
a = f.axes(156, 8, 98, 68, (0, 5), (0, 3.6), "", "", (), (), grid=False)
def L(x: float):
    return 3.0 - .55 * x
a.curve(L, w=1.4); q = (4.1, 2.9); dd = (.55 * q[0] + q[1] - 3.0) / (.55 ** 2 + 1); fx, fy = q[0] - .55 * dd, q[1] - dd; assert abs(L(fx) - fy) < 1e-12
X_, Y_ = a.X(q[0]), a.Y(q[1])
tx, ty = 98 / 5, .55 * 68 / 3.6; Lp = hypot(tx, ty); tx, ty = tx / Lp, ty / Lp; k = (X_ - a.X(0)) * tx + (Y_ - a.Y(3.0)) * ty; f0 = (a.X(0) + k * tx, a.Y(3.0) + k * ty)
f.arrow(X_, Y_, *f0, 1, both=True, s=3.5); f.dot(X_, Y_, 2.4); right(f, *f0, (-tx, -ty), (ty, -tx), 4); f.text((X_ + f0[0]) / 2 + 5, (Y_ + f0[1]) / 2 + 4, "distance", 7.5, "s"); a.text(4.1, 3.2, "(*x*_0, *y*_0)", "m", 7.8); a.text(.25, .4, "*ax* + *by* + *c* = 0", "s", 7.8); B0 = (a.X(1.1), a.Y(L(1.1))); f.arrow(*B0, B0[0] + 17 * ty, B0[1] - 17 * tx, 1.1); f.text(B0[0] + 12, B0[1] - 10, "(*a*, *b*)", 7.8, "s"); f.save("05B-03")

f = Fig()
f.line(10, 74, 126, 74, 1); m_ = -62 / 116; f.line(10, 74, 126, 12, 1)
for x in (58, 108):
    f.line(x, 74, x, 74 + m_ * (x - 10), 1.4)
f.arrow(10, 80, 58, 80, .6, both=True, s=3); f.text(34, 88, "*a*", 8.5); f.arrow(10, 91, 108, 91, .6, both=True, s=3) ; f.text(84, 88, "*k a*", 8.5); f.text(52, 66, "*b*", 8.5); f.text(99, 56, "*k b*", 8.5); f.text(48, 20, "parallel lines cut both\nrays in the same ratio", 7.4, ital=True)


def cube(f: Fig, x: float, y: float, e: float, m: int):
    """Cube with m divisions per edge; front lower-left corner at (x, y)."""
    d = e * .32; f.rect(x, y - e, e, e, "g", .9); f.poly([(x, y - e), (x + d, y - e - d), (x + e + d, y - e - d), (x + e, y - e)], .9, 0, "l", True); f.poly([(x + e, y), (x + e + d, y - d), (x + e + d, y - e - d), (x + e, y - e)], .9, 0, "gg", True)
    for i in range(1, m):
        t = i / m; f.line(x + e * t, y, x + e * t, y - e, .4); f.line(x, y - e * t, x + e, y - e * t, .4); f.line(x + e * t, y - e, x + e * t + d, y - e - d, .4); f.line(x + d * t, y - e - d * t, x + e + d * t, y - e - d * t, .4); f.line(x + e + d * t, y - d * t, x + e + d * t, y - e - d * t, .4); f.line(x + e, y - e * t, x + e + d, y - e * t - d, .4)


cube(f, 150, 62, 19, 1); cube(f, 198, 62, 38, 2); f.text(162, 75, "*k* = 1", 7.8); f.text(222, 75, "*k* = 2", 7.8); f.text(200, 88, "area × 4, volume × 8", 7.8, bold=True); f.save("05B-04")

f = Fig()
cx, cy, a__value, b_ = 92, 45, 74, 40; c = sqrt(a__value ** 2 - b_ ** 2); t = radians(58); map_point = (cx + a__value * cos(t), cy - b_ * sin(t))
f.ellipse(cx, cy, a__value, b_, "l", 1.3); f.line(cx - a__value - 5, cy, cx + a__value + 5, cy, .5, 3); f.line(cx, cy - b_ - 3, cx, cy + b_ + 3, .5, 3)
for s_ in (-1, 1):
    f.line(cx + s_ * c, cy, *map_point, 1); f.dot(cx + s_ * c, cy, 2.3)
assert abs(hypot(map_point[0] - cx - c, map_point[1] - cy) + hypot(map_point[0] - cx + c, map_point[1] - cy) - 2 * a__value) < 1e-9
f.dot(*map_point, 2.3); f.text(cx - c, cy + 12, "*F*_1", 8); f.text(cx + c, cy + 12, "*F*_2", 8); f.text((cx - c + map_point[0]) / 2 - 4, (cy + map_point[1]) / 2 - 4, "*r*_1", 8.5); f.text((cx + c + map_point[0]) / 2 + 9, (cy + map_point[1]) / 2 + 3, "*r*_2", 8.5)
f.line(cx, cy, cx, cy + b_, 1.3); f.text(cx + 4, cy + 26, "*b*", 8.5, "s"); f.line(cx, cy, cx - a__value, cy, 1.3); f.text(cx - 22, cy + 10, "*a*", 8.5); f.text(178, 24, "string and two pins:\n*r*_1 + *r*_2 = 2*a*\nfor every point", 7.8, "s"); f.text(178, 64, "a ray from *F*_1 is\nreflected to *F*_2", 7.5, "s", ital=True); f.save("05B-05")

f = Fig()
p_, k, ox, oy = 1.0, 13.5, 46, 45
def t_05b_06(x: float, y: float):
    return (ox + k * x, oy - k * y)
period = t_05b_06
f.line(*period(-1, -3), *period(-1, 3), 1, 1); f.line(*period(-1.6, 0), *period(4.6, 0), .5, 3); f.poly([period(y * y / 4, y) for y in span(-3, 3, 80)], 1.4); y = 2.4; map_point = period(y * y / 4, y); f0 = period(1, 0)
f.line(*f0, *map_point, 1); f.line(*period(-1, y), *map_point, 1); f.dot(*f0, 2.3); f.dot(*map_point, 2.3); assert abs(hypot(y * y / 4 - 1, y) - (y * y / 4 + 1)) < 1e-12
f.text(f0[0] + 3, f0[1] + 10, "*F*", 8.5); f.text(period(-1, 0)[0] - 6, 45, "directrix", 7.4, rot=-90); f.text((period(-1, y)[0] + map_point[0]) / 2, map_point[1] - 3, "*r*", 8.5); f.text((f0[0] + map_point[0]) / 2 + 6, (f0[1] + map_point[1]) / 2 + 4, "*r*", 8.5); f.arrow(*period(0, -2.55), *period(1, -2.55), .7, both=True, s=2.6); f.text(period(.5, 0)[0], period(0, -2.55)[1] + 9, "*p*", 8.5); f.line(*period(1, 0), *period(1, -2.7), .5, 2); f.line(*period(0, 0), *period(0, -2.7), .5, 2)
k, ox, oy = 14, 168, 43
f.poly([period(y * y / 4, y) for y in span(-2.8, 2.8, 80)], 2); f0 = period(1, 0); f.dot(*f0, 2.6)
for y in (-2.3, -1.3, 1.3, 2.3):
    f.arrow(*period(5, y), *period(y * y / 4 + .02, y), .8, s=3.5); f.arrow(*period(y * y / 4, y), *f0, .8, s=3.5)
f.text(period(3.3, 0)[0], period(0, 0)[1] + 3, "antenna, telescope", 7.4, ital=True); f.text(period(2.4, 0)[0], 91, "parallel rays meet at *F*", 7.5); f.save("05B-06")

f = Fig()
a__value, b_, k, ox, oy = 1.0, .75, 26, 84, 45; c = sqrt(a__value ** 2 + b_ ** 2)
def t_05b_07(x: float, y: float):
    return (ox + k * x, oy - k * y)
period = t_05b_07; ym = 1.62
f.line(*period(-2.9, 0), *period(2.9, 0), .5, 3); f.line(*period(0, ym), *period(0, -ym), .5, 3)
for s_ in (-1, 1):
    f.poly([period(s_ * a__value * sqrt(1 + (y / b_) ** 2), y) for y in span(-ym, ym, 80)], 1.4); f.line(*period(-ym * a__value / b_, -s_ * ym), *period(ym * a__value / b_, s_ * ym), .8, 1); f.dot(*period(s_ * c, 0), 2.3)
f.rect(*period(-a__value, b_), 2 * k * a__value, 2 * k * b_, None, .5, 2); y = 1.15; map_point = period(a__value * sqrt(1 + (y / b_) ** 2), y); r1, r2 = hypot(map_point[0] - period(-c, 0)[0], map_point[1] - oy), hypot(map_point[0] - period(c, 0)[0], map_point[1] - oy); assert abs(r1 - r2 - 2 * k * a__value) < 1e-9
f.line(*period(-c, 0), *map_point, 1); f.line(*period(c, 0), *map_point, 1); f.dot(*map_point, 2.3); f.text(period(-c, 0)[0] - 8, oy + 11, "*F*_1", 8); f.text(period(c, 0)[0] + 9, oy + 11, "*F*_2", 8); f.text(period(-.3, 0)[0], period(0, .52)[1], "*r*_1", 8.5); f.text((period(c, 0)[0] + map_point[0]) / 2 + 9, (oy + map_point[1]) / 2 + 4, "*r*_2", 8.5); f.text(period(.5, 0)[0], period(0, -b_)[1] + 8, "*a*", 8.5); f.text(period(.88, 0)[0], period(0, -.4)[1], "*b*", 8.5)
f.text(172, 26, "constant difference:\n*r*_1 − *r*_2 = 2*a*", 7.8, "s"); f.text(172, 58, "far away the curve\napproaches the\ndashed asymptotes", 7.5, "s", ital=True); f.save("05B-07")

# ---- 05C solids and coordinates


def drum(f: Fig, cx: float, y: float, rx: float, ry: float, h: float, fill: Fill ="g", hidden: bool =True):
    """Upright cylinder with bottom center (cx, y)."""
    f.path(f"M{cx - rx} {y - h}V{y}A{rx} {ry} 0 0 0 {cx + rx} {y}V{y - h}", 1.1, 0, fill); f.ellipse(cx, y - h, rx, ry, "l", 1.1)
    if hidden:
        f.path(f"M{cx - rx} {y}A{rx} {ry} 0 0 1 {cx + rx} {y}", .6, 1)


f = Fig(WIDE); y = 76
x, w, h, d = 10, 40, 32, 16; f.rect(x, y - h, w, h, "g", 1.1); f.poly([(x, y - h), (x + d, y - h - d * .7), (x + w + d, y - h - d * .7), (x + w, y - h)], 1.1, 0, "l", True); f.poly([(x + w, y), (x + w + d, y - d * .7), (x + w + d, y - h - d * .7), (x + w, y - h)], 1.1, 0, "gg", True); f.text(x + w / 2, y + 9, "*a*", 8.5); f.text(x + w + d - 2, y + 1, "*b*", 8.5); f.text(x + w + d + 6, y - h / 2 - 6, "*c*", 8.5)
drum(f, 120, y, 26, 9, 44); f.line(120, y - 44, 146, y - 44, .8); f.text(133, y - 46.5, "*r*", 8.5); f.arrow(153, y, 153, y - 44, .7, both=True, s=3); f.text(159, y - 19, "*h*", 8.5)
f.path(f"M182 {y}L210 {y - 52}L238 {y}A28 9 0 0 1 182 {y}Z", 1.1, 0, "g"); f.path(f"M182 {y}A28 9 0 0 1 238 {y}", .6, 1); f.line(210, y - 52, 210, y, .7, 1); f.line(210, y, 238, y, .8); f.text(204, y - 18, "*h*", 8.5); f.text(224, y - 2.5, "*r*", 8.5); f.text(231, y - 29, "*s*", 8.5)
f.poly([(270, y), (304, y + 4), (322, y - 9), (292, y - 52)], 1.1, 0, "g", True); f.poly([(304, y + 4), (322, y - 9), (292, y - 52)], 1.1, 0, "gg", True); f.poly([(270, y), (288, y - 13), (322, y - 9)], .6, 1); f.line(288, y - 13, 292, y - 52, .6, 1); f.line(292, y - 52, 296, y - 4.5, .7, 2); f.text(290, y - 20, "*h*", 8.5, bg=True); f.text(284, y - 3.2, "*G*", 8.5)
cx, cy = 384, 49; f.circle(cx, cy, 29, "g", 1.1); f.path(f"M{cx - 29} {cy}A29 8 0 0 0 {cx + 29} {cy}", .7); f.path(f"M{cx - 29} {cy}A29 8 0 0 1 {cx + 29} {cy}", .6, 1); f.line(cx, cy, cx + 29 * cos(radians(48)), cy - 29 * sin(radians(48)), .9); f.dot(cx, cy, 1.6); f.text(cx + 6, cy - 13, "*r*", 8.5)
cx, cy = 482, 49; f.ellipse(cx, cy, 44, 26, "g", 1.1); f.path(f"M{cx - 24} {cy - 3}Q{cx} {cy + 14} {cx + 24} {cy - 3}", 1.1); f.path(f"M{cx - 19} {cy + 1}Q{cx} {cy - 11} {cx + 19} {cy + 1}", 1.1, 0, "w"); f.ellipse(cx + 32.5, cy + 1, 10.5, 11, "l", .8, 1); f.dot(cx, cy + 1.5, 1.4); f.line(cx, cy + 1.5, cx + 32.5, cy + 1.5, .8); f.text(cx + 12, cy + 12, "*R*", 8); f.line(cx + 32.5, cy + 1.5, cx + 32.5, cy - 9.5, .8); f.text(cx + 37, cy - 1, "*r*", 8)
for x, nm, v, a_ in ((38, "cuboid", "*V* = *abc*", "*A* = 2(*ab* + *bc* + *ca*)"), (124, "cylinder", "*V* = π*r*^2*h*", "*A* = 2π*r*(*r* + *h*)"), (210, "cone", "*V* = ⅓π*r*^2*h*", "*A* = π*r*(*r* + *s*)"), (296, "pyramid", "*V* = ⅓*Gh*", "*G*: base area"), (384, "sphere", "*V* = 4/3 π*r*^3", "*A* = 4π*r*^2"), (482, "torus", "*V* = 2π^2*Rr*^2", "*A* = 4π^2*Rr*")):
    f.text(x, 12, nm, 8.5, bold=True); f.text(x, 96, v, 8.8); f.text(x, 108, a_, 8.2)
f.save("05C-01")

f = Fig()
cx, y = 66, 74; f.path(f"M{cx - 44} {y}L{cx - 24} {y - 48}H{cx + 24}L{cx + 44} {y}A44 10 0 0 1 {cx - 44} {y}Z", 1.1, 0, "g"); f.ellipse(cx, y - 48, 24, 9, "l", 1.1); f.path(f"M{cx - 44} {y}A44 10 0 0 1 {cx + 44} {y}", .6, 1); f.line(cx, y - 48, cx, y, .7, 1); f.line(cx, y, cx + 44, y, .8); f.line(cx, y - 48, cx + 24, y - 48, .8); f.text(cx + 22, y - 2, "*R*", 8.5); f.text(cx + 11, y - 50.5, "*r*", 8.5) ; f.text(cx - 6, y - 21, "*h*", 8.5); f.text(cx + 41, y - 27, "*s*", 8.5)
a = f.axes(150, 12, 90, 56, (0, 1), (0, 1.05), "ratio *r*/*R*", "", ((0, "0\ncone"), (.5, "0.5"), (1, "1\ncylinder")), ((0, "0"), (1 / 3, "⅓"), (1, "1")))
def vf(q: float):
    return (1 + q + q * q) / 3
a.curve(vf); a.dots([(0, 1 / 3), (1, 1), (.5, vf(.5))], 2); a.text(.06, .82, "*V*/(π*R*^2*h*)", "s", 8); assert abs(vf(.5) - 7 / 12) < 1e-12; f.save("05C-02")

f = Fig()
cx, cy, r = 54, 52, 42; th = 48; map_point = arcpts(cx, cy, r, 90 - th, 90 + th); f.circle(cx, cy, r, None, .8); f.poly(map_point, 1.2, 0, "g", True); ex, ey = r * sin(radians(th)), cy - r * cos(radians(th)); f.ellipse(cx, ey, ex, 6, "l", .8); f.line(cx, cy, *map_point[0], .9); f.line(cx, cy, *map_point[-1], .9); f.line(cx, cy, cx, cy - r, .6, 1); f.dot(cx, cy, 1.6); f.arc(cx, cy, 12, 90 - th, 90, .8); f.text(cx + 7, cy - 15, "*θ*", 8.5) ; f.text(cx + 21, cy - 7, "*r*", 8.5)
f.line(cx + 3, cy - r, cx + r + 9, cy - r, .5, 2); f.line(cx + ex, ey, cx + r + 9, ey, .5, 2); f.arrow(cx + r + 6, cy - r, cx + r + 6, ey, .7, both=True, s=2.6); f.text(cx + r + 12, (cy - r + ey) / 2 + 3, "*h*", 8.5)
a = f.axes(152, 9, 100, 60, (0, 180), (0, 13.5), "half angle *θ* [°]", "", (0, 60, 90, 120, 180), ((0, "0"), (2 * pi, "2π"), (4 * pi, "4π")))
def W(q: float):
    return 2 * pi * (1 - cos(radians(q)))
a.curve(W); a.dots([(90, 2 * pi), (180, 4 * pi), (32.77, 1)], 2); a.text(84, 6.7, "half space", "e", 7.3); a.text(140, 12.0, "all around", "e", 7.3); a.text(46, .4, "1 sr at 33°", "s", 7.3); a.text(100, 3.9, "solid angle *Ω* [sr]", "s", 7.3); assert abs(W(32.77) - 1) < 1e-3; f.save("05C-03")

f = Fig()
cx = 52; f.ellipse(cx, 12, 38, 6, "l", .9); f.line(cx - 38, 12, cx + 38, 82, .9); f.line(cx + 38, 12, cx - 38, 82, .9); f.path(f"M{cx - 38} 82A38 6 0 0 0 {cx + 38} 82", .9); f.path(f"M{cx - 38} 82A38 6 0 0 1 {cx + 38} 82", .6, 1)
def side(y: float):
    return 38 * abs(y - 47) / 35  # half-width of the double cone at height y
f.ellipse(cx, 68, side(68), 3.8, "gg", 1.1); f.line(cx - 36, 68, cx - side(68), 68, .9); f.line(cx + side(68), 68, cx + 36, 68, .9)
xl, yl, xr, yr = -side(20), 20, side(31), 31; f.ellipse(cx + (xl + xr) / 2, (yl + yr) / 2, hypot(xr - xl, yr - yl) / 2, 4.5, "gg", 1.1, rot=degrees(atan2(yr - yl, xr - xl))); f.line(cx + xl - 11, yl - 11 * (yr - yl) / (xr - xl), cx + xl, yl, .9); f.line(cx + xr, yr, cx + xr + 16, yr + 16 * (yr - yl) / (xr - xl), .9)
f.line(cx + 4, 86, cx + 4 + 35 * 76 / 70, 51, 1.6); f.line(cx - 15, 6, cx - 15, 89, 1.6)
f.text(cx + 41, 71, "1", 8.5, bold=True); f.text(cx + xr + 21, yr + 7, "2", 8.5, bold=True); f.text(cx + 46, 51, "3", 8.5, bold=True); f.text(cx - 21, 49, "4", 8.5, bold=True)
k, ox, oy = 17.0, 156, 46; p0 = 1.15
for e_, lim, d, s in ((0, 180, 0, "1 circle"), (.55, 180, 1, "2 ellipse"), (1, 118, 3, "3 parabola"), (1.6, 100, 2, "4 hyperbola")):
    pts = [(ox + k * p0 * cos(radians(q)) / (1 + e_ * cos(radians(q))), oy - k * p0 * sin(radians(q)) / (1 + e_ * cos(radians(q)))) for q in span(-lim, lim, 200)]; pts = [q for q in pts if 4 < q[1] < 88]; f.poly(pts, 1.2, d)
f.dot(ox, oy, 2.3); f.text(ox - 7, oy + 9, "*F*", 8)
for i, s in enumerate(("1  circle, *e* = 0", "2  ellipse, *e* < 1", "3  parabola, *e* = 1", "4  hyperbola, *e* > 1")):
    f.line(180, 21.5 + 15 * i, 193, 21.5 + 15 * i, 1.2, (0, 1, 3, 2)[i]); f.text(197, 24 + 15 * i, s.replace("  ", " "), 7.5, "s")
f.save("05C-04")

f = Fig()
ox, oy, k = 40, 74, 62; al, th = radians(18), radians(42); f.arrow(ox - 14, oy, ox + 84, oy, .8); f.arrow(ox, oy + 12, ox, oy - 66, .8); f.text(ox + 90, oy + 3, "*x*", 8.5); f.text(ox - 7, oy - 61, "*y*", 8.5)
for an, s, d in ((al, "(*x*, *y*)", 1), (al + th, "(*x*′, *y*′)", 0)):
    f.arrow(ox, oy, ox + k * cos(an), oy - k * sin(an), 1.4, d); f.text(ox + k * cos(an) + 4, oy - k * sin(an) - 1, s, 8, "s")
f.arc(ox, oy, k, degrees(al), degrees(al + th), .7, 2); f.arc(ox, oy, 30, degrees(al), degrees(al + th), .9, arrow=True); f.text(ox + 31 * cos(al + th / 2) + 7, oy - 31 * sin(al + th / 2) + 1, "*θ*", 9)
ox, oy = 190, 66; f.arrow(ox, oy, ox + 60, oy, .8, 1); f.arrow(ox, oy, ox, oy - 56, .8, 1); t = radians(28); f.arrow(ox, oy, ox + 58 * cos(t), oy - 58 * sin(t), 1.2); f.arrow(ox, oy, ox - 56 * sin(t), oy - 56 * cos(t), 1.2); f.dot(ox + 36, oy - 44, 2.4); f.arc(ox, oy, 22, 0, 28, .8, arrow=True); f.text(ox + 27, oy - 5, "*θ*", 8.5); f.text(ox + 6, 86, "same point, turned axes: use −*θ*", 7.4, ital=True); f.save("05C-05")

f = Fig()


def axes3(f: Fig, ox: float, oy: float, L: float =40):
    """Right-handed axes: x to the front left, y to the right, z up."""
    f.arrow(ox, oy, ox - .62 * L, oy + .46 * L, .8); f.arrow(ox, oy, ox + 1.15 * L, oy, .8); f.arrow(ox, oy, ox, oy - 1.5 * L, .8); f.text(ox - .62 * L - 5, oy + .46 * L + 2, "*x*", 8.5); f.text(ox + 1.15 * L + 6, oy + 3, "*y*", 8.5); f.text(ox - 6, oy - 1.5 * L + 5, "*z*", 8.5)


def proj(ox: float, oy: float, x: float, y: float, z: float):
    return (ox - .5 * x + y, oy + .37 * x - z)
for ox, sph in ((42, False), (172, True)):
    oy, r_value = 64, 46; axes3(f, ox, oy); az = radians(50); q = proj(ox, oy, r_value * cos(az), r_value * sin(az), 0); z = 38; map_point = proj(ox, oy, r_value * cos(az), r_value * sin(az), z)
    f.poly([proj(ox, oy, 15 * cos(radians(w)), 15 * sin(radians(w)), 0) for w in range(51)], .9); f.line(ox, oy, *q, .9); f.line(*q, *map_point, .8, 1); f.dot(*map_point, 2.4); f.text(ox - 1.5, oy + 14.5, "*φ*", 8.5)
    if sph:
        f.arrow(ox, oy, map_point[0] - 1.5, map_point[1] + 1.6, 1.3); f.bend(ox, oy - 26, ox + 8, oy - 26, ox + 12.6, oy - 16.7, .9, arrow=False); f.text(ox + 9, oy - 31, "*θ*", 8.5); f.text(ox + 4.8, oy - 12, "*r*", 8.5); f.text(map_point[0] + 5, map_point[1] - 2, "(*r*, *θ*, *φ*)", 7.8, "s")
    else:
        f.line(ox, oy - z, *map_point, .8, 1); f.text(q[0] + 4, (q[1] + map_point[1]) / 2 + 3, "*z*", 8.5, "s"); f.text(map_point[0] + 5, map_point[1] - 2, "(*r*, *φ*, *z*)", 7.8, "s"); f.text(ox + 14, oy + 16, "*r*", 8.5)
f.text(66, 90, "cylindrical", 7.8, bold=True); f.text(196, 90, "spherical", 7.8, bold=True); f.save("05C-06")

f = Fig()
f.poly([(14, 76), (108, 76), (138, 44), (44, 44)], 1, 0, "l", True); f.arrow(76, 60, 76, 18, 1.4); f.text(81, 24, "n", 9, "s", bold=True); right(f, 76, 60, (1, 0), (0, -1), 5); f.dot(76, 60, 1.8); f.dot(112, 22, 2.4); f.line(112, 22, 112, 58, 1, 1); f.dot(112, 58, 1.6); f.text(117, 42, "*D*", 8.5, "s"); f.text(118, 20, "point *P*", 7.8, "s"); f.text(52, 89, "plane *ax* + *by* + *cz* = *d*", 7.8)
f.arrow(168, 78, 252, 30, 1.2); f.dot(182, 70, 2.4); f.arrow(182, 70, 207, 55.7, 2); f.text(178, 63, "r_0", 9, bold=True); f.text(199, 72, "u", 9, bold=True); f.dot(232, 41.4, 2); f.text(222, 34, "r(*t*)", 9, bold=True); f.text(214, 89, "line through a point", 7.8); f.save("05C-07")
