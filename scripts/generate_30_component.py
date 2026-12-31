"""Draw the component-engineering figures (30R1 to 30R8). Curves are computed from the formulas on the cards."""

from __future__ import annotations

import itertools
import random
from collections.abc import Iterable, Sequence
from math import comb, erf, exp, log, log10, pi, sin, sqrt

from figkit import WIDE, Fig, Point, span

K_EV = 8.617333e-5  # Boltzmann constant in eV/K


def table(f: Fig, x: float, y: float, cols: Sequence[tuple[float, str]], rows: Iterable[Sequence[object]], size: float =7, rh: float =11.8, bold0: bool =False, lines: bool =True):
    """Ruled table; cols holds (width, anchor) and the first row is the header."""
    X = [x]
    for w, _ in cols:
        X.append(X[-1] + w)
    for r, row in enumerate(rows):
        Y = y + r * rh
        for k, cell in enumerate(row):
            w, a = cols[k]
            f.text({"s": X[k] + 3, "m": X[k] + w / 2, "e": X[k + 1] - 3}[a], Y + rh / 2 + size * .32, cell, size, a, bold=(r == 0 or (bold0 and k == 0)))
        if r == 0:
            f.line(x, Y + rh, X[-1], Y + rh, .9)
        elif lines:
            f.line(x, Y + rh, X[-1], Y + rh, .3)
    return f


def arrhenius(ea: float, tu: float, ts: float):
    return exp(ea / K_EV * (1 / (tu + 273.15) - 1 / (ts + 273.15)))


def norm_cdf(z: float):
    return .5 * (1 + erf(z / sqrt(2)))


# ---------------------------------------------------------------- 30R1 Component reliability
f = Fig()
a = f.graph((0, 20), (0, 100), "time in use [years]", "failure rate [FIT]", (0, 5, 10, 15, 20), (0, 50, 100))
def early_30r1_01(t: float):
    return 26 * max(t, .02) ** -.6
def rnd_30r1_01(t: float):
    return 12
def wear_30r1_01(t: float):
    return 6 * 6 * (t / 17) ** 5
early, rnd, wear = early_30r1_01, rnd_30r1_01, wear_30r1_01
f.rect(a.X(3), a.y, a.X(15) - a.X(3), a.h, "l", 0)
a.curve(lambda t: early(t) + rnd(t) + wear(t), .1, 20, 1.5); a.curve(early, .1, 20, .8, 1); a.curve(wear, 0, 20, .8, 2); a.hline(12, 3, .6)
a.vline(15, 0, .7); a.text(1.7, 78, "early failures:", bold=True); a.text(1.7, 66, "defects, β < 1"); a.text(9, 44, "useful life:", "m", bold=True); a.text(9, 32, "random, β ≈ 1", "m")
a.text(14.6, 84, "required life", "e"); a.text(15.4, 84, "wear-out:", bold=True); a.text(15.4, 72, "β > 1"); f.save("30R1-01")

f = Fig()
a = f.graph((0, 3), (0, 1.05), "time t / MTTF", "share surviving", (0, .5, 1, 1.5, 2, 2.5, 3), ((0, "0"), (.5, "50%"), (1, "100%")))
a.curve(lambda t: exp(-t)); a.curve(lambda t: 1 - t, 0, 1, .8, 1); f.line(a.X(1), a.Y(0), a.X(1), a.Y(exp(-1)), .7, 1); f.line(a.X(0), a.Y(exp(-1)), a.X(1), a.Y(exp(-1)), .7, 1); a.dots([(1, exp(-1))], 2.2)
a.text(1.07, .42, "37% survive to the MTTF"); a.text(.42, .82, "*R* = e^{−λt}"); a.text(.08, .12, "approx. 1 − λt"); f.save("30R1-02")
assert abs((1 - exp(-1000e-9 * 8000)) - .00797) < 1e-4

rng = random.Random(4)
f = Fig()
def W(F: float):
    return log(-log(1 - F))
a = f.graph((100, 10000), (W(.01), W(.995)), "life [cycles]", "failed", ((100, "100"), (1000, "1000"), (10000, "10 000")), ((W(.01), "1%"), (W(.1), "10%"), (W(.632), "63%"), (W(.99), "99%")), logx=True)
beta, eta = 3.0, 2000.0
life = sorted(eta * (-log(1 - rng.random())) ** (1 / beta) for _ in range(12))
a.curve(lambda t: beta * log(t / eta)); a.curve(lambda t: log(t / 4000), dash=1, w=.9); a.dots([(t, W((i + .7) / 12.4)) for i, t in enumerate(life)], 1.8, "w")
b10 = eta * .10536 ** (1 / beta); f.line(a.X(b10), a.Y(W(.01)), a.X(b10), a.Y(W(.1)), .7, 2); f.line(a.X(eta), a.Y(W(.01)), a.X(eta), a.Y(W(.632)), .7, 2)
a.text(b10 * 1.03, W(.03), "*B*_{10} = 945", size=6.8); a.text(eta * 1.06, W(.014), "η = 2000"); a.text(3200, W(.92), "wear-out, β = 3"); a.text(112, W(.15), "random, β = 1"); f.save("30R1-03")
assert abs(b10 - 945) < 2

f = Fig()
a = f.graph((1e6, 1e9), (1, 5000), "equivalent device hours T", "upper bound [FIT]", logx=True, logy=True)
for conf, d in ((.95, 1), (.6, 0)):
    a.curve(lambda T, *, conf = conf: -log(1 - conf) / T * 1e9, dash=d)
T0 = 231 * 1000 * arrhenius(.7, 55, 125); lam = -log(.4) / T0 * 1e9
f.line(a.X(T0), a.Y(1), a.X(T0), a.Y(lam), .7, 2); f.line(a.X(1e6), a.Y(lam), a.X(T0), a.Y(lam), .7, 2); a.dots([(T0, lam)], 2.2)
a.text(2.1e7, 160, "95% confidence (dashed)", bg=True); a.text(4e7, 1.6, "60% (solid)"); a.text(1.2e6, 8, "231 parts · 1000 h · 78"); a.text(1.2e6, 3, "= 1.8·10^7 h: 51 FIT"); f.save("30R1-04")
assert abs(lam - 51) < 1 and abs(arrhenius(.7, 55, 125) - 77.6) < .5

f = Fig()
a = f.graph((55, 175), (1, 5000), "stress temperature [°C]", "acceleration A_F", (55, 85, 125, 150, 175), logy=True)
for ea, d in ((.5, 2), (.7, 0), (.9, 1)):
    a.curve(lambda t, *, ea = ea: arrhenius(ea, 55, t), dash=d);
a.dots([(125, arrhenius(.7, 55, 125))], 2.2); a.vline(125, 2, .6, y1=77.6); a.text(127, 5, "78 at 125 °C"); a.text(119, 900, "*E*_a = 0.9 eV", "e"); a.text(151, 480, "0.7 eV", bg=True); a.text(152, 19, "0.5 eV"); f.save("30R1-05")

f = Fig()
a = f.graph((20, 250), (100, 1e6), "temperature swing ΔT [K]", "cycles to failure", ((20, "20"), (50, "50"), (100, "100"), (200, "200")), logx=True, logy=True)
a.curve(lambda d: 1000 * (205 / d) ** 2); a.curve(lambda d: 1000 * (205 / d) ** 4, dash=1); a.dots([(205, 1000), (60, 1000 * (205 / 60) ** 2)], 2.2); f.line(a.X(60), a.Y(100), a.X(60), a.Y(11674), .7, 2)
a.text(192, 330, "test: 1000 cycles, 205 K", "e"); a.text(56, 5200, "11 700 cycles in use", "e", bg=True); a.text(70, 1.6e5, "bond wire, *m* = 4"); a.text(24, 28000, "solder, *m* = 2", bg=True); f.save("30R1-06")
assert abs((205 / 60) ** 2 - 11.67) < .02

f = Fig()
def peck(rh: float, t: float):
    return (85 / rh) ** 3 * arrhenius(.7, t, 85)
a = f.graph((30, 85), (.1, 200), "relative humidity in use [%]", "years", (30, 40, 50, 60, 70, 85), ((.1, "0.1"), (1, "1"), (10, "10"), (100, "100")), logy=True)
for t, d in ((30, 1), (40, 0), (60, 2)):
    a.curve(lambda rh, *, t = t: peck(rh, t) * 1000 / 8760, dash=d)
y40 = peck(60, 40) * 1000 / 8760; a.dots([(60, y40)], 2.2); a.text(40, 54, "30 °C", "m", bg=True); a.text(40, 23, "40 °C", "m", bg=True); a.text(40, 4.8, "60 °C", "m", bg=True); a.text(62, 62, "40 °C, 60%: 8.4 years"); a.arrow(67, 52, 60.7, 11, w=.6, s=4); f.save("30R1-07")
assert abs(y40 - 8.4) < .1

f = Fig()
prof = ((25, 1600), (60, 3200), (90, 2400), (110, 640), (125, 160)); eq = [h / arrhenius(.7, t, 125) for t, h in prof]
for i, (vals, ttl, top) in enumerate((([h for _, h in prof], "hours in the vehicle", 3600), (eq, "same damage as hours at 125 °C", 500))):
    x0 = 12 + 128 * i; f.text(x0 + 55, 9, ttl, 7.5, bold=True); f.line(x0, 72, x0 + 112, 72, .8)
    for k, v in enumerate(vals):
        h = 52 * v / top; f.rect(x0 + 5 + 21.5 * k, 72 - h, 16, h, "g" if i == 0 else "h1"); f.text(x0 + 13 + 21.5 * k, 69.5 - h, f"{v:.0f}", 6.8); f.text(x0 + 13 + 21.5 * k, 80, f"{prof[k][0]}", 7)
    f.text(x0 + 56, 90, "junction temperature [°C]", 7)
