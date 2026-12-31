"""Draw single-variable calculus figures (09A derivatives, 09B integrals, 09C table page) from the card formulas."""

from __future__ import annotations

from collections.abc import Callable
from math import cos, exp, hypot, log, pi, sin, sqrt

from figkit import WIDE, Axes, Fig, Fill, span


def tangent(a: Axes, fn: Callable[[float], float], d: float, x: float, lo: float, hi: float, w: float =1, dash: int =0):
    """Tangent of fn with derivative value d at x, drawn from lo to hi in the axes a."""
    return a.data([(t, fn(x) + d * (t - x)) for t in (lo, hi)], w, dash)


def area(a: Axes, fn: Callable[[float], float], lo: float, hi: float, fill: Fill ="g", base: Callable[[float], float] | None =None, count: int =120):
    """Fill between fn and base (a function or the axis)."""
    up = [(a.X(x), a.Y(fn(x))) for x in span(lo, hi, count)]; dn = [(a.X(x), a.Y(base(x) if base else 0)) for x in span(hi, lo, count)]
    a.f.poly(up + dn, 0, 0, fill, True)


def integral(fn: Callable[[float], float], lo: float, hi: float, m: int =2000):
    """Simpson rule, used only to check printed numbers."""
    h = (hi - lo) / m
    return h / 3 * (fn(lo) + fn(hi) + sum((4 if k % 2 else 2) * fn(lo + k * h) for k in range(1, m)))


# ---- 09A derivatives
f = Fig()
a = f.graph((0, 4.4), (0, 4), "*x*", "", ((1, "*a*"), (2.2, "*a* + *h*"), (3.6, "*a* + *h*")), (), grid=False)
def g_09a_01(x: float):
    return .3 + .25 * x * x
g = g_09a_01
a.curve(g, 0, 3.8, 1.7)
for x, d in ((3.6, 1), (2.2, 2)):
    s = (g(x) - g(1)) / (x - 1); a.data([(t, g(1) + s * (t - 1)) for t in (.35, x + .45)], .9, d); a.dots([(x, g(x))], 2, "w"); f.line(a.X(x), a.Y(g(x)) + 2, a.X(x), a.Y(0), .4, 2)
tangent(a, g, .5, 1, .1, 4.3, 1.1); a.dots([(1, g(1))], 2.4)
a.text(3.45, 3.55, "secant, large *h*", "e", 7.5); a.text(2.05, 1.75, "small *h*", "e", 7.5); a.text(3.5, .74, "tangent: *h* → 0", "e", 7.5); f.save("09A-01")

f = Fig()
x, y, u, v, du, dv = 16, 24, 66, 42, 15, 11
f.rect(x, y + dv, u, v, "l", .9); f.rect(x + u, y + dv, du, v, "gg", .9); f.rect(x, y, u, dv, "gg", .9); f.rect(x + u, y, du, dv, "w", .9)
f.text(x + u / 2, y + dv + v / 2 + 3, "*u v*", 9); f.text(x + u / 2, y + 8, "*u* d*v*", 7.5); f.text(x + u + du / 2 + 2.6, y + dv + v / 2, "*v* d*u*", 7.5, rot=-90); f.arrow(x + u + du + 18, y - 6, x + u + du - 5, y + 5, .5, s=3.5); f.text(x + u + du + 20, y - 7, "d*u* d*v*: too small to count", 7.2, "s")
f.text(x + u / 2, 88, "*u*", 8.5); f.text(9, y + dv + v / 2 + 3, "*v*", 8.5); f.text(x + u + du / 2, 88, "d*u*", 8.5)
f.text(192, 42, "chain rule: slopes multiply", 7.5, ital=True)
f.text(138, 65, "1", 8.5); f.arrow(143, 62, 157, 62); f.box(157, 52, 24, 20, "× 2", "g"); f.arrow(181, 62, 203, 62); f.text(192, 58, "2", 8.5); f.box(203, 52, 24, 20, "× 3", "g"); f.arrow(227, 62, 243, 62); f.text(250, 65, "6", 8.5)
f.text(138, 85, "Δ*x*", 7.5); f.text(169, 85, "*g*′", 8); f.text(192, 85, "Δ*g*", 7.5); f.text(215, 85, "*f* ′", 8); f.text(249, 85, "Δ*f*", 7.5); f.save("09A-02")

