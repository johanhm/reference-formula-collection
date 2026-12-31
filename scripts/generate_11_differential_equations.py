"""Draw ordinary and partial differential equation figures (11A, 11B) from the card formulas."""

from __future__ import annotations

import itertools
from collections.abc import Callable
from math import cos, exp, hypot, pi, sin, sinh, sqrt

from figkit import WIDE, Fig, Point, span


def frame(ox: float, oy: float, s: float, t: float | None =None) -> Callable[[float, float], Point]:
    """Map plane coordinates to paper points; t is the vertical scale if it differs."""
    return lambda x, y: (ox + s * x, oy - (t or s) * y)


def rk4(F: Callable[..., tuple[float, ...]], p: tuple[float, ...], h: float, n: int) -> list[tuple[float, ...]]:
    """Trajectory of p' = F(p) with n fixed steps."""
    out = [p]
    for _ in range(n):
        a = F(*p); b = F(*(u + h / 2 * v for u, v in zip(p, a))); c = F(*(u + h / 2 * v for u, v in zip(p, b))); d = F(*(u + h * v for u, v in zip(p, c)))
        p = tuple(u + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4) for u, k1, k2, k3, k4 in zip(p, a, b, c, d)); out.append(p)
    return out


# ---- 11A ordinary equations
f = Fig()
a = f.axes(40, 8, 128, 66, (0, 4), (-1, 3), "*t*", "*y*", (0, 1, 2, 3, 4), (-1, 0, 1, 2, 3), grid=False)
def sl(t: float, y: float):
    return t - y
for i in range(17):
    for j in range(13):
        t, y = .125 + i * .24, -.9 + j * .32; m = sl(t, y); X, Y = 128 / 4, 66 / 4; l_value = hypot(X, m * Y); k = 3.0; f.line(a.X(t) - k * X / l_value, a.Y(y) + k * m * Y / l_value, a.X(t) + k * X / l_value, a.Y(y) - k * m * Y / l_value, .45)
def sol(y0: float) -> Callable[[float], float]:
    return lambda t: t - 1 + (y0 + 1) * exp(-t)
def evaluate_11a_01(t: float, y: float):
    return (1, sl(t, y))
chk = rk4(evaluate_11a_01, (0, 2), .01, 300)[-1]; assert abs(chk[1] - sol(2)(3)) < 1e-6
for y0, w in ((-.8, 1), (.5, 1), (2, 2.2)):
    a.curve(sol(y0), w=w)
a.dots([(0, 2)], 2.8); f.text(182, 22, "*y*′ = *t* − *y*", 8.5, "s"); f.text(182, 40, "start: *y*(0) = 2", 7.5, "s"); f.text(182, 58, "short lines: slope", 7.5, "s"); f.text(182, 68, "at every point", 7.5, "s"); f.save("11A-01")

f = Fig()
a = f.axes(36, 14, 84, 56, (0, 8), (0, 1.5), "*r t*", "*y* / *K*", (0, 4, 8), (0, .5, 1, 1.5), grid=False)
def lg(y0: float) -> Callable[[float], float]:
    return lambda t: 1 / (1 + (1 / y0 - 1) * exp(-t))
def evaluate_11a_02(t: float, y: float):
    return (1, y * (1 - y))
chk = rk4(evaluate_11a_02, (0, .05), .01, 400)[-1]; assert abs(chk[1] - lg(.05)(4)) < 1e-6
a.hline(1, 1, .7)
for y0 in (.02, .15, .5, 1.4):
    a.curve(lg(y0), w=1.5)
f.text(78, 9, "separable: growth to a limit", 7.5)
map_point = frame(202, 48, 14)
def U(x: float, y: float):
    return x * x + x * y + y * y
for c in (.35, 1.4, 3.1):
    pts = list[Point]()
    for t in span(0, 2 * pi, 120):
        r = sqrt(c / (1 + cos(t) * sin(t))); pts.append(map_point(r * cos(t), r * sin(t))); assert abs(U(r * cos(t), r * sin(t)) - c) < 1e-9
    f.poly(pts, 1.3)
