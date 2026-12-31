"""Draw mathematical-notation figures (03A)."""
from math import ceil, e, factorial, floor, log, pi, sin, sqrt

from figkit import WIDE, Fig, span

# 03A-01 Four constants.
f = Fig(WIDE)
for x, s in ((68, "π: circumference ÷ diameter"), (208, "*e*: limit of (1 + 1/*n*)*^n*"), (344, "φ: golden ratio"), (474, "γ: steps minus curve 1/*x*")):
    f.text(x, 9, s, 8, bold=True)
d = 30; x0, y0 = 22, 66
f.circle(x0, y0 - 15, 15, "l", 1); f.circle(x0 + pi * d, y0 - 15, 15, None, .8, 1); f.line(x0, y0, x0 + pi * d, y0, 1.6); f.dot(x0, y0, 2.2); f.dot(x0 + pi * d, y0, 2.2)
f.line(x0 - 15, y0 - 15, x0 + 15, y0 - 15, .6); f.text(x0, y0 - 18, "*d*", 8)
for k in range(4):
    f.line(x0 + k * d, y0, x0 + k * d, y0 + 5, .6); f.text(x0 + k * d, y0 + 13, f"{k}*d*" if k else "0", 7.2)
f.bend(x0 + 10, y0 - 34, x0 + 47, y0 - 48, x0 + 84, y0 - 34, .8); f.text(68, 96, "one turn rolls 3.14159 diameters", 7.5, ital=True)
a = f.axes(168, 18, 84, 56, (1, 1000), (1.9, 2.95), "number of steps *n*", "", ((1, "1"), (10, "10"), (100, "100"), (1000, "1000")), (2, 2.4, 2.8), logx=True)
a.curve(lambda n: (1 + 1 / n) ** n); a.hline(e, 1); a.text(1.4, 2.78, "*e* = 2.71828", size=7.5); a.dots([(n, (1 + 1 / n) ** n) for n in (1, 2, 4, 12, 365)], 2)
phi = (1 + sqrt(5)) / 2
x, y, w, h = 296.0, 20.0, 60 * phi, 60.0
f.rect(x, y, w, h, "l", 1); f.text(x + w / 2, 96, "cut off a square: the rest has the same shape", 7.5, ital=True)
for k in range(6):  # cut squares left, top, right, bottom and draw the quarter arcs
    s = min(w, h)
    if k % 4 == 0:
        c, a0, a1 = (x + s, y + s), 180, 90; f.line(x + s, y, x + s, y + h, .6); x += s; w -= s
    elif k % 4 == 1:
        c, a0, a1 = (x, y + s), 90, 0; f.line(x, y + s, x + w, y + s, .6); y += s; h -= s
    elif k % 4 == 2:
        c, a0, a1 = (x + w - s, y), 0, -90; f.line(x + w - s, y, x + w - s, y + h, .6); w -= s
    else:
        c, a0, a1 = (x + w, y + h - s), -90, -180; f.line(x, y + h - s, x + w, y + h - s, .6); h -= s
    f.arc(*c, s, a0, a1, 1.1)
f.text(324, 55, "1 × 1", 8); f.arrow(296, 85, 296 + 60 * phi, 85, .6, both=True, s=3); f.text(344.5, 87.5, "1.618", 7.5, bg=True); f.text(289, 53, "1", 8)
a = f.axes(436, 18, 92, 56, (1, 8), (0, 1.05), "*x*", "", (1, 2, 3, 4, 5, 6, 7, 8), (0, .5, 1), grid=False)
for k in range(1, 8):
    a.fill([(k, 1 / k), (k + 1, 1 / k)] + [(u, 1 / u) for u in span(k + 1, k, 12)], 1 / k, "gg"); f.poly([(a.X(k), a.Y(0)), (a.X(k), a.Y(1 / k)), (a.X(k + 1), a.Y(1 / k)), (a.X(k + 1), a.Y(0))], .6)
a.curve(lambda u: 1 / u); a.text(2.15, .82, "total gray area → 0.5772", size=7.2)
g = sum(1 / k for k in range(1, 200001)) - log(200001)
assert abs(g - .577216) < 5e-6 and abs(phi - 1.618034) < 1e-6
f.save("03A-01")

