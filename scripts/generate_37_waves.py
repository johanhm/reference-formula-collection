"""Draw quantum-mechanics figures (37A, 37B); wavefunctions are evaluated from the formulas on the cards."""

from __future__ import annotations

import random
from cmath import exp as cexp
from collections.abc import Iterable
from math import cos, cosh, exp, factorial, pi, sin, sinh, sqrt

from figkit import WIDE, Fig, Point, span

h, hbar, me, qe, c = 6.62607015e-34, 1.054571817e-34, 9.1093837e-31, 1.602176634e-19, 299792458.0
rnd = random.Random(11)


def dots(f: Fig, pts: Iterable[Point], w: float =1.0):
    """Many small round dots in one compact path."""
    f.raw('<path d="' + "".join(f"M{x:.1f} {y:.1f}h.01" for x, y in pts) + f'" stroke="black" stroke-width="{w}" stroke-linecap="round" fill="none"/>')


# ---- 37A-01 Wavelength of photons, electrons and neutrons.
HC = h * c / qe
def lam(K: float, m: float):
    return HC / sqrt(K * K + 2 * K * m)
assert abs(HC * 1e9 - 1239.84) < .01 and abs(lam(100, 510999) - .1226e-9) < 1e-13 and abs(lam(.0253, 939.565e6) - .18e-9) < 1e-12
f = Fig()
a = f.graph((.01, 1e6), (1e-12, 1e-4), "energy [eV]", "wavelength [m]", [(10.0 ** k, f"10^{{{k}}}".replace("-", "−") if k else "1") for k in (-2, 0, 2, 4, 6)], [(10.0 ** k, f"10^{{−{-k}}}") for k in (-12, -10, -8, -6, -4)], logx=True, logy=True)
f.rect(a.X(.01), a.Y(750e-9), a.w, a.Y(380e-9) - a.Y(750e-9), "gg", 0); a.hline(2e-10, 2, .8)
a.curve(lambda E: HC / E); a.curve(lambda E: lam(E, 510998.95), .01, 8.4e5, dash=1); a.curve(lambda E: lam(E, 939.565e6), .01, 800, dash=3); a.dots([(.0253, .18e-9), (3e5, lam(3e5, 510998.95))], 2)
a.text(.7, 6e-6, "photon", "s", 7.5); a.text(60, 1.6e-6, "visible light", "s", 7.5); a.text(1.6, 2.6e-9, "electron", "s", 7.5); a.text(.35, 2.6e-12, "neutron", "e", 7.5); f.line(a.X(.3), a.Y(8e-12), a.X(.5), a.Y(3.4e-11), .5); a.text(9e5, 4e-10, "atom spacing", "e", 7.5); f.save("37A-01")

# ---- 37A-02 Probability density in a box, second state.
def psi(n: float, x: float):
    return sqrt(2) * sin(n * pi * x)
area = sum(psi(2, (k + .5) / 4000) ** 2 for k in range(1000)) / 4000; assert abs(area - .25) < 1e-4
f = Fig()
a = f.graph((0, 1), (-1.7, 2.3), "position *x*/*L*", "", ((0, "0"), (.25, "¼"), (.5, "½"), (.75, "¾"), (1, "1")), (0, 2), grid=False)
a.fill([(x, psi(2, x) ** 2) for x in span(0, .25, 60)], 0, "gg"); a.hline(0, 0, .7); a.curve(lambda x: psi(2, x) ** 2); a.curve(lambda x: psi(2, x), dash=1)
a.text(.165, .45, "25%", "m", 8, bold=True); a.text(.5, 1.75, "|*ψ*|^2 (solid):\nprobability", "m", 7.5); a.text(.53, -.75, "*ψ* (dashed): can be\nnegative or complex", "e", 7.5); f.arrow(a.X(.5), a.Y(.62), a.X(.5), a.Y(.08), .6, s=3.5); a.text(.5, .7, "never here", "m", 7.2, ital=True); f.save("37A-02")

