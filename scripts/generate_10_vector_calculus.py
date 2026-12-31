"""Draw multivariable and vector calculus figures (10A, 10B, 10C) from the card formulas."""

from __future__ import annotations

from collections.abc import Callable, Iterable
from math import atan2, cos, degrees, exp, hypot, log, pi, sin, sqrt
from typing import NamedTuple

from figkit import Fig, Fill, Point, span


class Projection(NamedTuple):
    project: Callable[[float, float, float], Point]
    depth: Callable[[float, float], float]

    def __call__(self, x: float, y: float, z: float) -> Point:
        return self.project(x, y, z)


def frame(ox: float, oy: float, s: float) -> Callable[[float, float], Point]:
    """Map plane coordinates to paper points with equal scale on both axes."""
    return lambda x, y: (ox + s * x, oy - s * y)


def camera(ox: float, oy: float, s: float, az: float =35, el: float =24, zs: float =1.0) -> Projection:
    """Orthographic view of (x, y, z): turn by az, look down by el degrees; zs stretches z."""
    ca, sa, ce, se = cos(az * pi / 180), sin(az * pi / 180), cos(el * pi / 180), sin(el * pi / 180)

    def proj(x: float, y: float, z: float):
        u, d = -x * sa + y * ca, x * ca + y * sa
        return ox + s * u, oy - s * (z * zs * ce - d * se)
    def evaluate_10a_01(x: float, y: float):
        return x * ca + y * sa
    return Projection(proj, evaluate_10a_01)


def surface(f: Fig, Q: Projection, fn: Callable[[float, float], float], lo: float, hi: float, m: int =12, w: float =.35, fill: Fill ="white"):
    """Wire surface drawn from back to front, so that near faces hide far ones."""
    h = (hi - lo) / m; cells = [(lo + h * i, lo + h * j) for i in range(m) for j in range(m)]
    for x, y in sorted(cells, key=lambda c: Q.depth(c[0] + h / 2, c[1] + h / 2)):
        f.poly([Q(a, b, fn(a, b)) for a, b in ((x, y), (x + h, y), (x + h, y + h), (x, y + h))], w, 0, fill, True)


def name(f: Fig, x: float, y: float, s: str, a: str = "m", size: float = 8.5):
    """Bold italic vector name."""
    f.text(x, y, s, size, a, bold=True, ital=True)


# ---- 10A several variables
f = Fig()
def g_10a_01(x: float, y: float):
    return 1.75 - .28 * x * x - .42 * y * y
g = g_10a_01
def gx_10a_01(x: float, y: float):
    return -.56 * x
def gy_10a_01(x: float, y: float):
    return -.84 * y
gx, gy = gx_10a_01, gy_10a_01
camera_view = camera(92, 62, 27, 38, 26); surface(f, camera_view, g, -1.5, 1.5, 12, .3); x0, y0 = .5, .5
f.poly([camera_view(x, y0, g(x, y0)) for x in span(-1.5, 1.5, 40)], 1.6); f.poly([camera_view(x0, y, g(x0, y)) for y in span(-1.5, 1.5, 40)], 1.6, 1)
z0 = g(x0, y0); f.line(*camera_view(x0 - .95, y0, z0 - .95 * gx(x0, y0)), *camera_view(x0 + 1.15, y0, z0 + 1.15 * gx(x0, y0)), 1); f.line(*camera_view(x0, y0 - .95, z0 - .95 * gy(x0, y0)), *camera_view(x0, y0 + 1.15, z0 + 1.15 * gy(x0, y0)), 1); f.dot(*camera_view(x0, y0, z0), 2.6)
o = camera_view(1.9, -1.9, 0); ex, ey = camera_view(2.6, -1.9, 0), camera_view(1.9, -1.2, 0); ez = camera_view(1.9, -1.9, .7); f.arrow(*o, *ex, .8, s=4); f.arrow(*o, *ey, .8, s=4); f.arrow(*o, *ez, .8, s=4); f.text(ex[0] - 5, ex[1] + 4, "*x*", 8); f.text(ey[0] + 6, ey[1] + 4, "*y*", 8); f.text(ez[0], ez[1] - 3, "*z*", 8)
f.text(166, 24, "solid cut: *y* fixed", 7.5, "s"); f.text(166, 34, "its slope is ∂*f* /∂*x*", 7.5, "s"); f.text(166, 54, "dashed cut: *x* fixed", 7.5, "s"); f.text(166, 64, "its slope is ∂*f* /∂*y*", 7.5, "s"); f.save("10A-01")

f = Fig()
def g_10a_02(x: float, y: float):
    return x * x / 4 + y * y
g = g_10a_02
def grad(x: float, y: float):
    return (x / 2, 2 * y)
map_point = frame(82, 45, 25)
for c in (.35, .9, 1.7):
    f.poly([map_point(2 * sqrt(c) * cos(t), sqrt(c) * sin(t)) for t in span(0, 2 * pi, 100)], .9)
