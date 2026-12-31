"""Draw the signal, sampling and digital filter figures (32A, 32B) from computed samples."""

from __future__ import annotations

from cmath import exp as cexp
from collections.abc import Iterable
from math import cos, exp, pi, radians, sin
from typing import cast

import numpy as np
from figkit import WIDE, Axes, Fig, Fill, Point, span

rng = np.random.default_rng(7)


def stems(f: Fig, a: Axes, pts: Iterable[Point], r: float =1.6, w: float =.9, fill: Fill ="k", base: float =0):
    for x, y in pts:
        f.line(a.X(x), a.Y(base), a.X(x), a.Y(y), w); f.circle(a.X(x), a.Y(y), r, fill, 0 if fill == "k" else .7)


# ---------------------------------------------------------------- 32A Signals and sampling
f = Fig(WIDE)
def s(t: float):
    return .75 * sin(2 * pi * t) + .35 * sin(2 * pi * 2.6 * t + .8)
def noise(t: float):
    return .16 * sin(2 * pi * 23 * t) + .12 * sin(2 * pi * 31 * t + 1)
TS = 1 / 9
def sinc(u: float):
    return 1 if abs(u) < 1e-9 else sin(pi * u) / (pi * u)
def rec(t: float):
    return sum(s(n * TS) * sinc(t / TS - n) for n in range(-60, 80))
assert max(abs(rec(t) - s(t)) for t in span(0, 1.4, 40)) < .02
cols = (("analog signal", "sensor"), ("band limited to *B*", "low-pass filter"), ("samples *x*[*n*]", "ADC, rate *f*_s"), ("steps", "processor, DAC"), ("smooth again", "low-pass filter"))
for k, (top, box) in enumerate(cols):
    x0 = 6 + 107 * k; a = f.axes(x0, 14, 98, 52, (0, 1.4), (-1.25, 1.25), "", "", (), (), grid=False); f.text(x0 + 49, 9, top, 7.8, bold=True); a.hline(0, 0, .4)
    f.box(x0 + 8, 82, 82, 20, box, "g" if k in (1, 4) else "w", 7.5); f.line(x0 + 49, 70, x0 + 49, 82, .5, 2)
    if k < 4:
        f.arrow(x0 + 90, 92, x0 + 115, 92)
    if k == 0:
        a.curve(lambda t: s(t) + noise(t), w=.8, count=500)
    elif k == 1:
        a.curve(s)
    elif k == 2:
        a.curve(s, w=.5, dash=2); stems(f, a, [(n * TS, s(n * TS)) for n in range(1, 13)])
    elif k == 3:
        a.data([(t, s(int(t / TS + 1e-9) * TS)) for t in span(0, 1.4, 700)], 1.1); a.curve(s, w=.5, dash=2)
    else:
        a.curve(rec, count=120)
f.save("32A-01")

f = Fig()
a = f.axes(14, 9, 116, 60, (0, 1), (-1.2, 1.2), "time [s]", "", (0, .5, 1), (), grid=False); a.hline(0, 0, .4)
a.curve(lambda t: cos(2 * pi * 9 * t), w=.7, count=500); a.curve(lambda t: cos(2 * pi * t), w=1.2, dash=1); a.dots([(n / 10, cos(2 * pi * n / 10)) for n in range(11)], 2.1); assert all(abs(cos(2 * pi * 9 * n / 10) - cos(2 * pi * n / 10)) < 1e-9 for n in range(11))
b = f.axes(166, 9, 86, 60, (0, 20), (0, 6), "true frequency [Hz]", "seen as [Hz]", (0, 5, 10, 15, 20), (0, 5))
b.data([(q, abs(q - 10 * round(q / 10))) for q in span(0, 20, 400)], 1.2); b.dots([(9, 1)], 2.3); f.arrow(b.X(12.5), b.Y(5.5), b.X(9.25), b.Y(1.5), .6, s=4); b.text(12.8, 5.4, "9 Hz", size=7); f.save("32A-02")