f = Fig()
a = f.axes(22, 6, 72, 72, (0, 2.6), (0, 2.6), "", "", (0, 1, 2), (0, 1, 2), grid=False)
a.curve(exp, w=1.5); a.data([(x, log(x)) for x in span(1, 2.6, 60)], 1.5); a.curve(lambda x: x, dash=1, w=.6); p = .4
tangent(a, exp, exp(p), p, 0, .95, .9); a.data([(t, p + (t - exp(p)) / exp(p)) for t in (.92, 2.35)], .9); a.dots([(p, exp(p)), (exp(p), p)], 2)
a.text(.06, 2.35, "*e*^x", "s", 8) ; a.text(1.72, .1, "ln *x*", "s", 7.5); f.text(100, 22, "slope *m*", 7.5, "s"); f.arrow(98, 21, a.X(.62) + 3, a.Y(1.83), .5, s=3.5); f.text(100, 72, "slope 1/*m*", 7.5, "s"); f.arrow(98, 70, a.X(2.2) + 2, a.Y(.86) + 3, .5, s=3.5)
cx, cy, r = 196, 45, 31
f.line(cx - 40, cy, cx + 48, cy, .4); f.line(cx, 6, cx, 84, .4); f.circle(cx, cy, r, None, 1.5); q = (cx + .6 * r, cy - .8 * r); f.line(cx, cy, *q, .6, 1); f.line(q[0] - 26, q[1] - 19.5, q[0] + 30, q[1] + 22.5, 1.1); f.dot(*q, 2.4)
f.text(q[0] + 8, q[1] - 5, "(0.6, 0.8)", 7.5, "s"); f.text(228, 60, "slope −¾", 7.5, "s"); f.save("09A-03")

f = Fig()
a = f.graph((0, 5), (.5, 3.6), "*x*", "", ((.5, "*a*"), (.8557, "*c*_1"), (3.311, "*c*_2"), (4.5, "*b*")), (), grid=False)
def g_09a_04(x: float):
    return .12 * x ** 3 - .75 * x * x + 1.5 * x + .6
g = g_09a_04; m = (g(4.5) - g(.5)) / 4; c1, c2 = ((1.5 + s * sqrt(2.25 - 1.44 * (1.5 - m))) / .72 for s in (-1, 1)); assert abs(c1 - .8557) < 1e-3 and abs(c2 - 3.311) < 1e-3
a.curve(g, .3, 4.8, 1.7); a.data([(.5, g(.5)), (4.5, g(4.5))], .9, 1); tangent(a, g, m, c1, .1, 2.0, 1); tangent(a, g, m, c2, 2.2, 4.9, 1)
for c in (c1, c2):
    f.line(a.X(c), a.Y(g(c)), a.X(c), a.y + a.h, .4, 2)
for x in (.5, 4.5):
    f.line(a.X(x), a.Y(g(x)), a.X(x), a.y + a.h, .4, 2)
a.dots([(.5, g(.5)), (4.5, g(4.5))], 2.2); a.dots([(c1, g(c1)), (c2, g(c2))], 2.2, "w"); a.text(2.9, 2.7, "secant: average slope", "e", 7.5); a.text(3.5, 1.25, "parallel\ntangent", "s", 7.5); f.save("09A-04")

f = Fig()
a = f.axes(40, 5, 150, 52, (-2.1, 2.1), (-2.5, 2.5), "", "", (), (), grid=False)
def g_09a_05(x: float):
    return x ** 3 - 3 * x
g = g_09a_05
a.hline(0, 0, .4); a.curve(g, w=1.7)
for x in (-1, 1):
    tangent(a, g, 0, x, x - .55, x + .55, .9)