f.arrow(160, 48, 246, 48, .5, s=3.5); f.arrow(202, 82, 202, 13, .5, s=3.5); f.text(251, 51, "*x*", 8); f.text(209, 18, "*y*", 8); f.text(202, 9, "exact: level curves of *U*", 7.5); f.text(202, 91, "*U* = *x*^2 + *xy* + *y*^2", 7.5); f.save("11A-02")

f = Fig()
a = f.axes(40, 14, 120, 58, (0, 5), (0, 1.1), "*t* / τ", "*u* / *U*", (0, 1, 2, 3, 4, 5), (0, (.632, "0.63"), 1), grid=False)
def g(t: float):
    return 1 - exp(-t)
assert abs(g(1) - .632) < 1e-3 and abs(g(3) - .95) < 1e-3
a.hline(1, 1, .7); a.curve(g, w=1.8); a.data([(0, 0), (1, 1)], .8, 1); a.data([(1, 0), (1, g(1)), (0, g(1))], .5, 2); a.dots([(1, g(1)), (3, g(3))], 2.3); f.text(a.X(1) + 5, a.Y(g(1)) + 8, "63% at τ", 7.5, "s"); f.text(a.X(3), a.Y(g(3)) + 12, "95% at 3τ", 7.5, "s")
f.line(184, 26, 194, 26, 1); f.rect(194, 21, 24, 10, "w", 1); f.line(218, 26, 240, 26, 1); f.line(240, 26, 240, 45, 1); f.line(231, 45, 249, 45, 1.6); f.line(231, 49, 249, 49, 1.6); f.line(240, 49, 240, 70, 1); f.line(184, 70, 240, 70, 1); f.circle(184, 48, 8, "w", 1); f.line(184, 26, 184, 40, 1); f.line(184, 56, 184, 70, 1); f.text(184, 51, "*U*", 8.5); f.text(206, 16, "*R*", 8.5); f.text(224, 50, "*C*", 8.5, "e"); f.arrow(254, 36, 254, 60, .8, s=4); f.text(252, 72, "*u*", 8.5); f.text(212, 88, "τ = *RC*", 8); f.save("11A-03")


def step(z: float) -> Callable[[float], float]:
    """Response of y'' + 2 z y' + y = 0 with y(0) = 1, y'(0) = 0."""
    if z < 1:
        w = sqrt(1 - z * z); return lambda t: exp(-z * t) * (cos(w * t) + z / w * sin(w * t))
    if z == 1:
        return lambda t: (1 + t) * exp(-t)
    p, q = -z + sqrt(z * z - 1), -z - sqrt(z * z - 1); return lambda t: (p * exp(q * t) - q * exp(p * t)) / (p - q)


for z in (.1, .4, 1, 2.5):
    def evaluate_11a_04(y: float, v: float, z: float = z):
        return (v, -2 * z * v - y)
    e = rk4(evaluate_11a_04, (1, 0), .01, 500)[-1]; assert abs(e[0] - step(z)(5)) < 1e-6
f = Fig()
a = f.axes(40, 8, 126, 66, (0, 14), (-1, 1), "ω_0 *t*", "*y* / *y*_0", (0, 5, 10), (-1, 0, 1), grid=False); a.hline(0, 0, .5)
for z, w, d in ((.1, 1.1, 0), (.4, 1.1, 1), (1, 2.1, 0), (2.5, 1.1, 2)):
    a.data([(t, step(z)(t)) for t in span(0, 14, 240)], w, d)
