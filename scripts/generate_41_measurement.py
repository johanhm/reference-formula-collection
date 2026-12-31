"""Draw the measurement, quality and experiment figures (41A-41D) from the formulas on the cards."""

from __future__ import annotations

from collections.abc import Callable, Iterable
from math import cos, exp, log, log10, pi, sin, sqrt

import numpy as np
from figkit import WIDE, Fig, Fill, Point, Tick, span
from numpy.typing import NDArray
from scipy import stats

rng = np.random.default_rng(41)
def gauss(x: float, m: float = 0, s: float = 1):
    return exp(-((x - m) / s) ** 2 / 2) / (s * sqrt(2 * pi))


def error_bar(f: Fig, x: float, y1: float, y2: float, r: float =1.8, fill: Fill ="k", cap: float =2.5, w: float =.9):
    """Vertical error bar with its value in the middle (canvas coordinates)."""
    f.line(x, y1, x, y2, w); f.line(x - cap, y1, x + cap, y1, w); f.line(x - cap, y2, x + cap, y2, w)
    return f.circle(x, (y1 + y2) / 2, r, fill, 0 if fill == "k" else .8)


def bare(f: Fig, x: float, y: float, w: float, h: float, xr: Point, yr: Point, xt: Iterable[Tick] =()):
    """Axes with a base line only (no vertical axis)."""
    a = f.axes(x, y, w, h, xr, yr, "", "", xt, (), grid=False)
    f.b.pop(); f.line(x, y + h, x + w, y + h, .8)
    return a


# ================================ 41A  Uncertainty
f = Fig()
base = rng.normal(0, 1, (9, 2)); base = (base - base.mean(0)) / base.std(0)
for i, (dx, dy, s, lab) in enumerate(((0, 0, 3.0, "true\nand precise"), (11, -10, 3.0, "precise,\nbut biased"), (0, 0, 10.5, "true,\nbut scattered"), (9, 9, 9.0, "biased\nand scattered"))):
    cx, cy = 34 + 65 * i, 36
    for r, g in ((29, "w"), (20, "l"), (11, "g")):
        f.circle(cx, cy, r, g, .7)
    f.line(cx - 4, cy, cx + 4, cy, .6); f.line(cx, cy - 4, cx, cy + 4, .6)
    pts = np.clip(np.roll(base, i, 0) * s, -20, 20)
    for x, y in pts:
        f.dot(cx + dx + x, cy + dy + y, 1.7)
    f.text(cx, 78, lab, 7.5)
f.save("41A-01")

f = Fig()
a = f.graph((0, 80), (9.9, 10.17), "number of readings n", "voltage [V]", yt=((9.9, "9.90"), (10, "10.00"), (10.1, "10.10")))
s = .04; r = rng.normal(0, s, 80); r = 10 + (r - r.mean()) / r.std(ddof=1) * s
band = [(n, 2 * s / sqrt(n)) for n in span(4, 80, 90)]
f.poly([(a.X(n), a.Y(10 + b)) for n, b in band] + [(a.X(n), a.Y(10 - b)) for n, b in reversed(band)], 0, 0, "#dcdcdc", True)
a.dots([(k + 1, v) for k, v in enumerate(r)], 1.1, "w")
m = np.cumsum(r) / np.arange(1, 81); a.data([(k + 1, m[k]) for k in range(80)], 1.3)
a.text(79, 10.145, "circles: single readings with *s* = 0.04 V", "e", bg=True); a.text(79, 10.113, "line: running mean, gray: ± 2*s*/√*n*", "e", bg=True); f.save("41A-02")

f = Fig()
for i, (lab, u, sub) in enumerate((("only limits known", 1 / sqrt(3), "*a*/√3 = 0.58 *a*"), ("middle more likely", 1 / sqrt(6), "*a*/√6 = 0.41 *a*"), ("certificate, *k* = 2", .5, "*U*/2 = 0.50 *U*"))):
    cx, w, y0 = 45 + 86 * i, 32, 66
    def evaluate_41a_03(t: float):
        return .62 if abs(t) <= 1 else 0
    def evaluate_41a_03_2(t: float):
        return 1.24 * max(0, 1 - abs(t))
    def evaluate_41a_03_3(t: float):
        return 1.24 * .798 * exp(-(t / .5) ** 2 / 2)
    shape = [evaluate_41a_03, evaluate_41a_03_2, evaluate_41a_03_3][i]
    top = 38
    pts = [(cx + w * t, y0 - top * shape(t)) for t in span(-1.25, 1.25, 200)]
    f.poly([(cx - w * u, y0)] + [(cx + w * t, y0 - top * shape(t)) for t in span(-u, u, 60)] + [(cx + w * u, y0)], 0, 0, "g", True)
    if i == 0:
        pts = [(cx - w * 1.25, y0), (cx - w, y0), (cx - w, y0 - top * .62), (cx + w, y0 - top * .62), (cx + w, y0), (cx + w * 1.25, y0)]
    f.poly(pts, 1.2); f.line(cx - 41, y0, cx + 41, y0, .5)
    for t, s_ in ((-1, "−"), (1, "+")):
        f.line(cx + w * t, y0, cx + w * t, y0 + 3, .7); f.text(cx + w * t, y0 + 11, s_ + ("*a*" if i < 2 else "*U*"), 7.5)
    f.text(cx, 10, lab, 7.5, bold=True)
    f.text(cx, y0 + 23, "*u* = " + sub, 7.5)
f.text(45, 60, "± *u*", 7.2); f.text(131, 60, "± *u*", 7.2); f.text(217, 60, "± *u*", 7.2); f.save("41A-03")