f = Fig()
sample_count, L_ = 16, 4; x = np.zeros(sample_count); x[:L_] = 1; Xk = np.abs(np.fft.fft(x)) ** 2 / sample_count; assert abs(Xk.sum() - (x ** 2).sum()) < 1e-9
a = f.axes(33, 16, 93, 53, (-.6, 15.6), (0, 1.3), "sample n", "|x[n]|²", (0, 5, 10, 15), (0, 1), grid=False); a.bars([(n, v) for n, v in enumerate(x ** 2) if v], .7)
b = f.axes(162, 16, 92, 53, (-.6, 15.6), (0, 1.3), "bin k", "|X[k]|² / N", (0, 5, 10, 15), (0, 1), grid=False); b.bars([(k, v) for k, v in enumerate(Xk)], .7, "h1", .7)
f.text(78, 10, "sum = 4", 7.8, bold=True); f.text(142, 10, "=", 10); f.text(206, 10, "sum = 4", 7.8, bold=True); f.save("32A-03")

f = Fig()
xs, h = [1, 0, .7, 0, -.5], [.75 ** n for n in range(9)]
a = f.axes(10, 16, 58, 50, (-.8, 5), (-.9, 1.5), "", "", (0, 2, 4), (), grid=False); a.hline(0, 0, .4); stems(f, a, [(n, v) for n, v in enumerate(xs) if v]); f.text(39, 9, "input *x*[*n*]", 7.5, bold=True)
b = f.axes(92, 16, 58, 50, (-.8, 9), (-.9, 1.5), "", "", (0, 4, 8), (), grid=False); b.hline(0, 0, .4); stems(f, b, list(enumerate(h)), 1.3); f.text(121, 9, "response *h*[*n*]", 7.5, bold=True)
c = f.axes(174, 16, 82, 50, (-.8, 12), (-.9, 1.5), "", "", (0, 4, 8, 12), (), grid=False); c.hline(0, 0, .4); y = np.convolve(xs, h)
for k, v in enumerate(xs):
    if v:
        c.data([(k + n, v * h[n]) for n in range(9)], .7, {0: 1, 2: 2, 4: 3}[k])
stems(f, c, [(n, v) for n, v in enumerate(y[:13])], 1.6); f.text(215, 9, "output *y*[*n*]", 7.5, bold=True); f.text(80, 44, "∗", 14); f.text(162, 44, "=", 12)
f.text(131, 87, "each input sample starts its own copy of *h*; the copies add up", 7.3, ital=True); f.save("32A-04")

f = Fig()
a = f.axes(14, 12, 84, 56, (-1.5, 1.5), (0, 1.3), "time [ms]", "", (-1, 0, 1), (), grid=False); a.data([(-1.5, 0), (-.5, 0), (-.5, 1), (.5, 1), (.5, 0), (1.5, 0)], 1.4); f.arrow(a.X(-.5), a.Y(1.13), a.X(.5), a.Y(1.13), .6, both=True, s=3.6); a.text(0, 1.18, "*T* = 1 ms", "m", size=7)
b = f.axes(140, 12, 114, 56, (-4, 4), (-.3, 1.15), "frequency [kHz]", "", (-4, -3, -2, -1, 0, 1, 2, 3, 4), (), grid=False); b.hline(0, 0, .4); b.curve(sinc, count=400); b.text(1.15, .55, "zeros at 1/*T*,\n2/*T*, …", size=7); f.arrow(104, 40, 132, 40, 1.1); f.arrow(132, 46, 104, 46, 1.1); b.text(-.55, 1.02, "area *T*", "e", size=7); f.save("32A-05")

f = Fig()
sample_count = 32
for i, (q, t) in enumerate(((5, "tone exactly on bin 5"), (5.5, "tone between bins"))):
    x0 = 34 + 122 * i; a = f.axes(x0, 16, 98, 53, (-.7, 15.7), (0, 1.15), "bin k", "amplitude" if i == 0 else "", (0, 5, 10, 15), (0, .5, 1) if i == 0 else (), grid=False); X = np.abs(np.fft.fft(np.cos(2 * pi * q * np.arange(sample_count) / sample_count))) * 2 / sample_count
    a.bars([(k, X[k]) for k in range(16)], .7); f.text(x0 + 49, 10, t, 7.6, bold=True)
    if i:
        a.text(15.5, .72, "leakage", "e", size=7.3, ital=True); print("leak peak", X[5], X[6])
