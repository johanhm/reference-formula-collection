"""Draw the Fourier, Laplace and Z transform figures of sheets 12A, 12B and 12C from their formulas."""

from __future__ import annotations

from cmath import exp as cexp
from collections.abc import Callable, Iterable
from math import cos, exp, log10, pi, sin, sqrt

from figkit import WIDE, Axes, Fig, Point, span


def sinc(x: float):
    return 1.0 if abs(x) < 1e-12 else sin(pi * x) / (pi * x)


def cross(f: Fig, x: float, y: float, r: float =3, w: float =1.3):
    """Pole mark."""
    f.line(x - r, y - r, x + r, y + r, w)
    return f.line(x - r, y + r, x + r, y - r, w)


def lines(a: Axes, pts: Iterable[Point], w: float =1.3, r: float =1.4):
    """Spectral lines or samples: stems with a dot at the top."""
    for x, y in pts:
        a.f.line(a.X(x), a.Y(0), a.X(x), a.Y(y), w)
        if r and abs(y) > 1e-9:
            a.f.dot(a.X(x), a.Y(y), r)
    return a


# ---- 12A Fourier -----------------------------------------------------------
# 12A-01 Square wave from odd harmonics.
f = Fig(WIDE)
def partial(t: float, N: int):
    return sum(4 / (pi * k) * sin(2 * pi * k * t) for k in range(1, N + 1, 2))
a = f.axes(34, 14, 142, 68, (0, 1), (-1.4, 1.4), "time *t*/*T*", "", (0, .5, 1), (-1, 0, 1))
for k, d in ((1, 0), (3, 1), (5, 2)):
    a.curve(lambda t, *, k = k: 4 / (pi * k) * sin(2 * pi * k * t), w=1.1, dash=d)
f.text(105, 9, "the single harmonics", 7.5, bold=True); a.text(.36, 1.13, "*n* = 1"); a.text(.75, .5, "3", "m"); a.text(.855, .33, "5", "m")
f.text(192, 51, "→", 12)
a = f.axes(220, 14, 142, 68, (0, 1), (-1.4, 1.4), "time *t*/*T*", "", (0, .5, 1), (-1, 0, 1))
a.data([(0, 0), (0, 1), (.5, 1), (.5, -1), (1, -1), (1, 0)], .5); a.curve(lambda t: partial(t, 1), w=.9, dash=2); a.curve(lambda t: partial(t, 3), w=.9, dash=1); a.curve(lambda t: partial(t, 19), w=1.3, count=500)
f.text(291, 9, "their sum", 7.5, bold=True); a.text(.245, -.42, "1 term dotted,\n2 terms dashed,\n10 terms solid", "m", 7.5)
f.text(378, 51, "↔", 12)
a = f.axes(410, 14, 118, 68, (0, 12), (0, 1.4), "harmonic *n*", "", (1, 3, 5, 7, 9, 11), (0, 1))
lines(a, [(k, 4 / (pi * k)) for k in range(1, 12, 2)], 2.2, 2); a.curve(lambda k: 4 / (pi * k), .93, 12, .6, 1)
f.text(469, 9, "the recipe: line spectrum", 7.5, bold=True); a.text(4.2, .58, "*b_n* = 4 / (π*n*), odd *n* only", size=7.5)
peak = max(partial(t, 199) for t in span(0, .02, 2000)); assert abs(peak - 1.179) < .002      # Gibbs: 9% of the jump of 2
f.save("12A-01")

# 12A-02 Pulse train and its line spectrum.
D = .25
f = Fig()
a = f.axes(18, 14, 88, 58, (-.5, 2.5), (0, 1.25), "time *t*/*T*", "", (0, 1, 2), ())
a.data([(-.5, 0)] + [p for k in range(3) for p in ((k - D / 2, 0), (k - D / 2, 1), (k + D / 2, 1), (k + D / 2, 0))] + [(2.5, 0)], 1.2); a.text(1, 1.07, "*D T*", "m", 7.5)
a = f.axes(142, 14, 112, 58, (-12.5, 12.5), (0, .29), "harmonic *n*", "", (-12, -8, -4, 0, 4, 8, 12), ((0, "0"), (.25, "*D*")))
a.curve(lambda n: abs(D * sinc(n * D)), w=.6, dash=1); lines(a, [(k, abs(D * sinc(k * D))) for k in range(-12, 13)], 1.5, 1.3)
f.text(62, 9, "signal", 7.5, bold=True); f.text(198, 9, "line spectrum |*c_n*|", 7.5, bold=True)
f.save("12A-02")