f.save("30R1-08"); print(f"30R1-08 equivalent hours {sum(eq):.0f}, shares {[round(v) for v in eq]}")

# ---------------------------------------------------------------- 30R2 Power devices
f = Fig()
a = f.graph((0, 200), (0, 700), "time [ns]", "V_{DS} [V]", (0, 50, 100, 150, 200), (0, 200, 400, 650))
def ring(t: float):
    return 0 if t < 30 else 400 * (t - 30) / 20 if t < 50 else 400 + 60 * exp(-(t - 57) / 40) * sin(2 * pi * (t - 50) / 28) / sin(2 * pi * 7 / 28) if t > 57 else 400 + 60 * sin(2 * pi * (t - 50) / 28)
a.curve(ring, count=400); a.hline(650, 0, 1.1); a.hline(520, 1, .8); a.hline(400, 2, .5); a.text(4, 590, "rating 650 V"); a.text(4, 465, "80%: 520 V")
f.arrow(a.X(150), a.Y(500), a.X(63), a.Y(466), .6); a.text(152, 462, "overshoot 60 V", bg=True); a.text(110, 200, "supply 400 V, 20 nH, 3 A/ns"); f.save("30R2-01")

f = Fig()
rows = (("tantalum capacitor (MnO_2), voltage", 50), ("ceramic capacitor class II, voltage", 60), ("chip resistor, power", 60), ("diode, reverse voltage", 75), ("MOSFET, V_{DS} and V_{GS}", 80), ("aluminum electrolytic, voltage", 85))
for k, (s, v) in enumerate(rows):
    y = 4 + 13 * k; f.text(130, y + 8, s, 7.3, "e"); f.rect(136, y, 100, 10, "w", .5); f.rect(136, y, v, 10, "g", .8); f.text(136 + v - 3, y + 7.6, f"{v}%", 7, "e")
f.text(136, 90, "0", 7); f.text(258, 90, "100% of the rating", 7, "e"); f.save("30R2-02")

f = Fig()
a = f.graph((.1, 200), (.3, 1000), "V_{DS} [V]", "I_D [A]", ((.1, "0.1"), (1, "1"), (10, "10"), (100, "100")), ((1, "1"), (10, "10"), (100, "100"), (1000, "1000")), logx=True, logy=True)
RON, IMAX, VMAX, DT, RTH = .010, 400, 100, 125, .5
zth = {"DC": 1.0, "10 ms": .55, "1 ms": .18, "0.1 ms": .055}
for s, z in zth.items():
    P = DT / (RTH * z); v0 = max(P / IMAX, sqrt(P * RON)); i0 = min(IMAX, P / v0)
    pts = [(v0, i0), (VMAX, P / VMAX)] if s != "DC" else [(v0, i0), (20, P / 20), (VMAX, P / 20 * (20 / VMAX) ** 2)]
    f.poly([(a.X(p), a.Y(q)) for p, q in pts], 1.4 if s == "DC" else .9, 0 if s == "DC" else 1)
    a.text(VMAX * 1.08, pts[-1][1] * .86, s, size=6.8)
f.poly([(a.X(.1), a.Y(10)), (a.X(IMAX * RON), a.Y(IMAX)), (a.X(125 / RTH / .055 / IMAX), a.Y(IMAX))], 1.4); f.line(a.X(VMAX), a.Y(.3), a.X(VMAX), a.Y(125 / RTH / .055 / VMAX), 1.4)
a.text(.13, 90, "1 on-resistance", size=7); a.text(3.8, 540, "2 current", "e", size=7); a.text(1.7, 1.9, "4 hot spots bend\nthe DC line down", size=7); a.text(24, 160, "3 heating", size=7, bg=True); a.text(80, .36, "5 voltage", "e", size=7); f.save("30R2-03")

f = Fig()
L, I0, VBR, VDD = 1e-3, 10, 45, 14
tav = L * I0 / (VBR - VDD); E = .5 * L * I0 ** 2 * VBR / (VBR - VDD); assert abs(E - .0726) < 1e-3 and abs(tav * 1e3 - .323) < .01
a = f.axes(34, 9, 150, 63, (0, .8), (0, 50), "time [ms]", "V, A", (0, .2, .4, .6, .8), (0, 10, 14, 45))
a.data([(0, 0), (.2, 0), (.2, VBR), (.2 + tav * 1e3, VBR), (.2 + tav * 1e3, VDD), (.8, VDD)], 1.3); a.fill([(.2, I0), (.2 + tav * 1e3, 0)]); a.data([(0, 6), (.2, I0), (.2 + tav * 1e3, 0), (.8, 0)], 1.3, 1)
a.text(.27, 36, "V_{DS} = V_{BR}"); a.text(.6, 18, "V_{DD}"); a.text(.56, 4.5, "current (dashed)", size=7)
f.coil(212, 8, 212, 30, 4, 4); f.line(212, 4, 212, 8); f.text(221, 22, "*L* = 1 mH", 7.2, "s"); f.line(212, 30, 212, 44); f.line(200, 44, 200, 60, 1.4); f.line(204, 44, 204, 48, 1.4); f.line(204, 50, 204, 54, 1.4); f.line(204, 56, 204, 60, 1.4); f.line(204, 46, 212, 46); f.line(212, 44, 212, 46); f.line(204, 58, 212, 58); f.line(212, 52, 212, 70); f.arrow(212, 52, 204, 52, .8, s=3.6); f.line(192, 58, 200, 58); f.line(206, 70, 218, 70, 1.2); f.line(209, 72.5, 215, 72.5, 1); f.text(221, 54, "*E* = 73 mJ", 7.2, "s"); f.text(221, 64, "10 A off", 7.2, "s"); f.save("30R2-04")

# 30R2-05 switching waveforms, computed from piecewise-linear current and voltage.
f = Fig(WIDE)
def lerp(pts: Sequence[Point], t: float):
    return next((p[1] + (q[1] - p[1]) * (t - p[0]) / (q[0] - p[0]) for p, q in itertools.pairwise(pts) if p[0] <= t <= q[0]), pts[-1][1])
for x0, ttl, vg, vd, cur, marks in (
    (60, "turn-on", [(0, 0), (40, .33), (62, .5), (72, .5), (112, .5), (150, 1), (200, 1)], [(0, 1), (40, 1), (62, .9), (72, .88), (112, .06), (200, .03)], [(0, 0), (40, 0), (62, 1), (72, 1.45), (80, 1), (200, 1)], (40, 62, 72, 112)),
    (318, "turn-off", [(0, 1), (30, .52), (80, .5), (106, .3), (140, .06), (200, 0)], [(0, .03), (30, .06), (80, 1), (90, 1.25), (106, 1.02), (112, .97), (120, 1), (200, 1)], [(0, 1), (30, 1), (80, .98), (106, 0), (200, 0)], (30, 80, 106))):
    f.text(x0 + 100, 8, ttl, 8, bold=True)
    for m in marks:
        f.line(x0 + m, 12, x0 + m, 104, .35, 2)
    for y0, h in ((36, 20), (72, 20), (106, 26)):
        f.line(x0, y0, x0 + 204, y0, .6)
    f.poly([(x0 + t, 36 - 20 * v) for t, v in vg], 1.3); f.poly([(x0 + t, 72 - 20 * v) for t, v in vd], 1.3); f.poly([(x0 + t, 72 - 20 * v) for t, v in cur], 1.2, 1)
    ts = [t for t in range(201)]; pw = [(x0 + t, 106 - 19 * lerp(vd, t) * lerp(cur, t)) for t in ts]
    f.poly([(x0, 106)] + pw + [(x0 + 200, 106)], .9, 0, "g", True)
for s, y in (("gate voltage", 28), ("V_{DS} solid", 58), ("I_D dashed", 67), ("loss V · I", 96)):
    f.text(54, y, s, 7.2, "e")
f.text(152, 23, "Miller plateau", 7.2, "m", bg=True); f.text(214, 47, "peak from Q_{rr}", 7.2, "s", bg=True); f.arrow(212, 45, 134, 43.5, .6, s=4); f.text(182, 91, "E_{on}", 8, "s"); f.text(436, 91, "E_{off}", 8, "s"); f.text(452, 46.5, "overshoot", 7.2, "s", bg=True); f.arrow(450, 45, 411, 47, .6, s=4); f.text(376, 21, "plateau", 7.2, bg=True)
f.save("30R2-05")

f = Fig()
FOSTER = ((.05, 5e-5), (.15, 1e-3), (.2, 1e-2), (.1, 1e-1))
def Z(t: float):
    return sum(r * (1 - exp(-t / tau)) for r, tau in FOSTER)
a = f.graph((1e-5, 1), (.005, 1), "pulse length [s]", "Z_{θJC} [K/W]", logx=True, logy=True, yt=((.01, "0.01"), (.1, "0.1"), (1, "1")))
a.curve(Z); a.curve(lambda t: .1 * .5 + .9 * Z(t), dash=1); a.curve(lambda t: .5 * .5 + .5 * Z(t), dash=2); a.dots([(1e-3, Z(1e-3))], 2.2)
a.text(1.35e-5, .36, "D = 0.5 (dotted)"); a.text(1.35e-5, .13, "D = 0.1 (dashed)"); a.text(2.2e-4, .013, "single pulse"); a.text(1.4e-3, .075, f"1 ms: {Z(1e-3):.2f} K/W"); a.text(.9, .62, "steady R_θ = 0.5", "e"); f.save("30R2-06"); print("Z 1 ms", Z(1e-3))