for t in (18, 62, 118, 162, 242, 298):
    x, y = 2 * sqrt(.9) * cos(t * pi / 180), sqrt(.9) * sin(t * pi / 180); u, v = grad(x, y); k = .42; f.dot(*map_point(x, y), 1.7); f.arrow(*map_point(x, y), *map_point(x + k * u, y + k * v), 1.3, s=4.5)
f.text(82, 48, "low", 7.5)
q = (188, 52); f.arrow(*q, q[0] + 40, q[1] - 24, 1.7); f.arrow(*q, q[0] + 46, q[1] + 12, 1); f.arc(*q, 17, degrees(atan2(-12, 46)), degrees(atan2(24, 40)), .6); f.text(q[0] + 24, q[1] + 1, "θ", 8); f.text(q[0] + 44, q[1] - 26, "∇*f*", 9, "s"); name(f, q[0] + 53, q[1] + 16, "u"); f.dot(*q, 2)
f.line(q[0] - 24, q[1] - 40 + 0, q[0] + 12, q[1] + 20, .8, 1); f.text(186, 82, "along the level line: slope 0", 7.5); f.arrow(186, 75, q[0] + 5, q[1] + 11, .5, s=3); f.save("10A-02")

f = Fig()
def g_10a_03(x: float, y: float):
    return 1.2 * exp(-((x - 2.5) ** 2 / 2.6 + (y - 1.3) ** 2 / .9))
g = g_10a_03; map_point = frame(10, 78, 31)
for c in (.25, .5, .75, 1):
    r = sqrt(-log(c / 1.2)); f.poly([map_point(2.5 + sqrt(2.6) * r * cos(t), 1.3 + sqrt(.9) * r * sin(t)) for t in span(0, 2 * pi, 100)], .6)
def path(t: float):
    return (.25 + 1.3 * t, .42 + .2 * t + .05 * t * t)
pts = [path(t) for t in span(0, 2.8, 60)]; f.flow([map_point(*p) for p in pts], 1.7)
t0 = 1.0; x, y = path(t0); dx, dy = 1.3, .2 + .1 * t0; G = (-(2 * (x - 2.5) / 2.6) * g(x, y), -(2 * (y - 1.3) / .9) * g(x, y))
f.dot(*map_point(x, y), 2.4); f.arrow(*map_point(x, y), *map_point(x + .8 * dx, y + .8 * dy), 1.3); f.arrow(*map_point(x, y), *map_point(x + 1.0 * G[0], y + 1.0 * G[1]), 1.3); f.text(map_point(x + .8 * dx, 0)[0] + 5, map_point(0, y + .8 * dy)[1] + 14, "*r* ′", 8.5); f.text(map_point(x + 1.0 * G[0], 0)[0] - 1, map_point(0, y + 1.0 * G[1])[1] - 3, "∇*f*", 8, "e", bg=True); f.text(20, 88, "path *r*(*t*) over a map of *f*", 7.5, "s")
a = f.axes(172, 12, 80, 58, (0, 3), (0, 1.3), "time *t*", "", (0, (1, "*t*_0"), 2, 3), (), grid=False)
def h_10a_03(t: float, *, path: Callable[[float], Point] = path):
    return g_10a_03(*path(t))
h = h_10a_03; a.curve(h, w=1.6); s = (h(t0 + 1e-5) - h(t0 - 1e-5)) / 2e-5; assert abs(s - (G[0] * dx + G[1] * dy)) < 1e-6
a.data([(t, h(t0) + s * (t - t0)) for t in (.3, 1.7)], .9, 1); a.dots([(t0, h(t0))], 2.2); f.text(212, 8, "*f* along the path", 7.5); f.save("10A-03")

f = Fig()
def x_10a_04(u: float, v: float):
    return (u + .28 * v * v, v + .22 * u * v)
paper_x = x_10a_04
def J(u: float, v: float):
    return ((1, .56 * v), (.22 * v, 1 + .22 * u))
A_, B_ = frame(18, 74, 20), frame(140, 80, 15.2); n = 3
for k in range(n + 1):
    f.line(*A_(k, 0), *A_(k, n), .5); f.line(*A_(0, k), *A_(n, k), .5); f.poly([B_(*paper_x(k, t)) for t in span(0, n, 30)], .5); f.poly([B_(*paper_x(t, k)) for t in span(0, n, 30)], .5)
u0, v0 = 1, 1; f.rect(*A_(1, 2), 20, 20, "gg", 1)
f.poly([B_(*paper_x(u0 + t, v0)) for t in span(0, 1, 9)] + [B_(*paper_x(u0 + 1, v0 + t)) for t in span(0, 1, 9)] + [B_(*paper_x(u0 + 1 - t, v0 + 1)) for t in span(0, 1, 9)] + [B_(*paper_x(u0, v0 + 1 - t)) for t in span(0, 1, 9)], 1, 0, "gg", True)
p = paper_x(1, 1); (a11, a12), (a21, a22) = J(1, 1); f.arrow(*B_(*p), *B_(p[0] + a11, p[1] + a21), 1.7); f.arrow(*B_(*p), *B_(p[0] + a12, p[1] + a22), 1.7)
f.arrow(86, 44, 116, 44, 1.2); f.text(101, 39, "*x*(*u*, *v*)", 7.5); f.text(48, 88, "*u*, *v*: area 1", 7.5); f.text(190, 91, "*x*, *y*: area ≈ |det *J* |", 7.5); det = a11 * a22 - a12 * a21; assert abs(det - (1.22 - .1232)) < 1e-12; f.save("10A-04")

