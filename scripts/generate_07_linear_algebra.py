"""Draw linear-algebra figures (07A vectors, 07B matrices, 07C decompositions and tensors) from the card formulas."""

from __future__ import annotations

from collections.abc import Callable, Iterable, Sequence
from math import atan2, cos, degrees, hypot, pi, radians, sin, sqrt

import numpy as np
from figkit import WIDE, Fig, Fill, Point, span
from numpy.typing import ArrayLike, NDArray

LIGHT = "#d4d4d4"


def frame(ox: float, oy: float, s: float) -> Callable[[float, float], Point]:
    """Map plane coordinates to paper points with equal scale on both axes."""
    return lambda x, y: (ox + s * x, oy - s * y)


def components(values: Iterable[float]) -> Point:
    x, y = values
    return x, y


def vec(f: Fig, P: Callable[[float, float], Point], a: Iterable[float], b: Iterable[float], w: float = 1.2, dash: int = 0, s: float = 5):
    f.arrow(*P(*components(a)), *P(*components(b)), w, dash, s=s)


def name(f: Fig, x: float, y: float, s: str, a: str = "m", size: float = 8.5):
    """Bold italic vector name."""
    f.text(x, y, s, size, a, bold=True, ital=True)


def gray(f: Fig, x: float, y: float, X: float, Y: float, w: float =.5):
    f.raw(f'<path d="M{x:.2f} {y:.2f}L{X:.2f} {Y:.2f}" stroke="{LIGHT}" stroke-width="{w}"/>')


def clip(p: Point, d: Point, box: tuple[float, float, float, float]):
    """Part of the line p + t d inside box = (x0, y0, x1, y1), as two points or None."""
    lo, hi = -1e9, 1e9
    for q, e, a, b in ((p[0], d[0], box[0], box[2]), (p[1], d[1], box[1], box[3])):
        if abs(e) < 1e-12:
            if not a <= q <= b:
                return None
            continue
        t, u = sorted(((a - q) / e, (b - q) / e)); lo, hi = max(lo, t), min(hi, u)
    return None if lo >= hi else ((p[0] + lo * d[0], p[1] + lo * d[1]), (p[0] + hi * d[0], p[1] + hi * d[1]))


def right_angle(f: Fig, P: Callable[[float, float], Point], center: Iterable[float], first: Iterable[float], second: Iterable[float], s: float):
    """Square corner mark at c between unit directions u and v."""
    c, u, v = components(center), components(first), components(second)
    f.poly([P(c[0] + s * u[0], c[1] + s * u[1]), P(c[0] + s * (u[0] + v[0]), c[1] + s * (u[1] + v[1])), P(c[0] + s * v[0], c[1] + s * v[1])], .6)


def matrix(f: Fig, x: float, y: float, rows: Sequence[Sequence[object]], size: float =7.5, pitch: float =9.5, col: float =15):
    """Bracketed matrix centered on (x, y)."""
    m, k = len(rows), len(rows[0]); w, h = k * col, m * pitch
    for sgn in (-1, 1):
        X = x + sgn * w / 2; f.poly([(X - sgn * 2.5, y - h / 2), (X, y - h / 2), (X, y + h / 2), (X - sgn * 2.5, y + h / 2)], .8)
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            f.text(x + (j - (k - 1) / 2) * col, y + (i - (m - 1) / 2) * pitch + size * .33, str(v).replace("-", "−"), size)


# ---- 07A vectors
f = Fig()
a, b = (3, .8), (1, 1.9)
map_point = frame(16, 80, 23); s = (a[0] + b[0], a[1] + b[1])
f.line(*map_point(*a), *map_point(*s), .7, 1); f.line(*map_point(*b), *map_point(*s), .7, 1)
vec(f, map_point, (0, 0), a); vec(f, map_point, (0, 0), b); vec(f, map_point, (0, 0), s, 1.9)
name(f, 60, 80, "a"); name(f, 21, 52, "b"); name(f, 112, 17, "a + b", "s"); f.text(62, 90, "sum: the diagonal", 7.5, ital=True)
map_point = frame(158, 80, 23)
vec(f, map_point, (0, 0), a); vec(f, map_point, (0, 0), b); vec(f, map_point, b, a, 1.9); name(f, 202, 80, "a"); name(f, 163, 52, "b"); name(f, 207, 46, "a − b", "s")
f.text(204, 90, "difference: from *b* to *a*", 7.5); f.save("07A-01")

f = Fig()
for ox, deg in ((14, 40), (104, 90), (196, 130)):
    map_point = frame(ox, 58, 22); t = radians(deg); a_value, B = (2.5, 0), (2 * cos(t), 2 * sin(t)); d = 5 * cos(t)
    f.line(*map_point(*B), *map_point(B[0], 0), .6, 1)
    if deg != 90:
        f.line(*map_point(0, -.1), *map_point(B[0], -.1), 2.4)
    else:
        right_angle(f, map_point, (0, 0), (1, 0), (0, 1), .35)
    vec(f, map_point, (0, 0), a_value); vec(f, map_point, (0, 0), B); name(f, map_point(*a_value)[0] - 3, 54, "a"); name(f, map_point(*B)[0] + (6 if deg <= 90 else -6), map_point(*B)[1] + 7, "b")
    if deg != 90:
        f.arc(*map_point(0, 0), 10, 0, deg, .6)
    f.text(map_point(1.25, 0)[0] - (14 if deg > 90 else 0), 76, f"θ = {deg}°", 7.5); f.text(map_point(1.25, 0)[0] - (14 if deg > 90 else 0), 88, ("*a* · *b* = " + (f"{d:+.1f}" if deg != 90 else "0")).replace("-", "−"), 7.5, bold=True)