f.text(a.X(6.35), a.Y(.62), "ζ = 0.1", 7.5); f.text(a.X(2.3), a.Y(.82), "2.5", 7.5, "s"); f.text(a.X(3.2), a.Y(-.45), "0.4", 7.2); f.text(a.X(10.4), a.Y(-.9), "thick: ζ = 1", 7.5)
R = frame(222, 40, 22); f.arrow(184, 40, 256, 40, .6, s=4); f.arrow(222, 78, 222, 6, .6, s=4); f.poly([R(cos(t), sin(t)) for t in span(pi / 2, 3 * pi / 2, 60)], .6, 1); f.text(256, 50, "Re", 7.5); f.text(230, 11, "Im", 7.5, "s")


def cross(x: float, y: float, r: float =2.6, w: float =1.4):
    f.line(x - r, y - r, x + r, y + r, w); f.line(x - r, y + r, x + r, y - r, w)


for z in (.1, .4):
    w = sqrt(1 - z * z); cross(*R(-z, w)); cross(*R(-z, -w))
cross(*R(-1, 0), 3, 2); cross(*R(-2.5 + sqrt(5.25), 0)); f.text(222, 90, "roots λ / ω_0", 7.5); f.text(R(-1, 0)[0] - 5, R(0, 0)[1] - 5, "ζ = 1", 7.5, "e"); f.save("11A-04")

f = Fig()
z, W = .08, 1.0; a = f.axes(36, 14, 112, 58, (0, 40), (-7, 7), "ω_0 *t*", "*y* / *y*_{st}", (0, 20, 40), (-5, 0, 5), grid=False)
def evaluate_11a_05(y: float, v: float, t: float):
    return (v, sin(W * t) - 2 * z * v - y, 1)
tr = rk4(evaluate_11a_05, (0, 0, 0), .05, 800); a.hline(0, 0, .5); assert max(p[0] for p in tr) < 1 / (2 * z) + .01
a.data([(t, 1 / (2 * z)) for t in (0, 40)], .6, 1); a.data([(t, -1 / (2 * z)) for t in (0, 40)], .6, 1); a.data([(p[2], p[0]) for p in tr], 1.3); f.text(92, 9, "driven at resonance, ζ = 0.08", 7.5)
def mag(r: float, z: float):
    return 1 / sqrt((1 - r * r) ** 2 + (2 * z * r) ** 2)
b = f.axes(184, 14, 70, 58, (0, 2), (0, 7), "ω / ω_0", "", (0, 1, 2), (0, 2, 4, 6), grid=False); assert abs(mag(1, z) - 6.25) < 1e-9
for q, w, d in ((.08, 1.8, 0), (.2, 1.1, 0), (.5, 1.1, 1)):
    b.curve(lambda r, *, q = q: mag(r, q), w=w, dash=d)
f.text(219, 9, "steady amplitude", 7.5); f.text(b.X(1.12), b.Y(5.6), "ζ = 0.08", 7.2, "s"); f.text(b.X(1.18), b.Y(2.9), "0.2", 7.2, "s"); f.text(b.X(.42), b.Y(1.7), "0.5", 7.2); f.save("11A-05")

f = Fig()
map_point = frame(72, 82, 41); s_, w_ = -.35, 1.1
def Phi(t: float, x: float, y: float):
    return (exp(s_ * t) * (cos(w_ * t) * x - sin(w_ * t) * y), exp(s_ * t) * (sin(w_ * t) * x + cos(w_ * t) * y))
f.arrow(12, 82, 166, 82, .5, s=3.5); f.arrow(72, 90, 72, 4, .5, s=3.5); f.text(166, 91, "*x*_1", 8); f.text(62, 11, "*x*_2", 8)
box = [(1.35, .05), (2.05, .05), (2.05, .75), (1.35, .75)]
for t, fl in ((0, "gg"), (1.0, "g"), (2.1, "l")):
    f.poly([map_point(*Phi(t, *p)) for p in box], 1.1, 0, fl, True)