a.dots([(-1, 2), (1, -2)], 2.4); a.dots([(0, 0)], 2.4, "w"); f.text(a.X(-1) + 22, a.Y(2) + 3, "maximum", 7.5, "s"); f.text(a.X(1) - 21, a.Y(-2) + 3, "minimum", 7.5, "e"); f.text(a.X(0) + 6, a.Y(0) - 4, "inflection", 7.5, "s")
for yy, lab, cuts, names in ((61, "*f* ′", (-2.1, -1, 1, 2.1), ("+ rises", "− falls", "+ rises")), (76, "*f* ″", (-2.1, 0, 2.1), ("− bends down", "+ bends up"))):
    f.text(34, yy + 9.5, lab, 8.5, "e")
    for p, q, s in zip(cuts, cuts[1:], names):
        f.rect(a.X(p), yy, a.X(q) - a.X(p), 13, "w" if s[0] == "+" else "g", .7); f.text((a.X(p) + a.X(q)) / 2, yy + 9, s, 7.5)
f.line(a.X(-1), a.Y(2), a.X(-1), 61, .4, 2); f.line(a.X(1), a.Y(-2), a.X(1), 61, .4, 2); f.text(197, 70, "zero at the peaks", 7.2, "s"); f.text(197, 85, "zero at the inflection", 7.2, "s"); f.save("09A-05")

f = Fig()
a = f.axes(24, 8, 140, 66, (-.7, 1.55), (0, 4), "*x*", "", ((0, "*a*"), (1, "*a* + Δ*x*")), (), grid=False)
a.curve(exp, -.7, 1.36, 1.7); tangent(a, exp, 1, 0, -.7, 1.45, 1.1, 1); f.line(a.X(0), a.Y(1), a.X(1), a.Y(1), .8); f.line(a.X(0), a.Y(0), a.X(0), a.Y(1), .4, 2); f.line(a.X(1), a.Y(0), a.X(1), a.Y(1), .4, 2)
f.arrow(a.X(1), a.Y(1), a.X(1), a.Y(2), 1.1, both=True, s=4); f.arrow(a.X(1), a.Y(2), a.X(1), a.Y(exp(1)), 1.1, both=True, s=4); a.dots([(0, 1), (1, exp(1))], 2.3); a.text(1.06, 1.38, "d*f*", "s", 8.5); a.text(.5, .62, "Δ*x*", "m", 8)
f.text(172, 24, "gap between curve and\ntangent = the error", 7.5, "s"); f.arrow(170, 24, a.X(1) + 3, a.Y(2.38), .5, s=3.5); f.text(172, 54, "half the step Δ*x*:", 7.5, "s"); f.text(172, 64, "a quarter of the error", 7.5, "s"); assert abs(exp(1) - 2 - .718) < 1e-3; f.save("09A-06")

f = Fig()
a = f.axes(22, 9, 92, 63, (0, 1.2), (0, 1.6), "*x*", "", (0, 1), (0, 1), grid=False)
a.curve(lambda x: sin(2 * x), w=1.6); a.curve(lambda x: x, w=1.6); a.curve(lambda x: 2 * x, 0, .78, dash=1, w=.7); a.text(.84, 1.45, "slope 2", "s", 7.5); a.text(.93, .52, "*x*, slope 1", "m", 7.5); a.text(.3, .9, "sin 2*x*", "e", 7.5)
a = f.axes(152, 9, 100, 63, (-2, 2), (-.5, 2.5), "*x*", "", (-2, -1, 0, 1, 2), (0, 1, 2), grid=False); a.hline(0, 0, .4)
def R(x: float):
    return sin(2 * x) / x if x else 2
a.curve(R, w=1.6); a.dots([(0, 2)], 2.6, "w"); a.text(.75, 1.95, "limit 2/1", "s", 7.5); a.text(-.05, .55, "(sin 2*x*)/*x*", "m", 7.5); f.save("09A-07")

f = Fig()
def p_09a_08(x: float, y: float):
    return (76 + 27 * x, 84 - 27 * y)
