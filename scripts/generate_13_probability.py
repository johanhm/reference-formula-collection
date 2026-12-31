"""Draw the probability and statistics figures of sheets 13A and 13B from their formulas."""

from __future__ import annotations

import random
from math import comb, erf, exp, factorial, pi, sqrt

from figkit import Fig, Point, span

rng = random.Random(4)
def norm(x: float, m: float = 0., s: float = 1.):
    return exp(-((x - m) / s) ** 2 / 2) / (s * sqrt(2 * pi))
def cdf(x: float):
    return .5 * (1 + erf(x / sqrt(2)))


def circle_overlap(f: Fig, x1: float, x2: float, y: float, r: float):
    """Lens shared by two equal circles."""
    from math import acos, cos, sin
    h = acos((x2 - x1) / 2 / r)
    f.poly([(x1 + r * cos(t), y + r * sin(t)) for t in span(-h, h, 30)] + [(x2 - r * cos(t), y - r * sin(t)) for t in span(-h, h, 30)], .8, 0, "gg", True)


# ---- 13A Probability
f = Fig()
f.rect(8, 8, 106, 74, None); f.text(13, 78, "Ω", 9, "s"); circle_overlap(f, 46, 76, 45, 25); f.circle(46, 45, 25); f.circle(76, 45, 25); f.text(35, 48, "*A*", 9); f.text(87, 48, "*B*", 9); f.text(61, 48, "both", 7.5); f.bend(66, 14, 64, 20, 62, 36, .7); f.text(68, 15, "counted twice", 7, "s", bg=False)
a = f.axes(156, 9, 96, 63, (0, 300), (0, 1.05), "tries *n*", "at least once", (0, 100, 200, 300), ((0, "0"), (.5, "50%"), (1, "100%")))
def g_13a_01(k: float):
    return 1 - .99 ** k
g = g_13a_01
a.curve(g); a.dots([(100, g(100))], 2.3); a.text(112, .53, "63% at *n* = 100", size=7.5); assert abs(g(100) - .634) < .001
f.save("13A-01")

f = Fig()
bad, good, hit, false = 20, 980, 19, 49
assert hit == .95 * bad and false == .05 * good
f.box(4, 33, 48, 26, "1000\nparts", "w", 7.5); f.box(84, 8, 52, 22, "20 bad", "g", 7.5); f.box(84, 62, 52, 22, "980 good", "w", 7.5)
f.flow([(52, 42), (68, 42), (68, 19), (84, 19)]); f.flow([(52, 50), (68, 50), (68, 73), (84, 73)])
f.box(172, 4, 84, 17, "19 found", "gg", 7.5, bold=True); f.box(172, 26, 84, 14, "1 missed", "w", 7.5); f.box(172, 53, 84, 17, "49 false alarms", "h1", 7.5); f.rect(182, 56, 64, 11, "w", 0); f.text(214, 64.5, "49 false alarms", 7.5, bold=True); f.box(172, 74, 84, 14, "931 passed", "w", 7.5)
for y0, y1 in ((19, 12), (19, 33), (73, 61), (73, 81)):
    f.arrow(136, y0, 172, y1, .8)
p = hit / (hit + false); assert round(100 * p) == 28
f.text(214, 49, "19 / (19 + 49) = 28%", 7.5, bold=True)
f.text(118, 49, "alarm: really bad?", 7.5, ital=True)
f.save("13A-02")

f = Fig()
A, B = -.5, 1.2
a = f.axes(26, 9, 98, 63, (-3, 3), (0, .45), "*x*", "", ((-2, "−2"), (A, "*a*"), (B, "*b*")), (0, .2, .4)); a.fill([(x, norm(x)) for x in span(A, B, 60)], fill="gg"); a.curve(norm); a.text(-2.9, .39, "density *f*", size=7.5)
b = f.axes(160, 9, 92, 63, (-3, 3), (0, 1.08), "*x*", "", ((-2, "−2"), (A, "*a*"), (B, "*b*")), (0, .5, 1)); b.curve(cdf); b.text(-2.9, .93, "distribution *F*", size=7.5)
for x in (A, B):
    f.line(b.X(x), b.Y(0), b.X(x), b.Y(cdf(x)), .7, 1); f.line(b.X(x), b.Y(cdf(x)), b.X(2.6), b.Y(cdf(x)), .7, 1)
