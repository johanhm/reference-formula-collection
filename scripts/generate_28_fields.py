"""Draw the electrostatic and magnetic field figures (28A, 28B); field lines are integrated from the field equations."""

from __future__ import annotations

from collections.abc import Callable, Iterable, Sequence
from math import atan, cos, degrees, exp, hypot, pi, radians, sin, sqrt, tan, tanh

from figkit import WIDE, Fig, Point, span
from generate_29_circuits import Ckt

EPS0, MU0, C0 = 8.8541878128e-12, 4e-7 * pi, 299792458


def follow(field: Callable[[float, float], Point], x: float, y: float, box: tuple[float, float, float, float], step: float =1.0, turn: float =0, stop: Iterable[tuple[float, float, float]] =(), n: int =900, sign: float =1):
    """Trace a field line (turn=0) or its normal (turn=1) from (x, y) until it leaves the box, closes or meets a stop circle."""
    pts, x0, y0 = [(x, y)], x, y

    def unit(p: float, q: float):
        a, b = field(p, q)
        L = hypot(a, b) or 1
        return (sign * a / L, sign * b / L) if not turn else (-sign * b / L, sign * a / L)
    for k in range(n):
        a, b = unit(x, y)
        a, b = unit(x + step / 2 * a, y + step / 2 * b)
        x, y = x + step * a, y + step * b
        if not (box[0] <= x <= box[2] and box[1] <= y <= box[3]):
            break
        pts.append((x, y))
        if any(hypot(x - p, y - q) < r for p, q, r in stop):
            break
        if k > 8 and hypot(x - x0, y - y0) < step:
            pts.append((x0, y0)); break
    return pts


def mid(f: Fig, pts: Sequence[Point], t: float =.5, s: float =5):
    """Arrowhead on a traced line at the given fraction of its length."""
    k = max(1, min(len(pts) - 2, int(t * len(pts))))
    return f.head(*pts[k - 1], *pts[k + 1], s)


# ---- 28A Electrostatics
f = Fig()
f.arrow(46, 40, 12, 40, 1.3); f.arrow(120, 40, 154, 40, 1.3); f.node(46, 40, 8, "+", "g", 10); f.node(120, 40, 8, "+", "g", 10)
f.text(46, 26, "*q*_1", 8); f.text(120, 26, "*q*_2", 8); f.text(18, 34, "**F**_{21}".replace("**", "*"), 8); f.text(146, 34, "*F*_{12}", 8)
f.arrow(56, 40, 78, 40); f.text(68, 35.5, "*r̂*", 8)
f.line(46, 50, 46, 66, .5); f.line(120, 50, 120, 66, .5); f.arrow(46, 62, 120, 62, .7, both=True); f.text(83, 58.5, "*r*", 8)
f.text(83, 82, "equal and opposite forces", 7, ital=True)
def force(r: float):
    return 1e-12 / (4 * pi * EPS0 * r * r)
assert abs(force(1) - 8.99e-3) < 1e-5
a = f.axes(188, 14, 66, 54, (0, .5), (0, 4), "*r* [m]", "*F* [N]", [0, .25, .5], [0, 2, 4]); a.curve(force, .04743, .5); a.text(.17, 2.6, "∝ 1/*r*^2", size=7.5)
f.save("28A-01")

f = Fig()
for cx, q2 in ((66, -1), (196, 1)):
    A, B, box = (cx - 24, 45), (cx + 24, 45), (cx - 62, 3, cx + 62, 87)

    def E(x: float, y: float, A: Point =A, B: Point =B, q2: float =q2):
        r1, r2 = hypot(x - A[0], y - A[1]) ** 3 or 1, hypot(x - B[0], y - B[1]) ** 3 or 1
        return (x - A[0]) / r1 + q2 * (x - B[0]) / r2, (y - A[1]) / r1 + q2 * (y - B[1]) / r2
    for k in range(12):
        t = radians(30 * k + 15)
        for map_point in ((A, B) if q2 > 0 else (A,)):
            p = follow(E, map_point[0] + 6 * cos(t), map_point[1] + 6 * sin(t), box, stop=[(*B, 6)] if q2 < 0 else [])
            f.poly(p, .8); mid(f, p, .5 if len(p) < 90 else .3, 4.2)
        if q2 < 0:                    # lines that arrive from outside
            p = follow(E, B[0] + 6 * cos(t), B[1] + 6 * sin(t), box, sign=-1, stop=[(*A, 6)])
            if hypot(p[-1][0] - A[0], p[-1][1] - A[1]) > 7:
                f.poly(p, .8); mid(f, p[::-1], .7, 4.2)
    for d in (10, 16):
        for map_point in (A, B):
            p = follow(E, map_point[0] + (d if map_point is A else -d), map_point[1], box, step=.5, turn=1, n=2000); f.poly(p, .8, 1)
    if q2 < 0:
        f.line(cx, 3, cx, 87, .8, 1)
    f.node(*A, 6, "+", "g", 9); f.node(*B, 6, "−" if q2 < 0 else "+", "g", 9)