f = Fig()
k = 11.5
x0, y0 = 22, 74
f.poly([(x0, y0), (x0 + 4 * k, y0), (x0 + 4 * k, y0 - 3 * k)], 0, 0, "l", True)
f.arrow(x0, y0, x0 + 4 * k, y0, 1.1); f.arrow(x0 + 4 * k, y0, x0 + 4 * k, y0 - 3 * k, 1.1); f.arrow(x0, y0, x0 + 4 * k, y0 - 3 * k, 1.6)
f.text(x0 + 2 * k, y0 + 9, "4", 8); f.text(x0 + 4 * k + 6, y0 - 1.5 * k + 3, "3", 8); f.text(x0 + 2 * k - 6, y0 - 1.5 * k - 6, "*u*_c = 5", 8, "e")
f.path(f"M{x0 + 4 * k - 5} {y0}V{y0 - 5}H{x0 + 4 * k}", .6)
f.text(52, 12, "independent, ρ = 0", 7.5, bold=True)
x0 = 134
f.text(x0, 12, "same direction, ρ = +1", 7.5, "s", bold=True); f.arrow(x0, 26, x0 + 4 * k, 26, 1.1); f.text(x0 + 2 * k, 23, "4", 8); f.arrow(x0 + 4 * k, 26, x0 + 7 * k, 26, 1.1); f.text(x0 + 5.5 * k, 23, "3", 8); f.arrow(x0, 34, x0 + 7 * k, 34, 1.6); f.text(x0 + 7.5 * k, 37, "*u*_c = 7", 8, "s")
f.text(x0, 54, "opposite, ρ = −1", 7.5, "s", bold=True); f.arrow(x0, 68, x0 + 4 * k, 68, 1.1); f.text(x0 + 2 * k, 65, "4", 8); f.line(x0 + 4 * k, 68, x0 + 4 * k, 76, .5, 2); f.arrow(x0 + 4 * k, 76, x0 + k, 76, 1.1); f.text(x0 + 4 * k + 6, 79, "3", 8); f.line(x0 + k, 76, x0 + k, 84, .5, 2); f.arrow(x0, 84, x0 + k, 84, 1.6, s=4); f.text(x0 + 7.5 * k, 79, "*u*_c = 1", 8, "s")
f.save("41A-04")
assert abs(sqrt(3 ** 2 + 4 ** 2) - 5) < 1e-12

# Uncertainty budget of P = V^2/R
V, R = 12.0, 10.0
rows = [("voltmeter, limits ± 0.03 V", "B, rectangle", "0.0173 V", .03 / sqrt(3), 2 * V / R, "2.40 W/V"),
        ("scatter of 10 readings, *s* = 0.020 V", "A, mean", "0.0063 V", .02 / sqrt(10), 2 * V / R, "2.40 W/V"),
        ("resistor certificate, *U* = 0.040 Ω, *k* = 2", "B, normal", "0.0200 Ω", .04 / 2, -V * V / R ** 2, "−1.44 W/Ω"),
        ("resistor warming, limits ± 0.005 Ω", "B, rectangle", "0.0029 Ω", .005 / sqrt(3), -V * V / R ** 2, "−1.44 W/Ω")]
uc2 = sum((u * c) ** 2 for *_, u, c, _ in [(r[0], r[1], r[2], r[3], r[4], r[5]) for r in rows]); uc = sqrt(uc2); U = 2 * uc
assert abs(uc - .053) < 5e-4 and abs(U - .106) < 5e-4 and abs(V * V / R - 14.4) < 1e-12
f = Fig(WIDE)
cols = (6, 166, 222, 270, 322, 358)
for x, s, an in zip(cols, ("source", "type, shape", "*u*_i", "*c*_i", "|*c*_i *u*_i| [W]", "share *w*_i of the variance"), ("s", "s", "s", "s", "m", "s")):
    f.text(x, 11, s, 7.5, an, bold=True)
f.line(4, 16, 535, 16, .7)
for j, (src, kind, us, u, c, cs) in enumerate(rows):
    y = 29 + 15 * j; w = (c * u) ** 2 / uc2
    f.text(cols[0], y, src, 7.5, "s"); f.text(cols[1], y, kind, 7.5, "s"); f.text(cols[2], y, us, 7.5, "s"); f.text(cols[3], y, cs, 7.5, "s"); f.text(cols[4], y, f"{abs(c * u):.4f}", 7.5)
    f.rect(cols[5], y - 7.5, 150 * w, 9, ("gg", "l", "g", "w")[j], .8); f.text(cols[5] + 150 * w + 5, y, f"{100 * w:.0f}%" if w > .01 else f"{100 * w:.1f}%", 7.5, "s")
f.line(4, 80, 535, 80, .7)
f.text(6, 94, "combined standard uncertainty (root of the sum of squares)", 7.5, "s"); f.text(cols[4], 94, f"{uc:.4f}", 7.5, bold=True)
f.text(358, 94, f"expanded: *U* = 2 *u*_c = {U:.2f} W", 7.5, "s"); f.text(6, 107, "result:  *P* = (14.40 ± 0.11) W,  *k* = 2", 8.5, "s", bold=True)
f.save("41A-05")

f = Fig()
a = bare(f, 14, 6, 234, 44, (-3.6, 3.6), (0, .42), ((-3, "*y* − 3*u*"), (-2, "−2*u*"), (-1, "−*u*"), (0, "*y*"), (1, "+*u*"), (2, "+2*u*"), (3, "*y* + 3*u*")))
for z, g in ((3, "l"), (2, "g"), (1, "gg")):
    a.fill([(x, gauss(x)) for x in span(-z, z, 80)], fill=g)
a.curve(gauss, w=1.2)
for z, y in ((1, 67), (2, 77), (3, 87)):
    p = 100 * (2 * stats.norm.cdf(z) - 1)
    f.arrow(a.X(-z), y, a.X(z), y, .7, both=True, s=4); f.text(a.X(0), y + 2.5, f"*k* = {z}: {p:.1f}%", 7.2, bg=True)
f.save("41A-06")

f = Fig()
a = f.graph((1, 100), (0, 13), "effective degrees of freedom ν", "factor k (95%)", ((1, "1"), (2, "2"), (5, "5"), (10, "10"), (20, "20"), (50, "50"), (100, "100")), (0, 2, 5, 10), logx=True)
def t_41a_07(v: float):
    return stats.t.ppf(.975, v)
