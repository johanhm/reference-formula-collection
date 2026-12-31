"""Draw the numerical-methods figures of sheets 14A and 14B by running the methods themselves."""

from __future__ import annotations

from math import cos, e, exp, log, pi, sin, sqrt

import numpy as np
from figkit import WIDE, Fig, Point, span
from numpy.typing import NDArray
from scipy.interpolate import CubicSpline, KroghInterpolator

# ---- 14A
f = Fig()
f.box(10, 8, 14, 16, "1", "gg", 7); f.box(24, 8, 62, 16, "11 bits", "g", 7.5); f.box(86, 8, 166, 16, "52 bits", "w", 7.5)
f.text(17, 34, "sign", 7.3); f.text(55, 34, "exponent (size)", 7.3); f.text(169, 34, "fraction (digits)", 7.3)
def X(v: float):
    return 14 + 29.5 * v
f.arrow(10, 66, 256, 66, .8)
for ex in (-1, 0, 1, 2):
    for m in range(4):
        v = (1 + m / 4) * 2.0 ** ex; f.line(X(v), 58 if m == 0 else 61, X(v), 66, 1.1)
for v in (0, .5, 1, 2, 4, 8):
    if v < 8: f.text(X(v), 76, f"{v:g}", 7)
f.line(X(0), 61, X(0), 69, .7); f.text(X(3), 53, "gaps double at every power of two", 7.5); f.text(131, 87, "the relative gap stays the same", 7.5, ital=True)
f.save("14A-01")

f = Fig()
for i, (s1, s2, name) in enumerate(((.9, -1.1, "well conditioned"), (.38, .22, "ill conditioned"))):
    cx, cy, w = 68 + 128 * i, 46, 5
    q = list[Point]()
    for a in (-1, 1):
        for b in (-1, 1):
            c1, c2 = a * w * sqrt(1 + s1 * s1) / 2, b * w * sqrt(1 + s2 * s2) / 2
            x = (c2 - c1) / (s1 - s2); q.append((cx + x, cy + s1 * x + c1))
    f.poly([q[0], q[1], q[3], q[2]], .9, 0, "gg", True)
    for s in (s1, s2):
        c = w * sqrt(1 + s * s) / 2; L = 27 if i == 0 else 56
        for d in (-c, c):
            f.line(cx - L, cy - s * L + d, cx + L, cy + s * L + d, .6, 1)
        f.line(cx - L, cy - s * L, cx + L, cy + s * L, 1.1)
    f.text(cx, 9, name, 7.5, bold=True); f.text(cx, 88, ("answer: small spot", "answer: long smear")[i], 7.5)
f.save("14A-02")

f = Fig()
a = f.axes(30, 5, 222, 42, (.95, 2.05), (-1.4, 2.4), "", "*f*(*x*)", (1, 1.25, 1.5, 1.75, 2), (0,), grid=False)
a.curve(lambda x: x * x - 2); a.hline(0, 0, .6); a.dots([(sqrt(2), 0)], 2.4); a.text(1.4, .5, "root 1.4142", "e", 7.5)
lo, hi = 1.0, 2.0
for k in range(5):
    y = 63 + 6 * k; f.line(a.X(lo), y, a.X(hi), y, 2.2); f.text(26, y + 2.4, str(k), 6.8, "e")
    for v in (lo, hi):
        f.line(a.X(v), y - 2.5, a.X(v), y + 2.5, 1)
    c = (lo + hi) / 2; assert abs(c - sqrt(2)) <= 1 / 2 ** (k + 1)
    lo, hi = (c, hi) if c * c < 2 else (lo, c)
f.line(a.X(sqrt(2)), 47, a.X(sqrt(2)), 91, .6, 2); f.text(9, 76, "halving", 7.3, rot=-90)
f.save("14A-03")

f = Fig()
a = f.graph((1, 3.15), (-1.5, 7.6), "*x*", "*f*(*x*)", (1, 1.5, 2, 2.5, 3), (0, 2, 4, 6), grid=False)
def g_14a_04(x: float):
    return x * x - 2