map_point = p_09a_08
f.line(10, 84, 146, 84, .4); f.line(76, 4, 76, 90, .4); f.poly([map_point(x, x * x / 2) for x in span(-2.35, 2.35, 80)], 1.8)
f.circle(*map_point(0, 1), 27, None, .8, 1); f.dot(*map_point(0, 1), 1.8); R1 = 2 ** 1.5; c = map_point(-1, 2.5); f.arc(*c, 27 * R1, -84, -8, .8, 2); f.dot(*c, 1.8); f.line(*c, *map_point(1, .5), .6); f.line(*map_point(0, 1), *map_point(-.94, .66), .6); f.dot(*map_point(1, .5), 2.4); f.dot(*map_point(0, 0), 2.4)
assert abs(hypot(1 + 1, .5 - 2.5) - R1) < 1e-12
f.text(152, 20, "sharp bend: small circle", 7.5, "s"); f.text(152, 33, "vertex: *R* = 1, κ = 1", 7.5, "s", bold=False); f.text(152, 46, "at *x* = 1: *R* = 2.83, κ = 0.35", 7.5, "s"); f.text(152, 68, "the circle that fits best\nhas the radius *R*", 7.5, "s", ital=True); f.save("09A-08")

# ---- 09B integrals
f = Fig()
def g_09b_01(x: float):
    return .5 + .9 * x - .16 * x * x
g = g_09b_01
a = f.axes(14, 8, 104, 64, (0, 4.6), (0, 2.2), "", "", ((.5, "*a*"), (4, "*b*")), (), grid=False); n = 7; h = 3.5 / n
for k in range(n):
    xl = .5 + k * h; f.rect(a.X(xl), a.Y(g(xl + h / 2)), a.X(xl + h) - a.X(xl), a.Y(0) - a.Y(g(xl + h / 2)), "g", .7)
a.curve(g, .1, 4.5, 1.6); f.text(66, 91, "many thin strips *f* (*x*) Δ*x*", 7.5)
a = f.axes(144, 8, 104, 64, (0, 4.6), (0, 2.2), "", "", ((.5, "*a*"), (2.9, "*x*")), (), grid=False); area(a, g, .5, 2.9); f.poly([(a.X(2.9), a.Y(0)), (a.X(2.9), a.Y(g(2.9))), (a.X(3.35), a.Y(g(2.9))), (a.X(3.35), a.Y(0))], .8, 0, "gg", True); a.curve(g, .1, 4.5, 1.6); a.text(1.75, .7, "*A*(*x*)", "m", 8.5); f.arrow(a.X(3.95), a.Y(.55), a.X(3.2), a.Y(.8), .5, s=3.5); f.text(a.X(3.45) + 2, a.Y(.3), "*f* d*x*", 7.5, "s"); f.text(196, 91, "area grows with rate *f* (*x*)", 7.5); f.save("09B-01")

f = Fig()
A = integral(lambda x: 2 * x * exp(-x * x), 0, 1.5); B = integral(lambda u: exp(-u), 0, 2.25); assert abs(A - B) < 1e-9 and abs(A - .895) < 1e-3
a = f.axes(26, 9, 92, 62, (0, 2), (0, 1.1), "*x*", "", (0, (1.5, "1.5")), (0, 1), grid=False)
def g_09b_02(x: float):
    return 2 * x * exp(-x * x)
g = g_09b_02; area(a, g, 0, 1.5); a.curve(g, w=1.6); a.text(.74, .3, "0.895", "m", 8); a.text(1.05, .92, "2*x* *e*^{−x²}", "s", 7.5)
a = f.axes(158, 9, 92, 62, (0, 3), (0, 1.1), "*u*", "", (0, (2.25, "2.25")), (0, 1), grid=False); area(a, lambda u: exp(-u), 0, 2.25); a.curve(lambda u: exp(-u), w=1.6); a.text(.62, .18, "0.895", "m", 8); a.text(1.0, .55, "*e*^{−u}", "s", 7.5)
f.arrow(122, 40, 150, 40, 1.1); f.text(136, 34, "*u* = *x*^2", 7.5); f.save("09B-02")