t = t_41a_07
a.curve(t); a.hline(1.96, 1); a.dots([(v, t(v)) for v in (1, 2, 4, 9)], 2)
a.text(1.13, 12.0, "2 readings: 12.7"); a.text(2.15, 5.3, "3 readings: 4.30"); a.text(4.35, 3.7, "5 readings: 2.78"); a.text(14, 3.2, "10 readings: 2.26"); a.text(95, .6, "many readings: 1.96 (dashed)", "e"); f.save("41A-07")
assert [round(t(v), 2) for v in (1, 2, 4, 9)] == [12.71, 4.30, 2.78, 2.26]

# ================================ 41B  Instruments
f = Fig(WIDE)
blocks = [("force", "0–1000 N", "", 8, 62, "l"), ("strain-gauge bridge", "2 mV/V, 5 V supply", "temperature, creep,\nnonlinearity", 88, 92, "w"), ("amplifier", "gain 250", "offset, noise,\ngain error", 198, 66, "w"), ("low-pass filter", "1 kHz", "without it:\nalias frequencies", 282, 70, "w"), ("converter", "12 bit, 0–2.5 V, 10 kHz", "rounding: one step\nis 0.24 N", 370, 88, "w"), ("software", "*F* = (*y* − *a*)/*b*", "wrong or old\ncalibration", 476, 58, "g")]
for i, (s, sub, bad, x, w, g) in enumerate(blocks):
    f.box(x, 26, w, 32, s + "\n" + sub, g, 7.2, r=3 if i == 0 else 0)
    if i:
        px, pw = blocks[i - 1][3], blocks[i - 1][4]; f.arrow(px + pw, 42, x, 42)
    f.text(x + w / 2, 80, bad, 7.2, ital=True)
    if bad:
        f.arrow(x + w / 2, 70, x + w / 2, 59, .6, s=3.6)
for x, s in ((189, "10 mV"), (273, "2.5 V"), (361, "2.5 V"), (467, "4096\nsteps")):
    f.text(x, 19 if "\n" not in s else 11, s, 7.2)
    f.line(x, 21, x, 40, .4, 2)
f.text(38, 80, "what can\ngo wrong:", 7.2, bold=True); f.save("41B-01")
assert abs(1000 / 4096 - .244) < 5e-4 and abs(2e-3 * 5 * 250 - 2.5) < 1e-12

f = Fig()
a = f.axes(30, 6, 90, 40, (0, 1), (0, 8), "", "code", (), ((0, "0"), (4, "4"), (7, "7")))
q = 1 / 8
def code(x: float):
    return min(7, int(x / q + .5))
xs = span(0, .999, 800); f.poly([(a.X(x), a.Y(code(x))) for x in xs], 1.2); f.line(a.X(0), a.Y(0), a.X(.99), a.Y(7.92), .6, 1)
b = f.axes(30, 56, 90, 20, (0, 1), (-1, 1), "", "error", ((0, "0"), (1, "FSR")), ((-.5, "−q/2"), (.5, "+q/2")), size=6.8)
f.poly([(b.X(x), b.Y(code(x) - x / q)) for x in xs if x / q < 7.5], 1)
f.text(75, 90, "input", 7.3)
f.text(146, 14, "step for 5 V range:", 7.5, "s", bold=True)
for i, (N, s, snr) in enumerate(((8, "19.5 mV", 50), (12, "1.22 mV", 74), (16, "76 µV", 98), (24, "0.3 µV", 146))):
    y = 40 + 13 * i; f.text(162, y, str(N), 7.5); f.text(196, y, s, 7.5); f.text(238, y, f"{snr} dB", 7.5)
    assert round(6.02 * N + 1.76) == snr
for x, s in ((162, "bits"), (196, "step *q*"), (238, "ideal SNR")):
    f.text(x, 26, s, 7.5)
f.line(146, 30, 256, 30, .6); f.save("41B-02")
assert [round(5 / 2 ** N * 1e3, 3) for N in (8, 12, 16)] == [19.531, 1.221, .076]

f = Fig()
def sig(t: float):
    return sin(2 * pi * 2 * t)
nt = 260; noise = rng.normal(0, .8, (64, nt)); tt = np.linspace(0, 1, nt)
for i, (n, lab) in enumerate(((1, "one record"), (64, "average of 64 records"))):
    a = f.axes(18 + 124 * i, 18, 110, 56, (0, 1), (-3, 3), "", "", (), (0,), grid=False); f.text(73 + 124 * i, 85, "time", 7.3)
    m = noise[:n].mean(0); a.data([(t, max(-3, min(3, sig(t) + v))) for t, v in zip(tt, m)], .7); snr = 10 * log10(.5 / (.8 ** 2 / n))
    f.text(73 + 124 * i, 11, f"{lab}: {snr:.0f} dB".replace("-", "−"), 7.5, bold=True); a.curve(sig, w=.9, dash=1) if i == 0 else None
f.save("41B-03")
assert abs(10 * log10(64) - 18.06) < .01

f = Fig()
a = f.graph((0, 6), (0, 1.25), "time / time constant τ", "share of the step", yt=((0, "0"), (.5, "50%"), (1, "100%")))
a.curve(lambda t_: 1 - exp(-t_)); a.hline(1, 1, .5)
for T, dx, dy, p, an in ((1, .12, -.13, "63% at 1 τ", "s"), (log(10), .12, -.16, "90% at 2.3 τ", "s"), (3, 0, .13, "95% at 3 τ", "m"), (5, 0, .085, "99.3% at 5 τ", "m")):
    y = 1 - exp(-T); a.dots([(T, y)], 2); a.vline(T, 2, .5, 0, y); a.text(T + dx, y + dy, p, an, bg=T < 3)
f.save("41B-04")

f = Fig()
a = f.graph((0, 100), (0, 100), "true value [% of span]", "reading [%]", (0, 50, 100), (0, 50, 100), grid=False)
def up(x: float):
    return x - 26 * sin(pi * x / 100) ** 1.0 * .85
def dn(x: float):
    return x - 4 * sin(pi * x / 100)