f.poly([map_point(*Phi(t, 1.7, .4)) for t in span(0, 2.1, 50)], .8, 1); q = map_point(*Phi(2.1, 1.7, .4)); p = map_point(*Phi(2.02, 1.7, .4)); f.head(*p, *q, 5)
f.dot(*map_point(1.7, .4), 1.8); f.text(map_point(1.7, 0)[0], map_point(0, .75)[1] - 4, "*t* = 0", 7.5); q = map_point(*Phi(1, 1.7, .4)); f.dot(*q, 1.8); f.text(q[0] + 14, q[1] - 8, "*t*_1", 8); q = map_point(*Phi(2.1, 1.7, .4)); f.text(q[0] - 14, q[1] + 3, "*t*_2", 8, "e")
f.text(178, 30, "every start state in", 7.5, "s"); f.text(178, 40, "the square is moved", 7.5, "s"); f.text(178, 50, "by the same matrix", 7.5, "s"); f.save("11A-06")

f = Fig(WIDE)
types = (("stable node", "λ = −1, −2", (-1, 0, 0, -2), 0), ("unstable node", "λ = 1, 2", (1, 0, 0, 2), 0), ("saddle", "λ = −1, 1", (0, 1, 1, 0), 0), ("stable spiral", "λ = −0.3 ± *j*", (-.3, 1, -1, -.3), 1), ("unstable spiral", "λ = 0.3 ± *j*", (.3, 1, -1, .3), 1), ("center", "λ = ± *j*", (0, 1, -1, 0), 1))
for k, (nm, ev, (a11, a12, a21, a22), spiral) in enumerate(types):
    ox, oy, s = 47 + 89 * k, 44, 36; f.rect(ox - s, oy - s, 2 * s, 2 * s, None, .5); f.line(ox - s, oy, ox + s, oy, .35); f.line(ox, oy - s, ox, oy + s, .35)
    def F(x: float, y: float, *, a11: float = a11, a12: float = a12, a21: float = a21, a22: float = a22):
        return (a11 * x + a12 * y, a21 * x + a22 * y)
    map_point = frame(ox, oy, s)
    if nm == "center":
        starts = [(r, 0, 1) for r in (.3, .6, .9)]
    elif spiral:
        starts = [(r * cos(t), r * sin(t), 1 if a11 < 0 else -1) for r, t in ((.98, 0), (.98, pi))]
    elif nm == "saddle":
        starts = [(x, y, d) for x, y in ((.02, .02), (-.02, -.02)) for d in (1,)] + [(.999, -.999, 1), (-.999, .999, 1)] + [(c * u, c * v, d) for c in (.35, .7) for u, v in ((1, 0), (-1, 0), (0, 1), (0, -1)) for d in (1, -1)]
    else:
        starts = [(cos(t) * .99, sin(t) * .99, 1 if a11 < 0 else -1) for t in [pi * i / 6 for i in range(12)]]
    for x, y, d in starts:
        def evaluate_11a_07(u: float, v: float, *, d: float = d):
            return tuple(d * c for c in F(u, v))
        tr = rk4(evaluate_11a_07, (x, y), .02, 1500 if spiral and nm != "center" else 315 if nm == "center" else 260); pts = list[Point]()
        for p in tr:
            if max(abs(p[0]), abs(p[1])) > 1 or (hypot(*p) < .03 and nm != "saddle"):
                break
            u, v = p
            pts.append((u, v))
        if d < 0:
            pts = pts[::-1]
        if len(pts) < 8:
            continue
        f.poly([map_point(*p) for p in pts], .9)
        arc_lengths: list[float] = [0]
        for p, q in itertools.pairwise(pts):
            arc_lengths.append(arc_lengths[-1] + hypot(q[0] - p[0], q[1] - p[1]))
        for frac in ((.18, .45) if spiral and nm != "center" else (.6,) if nm == "saddle" else (.5,) if nm != "center" else (.12,)):
            i = next(i for i, l in enumerate(arc_lengths) if l >= (frac if d > 0 or nm == "center" else 1 - frac) * arc_lengths[-1]); i = max(1, min(i, len(pts) - 1)); f.head(*map_point(*pts[i - 1]), *map_point(*pts[i]), 4.6)
    f.dot(ox, oy, 2.2) if a11 <= 0 and nm != "saddle" else f.circle(ox, oy, 2.2, "w", .9); f.text(ox, 92, nm, 8, bold=True); f.text(ox, 103, ev, 7.8)
