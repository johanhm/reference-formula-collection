"""Draw the special functions of sheets 60A and 60B with one engineering use each (values from scipy.special)."""

from __future__ import annotations

import random
from collections.abc import Callable, Iterable
from math import (
    cos,
    cosh,
    e,
    erf,
    erfc,
    exp,
    factorial,
    gamma,
    pi,
    sin,
    sinh,
    sqrt,
    tanh,
)
from typing import TypedDict

from figkit import Axes, Fig, Point, Tick, span
from scipy import special as sp


class AxisOptions(TypedDict, total=False):
    grid: bool
    logx: bool
    logy: bool
    size: float


AxisArguments = tuple[Point, Point, str, str, Iterable[Tick], Iterable[Tick]]
AxisSpec = tuple[AxisArguments, AxisOptions]


def pair(left: AxisSpec, right: AxisSpec, lw: float = 104, rw: float = 92) -> tuple[Fig, Axes, Axes]:
    """Two axes side by side on one card: function and use."""
    f = Fig()
    return f, f.axes(30, 12, lw, 60, *left[0], **left[1]), f.axes(262 - 10 - rw, 12, rw, 60, *right[0], **right[1])


def heads(f: Fig, a: Axes, b: Axes, l: str ="", r: str =""):
    f.text(a.x + a.w / 2, 8, l, 7.5, bold=True); f.text(b.x + b.w / 2, 8, r, 7.5, bold=True)


# ---- 60A
f, a, b = pair((((-2, 2), (-2, 4), "*x*", "", (-2, -1, 0, 1, 2), (-2, 0, 2, 4)), {}), (((-1.25, 1.25), (0, 2), "", "", (-1, 0, 1), ()), {"grid": False}))
a.curve(cosh); a.curve(sinh, dash=1); a.curve(tanh, dash=2); a.text(-1.0, 2.2, "cosh", "m", 7.5); a.text(1.2, .1, "tanh", "s", 7.5); a.text(-.86, -1.75, "sinh", "s", 7.5)
b.f.line(b.X(-1.1), b.Y(0), b.X(-1.1), b.Y(cosh(1.1)), 2.4); b.f.line(b.X(1.1), b.Y(0), b.X(1.1), b.Y(cosh(1.1)), 2.4); b.curve(cosh, -1.1, 1.1); f.arrow(b.X(0), b.Y(0), b.X(0), b.Y(1), .8, both=True, s=4); b.text(.07, .42, "*a*", size=8); f.text(206, 90, "*x*/*a*", 7.3)
b.text(0, 1.62, "*y* = *a* cosh(*x*/*a*)", "m", 7.5); heads(f, a, b, "function", "hanging cable"); f.save("60A-01")

f = Fig()
a = f.graph((-3, 5), (-6, 25), "*x*", "*Γ*(*x*)", (-3, -2, -1, 0, 1, 2, 3, 4, 5), (0, 10, 20), grid=False)
a.hline(0, 0, .5)
for lo, hi in ((-2.999, -2.001), (-1.999, -1.001), (-.999, -.001), (.001, 5)):
    a.data([(x, float(sp.gamma(x))) for x in span(lo, hi, 400)])
for k in (-2, -1, 0):
    a.vline(k, 1, .5)
a.dots([(k + 1, factorial(k)) for k in range(5)], 2.2)
for k in range(2, 5):
    a.text(k + .9, factorial(k) + 1.2, f"{k:d}! = {factorial(k):d}", "e", 7.5)
a.dots([(.5, gamma(.5))], 2.2, "w"); a.text(.35, 8, "*Γ*(½) = √π", "s", 7.5); f.arrow(a.X(.62), a.Y(7.2), a.X(.52), a.Y(gamma(.5)) - 3, .6, s=3.5); assert abs(1 - sqrt(16 * pi) * (8 / e) ** 8 / factorial(8) - .0104) < .0005
f.save("60A-02")

f, a, b = pair((((-2.5, 2.5), (-1.1, 2.1), "*x*", "", (-2, 0, 2), (-1, 0, 1, 2)), {}), (((0, 8), (0, 1.05), "depth", "", (0, 4, 8), (0, .5, 1)), {}))
a.curve(erf); a.curve(erfc, dash=1); a.text(2.4, .6, "erf", "e", 7.5); a.text(-2.4, 1.6, "erfc", "s", 7.5)
for i, t in enumerate((1, 4, 16)):
    def evaluate_60a_03(x: float, *, t: float = t):
        return erfc(x / (2 * sqrt(t)))
    b.curve(evaluate_60a_03, w=1.2, dash=(2, 1, 0)[i])
