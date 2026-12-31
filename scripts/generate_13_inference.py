"""Draw the statistics figures of sheets 13C (distributions), 13D (inference) and 13E (random processes)."""

from __future__ import annotations

from collections.abc import Callable, Iterable
from math import comb, cos, exp, log, pi, sin, sqrt

import numpy as np
from figkit import WIDE, Fig, Point, Tick, span
from scipy import stats

rng = np.random.default_rng(7)


def densities(name: str, xr: Point, yr: Point, xl: str, curves: Iterable[Callable[[float], float]], labels: Iterable[tuple[float, float, str] | tuple[float, float, str, str]], xt: Iterable[Tick] | None =None, yt: Iterable[Tick] | None =None, yl: str ="density"):
    f = Fig()
    a = f.graph(xr, yr, xl, yl, xt, yt)
    for i, fn in enumerate(curves):
        a.curve(fn, max(xr[0], 1e-3) if xr[0] == 0 else xr[0], dash=i)
    for label in labels:
        x, y, s = label[:3]
        a.text(x, y, s, label[3] if len(label) == 4 else "s")
    return f, a


distributions: dict[str, tuple[Point, Point, str, list[Callable[[float], float]], list[tuple[float, float, str]]]] = {
    "13C-01": ((0, 20), (0, .3), "x", [lambda x: stats.chi2.pdf(x, 3), lambda x: stats.chi2.pdf(x, 6), lambda x: stats.chi2.pdf(x, 10)], [(2.2, .25, "ν = 3"), (6.2, .145, "ν = 6"), (13.5, .075, "ν = 10")]),
    "13C-02": ((-4, 4), (0, .42), "t", [stats.norm.pdf, lambda x: stats.t.pdf(x, 5), lambda x: stats.t.pdf(x, 1)], [(.75, .36, "normal (ν → ∞)"), (1.15, .25, "ν = 5 (dashed)"), (2.2, .1, "ν = 1 (dotted)")]),
    "13C-03": ((0, 5), (0, .85), "F", [lambda x: stats.f.pdf(x, 5, 20), lambda x: stats.f.pdf(x, 5, 5)], [(1.25, .6, "ν_1 = 5, ν_2 = 20"), (3.1, .16, "5 and 5 (dashed)")]),
    "13C-04": ((0, 5), (0, 1), "x", [lambda x: stats.lognorm.pdf(x, .5), lambda x: stats.lognorm.pdf(x, 1)], [(1.35, .68, "σ = 0.5"), (.0, .93, " σ = 1 (dashed)"), (2.2, .3, "same median 1, different tails")]),
    "13C-05": ((0, 12), (0, .5), "x  [units of θ]", [lambda x: stats.gamma.pdf(x, 1), lambda x: stats.gamma.pdf(x, 3), lambda x: stats.gamma.pdf(x, 6)], [(1.4, .42, "k = 1: exponential"), (2.7, .29, "k = 3"), (6.6, .16, "k = 6")]),
}
for name, args in distributions.items():
    f, a = densities(name, *args)
    f.save(name)

f = Fig()
a = f.graph((-.5, 8.5), (0, .4), "defects found in a sample of 20", "probability", tuple(range(9)), (0, .2, .4))
a.bars([(k - .2, comb(5, k) * comb(45, 20 - k) / comb(50, 20) if k <= 5 else 0) for k in range(9)], .38, "gg")
a.bars([(k + .2, comb(20, k) * .1 ** k * .9 ** (20 - k)) for k in range(9)], .38, "w")
f.rect(150, 14, 8, 8, "gg"); f.text(162, 21, "lot of 50 with 5 bad", 7.5, "s"); f.rect(150, 27, 8, 8, "w"); f.text(162, 34, "endless lot, 10% bad", 7.5, "s")
f.save("13C-06")

f = Fig()
a = f.axes(40, 6, 92, 68, (-3, 3), (-3, 3), "x_1", "x_2", (-2, 0, 2), (-2, 0, 2))
S = np.array([[1, .75], [.75, 1]]); w, V = np.linalg.eigh(S)
for p, d in ((.5, 0), (.9, 1)):
    r = sqrt(-2 * log(1 - p))
    f.poly([(a.X(v[0]), a.Y(v[1])) for v in (V @ (r * np.sqrt(w) * np.array([cos(t), sin(t)])) for t in span(0, 2 * pi, 80))], 1.1, d)