assert abs(5 * cos(radians(40)) - 3.83) < .01
f.save("07A-02")

f = Fig()
a, b = np.array([2., 3]), np.array([4., 1]); par = a @ b / (b @ b) * b; per = a - par
assert np.allclose(par, (2.588, .647), atol=1e-3) and abs(per @ b) < 1e-12
map_point = frame(18, 78, 24); u = b / np.linalg.norm(b)
f.line(*map_point(*(-.3 * u)), *map_point(*(4.7 * u)), .5, 1); vec(f, map_point, (0, 0), b, .9); vec(f, map_point, (0, 0), par, 2.4, s=6); vec(f, map_point, (0, 0), a); vec(f, map_point, par, a, 1, 1); right_angle(f, map_point, par, u, (-u[1], u[0]), .3)
name(f, 34, 38, "a"); name(f, 122, 60, "b"); name(f, 54, 82, "p"); name(f, 78, 38, "r", "s")
for k, r in enumerate(("*a* = (2, 3),  *b* = (4, 1)", "*a* · *b* = 11,  *b* · *b* = 17", "*p* = (2.59, 0.65)", "*r* = *a* − *p* = (−0.59, 2.35)")):
    f.text(142, 20 + 14 * k, r, 7.5, "s")
f.text(142, 80, "|*r*| is the shortest distance\nfrom the point to the line", 7.5, "s"); f.save("07A-03")


def ortho(ox: float, oy: float, s: float) -> Callable[[Iterable[float]], Point]:
    """Simple axonometric projection of (x, y, z)."""
    def project(values: Iterable[float]) -> Point:
        x, y, z = values
        return ox + s * (y * .95 - x * .55), oy + s * (x * .38 + y * .12 - z)
    return project


f = Fig()
project = ortho(42, 62, 26); o, a, b = np.zeros(3), np.array([1.35, .5, 0]), np.array([0, 2.1, 0]); c = np.cross(a, b)
assert c[2] > 0 and abs(c[2] - 2.835) < 1e-9
f.poly([project(o), project(a), project(a + b), project(b)], .7, 0, "g", True); f.arrow(*project(o), *project(a), 1.3); f.arrow(*project(o), *project(b), 1.3); f.arrow(*project(o), *project(c * .72), 1.7)
f.text(project((a + b) / 2)[0] + 2, project((a + b) / 2)[1] + 3, "area = |*a* × *b*|", 7.5); name(f, project(a)[0] - 6, project(a)[1] + 2, "a"); name(f, project(b)[0] + 7, project(b)[1] + 3, "b"); name(f, 48, 16, "a × b", "s"); f.text(88, 25, "at right angles\nto both", 7.5, "s", ital=True)
project = ortho(178, 71, 26); a, b, c = np.array([1, .25, 0]), np.array([0, 1.9, 0]), np.array([.1, .55, 1.6])
for p, q in ((a, a + b), (b, a + b), (c, c + a), (c, c + b), (c + a, c + a + b), (c + b, c + a + b), (a, a + c), (b, b + c), (a + b, a + b + c)):
    f.line(*project(p), *project(q), .7, 1 if np.allclose(p, (0, 0, 0)) else 0)
for v, l, dx, dy in ((a, "b", -6, 4), (b, "c", 7, 3), (c, "a", -12, 5)):
    f.arrow(*project(o), *project(v), 1.3); name(f, project(v)[0] + dx, project(v)[1] + dy, l)
f.text(204, 14, "volume = |*a* · (*b* × *c*)|", 7.5); f.save("07A-04")

f = Fig()
for k, (ox, tl) in enumerate(((44, "one vector: a line"), (131, "two: the whole plane"), (218, "third one: nothing new"))):
    box = (ox - 38, 8, ox + 38, 74); map_point = frame(ox - 12, 50, 17); v1, v2 = (1.7, .5), (-.35, 1.15)
    if k:
        f.rect(box[0], box[1], 76, 66, None, .4)
        for j in range(-6, 7):
            for d, e in ((v1, v2), (v2, v1)):
                seg = clip(map_point(j * e[0], j * e[1]), (d[0], -d[1]), box)
                if seg:
                    gray(f, *seg[0], *seg[1], .7)
    else:
        seg = clip(map_point(0, 0), (v1[0], -v1[1]), box)
        assert seg is not None
        f.line(*seg[0], *seg[1], .9, 1)
    vec(f, map_point, (0, 0), v1, 1.6); name(f, map_point(*v1)[0] + 1, map_point(*v1)[1] + 11, "v_1")
    if k:
        vec(f, map_point, (0, 0), v2, 1.6); name(f, map_point(*v2)[0] - 8, map_point(*v2)[1] + 4, "v_2")
    if k == 2:
        w = (v1[0] + v2[0], v1[1] + v2[1]); vec(f, map_point, (0, 0), w, 1.6); name(f, map_point(*w)[0] + 7, map_point(*w)[1] - 1, "v_3")
    f.text(ox, 87, tl, 7.5)