# ---- 37A-03 Double slit built up particle by particle.
f = Fig(WIDE)
sl = (43, 67)
for x in range(12, 60, 8): f.line(x, 20, x, 90, .6)
f.text(35, 13, "plane wave", 7.5)
f.rect(63, 14, 4, sl[0] - 2 - 14, "k", 0); f.rect(63, sl[0] + 2, 4, sl[1] - sl[0] - 4, "k", 0); f.rect(63, sl[1] + 2, 4, 96 - sl[1] - 2, "k", 0)
for y in sl:
    for k in range(1, 7):
        f.arc(66, y, 7 * k, -46, 46, .5)
f.rect(146, 8, 3, 94, "gg", .7); f.text(65, 109, "two slits", 7.5); f.text(148, 110, "screen", 7.5)
f.arrow(56, sl[0], 56, sl[1], .7, both=True, s=3); f.text(52, 58, "*d*", 8.5, "e", bg=True)
f.arrow(68, 100, 145, 100, .6, both=True, s=3); f.text(122, 97, "*L*", 8.5)
def sinc(t: float):
    return 1 if abs(t) < 1e-9 else sin(t) / t
def I(x: float):
    return cos(pi * x) ** 2 * sinc(pi * x / 4.6) ** 2             # x in units of the fringe distance
def hit():
    while True:
        x = rnd.uniform(-3.4, 3.4)
        if rnd.random() < I(x): return x
hits = [(hit(), rnd.random()) for _ in range(3000)]
for i, (N, s) in enumerate(((40, "40 particles"), (400, "400"), (3000, "3000"))):
    x0, w = 172 + 122 * i, 112
    f.rect(x0, 20, w, 46, "w", .8); dots(f, [(x0 + w / 2 + 15.6 * p, 22 + 42 * q) for p, q in hits[:N]], 1.4 if N < 100 else 1.1 if N < 1000 else .8); f.text(x0 + w / 2, 15, s, 7.8, bold=True)
    bins = [0] * 56
    for p, _ in hits[:N]: bins[min(55, int((p + 3.6) / 7.2 * 56))] += 1
    m = max(I(-3.6 + 7.2 * (k + .5) / 56) for k in range(56)); tot = sum(I(-3.6 + 7.2 * (k + .5) / 56) for k in range(56)); sc = 24 / (N * m / tot)
    for k, v in enumerate(bins):
        if v: f.rect(x0 + 2 * k, 99 - min(28, v * sc), 2, min(28, v * sc), "gg", 0)
    f.line(x0, 99, x0 + w, 99, .7)
    f.poly([(x0 + w / 2 + 15.6 * p, 99 - 24 * I(p) / m) for p in span(-3.59, 3.59, 200)], .8)
f.arrow(472, 104.5, 472 + 15.6, 104.5, .7, both=True, s=2.6); f.text(491, 107.5, "Δ*y*", 8, "s"); f.text(228, 109, "count (gray) and |*ψ*|^2 (line)", 7.5, ital=True)
f.save("37A-03")

# ---- 37A-04 Wave packets and their momentum spread.
f = Fig()
for i, sx in enumerate((2.6, .75)):
    y = 26 + 42 * i; sp = 1 / (2 * sx)
    f.line(10, y, 128, y, .5); f.poly([(69 + 9 * x, y - 15 * exp(-x * x / (4 * sx * sx)) * cos(3.4 * x)) for x in span(-6.5, 6.5, 400)], 1)
    f.poly([(69 + 9 * x, y - 15 * exp(-x * x / (4 * sx * sx))) for x in span(-6.5, 6.5, 100)], .6, 2)
    f.arrow(69 - 9 * sx, y + 18.5, 69 + 9 * sx, y + 18.5, .7, both=True, s=3)
    f.line(152, y + 12, 252, y + 12, .5); pk = 24 * (1 if i == 0 else sqrt(.75 / 2.6) ** 1); f.poly([(202 + 26 * p, y + 12 - pk * exp(-p * p / (2 * sp * sp))) for p in span(-1.9, 1.9, 200)], 1.1, 0, "l")
    f.arrow(202 - 26 * sp, y + 18.5, 202 + 26 * sp, y + 18.5, .7, both=True, s=min(3, 24 * sp))