# 12A-03 Short pulse, wide spectrum.
f = Fig()
for i, w in enumerate((.5, 2.0)):
    y = 13 + 36 * i
    a = f.axes(20, y, 92, 24, (-2.5, 2.5), (0, 1.15), "time *t* [ms]" if i else "", "", (-2, -1, 0, 1, 2) if i else (), (), grid=False)
    a.data([(-2.5, 0), (-w / 2, 0), (-w / 2, 1), (w / 2, 1), (w / 2, 0), (2.5, 0)], 1.2)
    b = f.axes(146, y, 106, 24, (-4, 4), (0, 1.15), "frequency ω/2π [kHz]" if i else "", "", ((-4, "−4"), (-2, "−2"), (.5, "1/τ = 0.5"), (4, "4")) if i else ((0, "0"), (2, "1/τ = 2")), (), grid=False)
    b.curve(lambda v, *, w = w: abs(sinc(v * w))); f.text(66 + 13 * (1 + i), y + 10, "τ = %s ms" % (.5 if i == 0 else 2), 7.5, "s")
f.text(66, 8, "|*f*|", 7.5); f.text(199, 8, "|*F*| / τ", 7.5); f.text(129, 28, "↔", 10); f.text(129, 64, "↔", 10)
f.save("12A-03")

# 12A-04 Modulation shifts the spectrum.
f = Fig()
def m(t: float):
    return exp(-t * t / 2)
for i in range(2):
    y = 13 + 36 * i
    a = f.axes(20, y, 92, 26, (-4, 4), (-1.1, 1.1), "time" if i else "", "", (), (), grid=False)
    b = f.axes(146, y, 106, 26, (-14, 14), (0, 1.15), "", "", ((-9, "−ω_0"), (0, "0"), (9, "ω_0")), (), grid=False)
    if i:
        a.curve(lambda t: m(t) * cos(9 * t), w=1.1, count=400); a.curve(m, w=.6, dash=1); a.curve(lambda t: -m(t), w=.6, dash=1); b.curve(lambda w: .5 * m(w - 9) + .5 * m(w + 9))
    else:
        a.curve(m); b.curve(m)
f.text(66, 9, "*f*(*t*)", 7.5); f.text(199, 9, "*F*(ω)", 7.5); f.text(24, 48, "*f*(*t*) cos ω_0*t*", 7.5, "s"); f.text(199, 60, "half height,\ntwo places", 7); f.text(129, 28, "↔", 10); f.text(129, 64, "↔", 10); f.text(199, 91, "frequency ω", 7.3)
f.save("12A-04")

# 12A-05 Convolution as a sliding overlap: unit box with exp(-t).
f = Fig()
def conv(t: float):
    return 0 if t < 0 else (1 - exp(-t) if t < 1 else exp(-(t - 1)) - exp(-t))
T = (.5, 1.0, 2.0)
for i, t0 in enumerate(T):
    a = f.axes(12 + 84 * i, 12, 72, 25, (-1.2, 2.6), (0, 1.2), "", "", (), (), grid=False)
    lo, hi = max(0, 0), min(1, t0)
    a.fill([(q, exp(-(t0 - q))) for q in span(lo, hi, 40)], fill="gg")
    a.data([(-1.2, 0), (0, 0), (0, 1), (1, 1), (1, 0), (2.6, 0)], 1.2); a.data([(q, exp(-(t0 - q))) for q in span(-1.2, t0, 80)] + [(t0, 0)], 1, 1)
    f.text(48 + 84 * i, 8, f"*t* = {t0:g}", 7.5, bold=True)
    q = sum(exp(-(t0 - (lo + (hi - lo) * (k + .5) / 400))) for k in range(400)) * (hi - lo) / 400
    assert abs(q - conv(t0)) < 1e-5