f = Fig()
a = f.graph((0, 30), (0, 3.4), "*x*", "ratio *f*(*x*)/*g*(*x*)", (0, 10, 20, 30), (0, 1, 2, 3))
a.curve(lambda x: 2.5 + .4 * sin(x)); a.curve(lambda x: 1 + 1.5 / x, .7, 30); a.curve(lambda x: 2 / x, .6, 30, dash=1); a.hline(1, 2, .6)
a.text(18, 1.72, "stays below a limit: *f* = O(*g*)", "m", 7.5); a.text(18, 1.28, "goes to 1: *f* ~ *g*", "m", 7.5); a.text(18, .34, "goes to 0: *f* = o(*g*)", "m", 7.5); f.save("03A-02")

f = Fig()
c = 12
for k in range(1, 5):
    for j in range(k):
        f.rect(18 + 18 * (k - 1), 62 - c * (j + 1), 14, c, "g", .7)
    f.text(25 + 18 * (k - 1), 72, str(k), 7.5)
f.text(92, 72, "*k*", 8); f.text(52, 86, "1 + 2 + 3 + 4 = 10 blocks", 7.5); f.text(40, 20, "*a*_k = *k*", 8.5)
a = f.axes(136, 8, 116, 62, (0, 10), (1, 1e7), "*n*", "", (0, 2, 4, 6, 8, 10), ((1, "1"), (1e3, "10^3"), (1e6, "10^6")), logy=True)
a.data([(n, float(factorial(n))) for n in range(11)], 1.2); a.dots([(n, factorial(n)) for n in range(11)], 1.7); a.curve(lambda n: 2 ** n, dash=1); a.curve(lambda n: n ** 3, 1, 10, dash=2)
a.text(6.3, 6e4, "*n*!", "e", 8.5); a.text(8.2, 2.1e3, "*n*^3", "s", 8); a.text(9.2, 80, "2*^n*", "s", 8); f.save("03A-03")

f = Fig()
for i, (lo, hi, s, w) in enumerate(((0, 0, "(*a*, *b*)", "without the ends"), (1, 1, "[*a*, *b*]", "with both ends"), (1, 0, "[*a*, *b*)", "with *a*, without *b*"))):
    y = 14 + 26 * i; f.line(38, y, 124, y, .5); f.line(54, y, 108, y, 2.6); f.circle(54, y, 2.8, "k" if lo else "w", 1); f.circle(108, y, 2.8, "k" if hi else "w", 1); f.text(16, y + 3, s, 8); f.text(81, y + 13, w, 7.2, ital=True)
a = f.axes(158, 6, 94, 70, (-2, 3), (-2, 3), "", "", (-2, -1, 0, 1, 2, 3), (-2, -1, 0, 1, 2, 3)); a.curve(lambda x: x, dash=2, w=.7)
for k in range(-2, 3):
    f.line(a.X(k), a.Y(k), a.X(k + 1), a.Y(k), 1.6); a.dots([(k, k)], 1.9); a.dots([(k + 1, k)], 1.9, "w")
a.text(1.15, 2.25, "*x*", "e", 8); a.text(2.25, 1.25, "⌊*x*⌋", "s", 8.5); f.save("03A-04")
assert floor(-1.3) == -2 and ceil(-1.3) == -1 and int(-1.3) == -1

f = Fig()
def F(x: float):
    return .35 + .22 * x * x
def D(x: float):
    return .44 * x
a = f.axes(14, 8, 116, 66, (0, 3), (0, 2.4), "", "", (), (), grid=False); a.curve(F); p, q = 1.1, 2.4
a.data([(x, F(p) + D(p) * (x - p)) for x in (.4, 2.95)], .9, 1); a.dots([(p, F(p)), (q, F(q))], 2.2)
f.line(a.X(p), a.Y(F(p)), a.X(q), a.Y(F(p)), .7); f.line(a.X(q), a.Y(F(p)), a.X(q), a.Y(F(q)), 1.6); T = F(p) + D(p) * (q - p); f.line(a.X(2.62), a.Y(F(p)), a.X(2.62), a.Y(T), .6); f.arrow(a.X(2.62), a.Y(F(p)), a.X(2.62), a.Y(T), .7, both=True, s=3)
f.text(a.X(1.75), a.Y(F(p)) + 9, "Δ*x* = d*x*", 7.8); f.text(a.X(q) - 4, a.Y(.75), "Δ*y*", 8, "e"); f.text(a.X(2.62) + 4, a.Y(.86), "d*y*", 8, "s"); f.text(a.X(.75), a.Y(1.9), "Δ: real change\nd: change along\nthe tangent", 7.2)
def G(x: float):
    return .5 + 1.3 * sin(.75 * x + .2)
