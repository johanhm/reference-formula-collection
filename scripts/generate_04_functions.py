"""Draw function and algebra figures (04A, 04B, 04C); every curve is computed from its formula."""

from __future__ import annotations

from collections.abc import Callable
from math import comb, cos, cosh, e, exp, log, pi, sin, sinh, sqrt

from figkit import Axes, Fig, Point, span


def zero(a: Axes):
    """Thin coordinate axes through the origin."""
    if a.xr[0] < 0 < a.xr[1]:
        a.vline(0, 0, .6)
    if a.yr[0] < 0 < a.yr[1]:
        a.hline(0, 0, .6)
    return a


# ---- 04A elementary functions
f = Fig(); a = zero(f.graph((-3, 4), (-2, 4), "*x*", "*y*", (-3, -2, -1, 0, 1, 2, 3, 4), (-2, 0, 2, 4)))
for m, d in ((1, 0), (2, 1), (0, 1), (-1, 2)):
    a.curve(lambda x, *, m=m: m * x + 1, dash=d, w=1.4 if m == 1 else 1.1)
a.dots([(0, 1)], 2.2); a.text(-.12, 2.55, "*b* = 1", "e", 7.5); a.text(1.02, 3.4, "*m* = 2", "e"); a.text(2.85, 3.2, "*m* = 1"); a.text(3.15, 1.2, "*m* = 0"); a.text(2.15, -.75, "*m* = −1")
f.line(a.X(1), a.Y(2), a.X(2), a.Y(2), .8); f.line(a.X(2), a.Y(2), a.X(2), a.Y(3), .8); a.text(1.5, 1.5, "1", "m"); a.text(2.08, 2.35, "*m*"); f.save("04A-01")

f = Fig()
a = zero(f.axes(20, 12, 104, 62, (-3, 3), (-3, 5), "", "", (-2, 0, 2), (-2, 0, 2, 4)))
for k, d in ((1, 0), (3, 1), (.3, 1), (-.5, 2)):
    a.curve(lambda x, *, k=k: k * x * x, dash=d)
a.text(-2.5, 4.1, "1", "e", 7.5); a.text(-1.45, 4.1, "3", "e", 7.5); a.text(2.3, 2.7, "0.3", "m", 7.5); a.text(2.2, -1.9, "−0.5", "s", 7.5); f.text(72, 7, "different *a*, with *b* = *c* = 0", 7.5)
a = zero(f.axes(150, 12, 104, 62, (-1, 7), (-4, 5), "", "", (0, 2, 4, 6), (-2, 0, 2, 4)))
for c, d in ((-2, 0), (0, 1), (1.6, 2)):
    a.curve(lambda x, *, c=c: (x - 3) ** 2 + c, dash=d)
r = sqrt(2); a.dots([(3 - r, 0), (3 + r, 0)], 2); a.dots([(3, 0)], 2, "w"); a.dots([(3, -2)], 2, "gg"); a.text(3, -3.6, "vertex", "m"); a.text(5.0, -1.6, "2 roots"); f.text(202, 7, "*D* > 0, *D* = 0, *D* < 0", 7.5); f.save("04A-02")

f = Fig()
polynomial_examples: tuple[tuple[Callable[[float], float], str, str, Point], ...] = (
    (lambda x: x ** 3 - 3 * x, "odd degree (3)", "ends point in\nopposite directions", (-5, 5)),
    (lambda x: .5 * x ** 4 - 2 * x * x + .5, "even degree (4)", "both ends point\nthe same way", (-2.6, 5)),
)
for i, (g, s, w, yr) in enumerate(polynomial_examples):
    a = zero(f.axes(20 + 130 * i, 12, 104, 66, (-2.8, 2.8), yr, "", "", (-2, -1, 0, 1, 2), (-4, 0, 4) if i == 0 else (-2, 0, 2, 4))); a.curve(g); f.text(72 + 130 * i, 7, s, 7.5, bold=True)
    if i == 0:
        a.dots([(-sqrt(3), 0), (0, 0), (sqrt(3), 0)], 2); a.dots([(-1, 2), (1, -2)], 2, "w"); a.text(-1.3, 2.8, "turning point", "m"); a.text(.35, .5, "root")
    else:
        r_value = [sqrt(2 + s_ * sqrt(3)) for s_ in (1, -1)]; assert all(abs(g(q)) < 1e-9 for q in r_value); a.dots([(s_ * q, 0) for q in r_value for s_ in (1, -1)], 2); a.dots([(0, .5), (-sqrt(2), -1.5), (sqrt(2), -1.5)], 2, "w"); a.text(0, 2.7, "3 turning points,\n4 real roots", "m", bg=True)