f.save("07A-05")

f = Fig()
b1, b2 = np.array([2., 1]), np.array([-1., 1]); v = np.array([3., 3]); new = np.linalg.solve(np.column_stack([b1, b2]), v); assert np.allclose(new, (2, 1))
for ox, x0, basis, tl in ((38, 10, (np.array([1., 0]), np.array([0, 1.])), "old: *v* = 3*e*_1 + 3*e*_2"), (176, 146, (b1, b2), "new: *v* = 2*b*_1 + 1*b*_2")):
    map_point = frame(ox, 74, 20); box = (x0, 6, x0 + 106, 80)
    for j in range(-8, 9):
        for d, e in (basis, basis[::-1]):
            seg = clip(map_point(*(j * e)), (d[0], -d[1]), box)
            if seg:
                gray(f, *seg[0], *seg[1], .7)
    vec(f, map_point, (0, 0), v, 1.8, s=6); vec(f, map_point, (0, 0), basis[0], 1.1); vec(f, map_point, (0, 0), basis[1], 1.1); name(f, map_point(*v)[0] + 7, map_point(*v)[1] + 3, "v")
    l = ("e_1", "e_2") if ox == 38 else ("b_1", "b_2")
    f.text(map_point(*basis[0])[0] + 7, map_point(*basis[0])[1] + (3 if ox == 38 else 5), l[0], 8, bold=True, ital=True); f.text(map_point(*basis[1])[0] - (8 if ox == 38 else 4), map_point(*basis[1])[1] + (2 if ox == 38 else -4), l[1], 8, bold=True, ital=True); f.text(x0 + 53, 91, tl, 7.5)
f.save("07A-06")

f = Fig()
map_point = frame(56, 45, 30)
f.line(12, 45, 100, 45, .5); f.line(56, 5, 56, 85, .5); f.rect(*map_point(-1, 1), 60, 60, None, 1, 2); f.circle(56, 45, 30, None, 1.3); f.poly([map_point(1, 0), map_point(0, 1), map_point(-1, 0), map_point(0, -1)], 1, 1, None, True)
f.arrow(136, 14, 88, 17, .5, s=3.5); f.text(139, 16, "‖*u*‖_∞ = 1 (dotted)", 7.5, "s"); f.arrow(136, 28, 84, 32, .5, s=3.5); f.text(139, 30, "‖*u*‖_2 = 1 (solid)", 7.5, "s"); f.arrow(136, 42, 76, 40, .5, s=3.5); f.text(139, 44, "‖*u*‖_1 = 1 (dashed)", 7.5, "s")
f.arrow(140, 86, 204, 78, 1.2); f.arrow(204, 78, 246, 56, 1.2); f.arrow(140, 86, 246, 56, 1.8); name(f, 176, 91, "u"); name(f, 232, 75, "v"); name(f, 180, 68, "u + v"); f.save("07A-07")

f = Fig()
v1, v2 = np.array([1.5, .55]), np.array([.55, 1.75]); q1 = v1 / np.linalg.norm(v1); w2 = v2 - (q1 @ v2) * q1; q2 = w2 / np.linalg.norm(w2); assert abs(q1 @ q2) < 1e-12
for k, (ox, tl) in enumerate(((22, "1  start"), (112, "2  subtract the projection"), (204, "3  scale to length 1"))):
    map_point = frame(ox, 74, 31)
    if k == 0:
        vec(f, map_point, (0, 0), v1); vec(f, map_point, (0, 0), v2); name(f, map_point(*v1)[0] + 5, map_point(*v1)[1] + 10, "v_1"); name(f, map_point(*v2)[0] + 8, map_point(*v2)[1] + 5, "v_2")
    elif k == 1:
        pr = (q1 @ v2) * q1; vec(f, map_point, (0, 0), v1, .8); vec(f, map_point, (0, 0), v2, .8); vec(f, map_point, pr, v2, .8, 1); vec(f, map_point, (0, 0), w2, 1.9); right_angle(f, map_point, (0, 0), q1, q2, .2); right_angle(f, map_point, pr, q1, q2, .2); name(f, map_point(*w2)[0] - 9, map_point(*w2)[1] + 6, "w_2")
    else:
        f.arc(*map_point(0, 0), 31, degrees(atan2(q1[1], q1[0])) - 6, degrees(atan2(q2[1], q2[0])) + 6, .5, 1); vec(f, map_point, (0, 0), q1, 1.9); vec(f, map_point, (0, 0), q2, 1.9); right_angle(f, map_point, (0, 0), q1, q2, .2); name(f, map_point(*q1)[0] + 9, map_point(*q1)[1] + 4, "q_1"); name(f, map_point(*q2)[0] - 2, map_point(*q2)[1] - 5, "q_2")
    f.text((42, 131, 218)[k], 90, tl, 7.5)
f.save("07A-08")

# ---- 07B matrices
GLYPH = [(.2, .15), (.2, .85), (.75, .85), (.75, .68), (.4, .68), (.4, .55), (.65, .55), (.65, .4), (.4, .4), (.4, .15)]