f.save("28A-02")

f = Fig()
cx, cy = 62, 45
for k in range(12):
    t = radians(30 * k + 15)
    f.arrow(cx + 6 * cos(t), cy + 6 * sin(t), cx + 41 * cos(t), cy + 41 * sin(t), .8, s=4.5)
f.node(cx, cy, 6, "+", "g", 9); f.circle(cx, cy, 25, None, 1.2, 1); f.text(cx - 38, 11, "*S*_1", 8, bg=True)
f.ellipse(130, 45, 17, 24, None, 1.2, 1)
for y in (36, 45, 54):
    f.arrow(107, 45 + (y - 45) * .66, 154, 45 + (y - 45) * 1.45, .8, s=4.5)
f.text(146, 20, "*S*_2", 8); f.text(62, 90.5, "charge inside: flux *Q*", 7, ital=True); f.text(140, 81, "no charge inside:\nin = out", 7, ital=True)
f.line(182, 45, 256, 45, 2.2); f.ellipse(196, 45, 6, 20, None, .9, 1); f.ellipse(242, 45, 6, 20, None, .9); f.line(196, 25, 242, 25, .9); f.line(196, 65, 242, 65, .9)
for x in (206, 219, 232):
    f.arrow(x, 43, x, 13, .8, s=4.5); f.arrow(x, 47, x, 77, .8, s=4.5)
f.text(250, 17, "*E*(*r*)", 7.5); f.text(253, 56, "*λ*", 8); f.text(219, 88, "wire: cylinder as surface", 7, ital=True)
f.save("28A-03")

f = Fig()
a = f.graph((0, 5), (0, 1.15), "distance from the center *r*/*R*", "relative value", yt=[0, .5, 1])
f.rect(a.X(0), a.y, a.X(1) - a.X(0), a.h, "l", 0)
a.vline(1); a.data([(0, 1), (1, 1)] + [(r, 1 / r) for r in span(1, 5, 80)]); a.data([(0, 0), (1, 0), (1, 1)] + [(r, 1 / r ** 2) for r in span(1, 5, 80)], dash=1)
a.text(2.15, .84, "solid: potential *V* ∝ 1/*r*", size=7.5); a.text(2.15, .66, "dashed: field *E* ∝ 1/*r*^2", size=7.5); a.text(.5, .5, "metal\nsphere", "m", size=7.5)
f.save("28A-04")

f = Ckt()
for y, s in ((22, "+"), (58, "−")):
    f.poly([(40, y + 9), (62, y - 4), (150, y - 4), (128, y + 9)], .9, 0, "g", True)
    for x in range(62, 134, 14):
        f.text(x, y + 4.8, s, 8)
for x in range(55, 128, 14):
    f.arrow(x, 32, x, 53.5, .8, s=4.5)
f.wire(95, 14, 95, 18); f.wire(95, 14, 95, 8, 18, 8, 18, 30); f.two("V", 18, 28, 18, 62, "*V*", -1, off=10); f.wire(18, 60, 18, 86, 95, 86, 95, 67.5)
f.arrow(160, 24, 160, 60, .7, both=True); f.text(164, 45, "*d*", 8, "s"); f.text(156, 20, "area *A*", 7.5, "s"); f.text(104, 46, "*E*", 8)
a = f.axes(206, 20, 46, 46, (0, 1), (0, 1), "", "", [], [], grid=False); f.text(229, 76, "voltage *V*", 7.5); a.fill([(0, 0), (.8, .8)]); a.curve(lambda v: v, 0, 1); a.vline(.8, y1=.8); a.text(.12, .9, "*Q* = *CV*", size=7.5); a.text(.55, .17, "½ *QV*", "m", 7.5)
f.save("28A-05")
assert abs(EPS0 * 4.3 * 1e-4 / .2e-3 * 1e12 - 19) < .1