g = g_14a_04
a.curve(g); a.hline(0, 0, .6); x, seq = 3.0, [3.0]
for k in range(4):
    nx = x - g(x) / (2 * x)
    if k < 2:
        f.line(a.X(x), a.Y(0), a.X(x), a.Y(g(x)), .7, 2); f.line(a.X(x), a.Y(g(x)), a.X(nx), a.Y(0), 1, 1); a.dots([(x, g(x))], 2.2)
    x = nx; seq.append(x)
assert [round(v, 3) for v in seq[1:4]] == [1.833, 1.462, 1.415] and round(seq[4], 5) == 1.41421
for v, s in ((3, "*x*_0"), (seq[1], "*x*_1"), (seq[2], "*x*_2")):
    a.text(v, -1.05, s, "m", 8)
a.text(1.9, 5.2, "tangent (dashed) meets\nzero at the next guess", "m", 7.5); f.save("14A-04")

f = Fig()
a = f.graph((-1, 1), (-.6, 2.05), "*x*", "", (-1, -.5, 0, .5, 1), (0, 1, 2))
def r_14a_05(x: NDArray[np.float64]) -> NDArray[np.float64]:
    return 1 / (1 + 25 * x * x)
r = r_14a_05; xn = np.linspace(-1, 1, 11); polynomial, spline = KroghInterpolator(xn, np.asarray(r(xn))), CubicSpline(xn, np.asarray(r(xn)))
a.curve(lambda x: float(polynomial(x)), w=1, dash=1, count=300); a.curve(lambda x: float(spline(x)), count=300); a.dots([(x, 1 / (1 + 25 * x * x)) for x in xn], 2, "w")
a.text(-.86, 1.7, "one polynomial\nof degree 10", size=7.5); a.text(.13, 1.02, "cubic spline (solid)", size=7.5); f.save("14A-05")

f = Fig()
a = f.graph((1e-15, 1), (1e-12, 10), "step *h*", "error", ((1e-15, "10^{−15}"), (1e-10, "10^{−10}"), (1e-5, "10^{−5}"), (1, "1")), ((1e-12, "10^{−12}"), (1e-8, "10^{−8}"), (1e-4, "10^{−4}"), (1, "1")), logx=True, logy=True)
hs = [10 ** (-15 + 15 * k / 90) for k in range(91)]
fw = [(h, max(1.01e-12, abs((sin(1 + h) - sin(1)) / h - cos(1)))) for h in hs]; ce = [(h, max(1.01e-12, abs((sin(1 + h) - sin(1 - h)) / (2 * h) - cos(1)))) for h in hs]
a.data(fw, 1, 1); a.data(ce, 1.2); a.text(3e-15, 2e-9, "rounding grows\nas *u*/*h*", size=7.5); a.text(1.5e-7, 8e-2, "forward ~ *h*\n(dashed)", "s", 7.5); a.text(2.5e-3, 3e-9, "central ~ *h*²", "s", 7.5); f.save("14A-06")

f = Fig()
a = f.graph((0, 4), (0, 2.6), "*x*", "*f*(*x*)", ((.4, "*a*"), (3.6, "*b*")), (), grid=False)
def g_14a_07(x: float):
    return 1.1 + .95 * sin(1.35 * x - .55)
g = g_14a_07; N, matrix, B = 4, .4, 3.6; h = (B - matrix) / N
f.poly([(a.X(x), a.Y(g(x))) for x in span(matrix, B, 120)] + [(a.X(matrix + k * h), a.Y(g(matrix + k * h))) for k in range(N, -1, -1)], 0, 0, "k", True)
a.fill([(matrix + k * h, g(matrix + k * h)) for k in range(N + 1)])
for k in range(N + 1):
    f.line(a.X(matrix + k * h), a.Y(0), a.X(matrix + k * h), a.Y(g(matrix + k * h)), .9)