def mapped(f: Fig, P: Callable[[float, float], Point], area: ArrayLike, square: bool =True, dy: float =8):
    area = np.array(area, float)
    def g(p: Point) -> Point:
        return P(*components(area @ np.array(p)))
    if abs(np.linalg.det(area)) > 1e-9:
        f.poly([g(p) for p in ((0, 0), (1, 0), (1, 1), (0, 1))], .8, 0, "g", True); f.poly([g(p) for p in GLYPH], 0, 0, "k", True)
    f.poly([P(0, 0), P(1, 0), P(1, 1), P(0, 1)], .5, 1, None, True)
    f.arrow(*P(0, 0), *g((1, 0)), 1.7); f.arrow(*P(0, 0), *g((0, 1)), 1.7)


f = Fig(WIDE)
R = radians(30)
maps = (("unchanged", [[1, 0], [0, 1]], (("1", "0"), ("0", "1")), "det = 1", 22),
        ("stretch", [[1.5, 0], [0, .6]], (("1.5", "0"), ("0", "0.6")), "det = 0.9", 108),
        ("rotate by 30°", [[cos(R), -sin(R)], [sin(R), cos(R)]], (("cos", "-sin"), ("sin", "cos")), "det = 1", 214),
        ("shear", [[1, .6], [0, 1]], (("1", "0.6"), ("0", "1")), "det = 1", 294),
        ("mirror", [[0, 1], [1, 0]], (("0", "1"), ("1", "0")), "det = −1", 390),
        ("flatten onto a line", [[.8, .4], [.4, .2]], (("0.8", "0.4"), ("0.4", "0.2")), "det = 0", 476))
for k, (tl, a_value, rows, d, ox) in enumerate(maps):
    map_point = frame(ox, 62, 36); c = 46 + 89.4 * k
    if tl.startswith("flat"):
        u = np.array([.8, .4]) / hypot(.8, .4); f.line(*map_point(*(-.3 * u)), *map_point(*(1.6 * u)), .5, 1)
    mapped(f, map_point, a_value); f.text(c, 8, tl, 8, bold=True); matrix(f, c - 14, 87, rows, 7.5, 10, 17 if tl.startswith("rot") else 15); f.text(c + 9 + (3 if tl.startswith("rot") else 0), 90, d, 7.5, "s")
    if k:
        f.line(c - 45, 4, c - 45, 98, .35, 2)
name(f, 66, 66, "e_1"); name(f, 15, 30, "e_2"); name(f, 169, 67, "a_1"); name(f, 100, 44, "a_2"); f.save("07B-01")

f = Fig()
def block(x: float, y: float, w: float, h: float, m: int, k: int, row: int | None =None, col: int | None =None, lab: str =""):
    f.rect(x, y, w, h, "w", .9)
    if row is not None:
        f.rect(x, y + row * h / m, w, h / m, "gg", .6)
    if col is not None:
        f.rect(x + col * w / k, y, w / k, h, "gg", .6)
    f.text(x + w / 2, y - 4, lab, 8)
block(24, 20, 60, 44, 4, 5, row=1, lab="*A*  (*m* × *n*)"); f.text(94, 46, "·", 14); block(106, 12, 34, 60, 5, 3, col=1, lab="*B*  (*n* × *p*)"); f.text(152, 46, "=", 11); f.rect(166, 20, 34, 44, "w", .9); f.rect(166 + 34 / 3, 31, 34 / 3, 11, "gg", .6); f.text(186, 16, "*AB*  (*m* × *p*)", 8)
f.text(54, 39.5, "row *i*", 7.5); f.text(123, 82, "column *j*", 7.5); f.arrow(232, 58, 192, 38, .6, s=4); f.text(234, 66, "entry (*i*, *j*)", 7.5)
f.text(54, 82, "inner sizes *n* must match", 7.5, ital=True); f.save("07B-02")

f = Fig()
for ox, a_value, tl, d in ((10, [[1, 0], [0, 1]], "det = 1", "unit square"), (62, [[2, 1], [.5, 1.5]], "det = 2.5", "area × 2.5"), (170, [[-.9, .5], [.3, 1.2]], "det = −1.23", "mirrored"), (216, [[1, .7], [1, .7]], "det = 0", "flat: no inverse")):
    a_value = np.array(a_value); map_point = frame(ox, 60, 23); mapped_unit_square = [map_point(*(a_value @ np.array(p))) for p in ((0, 0), (1, 0), (1, 1), (0, 1))]; assert abs(np.linalg.det(a_value) - float(tl.split("= ")[1].replace("−", "-"))) < 1e-9
    if d.startswith("flat"):
        f.line(*map_point(-.1, -.1), *map_point(1.95, 1.95), .5, 1)
    else:
        f.poly(mapped_unit_square, .8, 0, "g", True)
    f.arrow(*mapped_unit_square[0], *mapped_unit_square[1], 1.5); f.arrow(*mapped_unit_square[0], *mapped_unit_square[3], 1.5); c = {10: 24, 62: 98, 170: 168, 216: 230}[ox]; f.text(c, 76, tl, 7.5, bold=True); f.text(c, 87, d, 7.5)
f.save("07B-03")

