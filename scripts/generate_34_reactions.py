"""Draw reaction, equilibrium, acid-base and electrochemistry figures (34A, 34B)."""

from __future__ import annotations

import random
from collections.abc import Iterable
from math import exp, log, log10, pi, sqrt

from figkit import WIDE, Fig, Fill, Point, span

R, F_, T0 = 8.314462618, 96485.33212, 298.15
rnd = random.Random(4)


def atom(f: Fig, x: float, y: float, s: str, r: float, fill: Fill ="w", size: float =7):
    f.node(x, y, r, s, fill, size, .8)


# ---- 34A-01 Stoichiometry with a limiting reactant.
f = Fig()
def h2(x: float, y: float): atom(f, x - 5.5, y, "H", 5.5); atom(f, x + 5.5, y, "H", 5.5)
def o2(x: float, y: float): atom(f, x - 7.5, y, "O", 7.5, "gg", 7.5); atom(f, x + 7.5, y, "O", 7.5, "gg", 7.5)
def h2o(x: float, y: float): atom(f, x - 9, y + 6.5, "H", 5.5); atom(f, x + 9, y + 6.5, "H", 5.5); atom(f, x, y, "O", 7.5, "gg", 7.5)
h2(26, 22); h2(26, 42); f.text(26, 63, "2 H_2", 8); f.text(46, 36, "+", 10); o2(66, 32); f.text(66, 63, "O_2", 8)
f.arrow(86, 32, 104, 32, 1); h2o(120, 16); h2o(120, 41); f.text(120, 63, "2 H_2O", 8)
f.text(73, 80, "atoms are only rearranged:\n4 H and 2 O on both sides", 7.5, ital=True)
f.line(140, 6, 140, 90, .5)
f.text(201, 10, "amount [mol]", 7.5)
start, nu = {"H_2": 3, "O_2": 1, "H_2O": 0}, {"H_2": -2, "O_2": -1, "H_2O": 2}
xi = min(start[s] / -nu[s] for s in start if nu[s] < 0); assert xi == 1
for i, s in enumerate(start):
    x = 158 + 34 * i; before, after = start[s], start[s] + nu[s] * xi
    f.rect(x, 76 - 17 * before, 11, 17 * before, "w", .8); f.rect(x + 11, 76 - 17 * after, 11, 17 * after, "gg", .8); f.text(x + 11, 86, s, 8)
    f.text(x + 5.5, 73.5 - 17 * before, before, 7); f.text(x + 16.5, 73.5 - 17 * after, f"{after:g}", 7)
f.line(152, 76, 252, 76, .9); f.rect(196, 17, 7, 7, "w", .8); f.text(206, 23.3, "before", 7.5, "s"); f.rect(196, 28, 7, 7, "gg", .8); f.text(206, 34.3, "after", 7.5, "s")
f.save("34A-01")

# ---- 34A-02 Dilution.
f = Fig()
def flask(x: float, w: float, h: float, base: float =80):
    f.path(f"M{x} {base - h - 8}V{base - 4}Q{x} {base} {x + 4} {base}H{x + w - 4}Q{x + w} {base} {x + w} {base - 4}V{base - h - 8}", 1.1)
    f.rect(x + .6, base - h, w - 1.2, h - 1, "l", 0); f.line(x, base - h, x + w, base - h, .7)