f.arrow(b.X(2.45), b.Y(cdf(A)), b.X(2.45), b.Y(cdf(B)), 1, both=True, s=4); b.text(2.3, .55, "%.2f" % (cdf(B) - cdf(A)), "e", 7.5); a.text(.3, .13, "%.2f" % (cdf(B) - cdf(A)), "m", 7.5)
f.save("13A-03")

f = Fig()
P = {1: .1, 2: .3, 3: .25, 4: .15, 5: .1, 8: .1}
mu = sum(k * v for k, v in P.items()); sd = sqrt(sum((k - mu) ** 2 * v for k, v in P.items())); assert abs(sum(P.values()) - 1) < 1e-12
def x_13a_04(v: float):
    return 26 + 24 * v
paper_x = x_13a_04
f.line(paper_x(.2), 60, paper_x(8.8), 60, 1.6)
for k, v in P.items():
    s = 43 * sqrt(v); f.rect(paper_x(k) - s / 2, 60 - s, s, s, "g"); f.text(paper_x(k), 57, f"{v:.2f}" if s > 13 else "", 7); f.text(paper_x(k), 70, str(k), 7.5)
f.poly([(paper_x(mu), 61), (paper_x(mu) - 6, 72), (paper_x(mu) + 6, 72)], .9, 0, "k", True); f.text(paper_x(mu), 82, f"*μ* = {mu:.2f}", 7.5, bold=True); f.arrow(paper_x(mu), 20, paper_x(mu + sd), 20, .9, both=True, s=4); f.line(paper_x(mu), 15, paper_x(mu), 60, .6, 2); f.line(paper_x(mu + sd), 15, paper_x(mu + sd), 44, .6, 2); f.text(paper_x(mu + sd / 2), 14, f"*σ* = {sd:.2f}", 7.5)
f.text(paper_x(8.8), 82, "value *x*", 7.3, "e")
f.save("13A-04")

f = Fig()
for i, p in enumerate((.1, .5)):
    a = f.axes(32 + 122 * i, 12, 102, 60, (-.7, 16.7), (0, .32), "successes *k*", "probability" if i == 0 else "", (0, 5, 10, 15), (0, .1, .2, .3))
    a.bars([(k, comb(20, k) * p ** k * (1 - p) ** (20 - k)) for k in range(17)], .8, "g"); a.curve(lambda x, *, p = p: norm(x, 20 * p, sqrt(20 * p * (1 - p))), w=.9, dash=1)
    a.text(16, .27, f"*p* = {p:g}\nmean {20 * p:g}", "e", 7.5)
assert abs(sum(comb(20, k) * .1 ** k * .9 ** (20 - k) for k in range(21)) - 1) < 1e-12
f.save("13A-05")

f = Fig()
for i, L in enumerate((1, 4, 10)):
    a = f.axes(32 + 78 * i, 12, 66, 60, (-.8, 18.8), (0, .4), "count *k*", "probability" if i == 0 else "", (0, 5, 10, 15), (0, .2, .4) if i == 0 else ())
    a.bars([(k, L ** k * exp(-L) / factorial(k)) for k in range(19)], .85, "g", .7); a.text(18.5, .34, f"*λ* = {L:d}", "e", 8)
f.save("13A-06")

f = Fig()
a = f.axes(14, 8, 236, 66, (-3.6, 3.6), (0, .43), "", "", tuple((k, "*μ*" if k == 0 else f"*μ* {'+' if k > 0 else '−'} {abs(k):d}*σ*") for k in range(-3, 4)), (), grid=False)
for lo, hi, fl in ((-1, 1, "gg"), (1, 2, "g"), (-2, -1, "g"), (2, 3, "l"), (-3, -2, "l")):
    a.fill([(x, norm(x)) for x in span(lo, hi, 40)], fill=fl)
