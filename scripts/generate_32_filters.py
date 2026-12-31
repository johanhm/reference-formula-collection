"""Draw the filter-design (32C) and time-frequency (32D) figures from the actual filters."""

from __future__ import annotations

from collections.abc import Callable, Iterable
from math import cos, exp, pi, sin, sqrt

import numpy as np
from figkit import Fig, Point, Tick, span
from numpy.typing import ArrayLike, NDArray
from scipy import signal

rng = np.random.default_rng(4)


def mag(b: ArrayLike, a: ArrayLike, w: NDArray[np.float64]) -> NDArray[np.float64]:
    _, h = signal.freqs(np.asarray(b, dtype=np.float64), np.asarray(a, dtype=np.float64), w)
    return np.abs(h)


# 32C-01 Four basic responses.
f = Fig()
filter_responses: tuple[tuple[str, Callable[[float], float]], ...] = (
    ("low-pass", lambda w: 1 / sqrt(1 + w ** 4)),
    ("high-pass", lambda w: w * w / sqrt(1 + w ** 4)),
    ("band-pass", lambda w: 1 / sqrt(1 + (2 * (w - 1 / w)) ** 2)),
    ("notch", lambda w: abs(w - 1 / w) * 2 / sqrt(1 + (2 * (w - 1 / w)) ** 2)),
)
for i, (s, fn) in enumerate(filter_responses):
    a = f.axes(14 + 63 * i, 16, 54, 52, (.1, 10), (0, 1.1), "", "", ((1, "f_0"),), (), logx=True)
    a.curve(fn); f.text(41 + 63 * i, 10, s, 7.5, bold=True)
f.text(131, 91, "horizontal: frequency (log), vertical: gain", 7.5, ital=True)
f.save("32C-01")

w = np.logspace(-1, 1, 400)


def bode(filters: Iterable[tuple[ArrayLike, ArrayLike]], labels: Iterable[tuple[float, float, str] | tuple[float, float, str, str]], yr: Point =(-60, 5), yt: Iterable[Tick] =(-60, -40, -20, 0)):
    f = Fig()
    a = f.graph((.1, 10), yr, "frequency f / f_c", "gain [dB]", ((.1, "0.1"), (1, "1"), (10, "10")), yt, logx=True)
    for i, (b, c) in enumerate(filters):
        a.data([(x, 20 * np.log10(max(m, 1e-9))) for x, m in zip(w, mag(b, c, w))], dash=i)
    for label in labels:
        x, y, s = label[:3]
        a.text(x, y, s, label[3] if len(label) == 4 else "s")
    return f, a


f, a = bode([signal.butter(n, 1, analog=True) for n in (1, 2, 4)], [(4.6, -7.5, "n = 1"), (6.2, -24, "n = 2"), (2.0, -44, "n = 4", "e"), (.12, -12, "−3 dB at *f*_c for every order")]); a.hline(-3, 1, .5); f.save("32C-02")
f, a = bode([signal.cheby1(4, 1, 1, analog=True), signal.butter(4, 1, analog=True)], [(.12, -14, "1 dB ripple in the passband"), (2.0, -50, "Chebyshev", "e"), (3.0, -30, "Butterworth (dashed)")]); f.save("32C-03")

f = Fig()
a = f.graph((0, 14), (0, 1.25), "time × ω_c", "step response", yt=(0, .5, 1))
for i, ba in enumerate((signal.bessel(4, 1, analog=True, norm="mag"), signal.butter(4, 1, analog=True), signal.cheby1(4, 1, 1, analog=True))):
    t, y = signal.step(signal.TransferFunction(*ba), T=np.linspace(0, 14, 300)); a.data(list(zip(t, y)), dash=i)
a.text(5.6, .55, "Bessel: no overshoot (solid)"); a.text(5.6, .38, "Butterworth: 11% (dashed)"); a.text(5.6, .21, "Chebyshev: rings longest (dotted)"); f.save("32C-04")

f = Fig()
fs = 1000
a = f.graph((0, 100), (0, 1.1), "frequency [Hz]", "gain", (0, 25, 50, 75, 100), (0, .5, 1))
for i, Q in enumerate((30, 5)):
    b, c = signal.iirnotch(50, Q, fs); wz, h = signal.freqz(b, c, np.linspace(.1, 100, 900), fs=fs); a.data(list(zip(wz, abs(h))), dash=i)
a.text(54, .3, "Q = 30: narrow"); a.text(43, .3, "Q = 5: wide", "e"); f.save("32C-05")

