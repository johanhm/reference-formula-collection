"""Draw the statistical-mechanics figures of sheet 22C."""
import random
from math import comb, exp, pi

from figkit import Fig, Point
from scipy.constants import k, u

f = Fig()
a = f.graph((0, 5), (0, 1), "energy E / (k_B T_1)", "population ratio", yt=(0, .5, 1))
a.curve(lambda e: exp(-e)); a.curve(lambda e: exp(-e / 2.5), dash=1)
a.text(1.0, .22, "T_1", "e"); a.text(2.55, .5, "2.5 T_1: higher states fill up")
f.save("22C-01")

f = Fig()
a = f.graph((0, 3), (0, 1), "k_B T / Δ", "", yt=(0, .5, 1))
a.curve(lambda t: 1 / (exp(1 / t) + 1), .02); a.curve(lambda t: (1 / t) ** 2 * exp(1 / t) / (exp(1 / t) + 1) ** 2 if t > .02 else 0, .021, dash=1)
a.text(1.6, .62, "mean energy U/Δ → ½"); a.text(1.0, .22, "heat capacity C/k_B (dashed)")
f.save("22C-02")

f = Fig()
a = f.graph((0, 100), (0, .09), "molecules in the left half (of 100)", "probability", (0, 25, 50, 75, 100), ((0, "0"), (.04, "0.04"), (.08, "0.08")))
a.bars([(i, comb(100, i) / 2 ** 100) for i in range(101)], 1, "g", .4)
a.text(4, .066, "all 100 on one side:\nprobability 10^{−30}"); a.text(63, .066, "even split: most\narrangements")
f.save("22C-03")

f = Fig()
a = f.graph((0, 1600), (0, 2.2), "speed [m/s]", "density [10^{−3} s/m]", yt=(0, 1, 2))
for T, d in ((300, 0), (1000, 1)):
    m = 28.0134 * u
    a.curve(lambda v, *, T = T, m = m: 4 * pi * (m / (2 * pi * k * T)) ** 1.5 * v * v * exp(-m * v * v / (2 * k * T)) * 1e3, dash=d)
a.text(560, 1.85, "nitrogen at 300 K, mean 476 m/s"); a.text(980, 1.05, "1000 K")
f.save("22C-04")

f = Fig()
for x, s, n in ((34, "translation", "3 × ½"), (112, "rotation", "+ 2 × ½"), (190, "vibration", "+ 2 × ½ (hot)")):
    for dx in (-12, 12):
        f.node(x + 14 + dx, 40, 7, "", "g")
    f.line(x + 9, 40, x + 19, 40, 2)
    f.text(x + 14, 80, s, 8, bold=True); f.text(x + 14, 91, n, 7.5)
f.arrow(48, 28, 48, 10); f.arrow(68, 40, 86, 40); f.arrow(56, 50, 66, 62)
f.arc(126, 40, 24, 30, 150, .9, arrow=True); f.arc(126, 40, 24, 210, 330, .9, arrow=True)
f.arrow(182, 40, 170, 40, both=True); f.arrow(226, 40, 238, 40, both=True)
f.save("22C-05")

f = Fig()
a = f.graph((-4, 4), (0, 2.4), "(E − µ) / (k_B T)", "mean occupancy", yt=(0, 1, 2))
a.curve(lambda x: 1 / (exp(x) + 1)); a.curve(lambda x: 1 / (exp(x) - 1) if x > .01 else 99, .01, dash=1); a.curve(lambda x: exp(-x), dash=2)
a.text(-3.8, 1.08, "fermions: never above 1"); a.text(.72, 1.35, "bosons (dashed)"); a.text(-.95, 2.15, "classical (dotted)", "e")
f.save("22C-06")

random.seed(5)
f = Fig()
f.rect(8, 6, 110, 82)
x, y, pts = 62.0, 46.0, list[Point]()
for _ in range(420):
    x = min(max(x + random.gauss(0, 3.0), 12), 114); y = min(max(y + random.gauss(0, 3.0), 10), 84); pts.append((x, y))
f.poly(pts, .5); f.circle(*pts[0], 3, "w"); f.dot(*pts[-1], 3)
a = f.axes(168, 9, 84, 63, (0, 10), (0, 10), "time", "⟨x^2⟩", (), ())
a.curve(lambda t: t); a.text(1, 8.4, "grows as 2 D t")
f.save("22C-07")

f = Fig()
a = f.graph((1, 1e24), (1e-13, 1), "number of particles N", "relative swing", [(10.0 ** e, f"10^{{{e}}}") for e in (0, 6, 12, 18, 24)], [(10.0 ** e, f"10^{{−{-e}}}" if e else "1") for e in (-12, -8, -4, 0)], logx=True, logy=True)
a.curve(lambda n: n ** -.5); a.dots([(100, .1), (1e22, 1e-11)]); a.text(260, .12, "100 particles: 10%"); a.text(3e20, 1e-12, "a gram of matter: 10^{−11}", "e")
f.save("22C-08")