f = Fig()
t1 = radians(30); t2 = atan(3 * tan(t1)); assert abs(degrees(t2) - 60) < 1e-9
f.rect(14, 45, 128, 40, "l", 0); f.line(14, 45, 142, 45, 1.2); f.line(78, 6, 78, 85, .6, 1)
L1 = 46; ex, ey = L1 * sin(t1), L1 * cos(t1)
f.arrow(78 - ex, 45 - ey, 78, 45, 1.3); f.arrow(78, 45, 78 + ex, 45 + ey / 3, 1.3)
f.arc(78, 45, 22, 90, 90 + 30, .7); f.text(70.5, 19, "*θ*_1", 7.5); f.arc(78, 45, 14, 270, 330, .7); f.text(88, 67, "*θ*_2", 7.5)
f.text(50, 26, "*E*_1", 8); f.text(110, 60, "*E*_2", 8); f.text(16, 17, "*ε*_{r1} = 1", 7.5, "s"); f.text(16, 78, "*ε*_{r2} = 3", 7.5, "s"); f.text(140, 40, "normal ↑", 7, "e")
f.rect(170, 18, 84, 4, "k", 0); f.rect(170, 70, 84, 4, "k", 0); f.rect(170, 34, 84, 36, "g", .9)
for x in span(180, 244, 8):
    f.arrow(x, 23, x, 33.5, .8, s=4)
for x in (188, 236):
    f.arrow(x, 36, x, 69, .8, s=4)
f.text(212, 13, "voltage across two layers", 7, ital=True); f.text(212, 51, "solid: *E*", 7.5, bg=False); f.text(212, 61, "(low)", 7); f.text(212, 85, "air gap: *ε*_r times the field", 7, ital=True)
f.save("28A-06")

f = Fig()
def u(E: float, er: float = 1):
    return EPS0 * er * E * E / 2
assert abs(u(3e6) - 40) < .3 and abs(1 / (2 * MU0) / u(3e6) - 1e4) < 20
a = f.graph((1e5, 1e9), (1e-2, 1e8), "field strength [V/m]", "energy [J/m³]", logx=True, logy=True, yt=[(1e-2, "10^{−2}"), (1, "1"), (1e2, "10^2"), (1e4, "10^4"), (1e6, "10^6"), (1e8, "10^8")])
a.curve(u, 1e5, 3e6); a.curve(u, 3e6, 1e9, .8, 1); a.curve(lambda E: u(E, 2.2), 1e5, 5e8, .8, 2); a.dots([(3e6, u(3e6)), (5e8, u(5e8, 2.2))])
a.hline(1 / (2 * MU0), 3); a.text(1.3e5, 9e5, "magnetic field of 1 T: 398 kJ/m³", size=7.5); a.text(4.5e6, 9, "air breaks down: 40 J/m³", size=7.5); a.text(3.6e8, 2e7, "polymer film: 2.4 MJ/m³", "e", 7.5)
f.save("28A-07")

f = Fig()
x0, y0, s = 40, 12, 72


def trough(x: float, y: float):
    """Unit square, top side at 1, other sides at 0; y measured from the bottom."""
    return sum(4 / (n * pi) * sin(n * pi * x) * (exp(n * pi * (y - 1)) - exp(-n * pi * (y + 1))) / (1 - exp(-2 * n * pi)) for n in range(1, 160, 2))


assert abs(trough(.5, .5) - .25) < 1e-6
f.rect(x0, y0, s, s, None, 1.4); f.line(x0, y0, x0 + s, y0, 3)
for lev in (.05, .1, .25, .5, .75):
    pts = list[Point]()
    for x in [.004 + .496 * (k / 40) ** 1.6 for k in range(41)]:
        if trough(x, .9999) > lev:
            lo, hi = 0, .99995
            for _ in range(30):
                m = (lo + hi) / 2
                lo, hi = (m, hi) if trough(x, m) < lev else (lo, m)
            pts.append((x, lo))
    pts = [(0, 1)] + pts
    f.poly([(x0 + s * p, y0 + s * (1 - q)) for p, q in pts] + [(x0 + s * (1 - p), y0 + s * (1 - q)) for p, q in pts[::-1]], 1.2 if lev == .25 else .8, 0 if lev == .25 else 1)
    f.text(x0 + s / 2, y0 + s * (1 - pts[-1][1]) + 2.4, f"{lev * 100:.0f}%", 6.5, bg=True)