f.save("32A-06")

f = Fig()
n = np.arange(400); x = np.sin(2 * pi * n / 25) + rng.normal(0, 1.5, 400); r = np.array([np.dot(x[:400 - l], x[l:]) / 400 for l in range(80)], dtype=np.float64); r /= r[0]
a = f.axes(14, 9, 100, 60, (0, 150), (-5, 5), "sample", "", (0, 50, 100, 150), (), grid=False); a.data([(k, max(-5, min(5, v))) for k, v in enumerate(x[:151])], .7)
b = f.axes(148, 9, 106, 60, (0, 79), (-.4, 1.05), "shift l", "r[l] / r[0]", (0, 25, 50, 75), (0, .5, 1)); b.hline(0, 0, .5); b.data([(i, float(v)) for i, v in enumerate(r)], 1); b.text(14, .72, "hidden period:\n25 samples", size=7.2); f.arrow(b.X(26), b.Y(.5), b.X(25), b.Y(r[25] + .05), .6, s=4); f.save("32A-07"); print("acf 25", r[25])

# ---------------------------------------------------------------- 32B Digital filters
f = Fig(WIDE)
cx, cy, r_value = 62, 55, 44
f.circle(cx, cy, r_value, "l", 1.1); f.arrow(cx - 56, cy, cx + 60, cy, .6); f.arrow(cx, cy + 52, cx, cy - 53, .6); f.text(cx + 56, cy + 10, "Re *z*", 7.2); f.text(cx - 5, cy - 47, "Im *z*", 7.2, "e")
poles = (("a", .75, 0, "decays"), ("b", .75, 180, "alternates"), ("c", .88, 45, "damped oscillation"), ("d", 1.0, 90, "never ends"), ("e", 1.12, 25, "unstable"))
for k, (n_, rr, ang, t) in enumerate(poles):
    for sg in ((1, -1) if ang % 180 else (1,)):
        px, py = cx + r_value * rr * cos(radians(ang)), cy - sg * r_value * rr * sin(radians(ang)); f.line(px - 2.8, py - 2.8, px + 2.8, py + 2.8, 1.3); f.line(px - 2.8, py + 2.8, px + 2.8, py - 2.8, 1.3)
        if sg == 1:
            f.text(px + (6 if n_ != "a" else 0), py + (-3 if n_ != "a" else -5), n_, 8, "s" if n_ != "a" else "m", bold=True)
    x0 = 140 + 80 * k; a = f.axes(x0, 22, 70, 58, (-.8, 16.5), (-2.4, 2.4) if n_ == "e" else (-1.2, 1.2), "", "", (0, 8, 16), (), grid=False); a.hline(0, 0, .4)
    stems(f, a, [(n, rr ** n * cos(radians(ang * n))) for n in range(17) if abs(rr ** n * cos(radians(ang * n))) <= 2.4], 1.4, .8); f.text(x0 + 35, 14, n_, 9, bold=True); f.text(x0 + 35, 102, t, 7.5, ital=True)
f.save("32B-01")

f = Fig()
f.text(4, 23, "*x*[*n*]", 8, "s"); f.line(24, 20, 44, 20)
for k in range(4):
    x = 34 + 56 * k; f.dot(x, 20, 1.6)
    f.arrow(x, 20, x, 36); f.poly([(x - 8, 36), (x + 8, 36), (x, 50)], .9, 0, "w", True); f.text(x + 12, 46, f"*b*_{k}", 8, "s"); f.arrow(x, 50, x, 65)
    if k < 3:
        f.arrow(x, 20, x + 18, 20, .9); f.box(x + 18, 12, 20, 16, "*z*^{−1}", "g", 7.5); f.line(x + 38, 20, x + 56, 20)
    if k:
        f.junction(x, 70); f.arrow(x - (51 if k > 1 else 56), 70, x - 5, 70)