f = Fig()
a = f.axes(26, 8, 96, 66, (0, 1.15), (0, 1.15), "", "", ((.3, "*u*_1"), (1, "*u*_2")), ((.25, "*v*_1"), (1, "*v*_2")), grid=False)
def g_09b_03(u: float):
    return .25 + .75 * ((u - .3) / .7) ** 1.7
g = g_09b_03
area(a, g, .3, 1, "g"); f.poly([(a.X(0), a.Y(g(.3)))] + [(a.X(u), a.Y(g(u))) for u in span(.3, 1, 60)] + [(a.X(0), a.Y(1))], 0, 0, "h1", True); a.curve(g, .3, 1, 1.7); f.line(a.X(0), a.Y(1), a.X(1), a.Y(1), .7); f.line(a.X(1), a.Y(1), a.X(1), a.Y(0), .7); f.line(a.X(0), a.Y(.25), a.X(.3), a.Y(.25), .5, 1); f.line(a.X(.3), a.Y(.25), a.X(.3), a.Y(0), .5, 1)
f.text(127, 77, "*u*", 8.5); f.text(26, 6, "*v*", 8.5); a.text(.36, .68, "∫ *u* d*v*", "m", 8, bg=True); a.text(.75, .2, "∫ *v* d*u*", "m", 8)
f.text(136, 20, "both areas together =", 7.5, "s"); f.text(136, 31, "large − small rectangle", 7.5, "s"); f.text(136, 53, "Example: *u* = *x*,  d*v* = *e*^x d*x*", 7.5, "s"); f.text(136, 65, "∫ *x* *e*^x d*x* = *x* *e*^x − ∫ *e*^x d*x*", 7.5, "s"); f.text(170, 77, "= (*x* − 1) *e*^x + *C*", 7.5, "s"); f.save("09B-03")

f = Fig()
a = f.graph((0, 8), (0, 1), "*x*", "", (0, 2, 4, 6, 8), (0, .5, 1))
a.curve(lambda x: 3 / ((x + 1) * (x + 4)), w=1.7); a.curve(lambda x: 1 / (x + 1), dash=1); a.curve(lambda x: 1 / (x + 4), dash=2)
assert all(abs(3 / ((x + 1) * (x + 4)) - 1 / (x + 1) + 1 / (x + 4)) < 1e-12 for x in range(9))
a.text(1.35, .52, "1/(*x* + 1)", "s", 7.5) ; f.text(248, 18, "solid = dashed − dotted", 7.5, "e"); a.text(.12, .05, "1/(*x* + 4)", "s", 7.5); a.text(5.2, .27, "3/[(*x* + 1)(*x* + 4)]", "s", 7.5); f.arrow(a.X(5.15), a.Y(.27), a.X(4.0), a.Y(.095), .5, s=3.5); f.save("09B-04")

f = Fig()
a = f.graph((0, 6), (0, 1.6), "*x*", "", (0, 1, 2, 3, 4, 5, 6), (0, .5, 1, 1.5), grid=False)
area(a, lambda x: 1 / x, 1, 6, "l"); area(a, lambda x: 1 / x ** 2, 1, 6, "gg"); a.curve(lambda x: 1 / x, .625, 6, 1.3, 1); a.curve(lambda x: 1 / x ** 2, .7906, 6, 1.6); a.vline(1, 0, .7, 0, 1); a.text(2.3, .62, "1/*x*: the area to ∞ is infinite", "s", 7.5); a.text(1.72, .07, "area 1", "m", 7.5); a.text(2.3, .92, "1/*x*^2: the area from 1 to ∞ is 1", "s", 7.5); f.arrow(a.X(2.25), a.Y(.93), a.X(1.12), a.Y(.8), .5, s=3.5); f.save("09B-05")

f = Fig()
a = f.axes(14, 6, 104, 66, (0, 4), (0, 3), "", "", ((.6, "*a*"), (3.4, "*b*")), (), grid=False)
def up_09b_06(x: float):
    return 2.1 + .5 * sin(1.3 * x)