a.curve(up); a.curve(dn, dash=1); f.line(a.X(0), a.Y(0), a.X(100), a.Y(100), .5)
f.arrow(a.X(58), a.Y(58), a.X(58), a.Y(up(58)), .8, both=True, s=4); a.text(58, up(58) - 14, "*e*_L", "m", 7.5)
f.arrow(a.X(40), a.Y(dn(40)), a.X(40), a.Y(up(40)), .8, both=True, s=4); a.text(40, up(40) - 14, "*e*_H", "m", 7.5)
f.head(a.X(76), a.Y(up(76)), a.X(80), a.Y(up(80)), 5.5); f.head(a.X(76), a.Y(dn(76)), a.X(72), a.Y(dn(72)), 5.5)
a.text(75, 36, "load increasing"); a.text(3, 88, "load decreasing (dashed)"); a.text(3, 74, "thin: straight reference line"); f.save("41B-05")

f = Fig()
a = f.graph((0, 10), (0, 12), "reference value x", "indication y", (0, 2, 4, 6, 8, 10), (0, 4, 8, 12))
matrix, matrix_b = 1.2, .95; cx = [0, 2, 4, 6, 8, 10]; cy = [matrix + matrix_b * x + e for x, e in zip(cx, (.25, -.35, .2, .3, -.4, .1))]
b1, a1 = np.polyfit(cx, cy, 1); a.curve(lambda x: a1 + b1 * x); a.dots(list(zip(cx, cy)), 2.2, "w")
y0 = 7.4; xh = (y0 - a1) / b1; f.arrow(a.X(0), a.Y(y0), a.X(xh), a.Y(y0), .9, 1); f.arrow(a.X(xh), a.Y(y0), a.X(xh), a.Y(0), .9, 1)
a.text(.25, y0 + .7, "1  new reading *y*"); a.text(xh + .2, 1, "2  corrected value x̂"); a.text(.25, 10.9, "circles: reference points, line: fit"); f.save("41B-06")

f = Fig()
a = f.graph((0, 24), (-1, 3.4), "months since calibration", "deviation [mV]", (0, 6, 12, 18, 24), (0, 1, 2, 3))
def bb(m_: float):
    return .11 * m_
def ub(m_: float):
    return .28 + .035 * m_
f.poly([(a.X(m_), a.Y(bb(m_) + ub(m_))) for m_ in span(0, 24, 40)] + [(a.X(m_), a.Y(bb(m_) - ub(m_))) for m_ in span(24, 0, 40)], 0, 0, "#dedede", True)
a.curve(bb); a.hline(2.0, 1, .9)
for m_, e in ((0, .05), (6, -.12), (12, .1), (18, -.08)):
    error_bar(f, a.X(m_), a.Y(bb(m_) + e + .28), a.Y(bb(m_) + e - .28), 1.8, "w", 2)
mx = (2.0 - .28) / (.11 + .035); a.vline(mx, 2, .8, -1, 2); a.text(.4, 2.25, "permitted error (dashed)"); a.text(mx + .4, -.7, "recalibrate before"); a.text(23.8, 3.05, "gray: drift ± its uncertainty", "e"); f.save("41B-07")

# ================================ 41C  Decisions and quality
f = Fig()
steps = (("SI unit", "defined"), ("national institute", "10^{−8}"), ("calibration laboratory", "10^{−6}"), ("reference instrument", "10^{−5}"), ("multimeter in use", "10^{−3}"))
for i, (s_, u_) in enumerate(steps):
    y, w = 6 + 16.6 * i, 74 + 20 * i
    f.box(96 - w / 2, y, w, 12, s_, ("gg", "g", "l", "w", "w")[i], 7.2)
    if i:
        f.arrow(96, y - 4.6, 96, y, .8, s=3.6)
    f.text(212, y + 8.6, u_, 7.5)
f.line(182, 20.5, 242, 20.5, .5); f.save("41C-01")

yv = 14.4037
f = Fig()
def x_41c_02(v: float):
    return 24 + (v - 14.24) / .32 * 214
paper_x = x_41c_02
f.line(paper_x(14.24), 40, paper_x(14.56), 40, .9)
for k_ in range(25, 56):
    v = 14 + k_ / 100; big = k_ % 5 == 0
    f.line(paper_x(v), 40, paper_x(v), 40 + (5 if big else 3), .7)
    if big:
        f.text(paper_x(v), 53.5, f"{v:.2f}", 7)
f.rect(paper_x(14.29), 32, paper_x(14.51) - paper_x(14.29), 8, "g", .8); f.dot(paper_x(yv), 36, 2.2)
f.arrow(paper_x(14.29), 25, paper_x(14.40), 25, .7, both=True, s=4); f.text(paper_x(14.345), 21, "0.1059 → 0.11", 7.3); f.arrow(paper_x(yv) + 28, 21, paper_x(yv) + 3, 33.5, .7, s=4); f.text(paper_x(yv) + 31, 21, "14.4037 → 14.40", 7.3, "s")
f.text(131, 9, "round the uncertainty first, then the result to the same place", 7.5, bold=True)
def Z(v: float):
    return 60 + 46 * v
f.line(Z(-.15), 84, Z(4.15), 84, .9); f.text(8, 80, "exact\nhalf:", 7.5, "s", bold=True)
for v in range(5):
    f.line(Z(v), 82, Z(v), 86, .9); f.text(Z(v) + 6, 91, str(v), 7, bold=v % 2 == 0)
for v, to in ((.5, 0), (1.5, 2), (2.5, 2), (3.5, 4)):
    f.dot(Z(v), 84, 1.4); f.bend(Z(v), 82, (Z(v) + Z(to)) / 2, 72, Z(to), 81, .8, s=4)
f.text(Z(2), 69, "to the even digit, so that long sums stay unbiased", 7.2, ital=True); f.save("41C-02")