a.data([(matrix + k * h, g(matrix + k * h)) for k in range(N + 1)], .8); a.curve(g, matrix, B, 1.2); a.dots([(matrix + k * h, g(matrix + k * h)) for k in range(N + 1)], 2)
f.arrow(a.X(matrix + h), a.Y(.35), a.X(matrix + 2 * h), a.Y(.35), .8, both=True, s=4); a.text(matrix + 1.5 * h, .47, "*h*", "m", 8); f.save("14A-07")

f = Fig()
a = f.axes(14, 12, 92, 58, (0, 2), (0, 1.25), "", "", ((0, "*f*_0"), (1, "*f*_1"), (2, "*f*_2")), (), grid=False)
def g_14a_08(x: float):
    return .35 + .75 * sin(1.9 * x) * exp(-.4 * x) + .12 * x
g = g_14a_08; y0, y1, y2 = g(0), g(1), g(2)
def par(x: float):
    return y0 + (y1 - y0) * x + (y2 - 2 * y1 + y0) * x * (x - 1) / 2
a.fill([(x, par(x)) for x in span(0, 2, 60)]); a.curve(g); a.curve(par, w=1, dash=1); a.dots([(0, y0), (1, y1), (2, y2)], 2.2); f.line(a.X(1), a.Y(0), a.X(1), a.Y(y1), .7); f.text(60, 8, "parabola (dashed) in place of *f*", 7.3)
b = f.axes(158, 12, 94, 58, (1, 100), (1e-14, 1), "function values", "", ((1, "1"), (10, "10"), (100, "100")), ((1e-12, "10^{−12}"), (1e-8, "10^{−8}"), (1e-4, "10^{−4}"), (1, "1")), logx=True, logy=True)
T, S, g_value = list[Point](), list[Point](), list[Point]()
for m in range(1, 101):
    if m > 1:
        x = np.linspace(0, 1, m); y = np.exp(x); h = 1 / (m - 1); T.append((m, abs(h * (y.sum() - (y[0] + y[-1]) / 2) - (e - 1))))
        if m % 2:
            S.append((m, abs(h / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum()) - (e - 1))))
    if m < 7:
        p, w = np.polynomial.legendre.leggauss(m); g_value.append((m, max(1.1e-14, abs((w * np.exp((p + 1) / 2)).sum() / 2 - (e - 1)))))
b.data(T, 1.1, 1); b.data(S, 1.1, 2); b.data(g_value, 1.3); b.text(16, 1.5e-3, "trapezoid", "s", 7); b.text(17, 1.6e-6, "Simpson", "s", 7); b.text(6.6, 1e-12, "Gauss", "s", 7); f.save("14A-08")

# ---- 14B
f = Fig(WIDE)
a = f.axes(34, 14, 140, 68, (0, 3), (0, 1.05), "time *t*", "*y*", (0, 1, 2, 3), (0, .5, 1))
a.curve(lambda t: exp(-t)); pts: list[Point] = [(0, 1)]
for k in range(5):
    pts.append((pts[-1][0] + .6, pts[-1][1] * .4))
a.data(pts, 1, 1); a.dots(pts, 2.2, "w"); a.text(1.0, .62, "exact (solid)", size=7.5); a.text(.36, .06, "Euler", "s", 7.5); f.text(104, 9, "Euler: one slope per step", 7.5, bold=True)
H = 1.0; k1 = -1.0; k2 = -(1 + H / 2 * k1); k3 = -(1 + H / 2 * k2); k4 = -(1 + H * k3); yn = 1 + H / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
a = f.axes(222, 14, 140, 68, (-.17, 1.27), (0, 1.17), "", "", ((0, "*t_n*"), (H / 2, "*t_n* + *h*/2"), (H, "*t_n* + *h*")), (), grid=False)
a.curve(lambda t: exp(-t), 0, 1.25, 1.1); q = [(0, 1, k1), (H / 2, 1 + H / 2 * k1, k2), (H / 2, 1 + H / 2 * k2, k3), (H, 1 + H * k3, k4)]
for j, (t, y, k) in enumerate(q):
    d = .13; f.arrow(a.X(t - d), a.Y(y - d * k), a.X(t + d), a.Y(y + d * k), 1.5, s=4.5); a.dots([(t, y)], 1.9)