def scatter(x: float, y: float, w: float, h: float, count: int):
    """Mitchell's best-candidate points: random but evenly spread."""
    pts = [(x + w / 2, y + h / 2)]
    while len(pts) < count:
        tries = [(rnd.uniform(x + 4, x + w - 4), rnd.uniform(y + 4, y + h - 4)) for _ in range(40)]
        pts.append(max(tries, key=lambda p: min((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 for q in pts)))
    for p in pts:
        f.dot(*p, 1.5)
flask(18, 40, 20); scatter(18, 60, 40, 20, 16); f.text(38, 91, "*V*_1 = 100 mL", 7.5)
f.arrow(64, 58, 102, 58, 1.1); f.text(83, 52, "add water", 7.5)
flask(108, 56, 57.1); scatter(108, 22.9, 56, 57.1, 16); f.text(136, 91, "*V*_2 = 400 mL", 7.5)
assert abs(56 * 57.1 / (40 * 20) - 4) < .01
f.text(178, 26, "16 particles in both:", 7.5, "s"); f.text(178, 37, "*n* stays the same", 7.5, "s", bold=True)
f.text(178, 56, "*c*_1 = 2.0 mol/L", 7.5, "s"); f.text(178, 68, "*c*_2 = 0.5 mol/L", 7.5, "s"); f.save("34A-02")

# ---- 34A-03 Gibbs energy of two reactions; enthalpy and entropy taken as constant.
NH3, CAL = (-91.8e3, -198.1), (178.3e3, 160.6)
def dG(r: Point, T: float):
    return (r[0] - T * r[1]) / 1e3
Ta, Tc = NH3[0] / NH3[1], CAL[0] / CAL[1]; assert abs(Ta - 463) < 1 and abs(Tc - 1110) < 1
f = Fig()
a = f.graph((250, 1350), (-120, 180), "temperature [K]", "ΔG [kJ/mol]", (300, 500, 700, 900, 1100, 1300), (-100, 0, 100))
f.rect(a.X(250), a.Y(0), a.w, a.Y(-120) - a.Y(0), "l", 0); a.hline(0, 0, .8)
a.curve(lambda T: dG(NH3, T)); a.curve(lambda T: dG(CAL, T), dash=1); a.dots([(Ta, 0), (Tc, 0)], 2.2)
a.text(415, 11, "463 K", "e"); a.text(1120, 11, "1110 K")
a.text(1335, 58, "N_2 + 3 H_2 → 2 NH_3", "e", 7.5); a.text(275, 163, "CaCO_3 → CaO + CO_2 (dashed)", "s", 7.5)
a.text(1335, -98, "Δ*G* < 0: runs by itself", "e", 7.5, ital=True); f.save("34A-03")

# ---- 34A-04 Gibbs energy along the reaction A <-> B in an ideal mixture.
K = 3
def g(x: float):
    return (x * log(x) if x > 0 else 0) + ((1 - x) * log(1 - x) if x < 1 else 0) - x * log(K)
xe = K / (1 + K); assert abs(min(span(0, 1, 1000), key=g) - xe) < .002
f = Fig()
a = f.graph((0, 1), (-1.6, .25), "share of B in the mixture", "*G*/(*RT*)", ((0, "all A"), (.25, "0.25"), (.5, "0.5"), (.75, "0.75"), (1, "all B")), (-1.5, -1, -.5, 0))
a.curve(g); a.dots([(xe, g(xe))], 2.4); a.vline(xe, 1, .6, -1.6, g(xe))
def s_34a_04(x: float):
    return log(x / (1 - x)) - log(K)
s = s_34a_04
for x, d in ((.2, .13), (.965, -.05)):
    y0 = g(x) + .14; f.arrow(a.X(x), a.Y(y0) , a.X(x + d), a.Y(y0 + s(x) * d * .92), 1.3)
a.text(.38, -.42, "*Q* < *K*: forward", "s", 7.5); a.text(.955, -.34, "*Q* > *K*:\nback", "e", 7.5); a.text(.73, -1.14, "equilibrium: *Q* = *K*", "m", 7.5); f.save("34A-04")

# ---- 34A-05 Equilibrium constant against temperature.
N2O4 = (57.2e3, 175.8)
def KT(r: Point, T: float):
    return exp(-(r[0] - T * r[1]) / (R * T))
assert abs(KT(N2O4, 298.15) - .145) < .01
f = Fig()
a = f.graph((300, 700), (1e-4, 1e6), "temperature [K]", "constant K", (300, 400, 500, 600, 700), [(10.0 ** k, f"10^{{{k}}}".replace("-", "−") if k else "1") for k in (-4, -2, 0, 2, 4, 6)], logy=True)
a.hline(1, 0, .7); a.curve(lambda T: KT(NH3, T)); a.curve(lambda T: KT(N2O4, T), dash=1)
a.text(690, 260, "N_2O_4 → 2 NO_2", "e", 7.5); a.text(690, 11, "absorbs heat (dashed)", "e", 7.5)
a.text(308, 1.2e-2, "N_2 + 3 H_2 → 2 NH_3", "s", 7.5); a.text(308, 5e-4, "releases heat", "s", 7.5); f.save("34A-05")

# ---- 34A-06 Common-ion effect.
Ksp = 1.8e-10
def sol(c: float):
    return (-c + sqrt(c * c + 4 * Ksp)) / 2 if c < 1e-3 else Ksp / c
f = Fig()
a = f.graph((1e-7, 1), (1e-10, 1e-3), "chloride already in the water [mol/L]", "AgCl [mol/L]", [(10.0 ** k, f"10^{{−{-k}}}" if k else "1") for k in (-7, -5, -3, -1)], [(10.0 ** k, f"10^{{−{-k}}}") for k in (-10, -8, -6, -4)], logx=True, logy=True)
f.poly([(a.X(c), a.Y(sol(c))) for c in [10 ** t for t in span(-7, 0, 80)]] + [(a.X(1), a.y), (a.X(1e-7), a.y)], 0, 0, "l", True)
a.curve(sol); a.dots([(1e-7, sqrt(Ksp)), (.6, Ksp / .6)], 2.2)
a.text(1.6e-7, 7e-7, "pure water: 1.3 × 10^{−5}", "s", 7.5); a.text(.35, 6e-5, "too much: solid AgCl forms", "e", 7.5, ital=True); a.text(1.6e-7, 2.6e-10, "seawater: 40 000 times less", "s", 7.5); a.arrow(3e-4, 3.6e-10, .3, 3.2e-10, w=.6, s=4); a.text(1.6e-7, 2e-8, "all dissolved", "s", 7.5, ital=True); f.save("34A-06")
assert abs(sqrt(Ksp) - 1.34e-5) < 1e-7 and 40000 < sqrt(Ksp) / (Ksp / .6) < 46000

# ---- 34A-07 Reaction order.
f = Fig()
a = f.graph((0, 5), (0, 1.05), "time *kt* (first order)", "*c*/*c*_0", (0, 1, 2, 3, 4, 5), ((0, "0"), (.25, "¼"), (.5, "½"), (1, "1")))
a.curve(lambda t: exp(-t)); a.curve(lambda t: max(0, 1 - t), 0, 1, dash=2, w=1.4); a.curve(lambda t: 1 / (1 + t), dash=1)
t12 = log(2)
f.poly([(a.X(0), a.Y(.5)), (a.X(t12), a.Y(.5)), (a.X(t12), a.Y(0))], .5); f.poly([(a.X(t12), a.Y(.25)), (a.X(2 * t12), a.Y(.25)), (a.X(2 * t12), a.Y(0))], .5)
a.dots([(t12, .5), (2 * t12, .25)], 2)
a.text(4.9, .87, "zero order (dotted): straight line, then empty", "e", 7.5); a.text(4.9, .7, "first order (solid): halves again and again", "e", 7.5); a.text(4.9, .53, "second order (dashed): long tail", "e", 7.5); f.save("34A-07")

# ---- 34A-08 Barrier and molecules that can pass it.
f = Fig()
a = f.axes(18, 9, 104, 63, (0, 10), (-.6, 1.5), "reaction path", "energy", (), (), grid=False)
a.f.b = [b for b in a.f.b if "energy</text>" not in b]; f.text(10, 40, "energy", 7.3, rot=-90)
def prof(x: float):
    return 1.15 * exp(-((x - 4.6) / 1.35) ** 2) - .33 / (1 + exp(-(x - 5.6) * 2.4))
a.curve(prof, .3, 9.7); a.hline(0, 2, .6, 0, 6.6); a.text(.2, -.22, "reactants", "s", 7.5); a.text(9.9, -.24, "products", "e", 7.5)
pk = max(prof(x) for x in span(3, 6, 300)); f.arrow(a.X(4.45), a.Y(0), a.X(4.45), a.Y(pk), .8, both=True, s=4); a.text(4.75, .42, "*E*_a", "s", 8.5)
f.arrow(a.X(6.45), a.Y(0), a.X(6.45), a.Y(-.33), .8, s=3.4); a.text(6.8, .05, "Δ*H*", "s", 8)
def dens_34a_08(e: float, T: float):
    return 2 * sqrt(e / pi) * (R * T / 1e3) ** -1.5 * exp(-e / (R * T / 1e3))
Ea, dens = 22.0, dens_34a_08
a = f.axes(150, 9, 102, 63, (0, 40), (0, .21), "energy of a molecule", "", (), (), grid=False)
for T, d in ((300, 0), (600, 1)):
    if d:
        a.fill([(e, dens(e, T)) for e in span(Ea, 40, 60)], 0, "gg")
    a.curve(lambda e, *, T = T: dens(e, T), .001, dash=d)
a.vline(Ea, 0, .8, 0, .072); a.text(Ea, .08, "*E*_a", "m", 8.5); a.text(6.6, .155, "cold", "s", 7.5); a.text(8.4, .115, "hot (dashed)", "s", 7.5); f.line(a.X(10.5), a.Y(.11), a.X(7.5), a.Y(dens(7.5, 600) + .002), .5); f.line(a.X(29), a.Y(.042), a.X(26), a.Y(.009), .5); a.text(26, .048, "can react", "s", 7.5); f.text(139, 42, "share", 7.3, rot=-90)
f.save("34A-08")

# ==== 34B-01 pH scale.
f = Fig()
def X(p: float):
    return 17 + p * 16.3
for p in range(14):
    f.rect(X(p), 40, 16.3, 14, f"#{int(150 + 105 * (1 - abs(p + .5 - 7) / 7)):02x}" * 1 + f"{int(150 + 105 * (1 - abs(p + .5 - 7) / 7)):02x}" * 2, 0)
f.rect(X(0), 40, 14 * 16.3, 14, None, .9)
for p in range(15):
    f.line(X(p), 50, X(p), 54, .6); f.text(X(p), 62.5, p, 7)
for p, s, row in ((0, "battery\nacid", 0), (2.4, "lemon\njuice", 0), (5, "coffee", 0), (7.4, "blood", 0), (10, "soap", 0), (12.6, "bleach", 0)):
    y = 17 if "\n" in s else 25.6
    f.text(max(X(p), 24), y, s, 7.5); f.line(X(p), 29, X(p), 40, .6)
for p, s in ((1.5, "stomach"), (5.6, "clean rain"), (8.1, "seawater")):
    f.text(X(p), 77, s, 7.5); f.line(X(p), 54, X(p), 70 if p != 8.1 else 56.2, .6)
f.line(X(8.1), 64.4, X(8.1), 70, .6)
f.text(17, 90, "acidic: more H^+", 7.5, "s", ital=True); f.text(X(7), 90, "neutral", 7.5, ital=True); f.text(X(14), 90, "alkaline: more OH^−", 7.5, "e", ital=True); f.save("34B-01")

# ---- 34B-02 Weak acid and buffer.
pKa = 4.76
def frac(p: float):
    return 1 / (1 + 10 ** (pKa - p))
f = Fig()
a = f.graph((1, 9), (0, 1), "pH", "share", (1, 3, 5, 7, 9), (0, .5, 1))
f.rect(a.X(pKa - 1), a.y, a.X(pKa + 1) - a.X(pKa - 1), a.h, "l", 0); a.vline(pKa, 1, .6)
a.curve(frac); a.curve(lambda p: 1 - frac(p), dash=1); a.dots([(pKa, .5)], 2.2)
a.text(1.25, .84, "acid HA (dashed)", "s", 7.5); a.text(8.8, .84, "ion A^−", "e", 7.5); a.text(pKa, .05, "pH = p*K*_a", "m", 7.5, bg=True); a.text(pKa + 1.15, .46, "gray: useful buffer range", "s", 7.5); f.save("34B-02")

# ---- 34B-03 Titration curves from the charge balance.
def ph(vb: float, Ka: float | None =None, ca: float =.1, va: float =25, cb: float =.1):
    A, B = ca * va / (va + vb), cb * vb / (va + vb)
    lo, hi = 0, 14
    m = None
    for _ in range(60):
        m = (lo + hi) / 2; h = 10 ** -m
        q = h + B - 1e-14 / h - (A if Ka is None else A * Ka / (Ka + h))
        lo, hi = (m, hi) if q > 0 else (lo, m)
    assert m is not None
    return m
assert abs(ph(25) - 7) < .01 and abs(ph(25, 10 ** -pKa) - 8.73) < .02 and abs(ph(12.5, 10 ** -pKa) - pKa) < .02
f = Fig()
a = f.graph((0, 50), (0, 14), "base added [mL]", "pH", (0, 12.5, 25, 37.5, 50), (0, 7, 14))
a.curve(ph, count=600); a.curve(lambda v: ph(v, 10 ** -pKa), dash=1, count=600); a.vline(25, 2, .6); a.dots([(25, 7), (25, ph(25, 10 ** -pKa))], 2.2); a.dots([(12.5, pKa)], 2.2, "w")
a.text(1, 8.3, "weak acid (dashed)", "s", 7.5); a.text(1, 5.55, "half: pH = p*K*_a", "s", 7.5); a.text(24, 12.2, "equivalence point", "e", 7.5); a.text(49, 8.4, "weak: pH 8.7", "e", 7.5); a.text(49, 5.6, "strong: pH 7", "e", 7.5); a.text(6, 2.45, "strong acid", "s", 7.5); f.save("34B-03")

# ---- 34B-04 Nernst equation.
s10 = R * T0 / F_ * log(10); assert abs(s10 - .05916) < 1e-5
f = Fig()
a = f.graph((1e-4, 1e4), (-280, 280), "reaction quotient Q", "E − E° [mV]", [(10.0 ** k, f"10^{{{k}}}".replace("-", "−") if k else "1") for k in (-4, -2, 0, 2, 4)], (-200, 0, 200), logx=True)
a.hline(0, 0, .6); a.vline(1, 0, .6)
for z, d in ((1, 0), (2, 1)):
    a.curve(lambda q, *, z = z: -s10 * 1e3 / z * log10(q), dash=d)
f.poly([(a.X(1e-3), a.Y(177.5)), (a.X(1e-2), a.Y(177.5)), (a.X(1e-2), a.Y(118.3))], .7); a.text(1.3e-2, 158, "59 mV per factor of ten", "s", 7.5)
a.text(1.3e-4, 12, "*z* = 2 (dashed)", "s", 7.5); a.text(4e2, -230, "*z* = 1", "e", 7.5); a.text(8e3, 30, "products build up: voltage falls", "e", 7.5, ital=True); f.save("34B-04")

# ---- 34B-05 Daniell cell and the potential ladder.
f = Fig(WIDE)
def beaker(x: float, w: float, top: float, base: float =100):
    f.path(f"M{x} {top}V{base - 4}Q{x} {base} {x + 4} {base}H{x + w - 4}Q{x + w} {base} {x + w} {base - 4}V{top}", 1.1)
for x in (26, 178):
    f.rect(x + .6, 56, 98.8, 43.4, "l", 0); f.line(x, 56, x + 100, 56, .6); beaker(x, 100, 46)
f.path("M104 88V46Q104 38 112 38H192Q200 38 200 46V88H190V52Q190 48 186 48H118Q114 48 114 52V88Z", .9, 0, "#d8d8d8")
f.text(152, 45.8, "salt bridge", 7.5); f.rect(54, 30, 13, 58, "gg", .9); f.rect(239, 30, 13, 58, "g", .9)
f.text(60.5, 72, "Zn", 8, bold=True); f.text(245.5, 72, "Cu", 8, bold=True)
f.line(60.5, 30, 60.5, 13, .9); f.line(245.5, 30, 245.5, 13, .9); f.line(60.5, 13, 138, 13, .9); f.line(166, 13, 245.5, 13, .9); f.node(152, 13, 12, "1.10 V", "w", 7.2)
f.head(100, 13, 110, 13); f.head(200, 13, 212, 13); f.text(98, 8.5, "electrons", 7.5); f.text(208, 8.5, "electrons", 7.5)
f.arrow(54, 78, 38, 78, .9, s=4); f.text(38, 72, "Zn^{2+}", 7.5); f.arrow(267, 78, 253, 78, .9, s=4); f.text(266, 72, "Cu^{2+}", 7.5)
f.text(88, 66, "anions", 7, ital=True); f.text(216, 66, "cations", 7, ital=True)
f.arrow(100, 84, 84, 84, .7, s=3.5); f.arrow(204, 84, 220, 84, .7, s=3.5)
f.text(76, 109, "anode (−): Zn → Zn^{2+} + 2 e^−", 7.8); f.text(228, 109, "cathode (+): Cu^{2+} + 2 e^− → Cu", 7.8)
f.line(300, 4, 300, 108, .5)
f.text(420, 9, "standard potentials *E*° at 25 °C [V]", 8, bold=True)
def XP(v: float):
    return 326 + (v + 3.2) / 6.2 * 200
f.arrow(XP(-3.2), 58, XP(3.05), 58, 1)
for v, s, up, dy in ((-3.04, "Li", 1, 0), (-1.66, "Al", 1, 0), (-.76, "Zn", 1, 0), (0, "H_2", 1, 0), (.80, "Ag", 1, 0), (1.5, "Au", 1, 0), (2.87, "F_2", 1, 0), (-.44, "Fe", 0, 0), (.34, "Cu", 0, 0), (1.23, "O_2", 0, 0)):
    x = XP(v); f.dot(x, 58, 2.1)
    f.line(x, 58, x, 44 if up else 71, .5); f.text(x, 32 if up else 79, s, 8, bold=True); f.text(x, 41 if up else 88, f"{v:+.2f}".replace("-", "−") if v else "0", 7)
f.arrow(XP(-.76), 22, XP(.34), 22, .9, both=True, s=4); f.line(XP(-.76), 25, XP(-.76), 19, .5); f.line(XP(.34), 25, XP(.34), 19, .5); f.text(XP(-.21), 18.5, "1.10 V", 7.5)
f.text(326, 103, "gives electrons easily", 7.5, "s", ital=True); f.text(526, 103, "takes electrons easily", 7.5, "e", ital=True)
f.save("34B-05")

# ---- 34B-06 Copper plating.
m = 63.546 * 3600 / (2 * F_); assert abs(m - 1.186) < .001
f = Fig()
f.rect(24.6, 42, 118.8, 41.4, "l", 0); f.line(24, 42, 144, 42, .6); f.path("M24 32V80Q24 84 28 84H140Q144 84 144 80V32", 1.1)
f.rect(40, 26, 11, 48, "gg", .9); f.rect(117, 26, 11, 48, "g", .9); f.rect(113.5, 43, 3.5, 31, "k", 0); f.rect(128, 43, 3.5, 31, "k", 0)
f.line(45.5, 26, 45.5, 10, .9); f.line(122.5, 26, 122.5, 10, .9); f.line(45.5, 10, 80, 10, .9); f.line(88, 10, 122.5, 10, .9); f.line(80, 4, 80, 16, 1); f.line(88, 7, 88, 13, 2.2)
f.text(74, 7, "+", 8); f.text(94, 7.5, "−", 8); f.head(68, 10, 60, 10); f.head(103, 10, 113, 10); f.text(61, 21, "e^−", 8); f.text(108, 21, "e^−", 8)
for x, y in ((60, 54), (74, 66), (88, 52)):
    f.node(x, y, 6.6, "", "w", 7); f.text(x, y + 2.3, "Cu^{2+}", 6.5); 
f.arrow(68, 54, 80, 54, .7, s=3.5); f.arrow(82, 66, 106, 66, .7, s=3.5); f.arrow(96, 52, 110, 52, .7, s=3.5)
f.text(45.5, 92, "anode: copper", 7.5); f.text(122.5, 92, "cathode: part", 7.5)
f.text(158, 18, "1 A for 1 hour:", 7.5, "s", bold=True); f.text(158, 31, "*Q* = 3600 C", 7.5, "s"); f.text(158, 43, "*n*_e = 0.0373 mol", 7.5, "s"); f.text(158, 55, "*m* = 1.19 g copper", 7.5, "s"); f.text(158, 73, "black: new layer, 13 µm\nif spread over 1 dm^2", 7.5, "s", ital=True)
assert abs(m / 8.96 / 100 * 1e4 - 13.2) < .1 and abs(3600 / F_ - .0373) < 1e-4
f.save("34B-06")

# ---- 34B-07 Pourbaix diagram of iron at an ion activity of 1e-6 (Fe, Fe3O4, Fe2O3 as solids).
k, lg = .05916, -6
E1 = -.440 + k / 2 * lg                             # Fe2+ + 2e = Fe
E2 = .771                                           # Fe3+ + e = Fe2+
p3 = (-lg - .72) / 3                                # Fe3+ hydrolysis to Fe2O3
def E23(p: float):
    return .728 - 3 * k * p - k * lg           # Fe2O3 / Fe2+
def E24(p: float):
    return .980 - 4 * k * p - 1.5 * k * lg     # Fe3O4 / Fe2+
def E04(p: float):
    return -.085 - k * p                       # Fe3O4 / Fe
def E43(p: float):
    return .221 - k * p                        # Fe2O3 / Fe3O4
pa, pb = (E24(0) - E23(0)) / k, (-.085 - E1) / k
assert abs(E23(p3) - E2) < .01 and abs(E43(pa) - E23(pa)) < .01 and abs(E24(pb) - E1) < .01
f = Fig()
a = f.graph((0, 14), (-1.2, 1.5), "pH", "potential E [V]", (0, 2, 4, 6, 8, 10, 12, 14), (-1, 0, 1), grid=False)
def P(q: Iterable[Point]):
    return [(a.X(x), a.Y(y)) for x, y in q]
f.poly(P([(0, E1), (pb, E1), (14, E04(14)), (14, -1.2), (0, -1.2)]), 0, 0, "g", True)
f.poly(P([(pb, E1), (pa, E23(pa)), (p3, E2), (p3, 1.5), (14, 1.5), (14, E04(14))]), 0, 0, "h1", True)
f.poly(P([(0, E1), (pb, E1), (14, E04(14))]), 1.1); f.poly(P([(pb, E1), (pa, E23(pa)), (p3, E2), (p3, 1.5)]), 1.1); f.poly(P([(0, E2), (p3, E2)]), .8); f.poly(P([(pa, E43(pa)), (14, E43(14))]), .8)
f.poly(P([(0, 1.229), (14, 1.229 - 14 * k)]), .8, 1); f.poly(P([(0, 0), (14, -14 * k)]), .8, 1)
a.text(3.6, -.98, "immune: metal Fe", "s", 7.5, bg=True); a.text(.2, .12, "corrosion: Fe^{2+}", "s", 7.5); a.text(.15, .9, "Fe^{3+}", "s", 7); a.text(8.3, .12, "passive: oxide film", "s", 7.5, bg=True); a.text(10.2, 1.12, "O_2 line", "s", 7, bg=True); a.text(.2, -.36, "H_2 line", "s", 7); f.save("34B-07")