for k in range(-3, 4):
    f.line(a.X(k), a.Y(0), a.X(k), a.Y(norm(k)), .5)
a.curve(norm, w=1.3)
for x, y, s in ((-.5, .13, "34.1%"), (.5, .13, "34.1%"), (-1.5, .045, "13.6%"), (1.5, .045, "13.6%"), (-2.62, .07, "2.1%"), (2.62, .07, "2.1%"), (3.3, .035, "0.1%"), (-3.3, .035, "0.1%")):
    a.text(x, y, s, "m", 7.5)
assert round(100 * (cdf(1) - cdf(0)), 1) == 34.1 and round(100 * (cdf(2) - cdf(1)), 1) == 13.6 and round(100 * (cdf(3) - cdf(2)), 1) == 2.1 and round(100 * (1 - cdf(3)), 1) == .1
f.text(132, 93, "", 7)
f.save("13A-07")

f = Fig()
a = f.axes(30, 9, 106, 63, (0, 4), (0, 1.1), "time *t*  [in units of 1/*λ*]", "density", (0, 1, 2, 3, 4), ((0, "0"), (1, "*λ*"))); a.fill([(t, exp(-t)) for t in span(1, 4, 60)], fill="g"); a.curve(lambda t: exp(-t)); a.vline(1, 2); a.text(1.2, .62, "37% last longer\nthan the mean", size=7.5)
b = f.axes(172, 9, 80, 63, (0, 4), (0, 1.1), "value *x*", "", ((1, "*a*"), (3, "*b*")), (), grid=False); b.fill([(1, .55), (3, .55)], fill="g"); b.data([(0, 0), (1, 0), (1, .55), (3, .55), (3, 0), (4, 0)]); b.vline(2, 2, y0=.55, y1=.72); b.text(2, .78, "mean", "m", 7.5); b.text(2, .25, "area 1", "m", 7.5, bg=False)
f.save("13A-08")

# ---- 13B Statistics
f = Fig()
data = [9.4, 9.6, 9.7, 9.8, 9.9, 9.9, 10.0, 10.1, 10.2, 10.3, 10.5, 12.0]
m = sum(data) / 12; s = sqrt(sum((v - m) ** 2 for v in data) / 11); srt = sorted(data)
def q(p: float):
    return srt[int(p * 11)] + (p * 11 - int(p * 11)) * (srt[min(11, int(p * 11) + 1)] - srt[int(p * 11)])
def x_13b_01(v: float):
    return 22 + (v - 9) * 71
paper_x = x_13b_01
f.arrow(14, 72, 254, 72, .8)
for v in (9, 10, 11, 12):
    f.line(paper_x(v), 70, paper_x(v), 74, .7); f.text(paper_x(v), 83, str(v), 7)
seen: dict[float, int] = {}
for v in data:
    k = seen[v] = seen.get(v, 0) + 1; f.dot(paper_x(v), 72 - 6 * k, 2.4)
f.rect(paper_x(q(.25)), 38, paper_x(q(.75)) - paper_x(q(.25)), 14, "g"); f.line(paper_x(q(.5)), 38, paper_x(q(.5)), 52, 1.6); f.line(paper_x(9.4), 45, paper_x(q(.25)), 45); f.line(paper_x(q(.75)), 45, paper_x(10.5), 45); f.circle(paper_x(12), 45, 2.2)
f.text(paper_x(q(.5)), 34, f"median {q(.5):.2f}", 7.5); f.arrow(paper_x(m - s), 17, paper_x(m + s), 17, .9, both=True, s=4); f.line(paper_x(m), 13, paper_x(m), 21, 1.4); f.text(paper_x(m), 10, f"mean {m:.2f} ± {s:.2f} (*s*)", 7.5); f.text(paper_x(12), 58, "outlier", 7.5); f.text(252, 91, "length [mm]", 7.3, "e")
f.save("13B-01")