f = Fig()
for s, y in (("junction", 12), ("case", 34), ("heat sink", 56), ("air", 78)):
    f.dot(24, y, 2); f.text(31, y + 2.6, s, 7.2, "s")
for y, s in ((12, "R_{θJC}  0.5"), (34, "R_{θCS}  0.3"), (56, "R_{θSA}  1.7")):
    f.rect(20.5, y + 5, 7, 12, "w"); f.line(24, y, 24, y + 5); f.line(24, y + 17, 24, y + 22); f.text(66, y + 14, s, 7.2, "s")
f.arrow(5, 12, 20, 12, 1); f.text(10, 8, "*P*", 7.5); f.text(66, 88, "in K/W", 7, "s", ital=True)
a = f.axes(144, 9, 108, 63, (0, 175), (0, 80), "air temperature [°C]", "P_{max} [W]", (0, 50, 100, 150), (0, 25, 50, 75))
a.data([(0, 50), (25, 50), (50, 40), (100, 20), (150, 0)], 1.3); a.dots([(85, 26)], 2.2); a.text(90, 31, "26 W at 85 °C", "s", size=7, bg=False); a.text(20, 58, "50 W", size=7); f.save("30R2-07")
assert abs((150 - 85) / 2.5 - 26) < 1e-9

# ---------------------------------------------------------------- 30R3 Tolerance and process quality
# Example: regulator output Vref (1 + R1/R2) with 0.8 V ±1.5% and 52.3 kΩ, 10 kΩ, each ±1%.
VREF, R1, R2 = .8, 52.3, 10.0
VOUT = VREF * (1 + R1 / R2); cR = R1 / (R1 + R2); parts = (("reference", 1.5), ("*R*_1", cR), ("*R*_2", cR))
wc, rss = sum(p for _, p in parts), sqrt(sum(p * p for _, p in parts)); assert abs(wc - 3.18) < .01 and abs(rss - 1.92) < .01
f = Fig()
def x_30r3_01(p: float):
    return 92 + 46 * p
paper_x = x_30r3_01
f.text(88, 21, "worst case: add", 7.3, "e"); f.text(88, 56, "root sum square", 7.3, "e"); x = 0
for (s, p), fill in zip(parts, ("g", "w", "gg")):
    f.rect(paper_x(x), 12, 46 * p, 14, fill); f.text(paper_x(x + p / 2), 21.5, s, 7); x += p
f.text(paper_x(wc) - 2, 36, f"±{wc:.1f}% = {VOUT * (1 - wc / 100):.2f} to {VOUT * (1 + wc / 100):.2f} V", 7.3, "e"); f.rect(paper_x(0), 47, 46 * rss, 14, "h1"); f.text(paper_x(rss) + 5, 56.5, f"±{rss:.1f}%", 7.3, "s")
f.line(paper_x(0), 8, paper_x(0), 74, .9); f.line(paper_x(0), 74, paper_x(3.4), 74, .8)
for t in (0, 1, 2, 3):
    f.line(paper_x(t), 74, paper_x(t), 76, .6); f.text(paper_x(t), 83, f"{t}%", 7)
f.text(paper_x(1.7), 91, "deviation of the output voltage", 7.3); f.save("30R3-01")

f = Fig()
rng = random.Random(1); N = 40000
sim = [VREF * (1 + rng.gauss(0, .005)) * (1 + R1 * (1 + rng.gauss(0, .01 / 3)) / (R2 * (1 + rng.gauss(0, .01 / 3)))) for _ in range(N)]
a = f.graph((4.80, 5.16), (0, 19), "output voltage [V]", "share [%]", ((4.8, "4.80"), (4.9, "4.90"), (5.0, "5.00"), (5.1, "5.10")), (0, 5, 10, 15))
bw = .01
hist: dict[int, int] = {}
for v in sim:
    hist[int(v / bw)] = hist.get(int(v / bw), 0) + 1
a.bars([((k + .5) * bw, 100 * c / N) for k, c in sorted(hist.items()) if 4.8 < k * bw < 5.155], bw * .92, "g", .5)
for r, d in ((wc, 0), (rss, 1)):
    for s in (-1, 1):
        a.vline(VOUT * (1 + s * r / 100), d, .9, y1=14.6)
f.arrow(a.X(VOUT * (1 - rss / 100)), a.Y(13), a.X(VOUT * (1 + rss / 100)), a.Y(13), .6, both=True, s=4); a.text(VOUT, 14.2, "99.7% (±3σ)", "m"); a.text(VOUT * (1 + wc / 100), 16, "worst case", "m"); a.text(VOUT * (1 - wc / 100), 16, "worst case", "m"); f.save("30R3-02")
sd = sqrt(sum((v - VOUT) ** 2 for v in sim) / N) / VOUT * 100; assert abs(3 * sd - rss) < .05

f = Fig(WIDE)
def g(x: float, m: float, s: float):
    return exp(-((x - m) / s) ** 2 / 2)
for i, (m, s, t1, t2) in enumerate(((0, 1, "centered", "*C*_p = 1.67,  *C*_{pk} = 1.67"), (2, 1, "same spread, shifted", "*C*_p = 1.67,  *C*_{pk} = 1.00"))):
    a = f.axes(14 + 158 * i, 26, 142, 66, (-7, 7), (0, 1.1), "", "", ((-5, "LSL"), (0, "target"), (5, "USL")), (), grid=False)
    a.fill([(x, g(x, m, s)) for x in span(-7, 7, 160)]); a.curve(lambda x, *, m = m, s = s: g(x, m, s)); a.vline(-5, 0, 1.1); a.vline(5, 0, 1.1); a.vline(m, 2, .6)
    f.text(85 + 158 * i, 9, t1, 8, bold=True); f.text(85 + 158 * i, 20, t2, 8)
    y = a.Y(.3); f.arrow(a.X(m), y, a.X(5), y, .7, both=True, s=4); f.text((a.X(m) + a.X(5)) / 2, y - 3, "5σ" if m == 0 else "3σ", 7.5, bg=True)
rows = [["*C*_{pk}", "distance", "beyond this limit", "meaning"]]
for c, z, word in (("0.67", 2, "sort every part"), ("1.00", 3, "just capable"), ("1.33", 4, "usual minimum in series"), ("1.67", 5, "usual target at launch"), ("2.00", 6, "six sigma")):
    p = (1 - norm_cdf(z)) * 1e6; rows.append([c, f"{z}σ", f"{p:,.0f} ppm".replace(",", " ") if p > 10 else f"{p:.2g} ppm", word])
table(f, 326, 14, ((30, "m"), (38, "m"), (64, "e"), (81, "s")), rows, 7, 13.2); f.save("30R3-03")
print([r[2] for r in rows])

rng = random.Random(8)
f = Fig()
a = f.graph((0, 26), (-9, 9), "time (subgroups)", "value", (0, 5, 10, 15, 20, 25), ((-5, "LSL"), (0, "0"), (5, "USL")))
allv, within = list[float](), list[float]()
for k in range(1, 26):
    m = 1.5 * sin(2 * pi * k / 18); v = [m + rng.gauss(0, 1) * .9 for _ in range(5)]; allv += v; mv = sum(v) / 5; within.append(sum((q - mv) ** 2 for q in v) / 4)
    f.line(a.X(k), a.Y(min(v)), a.X(k), a.Y(max(v)), 1.6); a.dots([(k, mv)], 1.8, "w")
mu = sum(allv) / len(allv); sw = sqrt(sum(within) / 25); so = sqrt(sum((q - mu) ** 2 for q in allv) / (len(allv) - 1)); cpk, ppk = (5 - abs(mu)) / 3 / sw, (5 - abs(mu)) / 3 / so
a.hline(5, 0, 1); a.hline(-5, 0, 1); a.text(.8, 6.6, f"inside one subgroup: σ = {sw:.2f},  *C*_{{pk}} = {cpk:.2f}"); a.text(.8, -7.8, f"over the whole time: s = {so:.2f},  *P*_{{pk}} = {ppk:.2f}"); f.save("30R3-04"); print("Cpk, Ppk", cpk, ppk)

f = Fig()
def oc(p: float, nn: int, c: int):
    return sum(comb(nn, k) * p ** k * (1 - p) ** (nn - k) for k in range(c + 1))
a = f.graph((0, .12), (0, 1), "share of defects in the lot", "accept lot", ((0, "0"), (.02, "2%"), (.04, "4%"), (.06, "6%"), (.08, "8%"), (.10, "10%"), (.12, "12%")), ((0, "0"), (.5, "50%"), (1, "100%")))
a.curve(lambda p: oc(p, 50, 0)); a.curve(lambda p: oc(p, 50, 1), dash=1); pu = 1 - .05 ** (1 / 50); a.dots([(pu, .05)], 2.2); f.line(a.X(pu), a.Y(0), a.X(pu), a.Y(.05), .7, 2)
a.text(.036, .56, "1 bad part allowed (dashed)"); a.text(.0035, .1, "none allowed"); a.text(.066, .40, "5% chance to miss\na lot with 5.8% defects"); f.arrow(a.X(.075), a.Y(.2), a.X(pu) + 3, a.Y(.055), .6, s=4); f.save("30R3-05"); assert abs(pu - .058) < .001