f.line(34, 65, 34, 70); f.arrow(207, 70, 236, 70); f.text(238, 73, "*y*[*n*]", 8, "s"); f.text(100, 87, "delay line: each tap sees an older sample", 7.3, ital=True); f.save("32B-02")

f = Fig()
f.text(3, 33, "*x*[*n*]", 8, "s"); f.arrow(22, 30, 32, 30); f.box(32, 20, 26, 20, "1 − *a*", "w", 7.5); f.arrow(58, 30, 69, 30); f.junction(74, 30, "l+b+"); f.arrow(79, 30, 118, 30); f.text(110, 25, "*y*[*n*]", 8); f.dot(98, 30, 1.6); f.line(98, 30, 98, 48); f.box(88, 48, 20, 16, "*z*^{−1}", "g", 7.5); f.flow([(98, 64), (98, 72), (86, 72)]); f.poly([(86, 65), (86, 79), (70, 72)], .9, 0, "w", True); f.text(80.5, 74.5, "*a*", 7.5); f.flow([(70, 72), (60, 72), (60, 56), (74, 56), (74, 35)])
f.text(62, 90, "one memory cell, feedback", 7.2, ital=True)
A_ = .8; a = f.axes(150, 9, 104, 60, (-1, 20), (0, 1.3), "sample n", "step response", (0, 5, 10, 15, 20), (0, .63, 1)); stems(f, a, [(n, 1 - A_ ** (n + 1)) for n in range(20)], 1.5, .7); a.hline(1, 1, .5); a.text(-.5, 1.12, "*a* = 0.8: τ = 4.5 *T*_s", size=7.2); f.save("32B-03"); print("tau", -1 / np.log(A_))

f = Fig()
def H(q: float, N: float):
    return 1 if q < 1e-9 else abs(sin(N * pi * q) / (N * sin(pi * q)))
a = f.axes(34, 9, 88, 60, (0, .5), (0, 1.05), "f / f_s", "gain", (0, .2, .4), (0, .5, 1)); a.curve(lambda q: H(q, 5)); a.text(.13, .8, "*N* = 5", size=7.3); a.text(.22, .5, "zeros at\n1/*N*, 2/*N*", size=7)
n = np.arange(60); clean = 1 / (1 + np.exp(-(n - 28) / 3)); x = clean + rng.normal(0, .09, 60); y = np.convolve(x, np.ones(9) / 9)[:60]
b = f.axes(154, 9, 100, 60, (8, 52), (-.35, 1.35), "sample n", "", (10, 20, 30, 40, 50), (), grid=False); b.data([(k, x[k]) for k in range(8, 53)], .6); b.data([(k, y[k]) for k in range(8, 53)], 1.5); f.arrow(b.X(28.3), b.Y(.5), b.X(32), b.Y(.5), .8, s=4); b.text(34, .36, "*N* = 9:\n4 samples late", size=7); f.save("32B-04")

f = Fig()
z0, p0, W0 = (1, -1), (.85 * cexp(1j * radians(50)), .85 * cexp(-1j * radians(50))), radians(75)
cx, cy, r_value = 48, 46, 36; f.circle(cx, cy, r_value, "l", 1); f.line(cx - 44, cy, cx + 44, cy, .5); f.line(cx, cy - 42, cx, cy + 42, .5)
def P(z: complex):
    return (cx + r_value * z.real, cy - r_value * z.imag)
e = cexp(1j * W0)
for z in z0:
    f.line(*P(z + 0j), *P(e), .7, 1); f.circle(*P(z + 0j), 2.6, "w", 1)
for p in p0:
    px, py = P(p); f.line(px, py, *P(e), 1); f.line(px - 2.6, py - 2.6, px + 2.6, py + 2.6, 1.2); f.line(px - 2.6, py + 2.6, px + 2.6, py - 2.6, 1.2)