parts = np.array([9.94, 10.03, 9.98, 10.08, 10.01]); op = np.array([0, .012, -.016])
gd = parts[None, :, None] + op[:, None, None] + rng.normal(0, .009, (3, 5, 3))
msp = 9 * gd.mean((0, 2)).var(ddof=1); mso = 15 * gd.mean((1, 2)).var(ddof=1)
sse = ((gd - gd.mean((0, 2), keepdims=True) - gd.mean((1, 2), keepdims=True) + gd.mean()) ** 2).sum() / (45 - 5 - 3 + 1)
vo, vp = max(0, (mso - sse) / 15), (msp - sse) / 9; grr = sqrt(sse + vo) / sqrt(sse + vo + vp)
f = Fig()
a = f.graph((.5, 5.5), (9.9, 10.13), "part", "diameter [mm]", (1, 2, 3, 4, 5), ((9.9, "9.90"), (10, "10.00"), (10.1, "10.10")))
for o in range(3):
    xs_ = [p + 1 + (o - 1) * .2 for p in range(5)]
    a.data([(x, gd[o, p].mean()) for p, x in enumerate(xs_)], .8, o); a.dots([(x, v) for p, x in enumerate(xs_) for v in gd[o, p]], 1.6, ("k", "w", "gg")[o])
f.text(a.X(.6), 15, "operator 1 black, 2 white, 3 gray; three readings each", 7.2, "s"); f.text(a.X(5.45), 69, f"%GRR = {100 * grr:.0f}%", 7.5, "e", bold=True, bg=True); f.save("41C-03")
print(f"gauge R&R example {100 * grr:.1f}%")

tr = rng.uniform(20, 80, 26); d = 1.6 + rng.normal(0, 1.5, 26); d = 1.6 + (d - d.mean()) / d.std(ddof=1) * 1.5
f = Fig()
a = f.graph((15, 85), (-3, 7), "average of both methods [mm]", "difference d [mm]", (20, 40, 60, 80), (-2, 0, 2, 4, 6))
lo, hi = 1.6 - 1.96 * 1.5, 1.6 + 1.96 * 1.5
f.rect(a.x, a.Y(hi), a.w, a.Y(lo) - a.Y(hi), "l", 0); a.hline(0, 0, .5); a.hline(1.6, 0, 1.2); a.hline(lo, 1, .9); a.hline(hi, 1, .9); a.dots(list(zip(tr, d)), 1.8)
a.text(16, hi + .5, f"upper limit {hi:.1f}"); a.text(84, 5.9, "mean difference 1.6 (thick line)", "e"); a.text(84, lo - 1.25, f"lower limit {lo:.1f}".replace("-", "−"), "e"); f.save("41C-04")

f = Fig()
def x_41c_05(v: float):
    return 18 + 226 * v
paper_x = x_41c_05
lo, hi, g = .12, .88, .11
f.rect(paper_x(lo), 20, paper_x(lo + g) - paper_x(lo), 60, "h1", 0); f.rect(paper_x(hi - g), 20, paper_x(hi) - paper_x(hi - g), 60, "h1", 0)
f.line(paper_x(lo), 14, paper_x(lo), 82, 1.4); f.line(paper_x(hi), 14, paper_x(hi), 82, 1.4); f.line(paper_x(lo + g), 20, paper_x(lo + g), 80, .7, 1); f.line(paper_x(hi - g), 20, paper_x(hi - g), 80, .7, 1)
f.text(paper_x(lo), 10, "*T*_L", 8); f.text(paper_x(hi), 10, "*T*_U", 8); f.arrow(paper_x(lo + g), 16, paper_x(hi - g), 16, .8, both=True, s=4); f.text(paper_x(.5), 12.5, "acceptance zone", 7.5)
def hbar(x: float, y: float, u: float, r: float =2):
    f.line(paper_x(x - u), y, paper_x(x + u), y, 1); f.line(paper_x(x - u), y - 3, paper_x(x - u), y + 3, 1); f.line(paper_x(x + u), y - 3, paper_x(x + u), y + 3, 1); f.dot(paper_x(x), y, r)
hbar(.50, 34, g); hbar(.82, 52, g)
f.text(paper_x(.37), 36.5, "accept", 7.5, "e"); f.text(paper_x(.69), 54.5, "not accepted, may be good", 7.5, "e")
f.text(paper_x(.5), 72.5, "hatched: guard bands of width *g* = *U*", 7.5); f.text(paper_x(lo) - 22, 40, "bad", 7.5); f.text(paper_x(hi) + 22, 40, "bad", 7.5); f.line(paper_x(0), 82, paper_x(1), 82, .7); f.text(paper_x(.5), 91, "measured value *y* ± *U*", 7.5); f.save("41C-05")

f = Fig()
a = f.graph((0, 26), (-4.6, 4.9), "sample number", "sample mean", (0, 5, 10, 15, 20, 25), ((-3, "LCL"), (0, "center"), (3, "UCL")))
cc = np.clip(rng.normal(0, 1, 25), -2.3, 2.3); cc[16:] += 1.9; cc[20] = 3.7
f.rect(a.x, a.Y(3), a.w, a.Y(-3) - a.Y(3), "l", 0); a.hline(3, 1, .9); a.hline(-3, 1, .9); a.hline(0, 0, .7)
a.data([(k_ + 1, v) for k_, v in enumerate(cc)], .8); a.dots([(k_ + 1, v) for k_, v in enumerate(cc)], 1.7); f.circle(a.X(21), a.Y(cc[20]), 4.2, None, .9)
a.text(20, 4.05, "stop and find the cause", "e"); a.text(1, -4.25, "gray: natural variation, leave the process alone"); f.save("41C-06")

f = Fig()
sg = 1 / 5.0
a = bare(f, 8, 34, 238, 40, (-1.35, 1.35), (0, 2.05))
for m_, dsh in ((0, 0), (.4, 1)):
    a.curve(lambda x, *, m_ = m_: gauss(x, m_, sg), dash=dsh)
a.fill([(x, gauss(x, .4, sg)) for x in span(1, 1.35, 30)], fill="k")
for v, s_ in ((-1, "LSL"), (1, "USL")):
    f.line(a.X(v), 14, a.X(v), 74, 1.4); f.text(a.X(v), 11, s_, 7.5, bold=True)