f = Fig()
critical_surfaces: tuple[tuple[float, Callable[[float, float], float], float, str, str, float], ...] = (
    (44, lambda x, y: .34 * (x * x + y * y), 1, "minimum", "both λ > 0", 62),
    (131, lambda x, y: 1.5 - .34 * (x * x + y * y), 1, "maximum", "both λ < 0", 62),
    (218, lambda x, y: .75 + .3 * (x * x - y * y), 1, "saddle", "λ of both signs", 62),
)
for ox, fn, zs, tl, sub, oy in critical_surfaces:
    camera_view = camera(ox, oy, 18, 32, 24, 1.15); surface(f, camera_view, fn, -1.45, 1.45, 10, .4); f.dot(*camera_view(0, 0, fn(0, 0)), 2.4); f.text(ox, 82, tl, 7.5, bold=True); f.text(ox, 91, sub, 7.5)
f.save("10A-05")

f = Fig()
map_point = frame(20, 80, 25); f.arrow(14, 80, 128, 80, .6, s=4); f.arrow(20, 86, 20, 6, .6, s=4); f.text(132, 90, "*x*", 8.5); f.text(12, 11, "*y*", 8.5)
def con(t: float):
    return (sqrt(8) * cos(t), sqrt(2) * sin(t))
f.poly([map_point(*con(t)) for t in span(0, pi / 2, 60)], 1.8)
for c in (1, 2, 3):
    f.poly([map_point(x, c / x) for x in span(c / 2.75, 4.1, 80) if c / x <= 2.75], .8, 1); f.text(map_point(4.1, 0)[0] + (3 if c == 3 else 14.2), map_point(0, c / 4.1)[1] + 1.8, "*f* = 3" if c == 3 else str(c), 7.2, "s")
f.dot(*map_point(2, 1), 2.6); k = .55; assert abs(4 / 8 + 1 / 2 - 1) < 1e-12 and abs(1 / 2 - 2 * (2 / 8)) < 1e-12  # grad f = (1, 2) = 2 grad g, grad g = (1/2, 1)
f.arrow(*map_point(2, 1), *map_point(2 + 1 * k, 1 + 2 * k), 1.5); f.arrow(*map_point(2, 1), *map_point(2 + .5 * k, 1 + k), 2.4, s=5.5); f.text(map_point(2 + k, 0)[0] + 4, map_point(0, 1 + 2 * k)[1] + 4, "∇*f*", 8, "s"); f.text(map_point(2, 0)[0] - 3, map_point(0, 1 + .8 * k)[1], " ∇*g* ", 8, "e", bg=True)
f.text(160, 22, "maximize *f* = *xy*", 7.5, "s"); f.text(160, 34, "on *x*^2/8 + *y*^2/2 = 1", 7.5, "s"); f.text(160, 54, "best point (2, 1): *f* = 2", 7.5, "s", bold=False); f.text(160, 66, "the curves touch, λ = 2", 7.5, "s"); f.save("10A-06")

f = Fig()
def low_10a_07(x: float):
    return x * x
def top_10a_07(x: float):
    return x
low, top = low_10a_07, top_10a_07
for ox, tl in ((22, "d*y* d*x*: *y* from *x*^2 to *x*"), (152, "d*x* d*y*: *x* from *y* to √*y*")):
    map_point = frame(ox, 72, 60); f.arrow(ox, 72, ox + 82, 72, .6, s=4); f.arrow(ox, 72, ox, 4, .6, s=4); f.text(ox + 86, 74, "*x*", 8); f.text(ox - 6, 9, "*y*", 8)
    f.poly([map_point(x, x) for x in (0, 1)] + [map_point(x, x * x) for x in span(1, 0, 40)], 1.3, 0, "l", True)
    if ox == 22:
        f.poly([map_point(.52, .27), map_point(.52, .52), map_point(.6, .6), map_point(.6, .36)], .8, 0, "gg", True); f.line(*map_point(.56, 0), *map_point(.56, .3), .5, 2); f.text(map_point(.56, 0)[0], 81, "*x*", 7.5); f.arrow(ox + 58, 60, ox + 74, 60, .6, s=3.5)
    else:
        f.poly([map_point(.5, .5), map_point(sqrt(.5), .5), map_point(sqrt(.42), .42), map_point(.42, .42)], .8, 0, "gg", True); f.line(*map_point(0, .46), *map_point(.46, .46), .5, 2); f.text(ox - 6, map_point(0, .46)[1] + 3, "*y*", 7.5); f.arrow(ox + 58, 66, ox + 58, 50, .6, s=3.5)
    f.text(ox + 1, 91, "∫∫", 7.5, "e"); f.text(ox + 3, 91, tl, 7.5, "s")