f = Fig()
a = f.axes(30, 9, 96, 63, (-20, 20), (-.08, .28), "sample", "coefficient", (-20, 0, 20), (0, .2))
h = signal.firwin(41, .125, window="hamming", fs=1)
for k, v in enumerate(h):
    f.line(a.X(k - 20), a.Y(0), a.X(k - 20), a.Y(v), 1.2)
a.hline(0, 0, .5)
a = f.axes(166, 9, 86, 63, (0, .5), (-90, 5), "f / f_s", "", (0, .125, .25, .5), (-80, -40, 0))
for win, d in (("hamming", 0), ("boxcar", 2)):
    wz, H = signal.freqz(signal.firwin(41, .125, window=win, fs=1), 1, 500, fs=1); a.data([(x, max(20 * np.log10(abs(v) + 1e-9), -89)) for x, v in zip(wz, H)], .9 if d == 0 else .8, d)
a.text(.24, -12, "no window (dotted)", size=6.8); f.save("32C-06")

f = Fig()
f.text(12, 34, "*x*_k", 9); f.arrow(20, 31, 44, 31); f.junction(50, 31); f.line(55, 31, 206, 31); f.junction(180, 31); f.arrow(185, 31, 236, 31); f.text(248, 34, "*y*_k", 9)
f.box(106, 36, 18, 13, "z^{−1}", "w", 7); f.box(106, 62, 18, 13, "z^{−1}", "w", 7); f.line(115, 31, 115, 36); f.line(115, 49, 115, 62); f.line(115, 75, 115, 82); f.dot(115, 31); f.dot(115, 56); 
for y, c, d in ((56, "−*a*_1", "*b*_1"), (82, "−*a*_2", "*b*_2")):
    f.line(115, y, 180, y); f.line(115, y, 50, y); f.text(82, y - 3, c, 8); f.text(148, y - 3, d, 8)
f.arrow(50, 82, 50, 36); f.arrow(180, 82, 180, 36); f.text(148, 28, "*b*_0", 8); f.dot(50, 56); f.dot(180, 56)
f.save("32C-07")

f = Fig()
a = f.graph((0, 100), (-.4, 3), "sample", "signal", yt=(0, 1, 2))
x = np.where(np.arange(101) > 50, 1.6, .5) + rng.normal(0, .05, 101); x[[14, 33, 71, 88]] = (2.7, 1.9, 2.9, .1)
a.data(list(enumerate(x)), .5); a.data(list(enumerate(signal.medfilt(x, 5))), 1.4); a.data(list(enumerate(np.convolve(np.pad(x, 4, "edge"), np.ones(9) / 9, "valid"))), 1, 1)
a.text(17, 2.55, "outliers"); a.text(48, 2.1, "median: keeps the edge", "e"); a.text(54, .35, "average (dashed): smears it"); f.save("32C-08")

# ---- 32D
f = Fig()
a = f.axes(34, 6, 100, 66, (0, 2), (0, 200), "time [s]", "frequency [Hz]", (0, 1, 2), (0, 100, 200), grid=False)
t = np.arange(0, 2, 1 / 800); x = signal.chirp(t, 20, 2, 170) + .7 * np.sin(2 * pi * 120 * t) * ((t > .4) & (t < .9))
F, T, z = signal.stft(x, 800, nperseg=128, noverlap=96)
z = np.abs(z) / np.abs(z).max(); dt, df = T[1] - T[0], F[1] - F[0]
for i, fr in enumerate(F):
    for j, tt in enumerate(T):
        if z[i, j] > .13 and fr <= 197 and 0 < tt < 1.98:
            g = int(235 - 235 * min(z[i, j] * 1.1, 1)); f.rect(a.X(tt - dt / 2), a.Y(fr + df / 2), a.w * dt / 2 + .1, a.h * df / 200 + .1, f"#{g:02x}{g:02x}{g:02x}", 0)
f.text(146, 24, "rising line: a sweep", 7.5, "s"); f.text(146, 40, "short bar: a 120 Hz tone\nfrom 0.4 to 0.9 s", 7.5, "s"); f.text(146, 68, "a plain spectrum would\nlose the timing", 7.5, "s"); f.save("32D-01")

f = Fig()
for i, (sg, s) in enumerate(((.35, "short in time: wide band"), (1.4, "long in time: narrow band"))):
    y = 26 + 44 * i
    f.poly([(66 + 12 * u, y - 14 * exp(-u * u / (2 * sg ** 2)) * cos(9 * u)) for u in span(-4.5, 4.5, 260)], .9)
    f.poly([(190 + 14 * v, y + 12 - 24 * exp(-v * v * sg ** 2 * .5 * 4)) for v in span(-4, 4, 120)], 1)
    f.arrow(124, y, 134, y); f.text(128, y + 22, s, 7.5, bold=True)