def cpk(m_: float):
    return min(1 - m_, m_ + 1) / (3 * sg)
f.text(127, 19, f"solid: centered, *C*_p = *C*_{{pk}} = {cpk(0):.2f}", 7.5); f.text(127, 29, f"dashed: shifted by 2σ, *C*_{{pk}} = {cpk(.4):.2f}", 7.5)
f.arrow(a.X(1.13), 59, a.X(1.03), 72, .7, s=4); f.text(a.X(1.03), 46, f"{1e6 * stats.norm.sf((1 - .4) / sg):.0f} ppm\ntoo large", 7.2, "s")
f.arrow(a.X(-.6), 83, a.X(.6), 83, .7, both=True, s=4); f.text(a.X(0), 85.5, "6σ", 7.5, bg=True); f.save("41C-07")
assert abs(cpk(0) - 5 / 3) < 1e-9 and abs(cpk(.4) - 1) < 1e-9

xo = np.array([9.8, 9.9, 9.95, 10.0, 10.0, 10.05, 10.1, 10.15, 10.2, 13.0]); med = np.median(xo); mad = np.median(abs(xo - med)); z1 = (13 - xo.mean()) / xo.std(ddof=1); z2 = (13 - med) / (1.4826 * mad)
assert z1 < 9 / sqrt(10) < 3 < z2
f = Fig()
def x_41c_08(v: float):
    return 28 + (v - 8) * 40
paper_x = x_41c_08
f.line(paper_x(8), 74, paper_x(13.5), 74, .8)
for v in range(8, 14):
    f.line(paper_x(v), 74, paper_x(v), 77, .7); f.text(paper_x(v), 85, str(v), 7)
for v, yy in zip(xo, (70, 70, 65, 70, 65, 60, 65, 70, 65, 70)):
    f.circle(paper_x(v), yy, 2, "k" if v < 12 else "w", 0 if v < 12 else 1)
for y, c, w_, s_ in ((16, xo.mean(), 3 * xo.std(ddof=1), f"mean ± 3*s*:  {z1:.1f} *s*, not detected"), (40, med, 3.5 * 1.4826 * mad, f"median ± 3.5 MAD*:  {z2:.0f} units, detected")):
    c, w_ = float(c), float(w_)
    f.rect(paper_x(max(8, c - w_)), y, paper_x(min(13.45, c + w_)) - paper_x(max(8, c - w_)), 7, "g", .8); f.line(paper_x(c), y - 1.5, paper_x(c), y + 8.5, 1.3)
f.text(paper_x(8), 11, f"mean ± 3 standard deviations: the outlier hides itself (*z* = {z1:.1f})", 7.3, "s"); f.text(paper_x(8), 35, f"robust limits from the median: found (*z* = {z2:.0f})", 7.3, "s"); f.text(paper_x(13), 64, "outlier", 7.3); f.save("41C-08")

# ================================ 41D  Experiments and model checks
eff = {"A": 6, "B": 3, "C": 1, "AB": 4}
def resp(A: float, B: float, C: float):
    return 70 + eff["A"] * A + eff["B"] * B + eff["C"] * C + eff["AB"] * A * B
def mean(cond: Callable[[float, float, float], bool]):
    return np.mean([resp(A, B, C) for A in (-1, 1) for B in (-1, 1) for C in (-1, 1) if cond(A, B, C)])
def evaluate_41d_01(A: float, B: float, C: float):
    return A > 0
def evaluate_41d_01_2(A: float, B: float, C: float):
    return A < 0
EA = mean(evaluate_41d_01) - mean(evaluate_41d_01_2)
def evaluate_41d_01_3(A: float, B: float, C: float):
    return B > 0
def evaluate_41d_01_4(A: float, B: float, C: float):
    return B < 0
EB = mean(evaluate_41d_01_3) - mean(evaluate_41d_01_4)
def evaluate_41d_01_5(A: float, B: float, C: float):
    return C > 0
def evaluate_41d_01_6(A: float, B: float, C: float):
    return C < 0
EC = mean(evaluate_41d_01_5) - mean(evaluate_41d_01_6)
def evaluate_41d_01_7(A: float, B: float, C: float):
    return A * B > 0
def evaluate_41d_01_8(A: float, B: float, C: float):
    return A * B < 0
EAB = mean(evaluate_41d_01_7) - mean(evaluate_41d_01_8)
assert (EA, EB, EC, EAB) == (12, 6, 2, 8)
f = Fig(WIDE)
ox, oy, s, dx, dy = 66, 92, 62, 34, 24
def P(A: float, B: float, C: float, *, size: float = s) -> Point:
    return (ox + (A + 1) / 2 * size + (C + 1) / 2 * dx, oy - (B + 1) / 2 * size * .84 - (C + 1) / 2 * dy)
for i, u in enumerate([(A, B, C) for A in (-1, 1) for B in (-1, 1) for C in (-1, 1)]):
    for j in range(3):
        if u[j] < 0:
            v = list(u); v[j] = 1; hidden = (u[0] < 0 and u[1] < 0 and u[2] > 0) or (tuple(v) == (-1, -1, 1))
            f.line(*P(*u), *P(*v), .8, 1 if hidden else 0)
for matrix in (-1, 1):
    for matrix_b in (-1, 1):
        for C in (-1, 1):
            f.node(*P(matrix, matrix_b, C), 8.5, f"{resp(matrix, matrix_b, C):.0f}", "w" if C < 0 else "l", 7.3, .8)