s = sum(((k + .5) / 2000) - ((k + .5) / 2000) ** 2 for k in range(2000)) / 2000; assert abs(s - 1 / 6) < 1e-6; f.save("10A-07")

f = Fig()
o = (20, 80); r1, r2, t1, t2 = 58, 76, 28, 48
def c_10a_08(r: float, t: float):
    return (o[0] + r * cos(t * pi / 180), o[1] - r * sin(t * pi / 180))
c = c_10a_08
f.arrow(*o, 122, 80, .6, s=4); f.arrow(*o, 20, 4, .6, s=4); f.line(*o, *c(84, t1), .5, 1); f.line(*o, *c(84, t2), .5, 1); f.poly([c(r1, t) for t in span(t1, t2, 20)] + [c(r2, t) for t in span(t2, t1, 20)], 1.1, 0, "gg", True); f.arc(*o, 24, 0, t1, .6, arrow=True); f.text(50, 75, "θ", 8.5)
f.arc(*o, 40, t1, t2, .6); f.text(c(47, 38)[0], c(47, 38)[1] + 3, "dθ", 7.5); q = c((r1 + r2) / 2, t1); f.text(q[0] + 6, q[1] + 9, "d*r*", 8, "s"); q = c(r2, 38); f.text(q[0] + 5, q[1] + 1, "*r* dθ", 8, "s"); q = c(30, t2); f.text(q[0] - 4, q[1] - 2, "*r*", 8.5, "e"); f.text(68, 91, "area *r* dθ · d*r*", 7.5)
cx, cy = 160, 42
for r, fl in ((30, "l"), (23, "gg"), (19, "l")):
    f.circle(cx, cy, r, fl, .7)
f.dot(cx, cy, 1.5); f.text(cx, 91, "ring 2π*r* d*r*", 7.5); f.arrow(193, 42, 205, 42, 1)
f.poly([(206, 72), (246, 72), (246, 12)], .9, 0, "l", True); f.poly([(231, 72), (236, 72), (236, 27), (231, 34.5)], .7, 0, "gg", True); f.text(226, 82, "*R*", 8); f.text(256, 42, "2π*R*", 8, rot=-90); f.text(229, 91, "½ · *R* · 2π*R*", 7.5); f.save("10A-08")

# ---- 10B vector fields


def field(f: Fig, P: Callable[[float, float], Point], F: Callable[[float, float], Point], pts: Iterable[Point], k: float, w: float =.8, s: float =3.6, lim: float | None =None):
    """Arrows centered at the given points, length k |F|."""
    for x, y in pts:
        u, v = F(x, y)
        if hypot(u, v) * k > .05 and (lim is None or hypot(u, v) * k < lim):
            f.arrow(*P(x - k * u / 2, y - k * v / 2), *P(x + k * u / 2, y + k * v / 2), w, s=s)


grid = [(x, y) for x in (-1.5, -.75, 0, .75, 1.5) for y in (-1.5, -.75, 0, .75, 1.5)]
f = Fig()
divergence_fields: tuple[tuple[float, Callable[[float, float], Point], str, str], ...] = (
    (44, lambda x, y: (x / 2, y / 2), "source", "∇ · *F* > 0"),
    (131, lambda x, y: (-x / 2, -y / 2), "sink", "∇ · *F* < 0"),
    (218, lambda x, y: (.55, .22), "in = out", "∇ · *F* = 0"),
)
for ox, figure, tl, sub in divergence_fields:
    map_point = frame(ox, 37, 19); f.rect(*map_point(-.75 * 1.15, .75 * 1.15), 2 * .75 * 1.15 * 19, 2 * .75 * 1.15 * 19, "l", .9, 1); field(f, map_point, figure, grid, .8); f.text(ox, 81, tl, 7.5, bold=True); f.text(ox, 91, sub.replace("*F*", "*F*"), 7.5)
f.save("10B-01")


def paddle(f: Fig, x: float, y: float, turn: float):
    f.circle(x, y, 10.5, "w", .8)
    for d in (0, 45, 90, 135):
        c, s = cos(d * pi / 180), sin(d * pi / 180); f.line(x - 8 * c, y - 8 * s, x + 8 * c, y + 8 * s, 1.5)
    f.dot(x, y, 2)
    if turn:
        f.arc(x, y, 14, 20, 20 + 130 * turn, 1.2, arrow=True)