f = Fig()
a_value = np.array([[1., 2], [2, 4]]); assert np.linalg.matrix_rank(a_value) == 1
map_point = frame(58, 48, 17); f.line(10, 48, 106, 48, .4); f.line(58, 8, 58, 84, .4)
box = (10, 8, 106, 84)
for c, w, d in ((0, 1.6, 0), (1.5, .8, 1), (3, .8, 1), (-1.5, .8, 1)):
    seg = clip(map_point(c, 0), (2, 1), box)
    assert seg is not None
    f.line(*seg[0], *seg[1], w, d)
f.text(64, 16, "null space", 7.5, "s"); f.arrow(63, 14, 27, 31, .5, s=3.5); f.text(112, 38, "all solutions\nof *Ax* = *b*", 7.5, "s"); f.arrow(110, 44, 96, 53, .5, s=3.5); f.text(58, 93, "input *x*", 7.5)
f.arrow(118, 66, 158, 66, 1.4); f.text(138, 61, "*A*", 9)
map_point = frame(210, 48, 17); f.line(166, 48, 256, 48, .4); f.line(210, 8, 210, 84, .4); f.line(*map_point(-1.05, -2.1), *map_point(1.15, 2.3), 1.6); f.dot(*map_point(.75, 1.5), 2.6); f.text(map_point(.75, 1.5)[0] + 6, map_point(.75, 1.5)[1] + 4, "*b*: solvable", 7.5, "s"); f.circle(*map_point(-1.5, 1), 2.4, "w"); f.text(168, 20, "no solution", 7.5, "s"); f.text(214, 75, "column space", 7.5, "s"); f.arrow(212, 73, 200, 73, .5, s=3.5); f.text(210, 93, "output *Ax*", 7.5); f.save("07B-04")

f = Fig()
a_value = np.array([[1.5, .5], [.5, 1.5]]); assert np.allclose(np.linalg.eigvalsh(a_value), (1, 2))
for ox, m_value, tl in ((58, np.eye(2), "before: unit vectors *v*"), (186, a_value, "after: *A v*")):
    map_point = frame(ox, 42, 19); f.poly([map_point(*(m_value @ (cos(t), sin(t)))) for t in span(0, 2 * pi, 90)], .5, 2)
    for t in (-45, 0, 45, 90, 135, 180, 225, 270):
        e = m_value @ (cos(radians(t)), sin(radians(t))); own = t % 90 == 45; vec(f, map_point, (0, 0), e, 1.8 if own else .7, 0 if own else 1, 5 if own else 4)
    for sgn in (1, -1):
        f.line(*map_point(1.65 * -1, 1.65 * sgn * -1), *map_point(1.65, 1.65 * sgn), .35, 3)
    f.text(ox, 91, tl, 7.5)
f.text(226, 14, "λ_1 = 2", 7.5, "s"); f.text(228, 72, "λ_2 = 1", 7.5, "s"); f.arrow(227, 69, 203, 58, .5, s=3.5); f.arrow(100, 42, 130, 42, 1.2); f.text(115, 37, "*A*", 9); f.save("07B-05")

f = Fig()
Rm = np.array([[cos(.5), -sin(.5)], [sin(.5), cos(.5)]])
for ox, lam, tl, sub in ((44, (.45, 1.6), "all λ > 0: bowl", "one minimum"), (131, (.7, -.7), "mixed signs: saddle", "no minimum"), (218, (1.3, 0), "one λ = 0: valley", "many minima")):
    map_point = frame(ox, 38, 16); box = (ox - 38, 4, ox + 38, 72)
    def inside(p: Point, *, box: tuple[float, float, float, float] = box):
        return box[0] <= p[0] <= box[2] and box[1] <= p[1] <= box[3]
    f.rect(box[0], box[1], 76, 68, None, .4)

    def draw(pts: Iterable[Point], w: float, d: int =0, *, map_point: Callable[[float, float], Point] = map_point):
        run: list[Point] = []
        for p in pts:
            q = map_point(*(Rm @ p))
            if inside(q):
                run.append(q)
            else:
                if len(run) > 1:
                    f.poly(run, w, d)
                run = []
        if len(run) > 1:
            f.poly(run, w, d)
    for c in (.4, 1.3, 2.8, 5):
        if lam[1] > 0:
            draw([(sqrt(c / lam[0]) * cos(t), sqrt(c / lam[1]) * sin(t)) for t in span(0, 2 * pi, 240)], .8)
        elif lam[1] < 0:
            for sg in (1, -1):
                draw([(sg * sqrt(c / .7) * np.cosh(t), sqrt(c / .7) * np.sinh(t)) for t in span(-2.6, 2.6, 240)], .8); draw([(sqrt(c / .7) * np.sinh(t), sg * sqrt(c / .7) * np.cosh(t)) for t in span(-2.6, 2.6, 240)], .8, 1)
        else:
            for sg in (1, -1):
                draw([(sg * sqrt(c / lam[0]), t) for t in span(-4, 4, 200)], .8)
    vec(f, map_point, (0, 0), tuple(Rm @ (1.35, 0)), 1.6); vec(f, map_point, (0, 0), tuple(Rm @ (0, 1.35)), 1.6); f.text(ox, 82, tl, 7.5, bold=True); f.text(ox, 91, sub, 7)
f.text(71, 27, "q_1", 8, bold=True, ital=True, bg=True); f.text(28, 16, "q_2", 8, bold=True, ital=True, bg=True); f.save("07B-06")