f.text(ox + s / 2, oy + 12, "A temperature", 7.5); f.text(ox - 13, oy - 26, "B pressure", 7.5, rot=-90); f.text(ox + s + 28, oy - 6, "C time", 7.5, "s"); f.text(4, 12, "yield [%] of\n2^3 = 8 runs", 7.5, "s", bold=True)
a = f.axes(220, 20, 122, 62, (0, 6), (60, 80), "", "mean yield [%]", (), (60, 70, 80))
factor_selectors: tuple[tuple[str, Callable[[float, float, float], float]], ...] = (
    ("A", lambda A, B, C: A),
    ("B", lambda A, B, C: B),
    ("C", lambda A, B, C: C),
)
for i, (k_, fn) in enumerate(factor_selectors):
    def evaluate_41d_01_9(*u: float, fn: Callable[[float, float, float], float] = fn):
        return fn(*u) < 0
    def evaluate_41d_01_10(*u: float, fn: Callable[[float, float, float], float] = fn):
        return fn(*u) > 0
    lo_, hi_ = mean(evaluate_41d_01_9), mean(evaluate_41d_01_10); x = .4 + 2 * i
    a.data([(x, lo_), (x + 1.2, hi_)], 1.3); a.dots([(x, lo_), (x + 1.2, hi_)], 2)
    f.text(a.X(x), 91, "−", 7.5); f.text(a.X(x + 1.2), 91, "+", 7.5); f.text(a.X(x + .6), 102, f"{k_}: {hi_ - lo_:+.0f}", 7.5)
f.text(281, 10, "main effects", 7.5, bold=True)
a = f.axes(400, 20, 104, 62, (-1.3, 1.3), (60, 86), "", "mean yield [%]", ((-1, "A low"), (1, "A high")), (60, 70, 80))
for matrix_b, d_ in ((-1, 1), (1, 0)):
    p_ = [(A, mean(lambda a_, b_, c_, *, A = A, matrix_b = matrix_b: a_ == A and b_ == matrix_b)) for A in (-1, 1)]; a.data(p_, 1.3, d_); a.dots(p_, 2, "k" if matrix_b > 0 else "w")
a.text(-.2, 78, "B high", "e", 7.5); a.text(.15, 64, "B low", "s", 7.5); f.text(452, 10, "interaction A × B: lines not parallel", 7.5, bold=True); f.text(452, 102, "A gives +20 at high B, only +4 at low B", 7.5); f.save("41D-01")
def evaluate_41d_02(A: float, B: float, C: float):
    return A > 0 and B > 0
def evaluate_41d_02_2(A: float, B: float, C: float):
    return A < 0 and B > 0
def evaluate_41d_02_3(A: float, B: float, C: float):
    return A > 0 and B < 0
def evaluate_41d_02_4(A: float, B: float, C: float):
    return A < 0 and B < 0
assert mean(evaluate_41d_02) - mean(evaluate_41d_02_2) == 20 and mean(evaluate_41d_02_3) - mean(evaluate_41d_02_4) == 4

f = Fig()
for b_, order in enumerate(("CADB", "BDAC", "DBCA")):
    y = 24 + 17 * b_
    f.text(38, y + 9.5, ("Monday", "Tuesday", "Wednesday")[b_], 7.5, "e")
    f.rect(44, y - 1, 136, 15, "l", .6)
    for j, t_ in enumerate(order):
        f.box(48 + 33 * j, y + 1, 29, 11, t_, {"A": "w", "B": "g", "C": "h1", "D": "gg"}[t_] if t_ != "C" else "w", 7.5, .8)
f.arrow(48, 17, 178, 17, .7, s=4); f.text(112, 12, "random order within the day", 7.5)
f.text(188, 34, "A, B, C, D:", 7.5, "s", bold=True); f.text(188, 44, "four treatments", 7.5, "s"); f.text(188, 58, "one row:", 7.5, "s", bold=True); f.text(188, 68, "a block, here", 7.5, "s"); f.text(188, 77, "one day", 7.5, "s")
f.text(112, 87, "each treatment once per day: day effects cancel", 7.5, ital=True); f.save("41D-02")

f = Fig()
mu_ = (10, 11.2, 12.1)
base = rng.normal(0, 1, (3, 8)); base = (base - base.mean(1, keepdims=True)) / base.std(1, ddof=1, keepdims=True)
for i, sd in enumerate((.35, 1.6)):
    a = f.axes(30 + 122 * i, 16, 98, 54, (.4, 3.6), (6.5, 15.5), "", "response" if i == 0 else "", ((1, "A"), (2, "B"), (3, "C")), (), grid=False)
    data = np.array(mu_)[:, None] + sd * base
    F = 8 * data.mean(1).var(ddof=1) / data.var(1, ddof=1).mean(); p_ = float(stats.f.sf(float(F), 2, 21))
    for g_ in range(3):
        a.dots([(g_ + 1 + (j - 3.5) * .06, v) for j, v in enumerate(data[g_])], 1.4, "w"); a.hline(data[g_].mean(), 0, 1.6, g_ + .68, g_ + 1.32)
    f.text(79 + 122 * i, 11, ("small scatter", "large scatter")[i], 7.5, bold=True); f.text(79 + 122 * i, 89, f"*F* = {F:.0f}: clear difference" if i == 0 else f"*F* = {F:.1f}: could be chance ({100 * p_:.0f}%)", 7.5)
    print(f"ANOVA panel {i}: F = {F:.2f}, p = {p_:.3g}")
f.save("41D-03")

f = Fig()
a = f.axes(30, 6, 116, 66, (-1.75, 1.75), (-1.75, 1.75), "x_1 (coded)", "x_2", (-1, 0, 1), (-1, 0, 1), grid=False)
b0, b1_, b2_, b11, b22, b12 = 80, 2.2, 1.6, -3, -4, 1.8
def yq(x: float, y: float):
    return b0 + b1_ * x + b2_ * y + b11 * x * x + b22 * y * y + b12 * x * y
H = np.array([[2 * b11, b12], [b12, 2 * b22]]); xs_ = np.linalg.solve(H, [-b1_, -b2_]); ev, evec = np.linalg.eigh(-H / 2)
for lev in (.5, 2, 5, 9, 14):
    pts = [xs_ + evec @ (np.sqrt(lev / ev) * np.array([cos(t_), sin(t_)])) for t_ in span(0, 2 * pi, 120)]
    run = list[Point]()
    for x, y in pts + [pts[0]]:
        if abs(x) <= 1.75 and abs(y) <= 1.75:
            run.append((a.X(x), a.Y(y)))
        else:
            if len(run) > 1: f.poly(run, .6)
            run = list[Point]()
    if len(run) > 1: f.poly(run, .6)