f.text(60, 22, "*f*", 7.5); f.text(19, 23, "*g*", 7.5)
a = f.axes(60, 46, 150, 28, (-1.2, 4), (0, .75), "shift *t*", "", (-1, 0, 1, 2, 3, 4), (0, .5))
a.curve(conv); a.dots([(t, conv(t)) for t in T], 2); a.text(1.5, .6, "gray area = value of *f* ∗ *g*", size=7.5)
f.save("12A-05")

# 12A-06 Aliasing in time and frequency.
f = Fig()
a = f.axes(20, 14, 104, 58, (0, 1), (-1.15, 1.15), "time [s]", "", (0, .5, 1), (), grid=False)
a.curve(lambda t: cos(2 * pi * 7 * t), w=.7, dash=1, count=300); a.curve(lambda t: cos(2 * pi * t), w=1.3); a.dots([(k / 8, cos(2 * pi * k / 8)) for k in range(9)], 2.2)
assert all(abs(cos(2 * pi * 7 * k / 8) - cos(2 * pi * k / 8)) < 1e-12 for k in range(9))
f.text(72, 9, "7 Hz (dashed) looks like 1 Hz", 7.5)
a = f.axes(144, 14, 108, 58, (0, 16), (0, 1.3), "frequency [Hz]", "", ((0, "0"), (4, "½ *f_s*"), (8, "*f_s*"), (16, "2 *f_s*")), (), grid=False)
def tri(v: float, c: float):
    return max(0, 1 - abs(v - c) / 5.5)
a.fill([(v, min(tri(v, 0), tri(v, 8))) for v in span(2.5, 5.5, 40)], fill="h1"); a.fill([(v, min(tri(v, 8), tri(v, 16))) for v in span(10.5, 13.5, 40)], fill="h1")
a.curve(lambda v: tri(v, 0), 0, 5.5); a.curve(lambda v: tri(v, 8), 2.5, 13.5, dash=1); a.curve(lambda v: tri(v, 16), 10.5, 16, dash=1); a.vline(4, 2)
f.text(198, 9, "spectrum copies overlap (hatched)", 7.5); a.text(.6, 1.08, "signal"); a.text(8, 1.08, "copy", "m")
f.save("12A-06")

# 12A-07 DFT: exact bin, leakage and Hann window.
f = Fig()
N = 64
for i, (p, win, s) in enumerate(((6, 0, "6 whole periods"), (6.5, 0, "6.5 periods: leakage"), (6.5, 1, "6.5 periods, Hann"))):
    x = [cos(2 * pi * p * n / N) * (sin(pi * n / N) ** 2 if win else 1) for n in range(N)]
    X = [abs(sum(x[n] * cexp(-2j * pi * k * n / N) for n in range(N))) / N * (4 if win else 2) for k in range(17)]
    x0 = 30 + 80 * i
    a = f.axes(x0, 12, 68, 20, (0, N), (-1.1, 1.1), "", "", (), (), grid=False)
    tt = span(0, N, 320); a.data([(n, cos(2 * pi * p * n / N) * (sin(pi * n / N) ** 2 if win else 1)) for n in tt], .8)
    b = f.axes(x0, 40, 68, 32, (0, 16), (-60, 3), "bin *k*", "level [dB]" if i == 0 else "", (0, 6, 16) if i == 0 else (0, 16), (-60, -30, 0) if i == 0 else ())
    for k in range(17):
        d = 20 * log10(max(X[k], 1e-9))
        if d > -60:
            f.line(b.X(k), b.Y(-60), b.X(k), b.Y(d), 1.7)
    f.text(x0 + 34, 8, s, 7.3, bold=True)
f.save("12A-07")

# ---- 12B Laplace and Z -------------------------------------------------------
# 12B-01 Pole positions and impulse responses.
f = Fig(WIDE)
f.rect(300, 6, 224, 100, "l", 0)
cols = ((78, -1.1, "fast decay"), (190, -.35, "slow decay"), (300, 0, "constant"), (412, .28, "growth"))
f.arrow(14, 82, 530, 82, .9); f.arrow(300, 107, 300, 3, .9); f.text(531, 78, "σ", 8.5, "e"); f.text(306, 9, "iω", 8.5, "s")
for x, s, name in cols:
    for y, w in ((37, 5.5), (82, 0)):
        cross(f, x, y, 3.2, 1.4)
        a = f.axes(x + 9, y - 21 if w else y - 25, 70, 30 if w else 20, (0, 5), (-1.15, 1.15) if w else (0, 1.15), "", "", (), (), grid=False)
        cut = .13 if s > 0 and w else (.28 if s > 0 else 1)
        def g_12b_01(t: float, *, cut: float = cut, s: float = s, w: float = w):
            return cut * exp(s * t) * (cos(w * t) if w else 1)
        g = g_12b_01
        a.curve(g, w=1.1)