f.save("04A-03")

f = Fig(); a = f.graph((0, 2), (0, 3), "*x*", "*y*", (0, .5, 1, 1.5, 2), (0, 1, 2, 3))
for p, d in ((3, 0), (2, 0), (1, 1), (.5, 0), (-1, 2)):
    a.curve(lambda x, *, p=p: x ** p, .0001 if p > 0 else .3, 2, dash=d)
a.dots([(1, 1)], 2.4); a.text(1.36, 2.75, "*x*^3", "e", 8); a.text(1.72, 2.65, "*x*^2", "s", 8); a.text(1.9, 1.62, "*x*", "e", 8); a.text(1.95, .93, "√*x* = *x*^{1/2}", "e", 8); a.text(1.95, .1, "1/*x* = *x*^{−1}", "e", 8); a.text(.66, 2.3, "all pass through (1, 1)", "s", 7.2); f.save("04A-04")

f = Fig(); a = zero(f.graph((-5, 5), (-5, 5), "*x*", "*y*", (-4, -2, 0, 2, 4), (-4, -2, 0, 2, 4)))
for k, d in ((1, 0), (6, 1), (-1, 2)):
    a.curve(lambda x, *, k=k: k / x, -5, -.05, dash=d); a.curve(lambda x, *, k=k: k / x, .05, 5, dash=d)
a.text(.95, 1.3, "*k* = 1", "s"); a.text(2.3, 3.0, "*k* = 6"); a.text(.7, -2.6, "*k* = −1"); a.text(-4.9, 3.6, "vertical asymptote *x* = 0,\nhorizontal asymptote *y* = 0", "s"); f.save("04A-05")

f = Fig()
a = zero(f.axes(20, 12, 104, 62, (-3, 4), (-1, 4), "", "", (-2, 0, 1, 2, 4), (0, 2, 4))); a.curve(abs, w=1.3); a.curve(lambda x: abs(x - 1), dash=1); a.text(-1.9, 1.1, "|*x*|", "e", 8); a.text(3.0, 1.35, "|*x* − 1|", "s", 8); f.text(72, 7, "shift moves the corner", 7.5)
a = zero(f.axes(150, 12, 104, 62, (0, 2 * pi), (-1.2, 1.5), "", "", ((0, "0"), (pi, "π"), (2 * pi, "2π")), (-1, 0, 1))); a.curve(sin, dash=1, w=.9); a.curve(lambda x: abs(sin(x)), w=1.4); a.text(3 * pi / 2, 1.12, "|sin *x*|", "m", 7.8); a.text(3.0, -.45, "sin *x*", "e", 7.8); f.text(202, 7, "a full-wave rectifier", 7.5); f.save("04A-06")

f = Fig(); a = f.graph((-2, 3), (0, 6), "*x*", "*y*", (-2, -1, 0, 1, 2, 3), (0, 1, 2, 4, 6)); a.vline(0, 0, .6)
for b, d in ((e, 0), (2, 1), (10, 2), (.5, 0)):
    a.curve(lambda x, *, b=b: b ** x, dash=d, w=1.5 if b == e else 1.1)
a.dots([(0, 1)], 2.3); a.text(.62, 5.3, "10^x", "e", 8); a.text(1.55, 5.3, "*e*^x", "e", 8); a.text(2.35, 4.4, "2^x", "s", 8); a.text(-1.95, 4.5, "(½)^x", "s", 8); a.text(2.95, .55, "decay for 0 < *a* < 1", "e", 7.2); f.save("04A-07")

f = Fig(); a = f.graph((0, 10), (-2, 4), "*x*", "*y*", (0, 1, 2, 4, 6, 8, 10), (-2, -1, 0, 1, 2, 3, 4)); a.hline(0, 0, .6)
for b, d in ((2, 1), (e, 0), (10, 2)):
    a.curve(lambda x, *, b=b: log(x) / log(b), .02, 10, dash=d, w=1.5 if b == e else 1.1)