f.text(66, 8, "signal", 7.5, ital=True); f.text(190, 8, "spectrum", 7.5, ital=True); f.save("32D-02")

f = Fig()
def mor(u: float):
    return exp(-u * u / 2) * cos(5 * u)
for x0, s, name in ((44, 6, "small scale *a*:\nfast details"), (128, 13, "large scale *a*:\nslow trends")):
    f.poly([(x0 + s * u, 34 - 20 * mor(u)) for u in span(-3.2, 3.2, 200)], 1.1); f.text(x0, 72, name, 7.5)
f.line(180, 10, 180, 86, .5)
for r in range(4):
    m = 2 ** r
    for q in range(m):
        f.rect(190 + 60 / m * q, 63 - 17 * r, 60 / m, 17, "g" if (q + r) % 3 == 0 else "w", .6)
f.text(220, 90, "time", 7.5); f.text(255, 46, "frequency", 7.5, rot=-90); f.save("32D-03")

f = Fig()
a = f.graph((0, 10), (0, 1.2), "frequency", "power, gain", (), (0, 1))
def Sx(v: float):
    return 1 / (1 + (v / 2.2) ** 4)
Sn = .22
a.fill([(v, Sn) for v in (0, 10)], fill="g"); a.curve(Sx); a.curve(lambda v: Sx(v) / (Sx(v) + Sn), dash=1)
a.text(.25, .08, "noise power"); a.text(1.3, 1.08, "signal power"); a.text(4.0, .5, "Wiener gain (dashed): pass where\nthe signal dominates"); f.save("32D-04")

f = Fig()
p = signal.chirp(np.arange(60) / 60, 1, 1, 9); r = rng.normal(0, .9, 300); r[150:210] += p
out = np.correlate(r, p, "same"); out = out / np.abs(out).max()
f.poly([(12 + .78 * i, 24 - 5 * v) for i, v in enumerate(r)], .5); f.poly([(12 + .78 * i, 80 - 26 * v) for i, v in enumerate(out)], .9)
f.text(12, 45, "noisy echo above; filter output below", 7.5, "s", ital=True); f.text(170, 60, "clear peak: the echo is here", 7.5, "s"); f.save("32D-05")

f = Fig()
f.text(10, 27, "*x*_k", 9); f.arrow(20, 24, 70, 24); f.box(70, 12, 58, 24, "filter *w*_k", "w", 8); f.arrow(128, 24, 180, 24); f.text(150, 19, "*y*_k", 8.5); f.junction(186, 24, "l−t+"); f.arrow(186, 4, 186, 19); f.text(200, 8, "wanted *d*_k", 8, "s")
f.arrow(191, 24, 240, 24); f.text(250, 27, "*e*_k", 9); f.flow([(216, 24), (216, 66), (99, 66), (99, 36)]); f.dot(216, 24); f.text(158, 61, "error adjusts the weights", 7.5, ital=True); f.line(82, 44, 112, 6, .8); f.head(82, 44, 113, 5); f.save("32D-06")

f = Fig()
a = f.graph((0, 1), (-1.2, 1.2), "time [s]", "signal", yt=(-1, 0, 1))
def env(t: float):
    return .55 + .4 * sin(2 * pi * 2 * t)
a.curve(lambda t: env(t) * cos(2 * pi * 40 * t), w=.6, count=900); a.curve(env, dash=1); a.curve(lambda t: -env(t), dash=1); a.text(.32, .95, "envelope (dashed)"); f.save("32D-07")

f = Fig()
rows = (("steady hum at one frequency", "notch"), ("random noise above the signal band", "low-pass, Butterworth"), ("pulse shape must survive", "Bessel or linear-phase FIR"), ("single wrong samples", "median"), ("known pulse in noise", "matched filter"), ("noise changes over time", "adaptive (LMS)"), ("motion model available", "Kalman filter, see 33E"))
f.text(8, 9, "situation", 7.5, "s", bold=True); f.text(150, 9, "first choice", 7.5, "s", bold=True); f.line(6, 12.5, 256, 12.5, .7)
for i, (s, c) in enumerate(rows):
    y = 22.5 + 11.4 * i; f.text(8, y, s, 7.5, "s"); f.text(150, y, c, 7.5, "s"); f.line(6, y + 3, 256, y + 3, .25)
f.save("32D-08")