f.text(26, 9, "position", 7.5, "s", ital=True); f.text(176, 9, "momentum", 7.5, "m", ital=True); f.text(140, 24, "↔", 9); f.text(140, 66, "↔", 9)
f.text(108, 46.5, "2 Δ*x*", 7.5, "s"); f.text(84, 88.5, "2 Δ*x*", 7.5, "s"); f.text(212, 46.5, "2 Δ*p*", 7.5, "s"); f.text(224, 88.5, "2 Δ*p*", 7.5, "s"); f.save("37A-04")

# ---- 37A-05 Particle in a box.
E1 = h * h / (8 * me * 1e-18) / qe; assert abs(E1 - .376) < 1e-3
f = Fig(); base, u, x0, L = 84, 7.6, 30, 96
f.poly([(x0, 4), (x0, base), (x0 + L, base), (x0 + L, 4)], 2)
f.rect(x0 - 9, 4, 8, base - 4, "h1", 0); f.rect(x0 + L + 1, 4, 8, base - 4, "h1", 0)
for n in (1, 2, 3):
    y = base - u * n * n; f.line(x0, y, x0 + L, y, .5, 1); f.poly([(x0 + L * x, y - 6.4 * sin(n * pi * x)) for x in span(0, 1, 100)], 1.2); f.text(x0 + L + 13, y + 2.6, f"*n* = {n}", 7.5, "s"); f.text(172, y + 2.6, f"{n * n * E1:.2f} eV", 7.5, "s")
f.arrow(12, base, 12, 6, .7); f.text(9, 44, "energy", 7.3, rot=-90); f.text(x0 + L / 2, 91, "width *L* = 1 nm", 7.5) ; f.text(210, 36, "jump 2 → 1:\nlight of\n1100 nm", 7.5, "s", ital=True); assert abs(HC * 1e9 / (3 * E1) - 1099) < 2
f.save("37A-05")

# ---- 37A-06 Harmonic oscillator.
def herm(n: int, x: float) -> float:
    a_, b_ = 1.0, 2 * x
    if n == 0: return a_
    for k in range(1, n): a_, b_ = b_, 2 * x * b_ - 2 * k * a_
    return b_
def ho(n: int, x: float):
    return herm(n, x) * exp(-x * x / 2) / sqrt(2 ** n * factorial(n) * sqrt(pi))
assert abs(sum(ho(3, x) ** 2 for x in span(-8, 8, 1600)) * .01 - 1) < 1e-3
f = Fig()
def x_37a_06(x: float):
    return 92 + 17 * x
paper_x = x_37a_06
def Y(e: float):
    return 84 - 19.5 * e
f.poly([(paper_x(x), Y(x * x / 2)) for x in span(-2.86, 2.86, 100)], 1.3); f.line(paper_x(-3.9), Y(0), paper_x(3.9), Y(0), .5)
for n in range(4):
    e = n + .5; w = sqrt(2 * e); f.line(paper_x(-w), Y(e), paper_x(w), Y(e), .6, 1); f.poly([(paper_x(x), Y(e) - 7.4 * ho(n, x)) for x in span(-3.7, 3.7, 200)], 1.1); f.text(paper_x(4), Y(e) + 2.5, f"*n* = {n}:  {2 * n + 1}/2 ℏ*ω*", 7.5, "s")
f.arrow(paper_x(-3.6), Y(0), paper_x(-3.6), Y(.5), .7, both=True, s=2.8); f.text(8, 92, "zero-point energy", 7.5, "s"); f.text(218, 40, "equal\nsteps", 7.5, "s", ital=True); f.arrow(214, Y(1.5), 214, Y(2.5), .8, both=True, s=3); f.save("37A-06")

# ---- 37A-07 Tunneling: exact stationary state for a rectangular barrier.
E, V, thick = 1.0, 1.7, 2.6
k, q = 1.0, sqrt(V / E - 1)
M = cosh(q * thick) + 1j * (q * q - k * k) / (2 * k * q) * sinh(q * thick); t_ = cexp(-1j * k * thick) / M
T = abs(t_) ** 2; assert abs(T - 1 / (1 + V * V * sinh(q * thick) ** 2 / (4 * E * (V - E)))) < 1e-12
Cc, Dd = t_ * cexp(1j * k * thick) * (1 + 1j * k / q) / 2, t_ * cexp(1j * k * thick) * (1 - 1j * k / q) / 2
r_ = Cc * exp(-q * thick) + Dd * exp(q * thick) - 1; assert abs(abs(r_) ** 2 + T - 1) < 1e-9
def wave(x: float):
    if x < 0: return cexp(1j * k * x) + r_ * cexp(-1j * k * x)
    if x < thick: return Cc * exp(q * (x - thick)) + Dd * exp(-q * (x - thick))
    return t_ * cexp(1j * k * x)