rng = random.Random(21)
f = Fig()
a = f.graph((0, 26), (-9, 9), "subgroup of 5 parts", "mean", (0, 5, 10, 15, 20, 25), ((-3 / sqrt(5) * 2, "LCL"), (0, "x̄"), (3 / sqrt(5) * 2, "UCL"), (8, "USL"), (-8, "LSL")), grid=False)
lim = 3 / sqrt(5) * 2; pts = [(k, rng.gauss(0, 2 / sqrt(5)) + (0 if k < 17 else .42 * (k - 16))) for k in range(1, 26)]
pts = [(k, max(-2.2, min(2.2, v)) if k < 17 else v) for k, v in pts]
for y, d, w in ((8, 0, 1.1), (-8, 0, 1.1), (lim, 1, .8), (-lim, 1, .8), (0, 0, .5)):
    a.hline(y, d, w)
a.data(pts, .8); a.dots([p for p in pts if abs(p[1]) <= lim], 1.7); out = [p for p in pts if abs(p[1]) > lim]; a.dots(out, 2.6, "w"); a.vline(16.5, 2, .6, -2.4, 2.4)
a.text(1, 5.4, "design sets the specification limits", size=7); a.text(1, -5.6, "the process sets its own control limits", size=7); a.text(16.8, -5.6, "drift starts at 17", size=7); f.save("30R3-06"); print("first out", out[0], pts[16:])

f = Fig()
a = f.graph((-1.4, 1.4), (0, 1.12), "true value", "chance to accept", ((-1, "LSL"), (0, "nominal"), (1, "USL")), ((0, "0"), (.5, "50%"), (1, "100%")))
sm, gb = .1, .2
def acc(x: float, h: float):
    return norm_cdf((h - x) / sm) - norm_cdf((-h - x) / sm)
for s in (-1, 1):
    f.rect(min(a.X(s), a.X(s * (1 - gb))), a.y, a.X(gb) - a.X(0), a.h, "l", 0); a.vline(s, 0, 1)
a.curve(lambda x: acc(x, 1), dash=1); a.curve(lambda x: acc(x, 1 - gb)); a.text(0, .62, "with guard band *g* (gray): solid", "m"); a.text(0, .42, "without: dashed", "m"); a.text(0, .2, "measurement spread σ = 5% of the tolerance", "m", size=6.8); f.save("30R3-07")

# ---------------------------------------------------------------- 30R4 Automotive qualification
FM = "Failure Mechanism Based Stress Test Qualification for"; AA = "in Automotive Applications"
f = Fig(WIDE)
table(f, 0, 0, ((56, "s"), (356, "s"), (127, "s")), [["document", "full title", "covers"],
    ["AEC-Q100", f"{FM} Integrated Circuits {AA}", "microcontrollers, drivers, memory"],
    ["AEC-Q101", f"{FM} Discrete Semiconductors {AA}", "MOSFETs, IGBTs, diodes, transistors"],
    ["AEC-Q102", f"{FM} Discrete Optoelectronic Semiconductors {AA}", "LEDs, laser diodes, photodiodes"],
    ["AEC-Q104", f"{FM} Multichip Modules (MCM) {AA}", "several chips in one package"],
    ["AEC-Q200", "Stress Test Qualification for Passive Components", "resistors, capacitors, inductors, crystals"],
    ["ECPE AQG 324", "Qualification of Power Modules for Use in Power Electronics Converter Units in Motor Vehicles", "inverter and charger power modules"],
    ["ISO 26262-1", "Road vehicles — Functional safety — Part 1: Vocabulary", "safety levels, see 46B"],
    ["IATF 16949", "Quality management system requirements for automotive production and relevant service parts organizations", "the quality system of every supplier"]], 6.8, 12.2, bold0=True)
f.save("30R4-01")

f = Fig()
def x_30r4_02(t: float):
    return 62 + (t + 40) * .62
paper_x = x_30r4_02
for k, (gr, t, s) in enumerate((("grade 0", 150, "next to engine, brakes"), ("grade 1", 125, "engine compartment"), ("grade 2", 105, "hot cabin places"), ("grade 3", 85, "passenger cabin"))):
    y = 4 + 17.5 * k; f.text(56, y + 9, gr, 7.5, "e", bold=True); f.rect(paper_x(-40), y, paper_x(t) - paper_x(-40), 13, "g"); f.text((paper_x(-40) + paper_x(t)) / 2, y + 9, s, 7.2); f.text(paper_x(t) + 4, y + 9, f"{t} °C", 7.5, "s")
f.line(paper_x(-40), 0, paper_x(-40), 75, .8); f.line(paper_x(-40), 75, paper_x(165), 75, .8)
for t in (-40, 0, 25, 85, 125, 150):
    f.line(paper_x(t), 75, paper_x(t), 77, .6); f.text(paper_x(t), 84, f"{t}".replace("-", "−"), 7)
f.text(paper_x(55), 91.5, "ambient temperature [°C]", 7.3); f.save("30R4-02")

f = Fig()
table(f, 0, 0, ((92, "s"), (106, "s"), (64, "s")), [["test (grade 1)", "conditions", "lots × parts"], ["operating life", "125 °C, 1000 h, biased", "3 × 77"], ["temperature cycling", "−55 to 150 °C, 1000 ×", "3 × 77"], ["moisture with bias", "85 °C, 85%, 1000 h", "3 × 77"], ["hot storage", "150 °C, 1000 h", "1 × 45"], ["ESD: body, device", "2 kV, 500 V", "3 per level"], ["latch-up", "±100 mA, overvoltage", "1 × 6"]], 7, 13.3); f.save("30R4-03")
assert abs((1 - .1 ** (1 / 231)) - .00992) < 1e-4

f = Fig()
for k, (s, who, fill) in enumerate((("vehicle", "real roads, all systems", "w"), ("control unit", "load, climate, EMC tests", "w"), ("circuit board", "solder joints, margins", "w"), ("part number", "stress tests, 3 lots", "g"), ("chip and package family", "may be shared (similarity)", "gg"))):
    y = 2 + 18 * k; w = 60 + 21 * k; f.poly([(82 - w / 2 + 8, y), (82 + w / 2 - 8, y), (82 + w / 2 + 2, y + 16), (82 - w / 2 - 2, y + 16)], .9, 0, fill, True); f.text(82, y + 10.5, s, 7.3); f.text(166, y + 10.5, who, 7.3, "s")
f.save("30R4-04")

f = Fig()
f.line(206, 54, 206, 69, .5, 2)
for k, (s, x, w) in enumerate((("1 plan and define", 4, 66), ("2 product design", 38, 82), ("3 process design", 78, 84), ("4 validate product, process", 110, 96), ("5 launch, feedback, improvement", 152, 106))):
    y = 5 + 13 * k; f.rect(x, y, w, 10.5, ("w", "l", "l", "g", "w")[k], .8); f.text(x + w / 2, y + 7.6, s, 6.8)
for x, y0, s in ((38, 31, "concept\napproved"), (110, 57, "design\nfrozen"), (206, 69, "PPAP and\nstart of production")):
    f.line(x, y0, x, 69, .5, 2); f.poly([(x, 69), (x + 3.5, 73), (x, 77), (x - 3.5, 73)], 0, 0, "k", True); f.text(x, 84.5, s.split("\n")[0], 6.8); f.text(x, 91.5, s.split("\n")[1], 6.8)
f.save("30R4-05")

f = Fig()
for k, (h, s) in enumerate((("cause", "board bends\nat assembly"), ("failure mode", "ceramic capacitor\ncracks: short circuit"), ("effect", "supply fails,\ndanger of fire"))):
    x = 2 + 90 * k; f.box(x, 12, 78, 24, s, "w", 7.2); f.text(x + 39, 9, h, 7.5, bold=True)
    if k < 2:
        f.arrow(x + 78, 24, x + 90, 24)
f.text(41, 46, "prevent: layout, soft\nterminations", 6.9, ital=True); f.text(131, 46, "detect: electrical test\nafter depaneling", 6.9, ital=True); f.text(221, 46, "limit: two in series,\nfuse", 6.9, ital=True)
table(f, 6, 60, ((88, "s"), (18, "m"), (18, "m"), (18, "m"), (36, "m"), (72, "s")), [["example", "S", "O", "D", "RPN", "priority"], ["short circuit, rare", "10", "2", "5", "100", "act first"], ["scratch, frequent", "2", "10", "5", "100", "low"]], 7, 10.5); f.save("30R4-06")

f = Fig()
table(f, 0, 2, ((62, "s"), (74, "s"), (28, "m"), (64, "s"), (34, "m")), [["requirement", "test method", "parts", "limit", "result"], ["supply 9 to 16 V", "−40, 23, 85 °C", "6", "output ±2%", "pass"], ["life 15 years", "1000 h at 125 °C", "77", "no failure", "pass"], ["emissions", "conducted, 1 m", "1", "class 5 limit", "+3 dB"], ["shock, vibration", "8 h per axis", "3", "no break > 1 µs", "open"]], 7, 14)
f.flow([(255, 53), (260, 53), (260, 80), (200, 80)], .8); f.text(196, 82.5, "deviation: analyze, decide, retest", 7.3, "e", ital=True); f.save("30R4-07")