f = Fig()
S = 21
def sq(x: float, y: float, kind: str, w: float = S, h: float = S):
    f.rect(x, y, w, h, "w", .9)
    if kind == "L":
        f.poly([(x, y), (x, y + h), (x + w, y + h)], .7, 0, "gg", True)
    elif kind == "U":
        f.poly([(x, y), (x + w, y), (x + w, y + h)], .7, 0, "gg", True)
    elif kind == "A":
        f.rect(x, y, w, h, "g", .9)
    elif kind == "Q":
        for j in range(1, 4):
            f.line(x + j * w / 4, y, x + j * w / 4, y + h, .6)
for x, left, a, b, y, l1, l2 in ((4, "*PA*", "L", "U", 26, "*L*", "*U*"), (183, "*A*", "L", "U", 26, "*L*", "*L*^T")):
    sq(x, y, "A"); f.text(x + S / 2, y - 4, left, 8); f.text(x + S + 5, y + 14, "=", 8); sq(x + S + 10, y, a); f.text(x + 1.5 * S + 10, y - 4, l1, 8); sq(x + 2 * S + 13, y, b); f.text(x + 2.5 * S + 13, y - 4, l2, 8)
sq(93, 18, "A", S, 40); f.text(103.5, 14, "*A*", 8); f.text(119, 40, "=", 8); sq(124, 18, "Q", S, 40); f.text(134.5, 14, "*Q*", 8); sq(148, 18, "U"); f.text(158.5, 14, "*R*", 8)
for x, t1, t2, t3 in ((42, "LU", "any square system", "2*n*^3/3 operations"), (131, "QR", "least squares", "2*mn*^2 − 2*n*^3/3"), (221, "Cholesky", "symmetric, all λ > 0", "*n*^3/3 operations")):
    f.text(x, 70, t1, 8, bold=True); f.text(x, 80, t2, 7.2); f.text(x, 90, t3, 7.2)
f.save("07B-07")

# ---- 07C decompositions and tensors
f = Fig()
def rot(d: float):
    return np.array([[cos(radians(d)), -sin(radians(d))], [sin(radians(d)), cos(radians(d))]])
U, Sg, V = rot(35), np.diag([1.6, .6]), rot(25); a_value = U @ Sg @ V.T; assert np.allclose(np.linalg.svd(a_value)[1], (1.6, .6))
for ox, m_value, tl in ((28, np.eye(2), "unit circle"), (92, V.T, "after *V*^T"), (161, Sg @ V.T, "after Σ"), (230, a_value, "after *U*")):
    map_point = frame(ox, 44, 18); f.poly([map_point(*(m_value @ (cos(t), sin(t)))) for t in span(0, 2 * pi, 100)], .9, 0, "l", True); f.line(*map_point(-1.7, 0), *map_point(1.7, 0), .3); f.line(*map_point(0, -1.7), *map_point(0, 1.7), .3)
    vec(f, map_point, (0, 0), tuple(m_value @ V[:, 0]), 1.7); vec(f, map_point, (0, 0), tuple(m_value @ V[:, 1]), 1.1); f.text(ox, 88, tl, 7.5)
for x, s in ((60, "turn"), (124, "stretch"), (195, "turn")):
    f.arrow(x - 7, 13, x + 7, 13, .9, s=4); f.text(x, 8, s, 7.5)
name(f, 50, 36, "v_1", size=8); f.text(177, 40, "σ_1", 8); f.text(153, 30, "σ_2", 8); f.save("07C-01")

f = Fig()
X = np.array([1, 2, 3, 4, 5, 6.]); Y = np.array([1.6, 1.5, 3.4, 2.7, 4.6, 4.2]); g_value = np.column_stack([np.ones(6), X]); co = np.linalg.solve(g_value.T @ g_value, g_value.T @ Y); assert np.allclose(g_value.T @ (Y - g_value @ co), 0)
a = f.axes(20, 8, 92, 66, (0, 7), (0, 6), "", "", (), (), False); a.curve(lambda x: co[0] + co[1] * x, .3, 6.8)
for x, y in zip(X, Y):
    f.line(a.X(x), a.Y(y), a.X(x), a.Y(co[0] + co[1] * x), .8, 2)
a.dots(list(zip(X, Y)), 2); f.text(66, 88, "line fit: dotted residuals", 7.5)
project = ortho(150, 58, 24); f.poly([project(p) for p in ((-.5, -.2, 0), (1.5, -.2, 0), (1.5, 3.7, 0), (-.5, 3.7, 0))], .7, 0, "l", True); o, p, b = (0, .3, 0), (.6, 2.5, 0), (.6, 2.5, 1.6)
f.arrow(*project(o), *project(p), 1.4); f.arrow(*project(o), *project(b), 1.4); f.arrow(*project(p), *project(b), .9, 1); name(f, project(b)[0] + 6, project(b)[1] + 4, "b"); f.text(project((.55, 1.5, 0))[0] - 1, project((.55, 1.5, 0))[1] + 9, "*Ax̂*", 8); f.text(project(b)[0] + 5, 48, "*b* − *Ax̂*", 7.5, "s")
q = project(p); f.poly([(q[0] - 5, q[1] - .8), (q[0] - 5, q[1] - 5.8), (q[0], q[1] - 5)], .6); f.text(194, 88, "plane: column space of *A*", 7.5); f.save("07C-02")