b.text(3.4, .72, "erfc(*x* / 2√*Dt*)", size=7.5); b.text(.25, .1, "*t* = 1", size=7); b.text(6.0, .42, "16", size=7); b.text(2.9, .4, "4", size=7); heads(f, a, b, "function", "diffusion into a wall"); f.save("60A-03")

f = Fig()
a = f.axes(30, 12, 220, 52, (-5, 5), (-.3, 1.08), "", "", tuple(range(-5, 6)), (0, .5, 1))
def S(x: float):
    return 1.0 if abs(x) < 1e-9 else sin(pi * x) / (pi * x)
a.curve(S, count=400); a.curve(lambda x: S(x) ** 2, w=1, dash=1, count=400); a.text(.75, .75, "sinc(*x*) solid, sinc²(*x*) dashed", size=7.5)
for i in range(440):
    x = -5 + (i + .5) / 44; v = min(1, abs(S(x)))
    if v > .03: f.rect(a.X(x), 78, .55, 9, "#" + f"{int(255 * (1 - v)):02x}" * 3, 0)
f.text(26, 85, "slit", 7.3, "e"); peak = max(S(x) ** 2 for x in span(1, 2, 2000)); assert abs(peak - .0472) < .0002
f.save("60A-04")

f, a, b = pair((((-1, 1), (-1.05, 1.05), "*x*", "", (-1, 0, 1), (-1, 0, 1)), {}), (((0, 1), (0, 1), "", "", (), ()), {"grid": False}))
for n, d in ((1, 2), (2, 1), (3, 0)):
    def evaluate_60a_05(x: float, *, n: int = n):
        return float(sp.eval_legendre(n, x))
    a.curve(evaluate_60a_05, dash=d)
a.text(-.74, .66, "*P*_2", size=8); a.text(-.4, .62, "*P*_3", "m", 8); a.text(.3, .5, "*P*_1", "m", 8)
for k, n in enumerate((1, 2, 3)):
    cx, cy, r_value = 164 + 38 * k, 44, 25
    pts = [(abs(float(sp.eval_legendre(n, cos(t)))), t) for t in span(0, 2 * pi, 240)]
    f.poly([(cx + r_value * r * sin(t), cy - r_value * r * cos(t)) for r, t in pts], 1.1, 0, "g", True); f.text(cx, 84, f"*n* = {n:d}", 7.5)
heads(f, a, b, "function", "field pattern"); f.b = [s for s in f.b if 'M160 12V72H252' not in s]; f.save("60A-05")

f, a, b = pair((((-1.08, 1.08), (-1.6, 1.6), "*x*", "", (-1, 0, 1), (-1, 0, 1)), {}), (((-1.1, 1.1), (0, 1.43), "*x*", "", (-1, 0, 1), ()), {"grid": False}))
def T(n: float) -> Callable[[float], float]:
    return lambda x: float(sp.eval_chebyt(n, x))
a.curve(T(2), dash=2); a.curve(T(3), dash=1); a.curve(T(6), count=400); a.text(0, 1.2, "*T*_2 dotted, *T*_3 dashed, *T*_6", "m", 7.3)
b.f.poly([(b.X(cos(t)), b.Y(sin(t))) for t in span(0, pi, 60)], .9)
for k in range(1, 7):
    t = (2 * k - 1) * pi / 12; b.f.line(b.X(0), b.Y(0), b.X(cos(t)), b.Y(sin(t)), .4, 2); b.f.line(b.X(cos(t)), b.Y(sin(t)), b.X(cos(t)), b.Y(0), .7, 1); b.dots([(cos(t), sin(t))], 1.8, "w"); b.dots([(cos(t), 0)], 2.2); assert abs(T(6)(cos(t))) < 1e-12
b.text(0, 1.17, "zeros of *T*_6", "m", 7.5); heads(f, a, b, "function", "sample points"); f.save("60A-06")