f.text(x0 + s / 2, 8, "*V*_0", 8); f.text(x0 - 5, 50, "0", 8, "e"); f.text(x0 + s + 5, 50, "0", 8, "s"); f.text(x0 + s / 2, 91.5, "0", 8)
f.text(140, 24, "long metal channel, insulated lid at *V*_0", 7.5, "s", bold=False); f.text(140, 40, "lines of equal potential,\nno charge inside", 7.5, "s"); f.text(140, 66, "center: exactly 25% = mean\nof the four sides", 7.5, "s", bold=True)
f.save("28A-08")

# ---- 28B Magnetism and Maxwell
f = Fig(WIDE)
c, y = 66, 50                         # charge is the source of D
for k in range(12):
    t = radians(30 * k)
    f.arrow(c + 7 * cos(t), y + 7 * sin(t), c + 37 * cos(t), y + 37 * sin(t), .8, s=4.5)
f.node(c, y, 7, "+", "g", 9); f.circle(c, y, 23, None, .9, 1); f.text(c, 106, "charge is the source of *D*", 7.5, ital=True)
c = 201                               # bar magnet, closed lines
map_point, Q = (c - 24, y), (c + 24, y)


def dip(x: float, yy: float):
    r1, r2 = hypot(x - map_point[0], yy - map_point[1]) ** 3 or 1, hypot(x - Q[0], yy - Q[1]) ** 3 or 1
    return (x - Q[0]) / r2 - (x - map_point[0]) / r1, (yy - Q[1]) / r2 - (yy - map_point[1]) / r1


for t in (62, 88, 116):
    for sg in (1, -1):
        p = follow(dip, Q[0] + 7 * cos(radians(t)), y + sg * 7 * sin(radians(t)), (c - 65, 3, c + 65, 97), stop=[(*map_point, 7)]); f.poly(p, .8); mid(f, p, .5, 4.5)
for t in (0, 32, -32):
    p = follow(dip, Q[0] + 9 * cos(radians(t)), y + 9 * sin(radians(t)), (c - 65, 3, c + 65, 97), n=22); f.poly(p, .8); mid(f, p, .8, 4.5)
    f.poly([(2 * c - a, b) for a, b in p], .8); mid(f, [(2 * c - a, b) for a, b in p][::-1], .45, 4.5)
f.rect(c - 32, y - 7, 32, 14, "w"); f.rect(c, y - 7, 32, 14, "g"); f.text(c - 16, y + 3, "S", 8.5, bold=True); f.text(c + 16, y + 3, "N", 8.5, bold=True); f.text(c, 106, "*B* lines are closed: no single poles", 7.5, ital=True)
c = 337                               # changing B makes a curl of E
f.arrow(c, 90, c, 8, 3, s=9); f.text(c + 8, 14, "*B* grows", 7.5, "s")
for yy, r in ((66, 24), (48, 40), (30, 24)):
    f.ellipse(c, yy, r, r * .3, None, .9); f.head(c + r * .1 - 3, yy + r * .3, c + r * .1 - 7, yy + r * .3, 5)
    f.line(c, yy - r * .3 - 3, c, yy - r * .3 + 3, 3)
f.text(c + 44, 52, "*E*", 8, "s"); f.text(c, 106, "changing *B* makes an *E* loop", 7.5, ital=True)
c = 474                               # Ampere–Maxwell with displacement current
def loop(x: float, a: float, b: float):
    return [(x + 7 * cos(t), y + 24 * sin(t)) for t in span(a, b, 30)]
for x in (c - 36, c + 39):
    f.poly(loop(x, pi / 2, 3 * pi / 2), .9); f.raw(f'<path d="M{x - 11} {y}H{x - 3}" stroke="white" stroke-width="4"/>')