f = Fig(); scale = 7.4
def x_37a_07(x: float):
    return 112 + scale * x
paper_x = x_37a_07; y0, ph = 44, wave(0).conjugate() / abs(wave(0))
f.rect(paper_x(0), 14, scale * thick, 66, "gg", .9); f.line(10, 80, 252, 80, .9); f.line(10, y0, 252, y0, .5, 1)
f.poly([(paper_x(x), y0 - 11 * (wave(x) * ph).real) for x in span(-13.6, 18.6, 600)], 1.3)
f.text(paper_x(thick / 2), 10, "barrier *V*_0", 7.5); f.text(14, 12, "comes in, mostly reflected", 7.5, "s", ital=True); f.text(250, 20, f"passes with {100 * T:.0f}%:\nsmaller wave, same wavelength", 7.5, "e", ital=True); f.text(250, 76, "*V* = 0", 7.5, "e"); f.text(16, y0 + 32.5, "energy *E* (dashed)", 7.5, "s"); f.arrow(paper_x(0), 86, paper_x(thick), 86, .7, both=True, s=2.6); f.text(paper_x(thick) + 5, 89, "*a*", 8.5, "s")
f.save("37A-07")
kap = sqrt(2 * me * qe) / hbar; assert abs(kap * 1e-9 - 5.12) < .01 and abs(exp(-2 * kap * 1e-10) - .36) < .003

# ==== 37B-01 Measurement of an observable.
f = Fig(); P = (.5, .3, .2)
f.box(6, 32, 62, 28, "state\n*ψ* = Σ *c*_n*ψ*_n", "w", 7.8); f.arrow(68, 46, 88, 46, 1); f.box(88, 32, 44, 28, "measure\n*Â*", "g", 7.8)
for i, p in enumerate(P):
    y = 16 + 30 * i; f.arrow(132, 46, 152, y, .9, s=4); f.text(156, y + 2.6, f"*a*_{i + 1}", 8.5, "s"); f.rect(170, y - 4, 60 * p, 8, "gg", .8); f.text(174 + 60 * p, y + 2.6, f"{100 * p:.0f}%", 7.5, "s"); f.text(224, y + 2.6, f"then *ψ*_{i + 1}", 7.5, "s")
f.text(37, 76, "before: no fixed value", 7.5, ital=True); f.text(6, 90, "probability = |*c*_n|^2", 7.5, "s"); f.save("37B-01")

# ---- 37B-02 Mean and spread of many measurements.
f = Fig()
a = f.graph((-4, 4), (0, .5), "measured value (steps of Δ*A*)", "probability", ((-2, "−2"), (-1, "−1"), (0, "mean"), (1, "+1"), (2, "+2")), (), grid=False)
def gs(x: float):
    return exp(-x * x / 2) / sqrt(2 * pi)
a.fill([(x, gs(x)) for x in span(-1, 1, 60)], 0, "g"); a.curve(gs); cnt: dict[int, int] = {}
for _ in range(70):
    b = round(rnd.gauss(0, 1) / .28); cnt[b] = cnt.get(b, 0) + 1
    if abs(b * .28) < 3.9: f.circle(a.X(b * .28), a.Y(0) - 2.8 - 4.5 * (cnt[b] - 1), 1.9, "w", .7)
a.vline(0, 1, .7, 0, .46); a.text(1.15, .4, "68% within one Δ*A*", "s", 7.5); a.text(1.15, .33, "(for this bell shape)", "s", 7.5); a.text(-3.9, .4, "circles: single results", "s", 7.5); f.save("37B-02")

# ---- 37B-03 Superposition of two box states in time.
f = Fig()
def den(x: float, t: float):
    return (psi(1, x) ** 2 + psi(2, x) ** 2) / 2 + psi(1, x) * psi(2, x) * cos(2 * pi * t)