f = Fig()
a = f.graph((0, 120), (-1.7, 1.7), "sample", "signal", (0, 30, 60, 90, 120), (-1, 0, 1), grid=False)
r = random.Random(3); clean = [(.95 if 30 <= k < 72 else -.75) for k in range(121)]; noisy = [v + r.gauss(0, .3) for v in clean]
ker = [exp(-k * k / 18) for k in range(-9, 10)]
out: list[Point] = []
for k in range(121):
    w = [(q, noisy[k + j]) for j, q in zip(range(-9, 10), ker) if 0 <= k + j <= 120]; out.append((k, sum(q * v for q, v in w) / sum(q for q, _ in w)))
a.dots([(k, max(-1.65, min(1.65, v))) for k, v in enumerate(noisy)], 1.1); a.data(out, 1.7)
a.data([(12 + j, .35 + .75 * q) for j, q in zip(range(-9, 10), ker)], 1, 1); a.text(12, 1.25, "kernel", "m", 7.5); a.text(98, .75, "dots: samples\nline: average", "m", 7.5); f.save("60A-07")

f, a, b = pair((((-6, 6), (0, 1.08), "*x*", "", (-6, -3, 0, 3, 6), (0, .5, 1)), {}), (((0, 12), (0, 1.15), "time", "", (), ((1, "*K*"),)), {"grid": False}))
def s_60a_08(x: float):
    return 1 / (1 + exp(-x))
s = s_60a_08; a.curve(s)
def evaluate_60a_08(x: float):
    return s(x) * (1 - s(x))
a.curve(evaluate_60a_08, dash=1); a.text(1.4, .62, "*s*(*x*)", "s", 7.5); a.text(2.0, .24, "*s*′(*x*)", "s", 7.5)
def g(t: float):
    return s(t - 5)
b.hline(1, 2); b.curve(g)
def evaluate_60a_08_2(t: float):
    return exp(t - 5)
b.curve(evaluate_60a_08_2, 0, 5.13, 1, 1); b.text(5.6, .35, "limited", "s", 7.5); b.text(5.5, 1.06, "exponential", "s", 7.5); heads(f, a, b, "function", "growth with a limit"); f.save("60A-08")

# ---- 60B
f, a, b = pair((((0, 12), (-.75, 1.08), "*x*", "", (0, 4, 8, 12), (-.5, 0, .5, 1)), {}), (((-1, 1), (-1, 1), "", "", (), ()), {"grid": False}), 118, 74)
a.hline(0, 0, .5)
def evaluate_60b_01(x: float):
    return float(sp.j0(x))
a.curve(evaluate_60b_01)
def evaluate_60b_01_2(x: float):
    return float(sp.j1(x))
a.curve(evaluate_60b_01_2, dash=1)
def evaluate_60b_01_3(x: float):
    return float(sp.y0(x))
a.curve(evaluate_60b_01_3, .3, 12, 1, 2); a.text(1.0, .92, "J_0", size=8); a.text(2.4, .64, "J_1", size=8); a.text(1.15, -.55, "Y_0", size=8)
f.b = [q for q in f.b if "M178 12V72H252" not in q]
z1, z2 = 2.40483, 5.52008; assert abs(sp.j0(z1)) < 1e-5 and abs(sp.j0(z2)) < 1e-5
cx, r_value = 214, 36
f.ellipse(cx, 66, r_value, 11, "l", .9); f.ellipse(cx, 66, r_value * z1 / z2, 11 * z1 / z2, "gg", .8, 1); f.text(cx, 89, "node ring at 0.436 *R*", 7.5); f.line(cx - r_value, 36, cx + r_value, 36, .5, 1); f.poly([(cx + r_value * q, 36 - 20 * float(sp.j0(z2 * abs(q)))) for q in span(-1, 1, 120)], 1.4); f.dot(cx - r_value, 36, 2); f.dot(cx + r_value, 36, 2)
for q in (-1, 1): f.line(cx + q * r_value * z1 / z2, 36, cx + q * r_value * z1 / z2, 66, .5, 2)
heads(f, a, b, "function", "drum skin"); f.save("60B-01")

f, a, b = pair((((0, 3), (0, 4), "*x*", "", (0, 1, 2, 3), (0, 2, 4)), {}), (((-1, 1), (0, 1.08), "position in window", "", (-1, 0, 1), (0, 1)), {}))
def evaluate_60b_02(x: float):
    return float(sp.i0(x))
a.curve(evaluate_60b_02, dash=0)
def evaluate_60b_02_2(x: float):
    return float(sp.i1(x))