a.text(.07, 1.02, "*k*_1", size=8); a.text(H / 2 - .1, .36, "*k*_2", "e", 8); a.text(H / 2 + .1, .78, "*k*_3", "s", 8); a.text(H - .05, .1, "*k*_4", "e", 8); a.vline(H / 2, 2, y1=.75); a.vline(H, 2, y1=.38); a.dots([(H, yn)], 2.8, "w"); a.text(H + .07, yn + .08, "*y*_{*n*+1}".replace("*n*", "n"), size=8); f.text(292, 9, "RK4: four slopes, one averaged step", 7.5, bold=True)
a = f.axes(418, 14, 110, 68, (.01, 1), (1e-11, 1), "step *h*", "error", ((.01, "0.01"), (.1, "0.1"), (1, "1")), ((1e-10, "10^{−10}"), (1e-5, "10^{−5}"), (1, "1")), logx=True, logy=True)
eu, rk = list[Point](), list[Point]()
for m in (2, 4, 8, 16, 32, 64, 128, 200):
    h = 2 / m; eu.append((h, abs((1 - h) ** m - exp(-2)))); rk.append((h, abs((1 - h + h * h / 2 - h ** 3 / 6 + h ** 4 / 24) ** m - exp(-2))))
a.data(eu, 1.1, 1); a.data(rk, 1.3); a.dots(eu + rk, 1.4); a.text(.012, .12, "Euler: slope 1", size=7.5); a.text(.075, 3e-10, "RK4: slope 4", "s", 7.5); f.text(473, 9, "accuracy", 7.5, bold=True)
def o(s: list[Point]):
    return log(s[3][1] / s[6][1]) / log(s[3][0] / s[6][0])
assert abs(o(eu) - 1) < .05 and abs(o(rk) - 4) < .1
f.save("14B-01")

f = Fig()
a = f.graph((0, .8), (-1.35, 2.9), "time *t*", "*y*", (0, .2, .4, .6, .8), (0, 1, 2), grid=False)
h, lam = .0405, -50; ye = yi = 0.0; E, I = list[Point]([(0, 0)]), list[Point]([(0, 0)])
for k in range(1, 20):
    t = h * k; ye = ye + h * lam * (ye - cos(t - h)); yi = (yi - h * lam * cos(t)) / (1 - h * lam); E.append((t, ye)); I.append((t, yi))
a.data(E, .9, 1); a.data(I, 1.3); a.dots(I, 1.7); a.dots([p for p in E if -1 < p[1] < 2.9], 1.6, "w"); a.text(.02, 2.5, "explicit (circles): error flips and grows", size=7.5); a.text(.02, -1.12, "implicit (dots): follows the slow solution", size=7.5)
f.save("14B-02")

f = Fig()
def tri(x: float, y: float, s: float, lower: bool, t: str):
    f.rect(x, y, s, s, "w", .7); f.poly([(x, y), (x + s, y + s), (x, y + s) if lower else (x + s, y)], .7, 0, "gg", True); f.text(x + s * (.3 if lower else .7), y + s * (.78 if lower else .36), t, 8)