def lo_09b_06(x: float):
    return .55 + .13 * (x - 1.6) ** 2
up, lo = up_09b_06, lo_09b_06
area(a, up, .6, 3.4, "l", lo); area(a, up, 1.9, 2.15, "gg", lo, 8); a.curve(up, .3, 3.8, 1.5); a.curve(lo, .3, 3.8, 1.5); a.text(.35, 2.62, "*f*", "m", 8.5); a.text(3.75, .85, "*g*", "m", 8.5); f.line(a.X(.6), a.Y(0), a.X(.6), a.Y(up(.6)), .5, 1); f.line(a.X(3.4), a.Y(0), a.X(3.4), a.Y(up(3.4)), .5, 1); f.text(66, 91, "strip (*f* − *g*) d*x*", 7.5)
x0, Yc, k = 146, 40, 25
def rad_09b_06(t: float):
    return .72 + .38 * sin(1.5 * t + .3)
rad = rad_09b_06; e = .2
f.poly([(x0 + 27 * t, Yc - k * rad(t)) for t in span(0, 3.6, 60)], 1.4); f.poly([(x0 + 27 * t, Yc + k * rad(t)) for t in span(0, 3.6, 60)], 1.4); f.ellipse(x0, Yc, e * k * rad(0), k * rad(0), "l", 1)
f.poly([(x0 + 27 * 3.6 + e * k * rad(3.6) * cos(t), Yc - k * rad(3.6) * sin(t)) for t in span(-pi / 2, pi / 2, 30)], 1)
t0 = 1.75; rr = k * rad(t0)
for dx in (0, 5):
    f.ellipse(x0 + 27 * t0 + dx, Yc, e * rr, rr, "gg", .9)
f.line(x0 + 27 * t0, Yc - rr, x0 + 27 * t0 + 5, Yc - rr, .9); f.line(x0 + 27 * t0, Yc + rr, x0 + 27 * t0 + 5, Yc + rr, .9); f.line(x0 - 8, Yc, 256, Yc, .4, 3); f.arrow(x0 + 27 * t0 + 5, Yc, x0 + 27 * t0 + 5, Yc - rr, .8, s=4); f.text(x0 + 27 * t0 - 12, Yc - rr / 2 + 2, "*r*", 8.5, "e"); f.text(198, 91, "slice π *r*^2 d*x*", 7.5); f.save("09B-06")

f = Fig()
def p_09b_07(x: float, y: float):
    return (16 + 30 * x, 74 - 26 * y)
map_point = p_09b_07
def g_09b_07(x: float):
    return .2 + .22 * x * x
g = g_09b_07
f.line(12, 80, 124, 80, .5); f.poly([map_point(x, g(x)) for x in span(0, 3.4, 60)], 1.7); p, q = map_point(1.6, g(1.6)), map_point(2.7, g(2.7)); f.line(*p, q[0], p[1], .9, 1); f.line(q[0], p[1], *q, .9, 1); f.line(*p, *q, 1); f.dot(*p); f.dot(*q); f.text((p[0] + q[0]) / 2, p[1] + 9, "d*x*", 8); f.text(q[0] + 5, (p[1] + q[1]) / 2 + 4, "d*y*", 8, "s"); f.text((p[0] + q[0]) / 2 - 6, (p[1] + q[1]) / 2 - 4, "d*s*", 8, "e"); f.text(64, 91, "Pythagoras on a tiny step", 7.5)
x0, Yc, k = 152, 40, 27
def rad_09b_07(t: float):
    return .42 + .15 * t
rad = rad_09b_07; e = .22
def S(t: float):
    return x0 + 27 * t