a.curve(evaluate_60b_02_2, dash=1)
def evaluate_60b_02_3(x: float):
    return float(sp.k0(x))
a.curve(evaluate_60b_02_3, .01, 3)
def evaluate_60b_02_4(x: float):
    return float(sp.k1(x))
a.curve(evaluate_60b_02_4, .05, 3, dash=1); a.text(1.75, 2.4, "*I*_0", "e", 8); a.text(2.5, 1.55, "*I*_1", "s", 8); a.text(.62, 1.75, "*K*_1", "s", 8); a.text(.1, .35, "*K*_0", "s", 8)
for bt, d in ((3, 2), (8, 0)):
    def evaluate_60b_02_5(x: float, *, bt: float = bt):
        return float(sp.i0(bt * sqrt(max(0, 1 - x * x))) / sp.i0(bt))
    b.curve(evaluate_60b_02_5, dash=d)
b.text(0, .2, "*β* = 8", "m", 7.5); b.text(.55, .86, "3", "s", 7.5); heads(f, a, b, "solid order 0, dashed order 1", "window function"); f.save("60B-02")

f = Fig()
a = f.graph((-10, 3), (-.55, 1.1), "*x*", "", (-10, -8, -6, -4, -2, 0, 2), (-.5, 0, .5, 1), grid=False)
f.rect(a.X(0), a.y, a.X(3) - a.X(0), a.h, "l", 0); a.hline(0, 0, .5); a.vline(0, 0, .8); a.curve(lambda x: float(sp.airy(x)[0]), w=1.4, count=400); a.curve(lambda x: float(sp.airy(x)[2]), w=1, dash=1, count=400)
a.text(1.3, .2, "Ai", "s", 8); a.text(1.1, .92, "Bi (dashed)", "s", 7.5); a.text(-5, .85, "wave region: oscillates", "m", 7.5); a.text(1.5, -.4, "barrier", "m", 7.5); f.save("60B-03")

f = Fig()
a = f.graph((0, 1), (0, 7), "share of good parts *t*", "density", (0, .25, .5, .75, 1), (0, 2, 4, 6))
def bd(p: float, q: float) -> Callable[[float], float]:
    return lambda t: t ** (p - 1) * (1 - t) ** (q - 1) * gamma(p + q) / gamma(p) / gamma(q)
a.fill([(t, bd(33, 9)(t)) for t in span(.4, 1, 100)]); a.curve(bd(33, 9)); a.curve(bd(5, 2), dash=1); a.curve(lambda t: 1, w=.9, dash=2); a.text(.67, 5.3, "32 of 40 good", "e", 7.5); a.text(.52, 2.1, "4 of 5 good (dashed)", "e", 7.5); a.text(.02, 1.25, "before testing", size=7.5)
f.save("60B-04")

f = Fig()
f.line(6, 17, 256, 17, .9)
for x, t_ in ((70, "function"), (190, "as hypergeometric function")): f.text(x, 12, t_, 7.5, bold=True)
F = sp.hyp2f1; x = .37
rows = (("(1 − *x*)*^{−a}*", "*F*(*a*, *b*; *b*; *x*)"), ("−ln(1 − *x*) / *x*", "*F*(1, 1; 2; *x*)"), ("arctan(*x*) / *x*", "*F*(½, 1; 3/2; −*x*²)"), ("arcsin(*x*) / *x*", "*F*(½, ½; 3/2; *x*²)"), ("elliptic integral (2/π) *K*(*k*)", "*F*(½, ½; 1; *k*²)"), ("Legendre polynomial *P_n*(*x*)", "*F*(−*n*, *n* + 1; 1; (1 − *x*)/2)"))
from math import asin, atan, log

for u, v in ((F(1.3, 2, 2, x), (1 - x) ** -1.3), (F(1, 1, 2, x), -log(1 - x) / x), (F(.5, 1, 1.5, -x * x), atan(x) / x), (F(.5, .5, 1.5, x * x), asin(x) / x), (F(.5, .5, 1, x * x), 2 / pi * sp.ellipk(x * x)), (F(-3, 4, 1, (1 - x) / 2), sp.eval_legendre(3, x))):
    assert abs(u - v) < 1e-12
for k, (l, r_) in enumerate(rows):
    f.text(70, 28.5 + 12 * k, l, 8); f.text(190, 28.5 + 12 * k, r_, 8); f.line(6, 32.3 + 12 * k, 256, 32.3 + 12 * k, .3)