f = Fig()
curl_fields: tuple[tuple[float, Callable[[float, float], Point], str, str, int, Point], ...] = (
    (44, lambda x, y: (-y / 2, x / 2), "rigid rotation", "curl ≠ 0, turns", 1, (0, 0)),
    (131, lambda x, y: (.45 * (y + 1.9) * .75, 0), "shear flow", "curl ≠ 0, turns", -1, (0, 0)),
    (218, lambda x, y: (-y / (x * x + y * y + 1e-9), x / (x * x + y * y + 1e-9)), "free vortex", "curl = 0, only drifts", 0, (0, 1.12)),
)
for ox, figure, tl, sub, turn, at in curl_fields:
    map_point = frame(ox, 38, 19)
    if turn:
        field(f, map_point, figure, [p for p in grid if hypot(*p) > .9], .8 if turn == 1 else .62)
    else:
        for r in (.5, 1.12, 1.75):
            f.circle(*map_point(0, 0), 19 * r, None, .7)
            for t in ((200, 330) if r < 1 else (0, 180, 270) if r < 1.5 else (30, 120, 210, 300)):
                c, s = cos(t * pi / 180), sin(t * pi / 180); q = map_point(r * c, r * s); f.head(q[0] + s, q[1] + c, q[0] - 3 * s, q[1] - 3 * c, 5)
        f.dot(*map_point(0, 0), 2.4)
    paddle(f, *map_point(*at), turn)
    f.text(ox, 82, tl, 7.5, bold=True); f.text(ox, 91, sub, 7.5)
f.save("10B-02")

f = Fig()
for ox, curv, tl in ((44, .5, "∇^2*f* > 0"), (131, -.5, "∇^2*f* < 0"), (218, 0, "∇^2*f* = 0")):
    map_point = frame(ox, 50, 20)
    def g_10b_03(x: float, *, curv: float = curv):
        return curv * x * x + (.3 * x if not curv else 0) - (.35 if curv > 0 else -.55 if curv < 0 else 0)
    g = g_10b_03; f.line(ox - 36, 74, ox + 36, 74, .5); f.poly([map_point(x, g(x)) for x in span(-1.7, 1.7, 40)], 1.6); avg = (g(1) + g(-1)) / 2
    f.line(*map_point(-1, g(-1)), *map_point(1, g(1)), .8, 1)
    for x in (-1, 1):
        f.circle(*map_point(x, g(x)), 2.3, "w", .9); f.line(map_point(x, 0)[0], 72, map_point(x, 0)[0], 76, .7)
    f.dot(*map_point(0, g(0)), 2.6)
    if curv:
        f.arrow(*map_point(0, g(0)), *map_point(0, avg), 1.3, s=4.5)
    f.text(ox, 90, tl, 8)
f.text(44, 12, "neighbors higher", 7.5, ital=True); f.text(131, 12, "neighbors lower", 7.5, ital=True); f.text(218, 12, "in balance", 7.5, ital=True); f.save("10B-03")

f = Fig()
map_point = frame(16, 74, 28)
def r_10b_04(t: float):
    return (t, .55 + .75 * sin(.95 * t) + .16 * t)
r = r_10b_04
def d_10b_04(t: float):
    return (1, .75 * .95 * cos(.95 * t) + .16)
d = d_10b_04
def f_10b_04(x: float, y: float):
    return (.62 + .1 * y, .5 - .12 * x)
figure = f_10b_04
f.flow([map_point(*r(t)) for t in span(0, 4.6, 80)], 1.7); f.dot(*map_point(*r(0)), 2.2); f.text(14, 74, "*A*", 8.5); f.text(map_point(4.7, 0)[0] + 5, map_point(*r(4.6))[1] + 3, "*B*", 8.5)
for t in (.45, 1.3, 2.15, 3.0, 3.85):
    x, y = r(t); u, v = figure(x, y); f.arrow(*map_point(x, y), *map_point(x + .8 * u, y + .8 * v), .8, s=4)
f.text(74, 90, "field *F* along the path", 7.5)
q = (178, 66); f.arrow(*q, q[0] + 62, q[1], 1, 1); f.arrow(*q, q[0] + 44, q[1] - 40, 1.6); f.line(q[0], q[1], q[0] + 44, q[1], 2.8); f.line(q[0] + 44, q[1] - 40, q[0] + 44, q[1], .6, 2); f.arc(*q, 15, 0, 42, .6); f.text(q[0] + 21, q[1] - 5, "θ", 8); name(f, q[0] + 50, q[1] - 38, "F"); f.text(q[0] + 68, q[1] + 3, "d*r*", 8.5, "s"); f.text(q[0] + 22, q[1] + 12, "*F* cos θ", 7.5); f.text(212, 90, "only this part counts", 7.5); f.save("10B-04")

f = Fig()
map_point = frame(76, 45, 25)
def phi(x: float, y: float):
    return x + .18 * (x * x - y * y)
for c in (-1.0, -.2, .6, 1.4, 2.2):
    pts = list[Point]()
    for y in span(-1.5, 1.5, 60):
        # x from phi(x, y) = c on the right-hand branch
        disc = 1 + 4 * .18 * (c + .18 * y * y)
        if disc >= 0:
            pts.append(((-1 + sqrt(disc)) / (.36), y))
    f.poly([map_point(*p) for p in pts if -2.6 < p[0] < 2.7], .7, 1)
