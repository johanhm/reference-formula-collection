"""Draw sequence, series and approximation figures (08A, 08B) from the card formulas."""
from collections.abc import Callable, Sequence
from math import atan, exp, expm1, factorial, log, log1p, pi, sin, sqrt

from figkit import Fig, Point, span

# ---- 08A sequences and series
f = Fig()
a = f.graph((0, 20), (0, 2), "*n*", "*a*_n", (0, 5, 10, 15, 20), (0, 1, 2), grid=False)
L, eps = 1, .2; seq = [(k, 1 + (-.8) ** k) for k in range(1, 21)]; N = next(k for k in range(1, 99) if all(.8 ** j < eps for j in range(k, 99))); assert N == 8
f.rect(a.x, a.Y(L + eps), a.w, a.Y(L - eps) - a.Y(L + eps), "g", 0); a.hline(L, 0, .5); a.dots(seq, 2); a.vline(N, 1, .7, 0, 1.55)
a.text(8.3, 1.62, "from *N* = 8 on every term is", "s", 7.5); a.text(8.3, 1.40, "inside the band *L* ± ε", "s", 7.5); a.text(20, .55, "*L* = 1, ε = 0.2", "e", 7.5); f.save("08A-01")

f = Fig()
n, d = 6, 11.5; x0, y0 = 22, 14
for i in range(n):
    for j in range(n + 1):
        full = j <= i; f.circle(x0 + d * j, y0 + d * i, 3.9, "k" if full else "w", .8)
f.poly([(x0 - 5.8, y0 - 5.8)] + [p for i in range(n) for p in ((x0 + d * i + 5.8, y0 - 5.8 + d * i), (x0 + d * i + 5.8, y0 + 5.8 + d * i))] + [(x0 - 5.8, y0 + d * (n - 1) + 5.8)], .6, 1, None, True)
f.text(x0 + 3 * d, 91, "*n* + 1 = 7 columns", 7.5); f.text(10, y0 + 2.5 * d, "*n* = 6 rows", 7.5, rot=-90)
f.text(122, 22, "black: 1 + 2 + 3 + 4 + 5 + 6 = 21", 7.5, "s"); f.text(122, 38, "black and white: 6 · 7 = 42", 7.5, "s"); f.text(122, 54, "so the sum is half: *n*(*n* + 1)/2", 7.5, "s", bold=False); f.text(122, 76, "average term × number of terms", 7.5, "s", ital=True); assert sum(range(1, 7)) == 21
f.save("08A-02")