f.text(46, 14, "Im: how fast it swings", 7.5, "s", ital=True); f.text(46, 102, "Re: how fast it dies out", 7.5, "s", ital=True); f.text(520, 102, "right half-plane: unstable", 7.5, "e", bold=True); f.text(306, 102, "on the axis: marginal", 7.5, "s", ital=True)
f.save("12B-01")

# 12B-02 Damping makes the integral converge.
f = Fig()
a = f.axes(20, 14, 112, 58, (0, 5), (0, 4), "time *t*", "", (), (), grid=False)
a.curve(lambda t: exp(.5 * t)); a.fill([(t, exp(-1.0 * t)) for t in span(0, 5, 60)], fill="g"); a.curve(lambda t: exp(-1.0 * t), w=1.2, dash=1)
a.text(1.9, 3.3, "*f* = e*^{0.5t}*", "e", 7.5); a.text(1.95, 1.15, "*f* e*^{−σt}* with σ = 1.5:\nfinite area", size=7.5)
f.rect(192, 14, 60, 58, "h1", 0); f.arrow(148, 43, 256, 43); f.arrow(176, 76, 176, 8); cross(f, 192, 43); f.line(192, 14, 192, 72, .9, 1)
f.text(255, 38, "σ", 8, "e", bg=True); f.text(180, 13, "iω", 8, "s"); f.text(192, 84, "pole 0.5", 7.5); f.text(224, 30, "converges", 7.5, bg=True)
f.save("12B-02")

# 12B-03 Solve a differential equation by algebra.
f = Fig()
f.box(6, 8, 104, 24, "τ *y*′ + *y* = 1,  *y*(0) = 0.3", "w", 7.5); f.box(6, 60, 104, 24, "*Y* = (1/*s* + 0.3 τ) / (τ*s* + 1)", "g", 7.5); f.box(136, 60, 116, 24, "*Y* = 1/*s* − 0.7 / (*s* + 1/τ)", "g", 7.5)
f.arrow(58, 32, 58, 60, 1.2); f.text(63, 44, "transform:", 7.5, "s"); f.text(63, 53, "a derivative becomes *s*", 7.5, "s"); f.arrow(110, 72, 136, 72, 1.2); f.arrow(222, 60, 222, 46, 1.2)
a = f.axes(152, 7, 98, 34, (0, 4), (0, 1.1), "", "", (), ((.3, "0.3"), (1, "1")), grid=False)
def y_12b_03(t: float):
    return 1 - .7 * exp(-t)
y = y_12b_03; a.curve(y); a.hline(1, 1, .5); a.text(1.35, .42, "*y* = 1 − 0.7 e*^{−t}*^{/τ}", size=7.5); f.text(217, 55, "back by table", 7.5, "e")
assert abs((y(1e-6) - y(0)) / 1e-6 + y(0) - 1) < 1e-5
f.save("12B-03")

# 12B-04 Initial and final values.
f = Fig()
a = f.axes(30, 14, 104, 58, (0, 5), (0, 1.25), "time", "", (), (0, .5, 1))
a.curve(lambda t: 1 - .5 * exp(-t / .8)); a.hline(1, 1, .5); a.dots([(0, .5)], 2.4); a.text(.25, .34, "start: lim *s F*, *s* → ∞", size=7.5); a.text(4.9, 1.08, "end: lim *s F*, *s* → 0", "e", 7.5)
f.text(82, 9, "*s F* = (0.4*s* + 1) / (0.8*s* + 1)", 7.5)
a = f.axes(160, 14, 92, 58, (0, 20), (-1.4, 1.4), "time", "", (), (-1, 0, 1))
a.curve(sin); f.text(206, 9, "*s F* = *s* / (*s*² + 1)", 7.5); a.text(10, 1.13, "rule gives 0, but no limit exists", "m", 6.8, bg=True)
f.save("12B-04")