f = Fig()
for ox, ang, tl in ((66, 90, "κ = 1: small error"), (196, 14, "κ ≈ 8: large error")):
    for s in (-1, 1):
        d = radians(45 + s * ang / 2 if ang == 90 else 20 + s * ang / 2); u = (cos(d), -sin(d)); nn = (sin(d), cos(d)); l_value = 60 if ang != 90 else 40; w = 3.4
        f.poly([(ox - l_value * u[0] + w * nn[0], 42 - l_value * u[1] + w * nn[1]), (ox + l_value * u[0] + w * nn[0], 42 + l_value * u[1] + w * nn[1]), (ox + l_value * u[0] - w * nn[0], 42 + l_value * u[1] - w * nn[1]), (ox - l_value * u[0] - w * nn[0], 42 - l_value * u[1] - w * nn[1])], 0, 0, "#e2e2e2", True);
    q = list[NDArray[np.float64]]()
    for s1 in (-1, 1):
        for s2 in (-1, 1):
            d1, d2 = (radians(45 + ang / 2), radians(45 - ang / 2)) if ang == 90 else (radians(20 + ang / 2), radians(20 - ang / 2)); m_value = np.array([[sin(d1), cos(d1)], [sin(d2), cos(d2)]]); q.append(np.linalg.solve(m_value, np.array((3.4 * s1, 3.4 * s2))))
    q = [q[0], q[1], q[3], q[2]]; f.poly([(ox + x, 42 + y) for x, y in q], .9, 0, "gg", True)
    for s in (-1, 1):
        d = radians(45 + s * ang / 2 if ang == 90 else 20 + s * ang / 2); l_value = 60 if ang != 90 else 40; f.line(ox - l_value * cos(d), 42 + l_value * sin(d), ox + l_value * cos(d), 42 - l_value * sin(d), 1)
    f.dot(ox, 42, 2); f.text(ox, 90, tl, 7.5)
sv = np.linalg.svd(np.array([[sin(radians(27)), cos(radians(27))], [sin(radians(13)), cos(radians(13))]]))[1]; print("07C-03 kappa", sv[0] / sv[1]); assert abs(sv[0] / sv[1] - 8.14) < .02
f.save("07C-03")

f = Fig()
a_value = np.array([[1., 2]]); xp = np.linalg.pinv(a_value) @ [2.]; assert np.allclose(xp, (.4, .8))
map_point = frame(26, 74, 27); f.arrow(12, 74, 116, 74, .6); f.arrow(26, 88, 26, 8, .6); f.line(*map_point(-.4, 1.2), *map_point(3, -.5), 1.4); vec(f, map_point, (0, 0), tuple(xp), 1.8); right_angle(f, map_point, xp, (2 / sqrt(5), -1 / sqrt(5)), (-1 / sqrt(5), -2 / sqrt(5)), .2)
f.text(46, 44, "*x*^+ = *A*^+*b*", 7.5, "s"); f.text(58, 29, "line: all *x* with *Ax* = *b*", 7.5, "s"); f.arrow(57, 31, 34, 48, .5, s=3.5)
f.text(116, 70, "*x*_1", 7.5); f.text(33, 13, "*x*_2", 7.5, "s")
sv = (10, 4, 1.2, 1e-3, 2e-4)
a = f.axes(176, 9, 76, 52, (.4, 5.6), (1e-5, 100), "number *j* of σ_j", "σ_j", (1, 2, 3, 4, 5), ((1e-4, "10^{−4}"), (1e-2, "10^{−2}"), (1, "1")), logy=True)
f.rect(a.X(.4), a.Y(1e-2), a.w, a.y + a.h - a.Y(1e-2), "h1", 0); a.hline(1e-2, 1); a.dots(list(enumerate(sv, 1)), 2.2); f.text(214, 91, "hatched: treat as zero", 7.5); f.save("07C-04")

f = Fig()
def cells(x: float, y: float, m: int, k: int, fill: Fill ="g"):
    for i in range(m):
        for j in range(k):
            f.rect(x + 9 * j, y + 9 * i, 9, 9, fill, .7)
cells(8, 24, 1, 3); cells(38, 15, 3, 1); f.text(53, 32, "=", 9); cells(60, 24, 1, 1, "gg"); f.text(40, 58, "*a*_i*b*_i: a number", 7.5)
cells(96, 15, 3, 1); cells(108, 15, 1, 3); f.text(141, 32, "=", 9); cells(148, 15, 3, 3, "gg"); f.text(133, 58, "*a*_i*b*_j: a matrix", 7.5)
f.text(86, 78, "same index twice: sum over it", 7.5, ital=True); f.text(86, 89, "different indices: keep both", 7.5, ital=True)
cx, cy, r = 222, 36, 18; pos = [(cx + r * cos(radians(d)), cy - r * sin(radians(d))) for d in (90, -30, 210)]
for k in range(3):
    f.arc(cx, cy, r, 90 - 120 * k - 24, 90 - 120 * (k + 1) + 24, 1.1, arrow=True)
for (x, y), s in zip(pos, "123"):
    f.node(x, y, 6.5, s, "w", 8)