A, matrix_b = (-1.25, -.45), (1.75, .5); f.flow([map_point(A[0] + (matrix_b[0] - A[0]) * t, A[1] + (matrix_b[1] - A[1]) * t + 1.25 * sin(pi * t)) for t in span(0, 1, 40)], 1.6); f.flow([map_point(A[0] + (matrix_b[0] - A[0]) * t, A[1] + (matrix_b[1] - A[1]) * t - 1.0 * sin(pi * t)) for t in span(0, 1, 40)], 1.6)
f.dot(*map_point(*A), 2.5); f.dot(*map_point(*matrix_b), 2.5); f.text(map_point(*A)[0] - 8, map_point(*A)[1] + 4, "*A*", 8.5, bg=True); f.text(map_point(*matrix_b)[0] + 8, map_point(*matrix_b)[1] + 1, "*B*", 8.5, bg=True)
f.text(160, 22, "dashed: lines of equal φ", 7.5, "s"); f.text(160, 40, "both paths cross the same steps,", 7.5, "s"); f.text(160, 50, "so both integrals are equal", 7.5, "s"); f.text(160, 70, "closed loop:  ∮", 7.5, "s"); f.text(206, 70, "*F* · d*r* = 0", 7.5, "s"); f.save("10B-05")

f = Fig()
for ox, ang, tl, val in ((44, 0, "facing", "Φ = *F A*"), (131, 60, "tilted 60°", "Φ = ½ *F A*"), (218, 90, "edge-on", "Φ = 0")):
    c, s = cos(ang * pi / 180), sin(ang * pi / 180)
    for k in range(5):
        y = 16 + 12 * k; f.arrow(ox - 38, y, ox + 38, y, .6, s=3.5)
    # square plate of half height 22 seen from the side with some depth
    d = (7, -6); e = (22 * s, 22 * c); p0 = (ox - d[0] / 2, 40 - d[1] / 2)
    f.poly([(p0[0] - e[0], p0[1] - e[1]), (p0[0] + e[0], p0[1] + e[1]), (p0[0] + e[0] + d[0], p0[1] + e[1] + d[1]), (p0[0] - e[0] + d[0], p0[1] - e[1] + d[1])], 1, 0, "gg", True)
    f.arrow(ox, 40, ox + 24 * c, 40 - 24 * s, 1.8); f.text(ox + 24 * c + (6 if ang < 90 else 8), 40 - 24 * s + (-5 if ang < 90 else -3), "n", 8.5, bold=True, ital=True, bg=True); f.text(ox, 81, tl, 7.5, bold=True); f.text(ox, 91, val, 7.5)
name(f, 9, 12, "F"); f.save("10B-06")

f = Fig()
x0, y0, s = 14, 10, 20
for i in range(4):
    for j in range(3):
        cx, cy = x0 + s * (i + .5), y0 + s * (j + .5); f.rect(x0 + s * i, y0 + s * j, s, s, "l", .4); f.arc(cx, cy, 5.5, -60, 220, .7, arrow=True)
f.rect(x0, y0, 4 * s, 3 * s, None, 1.7)
for x, y, paper_x, paper_y in ((34, 70, 58, 70), (94, 48, 94, 32), (74, 10, 50, 10), (14, 32, 14, 48)):
    f.head(x, y, paper_x, paper_y, 7)
f.text(54, 82, "inside, neighbors cancel;", 7.5); f.text(54, 91, "only the edge remains", 7.5)
E_ = (196, 66, 44, 13); f.poly([(E_[0] + E_[2] * cos(t), E_[1] - 46 * sin(t) ** .8) if sin(t) > 0 else (E_[0] + E_[2] * cos(t), E_[1]) for t in span(0, pi, 60)] + [(E_[0] + E_[2] * cos(t), E_[1] + E_[3] * abs(sin(t))) for t in span(pi, 2 * pi, 60)], .9, 0, "l", True); f.ellipse(*E_, None, .5, 1)
f.poly([(E_[0] + E_[2] * cos(t), E_[1] + E_[3] * abs(sin(t))) for t in span(pi, 2 * pi, 60)], 2); f.head(186, 78.8, 200, 79, 7); f.arrow(214, 27, 226, 8, 1.4); name(f, 233, 11, "n"); f.text(196, 48, "surface *S*", 7.5); f.text(246, 82, "edge *C*", 7.5); f.save("10B-07")

f = Fig()
cx, cy = 66, 43
def R(t: float):
    return 1 + .13 * cos(2 * t + .5) + .06 * sin(3 * t)
def b_10b_08(t: float, k: int = 1):
    return (cx + 40 * k * R(t) * cos(t), cy - 30 * k * R(t) * sin(t))
matrix_b = b_10b_08
f.poly([matrix_b(t) for t in span(0, 2 * pi, 120)], 1.6, 0, "l", True)
for k in range(10):
    t = 2 * pi * k / 10 + .15; p, q = matrix_b(t - .01), matrix_b(t + .01); L = hypot(q[0] - p[0], q[1] - p[1]); nx, ny = -(q[1] - p[1]) / L, (q[0] - p[0]) / L; b = matrix_b(t); f.arrow(*b, b[0] + 11 * nx, b[1] + 11 * ny, .9, s=4)