f.line(c - 58, y, c - 9, y, 1.6); f.line(c + 9, y, c + 58, y, 1.6); f.ellipse(c - 9, y, 5, 26, "g"); f.ellipse(c + 9, y, 5, 26, "g")
for yy in (-14, 0, 14):
    f.arrow(c - 4, y + yy, c + 5, y + yy, .8, s=3.6)
f.text(c, 18, "*∂D*/*∂t*", 7.5); f.head(c - 28, y, c - 20, y, 6); f.head(c + 20, y, c + 28, y, 6); f.text(c - 50, y - 5, "*J*", 8)
for x in (c - 36, c + 39):
    f.raw(f'<path d="M{x + 7} {y - 3}V{y + 3}" stroke="white" stroke-width="3.4"/>'); f.poly(loop(x, -pi / 2, pi / 2), .9); f.head(x + 6.3, y + 9, x + 5.6, y + 14, 5)
f.text(c + 52, 30, "*H*", 8); f.text(c, 106, "current or changing *D* makes an *H* loop", 7.5, ital=True)
f.save("28B-01")

f = Fig()
for x in range(14, 128, 19):
    for yy in (12, 31, 50, 69, 86):
        f.circle(x, yy, 2.6, None, .5); f.line(x - 1.8, yy - 1.8, x + 1.8, yy + 1.8, .5); f.line(x - 1.8, yy + 1.8, x + 1.8, yy - 1.8, .5)
cx, cy, r = 62, 47, 31                # orbit, counterclockwise for a positive charge and B into the page
f.circle(cx, cy, r, None, 1, 1); f.node(cx, cy + r, 5, "+", "g", 8); f.arrow(cx + 5, cy + r, cx + 40, cy + r, 1.4); f.arrow(cx, cy + r - 5, cx, cy + r - 26, 1.4)
f.text(cx + 34, cy + r - 4, "*v*", 8.5, bg=True); f.text(cx - 6, cy + r - 17, "*F*", 8.5, "e", bg=True); f.arrow(cx, cy, cx + r * cos(radians(40)), cy - r * sin(radians(40)), .7); f.text(cx + 17, cy - 5, "*r*", 8); f.text(134, 14, "*B* into\nthe page", 7, "s", ital=True)
ox, oy = 192, 62
f.arrow(ox, oy, ox + 48, oy, 1.4); f.arrow(ox, oy, ox - 24, oy + 17, 1.4); f.arrow(ox, oy, ox, oy - 46, 1.4); f.dot(ox, oy, 2)
f.poly([(ox + 9, oy), (ox + 9, oy - 9), (ox, oy - 9)], .6)
f.text(ox + 30, oy + 10, "*v* or *I* (thumb)", 7.5); f.text(ox - 27, oy + 25, "*B* (index finger)", 7.5); f.text(ox + 5, 22, "*F* (middle finger)", 7.5, "s"); f.text(ox + 34, 91, "right hand", 7, ital=True)
f.save("28B-02")
assert abs(.1 * 10 * 1 - 1) < 1e-12

f = Fig()
cx, cy = 48, 45
for r in (14, 23, 32, 41):
    f.circle(cx, cy, r, None, .8)
    for t in (45, 225):
        q = radians(t); f.head(cx + r * cos(q) + 3 * sin(q), cy - r * sin(q) + 3 * cos(q), cx + r * cos(q) - 2 * sin(q), cy - r * sin(q) - 2 * cos(q), 4.5)
f.circle(cx, cy, 5, "w", 1.2); f.dot(cx, cy, 1.8); f.text(cx + 5.5, cy - 4, "*I*", 7.5, "s"); f.text(93, 14, "*B*", 8)
N, x1, x2, h, yc = 13, 134, 222, 15, 45


def sol(x: float, y: float):
    bx = by = 0
    for k in range(N):
        xk = x1 + (x2 - x1) * k / (N - 1)
        for yk, s in ((yc - h, 1), (yc + h, -1)):
            r2 = (x - xk) ** 2 + (y - yk) ** 2 + 4
            bx += -s * (y - yk) / r2 * -1; by += s * (x - xk) / r2 * -1
    return bx, by


for d in (-8, -4, 0, 4, 8):
    a = follow(sol, 178, yc + d, (104, 4, 258, 86)); b = follow(sol, 178, yc + d, (104, 4, 258, 86), sign=-1)
    p = b[::-1] + a; f.poly(p, .8); f.head(176, yc + d, 181, yc + d, 4.5)