a.dots([(1, 0), (2, 1), (10, 1), (e, 1)], 2); a.hline(1, 2, .5); a.text(6, 3.05, "log_2 *x*", "e", 8); a.text(8.6, 1.3, "ln *x*", "s", 8); a.text(6.0, .1, "log_{10} *x*", "s", 7.5); a.text(3.2, -1.3, "falls to −∞ for *x* → 0", "s", 7.2); a.vline(e, 2, .6, 0, 1); a.text(e, -.75, "*e*", "m", 8); f.save("04A-08")

# ---- 04B function behavior
f = Fig(); matrix, angular_rate, ph, c = 1.5, 2, -1.0, 1
a = f.graph((0, 2 * pi), (-1, 3.2), "*x*", "*y*", ((0, "0"), (pi / 2, "π/2"), (pi, "π"), (3 * pi / 2, "3π/2"), (2 * pi, "2π")), (-1, 0, 1, 2, 3)); a.hline(0, 0, .6); a.curve(lambda x: matrix * sin(angular_rate * x + ph) + c); a.curve(lambda x: sin(x), dash=2, w=.8); a.hline(c, 1, .6)
x0 = -ph / angular_rate; xp = x0 + pi / 2 / angular_rate; f.arrow(a.X(xp), a.Y(c), a.X(xp), a.Y(c + matrix), .8, both=True, s=3.5); a.text(xp + .1, c + .55, "*A*", "s", 8.5); f.arrow(a.X(xp), a.Y(2.75), a.X(xp + pi), a.Y(2.75), .8, both=True, s=3.5); a.text(xp + pi / 2, 2.85, "period 2π/*ω*", "m", 7.5); f.arrow(a.X(0), a.Y(c), a.X(x0), a.Y(c), 1.1, s=3.5); a.text(.05, 1.35, "−*φ*/*ω*", "s", 7.5); f.arrow(a.X(5.35), a.Y(0), a.X(5.35), a.Y(c), .8, both=True, s=3); a.text(5.45, .35, "*c*", "s", 8.5); a.text(pi / 2, .35, "sin *x*", "m", 7.5); f.save("04B-01")

f = Fig()
def g_04b_02(x: float):
    return 0 if x <= 0 or x >= 3 else (2 * x if x < 1 else 3 - x)
g = g_04b_02
function_transforms: tuple[tuple[Callable[[float], float], str, str], ...] = (
    (lambda x: g(x - 2), "*f*(*x* − 2)", "2 to the right"),
    (lambda x: g(x) + 1, "*f*(*x*) + 1", "1 up"),
    (lambda x: 1.6 * g(x), "1.6 *f*(*x*)", "higher"),
    (lambda x: g(2 * x), "*f*(2*x*)", "half as wide"),
    (lambda x: g(-x), "*f*(−*x*)", "mirrored"),
)
for k, (h, s, t) in enumerate(function_transforms):
    lo, hi = (-3.4, 3.4) if k == 4 else (-.4, 5.4); a = f.axes(6 + 51.5 * k, 8, 44, 52, (lo, hi), (-.2, 3.6), "", "", (), (), grid=False); a.hline(0, 0, .5)
    if k == 4:
        a.vline(0, 0, .5)
    a.data([(x, g(x)) for x in span(lo, hi, 400)], .8, 1); a.data([(x, h(x)) for x in span(lo, hi, 400)], 1.4); f.text(28 + 51.5 * k, 72, s, 8); f.text(28 + 51.5 * k, 85, t, 7.2, ital=True)
f.save("04B-02")

f = Fig()
inverse_pairs: tuple[tuple[Callable[[float], float], Callable[[float], float], Point, str, str, tuple[float, float, str], tuple[float, float, str]], ...] = (
    (lambda x: x * x, sqrt, (0, 3), "*x*^2", "√*x*", (1.45, 2.65, "e"), (2.4, 1.15, "s")),
    (exp, log, (-2.5, 3), "*e*^x", "ln *x*", (.75, 2.65, "e"), (1.9, .15, "s")),
)
for i, (g, h, dom, s1, s2, p1, p2) in enumerate(inverse_pairs):
    lo = 0 if i == 0 else -2; a = zero(f.axes(24 + 128 * i, 6, 100, 72, (lo, 3), (lo, 3), "", "", tuple(range(lo, 4)), tuple(range(lo, 4)))); a.curve(lambda x: x, dash=2, w=.7); a.curve(g, max(lo, dom[0]), 3, 1.4); a.curve(h, .0001 if i == 0 else .05, 3, 1.4, 1); a.text(*p1[:2], s1, p1[2], 8.5); a.text(*p2[:2], s2, p2[2], 8.5)
    q = (1.5, g(1.5)) if i == 0 else (.8, g(.8)); f.line(a.X(q[0]), a.Y(q[1]), a.X(q[1]), a.Y(q[0]), .6, 1); a.dots([q, q[::-1]], 2)