f.save("11A-07")

# ---- 11B partial differential equations
f = Fig()
a = f.axes(40, 10, 140, 62, (0, 1), (-1.1, 1.1), "*x* / *L*", "*y*", (0, .5, 1), (0,), grid=False); a.hline(0, 0, .6)
for q, w, d in ((1, 2.1, 0), (2, 2.1, 0), (.7, .9, 1), (1.4, .9, 1)):
    a.curve(lambda x, *, q = q: sin(q * pi * x) * (.95 if q in (1, 2) else .8), w=w, dash=d)
a.dots([(0, 0), (1, 0)], 2.8); f.text(a.X(.5), a.Y(1.02), "*n* = 1", 7.5); f.text(a.X(.75), a.Y(-1.0) - 8, "*n* = 2", 7.5); f.text(192, 24, "solid: *y* = 0", 7.5, "s"); f.text(192, 34, "at both ends", 7.5, "s"); f.text(192, 54, "dashed: other λ", 7.5, "s"); f.text(192, 64, "miss the target", 7.5, "s"); f.save("11B-01")

f = Fig()
for ox, m, n, tl in ((14, 1, 2, "φ_1 φ_2: areas cancel, ∫ = 0"), (142, 2, 2, "φ_2 φ_2: all positive, ∫ > 0")):
    a = f.axes(ox, 10, 106, 62, (0, 1), (-1.05, 1.05), "", "", (), (), grid=False)
    def h_11b_02(x: float, *, m: int = m, n: int = n):
        return sin(m * pi * x) * sin(n * pi * x)
    h = h_11b_02
    pts = [(x, h(x)) for x in span(0, 1, 101)]; f.poly([(a.X(x), a.Y(max(y, 0))) for x, y in pts] + [(a.X(1), a.Y(0)), (a.X(0), a.Y(0))], 0, 0, "gg", True); f.poly([(a.X(x), a.Y(min(y, 0))) for x, y in pts] + [(a.X(1), a.Y(0)), (a.X(0), a.Y(0))], 0, 0, "h1", True) if m != n else None
    a.hline(0, 0, .6); a.curve(lambda x, *, m = m: sin(m * pi * x), w=.8, dash=1); a.curve(lambda x, *, n = n: sin(n * pi * x), w=.8, dash=2 if m != n else 1); a.curve(h, w=1.7); f.text(ox + 53, 87, tl, 7.5)
s = sum(sin(pi * (k + .5) / 400) * sin(2 * pi * (k + .5) / 400) for k in range(400)); assert abs(s) < 1e-9; f.save("11B-02")

f = Fig()
for ox, tl, sub in ((44, "elliptic", "steady state"), (131, "parabolic", "heat conduction"), (218, "hyperbolic", "waves")):
    if tl == "elliptic":
        f.ellipse(ox, 38, 33, 25, "gg", 1.4)
    else:
        f.arrow(ox - 36, 66, ox + 38, 66, .6, s=3.5); f.arrow(ox - 34, 70, ox - 34, 8, .6, s=3.5); f.text(ox - 28, 12, "*t*", 8, "s"); f.text(ox + 38, 75, "*x*", 8, "e")
        if tl == "parabolic":
            f.rect(ox - 33.5, 38, 67, 27.5, "gg", 0); f.line(ox - 33, 38, ox + 33, 38, 1, 1)
        else:
            f.poly([(ox, 28), (ox - 25, 66), (ox + 25, 66)], 1, 0, "gg", True)
    f.dot(ox, 38 if tl != "hyperbolic" else 28, 2.7); f.text(ox, 83, tl, 7.5, bold=True); f.text(ox, 91, sub, 7.5)