for k in range(N):
    x = x1 + (x2 - x1) * k / (N - 1)
    f.circle(x, yc - h, 3, "w"); f.dot(x, yc - h, 1.1); f.circle(x, yc + h, 3, "w"); f.line(x - 2, yc + h - 2, x + 2, yc + h + 2, .6); f.line(x - 2, yc + h + 2, x + 2, yc + h - 2, .6)
f.text(48, 93 - 2, "straight wire", 7, ital=True); f.text(178, 91, "solenoid: uniform inside, weak outside", 7, ital=True)
f.save("28B-03")
assert abs(MU0 * 10 / (2 * pi * .01) - 2e-4) < 1e-9

f = Ckt()
f.rect(8, 34, 25, 15, "w"); f.rect(33, 34, 25, 15, "g"); f.text(20, 45, "S", 8.5, bold=True); f.text(45, 45, "N", 8.5, bold=True); f.arrow(14, 26, 48, 26, 1.3); f.text(31, 21, "*v*", 8.5)
for d, k in ((-5, -10), (0, 0), (5, 10)):
    f.arrow(60, 41 + d, 83, 41 + k * .9, .7, 1, s=4)
for k in range(6):
    x = 88 + 6 * k
    f.poly([(x + 3 * cos(t) + 1.0 * t, 41 - 20 * sin(t)) for t in span(-pi / 2, 3 * pi / 2, 30)], 1)
f.wire(86.4, 61, 86.4, 78, 98, 78); f.wire(125, 61, 125, 78, 112, 78); f.two("VM", 96, 78, 116, 78); f.text(106, 13, "*N* turns", 7.5)
X, Y = f.trace(170, 8, 78, 32, [(t, cos(t)) for t in span(0, 4 * pi, 120)], (0, 4 * pi), (-1.1, 1.1), "*Φ*"); f.trace(170, 48, 78, 32, [(t, sin(t)) for t in span(0, 4 * pi, 120)], (0, 4 * pi), (-1.1, 1.1), "*e*")
f.line(X(pi / 2), 8, X(pi / 2), 82, .6, 2); f.line(X(pi), 8, X(pi), 82, .6, 2); f.text(209, 91, "steepest flux, largest voltage", 7, ital=True); f.text(256, 72, "*t*", 7.5)
f.save("28B-04")
assert abs(100 * 2 * pi * 50 * 1e-3 - 31.4) < .02

f = Fig()
for k in range(9):
    x = 24 + 10 * k
    f.poly([(x + 5 * cos(t) + 10 * (t + pi / 2) / (2 * pi) - 5, 42 - 19 * sin(t)) for t in span(-pi / 2, pi / 2, 14)], 1.1); f.poly([(x + 5 * cos(t) + 10 * (t + pi / 2) / (2 * pi) - 5, 42 - 19 * sin(t)) for t in span(pi / 2, 3 * pi / 2, 14)], .7, 1)
f.arrow(2, 42, 132, 42, 1.2, s=6); f.text(130, 37, "*Φ*", 8.5); f.line(19, 61, 19, 78, 1.1); f.line(109, 61, 109, 78, 1.1); f.head(19, 78, 19, 73.5, 5); f.text(11, 78, "*I*", 8)
f.arrow(19, 70, 109, 70, .7, both=True); f.text(64, 79, "length *l*, *N* turns", 7.5); f.text(64, 15, "area *A*", 7.5)
a = f.axes(178, 14, 70, 58, (0, 1), (0, 1), "current *I*", "linkage *NΦ*", [], [], grid=False); a.fill([(0, 0), (.8, .8)]); a.curve(lambda v: v); a.vline(.8, y1=.8); a.text(.52, .16, "½ *LI* ^2", "m", 7.5); a.text(.5, .64, "slope *L*", "e", 7.5)
f.text(165, 45, "", 7)
f.save("28B-05")
assert abs(MU0 * 1e4 * 1e-4 / .05 * 1e6 - 25.1) < .1