f.save("04B-03")

f = Fig()
parity_examples: tuple[tuple[Callable[[float], float], str, str], ...] = (
    (lambda x: cos(x), "even: cos *x*", "mirror line"),
    (lambda x: sin(x), "odd: sin *x*", "half-turn about 0"),
)
for i, (g, s, w) in enumerate(parity_examples):
    a = f.axes(6 + 80 * i, 14, 72, 52, (-4, 4), (-1.3, 1.3), "", "", (), (), grid=False); a.vline(0, 0, .5); a.hline(0, 0, .5); a.curve(g); a.dots([(1, g(1)), (-1, g(-1))], 2); f.line(a.X(-1), a.Y(g(-1)), a.X(1), a.Y(g(1)), .7, 1); f.text(42 + 80 * i, 9, s, 7.8, bold=True); f.text(42 + 80 * i, 78, w, 7.2, ital=True)
a = f.axes(170, 14, 84, 52, (-2, 2), (-3.7, 4), "", "", (), (), grid=False); a.vline(0, 0, .5); a.hline(0, 0, .5); a.curve(exp, w=1.4); a.curve(cosh, dash=1); a.curve(sinh, dash=2); f.text(212, 9, "*e*^x = cosh *x* + sinh *x*", 7.8, bold=True); a.text(-1.0, 2.3, "even", "s", 7.2); a.text(-.85, -2.6, "odd", "s", 7.2); f.text(212, 78, "any function = even + odd part", 7.2, ital=True); f.save("04B-04")

f = Fig()
a = f.axes(28, 14, 94, 56, (1, 100), (1, 1e4), "*x* (log)", "", ((1, "1"), (10, "10"), (100, "100")), ((1, "1"), (100, "10^2"), (1e4, "10^4")), logx=True, logy=True); f.text(75, 9, "power law: slope = exponent", 7.5, bold=True)
for n_, d in ((2, 0), (1, 1), (.5, 2)):
    a.curve(lambda x, *, n_=n_: x ** n_, dash=d)
a.text(14, 900, "*x*^2", "e", 8); a.text(28, 11, "*x*", "s", 8); a.text(30, 2.2, "√*x*", "s", 8)
a = f.axes(158, 14, 94, 56, (0, 10), (1, 1e4), "*x* (linear)", "", (0, 5, 10), ((1, "1"), (100, "10^2"), (1e4, "10^4")), logy=True); f.text(205, 9, "exponential: slope = rate", 7.5, bold=True)
a.curve(lambda x: exp(.9 * x)); a.curve(lambda x: exp(.4 * x), dash=1); a.curve(lambda x: 1 + 2 * x * x, dash=2, w=.8); a.text(6.6, 1400, "*e*^{0.9x}", "e", 8); a.text(7.2, 3, "*e*^{0.4x}", "s", 8); a.text(7.6, 250, "1 + 2*x*^2", "s", 7); f.save("04B-05")

f = Fig()
for k, (s, w) in enumerate((("hole", "limit exists"), ("jump", "left and right limit differ"), ("pole", "no finite limit"))):
    a = f.axes(8 + 86 * k, 14, 74, 52, (0, 4), (0, 4), "", "", (), (), grid=False); f.text(45 + 86 * k, 9, s, 7.8, bold=True); f.text(45 + 86 * k, 87, w, 7.2, ital=True); f.text(a.X(2), 76, "*a*", 8); a.vline(2, 2, .6)
    if k == 0:
        a.curve(lambda x: .5 * x + 1.2); a.dots([(2, 2.2)], 2.5, "w"); a.dots([(2, .8)], 2.3); a.hline(2.2, 1, .5, 0, 1.9); a.text(.1, 2.45, "*L*", "s", 8); a.text(2.2, .7, "*f*(*a*)", "s", 8)
    elif k == 1:
        a.curve(lambda x: .4 * x + .5, 0, 2); a.curve(lambda x: .3 * x + 2.2, 2, 4); a.dots([(2, 1.3)], 2.5, "w"); a.dots([(2, 2.8)], 2.3)
    else:
        a.curve(lambda x: .35 / abs(x - 2) ** 1.0 + .3, 0, 1.95); a.curve(lambda x: .35 / abs(x - 2) + .3, 2.05, 4)