# 12B-05 Sequence, pole and region of convergence.
f = Fig()
a = f.axes(24, 14, 104, 58, (-3, 12), (0, 1.15), "sample *n*", "*x*[*n*]", (0, 4, 8, 12), (0, 1))
lines(a, [(k, .75 ** k) for k in range(13)], .9, 2); a.dots([(k, 0) for k in range(-3, 0)], 1.4); a.text(3.2, .75, "0.75*^n*", size=8)
cx, cy, r_value = 200, 42, 27
f.rect(150, 6, 100, 72, "h1", 0); f.circle(cx, cy, .75 * r_value, "w", .9, 1); f.circle(cx, cy, r_value, None, 1.1); f.arrow(146, cy, 254, cy, .7); f.arrow(cx, 80, cx, 3, .7); cross(f, cx + .75 * r_value, cy)
f.text(cx, 89, "unit circle solid, hatched: converges", 7.3); f.text(244, 38, "Re *z*", 7, "e", bg=True); f.text(cx + 4, 9, "Im *z*", 7, "s", bg=True)
f.save("12B-05")

# 12B-06 First-order recursive filter.
f = Fig()
f.text(4, 25, "*x*", 9, "s"); f.arrow(11, 22, 24, 22); f.box(24, 13, 26, 18, "*b*", "w", 8.5); f.arrow(50, 22, 64, 22); f.junction(69, 22, "l+b+"); f.arrow(74, 22, 122, 22); f.text(118, 17, "*y*", 9)
f.dot(104, 22); f.box(91, 38, 26, 18, "*z*^{−1}", "g", 8.5); f.line(104, 22, 104, 38); f.flow([(104, 56), (104, 68), (82, 68)]); f.box(56, 59, 26, 18, "*a*", "w", 8.5); f.flow([(56, 68), (40, 68), (40, 44), (69, 44), (69, 27)]); f.text(121, 50, "one\nsample\nlate", 7, "s", ital=True)
al = .8
a = f.axes(166, 12, 86, 60, (0, 16), (0, 1.15), "sample *n*", "", (0, 8, 16), (0, 1))
yy, pts = 0, list[Point]()
for k in range(17):
    yy = al * yy + (1 - al); pts.append((k, yy)); assert abs(yy - (1 - al ** (k + 1))) < 1e-12
a.curve(lambda k: 1 - al ** (k + 1), 0, 16, .8, 1); a.dots(pts, 1.9); a.text(15.6, .3, "step response\n*a* = 0.8, *b* = 0.2", "e", 7.3)
f.save("12B-06")

# 12B-07 Mapping of the left half-plane into the unit circle.
f = Fig()
ox, oy, sx, sy = 82, 42, 24, 30     # origin and scale of the s-plane: sigma T, omega T / pi
f.rect(ox - 2.4 * sx, oy - sy, 2.4 * sx, 2 * sy, "g", 0); f.arrow(10, oy, 118, oy, .8); f.arrow(ox, 82, ox, 3, .8)
cx, cy, r_value = 200, 42, 31
f.circle(cx, cy, r_value, "g", 1.4)
for s in (-.35, -.9, -1.8):
    f.line(ox + s * sx, oy - sy, ox + s * sx, oy + sy, .7, 1); f.circle(cx, cy, r_value * exp(s), None, .7, 1)
for q in (-1, -.75, -.5, -.25, .25, .5, .75, 1):
    f.line(ox - 2.4 * sx, oy - q * sy, ox, oy - q * sy, .5); f.line(cx, cy, cx + r_value * cos(q * pi), cy - r_value * sin(q * pi), .5)
f.line(ox, oy - sy, ox, oy + sy, 1.6); f.arrow(158, cy, 246, cy, .8); f.arrow(cx, 82, cx, 3, .8)
f.dot(ox, oy, 2.4); f.dot(cx + r_value, cy, 2.4); f.circle(ox, oy - sy, 2.3, "w"); f.circle(cx - r_value, cy, 2.3, "w")
f.text(ox + 4, oy - sy + 3, "π/*T*", 7.5, "s"); f.text(ox + 4, oy + sy + 3, "−π/*T*", 7.5, "s"); f.text(118, 38, "σ", 8, "e"); f.text(ox + 4, 9, "iω", 8, "s"); f.text(cx + r_value + 3, 53, "1", 7.5, "s"); f.text(cx - r_value - 4, 53, "−1", 7.5, "e"); f.bend(120, 26, 138, 14, 160, 24); f.text(139, 13, "*z* = e*^{sT}*", 8)
f.text(60, 91, "*s*-plane: stable strip", 7.5); f.text(200, 91, "*z*-plane: inside the circle", 7.5)
f.save("12B-07")