f.save("11B-03")

f = Fig()
a = f.axes(40, 10, 132, 62, (-4, 4), (0, 1.05), "position *x* [cm]", "*T* / *T*_{max}", (-4, -2, 0, 2, 4), (0, .5, 1), grid=False); s0 = .5
for t, w in ((0, 2), (1, 1.4), (4, 1.1), (16, .9)):
    sg = sqrt(s0 ** 2 + 2 * .1 * t); a.curve(lambda x, *, sg = sg: s0 / sg * exp(-x * x / (2 * sg * sg)), w=w)
    f.text(a.X(0) + (7 if t == 0 else 0), a.Y(s0 / sg) + (6 if t == 0 else 8.5), f"{t} s", 7.2, "s" if t == 0 else "m")
f.text(186, 22, "hot spot in a rod", 7.5, "s"); f.text(186, 32, "of steel-like metal", 7.5, "s"); f.text(186, 42, "(α = 10 mm^2/s)", 7.5, "s"); f.text(186, 62, "the area under each", 7.5, "s"); f.text(186, 72, "curve stays the same", 7.5, "s"); f.save("11B-04")

f = Fig()
def P0(x: float):
    return exp(-(x / .55) ** 2)
for k, (t, yb) in enumerate(((0, 26), (1.2, 52), (2.6, 78))):
    map_point = frame(98, yb, 21, 18); f.line(8, yb, 188, yb, .5); f.poly([map_point(x, .5 * P0(x - t) + .5 * P0(x + t)) for x in span(-4.2, 4.2, 180)], 1.7); f.text(196, yb, ("*t* = 0", "*t*_1", "*t*_2")[k], 7.5, "s")
    if k:
        for d in (-1, 1):
            f.arrow(*map_point(d * (t + .7), .28), *map_point(d * (t + 1.35), .28), 1, s=4)
map_point = frame(98, 78, 21, 18); f.line(*map_point(2.6, -.12), *map_point(2.6, 0), .6); f.line(*map_point(0, -.12), *map_point(0, 0), .6); f.arrow(map_point(0, 0)[0], 86, map_point(2.6, 0)[0], 86, .6, s=3.5, both=True); f.text(map_point(2.6, 0)[0] + 5, 89, "*c t*_2", 7.5, "s"); f.text(222, 26, "released", 7.5, "s"); f.text(210, 52, "two halves", 7.5, "s"); f.text(210, 78, "run apart", 7.5, "s"); f.save("11B-05")

f = Fig()


def lap(x: float, y: float, n: int =41):
    """Unit square with u = 1 on the top edge and 0 on the other three edges."""
    return sum(4 / (k * pi) * sin(k * pi * x) * (sinh(k * pi * y) / sinh(k * pi)) for k in range(1, n, 2))


assert abs(lap(.5, .5) - .25) < 1e-6
X0, Y0, S = 34, 80, 66
for c in (.05, .1, .25, .5, .75):
    pts = list[Point]()
    for x in span(.004, .996, 90):
        lo, hi = 0, .97
        if lap(x, hi, 161) < c:
            continue
        for _ in range(22):
            m = (lo + hi) / 2; lo, hi = (m, hi) if lap(x, m, 161 if m > .85 else 41) < c else (lo, m)
        pts.append((X0 + S * x, Y0 - S * lo))
    f.poly([(X0, Y0 - S)] + pts + [(X0 + S, Y0 - S)], .9)
    def evaluate_11b_06(p: Point):
        return abs(p[0] - X0 - S / 2)
    f.text(X0 + S / 2, min(pts, key=evaluate_11b_06)[1] + 6.5, f"{c:g}", 6.5) if c != .05 else None