t1, t2 = 1.7, 2.15; band = [(S(t1) + e * k * rad(t1) * cos(t), Yc - k * rad(t1) * sin(t)) for t in span(-pi / 2, pi / 2, 30)] + [(S(t2) + e * k * rad(t2) * cos(t), Yc - k * rad(t2) * sin(t)) for t in span(pi / 2, -pi / 2, 30)]
f.poly(band, .9, 0, "gg", True); f.line(S(0), Yc - k * rad(0), S(3.5), Yc - k * rad(3.5), 1.4); f.line(S(0), Yc + k * rad(0), S(3.5), Yc + k * rad(3.5), 1.4); f.ellipse(S(0), Yc, e * k * rad(0), k * rad(0), "w", 1); f.poly([(S(3.5) + e * k * rad(3.5) * cos(t), Yc - k * rad(3.5) * sin(t)) for t in span(-pi / 2, pi / 2, 30)], 1); f.line(x0 - 12, Yc, 258, Yc, .4, 3); f.text(S(1.75), 9, "d*s*", 8); f.text(198, 91, "band: 2π |*y*| d*s*", 7.5); f.save("09B-07")

f = Fig()
a = f.axes(30, 10, 92, 60, (0, 2 * pi), (-1.1, 1.1), "ω*t*", "", (0, (pi, "π"), (2 * pi, "2π")), ((-1, "−*A*"), 0, (1, "*A*")), grid=False); area(a, sin, 0, 2 * pi, "l"); a.curve(sin, w=1.6); a.hline(0, 0, .6); a.hline(1 / sqrt(2), 1, .9); f.text(76, 6, "signal: mean 0", 7.5); a.text(6.2, .8, "RMS = 0.71 *A*", "e", 7.5)
a = f.axes(160, 10, 92, 60, (0, 2 * pi), (0, 1.1), "ω*t*", "", (0, (pi, "π"), (2 * pi, "2π")), (0, (.5, "½*A*^2"), (1, "*A*^2")), grid=False); area(a, lambda t: sin(t) ** 2, 0, 2 * pi, "g"); a.curve(lambda t: sin(t) ** 2, w=1.6); a.hline(.5, 1, .9); f.text(206, 6, "its square: mean ½ *A*^2", 7.5); f.save("09B-08")

# ---- 09C slope and area, as motion
f = Fig(WIDE)
def s_09c_01(t: float):
    return t - 2 / pi * sin(pi * t / 2)
def v_09c_01(t: float):
    return 1 - cos(pi * t / 2)
def acc_09c_01(t: float):
    return pi / 2 * sin(pi * t / 2)
s, v, acc = s_09c_01, v_09c_01, acc_09c_01
assert abs(integral(v, 0, 4) - 4) < 1e-9 and abs(s(4) - 4) < 1e-9 and v(2) == 2
tk = (0, 1, 2, 3, 4)
a = f.axes(34, 12, 118, 64, (0, 4), (0, 4.4), "time [s]", "", tk, (0, 2, 4)); a.curve(s, w=1.7); a.data([(t, 2 + 2 * (t - 2)) for t in (1.15, 2.95)], .9, 1); a.dots([(2, 2)], 2.4); a.text(1.9, 2.9, "steepest here", "e", 7.5); f.text(93, 7, "*F*: position [m]", 8, bold=True)
b = f.axes(214, 12, 118, 64, (0, 4), (0, 2.2), "time [s]", "", tk, (0, 1, 2)); area(b, v, 0, 4); b.curve(v, w=1.7); b.dots([(2, 2)], 2.4); b.text(2, .75, "area 4 m", "m", 7.5); f.text(273, 7, "*f*: velocity [m/s]", 8, bold=True); b.text(2.4, 2.04, "highest", "s", 7.5)
c = f.axes(394, 12, 118, 64, (0, 4), (-1.75, 1.75), "time [s]", "", tk, (-1, 0, 1)); c.hline(0, 0, .6); c.curve(acc, w=1.7); c.dots([(2, 0)], 2.4); c.text(2.15, .22, "zero", "s", 7.5); f.text(453, 7, "*f* ′: acceleration [m/s^2]", 8, bold=True)
for x in (183, 363):
    f.arrow(x - 17, 36, x + 17, 36, 1.1); f.text(x, 31, "slope", 7.5); f.arrow(x + 17, 52, x - 17, 52, 1.1); f.text(x, 62, "area", 7.5)
f.save("09C-01")