f.dot(*P(e), 2.4); f.arc(cx, cy, 12, 0, 75, .7); f.text(cx + 19, cy - 4, "Ω", 7.5, bg=True); f.text(P(e)[0] + 4, P(e)[1] - 1, "*e*^{jΩ}", 8, "s")
def Hz(w: float):
    q = cexp(1j * w); return abs((q - 1) * (q + 1)) / abs((q - p0[0]) * (q - p0[1]))
mx = max(Hz(w) for w in span(0, pi, 400)); a = f.axes(138, 9, 112, 60, (0, 180), (0, 1.1), "Ω [°/sample]", "|H|, scaled", (0, 50, 90, 135, 180), (0, .5, 1)); a.curve(lambda d: Hz(radians(d)) / mx); a.dots([(75, Hz(W0) / mx)], 2.3); a.text(68, .9, "pole near the\ncircle: peak", size=7); a.text(176, .42, "zero on the\ncircle: gain 0", "e", size=7); f.save("32B-05")

f = Fig()
fs, sample_count = 1000, 256; t = np.arange(sample_count * 32) / fs; x = rng.normal(0, 1, t.size) + .5 * np.sin(2 * pi * 187.5 * t); w = np.hanning(sample_count); fr = np.fft.rfftfreq(sample_count, 1 / fs)
seg = np.array([2 * np.abs(np.fft.rfft(w * x[i * sample_count:(i + 1) * sample_count])) ** 2 / (fs * (w ** 2).sum()) for i in range(32)], dtype=np.float64); avg = seg.mean(0)
a = f.graph((0, 500), (1e-5, 1), "frequency [Hz]", "S [V²/Hz]", (0, 100, 200, 300, 400, 500), ((1e-4, "10^{−4}"), (1e-2, "10^{−2}"), (1, "1")), logy=True)
f.b.append('<g stroke="#8a8a8a">'); f.poly([(a.X(q), a.Y(max(v, 1.05e-5))) for q, v in zip(fr[1:-1], seg[0][1:-1])], .7); f.b[-1] = f.b[-1].replace('stroke="black"', 'stroke="#8a8a8a"'); f.b.append("</g>"); a.data(list(zip(fr[1:-1], avg[1:-1])), 1.5)
a.text(205, .12, "tone at 188 Hz"); a.text(495, .02, "mean of 32 segments (black)", "e"); a.text(495, 3e-5, "single segment (gray)", "e", bg=True); f.save("32B-06"); print("noise level", cast(np.float64, np.median(avg)), "expected", 2 / fs)

f = Fig()
def sp(q: float):
    return .95 * exp(-(q / 1.15) ** 4)
for i, (t, fmax, tick) in enumerate((("before: *f*_s", 8, ((0, "0"), (2, "*f*_s/8"), (4, "*f*_s/4"), (8, "*f*_s/2"))), ("after the filter", 8, ((0, "0"), (2, ""), (4, ""), (8, "*f*_s/2"))), ("keep every 4th", 2, ((0, "0"), (2, "*f*_s/8"))))):
    x0 = 8 + 87 * i; w_ = 73; a = f.axes(x0, 20, w_, 44, (0, fmax), (0, 1.15), "", "", tick, (), grid=False); f.text(x0 + w_ / 2, 10, t, 7.6, bold=True)
    a.fill([(q, sp(q)) for q in span(0, 2, 60)]); a.curve(sp, 0, 2)
    if i == 0:
        f.poly([(a.X(q), a.Y(.3 + .06 * sin(5 * q))) for q in span(3, 8, 60)], 1); a.fill([(q, .3 + .06 * sin(5 * q)) for q in span(3, 8, 60)], 0, "h1"); a.text(5.5, .45, "noise", "m", size=7)
        a.data([(0, 1.05), (2, 1.05), (2.8, 0)], .9, 1); a.text(2.6, .95, "filter (dashed)", size=7)
    if i < 2:
        f.arrow(x0 + w_ + 2, 44, x0 + w_ + 12, 44, .9, s=4)
f.text(131, 87, "without the filter, the noise would fold into the signal band", 7.3, ital=True); f.save("32B-07")