f.rect(8, 16, 30, 30, "g", .7); f.text(23, 34, "*P A*", 8); f.text(45, 34, "=", 9); tri(52, 16, 30, True, "*L*"); tri(88, 16, 30, False, "*U*"); f.text(63, 60, "forward: *L c* = *P b*", 7.5); f.text(63, 71, "backward: *U x* = *c*", 7.5); f.text(63, 9, "direct: factor, then substitute", 7.5, bold=True)
n = 20; I1 = np.eye(n); K = 2 * I1 - np.eye(n, k=1) - np.eye(n, k=-1); matrix = np.kron(K, I1) + np.kron(I1, K); bv = np.ones(n * n)
b = f.axes(166, 14, 86, 56, (0, 100), (1e-8, 1), "iterations", "residual", (0, 50, 100), ((1e-8, "10^{−8}"), (1e-4, "10^{−4}"), (1, "1")), logy=True)
x = np.zeros(n * n); J = [(0, 1.0)]
for k in range(1, 101):
    x = x + (bv - matrix @ x) / 4; J.append((k, np.linalg.norm(bv - matrix @ x) / np.linalg.norm(bv)))
x = np.zeros(n * n); r = bv.copy(); p = r.copy(); rs = r @ r; c_value = [(0, 1.0)]
for k in range(1, 60):
    Ap = matrix @ p; al = rs / (p @ Ap); x = x + al * p; r = r - al * Ap; rn = r @ r; c_value.append((k, sqrt(rn) / np.linalg.norm(bv))); p = r + rn / rs * p; rs = rn
    if c_value[-1][1] < 1e-8: break
f.text(209, 9, "iterative: improve a guess", 7.5, bold=True); b.data(J, 1.1, 1); b.data(c_value, 1.3); b.text(52, .02, "Jacobi", size=7.5); b.text(42, 2e-6, "conjugate\ngradients", "s", 7.5) ; f.save("14B-03")

f = Fig()
for q in ((22, 62), (50, 62), (78, 62)):
    f.arrow(q[0], q[1], 50 + (q[0] - 50) * .16, 32, .9)
for (x, y), s, fl in (((22, 62), "*r*", "w"), ((50, 62), "", "w"), ((78, 62), "*r*", "w"), ((50, 26), "", "gg")):
    f.circle(x, y, 5.5, fl)
f.text(22, 78, "*i* − 1", 7.5); f.text(50, 78, "*i*", 7.5); f.text(78, 78, "*i* + 1", 7.5); f.text(29, 47, "*r*", 8); f.text(71, 47, "*r*", 8); f.text(54, 52, "1 − 2*r*", 7, "m", bg=True); f.text(60, 24, "new", 7.5, "s"); f.text(88, 60, "old", 7.5, "s")
a = f.axes(136, 9, 116, 62, (0, 1), (-.3, 1.9), "position", "temperature", (0, .5, 1), (0, 1), grid=False)
for rr, d, w in ((.45, 0, 1.4), (.53, 1, .9)):
    m_value = 24; u = [1.0 if 8 <= k <= 16 else 0.0 for k in range(m_value + 1)]
    a.data([(k / m_value, v) for k, v in enumerate(u)], .5, 2) if d == 0 else None
    for _ in range(20):
        u = [0] + [u[k] + rr * (u[k - 1] - 2 * u[k] + u[k + 1]) for k in range(1, m_value)] + [0]
    a.data([(k / m_value, max(-.3, min(1.9, v))) for k, v in enumerate(u)], w, d)
a.text(.5, 1.68, "*r* = 0.53 dashed, 0.45 solid,\nstart dotted", "m", 7.5)
f.save("14B-04")

f = Fig()
a = f.axes(14, 6, 236, 78, (-10.4, 3.6), (-2.31, 2.31), "", "", (), (), grid=False); f.b = []
kx = a.w / 14; ky = a.h / 4.62; assert abs(kx - ky) < .1
for c in (.6, 2.2, 5.5, 11, 20, 33):
    R1, R2 = sqrt(2 * c), sqrt(2 * c / 10); f.poly([(a.X(R1 * cos(t)), a.Y(R2 * sin(t))) for t in span(0, 2 * pi, 120) if a.x - 1 <= a.X(R1 * cos(t)) <= a.x + a.w], .5, 2 if c < 0 else 0)