# ---------------------------------------------------------------- 30R5 Packaging and failure mechanisms
f = Fig(WIDE)
table(f, 0, 0, ((78, "s"), (337, "s"), (124, "s")), [["document", "full title", "use it for"],
    ["IPC/JEDEC J-STD-020", "Moisture/Reflow Sensitivity Classification for Non-hermetic Surface Mount Devices (SMDs)", "moisture level and highest solder heat"],
    ["IPC/JEDEC J-STD-033", "Handling, Packing, Shipping and Use of Moisture, Reflow, and Process Sensitive Devices", "dry bags, floor life, baking"],
    ["IPC J-STD-001", "Requirements for Soldered Electrical and Electronic Assemblies", "how to solder: materials and process"],
    ["IPC-A-610", "Acceptability of Electronic Assemblies", "what a good joint looks like, class 1–3"],
    ["JEDEC JESD201", "Environmental Acceptance Requirements for Tin Whisker Susceptibility of Tin and Tin Alloy Surface Finishes", "whisker tests of tin platings"],
    ["IEC 60664-1", "Insulation coordination for equipment within low-voltage supply systems — Part 1: Principles, requirements and tests", "creepage and clearance"],
    ["IEC 61340-5-1", "Electrostatics — Part 5-1: Protection of electronic devices from electrostatic phenomena — General requirements", "static-safe handling in the factory"],
    ["IEC 60068-1", "Environmental testing — Part 1: General and guidance", "climatic and mechanical tests"]], 6.8, 12.2, bold0=True)
f.save("30R5-01")

f = Fig()
def x_30r5_02(h: float):
    return 44 + 56 * (log10(h) - 1)
paper_x = x_30r5_02
for k, (lv, h, s) in enumerate((("1", 16000, "unlimited"), ("2", 8760, "1 year"), ("2a", 672, "4 weeks"), ("3", 168, "168 hours"), ("4", 72, "72 hours"), ("5", 48, "48 hours"), ("5a", 24, "24 hours"))):
    y = 11 + 9.6 * k; f.text(38, y + 6.6, lv, 7.5, "e", bold=True); f.rect(44, y, paper_x(h) - 44, 7.6, "g" if h > 200 else "h1", .8); f.text(paper_x(h) + 4, y + 6.4, s, 7.2, "s")
f.text(38, 7, "level", 7.2, "e", ital=True); f.text(48, 7, "time allowed outside the dry bag at 30 °C, 60% humidity (log scale)", 7.2, "s", ital=True); f.text(38, 84.5, "6", 7.5, "e", bold=True); f.text(48, 84.5, "always bake first, then solder within the time on the label", 7.2, "s"); f.save("30R5-02")

f = Fig()
a = f.axes(34, 9, 138, 63, (0, 360), (0, 270), "time [s]", "temperature [°C]", (0, 100, 200, 300), (25, 150, 217, 260))
prof = [(0, 25), (70, 150), (160, 200), (190, 217), (232, 248), (244, 250), (256, 246), (285, 217), (340, 80), (352, 60)]
a.data(prof, 1.3); a.hline(217, 1, .6); a.hline(260, 0, .6); f.arrow(a.X(190), a.Y(180), a.X(285), a.Y(180), .6, both=True, s=3.6); a.text(238, 150, "liquid:", "m", size=6.8); a.text(238, 125, "60–150 s", "m", size=6.8); a.text(100, 70, "preheat", "s", size=6.8)
f.rect(186, 24, 66, 26, "w"); f.poly([(186, 50), (190, 57), (200, 60), (238, 60), (248, 57), (252, 50)], .9, 0, "w"); f.rect(203, 33, 32, 7, "g", .7); f.rect(198, 40, 42, 4, "gg", .7); f.poly([(200, 46.5), (212, 50.5), (226, 50.5), (238, 46.5), (226, 45.5), (212, 45.5)], .7, 0, "k", True); f.poly([(238, 46.5), (243, 44), (247, 47), (252, 45)], 1); f.text(219, 14, "steam pushes the", 7); f.text(219, 21, "package apart", 7); f.text(219, 70, "gap under the chip,", 7); f.text(219, 77.5, "crack to the outside", 7); f.save("30R5-03")

f = Fig()
for x0, sh, s in ((10, 0, "cold: no strain"), (140, 7, "hot: board grows more")):
    f.rect(x0 + 12, 20, 88, 16, "g"); f.text(x0 + 56, 31, "ceramic part, 6 ppm/K", 7); f.rect(x0 - 4 + (0 if not sh else -4), 52, 120 + (0 if not sh else 8) - 0, 14, "w"); f.text(x0 + 56, 62, "board, 16 ppm/K", 7)
    for side, xx in ((-1, x0 + 12), (1, x0 + 86)):
        b = xx + side * sh; f.poly([(xx, 36), (xx + 14, 36), (b + 16, 52), (b - 2, 52)], .9, 0, "h1", True)
    f.text(x0 + 56, 11, s, 7.5, bold=True)
f.arrow(196, 45, 234, 45, .7, both=False, s=4); f.text(212, 43, "*L*", 7.5); f.line(196, 38, 196, 50, .5, 2); f.text(64, 47, "*h* = 0.1 mm", 7.2); f.text(131, 82, "*L* = 3.2 mm, Δα = 10 ppm/K, ΔT = 100 K:  γ = 3.2%", 7.3); f.save("30R5-04")
assert abs(3.2e-3 * 10e-6 * 100 / .1e-3 - .032) < 1e-9

f = Fig()
for x in (16, 76):
    f.rect(x, 18, 30, 54, "l"); f.rect(x - 2.5, 15.5, 35, 59, None, .9); f.text(x + 15, 48, "lead", 7.2)
f.poly([(48.5, 34), (55, 33.4), (60, 31), (66, 32), (73.5, 30)], 1.3); f.poly([(48.5, 58), (54, 57), (57, 52), (56, 46)], 1.1); f.poly([(73.5, 62), (68, 63), (65, 60)], 1.1); f.text(61, 24, "short", 7.2, bold=True)
f.arrow(48.5, 84, 73.5, 84, .6, both=True, s=3.6); f.text(61, 91, "gap", 7.2); f.text(12, 10, "tin plating, 5–10 µm", 7.2, "s")
R = 1.1e-7 * .5e-3 / (pi / 4 * (3e-6) ** 2); assert 7 < R < 8.5
f.text(126, 22, "3 µm thick, 0.5 mm long:", 7.3, "s"); f.text(126, 31, f"*R* = {R:.0f} Ω, melts at some 10 mA", 7.3, "s"); f.text(126, 48, "helps:", 7.3, "s", bold=True)
for k, s in enumerate(("nickel layer under matte tin", "annealing 1 h at 150 °C after plating", "alloy with 3% lead, where allowed", "conformal coating, larger gaps")):
    f.dot(129, 55.5 + 9.5 * k, 1.1); f.text(134, 58 + 9.5 * k, s, 7.2, "s")
f.save("30R5-05")

f = Fig()
f.rect(6, 62, 250, 14, "w"); f.text(131, 72, "circuit board with flux residue", 7.2); f.rect(20, 50, 46, 12, "gg"); f.rect(196, 50, 46, 12, "gg"); f.text(43, 58.5, "anode +", 7.5, bold=True); f.text(219, 58.5, "cathode −", 7.5, bold=True)
f.poly([(66, 62), (66, 46), (90, 40), (131, 38), (172, 40), (196, 46), (196, 62)], .7, 1, "l"); f.text(110, 34, "thin water film", 7.2)
rng = random.Random(3)
def branch(x: float, y: float, ang: float, ln: float, d: float):
    from math import cos
    if d == 0 or x < 100:
        return
    X_, y_ = x - ln * cos(ang), y - ln * sin(ang) * .55
    y_ = max(43, min(61, y_)); f.line(x, y, X_, y_, .4 + .25 * d); branch(X_, y_, ang * .4 + rng.uniform(-.35, .35), ln * .82, d - 1); branch(X_, y_, ang + rng.choice((-.8, .8)), ln * .62, d - 1)
for y0, an in ((52, .1), (58, .3), (60, -.1)):
    branch(196, y0, an, 21, 5)
f.arrow(72, 53, 104, 53, .8); f.text(88, 50, "Ag^+, Cu^{2+}", 7); f.text(152, 19, "metal tree grows back to the anode", 7.2); f.arrow(152, 21, 138, 46, .6, s=4)
f.text(131, 88, "needs all three: voltage + water + ions", 7.5, bold=True); f.save("30R5-06")

f = Fig()
f.poly([(4, 52), (76, 52), (76, 72), (90, 72), (90, 52), (162, 52), (162, 82), (4, 82)], .9, 0, "l", True)
f.box(22, 34, 30, 18, "400 V", "g", 7.2); f.box(114, 34, 30, 18, "0 V", "g", 7.2); f.arrow(52, 40, 114, 40, .9, both=True); f.text(83, 36, "clearance (air)", 7.3)
f.poly([(52, 49.5), (73.5, 49.5), (73.5, 74.5), (92.5, 74.5), (92.5, 49.5), (114, 49.5)], 1.1, 1); f.text(107, 62, "creepage", 7.3, "s"); f.text(107, 70, "(surface)", 7.3, "s"); f.text(83, 91, "a slot ≥ 1 mm makes the surface path longer", 7.2, ital=True)
table(f, 172, 14, ((46, "s"), (44, "m")), [["insulation", "mm per kV"], ["CTI ≥ 600", "5"], ["CTI 400–599", "7.1"], ["CTI 175–399", "10"]], 7, 12.5); f.text(217, 74, "standard board: 10", 7, ital=True); f.save("30R5-07")

# ---------------------------------------------------------------- 30R6 Material compliance and lifecycle
f = Fig()
f.rect(28, 22, 88, 30, "l"); f.rect(14, 18, 14, 38, "gg"); f.rect(116, 18, 14, 38, "gg")
for k in range(4):
    f.line(28 if k % 2 == 0 else 38, 28 + 6 * k, 106 if k % 2 == 0 else 116, 28 + 6 * k, 1.2)