f.save("60B-05")

f, a, b = pair((((0, 1), (0, 4), "modulus *k*", "", (0, .5, 1), ((0, "0"), (1, "1"), (pi / 2, "π/2"), (4, "4"))), {}), (((0, 170), (.9, 2.6), "amplitude *θ*_0  [°]", "", (0, 45, 90, 135), (1, 1.5, 2, 2.5)), {}))
def evaluate_60b_06(k: float):
    return float(sp.ellipk(k * k))
a.curve(evaluate_60b_06, 0, .9995, count=600)
def evaluate_60b_06_2(k: float):
    return float(sp.ellipe(k * k))
a.curve(evaluate_60b_06_2, dash=1); a.text(.7, 2.3, "*K*", "e", 8); a.text(.45, .98, "*E*", "m", 8)
def rt(d: float):
    return 2 / pi * float(sp.ellipk(sin(d * pi / 360) ** 2))
b.curve(rt); b.dots([(90, rt(90))], 2.2); b.text(84, 1.42, f"90°: {rt(90):.2f}", "e", 7.5); assert round(rt(90), 2) == 1.18
heads(f, a, b, "function", "pendulum period *T*/*T*_0"); f.save("60B-06")

f, a, b = pair((((-.5, 3), (-4, 1.6), "*x*", "", (0, 1, 2, 3), (-4, -2, 0)), {}), (((0, 1), (0, 300), "voltage [V]", "", (0, .5, 1), ((0, "0"), (100, "100"), (200, "200"), (300, "300"))), {"grid": False}), 96, 84)
a.data([(w * exp(w), w) for w in span(-1, 1.049, 200)]); a.data([(w * exp(w), w) for w in span(-6, -1, 200)], dash=1); a.dots([(-1 / e, -1)], 2.2); a.text(1.3, -.35, "*W*_0", "s", 8); a.text(.12, -3.2, "*W*_{−1} (dashed)", "s", 7.5); a.text(.0, -1.3, "(−1/e, −1)", "s", 7.5)
Is, VT, Rs = 1e-12, .02585, 1.0
def i_(v: float):
    return 1e3 * VT / Rs * float(sp.lambertw(Is * Rs / VT * exp(v / VT)).real)
for v in (.6, .8, 1.0):
    q = i_(v) / 1e3; assert abs(q - Is * exp((v - q * Rs) / VT)) < 1e-9
b.curve(i_)
def evaluate_60b_07(v: float):
    return 1e3 * Is * exp(v / VT)
b.curve(evaluate_60b_07, 0, .69, 1, 1, 400); b.text(.6, 200, "diode\nalone", "e", 7.5); b.text(1.0, 14, "with *R*", "e", 7.5); heads(f, a, b, "function", "diode current [mA]"); f.save("60B-07")

f, a, b = pair((((-2, 2), (-12, 12), "*x*", "", (-2, -1, 0, 1, 2), (-10, 0, 10)), {}), (((-4, 5.6), (0, 4.4), "position", "", (), ()), {"grid": False}))
for n, d in ((1, 2), (2, 1), (3, 0)):
    def evaluate_60b_08(x: float, *, n: int = n):
        return float(sp.eval_hermite(n, x))
    a.curve(evaluate_60b_08, dash=d)
a.text(-.08, -6, "*H*_2", "m", 8); a.text(-.75, 7.4, "*H*_3", "m", 8); a.text(-1.97, -7.2, "*H*_1", "s", 8)
def evaluate_60b_08_2(x: float):
    return x * x / 2
b.curve(evaluate_60b_08_2, -2.96, 2.96, .8)
for n in range(4):
    c = 1 / sqrt(2 ** n * factorial(n) * sqrt(pi)); b.hline(n + .5, 2, .5, x1=3.9)
    def evaluate_60b_08_3(x: float, *, c: float = c, n: int = n):
        return n + .5 + .55 * c * float(sp.eval_hermite(n, x)) * exp(-x * x / 2)
    b.curve(evaluate_60b_08_3, -4, 3.9, 1.2); b.text(5.6, n + .42, f"*n* = {n:d}", "e", 7)
heads(f, a, b, "function", "quantum oscillator"); f.save("60B-08")
print("60A, 60B written")