# 12C-03 Partial fractions: a response is the sum of its modes.
f = Fig()
a = f.graph((0, 5), (-2.1, 1.5), "time *t* [s]", "", yt=(-2, -1, 0, 1))
a.curve(lambda t: 1, w=.8, dash=2); a.curve(lambda t: -2 * exp(-t), w=.8, dash=1); a.curve(lambda t: exp(-2 * t), w=.8, dash=3); a.curve(lambda t: 1 - 2 * exp(-t) + exp(-2 * t), w=1.5)
a.text(4.9, 1.12, "part 1 (from 1/*s*)", "e", 7.5); a.text(1.0, -1.15, "−2 e*^{−t}*", size=7.5); a.text(.42, .56, "e*^{−2t}*", size=7.5); a.text(2.0, .38, "sum: starts at zero with zero slope", size=7.5)
s0 = .7; assert abs(2 / (s0 * (s0 + 1) * (s0 + 2)) - (1 / s0 - 2 / (s0 + 1) + 1 / (s0 + 2))) < 1e-12
f.save("12C-03")

# 12C-04 Circuit elements in the s-domain.
f = Fig()
for i, name in enumerate(("resistor", "inductor", "capacitor")):
    x = 48 + 83 * i
    f.text(x, 9, name, 7.5, bold=True); f.line(x - 30, 24, x - 14, 24); f.line(x + 14, 24, x + 30, 24)
    if i == 0:
        f.zigzag(x - 14, 24, x + 14, 24, 4)
    elif i == 1:
        f.poly([(x - 14 + 28 * t, 24 - 5 * abs(sin(4 * pi * t))) for t in span(0, 1, 80)])
    else:
        f.line(x - 14, 24, x - 2, 24); f.line(x + 2, 24, x + 14, 24); f.line(x - 2, 17, x - 2, 31, 1.3); f.line(x + 2, 17, x + 2, 31, 1.3)
    f.text(x, 41, ("*R*", "*L*,  start current *i*_0", "*C*,  start voltage *v*_0")[i], 7.5); f.arrow(x, 46, x, 55, .8)
    f.line(x - 36, 69, x + (36), 69)
    f.box(x - (15 if i == 0 else 26), 62, 30, 14, ("*R*", "*sL*", "1/(*sC*)")[i], "g", 7.5)
    if i:
        f.circle(x + 20, 69, 7, "w"); f.text(x + (12), 66, "−" if i == 1 else "+", 7, "e"); f.text(x + 29, 66, "+" if i == 1 else "−", 7, "s"); f.text(x + 20, 88, "source *L i*_0" if i == 1 else "source *v*_0/*s*", 7.5)
f.save("12C-04")

# ---- 12C Sketches for the table of pairs --------------------------------------
S = (74, 26)


def sketch(name: str, xr: Point, yr: Point, draw: Callable[[Axes], object]):
    g = Fig(S)
    b = g.axes(3, 3, 68, 20, xr, yr, "", "", (), (), grid=False)
    g.b = []
    g.line(3, b.Y(0), 71, b.Y(0), .5)
    if xr[0] < 0:
        g.line(b.X(0), 2, b.X(0), 24, .4, 2)
    draw(b)
    g.save(name)


def up(*v: Point) -> Callable[[Axes], object]:
    return lambda b: [b.f.arrow(b.X(x), b.Y(0), b.X(x), b.Y(h), 1.1, s=4) for x, h in v]
def cv(fn: Callable[[float], float], lo: float | None = None) -> Callable[[Axes], Axes]:
    return lambda b: b.curve(fn, lo, w=1.1)
def both(*d: Callable[[Axes], object]) -> Callable[[Axes], list[object]]:
    return lambda b: [q(b) for q in d]