f.poly([(6, 66), (14, 40), (14, 58), (30, 58), (30, 66)], .9, 0, "h1", True); f.poly([(138, 66), (130, 40), (130, 58), (114, 58), (114, 66)], .9, 0, "h1", True); f.rect(2, 66, 140, 6, "w")
for x, y, X_, Y_, s in ((60, 11, 60, 25, "ceramic"), (21, 9, 21, 18, "tin and nickel layers"), (72, 82, 24, 62, "solder")):
    f.text(x if s != "tin and nickel layers" else 4, y - 1 if y < 20 else y + 2, s if s != "ceramic" else "", 7, "s" if y < 20 else "m"); f.line(x, y + (1 if y < 20 else -5), X_, Y_, .4)
f.text(92, 9, "ceramic", 7); f.line(92, 11, 92, 25, .4)
table(f, 160, 2, ((52, "s"), (46, "e")), [["substance", "limit"], ["Pb, Hg, Cr(VI)", "0.1%"], ["PBB, PBDE", "0.1%"], ["4 phthalates", "0.1%"], ["cadmium", "0.01%"]], 7, 12.5); f.text(160, 74, "tested in each layer, never", 7, "s", ital=True); f.text(160, 82, "averaged over the part", 7, "s", ital=True); f.save("30R6-01")

f = Fig()
f.box(4, 14, 68, 52, "", "l"); f.text(38, 26, "control unit", 7.3); f.text(38, 35, "500 g", 7.3); f.box(20, 44, 36, 16, "", "gg"); f.line(56, 44, 100, 18, .5, 1); f.line(56, 60, 100, 66, .5, 1)
f.box(100, 18, 62, 48, "", "gg"); f.text(131, 30, "connector", 7.3); f.text(131, 39, "5 g", 7.3); f.circle(131, 53, 8, "w"); f.line(139, 48, 176, 26, .5, 1); f.line(139, 58, 176, 58, .5, 1)
f.box(176, 26, 80, 32, "seal ring with\n10 mg of the substance", "w", 7); f.text(38, 82, "10 mg / 500 g = 0.002%", 7.2); f.text(38, 90.5, "wrong basis", 7.2, ital=True); f.text(150, 82, "10 mg / 5 g = 0.2% > 0.1%", 7.2, bold=True); f.text(150, 90.5, "inform the customer, notify the SCIP database", 7.2, ital=True); f.save("30R6-02")

f = Fig()
for k, (s, t) in enumerate((("material\nmaker", "alloy, plastic"), ("component\nmaker", "all materials"), ("control unit\nmaker", "adds its parts"), ("vehicle\nmaker", "adds all units"))):
    x = 4 + 66 * k; f.box(x, 20, 54, 26, s, ("w", "l", "g", "gg")[k], 7.2); f.text(x + 27, 56, t, 7, ital=True)
    if k < 3:
        f.arrow(x + 54, 33, x + 66, 33)
f.text(131, 12, "material data sheets travel up the chain in the IMDS", 7.5, bold=True); f.line(4, 66, 256, 66, .5)
f.text(131, 76, "Pb, Hg, Cr(VI) ≤ 0.1%,  Cd ≤ 0.01% per material, dated exemptions", 7.2); f.text(131, 87, "vehicle: 95% reused and recovered, 85% reused and recycled by mass", 7.2); f.save("30R6-03")

f = Fig()
names = ("mine", "trader", "smelter,\nrefiner", "component\nmaker", "control unit\nmaker", "vehicle\nmaker")
for k, s in enumerate(names):
    x = 2 + 43.6 * k; f.box(x, 14, 37, 24, s, "gg" if k == 2 else "w", 6.7, 1.6 if k == 2 else .9)
    if k < 5:
        f.arrow(x + 37, 26, x + 43.6, 26, .8, s=4)
f.text(107.7, 9, "audited here", 7.2, bold=True); f.flow([(241, 38), (241, 48), (108, 48), (108, 39)], .7, 1); f.text(174, 45.3, "question goes down the chain", 7, ital=True)
table(f, 6, 53, ((58, "s"), (66, "s"), (58, "s"), (66, "s")), [["metal", "used for", "metal", "used for"], ["tin", "solder, plating", "tungsten", "chip contacts"], ["tantalum", "capacitors", "gold", "bond wire, contacts"]], 7, 12.5); f.save("30R6-04")

f = Fig()
a = f.axes(14, 8, 240, 44, (0, 25), (0, 1.15), "", "", (), (), grid=False)
def sale(t: float):
    return exp(-((t - 5.2) / 2.9) ** 2)
a.fill([(t, sale(t)) for t in span(0, 14, 120)]); a.curve(sale)
for x0, x1, s in ((0, 2.2, "launch"), (2.2, 8, "mature"), (8, 11, "decline"), (11, 25, "obsolete")):
    f.text(a.X((x0 + min(x1, 16)) / 2), a.Y(1.13), s, 7, ital=True); a.vline(x1, 2, .4) if x1 < 25 else None
f.text(a.X(5.3), a.Y(.35), "part sales", 7.3); a.dots([(9.5, sale(9.5))], 2.2); f.line(a.X(9.6), a.Y(.18), a.X(11.2), a.Y(.42), .5); f.text(a.X(11.4), a.Y(.42), "not recommended for new designs", 7, "s"); a.dots([(11, 0)], 2.2); f.text(a.X(11.3), a.Y(.09), "last order", 7, "s")
for k, (x0, x1, s, fill) in enumerate(((0, 3, "develop", "w"), (3, 10, "vehicle production", "g"), (10, 25, "spare parts and service, 15 years", "h1"))):
    f.rect(a.X(x0), 58, a.X(x1) - a.X(x0), 13, fill, .8); f.text((a.X(x0) + a.X(x1)) / 2, 67, s, 7, bg=fill == "h1")
for t in (0, 5, 10, 15, 20, 25):
    f.text(a.X(t) - (3 if t == 25 else 0), 80, str(t), 7); f.line(a.X(t), 71, a.X(t), 73, .5)
f.text(134, 89.5, "years since the part was introduced", 7.3); f.save("30R6-05")

f = Fig()
def x_30r6_06(d: float):
    return 12 + 2.15 * d
paper_x = x_30r6_06
f.line(paper_x(0), 30, paper_x(112), 30, 1.1)
for d, s, up in ((0, "notice arrives", "day 0"), (30, "confirm receipt", "30"), (90, "changed parts may ship", "90")):
    f.poly([(paper_x(d), 25.5), (paper_x(d) + 4.5, 30), (paper_x(d), 34.5), (paper_x(d) - 4.5, 30)], 0, 0, "k", True); f.text(paper_x(d) if d else paper_x(0) - 5, 20, up, 7.5, "m" if d else "s", bold=True); f.text(paper_x(d) if d else paper_x(0) - 5, 11, s, 7.2, "m" if d else "s")
for x0, x1, y, s in ((0, 26, 42, "where used?"), (8, 48, 53, "rate the risk"), (30, 86, 64, "samples, retest, stock"), (70, 110, 75, "release or stop")):
    f.rect(paper_x(x0), y, paper_x(x1) - paper_x(x0), 9.5, "g", .7); f.text((paper_x(x0) + paper_x(x1)) / 2, y + 7, s, 7)
f.text(131, 91.5, "high risk: new chip, factory, bond wire or mold compound", 7.2, ital=True); f.save("30R6-06")

f = Fig()
need = [9000, 7000, 5000, 3500, 2500, 2000, 1500, 1200, 1000, 800]; total = sum(need); assert total == 33500
buy = total * 1.03 + 1.65 * .2 * sqrt(sum(q * q for q in need)) - 2000; stock = [buy + 2000]
for q in need:
    stock.append(stock[-1] - q * 1.03)
a = f.graph((0, 10), (0, 42), "years after the last delivery", "stock [1000 pieces]", (0, 2, 4, 6, 8, 10), (0, 10, 20, 30, 40))
a.fill([(k, s / 1000) for k, s in enumerate(stock)]); a.data([(k, s / 1000) for k, s in enumerate(stock)]); a.bars([(k + .5, q / 1000) for k, q in enumerate(need)], .55, "w", .7); a.hline(stock[-1] / 1000, 1, .8, 6.2)
a.text(1.3, 33, f"buy {buy / 1000:.1f} thousand once"); a.text(9.8, 14.5, "reserve for uncertain demand", "e"); f.arrow(a.X(8.2), a.Y(13.8), a.X(8.2), a.Y(stock[-1] / 1000), .6, s=3.6); a.text(4.9, 22, "bars: yearly demand"); f.save("30R6-07"); print("30R6-07 last-time buy", buy, stock[-1])

f = Fig()
x0, y0, w, h = 38, 6, 38, 22
for i in range(3):
    for j in range(3):
        f.rect(x0 + w * i, y0 + h * j, w, h, {0: "w", 1: "w", 2: "l", 3: "gg", 4: "gg"}[i + (2 - j)], .7)
for i, s in enumerate(("low", "medium", "high")):
    f.text(x0 + w * (i + .5), 80, s, 7.2); f.text(x0 - 4, y0 + h * (2 - i) + 13.5, s, 7.2, "e")
f.text(x0 + w * 1.5, 89.5, "chance of losing the part", 7.3); f.text(6, y0 + 33, "effect", 7.3, rot=-90)
for i, j, s in ((2, 0, "A"), (1, 0, "B"), (2, 2, "C"), (0, 1, "D")):
    f.node(x0 + w * (i + .5), y0 + h * (j + .5), 7, s, "w", 7.5, bold=True)