for x, y in ((50, 38), (72, 30), (80, 52), (58, 56)):
    f.node(x, y, 5, "+", "w", 8)
f.text(66, 91, "flux out = sum of the sources", 7.5)
x0, y0, s = 160, 14, 26
for i in range(3):
    for j in range(2):
        f.rect(x0 + s * i, y0 + s * j, s, s, "l", .5)
f.rect(x0, y0, 3 * s, 2 * s, None, 1.6)
for i in (1, 2):
    for j in (0, 1):
        paper_x, paper_y = x0 + s * i, y0 + s * (j + .5); f.arrow(paper_x - 1, paper_y - 3, paper_x + 8, paper_y - 3, .8, s=3.5); f.arrow(paper_x + 1, paper_y + 3, paper_x - 8, paper_y + 3, .8, s=3.5)
for j in (0, 1):
    paper_y = y0 + s * (j + .5); f.arrow(x0, paper_y, x0 - 10, paper_y, 1.2, s=4.5); f.arrow(x0 + 3 * s, paper_y, x0 + 3 * s + 10, paper_y, 1.2, s=4.5)
f.text(199, 80, "inner walls: out of one", 7.5); f.text(199, 90, "cell is into the next", 7.5); f.save("10B-08")

# ---- 10C coordinates and operators
f = Fig((539, 148))


def view(ox: float, oy: float, s: float) -> Callable[[float, float, float], Point]:
    """Axonometric view with x to the lower left, y to the right, z up."""
    return lambda x, y, z: (ox + s * (-.66 * x + .92 * y), oy + s * (.45 * x + .2 * y - z))


def arc3(at: Callable[[float], Point], a: float, b: float):
    return [at(t) for t in span(a, b, 18)]


camera_view = view(74, 98, 58)
def cyl(r: float, t: float, z: float):
    return camera_view(r * cos(t), r * sin(t), z)
o_value = camera_view(0, 0, 0)
for v, l, dx, dy in (((1.2, 0, 0), "*x*", -5, 5), ((0, 1.45, 0), "*y*", 7, 4), ((0, 0, 1.55), "*z*", 8, 5)):
    f.arrow(*o_value, *camera_view(*v), .8, s=4.5); f.text(camera_view(*v)[0] + dx, camera_view(*v)[1] + dy, l, 9)
r1, r2, a1, a2, z1, z2 = .95, 1.3, 1.02, 1.47, .75, 1.2
for t in (a1, a2):
    f.line(*o_value, *cyl(r2, t, 0), .6, 1); f.line(*cyl(r2, t, 0), *cyl(r2, t, z1), .5, 2)
f.line(*camera_view(0, 0, z1), *cyl(r1, a1, z1), .6, 1); f.text(camera_view(0, 0, z1)[0] - 6, camera_view(0, 0, z1)[1] + 3, "*z*", 8.5, "e"); q = cyl(.5, a1, z1); f.text(q[0], q[1] - 4, "*r*", 8.5)
f.poly(arc3(lambda t: cyl(r2, t, z1), a1, a2) + arc3(lambda t: cyl(r2, t, z2), a2, a1), 1.1, 0, "l", True); f.poly([cyl(r1, a1, z1), cyl(r2, a1, z1), cyl(r2, a1, z2), cyl(r1, a1, z2)], 1.1, 0, "gg", True); f.poly(arc3(lambda t: cyl(r1, t, z2), a1, a2) + arc3(lambda t: cyl(r2, t, z2), a2, a1), 1.1, 0, "g", True)
f.poly(arc3(lambda t: cyl(.5, t, 0), 0, a1), .8); q = cyl(.62, .42, 0); f.text(q[0], q[1] + 4, "φ", 9); q = cyl(1.0, (a1 + a2) / 2, 0); f.poly(arc3(lambda t: cyl(.85, t, 0), a1, a2), .8); f.text(q[0] + 1, q[1] + 5, "dφ", 8)
q = cyl((r1 + r2) / 2, a1, z1); f.text(q[0] - 7, q[1] + 8, "d*r*", 8); q = cyl(r2, a2, (z1 + z2) / 2); f.text(q[0] + 5, q[1] + 3, "d*z*", 8, "s"); q = cyl(r2, (a1 + a2) / 2, z1); f.text(q[0] + 5, q[1] + 12, "*r* dφ", 8)
for k, s in enumerate(("*x* = *r* cos φ", "*y* = *r* sin φ", "*z* = *z*")):
    f.text(182, 40 + 13 * k, s, 8.5, "s")
f.text(182, 22, "Cylindrical", 9, "s", bold=True); f.text(182, 90, "d*V* = (d*r*) (*r* dφ) (d*z*)", 8.5, "s"); f.text(182, 108, "wires, pipes, shafts,\nrotating machines", 8, "s", ital=True)
camera_view = view(322, 100, 60)
def sph(r: float, th: float, ph: float):
    return camera_view(r * sin(th) * cos(ph), r * sin(th) * sin(ph), r * cos(th))