for i in range(5):
    x0 = 12 + 49 * i; t = i / 4; f.poly([(x0, 12), (x0, 66), (x0 + 40, 66), (x0 + 40, 12)], 1.2); pts = [(x0 + 40 * x, 66 - 15.5 * den(x, t)) for x in span(0, 1, 80)]; f.poly([(x0, 66)] + pts + [(x0 + 40, 66)], 0, 0, "g", True); f.poly(pts, 1.1)
    m = sum(((k + .5) / 400) * den((k + .5) / 400, t) for k in range(400)) / 400; f.line(x0 + 40 * m, 66, x0 + 40 * m, 71, 1.6); f.text(x0 + 20, 80, ("0", "¼ *T*", "½ *T*", "¾ *T*", "*T*")[i], 7.8)
f.text(131, 91, "one period *T* = *h*/(*E*_2 − *E*_1); mark: average position", 7.5, ital=True); f.save("37B-03")

# ---- 37B-05 Hydrogen orbitals.
def evaluate_37b_05(r: float):
    return 2 * exp(-r)
def evaluate_37b_05_2(r: float):
    return (1 - r / 2) * exp(-r / 2) / sqrt(2)
def evaluate_37b_05_3(r: float):
    return r * exp(-r / 2) / (2 * sqrt(6))
def evaluate_37b_05_4(r: float):
    return 4 * r * r * exp(-r / 3) / (81 * sqrt(30))
R = {"1s": evaluate_37b_05, "2s": evaluate_37b_05_2, "2p": evaluate_37b_05_3, "3d": evaluate_37b_05_4}
for nme, fn in R.items(): assert abs(sum((r * fn(r)) ** 2 for r in span(0, 60, 6000)) * .01 - 1) < 2e-3
f = Fig(WIDE)
a = f.axes(34, 10, 170, 74, (0, 18), (0, .58), "distance from the nucleus *r*/*a*_0", "*P*(*r*)", (0, 1, 4, 9, 15), (0, .2, .4))
for nme, d in (("1s", 0), ("2s", 1), ("2p", 2), ("3d", 0)):
    a.curve(lambda r, *, nme = nme: (r * R[nme](r)) ** 2, dash=d, w=1.25 if nme != "3d" else .8)
a.text(2.1, .47, "1s", "s", 8); a.text(4, .215, "2p", "m", 8); a.text(6.9, .175, "2s (dashed)", "s", 8); a.text(10.8, .115, "3d (thin)", "s", 8); a.text(17.8, .5, "shell of radius *r*", "e", 7.5, ital=True)
def evaluate_37b_05_5(s: float, z: float):
    return 1
def evaluate_37b_05_6(s: float, z: float):
    return 1
def evaluate_37b_05_7(s: float, z: float):
    return z
def evaluate_37b_05_8(s: float, z: float):
    return (3 * z * z - 1) / 2
ang = {"1s": evaluate_37b_05_5, "2s": evaluate_37b_05_6, "2p": evaluate_37b_05_7, "3d": evaluate_37b_05_8}
for i, (nme, ext, lab) in enumerate((("1s", 4.2, "*l* = 0, *m* = 0"), ("2s", 12, "*l* = 0, *m* = 0"), ("2p", 13, "*l* = 1, *m* = 0"), ("3d", 24, "*l* = 2, *m* = 0"))):
    cx, cy, Rr = 256 + 80 * i, 46, 37
    def amp(x: float, z: float, *, nme: str = nme):
        return abs(R[nme](sqrt(x * x + z * z)) * ang[nme](x, z / (sqrt(x * x + z * z) or 1)))
    mx = max(amp(x, z) for x in span(-ext, ext, 60) for z in span(.01, ext, 60)); pts = list[Point]()
    while len(pts) < 1300:
        x, z = rnd.uniform(-ext, ext), rnd.uniform(-ext, ext)
        if x * x + z * z < ext * ext and rnd.random() < amp(x, z) / mx: pts.append((cx + Rr * x / ext, cy - Rr * z / ext))
    dots(f, pts, .95); f.text(cx, 95, nme, 9, bold=True); f.text(cx, 105, lab, 7.5)
    px = Rr / ext; L_ = {4.2: 2, 12: 5, 13: 5, 24: 10}[ext]; f.line(cx + 22, 84, cx + 22 + L_ * px, 84, 1); f.text(cx + 22 + L_ * px / 2, 81.5, f"{L_}*a*_0", 7)