f.save("04B-06")

f = Fig()
def g_04b_07(x: float):
    return .5 * x * x
g = g_04b_07; a = f.axes(20, 8, 118, 66, (0, 3.2), (0, 5), "", "", (), (), grid=False); a.curve(g, w=1.4)
for h, d in ((1.9, 2), (1.1, 1)):
    m = (g(1 + h) - g(1)) / h; a.data([(x, .5 + m * (x - 1)) for x in (.3, 3.2)], .8, d); a.dots([(1 + h, g(1 + h))], 1.8, "w")
a.data([(x, .5 + (x - 1)) for x in (.35, 3.2)], 1.1); a.dots([(1, .5)], 2.4); a.text(2.75, 1.65, "tangent", "s", 7.2); a.text(1.55, 3.2, "secants\nfor *h* → 0", "e", 7.2); f.arrow(a.X(1), 80, a.X(2.1), 80, .7, both=True, s=3); f.line(a.X(1), 74, a.X(1), 83, .5); f.line(a.X(2.1), a.Y(g(2.1)), a.X(2.1), 83, .5, 2); f.text(a.X(1.55), 89, "*h*", 8); a.text(.93, .85, "*x*", "e", 8)
a = f.axes(164, 8, 88, 28, (-2, 2), (-3, 3), "", "", (), (), grid=False); a.curve(lambda x: x ** 3 - 1.8 * x); a.hline(0, 0, .5); a.text(-1.95, 1.7, "*f*", "s", 8.5); q = sqrt(.6)
b = f.axes(164, 46, 88, 28, (-2, 2), (-2.5, 4), "", "", (), (), grid=False); b.curve(lambda x: 3 * x * x - 1.8); b.hline(0, 0, .5); b.text(-.55, 2.1, "*f* ′", "m", 8.5)
for s_ in (-1, 1):
    f.line(a.X(s_ * q), a.Y((s_ * q) ** 3 - 1.8 * s_ * q), b.X(s_ * q), b.Y(0), .6, 1); a.dots([(s_ * q, (s_ * q) ** 3 - 1.8 * s_ * q)], 1.8); b.dots([(s_ * q, 0)], 1.8)
f.text(208, 87, "*f* ′ = 0 at each peak or valley", 7.2, ital=True); f.save("04B-07")

f = Fig()
def g_04b_08(x: float):
    return 1.6 * sin(1.25 * x) + .35
g = g_04b_08; X0, X1 = .4, 4.6
a = f.axes(20, 8, 118, 66, (0, 5), (-1.6, 2.3), "", "", (), (), grid=False); pts = [(x, g(x)) for x in span(X0, X1, 200)]; a.fill([p if p[1] > 0 else (p[0], 0) for p in pts], 0, "g"); a.fill([p if p[1] < 0 else (p[0], 0) for p in pts], 0, "h1"); a.curve(g, 0, 5, 1.3); a.hline(0, 0, .6)
a.text(1.4, .7, "+", "m", 12); f.text(a.X(3.75), a.Y(-.72), "−", 12, bg=True); f.text(a.X(X0), 84, "*a*", 8); f.text(a.X(X1), 84, "*b*", 8); f.line(a.X(X0), a.Y(0), a.X(X0), 76, .5, 2); f.line(a.X(X1), a.Y(0), a.X(X1), 76, .5, 2); a.text(2.6, 1.75, "*f*(*x*)", "s", 8.5)
b = f.axes(164, 8, 88, 66, (0, 5), (0, 4), "", "", (), (), grid=False)
def G(x: float):
    return -1.6 / 1.25 * (cos(1.25 * x) - 1) + .35 * x