o_value = camera_view(0, 0, 0)
for v, l, dx, dy in (((1.15, 0, 0), "*x*", -5, 5), ((0, 1.45, 0), "*y*", 7, 4), ((0, 0, 1.55), "*z*", 8, 5)):
    f.arrow(*o_value, *camera_view(*v), .8, s=4.5); f.text(camera_view(*v)[0] + dx, camera_view(*v)[1] + dy, l, 9)
r1, r2, t1, t2, p1, p2 = 1.1, 1.5, .62, .98, 1.0, 1.47; g0 = r2 * sin(t2)
for p in (p1, p2):
    f.line(*o_value, *camera_view(g0 * cos(p), g0 * sin(p), 0), .6, 1); f.line(*sph(r2, t2, p), *camera_view(g0 * cos(p), g0 * sin(p), 0), .5, 2)
f.line(*o_value, *sph(r1, t1, p1), .6, 1); f.line(*o_value, *sph(r1, t2, p1), .6, 1)
f.poly(arc3(lambda t: sph(r2, t, p1), t1, t2) + arc3(lambda p: sph(r2, t2, p), p1, p2) + arc3(lambda t: sph(r2, t, p2), t2, t1) + arc3(lambda p: sph(r2, t1, p), p2, p1), 1.1, 0, "l", True); f.poly(arc3(lambda t: sph(r1, t, p1), t1, t2) + arc3(lambda t: sph(r2, t, p1), t2, t1), 1.1, 0, "gg", True); f.poly(arc3(lambda p: sph(r1, t2, p), p1, p2) + arc3(lambda p: sph(r2, t2, p), p2, p1), 1.1, 0, "g", True)
f.poly(arc3(lambda t: sph(.7, t, p1), 0, t1), .8); q = sph(.5, .33, p1); f.text(q[0], q[1] + 1, "θ", 9); f.poly(arc3(lambda p: camera_view(.45 * cos(p), .45 * sin(p), 0), 0, p1), .8); q = camera_view(.57 * cos(.38), .57 * sin(.38), 0); f.text(q[0], q[1] + 5, "φ", 9)
q = sph((r1 + r2) / 2, t1, p1); f.text(q[0] - 4, q[1] - 2, "d*r*", 8, "e"); q = sph(r2, (t1 + t2) / 2, p2); f.text(q[0] + 5, q[1] + 1, "*r* dθ", 8, "s"); q = sph(r2, t2, (p1 + p2) / 2); f.text(q[0] + 19, q[1] + 12, "*r* sin θ dφ", 8, "s", bg=True)
for k, s in enumerate(("*x* = *r* sin θ cos φ", "*y* = *r* sin θ sin φ", "*z* = *r* cos θ")):
    f.text(436, 40 + 13 * k, s, 8.5, "s")
f.text(436, 22, "Spherical", 9, "s", bold=True); f.text(436, 90, "d*V* = (d*r*) (*r* dθ) (*r* sin θ dφ)", 8.5, "s"); f.text(436, 108, "antennas, atoms,\nheat from a small source", 8, "s", ital=True); f.save("10C-01")

f = Fig()
for x, s, l in ((20, "φ", "scalar"), (92, "*F*", "vector"), (164, "*G*", "vector"), (236, "ρ", "scalar")):
    f.node(x, 38, 13, s, "l", 9.5, bold="*" in s); f.text(x, 62, l, 7.5)
for x, s in ((56, "grad"), (128, "curl"), (200, "div")):
    f.arrow(x - 22, 38, x + 22, 38, 1.3); f.text(x, 32, s, 8, bold=True)
f.bend(24, 23, 92, -8, 160, 23, .8, 1); f.text(92, 15, "always 0", 7.5, bg=True); f.bend(96, 52, 164, 92, 232, 52, .8, 1); f.text(164, 76, "always 0", 7.5, bg=True); f.save("10C-04")

f = Fig()
decomposition_fields: tuple[tuple[float, Callable[[float, float], Point], str, str | None], ...] = (
    (44, lambda x, y: (.5 * x, .5 * y), "−∇φ: sources only", None),
    (131, lambda x, y: (-.5 * y, .5 * x), "∇ × *A*: swirl only", "+"),
    (218, lambda x, y: (.5 * x - .5 * y, .5 * y + .5 * x), "sum: spiral out", "="),
)
for ox, figure, tl, op in decomposition_fields:
    map_point = frame(ox, 40, 17); pts = [(r * cos(t * pi / 4 + (.39 if r > 1 else 0)), r * sin(t * pi / 4 + (.39 if r > 1 else 0))) for r in (.7, 1.45) for t in range(8)]; field(f, map_point, figure, pts, .95, 1); f.dot(*map_point(0, 0), 2); f.text(ox, 88, tl, 7.5)
f.text(87, 44, "+", 13); f.text(174, 44, "=", 13); f.save("10C-05")