a.dots([tuple(np.clip(p, -2.95, 2.95)) for p in rng.multivariate_normal([0, 0], S, 60)], .9)
f.text(150, 24, "50% (solid) and 90% (dashed)\nof all points lie inside", 7.5, "s"); f.text(150, 52, "axes: eigenvectors of Σ", 7.5, "s"); f.text(150, 66, "correlation ρ = 0.75", 7.5, "s")
f.save("13C-07")

f, a = densities("13C-08", (-2, 7), (0, .42), "x", [stats.gumbel_r.pdf, lambda x: stats.norm.pdf(x, .5772, pi / sqrt(6))], [(1.0, .33, "largest value (Gumbel)"), (3.6, .13, "normal with the same\nmean and σ (dashed)")])
f.save("13C-08")

# ---- 13D inference
f = Fig()
a = f.graph((0, 1), (0, 1.1), "assumed failure probability p", "likelihood", yt=(0, .5, 1))
def L(p: float, n: float, k: float):
    return (p ** k * (1 - p) ** (n - k)) / ((k / n) ** k * (1 - k / n) ** (n - k))
a.curve(lambda p: L(p, 10, 3), .001, .999); a.curve(lambda p: L(p, 100, 30), .001, .999, dash=1); a.vline(.3, 2)
a.text(.52, .6, "3 of 10"); a.text(.37, .9, "30 of 100: sharper (dashed)"); f.save("13D-01")

f, a = densities("13D-02", (0, 1), (0, 7.6), "failure probability p", [lambda p: stats.beta.pdf(p, 2, 8), lambda p: stats.beta.pdf(p, 7, 33), lambda p: L(p, 30, 5) * 4 if p > 0 else 0], [(.32, 3.0, "prior: Beta(2, 8)"), (.25, 5.3, "posterior: Beta(7, 33), dashed")], yt=(0, 2, 4, 6))
a.text(.42, 1.6, "data: 5 failures in 30\n(dotted, scaled)"); f.save("13D-02")

f = Fig()
f.rect(14, 8, 78, 78)
inside = 0
for x, y in rng.random((320, 2)):
    hit = x * x + y * y <= 1; inside += hit
    f.circle(14 + 78 * x, 86 - 78 * y, 1.1, "k" if hit else "w", 0 if hit else .4)
f.arc(14, 86, 78, 0, 90, .9)
a = f.axes(136, 9, 116, 63, (10, 1e5), (2.6, 3.6), "number of samples", "", [(10.0 ** e, f"10^{e}") for e in (1, 2, 3, 4, 5)], (2.6, 3.14, 3.6), logx=True)
hits = np.cumsum((rng.random(100000) ** 2 + rng.random(100000) ** 2) <= 1)
ns = np.unique(np.logspace(1, 5, 140).astype(int))
a.data([(n, 4 * hits[n - 1] / n) for n in ns], .9); a.hline(pi, 1); a.text(600, 3.4, "estimate of π")
f.save("13D-03")

data = rng.lognormal(0, .6, 25)
boot = np.array([np.median(rng.choice(data, 25)) for _ in range(5000)])
h, e = np.histogram(boot, 15, (.5, 1.7)); h = h / h.max()
f = Fig()
a = f.graph((.5, 1.7), (0, 1.1), "median of a resample", "relative count", yt=(0, .5, 1))
a.bars([((e[i] + e[i + 1]) / 2, h[i]) for i in range(15)], e[1] - e[0], "g", .5)
lo, hi = np.percentile(boot, (2.5, 97.5)); a.vline(lo, 1, 1); a.vline(hi, 1, 1); a.text(1.53, .95, "95% interval between\nthe dashed lines", "e"); f.save("13D-04")

f, a = densities("13D-05", (0, 16), (0, .2), "test statistic χ²", [lambda x: stats.chi2.pdf(x, 5)], [(6.4, .13, "ν = 5 (six-sided die)")], yt=(0, .1, .2))
q = stats.chi2.ppf(.95, 5); a.fill([(x, stats.chi2.pdf(x, 5)) for x in span(q, 16, 40)], fill="gg"); a.vline(q, 1); a.text(q + .2, .045, "reject above 11.07:\n5% of fair dice"); f.save("13D-05")