b.curve(G); b.dots([(X0, G(X0)), (X1, G(X1))], 2.2); b.hline(G(X0), 1, .5, X0, 5); b.hline(G(X1), 1, .5, X1, 5); f.arrow(b.X(4.85), b.Y(G(X0)), b.X(4.85), b.Y(G(X1)), .9, both=True, s=3.5); b.text(4.7, 1.35, "integral =\n*F*(*b*) − *F*(*a*)", "e", 7.2); b.text(1.3, 2.7, "*F*(*x*)", "e", 8.5); f.text(b.X(X0), 84, "*a*", 8); f.text(b.X(X1), 84, "*b*", 8)
num = sum(g(X0 + (X1 - X0) * (k + .5) / 4000) for k in range(4000)) * (X1 - X0) / 4000; assert abs(num - (G(X1) - G(X0))) < 1e-5
f.save("04B-08")

# ---- 04C algebra
f = Fig(); matrix, matrix_b = 44, 22; x, y = 22, 14
f.rect(x, y, matrix, matrix, "g"); f.rect(x + matrix, y, matrix_b, matrix, "h1"); f.rect(x, y + matrix, matrix, matrix_b, "h1"); f.rect(x + matrix, y + matrix, matrix_b, matrix_b, "gg"); f.text(x + matrix / 2, y + matrix / 2 + 3, "*a*^2", 9); f.text(x + matrix + matrix_b / 2, y + matrix / 2 + 3, "*ab*", 8, bg=True); f.text(x + matrix / 2, y + matrix + matrix_b / 2 + 3, "*ab*", 8, bg=True); f.text(x + matrix + matrix_b / 2, y + matrix + matrix_b / 2 + 3, "*b*^2", 8); f.text(x + matrix / 2, y - 3, "*a*", 8.5); f.text(x + matrix + matrix_b / 2, y - 3, "*b*", 8.5); f.text(x + 33, 91, "(*a* + *b*)^2", 8.5)
matrix, matrix_b = 60, 22; x, y = 112, 14
f.poly([(x, y), (x + matrix, y), (x + matrix, y + matrix - matrix_b), (x + matrix - matrix_b, y + matrix - matrix_b), (x + matrix - matrix_b, y + matrix), (x, y + matrix)], .9, 0, "g", True); f.rect(x + matrix - matrix_b, y + matrix - matrix_b, matrix_b, matrix_b, "w", .7, 1); f.line(x, y + matrix - matrix_b, x + matrix - matrix_b, y + matrix - matrix_b, .7, 1); f.text(x + matrix - matrix_b / 2, y + matrix - matrix_b / 2 + 3, "*b*^2", 8); f.text(x + matrix / 2, y - 3, "*a*", 8.5); f.text(x - 6, y + matrix / 2 + 3, "*a*", 8.5); f.text(x + 20, y + matrix - 8, "2", 8)
f.text(x + 30, y + 22, "1", 8); f.arrow(178, 38, 190, 38, 1); k = .62; f.rect(194, 14 + 10, 60 * k, 38 * k, "g"); f.rect(194 + 60 * k, 24, 22 * k, 38 * k, "g"); f.text(194 + 30 * k, 39, "1", 8); f.text(194 + 71 * k, 39, "2", 8); f.text(194 + 41 * k, 20, "*a* + *b*", 8.2); f.text(194 + 41 * k, 24 + 38 * k + 10, "height *a* − *b*", 7.5); f.text(174, 91, "*a*^2 − *b*^2 = (*a* + *b*)(*a* − *b*)", 8.5); f.save("04C-01")

f = Fig()
for n_ in range(7):
    for k in range(n_ + 1):
        x, y = 88 + 19 * (k - n_ / 2), 11 + 12.4 * n_
        if (n_, k) in ((4, 1), (4, 2), (5, 2)):
            f.circle(x, y - 2.6, 6.2, "gg" if n_ == 5 else "g", .7)
        f.text(x, y, str(comb(n_, k)), 8)
    f.text(1, 11 + 12.4 * n_, f"*n* = {n_}", 7.2, "s")
f.text(172, 22, "each number is the sum\nof the two above it:\n4 + 6 = 10", 7.5, "s"); f.text(172, 58, "row 4 gives\n(*x* + *y*)^4 = *x*^4 + 4*x*^3*y*\n+ 6*x*^2*y*^2 + 4*xy*^3 + *y*^4", 7.5, "s"); f.save("04C-02")