def evaluate_function(w: float):
    return 1
def evaluate_function_2(b: Axes):
    return b.data([(-1, 0), (0, 0), (0, 1), (3, 1)], 1.1)
def evaluate_function_3(w: float):
    return 1.3 if abs(w) < .2 else .25 / abs(w)
def evaluate_function_4(b: Axes):
    return b.data([(-1, 0), (0, 0), (3, 1.1)], 1.1)
def evaluate_function_5(w: float):
    return min(1.3, .15 / max(w * w, 1e-9))
def evaluate_function_6(b: Axes):
    return b.data([(-1, 0), (0, 0)] + [(t, exp(-t)) for t in span(0, 4, 60)], 1.1)
def evaluate_function_7(w: float):
    return 1 / sqrt(1 + 6 * w * w)
def evaluate_function_8(b: Axes):
    return b.data([(-1, 0)] + [(t, t * exp(-t)) for t in span(0, 6, 60)], 1.1)
def evaluate_function_9(w: float):
    return 1 / (1 + 6 * w * w)
def evaluate_function_10(t: float):
    return sin(2 * pi * t / 2)
def evaluate_function_11(t: float):
    return cos(2 * pi * t / 2)
def evaluate_function_12(b: Axes):
    return b.data([(-1, 0)] + [(t, exp(-.7 * t) * sin(6 * t)) for t in span(0, 5, 160)], 1.1)
def evaluate_function_13(w: float):
    return .25 * 1.5 / abs(complex(.25 ** 1 * 1, w) ** 2 + 2.25) * 1.9
def evaluate_function_14(b: Axes):
    return b.data([(-3, 0), (-1, 0), (-1, 1), (1, 1), (1, 0), (3, 0)], 1.1)
def evaluate_function_15(w: float):
    return sinc(w * 1.1)
def evaluate_function_16(b: Axes):
    return b.data([(-3, 0), (-1.6, 0), (0, 1), (1.6, 0), (3, 0)], 1.1)
def evaluate_function_17(w: float):
    return sinc(w * .9) ** 2
def evaluate_function_18(t: float):
    return exp(-t * t / 1.2)
def evaluate_function_19(w: float):
    return exp(-w * w * .7)
PAIRS = {
    "impulse": ((-1, 3), (0, 1.1), up((0, 1)), (0, 1.3), cv(evaluate_function)),
    "step": ((-1, 3), (0, 1.2), evaluate_function_2, (0, 1.3), both(cv(evaluate_function_3), up((0, 1.3)))),
    "ramp": ((-1, 3), (0, 1.2), evaluate_function_4, (0, 1.3), cv(evaluate_function_5)),
    "decay": ((-1, 4), (0, 1.2), evaluate_function_6, (0, 1.2), cv(evaluate_function_7)),
    "critical": ((-1, 6), (0, .45), evaluate_function_8, (0, 1.2), cv(evaluate_function_9)),
    "sine": ((-3, 3), (-1.2, 1.2), cv(evaluate_function_10), (0, 1.2), up((-1.5, 1), (1.5, 1))),
    "cosine": ((-3, 3), (-1.2, 1.2), cv(evaluate_function_11), (0, 1.2), up((-1.5, 1), (1.5, 1))),
    "damped": ((-1, 5), (-1, 1), evaluate_function_12, (0, 1.25), cv(evaluate_function_13)),
    "pulse": ((-3, 3), (0, 1.2), evaluate_function_14, (-.35, 1.2), cv(evaluate_function_15)),
    "triangle": ((-3, 3), (0, 1.2), evaluate_function_16, (0, 1.2), cv(evaluate_function_17)),
    "gauss": ((-3, 3), (0, 1.2), cv(evaluate_function_18), (0, 1.2), cv(evaluate_function_19)),
    "comb": ((-3.5, 3.5), (0, 1.2), up(*((k, 1) for k in range(-3, 4))), (0, 1.2), up(*((k, 1) for k in (-2.4, -1.2, 0, 1.2, 2.4)))),
}
for name, (xr, yr, left, fr, right) in PAIRS.items():
    sketch(f"12C-{name}-t", xr, yr, left)
    sketch(f"12C-{name}-f", (-3, 3), fr, right)
print("12A, 12B, 12C written")