f = Fig()
f.path("M40 10H128V82H40ZM56 26V66H112V26Z", .9, 0, "g"); f.raw('<path d="M40 10H128V82H40ZM56 26V66H112V26Z" fill="#ddd" fill-rule="evenodd" stroke="black" stroke-width=".9"/>')
f.rect(110, 42, 20, 8, "w", 0); f.line(112, 42, 128, 42); f.line(112, 50, 128, 50)
f.poly([(48, 18), (120, 18), (120, 40)], .8, 1); f.poly([(120, 52), (120, 74), (48, 74), (48, 18)], .8, 1); f.head(80, 18, 87, 18, 5); f.head(87, 74, 80, 74, 5); f.text(84, 15.5, "", 7); f.text(84, 37, "*Φ*", 8.5); f.arrow(84, 32, 84, 23, .01, s=.01)
for k in range(6):
    yy = 28 + 7 * k; f.line(37, yy + 3, 59, yy - 1, 1.6)
f.line(12, 31, 37, 31, 1.1); f.line(12, 66, 37, 66, 1.1); f.arrow(14, 31, 27, 31, 1.1); f.text(20, 26, "*I*", 8); f.text(20, 51, "*N*", 8)
f.arrow(136, 33, 136, 42, .7, s=4); f.arrow(136, 59, 136, 50, .7, s=4); f.text(140, 49, "gap *g*", 7.5, "s")
gap, core = 1e-3, .1 / 2000; assert abs(core - 5e-5) < 1e-12
ox, oy, sx, sy = 212, 42, 36, 31
f.arrow(ox - 42, oy, ox + 46, oy, .6, s=4); f.arrow(ox, oy + 38, ox, oy - 38, .6, s=4); f.text(ox + 44, oy + 9, "*H*", 8); f.text(ox - 5, oy - 33, "*B*", 8, "e")
hc, k = .26, 2.6
up = [(h, tanh(k * (h - hc)) + (1 - tanh(k * (1 - hc))) * (h + 1) / 2 - (1 - tanh(k * (1 + hc))) * (1 - h) / 2) for h in span(-1, 1, 60)]
f.poly([(ox + sx * h, oy - sy * b) for h, b in up] + [(ox - sx * h, oy + sy * b) for h, b in up], 1.2, 0, "l", True)
f.line(ox - 42, oy, ox + 40, oy, .6); f.line(ox, oy + 38, ox, oy - 34, .6)
br = -min(up, key=lambda p: abs(p[0]))[1]; h0 = min(up, key=lambda p: abs(p[1]))[0]
f.dot(ox, oy - sy * br); f.dot(ox + sx * h0, oy); f.text(ox - 4, oy - sy * br - 2, "*B*_r", 7.5, "e"); f.text(ox + sx * h0 + 4, oy + 10, "*H*_c", 7.5, "s"); f.text(ox, 90, "area = loss per cycle", 7, ital=True)
f.save("28B-06")

f = Fig()
def ax(z: float, e: float = 0, h: float = 0):
    return (22 + 1.0 * z - .52 * h, 47 - e + .42 * h)
L = 88
f.arrow(*ax(-14), *ax(226), .8); f.text(250, 57, "*S*", 8.5)
field_projections: tuple[tuple[float, Callable[[float, float], Point]], ...] = (
    (34, lambda z, a: ax(z, e=a)),
    (38, lambda z, a: ax(z, h=a)),
)
for amp, fn in field_projections:
    f.poly([fn(z, amp * sin(2 * pi * z / L)) for z in span(0, 2 * L, 120)], 1.3 if amp == 34 else 1.1)
    for z in span(0, 2 * L, 32):
        q = amp * sin(2 * pi * z / L)
        if abs(q) > 6:
            f.arrow(*ax(z), *fn(z, q), .6, s=3.4)
ex, ey = ax(L * .25, e=34); f.text(ex, ey - 4, "*E*", 8.5); f.text(ax(L * .25, h=38)[0] - 7, ax(L * .25, h=38)[1] + 8, "*H*", 8.5)
f.arrow(ax(0)[0], 88, ax(L)[0], 88, .6, both=True, s=4); f.line(ax(L)[0], 50, ax(L)[0], 90, .5, 2); f.line(ax(0)[0], 50, ax(0)[0], 90, .5, 2); f.text(ax(L * .3)[0], 85, "*λ*", 8.5); f.text(212, 22, "direction = *E* × *H*", 7, ital=True)
f.save("28B-07")
assert abs(sqrt(MU0 / EPS0) - 376.73) < .01 and abs(1 / sqrt(MU0 * EPS0) - C0) < 1