def path(eta: float, beta: float, N: int):
    x, y, vx, vy, out = -9.4, 1.75, 0, 0, list[Point]()
    for _ in range(N):
        out.append((x, y)); vx, vy = beta * vx - eta * x, beta * vy - eta * 10 * y; x, y = x + vx, y + vy
    return out
g_value, m_value = path(.182, 0, 16), path(.06, .55, 26)
a.data(g_value, 1.1); a.dots(g_value, 1.5); a.data(m_value, 1.1, 1); a.dots([(0, 0)], 2.6, "w"); a.text(-9.4, 1.95, "start", "m", 7.5, bg=True)
f.save("14B-05")

f = Fig()
a = f.graph((-1.2, 2.4), (0, 4.2), "*x*", "*f*(*x*)", (-1, 0, 1, 2), (1, 2, 3, 4), grid=False)
def g_14b_06(x: float):
    return exp(x) - 2 * x
g = g_14b_06; x0 = 1.8
def mod(x: float):
    return g(x0) + (exp(x0) - 2) * (x - x0) + exp(x0) / 2 * (x - x0) ** 2
x1 = x0 - (exp(x0) - 2) / exp(x0); x2 = x1 - (exp(x1) - 2) / exp(x1)
a.curve(g); a.curve(mod, .6, 2.4, 1, 1); a.dots([(x0, g(x0)), (x1, g(x1))], 2.3); a.dots([(x1, mod(x1))], 2.2, "w"); f.arrow(a.X(x1), a.Y(mod(x1)) - 3, a.X(x1), a.Y(g(x1)) + 3, .8, s=4) if mod(x1) < g(x1) else f.arrow(a.X(x1), a.Y(mod(x1)) + 3, a.X(x1), a.Y(g(x1)) - 3, .8, s=4)
a.dots([(log(2), g(log(2)))], 2.2, "w"); a.vline(log(2), 2, y0=.38, y1=g(log(2))); a.text(x0 + .08, g(x0) - .25, "*x*_0", size=8); a.text(x1 + .06, .42, "*x*_1", size=8); a.text(.69, .1, "min", "m", 7.5); a.text(-1.1, 3.6, "parabola with the same slope\nand curvature at *x*_0 (dashed)", size=7.5); f.save("14B-06")

f = Fig()
cx, cy = 150, 36
f.poly([(14, 80), (14, 14), (60, 14), (170, 80)], 0, 0, "g", True); f.line(50, 8, 175, 83, 1.5)
N_ = sqrt(110 ** 2 + 66 ** 2); u = (110 / N_, 66 / N_); nrm = (66 / N_, -110 / N_); t = (cx - 60) * u[0] + (cy - 14) * u[1]; px, py = 60 + t * u[0], 14 + t * u[1]; d0 = sqrt((cx - px) ** 2 + (cy - py) ** 2)
for r in (.4, .7, 1, 1.25):
    f.circle(cx, cy, d0 * r, None, .8 if r != 1 else 1.1, 1 if r != 1 else 0)
f.dot(cx, cy, 2); f.text(206, 20, "minimum\nwithout limit", 7.5, "s"); f.arrow(204, 21, cx + 4, cy - 2, .7, s=4); f.dot(px, py, 2.8)
f.arrow(px, py, px - 24 * nrm[0], py - 24 * nrm[1], 1.5); f.arrow(px, py, px + 21 * nrm[0], py + 21 * nrm[1], 1.5)
f.text(px - 26 * nrm[0] - 3, py - 26 * nrm[1] + 1, "∇*f*", 8, "e"); f.text(206, 58, "push of the\nlimit *μ*∇*h*", 7.5, "s"); f.arrow(204, 57, px + 12 * nrm[0] + 3, py + 12 * nrm[1] + 1, .7, s=4); f.text(50, 60, "allowed: *h* ≤ 0", 7.5); f.text(131, 91, "the best allowed contour (solid) just touches the edge", 7.5)
f.save("14B-07")
print("14A, 14B written")