for k, s in enumerate(("**A** power module, one source:", "second source now", "**B** microcontroller:", "yearly review, plan last buy", "**C** old logic chip, many makers:", "alternative on the list", "**D** chip resistor: watch only")):
    f.text(159, 12 + 9.6 * k, s.replace("**", ""), 6.9, "s", bold="**" in s)
f.save("30R6-08")

# ---------------------------------------------------------------- 30R7 Vehicle electrical environment
f = Fig(WIDE)
levels = (("load dump, not limited", (79, 101), (151, 202), "79–101 V", "151–202 V"), ("load dump, clamped", (0, 35), (0, 58), "35 V", "58 V"), ("jump start, 1 min", (0, 24), None, "24 V", "—"), ("overvoltage, 1 h", (0, 18), (0, 36), "18 V", "36 V"), ("normal operation", (9, 16), (16, 32), "9–16 V", "16–32 V"), ("engine start, lowest", (3, 8), (6, 10), "3–8 V", "6–10 V"), ("reversed battery", (-14, 0), (-28, 0), "−14 V", "−28 V"))
for col, (x0, lo, hi, w, ttl) in enumerate(((120, -20, 110, 175, "12 V system (cars)"), (328, -40, 220, 186, "24 V system (trucks)"))):
    def x_30r7_01(v: float, *, hi: float = hi, lo: float = lo, w: float = w, x0: float = x0):
        return x0 + w * (v - lo) / (hi - lo)
    paper_x = x_30r7_01
    f.text(x0 + w / 2, 7, ttl, 8, bold=True); f.line(paper_x(0), 10, paper_x(0), 98, .8); f.line(x0, 98, x0 + w, 98, .8)
    for t in ((0, 20, 40, 60, 80, 100) if col == 0 else (0, 50, 100, 150, 200)):
        f.line(paper_x(t), 98, paper_x(t), 100, .6); f.text(paper_x(t), 107.5, f"{t}", 7)
    f.text(x0 + w + 2, 107.5, "V", 7.2)
    for k, (label, car_range, truck_range, car_label, truck_label) in enumerate(levels):
        y = 12 + 12.2 * k
        r = (car_range, truck_range)[col]
        if col == 0:
            f.text(112, y + 7.6, label, 7.5, "e")
        if r:
            f.rect(paper_x(r[0]), y + 1, paper_x(r[1]) - paper_x(r[0]), 8.4, "gg" if k == 4 else "h1" if k in (0, 6) else "g", .8)
        f.text(paper_x(max(r[1], 0)) + 4 if r and k else paper_x(r[0]) - 4 if r else paper_x(0) + 4, y + 7.6, (car_label, truck_label)[col], 7.5, "s" if k else "e", bold=k == 4)
f.save("30R7-01")

f = Fig()
tau = .4 / log(10)
def U(t: float):
    return 14 if t < .05 else 14 + 87 * exp(-(t - .05) / tau)
RI, VC = 2, 36
a = f.graph((0, .6), (0, 110), "time [s]", "supply voltage [V]", (0, .1, .2, .3, .4, .5, .6), (0, 14, 36, 101))
dt = 1e-4; EN = sum(VC * max(0, U(k * dt) - VC) / RI * dt for k in range(500, 6000)); ts = [t for t in span(.05, .6, 200)]
a.fill([(t, U(t)) for t in ts if U(t) > VC], VC, "h1"); a.data([(0, 14), (.05, 14), (.0501, 101)] + [(t, U(t)) for t in ts], 1.2, 1); a.data([(0, 14), (.05, 14), (.0501, VC)] + [(t, min(VC, U(t))) for t in ts], 1.5)
a.text(.13, 88, "generator without limiter (dashed)"); a.text(.24, 62, f"clamp takes {(101 - VC) / RI:.0f} A and {EN:.0f} J"); a.text(.33, 41, "clamped to 36 V") ; f.save("30R7-02"); print("load dump energy", EN)

f = Fig()
pulses = (("1  coil switched off", -1, "1–2 ms", "−150 V", "−600 V"), ("2a  current cut in harness", 1, "50 µs", "+112 V", "+112 V"), ("3a  switch bounce", -1, "0.15 µs", "−220 V", "−300 V"), ("3b  switch bounce", 1, "0.15 µs", "+150 V", "+300 V"))
for s, x, an in (("pulse", 4, "s"), ("duration", 172, "m"), ("12 V", 210, "m"), ("24 V", 243, "m")):
    f.text(x, 8, s, 7.2, an, bold=True)
f.line(2, 11, 260, 11, .9)
for k, (s, sg, d, v12, v24) in enumerate(pulses):
    y = 11 + 20.5 * k; b = y + (6 if sg < 0 else 16); f.text(4, y + 13, s, 7.2, "s")
    pts = [(106, b), (112, b), (113, b - sg * 11)] + [(113 + 32 * t, b - sg * 11 * exp(-4 * t)) for t in span(0, 1, 20)]; f.poly(pts, 1.1)
    f.text(172, y + 13, d, 7.2); f.text(210, y + 13, v12, 7.4, bold=True); f.text(243, y + 13, v24, 7.4, bold=True); f.line(2, y + 20.5, 260, y + 20.5, .3)
f.save("30R7-03")

f = Fig()
def iec(t: float, kv: float):
    """Current [A] of the IEC 61000-4-2 contact discharge, t in ns, from the fitted waveform equation."""
    if t <= 0:
        return 0
    k1, k2 = exp(-(1.1 / 2) * (1.8 * 2 / 1.1) ** (1 / 1.8)), exp(-(12 / 37) * (1.8 * 37 / 12) ** (1 / 1.8))
    def h_30r7_04(i: float, k: float, t1: float, t2: float):
        return i / k * (t / t1) ** 1.8 / (1 + (t / t1) ** 1.8) * exp(-t / t2)
    h = h_30r7_04
    return (h(16.6, k1, 1.1, 2) + h(9.3, k2, 12, 37)) * kv / 4
def hbm(t: float, kv: float):
    return kv * 1000 / 1500 * (1 - exp(-t / 3)) * exp(-t / 150)
a = f.graph((0, 120), (0, 32), "time [ns]", "current [A]", (0, 30, 60, 90, 120), (0, 10, 20, 30))
a.curve(lambda t: iec(t, 8), count=600); a.curve(lambda t: hbm(t, 2), dash=1); a.text(10, 26, "system test, 8 kV contact: 30 A in 1 ns"); a.text(52, 14, "16 A at 30 ns, 8 A at 60 ns"); a.text(118, 20, "component test (HBM), 2 kV: 1.3 A (dashed)", "e"); f.save("30R7-04")
pk = max(iec(t, 8) for t in span(0, 10, 1000)); print("IEC peak", pk, iec(30, 8), iec(60, 8)); assert 28 < pk < 33

f = Fig()
A, T, d = 12, 2.5e-6, .5
def env(fr: float, tr: float, *, A: float = A, T: float = T, d: float = d):
    return 20 * log10(2 * A * d * min(1, 1 / (pi * fr * d * T)) * min(1, 1 / (pi * fr * tr)) / 1e-6)
a = f.graph((1e5, 3e8), (20, 145), "frequency [Hz]", "level [dBµV]", ((1e5, "100 k"), (1e6, "1 M"), (1e7, "10 M"), (1e8, "100 M")), (40, 80, 120), logx=True)
f.rect(a.X(8.75e7), a.y, a.X(1.08e8) - a.X(8.75e7), a.h, "g", 0)
a.curve(lambda x: env(x, 10e-9)); a.curve(lambda x: env(x, 50e-9), dash=1); f1 = 1 / (pi * d * T); f2 = 1 / (pi * 10e-9); a.dots([(f1, env(f1, 1e-9)), (f2, env(f2, 10e-9))], 2.1)
a.text(6.5e5, 139, "*f*_1 = 255 kHz"); a.text(3.2e7, 112, "*f*_2 = 32 MHz", "s"); a.text(1.2e6, 48, "edges of 50 ns (dashed):\n14 dB less in the FM band", "s"); a.text(6e6, 121, "edges of 10 ns", "s"); f.save("30R7-05"); gain = env(1e8, 10e-9) - env(1e8, 50e-9); print("edge gain", gain, f1, f2)

f = Fig()
f.box(2, 14, 34, 34, "battery", "w", 7.2); f.line(36, 20, 62, 20); f.rect(62, 6, 100, 66, "l", .8, 1); f.text(112, 82, "artificial network (LISN)", 7.3); f.line(62, 20, 78, 20); f.coil(78, 20, 112, 20, 6, 4); f.text(95, 13, "5 µH", 7.3); f.line(112, 20, 190, 20); f.box(190, 10, 66, 42, "device\nunder test", "g", 7.5)
f.dot(134, 20, 1.7); f.line(134, 20, 134, 30); f.line(127, 30, 141, 30, 1.2); f.line(127, 33.5, 141, 33.5, 1.2); f.text(122, 34.5, "0.1 µF", 7, "e"); f.line(134, 33.5, 134, 42); f.zigzag(134, 42, 134, 58, 4, 3); f.text(127, 52, "50 Ω", 7, "e"); f.line(134, 58, 134, 65); f.line(19, 65, 223, 65, 1.1); f.line(19, 48, 19, 65); f.line(223, 52, 223, 65)
f.dot(134, 39, 1.7); f.flow([(134, 39), (174, 39), (174, 76), (196, 76)], .8); f.box(196, 69, 60, 16, "receiver, dBµV", "w", 7); f.dot(134, 65, 1.7); f.save("30R7-06")