r2 = sqrt(2)
a.dots([(x, y) for x in (-1, 1) for y in (-1, 1)], 2.3); a.dots([(r2, 0), (-r2, 0), (0, r2), (0, -r2)], 2.3, "w"); f.circle(a.X(0), a.Y(0), 2.4, "gg", .8)
f.line(a.X(xs_[0]) - 3, a.Y(xs_[1]) - 3, a.X(xs_[0]) + 3, a.Y(xs_[1]) + 3, 1.3); f.line(a.X(xs_[0]) - 3, a.Y(xs_[1]) + 3, a.X(xs_[0]) + 3, a.Y(xs_[1]) - 3, 1.3)
for y, fl, s_ in ((16, "k", "4 corner points"), (30, "w", "4 axial points, curvature"), (44, "gg", "center, repeated 3–5 times")):
    f.circle(160, y, 2.4, fl, .8); f.text(167, y + 2.5, s_, 7.3, "s")
f.line(157, 55, 163, 61, 1.3); f.line(157, 61, 163, 55, 1.3); f.text(167, 60.5, f"calculated optimum: {yq(*xs_):.1f}", 7.3, "s"); f.text(157, 77, "thin lines: constant response", 7.3, "s", ital=True); f.save("41D-04")

f = Fig()
a = f.graph((0, 12), (0, 16), "x", "y", (0, 2, 4, 6, 8, 10, 12), (0, 5, 10, 15))
xf = np.array([2, 3, 4, 4.5, 5.5, 6, 7, 8, 8.5, 9.]); yf = 2 + 1.0 * xf + rng.normal(0, .9, 10)
bf, af = np.polyfit(xf, yf, 1); sf = sqrt(((yf - af - bf * xf) ** 2).sum() / 8); Sxx = ((xf - xf.mean()) ** 2).sum(); t8 = stats.t.ppf(.975, 8)
def w1(x: float):
    return t8 * sf * sqrt(1 / 10 + (x - xf.mean()) ** 2 / Sxx)
def w2(x: float):
    return t8 * sf * sqrt(1 + 1 / 10 + (x - xf.mean()) ** 2 / Sxx)
def fit(x: float):
    return af + bf * x
f.poly([(a.X(x), a.Y(min(16, fit(x) + w1(x)))) for x in span(0, 12, 60)] + [(a.X(x), a.Y(max(0, fit(x) - w1(x)))) for x in span(12, 0, 60)], 0, 0, "#dadada", True)
a.curve(fit); a.curve(lambda x: fit(x) + w2(x), dash=1, w=.8); a.curve(lambda x: fit(x) - w2(x), dash=1, w=.8); a.dots(list(zip(xf, yf)), 1.9)
for x, y in zip(xf, yf):
    f.line(a.X(x), a.Y(y), a.X(x), a.Y(fit(x)), .6)
sb = sf / sqrt(Sxx)
a.text(11.8, 1.1, "dashed: 95% of new single points", "e", 7.2); a.text(11.8, 3.0, "gray: 95% band of the line", "e", 7.2); a.text(.25, 13.9, f"slope {bf:.2f} ± {t8 * sb:.2f} (95%)", "s", 7.5, bold=True); f.save("41D-05")
print(f"line fit slope {bf:.3f}, s_b {sb:.3f}, s {sf:.3f}")

f = Fig()
xr_ = np.linspace(.04, .96, 26); nz = rng.normal(0, 1, 26); nz = np.clip(nz, -1.9, 1.9)
for i, (lab, sub, y) in enumerate((("no pattern", "model is fine", .95 * nz), ("curve", "term missing", 2.2 * (4 * (xr_ - .5) ** 2) - .9 + .38 * nz), ("funnel", "use weights", nz * (.2 + 1.3 * xr_)), ("steps in time", "hidden change", np.where(xr_ < .5, -.95, .95) + .4 * nz))):
    x0 = 8 + 63.5 * i
    f.rect(x0, 14, 56, 54, "w", .7); f.line(x0, 41, x0 + 56, 41, .6, 1)
    for x, v in zip(xr_, y):
        f.dot(x0 + 56 * x, 41 - 12 * max(-2.1, min(2.1, v)), 1.4)
    f.text(x0 + 28, 10, lab, 7.5, bold=True); f.text(x0 + 28, 78, sub, 7.5)
f.text(131, 90, "horizontal: fitted value or time, vertical: residual", 7.2, ital=True); f.save("41D-06")

f = Fig()
a = f.graph((0, 10), (0, 13), "x", "y", (0, 2, 4, 6, 8, 10), (0, 5, 10))
xw = np.array([1, 2, 3, 4, 6, 8, 9.]); sw = np.array([.35, .4, .5, .6, 1.4, 2.0, 2.4]); yw = 1.5 + .9 * xw + np.array([.2, -.3, .2, .1, -1.4, -3.0, -3.8])
def wfit(w: NDArray[np.float64]):
    X_ = np.column_stack([np.ones_like(xw), xw]); W = np.diag(w)
    return np.linalg.solve(X_.T @ W @ X_, X_.T @ W @ yw)


cw, cu = wfit(1 / sw ** 2), wfit(np.ones(7)); chi = ((yw - cw[0] - cw[1] * xw) ** 2 / sw ** 2).sum() / 5
a.curve(lambda x: cw[0] + cw[1] * x); a.curve(lambda x: cu[0] + cu[1] * x, dash=1)
for x, y, s_ in zip(xw, yw, sw):
    error_bar(f, a.X(x), a.Y(y + s_), a.Y(y - s_), 1.8, "k")
a.text(.3, 11.2, "weighted fit (solid): follows the precise points"); a.text(9.8, 1.0, "equal weights (dashed): pulled down", "e"); f.save("41D-07")
print(f"weighted fit {cw}, unweighted {cu}, reduced chi2 {chi:.2f}")