f = Fig()
x, y, w, h = 14, 8, 68, 68; labs = ("1/2", "1/4", "1/8", "1/16", "", "", "", "")
f.rect(x, y, w, h, "w", 1)
for k in range(8):
    if k % 2 == 0:
        f.rect(x, y, w / 2, h, ("g", "l")[k // 2 % 2], .8); cx, cy = x + w / 4, y + h / 2; x += w / 2; w /= 2
    else:
        f.rect(x, y + h / 2, w, h / 2, ("l", "g")[k // 2 % 2], .8); cx, cy = x + w / 2, y + 3 * h / 4; h /= 2
    if labs[k]:
        f.text(cx, cy + 2.6, labs[k], 7.5 if k < 3 else 6.5)
f.text(48, 88, "½ + ¼ + ⅛ + … = 1", 7.5)
a = f.axes(126, 9, 126, 62, (0, 10), (0, 3), "number of terms *n*", "*S*_n", (0, 5, 10), (0, 1, 2, 3))
def s_08a_03(r: float, k: int):
    return sum(r ** j for j in range(k))
scale = s_08a_03
for r, dash, s, xx, yy in ((.5, 0, "*r* = 0.5: limit 2", 10, 1.55), (-.5, 1, "*r* = −0.5: limit 0.67", 10, .18), (1.1, 2, "*r* = 1.1", 3.4, 2.62)):
    pts = [(k, scale(r, k)) for k in range(1, 11) if scale(r, k) <= 3.5]; a.data(pts, 1, dash); a.dots([p for p in pts if p[1] <= 3], 1.6, "k" if r != 1.1 else "w"); a.text(xx, yy, s, "e" if xx == 10 else "s", 7.2)
assert abs(scale(-.5, 60) - 2 / 3) < 1e-12; f.save("08A-03")

f = Fig()
a = f.graph((1, 10000), (0, 10), "number of terms *n*", "sum *S*_n", (1, 10, 100, 1000, (10000, "10 000")), (0, 2, 4, 6, 8, 10), logx=True)
for p, dash in ((.5, 2), (1, 0), (2, 1)):
    s, pts, nxt = 0, list[Point](), 1
    for k in range(1, 10001):
        s += k ** -p
        if k >= nxt or k == 10000:
            pts.append((k, s)); nxt = k * 1.12
        if s > 11:
            break
    a.data(pts, 1.25, dash)
a.text(16, 8.2, "*p* = ½", "e", 7.5); a.text(260, 4.3, "*p* = 1: ln *n* + 0.577, no limit", "s", 7.5); a.text(9000, 2.4, "*p* = 2: limit π^2/6 = 1.645", "e", 7.5); f.save("08A-04")

f = Fig()
a = f.graph((0, 7), (0, 1.1), "*x*", "", (0, 1, 2, 3, 4, 5, 6, 7), (0, .5, 1), grid=False)
for k in range(1, 8):
    f.rect(a.X(k - 1), a.Y(1 / k ** 2), a.X(1) - a.X(0), a.Y(0) - a.Y(1 / k ** 2), "g" if k > 1 else "l", .8)
a.curve(lambda x: 1 / x ** 2, .95, 7, 1.5); a.text(2.0, .8, "curve *f*(*x*) = 1/*x*^2 over the bars 1/*k*^2:", "s", 7.5); a.text(2.0, .64, "gray bars 1/4 + 1/9 + 1/16 + …", "s", 7.5); a.text(2.0, .48, "< area from 1 to ∞ = 1", "s", 7.5); a.text(.5, .5, "1", "m", 7.5); f.save("08A-05")

f = Fig()
a = f.axes(34, 9, 128, 63, (1, 12), (0, 1.6), "*n*", "|*a*_{n+1}/*a*_n|", (1, 3, 5, 7, 9, 11), (0, .5, 1, 1.5), grid=False)
f.rect(a.x, a.y, a.w, a.Y(1) - a.y, "l", 0); a.hline(1, 0, .7); a.text(1.3, 1.42, "above 1: diverges", "s", 7.5, ital=True)
ratio_examples: tuple[tuple[Callable[[float], float], str, str], ...] = (
    (lambda k: 1.4 * k / (k + 1), "w", "1.4^n/*n*: diverges"),
    (lambda k: (k / (k + 1)) ** 2, "k", "1/*n*^2: → 1, no answer"),
    (lambda k: (k + 1) / (2 * k), "w", "*n*/2^n: converges"),
    (lambda k: 2 / (k + 1), "k", "2^n/*n*!: converges"),
)
for fn, m, s in ratio_examples:
    pts = [(k, fn(k)) for k in range(1, 13)]; a.data(pts, .6, 0 if m == "k" else 1); a.dots(pts, 1.7, m); f.text(168, a.Y(pts[-1][1]) + 2.6, s, 7.5, "s")
f.save("08A-06")

f = Fig()
a = f.graph((0, 12), (.4, 1.1), "number of terms *n*", "sum *S*_n", (0, 2, 4, 6, 8, 10, 12), (.5, .75, 1), grid=False)
scale = [sum((-1) ** (j - 1) / j for j in range(1, k + 1)) for k in range(1, 13)]; pts = list(enumerate(scale, 1)); a.hline(log(2), 1); a.data(pts, .9); a.dots(pts, 1.9)
assert all(abs(s - log(2)) <= 1 / (k + 1) for k, s in pts)
a.text(.2, .72, "ln 2", "s", 7.5); f.arrow(a.X(2), a.Y(log(2)), a.X(2), a.Y(.5), .8, both=True, s=3.5); a.text(2.3, .46, "error of *S*_2 is less than the next term 1/3", "s", 7.5); a.text(4.4, 1.02, "each sum jumps over the limit,\nby less and less", "s", 7.5); f.save("08A-07")

f = Fig()
cx, cy, r = 58, 40, 26
f.rect(8, 2, 100, 76, None, .4); f.circle(cx, cy, r, "g", 1); f.line(8, cy, 108, cy, .5); f.line(cx, 2, cx, 78, .5)
for sg in (1, -1):
    f.line(cx - 3, cy + sg * r - 3, cx + 3, cy + sg * r + 3, 1.2); f.line(cx - 3, cy + sg * r + 3, cx + 3, cy + sg * r - 3, 1.2)
f.text(cx + 6, cy - r - 2, "pole i", 7.5, "s"); f.text(cx + 6, cy + r + 7, "pole −i", 7.5, "s"); f.arrow(cx, cy, cx + r * .82, cy + r * .572, .9, s=4); f.text(cx + 9, cy + 15, "*R*", 8); f.dot(cx, cy, 2); f.rect(cx - 17, cy - 15, 34, 8.5, "#ddd", 0); f.text(cx, cy - 8.5, "converges", 7); f.text(58, 88, "complex plane *z*", 7.5)
a = f.axes(140, 12, 112, 58, (-1.6, 1.6), (-.2, 1.6), "*x*", "", (-1, 0, 1), (0, 1), grid=False); f.text(196, 7, "sums up to *x*^8 (dashed) and *x*^{10} (dotted)", 7)
a.curve(lambda x: 1 / (1 + x * x), w=1.6)
def T(x: float, m: int):
    return sum((-1) ** k * x ** (2 * k) for k in range(m + 1))
a.curve(lambda x: T(x, 4), dash=1, w=1); a.curve(lambda x: T(x, 5), dash=2, w=1); a.vline(1, 0, .4); a.vline(-1, 0, .4); a.text(0, .5, "1/(1 + *x*^2)", "m", 7.5); f.save("08A-08")

# ---- 08B approximations
f = Fig()
a = f.graph((0, 2.4), (0, 1.6), "*x*", "", (0, (.5, "*a* = 0.5"), 1, (1.5, "1.5"), 2), (0, .5, 1, 1.5), grid=False)
def g(x: float):
    return 3 * x * exp(-x)
c = .5; g0, g1, g2 = g(c), 3 * (1 - c) * exp(-c), 3 * (c - 2) * exp(-c)
def T1(x: float):
    return g0 + g1 * (x - c)
def T2(x: float):
    return T1(x) + g2 * (x - c) ** 2 / 2
a.curve(g, w=1.7); a.hline(g0, 2, 1); a.curve(T1, dash=3, w=1); a.curve(T2, dash=1, w=1.1); a.dots([(c, g0)], 2.4)
a.text(2.38, .96, "*T*_0: value", "e", 7.5); a.text(1.3, 1.5, "*T*_1: and slope", "s", 7.5); a.text(1.72, .28, "*T*_2: and bend", "s", 7.5); a.text(2.38, .47, "*f*", "e", 8.5)
f.arrow(a.X(1.5), a.Y(g(1.5)), a.X(1.5), a.Y(T2(1.5)), .8, both=True, s=3.5); a.text(1.55, .62, "error *R*_2", "s", 7.5); f.save("08B-01")

def poly(co: Sequence[float]) -> Callable[[float], float]:
    return (lambda x: sum(k * x ** i for i, k in enumerate(co)))
f = Fig()
a = f.graph((-3, 3), (-1.5, 8), "*x*", "", (-3, -2, -1, 0, 1, 2), (0, 2, 4, 6, 8))
a.hline(0, 0, .5); a.curve(exp, None, 2.07, w=1.7)
for m, dash in ((1, 1), (2, 2), (4, 3)):
    p = poly([1 / factorial(i) for i in range(m + 1)]); a.curve(p, None, 2.1, dash=dash, w=1); a.text(2.16, p(2.1) - .3, f"degree {m}", "s", 7.5)
a.text(1.72, 7.0, "*e*^x", "e", 8.5)
assert abs(sum(1 / factorial(i) for i in range(5)) - 2.7083) < 1e-4; f.save("08B-02")

f = Fig()
a = f.graph((0, 3 * pi), (-2, 2), "*x* [rad]", "", (0, (pi, "π"), (2 * pi, "2π"), (3 * pi, "3π")), (-2, -1, 0, 1, 2))
a.hline(0, 0, .5); a.curve(sin, w=1.8)
for i, m in enumerate((1, 3, 5, 7, 9, 13)):
    def p_08b_03(x: float, m: int = m):
        return sum((-1) ** (j // 2) * x ** j / factorial(j) for j in range(1, m + 1, 2))
    p = p_08b_03; a.curve(p, w=.9, dash=1, count=600)
    xs = next(x for x in span(.5, 9.4, 4000) if abs(p(x)) >= 2); s = 1 if p(xs) > 0 else -1; a.text(xs + .1, 1.66 if s > 0 else -1.85, str(m), "s", 7.5, bold=True)
a.text(8.35, 1.3, "sin *x*", "s", 7.5); assert abs((.245 - sin(.245)) / sin(.245) - .01) < 1e-4; f.save("08B-03")

f = Fig()
a = f.graph((-1, 2), (-2.5, 2), "*x*", "", (-1, 0, 1, 2), (-2, -1, 0, 1, 2), grid=False)
f.rect(a.X(1), a.y, a.X(2) - a.X(1), a.h, "l", 0); a.hline(0, 0, .5); a.data([(x, log1p(x)) for x in span(-.93, 2, 300)], 1.8)
for m, dash in ((1, 3), (2, 1), (10, 2)):
    a.curve(lambda x, *, m=m: sum((-1) ** (k + 1) * x ** k / k for k in range(1, m + 1)), dash=dash, w=1)
a.text(1.98, .5, "ln(1 + *x*)", "e", 7.5); a.text(1.55, 1.72, "degree 1", "e", 7.5); a.text(1.9, -.45, "2", "e", 7.5); a.text(1.55, -1.6, "degree 10", "s", 7.5); a.text(.95, -2.2, "|*x*| < 1: more terms help", "e", 7.5); f.save("08B-04")

f = Fig()
a = f.axes(34, 9, 180, 63, (-.3, .3), (-12, 3), "*x*", "error [%]", ((-.3, "−0.3"), (-.2, "−0.2"), (-.1, "−0.1"), (0, "0"), (.1, "0.1"), (.2, "0.2"), (.3, "0.3")), (-10, -5, 0))
for al, dash, s in ((2, 0, "α = 2"), (-1, 1, "α = −1"), (-.5, 3, "α = −½"), (.5, 2, "α = ½")):
    def e(x: float, *, al: float = al):
        return 100 * ((1 + al * x) / (1 + x) ** al - 1)
    a.curve(e, dash=dash); f.text(218, a.Y(e(.3)) + 2.6, s, 7.5, "s"); assert max(abs(e(.1)), abs(e(-.1))) < 1.3
a.text(0, -11.2, "error ≈ −½ α(α − 1) *x*^2", "m", 7.5); f.save("08B-05")

f = Fig()
a = f.graph((0, 1.6), (0, 1.4), "*x*", "", (0, .5, 1, 1.5), (0, .5, (pi / 4, "π/4"), 1), grid=False)
f.rect(a.X(1), a.y, a.X(1.6) - a.X(1), a.h, "l", 0); a.curve(atan, w=1.8)
for m, dash in ((3, 2), (9, 1), (19, 3)):
    a.curve(lambda x, *, m=m: sum((-1) ** (k // 2) * x ** k / k for k in range(1, m + 1, 2)), dash=dash, w=1)
f.line(a.X(0), a.Y(pi / 4), a.X(1), a.Y(pi / 4), .5, 2); a.dots([(1, pi / 4)], 2); a.text(1.58, 1.07, "arctan *x*", "e", 7.5); a.text(1.58, .14, "degree 3", "e", 7.5); a.text(1.19, 1.22, "9", "e", 7.5); a.text(1.12, .1, "19", "e", 7.5); a.text(.05, 1.2, "1 − ⅓ + ⅕ − … = π/4", "s", 7.5); f.save("08B-06")

f = Fig()
a = f.graph((1e-3, 1), (1e-11, 1), "ε", "|error|", ((1e-3, "10^{−3}"), (1e-2, "10^{−2}"), (.1, "0.1"), (1, "1")), ((1, "1"), (1e-3, "10^{−3}"), (1e-6, "10^{−6}"), (1e-9, "10^{−9}")), logx=True, logy=True)
def ex(e: float):
    return e / (sqrt(1 + e) + 1)  # sqrt(1 + e) - 1 without cancellation
def r3(e: float):
    return e ** 3 * (.0625 - .0390625 * e + .02734375 * e * e - .0205078125 * e ** 3) if e < .02 else sqrt(1 + e) - (1 + e / 2 - e * e / 8)
a.curve(ex); a.curve(lambda e: e / 2 - ex(e), dash=1); a.curve(r3, dash=2)
a.text(.0125, 3.5e-2, "1:  *O*(ε)", "e", 7.5); a.text(.0125, 1.5e-4, "1 + ε/2:  *O*(ε^2)", "e", 7.5); a.text(.012, 4e-10, "1 + ε/2 − ε^2/8:  *O*(ε^3)", "s", 7.5); f.save("08B-07")

f = Fig()
a = f.graph((1e-16, 1), (1e-20, 10), "*x*", "relative error", ((1e-16, "10^{−16}"), (1e-12, "10^{−12}"), (1e-8, "10^{−8}"), (1e-4, "10^{−4}"), (1, "1")), ((1, "1"), (1e-6, "10^{−6}"), (1e-12, "10^{−12}"), (1e-18, "10^{−18}")), logx=True, logy=True)
a.data([(10 ** t, max(abs((exp(10 ** t) - 1) / expm1(10 ** t) - 1), 1.2e-17)) for t in span(-16, 0, 260)], .8); a.curve(lambda x: abs(x * x / 6) if x < 1e-3 else abs(x + x * x / 2 - expm1(x)) / expm1(x), 3e-8, 1, dash=1)
a.hline(1.1e-16, 2, .9); a.text(1.5e-12, 6e-2, "*e*^x − 1 as written: digits lost", "s", 7.5); a.text(6e-3, 6e-5, "series *x* + *x*^2/2 (dashed)", "e", 7.5); a.text(2e-16, 6e-20, "expm1(*x*): rounding limit (dotted)", "s", 7.5); f.save("08B-08")