f = Fig()
f.box(4, 6, 48, 20, "generator", "w", 7.2); f.arrow(52, 16, 92, 16, .8); f.text(99, 51, "clamp", 7); f.line(52, 33, 170, 33, 1.6); f.box(4, 28, 48, 14, "loads", "w", 7.2); f.line(106, 33, 170, 33, 1.6); f.box(170, 16, 60, 30, "device\nunder test", "g", 7.5); f.text(138, 29, "harness", 7); f.poly([(92, 9), (106, 9), (106, 43), (92, 43)], .9, 0, "gg", True)
table(f, 4, 56, ((50, "m"), (50, "m"), (54, "m"), (48, "m"), (50, "m")), [["A", "B", "C", "D", "E"], ["no effect", "drifts, but", "stops, returns", "needs a", "damaged"], ["", "works", "by itself", "restart", ""]], 7, 11, lines=False); f.save("30R7-07")

# ---------------------------------------------------------------- 30R8 Sourcing, suppliers and problem solving
f = Fig(WIDE)
rows = [["100 V MOSFET (example)", "part in use", "candidate", "verdict", "why it matters"],
    ["package and pinout", "same", "same", "ok", "mechanical fit is only the first check"],
    ["*R*_{DS(on)} max, 10 V, 25 °C", "4.2 mΩ", "4.0 mΩ", "ok", "conduction loss"],
    ["gate charge *Q*_g", "56 nC", "78 nC", "check", "40% more driver loss, slower switching"],
    ["recovery charge *Q*_{rr}", "90 nC", "160 nC", "check", "more switching loss and interference: measure"],
    ["threshold *V*_{GS(th)} min, 25 °C", "2.0 V", "1.2 V", "risk", "false turn-on when hot and by dv/dt"],
    ["safe area at 48 V, 10 ms", "4 A", "2 A", "risk", "fails in soft start or precharge circuits"],
    ["moisture level, AEC-Q101", "1, yes", "3, yes", "check", "factory handling; ask for the test report"],
    ["factories (chip, assembly)", "2, 2", "1, 1", "check", "a second source must not share the same factory"]]
table(f, 0, 0, ((132, "s"), (68, "m"), (68, "m"), (17, "s"), (55, "s"), (199, "s")), [r[:3] + [""] + r[3:] for r in rows], 7.2, 12.2, bold0=True)
for i, r in enumerate(rows[1:], 1):
    y = 12.2 * i + 6.1; {"ok": lambda *, y = y: f.circle(276, y, 3.4, "w"), "check": lambda *, y = y: (f.circle(276, y, 3.4, "w"), f.path(f"M276 {y - 3.4}A3.4 3.4 0 0 1 276 {y + 3.4}Z", 0, 0, "k")), "risk": lambda *, y = y: f.circle(276, y, 3.4, "k")}[r[3]]()
f.save("30R8-01")

f = Fig()
steps = ("needs: electrical,\nclimate, life, cost", "candidates from\napproved makers", "worst case from\nthe datasheet", "lifecycle and\nmaterial data", "samples: test\nin the circuit", "approved list,\nwith alternative")
for k, s in enumerate(steps):
    c = k % 3 if k < 3 else 2 - k % 3; x, y = 4 + 89 * c, 10 + 46 * (k // 3); f.box(x, y, 76, 26, s, "g" if k == 5 else "w", 7.2); f.text(x + 2, y - 2.5, str(k + 1), 7.5, "s", bold=True)
f.arrow(80, 23, 93, 23); f.arrow(169, 23, 182, 23); f.arrow(220, 36, 220, 56); f.arrow(182, 69, 169, 69); f.arrow(93, 69, 80, 69)
f.text(134, 45.5, "fails: go back to step 2", 7.2, ital=True); f.save("30R8-02")

f = Fig()
els = (("P2  project management", 92), ("P3  planning of product and process", 88), ("P4  realization of the plan", 90), ("P5  management of own suppliers", 78), ("P6  production process", 86), ("P7  customer care", 95))
def x_30r8_03(p: float):
    return 138 + (p - 50) * 2.2
paper_x = x_30r8_03
f.rect(paper_x(80), 2, paper_x(90) - paper_x(80), 73, "l", 0); f.rect(paper_x(90), 2, paper_x(100) - paper_x(90), 73, "g", 0)
for k, (s, v) in enumerate(els):
    y = 5 + 11.6 * k; f.text(133, y + 6.6, s, 7.2, "e"); f.rect(paper_x(50), y, paper_x(v) - paper_x(50), 8, "h1" if v < 80 else "w", .8); f.text(paper_x(v) + 3 if v < 88 else paper_x(v) - 3, y + 6.4, f"{v}%", 7, "s" if v < 88 else "e")
f.line(paper_x(50), 75, paper_x(100), 75, .8)
for p in (50, 60, 70, 80, 90, 100):
    f.line(paper_x(p), 75, paper_x(p), 77, .6); f.text(paper_x(p) - (3 if p == 100 else 0), 84, f"{p}%", 7)
for p, s in ((65, "C"), (85, "B"), (95, "A")):
    f.text(paper_x(p), 91.5, s, 7.5, bold=True)
f.save("30R8-03")

f = Fig()
a = f.axes(40, 9, 120, 66, (0, 3), (0, 2.6), "", "€ per piece", ((.75, "supplier 1"), (2.25, "supplier 2")), (0, .5, 1, 1.5, 2, 2.5), grid=False)
data = ((1.60, .22, .45, .15), (1.75, .08, .05, .05)); names = ("piece price", "transport, stock", "quality cost", "risk, one source"); fills = ("w", "l", "h1", "gg")
for x, col in zip((.75, 2.25), data):
    y = 0
    for v, fl in zip(col, fills):
        f.rect(a.X(x) - 22, a.Y(y + v), 44, a.Y(y) - a.Y(y + v), fl, .8); y += v
    a.text(x, y + .06, f"{y:.2f} €", "m", bold=True)
for k in range(4):
    f.rect(176, 58 - 14 * k, 9, 9, fills[k], .7); f.text(190, 65.5 - 14 * k, names[k], 7.2, "s")
f.save("30R8-04"); assert abs(sum(data[0]) - 2.42) < 1e-9 and abs(sum(data[1]) - 1.93) < 1e-9

f = Fig()
for k, (s, x, y, fill) in enumerate((("1 record symptom,\nlot, history", 2, 12, "w"), ("2 outside view,\nelectrical test", 68, 12, "w"), ("3 X-ray", 134, 12, "w"), ("4 ultrasound\nmicroscope", 200, 12, "w"), ("5 open the\npackage", 200, 56, "g"), ("6 locate the\nhot spot", 134, 56, "g"), ("7 cross-section,\nelectron microscope", 60, 56, "g"), ("8 cause", 2, 56, "gg"))):
    f.box(x, y, 70 if k == 6 else 46 if k == 7 else 58, 24, s, fill, 7)
for x in (60, 126, 192):
    f.arrow(x, 24, x + 8, 24, .8, s=4)
f.arrow(229, 36, 229, 56, .8); f.arrow(200, 68, 192, 68, .8, s=4); f.arrow(134, 68, 130, 68, .8, s=3.5); f.arrow(60, 68, 48, 68, .8, s=4); f.text(4, 8, "nothing is destroyed, can be repeated", 7.3, "s", ital=True); f.text(258, 90, "destructive: only one chance", 7.3, "e", ital=True); f.line(2, 46, 214, 46, .5, 1); f.save("30R8-05")

f = Fig()
for k, (s, t, fill) in enumerate((("D1 team", "", "w"), ("D2 problem", "facts, numbers", "w"), ("D3 contain", "sort, stop, 24 h", "gg"), ("D4 root cause", "5 whys, test", "g"), ("D5 choose fix", "prove it works", "w"), ("D6 fix", "in series", "w"), ("D7 prevent", "update the FMEA", "g"), ("D8 close", "thank the team", "w"))):
    c, r = (k % 4, k // 4); x, y = 3 + 65 * c, 10 + 34 * r; f.rect(x, y, 57, 24, fill); f.text(x + 28.5, y + (10.5 if t else 14.5), s, 7.4, bold=True); f.text(x + 28.5, y + 19, t, 6.8)
    if c < 3:
        f.arrow(x + 57, y + 12, x + 65, y + 12, .8, s=4)
f.flow([(226.5, 34), (226.5, 39), (31.5, 39), (31.5, 44)], .8, s=4); f.text(131, 81, "why did it happen, and why was it not found earlier?", 7.4, ital=True); f.text(131, 91, "both answers need a proven fix", 7.4, ital=True); f.save("30R8-06")

f = Fig()
for k, s in enumerate(("chip maker", "approved\ndistributor", "your stock", "circuit board\nserial number", "vehicle")):
    x = 2 + 53 * k; f.box(x, 10, 44, 24, s, "g" if k in (0, 1) else "w", 7)
    if k < 4:
        f.arrow(x + 44, 22, x + 53, 22, .8, s=4)
f.box(30, 50, 62, 18, "broker, open market", "w", 7, dash=1); f.flow([(92, 59), (130, 59), (130, 34)], .8, 1, 4); f.flow([(24, 34), (24, 59), (30, 59)], .8, 1, 4)
f.text(140, 48, "check before use:", 7.3, "s", bold=True)
for k, s in enumerate(("marking, date code, lead surface", "X-ray against a known good part", "open one part, electrical test")):
    f.dot(143, 55.5 + 9.5 * k, 1.1); f.text(148, 58 + 9.5 * k, s, 7.2, "s")
f.text(4, 90, "label: maker, part number, lot, date code 2618 = week 18 of 2026", 7.3, "s", ital=True); f.save("30R8-07")