f = Fig()
for i, r in enumerate((.95, .5, -.8, None)):
    x0 = 6 + 65 * i; f.rect(x0, 14, 56, 56, None, .7); pts = list[Point]()
    for _ in range(45):
        u, v = max(-2.3, min(2.3, rng.gauss(0, 1))), rng.gauss(0, 1)
        if r is None:
            u = rng.uniform(-2, 2); y = .95 * u * u - 1.9
        else:
            y = max(-2.4, min(2.4, r * u + sqrt(1 - r * r) * v))
        pts.append((u, y)); f.dot(x0 + 28 + 11 * u, 42 - 11 * y, 1.15)
    f.text(x0 + 28, 81, "*ρ* = %s" % ("0" if r is None else str(r).replace("-", "−")), 8)
    f.text(x0 + 28, 9, ("strong", "weak", "opposite", "not linear")[i], 7.5)
f.save("13B-02")

f = Fig()
one = {k: 1 / 6 for k in range(1, 7)}
dist, last = {0: 1.0}, 0
for i, k in enumerate((1, 2, 4, 16)):
    while last < k:
        new: dict[int, float] = {}
        for u, pu in dist.items():
            for v, pv in one.items():
                new[u + v] = new.get(u + v, 0) + pu * pv
        dist, last = new, last + 1
    a = f.axes(10 + 63 * i, 12, 54, 60, (.6, 6.4), (0, 1.08), "", "", (1, 3.5, 6), (), grid=False)
    top = max(dist.values()); a.bars([(u / k, pu / top * .9) for u, pu in dist.items() if pu / top > .002], 1 / k, "g", .6 if k < 16 else .3)
    sd = sqrt(35 / 12 / k); a.curve(lambda x, *, sd = sd: .9 * norm(x, 3.5, sd) / norm(3.5, 3.5, sd), w=.9, dash=1) if k > 1 else None
    a.text(6.4, .93, f"*n* = {k:d}", "e", 7.5)
f.text(131, 91, "average of *n* dice; dashed: normal curve with *σ*/√*n*", 7.3)
f.save("13B-03")

f = Fig()
t975 = 2.776
rr = random.Random(20)
def x_13b_04(v: float):
    return 131 + 44 * v
paper_x = x_13b_04; rows = list[Point]()
for k in range(20):
    d = [rr.gauss(0, 1) for _ in range(5)]; m = sum(d) / 5; s = sqrt(sum((v - m) ** 2 for v in d) / 4); rows.append((m, t975 * s / sqrt(5)))
miss = [abs(m) > h for m, h in rows]; assert sum(miss) == 1, sum(miss)
f.line(131, 4, 131, 82, 1)
for k, ((m, h), z) in enumerate(zip(rows, miss)):
    y = 6 + 3.8 * k; f.line(paper_x(m - h), y, paper_x(m + h), y, 1.4 if z else .9, 1 if z else 0); f.dot(paper_x(m), y, 1.5)
f.text(131, 91, "true mean *μ*", 7.5)
f.save("13B-04")

f = Fig()
a = f.axes(14, 8, 236, 64, (-4, 7), (0, .46), "test statistic  [standard errors]", "", (-4, -2, 0, 2, 4, 6), (), grid=False)
c = 1.96
a.fill([(x, norm(x, 3)) for x in span(-1, c, 60)], fill="g"); a.fill([(x, norm(x)) for x in span(c, 4, 40)], fill="k"); a.fill([(x, norm(x)) for x in span(-4, -c, 40)], fill="k")
a.curve(norm); a.curve(lambda x: norm(x, 3), dash=1); a.vline(c, 0, .8); a.vline(-c, 0, .8, y1=.2)
a.text(-.55, .39, "*H*_0: no effect", "e", 7.5); a.text(3.75, .39, "real effect (dashed)", "s", 7.5); a.text(-3.0, .1, "*α*/2", "m", 8); a.text(1.35, .03, "*β*", "m", 8.5); a.text(5.2, .24, "power %.0f%%" % (100 * (1 - cdf(c - 3))), "s", 7.5); a.text(2.06, .425, "limit 1.96", size=7.3)
f.save("13B-05")