f = Fig()
a = zero(f.axes(20, 12, 104, 66, (-2, 4), (-2, 5), "", "", (-2, 0, 1, 2, 4), (0, 2, 4))); a.curve(lambda x: x + 1); a.dots([(1, 2)], 2.8, "w"); a.text(1.25, 1.55, "hole at *x* = 1", "s", 7.5); f.text(72, 7, "(*x*^2 − 1)/(*x* − 1)", 7.8)
a = zero(f.axes(150, 12, 104, 66, (-2, 6), (-4, 9), "", "", (-2, 0, 2, 4, 6), (0, 4, 8)))
def r_04c_03(x: float):
    return (x * x - x - 1) / (x - 2)
r_value = r_04c_03; a.curve(r_value, -2, 1.95); a.curve(r_value, 2.05, 6); a.curve(lambda x: x + 1, dash=1, w=.7); a.vline(2, 1); a.text(2.3, -2.6, "pole at *x* = 2", "s", 7.5); a.text(5.9, 3.2, "asymptote\n*x* + 1", "e", 7.5); f.text(202, 7, "(*x*^2 − *x* − 1)/(*x* − 2)", 7.8); assert abs(r_value(5) - (5 + 1 + 1 / 3)) < 1e-12; f.save("04C-03")

f = Fig(); a = f.axes(34, 9, 150, 63, (0, 2), (0, 2.7), "*x*", "value", (0, .5, 1, 1.5, 2), (0, 1, 2))
def T(x: float):
    return (3 * x + 5) / ((x + 1) * (x + 2))
a.curve(T, w=1.5); a.curve(lambda x: 2 / (x + 1), dash=1); a.curve(lambda x: 1 / (x + 2), dash=2)
assert all(abs(T(x) - 2 / (x + 1) - 1 / (x + 2)) < 1e-12 for x in (0, .7, 3)); a.text(2.04, T(2) + .02, "sum of both", "s", 7.8, bold=True)
a.text(2.04, 2 / 3 - .16, "2/(*x* + 1)", "s", 7.8); a.text(2.04, .15, "1/(*x* + 2)", "s", 7.8); f.save("04C-04")

f = Fig()
def x_04c_05(v: float):
    return 14 + 16 * v
paper_x = x_04c_05
f.line(paper_x(0), 34, paper_x(6.3), 34, .6); f.line(paper_x(1), 34, paper_x(5), 34, 3); f.dot(paper_x(3), 34, 2.6)
for v, s in ((1, "*a* − *r*"), (3, "*a*"), (5, "*a* + *r*")):
    f.text(paper_x(v), 50, s, 8)
for v in (1, 5):
    f.circle(paper_x(v), 34, 3, "w", 1)
f.arrow(paper_x(1), 22, paper_x(3), 22, .7, both=True, s=3); f.arrow(paper_x(3), 22, paper_x(5), 22, .7, both=True, s=3); f.text(paper_x(2), 18, "*r*", 8.5); f.text(paper_x(4), 18, "*r*", 8.5); f.text(paper_x(3), 70, "all points closer to *a* than *r*", 7.2, ital=True); f.text(paper_x(3), 82, "|*x* − *a*| < *r*", 8.5)
a = f.axes(150, 8, 102, 50, (-4, 5), (-8, 9), "", "", (), (), grid=False)
def g_04c_05(x: float):
    return (x + 2) * (x - 3)
g = g_04c_05; a.fill([(x, g(x)) for x in span(-2, 3, 80)], 0, "gg"); a.curve(g); a.hline(0, 0, .6); a.dots([(-2, 0), (3, 0)], 2.6, "w")
for x, s in ((-3.2, "+"), (.5, "−"), (4.1, "+")):
    f.text(a.X(x), 69, s, 11)
for x in (-2, 3):
    f.line(a.X(x), a.Y(0) + 3, a.X(x), 72, .6, 1); f.text(a.X(x), 81, str(x).replace("-", "−"), 7.8)
f.text(201, 91, "(*x* + 2)(*x* − 3) < 0 between the roots", 7.2, ital=True); f.save("04C-05")

f = Fig()
def x_04c_06(d: float):
    return 30 + 3.35 * (d + 20)
