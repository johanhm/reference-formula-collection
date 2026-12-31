"""Draw the radio and antenna figures of sheet 28C."""
from math import cos, log10, pi, sin, sqrt

import numpy as np
from figkit import Fig, span
from scipy.special import erfc

rng = np.random.default_rng(1)
f = Fig()
f.line(24, 46, 244, 46)
def X(d: float):
    return 134 + d * 3.4
for d in (-30, -20, -10, 0, 10, 20, 30):
    f.line(X(d), 43, X(d), 49, .8); f.text(X(d), 38, f"{d:+d}".replace("-", "−").replace("+0", "0"), 7.5); r = 10 ** (d / 10); f.text(X(d), 60, f"{r:g}", 7.5)
f.text(134, 24, "decibels [dB]", 7.5, bold=True); f.text(134, 74, "power ratio", 7.5, bold=True); f.text(134, 90, "+3 dB ≈ ×2 power;  +6 dB ≈ ×2 voltage;  +20 dB = ×10 voltage", 7.5); f.save("28C-01")

f = Fig()
f.dot(52, 48, 2.5); f.circle(52, 48, 22, None, .7, 1)
f.poly([(52 + (44 * abs(cos(t)) ** 4 if cos(t) > 0 else 10 * abs(cos(3 * t))) * 1.6 * cos(t), 48 - (44 * abs(cos(t)) ** 4 if cos(t) > 0 else 10 * abs(cos(3 * t))) * 1.6 * sin(t)) for t in span(0, 2 * pi, 200)], 1.2)
f.arrow(52, 48, 128, 48, .7); f.text(136, 24, "dashed: ideal point source, gain 1 (0 dBi)", 7.5, "s"); f.text(136, 44, "solid: same power, focused into a beam", 7.5, "s"); f.text(136, 64, "side lobes to the back and sides", 7.5, "s"); f.text(136, 84, "half-wave dipole: 2.15 dBi", 7.5, "s"); f.save("28C-02")

f = Fig()
a = f.graph((1, 1e4), (20, 140), "distance [m]", "path loss [dB]", [(10.0 ** e, f"10^{e}" if e else "1") for e in range(5)], (40, 80, 120), logx=True)
for i, (g, s, y) in enumerate(((.868, "868 MHz", 48), (2.4, "2.4 GHz", 70), (77, "77 GHz", 104))):
    def L(d: float, g: float = g):
        return 20 * log10(4 * pi * d * g * 1e9 / 299792458)
    a.curve(L, dash=i); a.text(70, L(70) + (8 if i else -14), s, "e" if i else "s")
f.save("28C-03")

f = Fig()
f.poly([(20, 34), (34, 26), (34, 58), (20, 50)], .9, 0, "g", True); f.text(26, 74, "radar", 7.5)
for r in (18, 34, 50):
    f.arc(40, 42, r, -24, 24, .8)
f.rect(196, 32, 34, 14, "gg", r=4); f.rect(203, 24, 18, 9, "g", r=3); f.dot(203, 48, 4); f.dot(223, 48, 4)
for r in (14, 28):
    f.arc(194, 40, r, 156, 204, .6, 1)
f.arrow(100, 66, 150, 66); f.text(125, 62, "power falls as 1/*R*^2", 7.5); f.arrow(150, 80, 100, 80, .9, 1); f.text(125, 91, "echo falls by another 1/*R*^2", 7.5); f.text(213, 68, "target, area σ", 7.5); f.save("28C-04")

f = Fig()
a = f.axes(34, 9, 128, 63, (0, 3), (0, 1.15), "time", "frequency", (), ())
for k in range(3):
    a.data([(k, 0), (k + 1, 1)], 1.3); a.data([(k + .16, 0), (k + 1, .84)], 1, 1)
a.arrow(1.62, .62, 1.62, .46, both=True, s=3); a.text(1.5, .06, "*f*_b ∝ distance", "m", size=7.5, bg=True)
f.text(174, 22, "solid: sent sweep", 7.5, "s"); f.text(174, 36, "dashed: echo", 7.5, "s"); f.text(174, 56, "phase change from sweep\nto sweep gives the speed", 7.5, "s"); f.save("28C-05")

f = Fig()
for k in range(6):
    x = 22 + 14 * k; f.line(x, 74, x, 62, 1.1); f.poly([(x - 4, 58), (x + 4, 58), (x, 64)], .9, 0, "w", True); f.text(x, 84, f"{k}φ" if k > 1 else ("0" if k == 0 else "φ"), 7)
for q in (0, 1, 2):
    f.line(20 + 7 * q, 50 - 13 * q, 98 + 7 * q, 32 - 13 * q, .8, 1)
f.arrow(62, 40, 72, 8, 1.2)
a = f.axes(150, 9, 102, 63, (-90, 90), (-30, 0), "angle [°]", "", (-90, 0, 90), (-20, 0))
def af(t: float, n: int = 8, s0: float = sin(pi / 9)):
    return 20 * log10(max(abs(sin(n * pi / 2 * (sin(t * pi / 180) - s0)) / (n * sin(pi / 2 * (sin(t * pi / 180) - s0)) + 1e-12)), 1e-3))
a.curve(lambda t: max(af(t), -30), w=1, count=600); a.text(-86, -5, "beam at 20°"); f.save("28C-06")

f = Fig()
x = 14
for i, (s, g, n, tot) in enumerate((("amplifier", "+20 dB", "1.0 dB", "1.0 dB"), ("filter", "−2 dB", "2.0 dB", "1.0 dB"), ("mixer", "−7 dB", "7.0 dB", "1.3 dB"))):
    f.arrow(x, 38, x + 20, 38); f.box(x + 20, 24, 50, 28, s, "g" if i == 0 else "w", 8, bold=(i == 0)); f.text(x + 45, 17, f"gain {g}", 7.5); f.text(x + 45, 64, f"NF {n}", 7.5); f.text(x + 45, 80, f"total {tot}", 7.5, bold=True); x += 70
f.arrow(x, 38, x + 24, 38); f.save("28C-07")

f = Fig()
a = f.axes(30, 6, 66, 66, (-4.4, 4.4), (-4.4, 4.4), "I", "", (), ())
for i in (-3, -1, 1, 3):
    for q in (-3, -1, 1, 3):
        for _ in range(7):
            f.circle(a.X(i + rng.normal(0, .22)), a.Y(q + rng.normal(0, .22)), .7, "k", 0)
f.text(24, 39, "Q", 7.5)
b = f.axes(146, 6, 106, 66, (0, 20), (1e-6, 1), "E_b/N_0 [dB]", "", (0, 5, 10, 15, 20), [(10.0 ** -e, f"10^{{−{e}}}" if e else "1") for e in (0, 2, 4, 6)], logy=True)
def Q(x: float):
    return .5 * erfc(x / sqrt(2))
b.curve(lambda d: Q(sqrt(2 * 10 ** (d / 10)))); b.curve(lambda d: .75 * Q(sqrt(.8 * 10 ** (d / 10))), dash=1)
b.text(6.8, 1e-5, "QPSK", "e"); b.text(12.5, 1e-2, "16-QAM"); f.save("28C-08")