f = Fig()
xs, ys = [1, 2, 3.4, 4.6, 6, 7.2, 8.5], [1.5, 3.4, 2.4, 5.0, 4.2, 6.9, 6.2]
xb, yb = sum(xs) / 7, sum(ys) / 7; bb = sum((x - xb) * (y - yb) for x, y in zip(xs, ys)) / sum((x - xb) ** 2 for x in xs); aa = yb - bb * xb
assert abs(sum(y - aa - bb * x for x, y in zip(xs, ys))) < 1e-9 and abs(sum(x * (y - aa - bb * x) for x, y in zip(xs, ys))) < 1e-9
a = f.graph((0, 11), (0, 8), "*x*", "*y*", (0, 2, 4, 6, 8, 10), (0, 2, 4, 6, 8), grid=False)
for x, y in zip(xs, ys):
    p, r = a.Y(y), a.Y(aa + bb * x); d = abs(p - r); f.rect(a.X(x) - (d if y > aa + bb * x else 0), min(p, r), d, d, "g", .6); f.line(a.X(x), p, a.X(x), r, 1.1)
a.curve(lambda x: aa + bb * x); a.dots(list(zip(xs, ys)), 2.2); a.dots([(xb, yb)], 2.6, "w"); a.text(10.9, 1.4, "circle: center of gravity (*x̄*, *ȳ*),\nalways on the line", "e", 7.5); a.text(.3, 7.0, f"*ŷ* = {aa:.2f} + {bb:.2f} *x*", "s", 7.5)
f.save("13B-06")

f = Fig()
for i, name in enumerate(("random: good", "curved: wrong model", "funnel: unequal spread")):
    a = f.axes(12 + 84 * i, 14, 74, 56, (0, 10), (-3, 3), "fitted value *ŷ*", "", (), (), grid=False); a.hline(0, 1, .7)
    pts = list[Point]()
    for k in range(34):
        x = .4 + 9.3 * k / 33; e = rng.gauss(0, 1)
        pts.append((x, max(-2.8, min(2.8, .85 * e if i == 0 else (.42 * e + .15 * (x - 5) ** 2 - 1.35 if i == 1 else e * .22 * x)))))
    a.dots(pts, 1.4); f.text(49 + 84 * i, 9, name, 7.5, bold=True)
f.text(7, 42, "residual *e*", 7.3, rot=-90)
f.save("13B-07")

f = Fig()
def g_13b_08(x: float):
    return .22 * x * x + .4
g = g_13b_08
a = f.axes(66, 6, 180, 66, (0, 5.4), (0, 6.4), "input *x*", "", (), (), grid=False)
a.curve(g, 0, 5.2)
for x0, d in ((1.4, 1), (4.2, 0)):
    sx = .22; sl = .44 * x0; sy = sl * sx
    f.poly([(a.X(x), a.Y(0) - 13 * exp(-((x - x0) / sx) ** 2 / 2)) for x in span(x0 - .75, x0 + .75, 50)], 1, 0, "g")
    f.poly([(a.X(0) - 20 * exp(-((y - g(x0)) / sy) ** 2 / 2), a.Y(y)) for y in span(max(0, g(x0) - 3.2 * sy), g(x0) + 3.2 * sy, 50)], 1, 0, "g")
    f.line(a.X(x0), a.Y(0) - 14, a.X(x0), a.Y(g(x0)), .7, 1); f.line(a.X(x0), a.Y(g(x0)), a.X(0), a.Y(g(x0)), .7, 1); f.dot(a.X(x0), a.Y(g(x0)), 2)
    a.data([(x, g(x0) + sl * (x - x0)) for x in (x0 - .7, x0 + .7)], .7)
a.text(3.0, 3.6, "*y* = *g*(*x*)", "e", 8); f.text(40, a.Y(g(4.2)) + 3, "large *σ_y*", 7.5, "e"); f.text(40, a.Y(g(1.4)) + 3, "small *σ_y*", 7.5, "e"); f.text(a.X(4.55), 66, "same *σ_x*", 7.5, "s"); f.text(a.X(1.75), 66, "*σ_x*", 7.5, "s")
f.save("13B-08")
print("13A, 13B written")