f = Fig()
A = (1, 2, 3, 5, 6, 9)
f.line(20, 50, 246, 50, .7)
for r in range(1, 13):
    x = 26 + 19 * (r - 1)
    f.node(x, 50, 6.5, "A" if r in A else "B", "w" if r in A else "gg", 8, bold=True)
    f.text(x, 68, r, 7.5)
RA = sum(A)
f.text(131, 82, "rank of each value after sorting all 12 together", 7.5, ital=True)
f.text(131, 16, f"rank sum A = {RA},  *U* = {RA} − 6·7/2 = {RA - 21}  (6 values each)", 8); f.text(131, 30, "*U* near 0 or 36: the groups differ. *U* near 18: no difference seen.", 7.5)
f.save("13D-06")

f = Fig()
a = f.graph((1, 50), (0, 1), "number of independent tests", "false alarm risk", (1, 10, 20, 30, 40, 50), (0, .5, 1))
a.curve(lambda m: 1 - .95 ** m); a.curve(lambda m: 1 - (1 - .05 / m) ** m, dash=1); a.dots([(20, 1 - .95 ** 20)]); a.text(21, .57, "20 tests at 5%: 64%"); a.text(49, .12, "with Bonferroni limit α/m (dashed)", "e"); f.save("13D-07")

f = Fig()
a = f.graph((-8, 8), (0, .46), "measured effect / standard error", "density", (0, 1.96, 3.24), (0, .2, .4))
a.fill([(x, stats.norm.pdf(x, 3.24)) for x in span(-1, 1.96, 60)], fill="g"); a.fill([(x, stats.norm.pdf(x)) for x in span(1.96, 5, 40)], fill="k")
a.curve(stats.norm.pdf); a.curve(lambda x: stats.norm.pdf(x, 3.24), dash=1); a.vline(1.96, 0, .8)
a.text(-1.4, .36, "no real effect", "e"); a.text(4.2, .38, "real effect"); a.text(5.3, .2, "power 90%"); a.text(-7.8, .18, "gray: missed, β = 10%\nblack: false alarm, α/2"); f.save("13D-08")

# ---- 13E random processes
f = Fig(WIDE)
a = f.axes(34, 14, 150, 66, (0, 100), (-32, 32), "steps", "position", (0, 50, 100), (-20, 0, 20))
for i in range(9):
    a.data(list(enumerate([0] + list(np.cumsum(rng.choice([-1, 1], 100))))), .55)
a.curve(lambda t: 1.96 * sqrt(t), dash=1); a.curve(lambda t: -1.96 * sqrt(t), dash=1)
f.text(109, 9, "random steps: 95% stay inside ± 1.96 √n", 8, bold=True)
a = f.axes(222, 14, 112, 66, (-4, 4), (0, .9), "position x", "probability", (-4, 0, 4), ())
for t, d in ((.25, 0), (1, 1), (4, 2)):
    a.curve(lambda x, *, t = t: stats.norm.pdf(x, 0, sqrt(t)), dash=d)
f.text(278, 9, "the cloud spreads and flattens", 8, bold=True); a.text(.75, .72, "early"); a.text(1.3, .32, "later"); a.text(2.6, .16, "late")
f.text(444, 9, "same equation, four fields", 8, bold=True); f.line(350, 13, 535, 13, .7)
for i, (s, u, d) in enumerate((("heat", "temperature", "thermal diffusivity α"), ("diffusion", "concentration", "*D* = *k*_B*T* / 6πη*r*"), ("option pricing", "discounted value", "half variance rate σ^2/2"), ("Kalman prediction", "belief about the state", "process noise *Q*/2"))):
    y = 28 + 21 * i
    f.text(352, y, s, 8, "s", bold=True); f.text(424, y - 4, "*u* = " + u, 7.5, "s"); f.text(424, y + 5.5, "*D* = " + d.replace("*D* = ", ""), 7.5, "s"); f.line(350, y + 10, 535, y + 10, .3)