f.text(cx, 73, "with the arrows: ε = +1", 7.5); f.text(cx, 83, "against them: ε = −1", 7.5); f.save("07C-05")


def element(f: Fig, cx: float, cy: float, h: float, T: Sequence[Sequence[float]] | NDArray[np.float64], rotd: float = 0, k: float = 8.0, names: bool = True, skip: float = 1e-9):
    """Square element with normal and shear arrows proportional to the components of T (tension outward)."""
    c, s = cos(radians(rotd)), sin(radians(rotd))
    def m_07c_06(x: float, y: float):
        return (cx + c * x - s * y, cy - (s * x + c * y))
    M = m_07c_06
    f.poly([M(-h, -h), M(h, -h), M(h, h), M(-h, h)], 1, 0, "g", True)
    for nx, ny, nn, tt in ((1, 0, T[0][0], T[1][0]), (-1, 0, T[0][0], T[1][0]), (0, 1, T[1][1], T[0][1]), (0, -1, T[1][1], T[0][1])):
        if abs(nn) > skip:
            p, q = (nx * (h + 2), ny * (h + 2)), (nx * (h + 2 + k * abs(nn)), ny * (h + 2 + k * abs(nn)))
            f.arrow(*M(*(p if nn > 0 else q)), *M(*(q if nn > 0 else p)), 1.3, s=4.5)
        if abs(tt) > skip:
            tx, ty = abs(ny), abs(nx); sg = (nx + ny) * (1 if tt > 0 else -1); L = h * .8; g = h + 2.2
            f.arrow(*M(nx * g - sg * L * tx, ny * g - sg * L * ty), *M(nx * g + sg * L * tx, ny * g + sg * L * ty), 1, s=4)


f = Fig()
T = np.array([[3., 1], [1, 1]]); q = 22.5; Q_ = rot(q).T; Tn = Q_ @ T @ Q_.T; assert np.allclose(Tn, np.diag([2 + sqrt(2), 2 - sqrt(2)])) and np.isclose(np.trace(Tn), 4) and np.isclose(np.linalg.det(Tn), 2)
element(f, 62, 40, 13, T, 0, 8); element(f, 190, 40, 13, Tn, q, 8)
f.arrow(112, 40, 136, 40, 1.2); f.text(124, 35, "22.5°", 7.5); f.line(172, 40, 240, 40, .4, 3); f.arc(190, 40, 34, 2, 20, .6)
matrix(f, 50, 83, (("3", "1"), ("1", "1")), 7.5, 9); f.text(27, 86, "*T* =", 8, "e"); matrix(f, 192, 83, (("3.41", "0"), ("0", "0.59")), 7.5, 9, 20); f.text(168, 86, "*T′* =", 8, "e"); f.text(114, 81, "same trace 4,", 7.2); f.text(114, 90, "determinant 2", 7.2); f.save("07C-06")

f = Fig()
g_value = np.array([[0, .6], [0, 0]]); S_, W_ = (g_value + g_value.T) / 2, (g_value - g_value.T) / 2; assert np.allclose(S_ + W_, g_value)
for ox, m_value, tl, rows, lab in ((20, g_value, "shear", (("0", "0.6"), ("0", "0")), "*A* ="), (112, S_, "pure strain", (("0", "0.3"), ("0.3", "0")), "*S* ="), (206, W_, "small turn", (("0", "0.3"), ("-0.3", "0")), "*W* =")):
    map_point = frame(ox, 50, 34)
    def g(p: Point, *, transform: NDArray[np.float64] = m_value, project_point: Callable[[float, float], Point] = map_point) -> Point:
        return project_point(*components(np.array(p) + transform @ np.array(p)))
    f.poly([map_point(0, 0), map_point(1, 0), map_point(1, 1), map_point(0, 1)], .5, 1, None, True); f.poly([g(p) for p in ((0, 0), (1, 0), (1, 1), (0, 1))], 1.1, 0, "g", True)
    f.line(*g((0, 0)), *g((1, 1)), .6, 2); f.text(ox + 24, 68 if ox != 206 else 71, tl, 7.5, bold=True); matrix(f, ox + 32, 82, rows, 7, 8.5, 16); f.text(ox + 11, 85, lab, 7.5, "e")
f.text(93, 36, "=", 11); f.text(187, 36, "+", 11); f.save("07C-07")

f = Fig()
s3 = np.array([90., 30, 0]); m = s3.mean(); dv = s3 - m; assert m == 40 and dv.sum() == 0
I1, I2, I3 = s3.sum(), (s3.sum() ** 2 - (s3 ** 2).sum()) / 2, s3.prod(); assert (I1, I2, I3) == (120, 2700, 0)
for cx, v, tl, sub in ((44, s3, "stress *σ*", "90, 30, 0 MPa"), (134, np.full(3, m), "mean part", "40, 40, 40: volume"), (222, dv, "deviator *s*", "50, −10, −40: shape")):
    element(f, cx, 38, 11, [[v[0], 0], [0, v[1]]], 0, .21); f.text(cx, 81, tl, 7.5, bold=True); f.text(cx, 91, sub, 7.5)
f.text(88, 41, "=", 11); f.text(175, 41, "+", 11); f.save("07C-08")