a = f.axes(154, 8, 98, 66, (0, 3), (0, 2.4), "", "", (), (), grid=False)
for k in range(8):
    x = .4 + .28 * k; f.rect(a.X(x), a.Y(G(x + .14)), a.X(.28) - a.X(0), a.Y(0) - a.Y(G(x + .14)), "gg" if k == 4 else "l", .5)
a.curve(G); f.text(a.X(1.66), 84, "d*x*", 7.8); f.text(a.X(.4), 84, "*a*", 8); f.text(a.X(2.64), 84, "*b*", 8); f.text(a.X(1.5), a.Y(2.05), "sum of all strips *f*(*x*) d*x*", 7.2); f.text(a.X(1.66), a.Y(.75), "*f*", 8); f.save("03A-05")

f = Fig()
f.text(24, 12, "scalar", 7.5, bold=True); f.rect(16, 36, 16, 16, "g", .9); f.text(24, 47, "*a*", 8.5); f.text(24, 88, "one number", 7.2, ital=True)
f.text(80, 12, "vector", 7.5, bold=True)
for i in range(3):
    f.rect(52, 20 + 16 * i, 16, 16, "gg" if i == 1 else "w", .9); f.text(60, 31 + 16 * i, f"*v*_{i + 1}", 8)
f.arrow(78, 66, 106, 32, 1.4); f.line(78, 66, 106, 66, .5, 1); f.line(106, 66, 106, 32, .5, 1); f.text(86, 45, "**v**".replace("**", ""), 8.5, bold=True); f.text(80, 88, "size and direction", 7.2, ital=True)
f.text(162, 12, "matrix", 7.5, bold=True)
for i in range(3):
    for j in range(4):
        f.rect(132 + 16 * j, 20 + 16 * i, 16, 16, "gg" if (i, j) == (1, 2) else "l" if i == 1 or j == 2 else "w", .9)
f.text(172, 47, "*A*_{23}", 7.5); f.text(127, 47, "*i*", 8.5, "e"); f.text(172, 77, "*j*", 8.5); f.text(162, 88, "row *i*, column *j*", 7.2, ital=True)
f.text(230, 12, "tensor", 7.5, bold=True)
for k in (2, 1, 0):
    for i in range(3):
        for j in range(3):
            f.rect(208 + 11 * j + 6 * k, 30 + 11 * i - 6 * k + 2, 11, 11, "w" if k else "l", .7)
f.text(230, 88, "more indices: *T*_{ijk}", 7.2, ital=True); f.save("03A-06")

f = Fig()
f.text(62, 34, "*U*  =  4.7  mV", 17, "m")
for x, X, y, s in ((23, 23, 60, "symbol:\nitalic"), (61, 66, 60, "number"), (80, 100, 76, "space"), (97, 122, 60, "prefix + unit:\nupright")):
    f.line(x, 41, X, y - 8, .6); f.text(X, y, s, 7.2)
x0, L = 158, 84
f.rect(x0, 30, L, 14, "gg", .9); f.text(x0 + L / 2, 39.5, "one length", 7.5)
for y, n_, s, up in ((26, 5.08, "cm", 1), (48, 2, "in", 0)):
    f.line(x0, y, x0 + L, y, .8)
    for k in range(int(n_) + 1):
        x = x0 + L * k / n_; f.line(x, y, x, y - 4 if up else y + 4, .7); f.text(x, y - 7 if up else y + 12, str(k), 7.2)
    f.text(x0 + L + 7, y - 7 if up else y + 12, s, 7.5, "s")
f.text(x0 + L / 2, 76, "5.08 cm = 2 in", 8.5, bold=True); f.text(x0 + L / 2, 88, "two numbers, one quantity", 7.2, ital=True); assert abs(2 * 2.54 - 5.08) < 1e-12
f.save("03A-07")