f.save("13E-01")

f = Fig()
a = f.graph((0, 1), (-1.6, 1.6), "time", "W(t)", yt=(-1, 0, 1))
W = np.concatenate([[0], np.cumsum(rng.normal(0, sqrt(1 / 1200), 1200))])
a.data([(i / 1200, v) for i, v in enumerate(W)], .7); a.text(.03, 1.2, "continuous, but no slope at any point"); f.save("13E-02")

f = Fig()
t, T = 0, list[float]()
while True:
    t += rng.exponential(1 / 2.0)
    if t > 10:
        break
    T.append(t)
a = f.graph((0, 10), (0, 24), "time [h]", "events N(t)", yt=(0, 10, 20))
pts, n0 = [(0, 0)], 0
for t in T:
    pts += [(t, n0), (t, n0 + 1)]; n0 += 1
a.data(pts + [(10, n0)], 1.1); a.curve(lambda t: 2 * t, dash=1); a.text(.4, 19, "mean: 2 events per hour (dashed)")
for t in T:
    f.line(a.X(t), a.Y(0), a.X(t), a.Y(0) - 5, .8)
f.save("13E-03")

f = Fig()
f.node(60, 40, 20, "works", "w", 9, bold=True); f.node(196, 40, 20, "failed", "g", 9, bold=True)
f.bend(76, 27, 128, 4, 180, 27); f.bend(180, 53, 128, 76, 76, 53)
f.text(128, 12, "fails: 0.02 per day", 7.5); f.text(128, 74, "repaired: 0.30 per day", 7.5)
f.text(16, 18, "0.98", 7.5); f.arc(44, 24, 9, 40, 290, .8, arrow=True); f.arc(212, 24, 9, 140, -110, .8, arrow=True); f.text(238, 18, "0.70", 7.5)
f.text(128, 91, "long run: 0.30/(0.30 + 0.02) = 94% of days working", 7.5, bold=True); f.save("13E-04")

f = Fig()
a = f.graph((0, 10), (-1.2, 3.2), "time / τ", "x", yt=(0, 1, 2, 3))
for x0, sd in ((3, 1), (-1, 2)):
    x, pts = x0, list[Point]()
    for i in range(1001):
        pts.append((i / 100, x)); x += -x * .01 + .35 * sqrt(2) * sqrt(.01) * rng.normal()
    a.data(pts, .7)
a.curve(lambda t: 3 * exp(-t), dash=1); a.hline(0, 1, .5); a.text(2.2, 2.3, "pulled back to the mean, pushed by noise"); f.save("13E-05")

f = Fig()
for i, (ph, s) in enumerate(((.9, "φ = 0.9: slow memory"), (-.7, "φ = −0.7: alternates"))):
    a = f.axes(30 + 124 * i, 14, 102, 58, (-.5, 12.5), (-1, 1), "lag k", "" if i else "autocorrelation", (0, 4, 8, 12), (-1, 0, 1))
    for k in range(13):
        f.line(a.X(k), a.Y(0), a.X(k), a.Y(ph ** k), 2)
    a.hline(0, 0, .5); f.text(81 + 124 * i, 9, s, 7.5)
f.save("13E-06")

f = Fig()
a = f.graph((0, 48), (0, 10), "month", "value", (0, 12, 24, 36, 48), ())
def S0(t: float):
    return 1.6 * sin(2 * pi * t / 12)
y = [2.6 + .1 * t + S0(t) + rng.normal(0, .35) for t in range(37)]
a.data(list(enumerate(y)), .9); a.curve(lambda t: 2.6 + .1 * t, 0, 36, dash=1)
def F(t: float):
    return 2.6 + .1 * t + S0(t)
f.poly([(a.X(t), a.Y(F(t) + .4 + .06 * (t - 36))) for t in span(36, 48, 40)] + [(a.X(t), a.Y(F(t) - .4 - .06 * (t - 36))) for t in reversed(span(36, 48, 40))], 0, 0, "g", True)
a.curve(F, 36, 48, 1.1, 1); a.text(1, 8.6, "trend (dashed line) + season + noise"); a.text(47.5, 3.2, "forecast with\ngrowing doubt", "e"); f.save("13E-07")