paper_x = x_04c_06
f.line(paper_x(-20), 46, paper_x(40), 46, 1.2); f.text(131, 9, "power ratio *P*_2/*P*_1 = 10^{dB/10}", 7.8, bold=True); f.text(131, 89, "voltage ratio *V*_2/*V*_1 = 10^{dB/20}", 7.8, bold=True)
for d in range(-20, 41, 10):
    p, v = 10 ** (d / 10), 10 ** (d / 20); f.text(paper_x(d), 34, f"{p:g}".replace("10000", "10^4"), 7.8); f.text(paper_x(d), 64, f"{v:.3g}", 7.8); f.box(paper_x(d) - 11, 41.5, 22, 9, f"{d} dB".replace("-", "−"), "w", 7, 0)
for d, up in ((3, True), (6, False)):
    f.line(paper_x(d), 46, paper_x(d), 26 if up else 72, .8, 2); f.dot(paper_x(d), 46, 1.9); f.text(paper_x(d), 23 if up else 79, "3 dB: ×2" if up else "6 dB: ×2", 7.4)
assert abs(10 ** .3 - 2) < .005 and abs(10 ** .3 - 10 ** (6 / 20)) < 1e-12
f.save("04C-06")

f = Fig()
for k, (s, w, L) in enumerate((("*D* ≠ 0", "one solution", ((.8, .6), (-.7, 3.4))), ("*D* = 0", "none: parallel", ((.6, .5), (.6, 2.0))), ("*D* = 0", "infinitely many: same line", ((.6, 1.1), (.6, 1.1))))):
    a = f.axes(10 + 86 * k, 14, 72, 54, (0, 4), (0, 4), "", "", (), (), grid=False); f.text(46 + 86 * k, 9, s, 8); f.text(46 + 86 * k, 84, w, 7.4, ital=True)
    for (m, b), d in zip(L, (0, 1)):
        a.curve(lambda x, *, b=b, m=m: m * x + b, w=1.2 if k < 2 else 3, dash=d if k < 2 else 0)
    if k == 0:
        x = (3.4 - .6) / 1.5; a.dots([(x, .8 * x + .6)], 2.5); a.text(x, .8 * x + 1.25, "(*x*, *y*)", "m", 7.8)
f.save("04C-07")

f = Fig(); matrix, matrix_b = 42, 14; x, y = 18, 16
f.rect(x, y, matrix, matrix, "g"); f.rect(x + matrix, y, matrix_b, matrix, "h1"); f.rect(x, y + matrix, matrix, matrix_b, "h1"); f.rect(x + matrix, y + matrix, matrix_b, matrix_b, "w", .9, 1); f.text(x + matrix / 2, y + matrix / 2 + 3, "*x*^2", 9); f.text(x + matrix / 2, y - 4, "*x*", 8.5); f.text(x + matrix + matrix_b / 2, y - 4, "*b*/2", 8); f.text(x + matrix + matrix_b + 5, y + matrix / 2 + 3, "area *b*/2 · *x*, twice", 7.4, "s"); f.arrow(x + matrix + matrix_b + 14, y + matrix + 10, x + matrix + matrix_b - 4, y + matrix + 8, .7, s=3.5); f.text(x + matrix + matrix_b + 17, y + matrix + 13, "add (*b*/2)^2", 7.4, "s")
a = f.axes(170, 10, 84, 62, (-4.6, 1.6), (-3, 5), "", "", (), (), grid=False)
def g_04c_08(x: float):
    return x * x + 3 * x + .5
g = g_04c_08; r = sqrt(9 / 4 - .5); a.curve(g, w=1.3); a.hline(0, 0, .6); a.vline(-1.5, 2, .7); a.dots([(-1.5 - r, 0), (-1.5 + r, 0)], 2.2)
assert abs(g(-1.5 + r)) < 1e-12
f.arrow(a.X(-1.5), a.Y(1.0), a.X(-1.5 + r), a.Y(1.0), .7, both=True, s=2.6); f.arrow(a.X(-1.5), a.Y(1.0), a.X(-1.5 - r), a.Y(1.0), .7, both=True, s=2.6); a.text(-1.5, 2.4, "same distance", "m", 7.2, bg=True); f.text(a.X(-1.5), 82, "−*b*/2", 8); f.text(a.X(-1.5) , 91, "middle of both roots", 7.2, ital=True); f.save("04C-08")