f.save("37B-05")

# ---- 37B-04 Angular momentum vectors for l = 2.
f = Fig(); cx, cy, scale = 78, 47, 16.5; Ln = sqrt(6)
f.arrow(cx, 91, cx, 3, .7); f.text(cx - 6, 8, "*z*", 8.5, "e"); f.arc(cx, cy, scale * Ln, -90, 90, .5, 2)
for m in range(-2, 3):
    rho = sqrt(6 - m * m); X_, Y_ = cx + scale * rho, cy - scale * m
    if m: f.ellipse(cx, Y_, scale * rho, 3.2, None, .5, 2)
    f.arrow(cx, cy, X_, Y_, 1.2, s=4.5); f.line(cx, Y_, cx - 3, Y_, .7); f.text(cx - 44 if m else cx - 10, Y_ + 2.6, f"{m:+d}ℏ".replace("-", "−") if m else "0", 7.5, "e"); 
    if m: f.line(cx - 42, Y_, cx - scale * rho - 2, Y_, .4)
f.text(20, 91, "*L*_z", 8.5); f.text(150, 22, "*l* = 2: five directions", 7.5, "s", bold=True); f.text(150, 38, "every arrow has the length\n√6 ℏ = 2.45 ℏ, always more\nthan its largest *z* part, 2ℏ", 7.5, "s"); f.text(150, 74, "the angle around *z*\nhas no fixed value", 7.5, "s", ital=True); f.save("37B-04")

# ---- 37B-06 Stern-Gerlach experiment.
f = Fig()
f.box(6, 34, 28, 24, "oven", "g", 7.5); f.line(34, 46, 58, 46, 1.2); f.rect(50, 28, 3, 15.5, "k", 0); f.rect(50, 48.5, 3, 15.5, "k", 0); f.text(51, 74, "slit", 7.5)
f.poly([(72, 10), (128, 10), (128, 32), (72, 32)], .9, 0, "gg", True); f.poly([(72, 60), (128, 60), (128, 82), (72, 82)], .9, 0, "w", True); f.text(100, 23, "N (edge)", 7.5); f.text(100, 73, "S (groove)", 7.5)
f.line(58, 46, 72, 46, 1.2); f.bend(72, 46, 104, 46, 172, 26, 1.2, 0, False); f.bend(72, 46, 104, 46, 172, 66, 1.2, 0, False); f.line(174, 10, 174, 82, 2); f.dot(173, 26, 2.8); f.dot(173, 66, 2.8); f.text(178, 23, "spin up", 7.5, "s"); f.text(178, 69, "spin down", 7.5, "s"); f.text(100, 90.5, "uneven field pulls on the magnet in the atom", 7.5, ital=True)
f.text(180, 42, "nothing in between:\nonly two values exist", 7.5, "s"); f.save("37B-06")

# ---- 37B-07 Hydrogen series.
RH = 1.0967758e7
def wl(a_: float, b_: float):
    return 1e9 / (RH * (1 / a_ ** 2 - 1 / b_ ** 2))
assert abs(wl(2, 3) - 656.5) < .1 and abs(wl(1, 2) - 121.6) < .1
f = Fig()
a = f.axes(14, 16, 236, 48, (80, 2200), (0, 1), "wavelength [nm]", "", [(v, str(v)) for v in (100, 200, 500, 1000, 2000)], (), logx=True, grid=False)
f.rect(a.X(380), 16, a.X(750) - a.X(380), 48, "g", 0)
for nf, s in ((1, "Lyman"), (2, "Balmer"), (3, "Paschen")):
    for ni in range(nf + 1, nf + 14): f.line(a.X(wl(nf, ni)), 64, a.X(wl(nf, ni)), 26, 1.3 if ni < nf + 4 else .5)
    x = a.X(1e9 * nf * nf / RH); f.line(x, 64, x, 21, .6, 2)
f.text(16, 12, "to *n* = 1 (Lyman)", 7.5, "s"); f.text(a.X(490), 12, "to *n* = 2 (Balmer)", 7.5); f.text(252, 12, "to *n* = 3 (Paschen)", 7.5, "e")
f.save("37B-07")