f.rect(X0, Y0 - S, S, S, None, 1.6); f.text(X0 + S / 2, Y0 - S - 4, "*u* = 1", 7.5); f.text(X0 - 4, Y0 - S / 2 + 3, "*u* = 0", 7.5, "e"); f.text(X0 + S + 4, Y0 - S / 2 + 3, "0", 7.5, "s"); f.text(X0 + S / 2, 90, "*u* = 0", 7.5)
q = (156, 42); f.circle(*q, 22, "l", .9); f.dot(*q, 2.7); f.text(q[0] + 6, q[1] + 3, "*u*_0", 8.5, "s")
for k in range(8):
    f.circle(q[0] + 22 * cos(k * pi / 4), q[1] + 22 * sin(k * pi / 4), 2.3, "w", .9)
f.text(188, 32, "center value =", 7.5, "s"); f.text(188, 42, "mean on the circle,", 7.5, "s"); f.text(188, 52, "so no peak inside", 7.5, "s"); f.save("11B-06")

f = Fig()
def bn(k: float):
    return 4 / (k * pi)
for i, (N, tl) in enumerate(((1, "1 term"), (5, "3 terms"), (19, "10 terms"))):
    ox = 16 + 62 * i; a = f.axes(ox, 14, 50, 46, (0, 1), (0, 1.4), "", "", (), (), grid=False); a.data([(0, 0), (0, 1), (1, 1), (1, 0)], .6, 1); a.data([(x, sum(bn(k) * sin(k * pi * x) for k in range(1, N + 1, 2))) for x in span(0, 1, 160)], 1.4); f.text(ox + 25, 72, tl, 7.5)
f.text(97, 86, "start profile (dashed) built from sine modes", 7.5); a = f.axes(210, 14, 42, 46, (0, .5), (0, 1), "", "", (), (), grid=False)
for n, w in ((1, 1.7), (2, 1.1), (3, 1.1)):
    a.curve(lambda t, *, n = n: exp(-n * n * pi * pi * t * .5), w=w); f.text(a.X((.22, .125, .02)[n - 1]) + 3, a.Y((.42, .13, .06)[n - 1]) - 1, f"*n* = {n}" if n == 1 else str(n), 7, "s") if n < 3 else None
f.text(231, 72, "time", 7.5); f.text(231, 86, "decay of each mode", 7.5); f.save("11B-07")

f = Fig()
for ox, tl, sub in ((42, "Dirichlet", "value fixed"), (131, "Neumann", "slope fixed"), (220, "Robin", "value and slope linked")):
    x0 = ox - 20; f.rect(x0 - 14, 10, 14, 60, "l" if tl == "Robin" else "h1", .9); f.line(x0, 70, x0 + 56, 70, .6)
    if tl == "Dirichlet":
        for c in (12, 25, 38):
            f.poly([(x0 + 54 * t, 24 + c * (1 - exp(-2.2 * t))) for t in span(0, 1, 30)], 1.3)
        f.dot(x0, 24, 2.8); f.text(x0 + 6, 20, "*T*_{wall}", 7.5, "s")
    elif tl == "Neumann":
        for c in (24, 36, 48):
            f.poly([(x0 + 54 * t, c + 14 * t * t) for t in span(0, 1, 30)], 1.3); f.dot(x0, c, 2)
        f.text(x0 + 6, 18, "insulated", 7.5, "s")
    else:
        for h in (.5, 1.2, 3):  # -k dT/dx = h (T_f - T): all wall tangents aim at the fluid point
            y0 = 22 + 30 / (1 + h); f.poly([(x0 + 54 * t, y0 + (y0 - 22) / 14 * 54 * (1 - exp(-3 * t)) / 3) for t in span(0, 1, 30)], 1.3); f.line(x0 - 14, 22, x0, y0, .7, 1)
        f.dot(x0 - 14, 22, 2.4); f.text(x0 - 7, 78, "*k* / *h*_c", 7.2); f.text(x0 + 2, 20, "*T*_{fluid}", 7.5, "s")
    f.text(ox, 83, tl, 7.5, bold=True); f.text(ox, 91, sub, 7.5)
f.save("11B-08")
