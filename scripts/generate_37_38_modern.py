"""Draw the early-quantum, quantum-information and nuclear-energy figures (37C, 37D, 38C)."""

from __future__ import annotations

from math import cos, exp, log10, pi, sin, sqrt

from figkit import TALL, WIDE, Fig, span
from scipy.constants import c, h, k

# 37C-01 Why bound energy is discrete.
f = Fig(TALL)
f.text(92, 10, "1  A trapped wave must fit", 9, bold=True)
for j in (1, 2, 3):
    y = 40 + 40 * (j - 1)
    f.line(30, y - 15, 30, y + 15, 1.6); f.line(150, y - 15, 150, y + 15, 1.6); f.line(30, y, 150, y, .4)
    f.poly([(30 + t, y - 12 * sin(j * pi * t / 120)) for t in span(0, 120, 90)], 1.2)
    f.poly([(30 + t, y + 12 * sin(j * pi * t / 120)) for t in span(0, 120, 90)], .7, 1)
    f.text(156, y + 3, f"*n* = {j}", 8, "s")
f.text(92, 150, "whole half-waves only, so only\ncertain wavelengths and energies exist", 7.5)
f.text(92, 180, "2  An electron wave around a nucleus", 9, bold=True)
for cx, m, ok in ((48, 4, True), (140, 4.4, False)):
    f.circle(cx, 224, 27, None, .5, 2); f.dot(cx, 224, 2.4)
    f.poly([(cx + (27 + 6 * sin(m * t)) * cos(t), 224 - (27 + 6 * sin(m * t)) * sin(t)) for t in span(0, 2 * pi, 200)], 1.2)
    f.text(cx, 270, "4 waves fit: allowed" if ok else "4.4 waves: cancels itself", 7.5)
f.text(94, 284, "*n*λ = 2π*r* gives angular momentum *n*ħ", 7.5)
f.line(196, 4, 196, 294, .5)
f.text(368, 10, "3  Hydrogen: allowed energies and the light they send out", 9, bold=True)
def Y(E: float):
    return 26 + (-E) / 13.6 * 150
f.line(222, 22, 222, 182); f.text(211, 100, "energy [eV]", 7.5, rot=-90)
for m in (1, 2, 3, 4, 5):
    E = -13.6057 / m ** 2
    f.line(222, Y(E), 448, Y(E), 1.2 if m < 4 else .8)
    if m < 4:
        f.text(453, Y(E) + 3 + (4 if m == 3 else 0), f"*n* = {m}   {E:.2f}".replace("-", "−"), 7.5, "s")
f.line(222, Y(0), 448, Y(0), .7, 1); f.text(453, Y(0) + 1, "free electron   0", 7.5, "s")
def nm(i: float, j: float):
    return 1239.842 / (13.5983 * (1 / j ** 2 - 1 / i ** 2)) / 1.00000
x = 238
for i in (2, 3, 4, 5):
    f.arrow(x, Y(-13.6057 / i ** 2), x, Y(-13.6057), .9); x += 18
f.text(266, 188, "Lyman series: ultraviolet", 7.5)
x = 326
for i in (3, 4, 5):
    f.arrow(x, Y(-13.6057 / i ** 2), x, Y(-13.6057 / 4), .9); x += 18
f.text(344, 146, "Balmer series:\nvisible light", 7.5)
f.wave(374, Y(-3.4) + 14, 434, Y(-3.4) + 14, 6, 3, .9, True); f.text(406, Y(-3.4) + 31, "photon *hf* = *E*_i − *E*_f", 7.5)
f.text(368, 206, "4  Seen in a spectrometer: sharp lines, not a rainbow", 9, bold=True)
def X(L: float):
    return 222 + (L - 400) / 300 * 290
f.rect(X(400), 216, 290, 32, "l")
for i, s in ((3, "656 nm"), (4, "486 nm"), (5, "434"), (6, "410")):
    l = 1239.842 / (13.5983 * (1 / 4 - 1 / i ** 2))
    f.line(X(l), 216, X(l), 248, 2); f.text(X(l), 257.5, s, 7.5)
f.text(366, 273, "wavelength in the visible range, 400 to 700 nm. Each line is one jump to *n* = 2.", 7.5)
f.text(366, 286, "Every element has its own pattern: this is how we know what stars are made of.", 7.5)
f.save("37C-01")

# 37C-02 Planck spectra.
def planck(lam: float, T: float):
    return 2 * h * c ** 2 / lam ** 5 / (exp(min(h * c / (lam * k * T), 700)) - 1)
f = Fig()
a = f.graph((0, 3), (0, 14), "wavelength [µm]", "10^{12} W/(sr m^3)", yt=(0, 5, 10))
a.fill([(.38, 14), (.75, 14)], fill="#ececec")
for period, d in ((5000, 0), (4000, 1), (3000, 2)):
    a.curve(lambda u, *, period = period: planck(u * 1e-6, period) / 1e12, .1, dash=d)
a.curve(lambda u: 2 * c * k * 5000 / (u * 1e-6) ** 4 / 1e12, 1.2, dash=3, w=.8)
a.data([(2.898e-3 / T * 1e6, planck(2.898e-3 / T, T) / 1e12) for T in range(2600, 5050, 50)], .6)
a.text(1.5, 11.6, "classical theory, 5000 K"); a.text(1.85, 8.0, "solid: 5000 K"); a.text(1.85, 6.2, "dashed: 4000 K"); a.text(1.85, 4.4, "dotted: 3000 K"); a.text(.36, 12.9, "visible", "e", 7)
f.save("37C-02")

# 37C-03 Photoelectric effect.
f = Fig()
a = f.graph((0, 14), (0, 3.6), "light frequency [10^{14} Hz]", "K_{max} [eV]", yt=(0, 1, 2, 3))
hv = h / 1.602176634e-19 * 1e14
for phi, s, d in ((2.28, "sodium 2.28 eV", 0), (4.3, "zinc 4.3 eV", 1)):
    a.curve(lambda v, *, phi = phi: hv * v - phi, phi / hv, dash=d)
a.text(9.4, 1.9, "sodium 2.28 eV", "e"); a.text(13.8, .1, "zinc 4.3 eV", "e")
a.text(.4, 2.5, "below the threshold:\nno electrons, however\nbright the light")
f.save("37C-03")

# 37C-04 Compton scattering geometry and shift.
f = Fig()
f.wave(6, 50, 62, 50, 7, 3, .9, True); f.dot(68, 50, 3); f.text(30, 40, "λ", 9)
f.wave(71, 46, 112, 14, 5, 3, .9, True); f.text(100, 34, "λ′ > λ", 8.5, "s")
f.arrow(71, 53, 104, 80, 1.1); f.text(84, 82, "e^−", 9); f.line(72, 50, 112, 50, .5, 1); f.arc(68, 50, 22, 0, 38, .6); f.text(98, 47, "θ", 8)
a = f.axes(166, 9, 86, 63, (0, 180), (0, 5), "angle θ [°]", "Δλ [pm]", (0, 90, 180), (0, 2.43, 4.85))
a.curve(lambda t: 2.42631 * (1 - cos(t * pi / 180)))
f.save("37C-04")

# 37C-05 Filling of states.
f = Fig()
for i, (name, spins, y) in enumerate((("1s", (2,), 80), ("2s", (2,), 56), ("2p", (1, 1, 1), 38), ("3s", (0,), 14))):
    x0 = 44
    for j, q in enumerate(spins):
        x = x0 + 26 * j
        f.rect(x, y - 9, 20, 13)
        if q > 0:
            f.arrow(x + 7, y + 2.5, x + 7, y - 8, .9, s=4)
        if q > 1:
            f.arrow(x + 13, y - 8, x + 13, y + 2.5, .9, s=4)
    f.text(36, y, name, 8, "e", ital=True)
f.arrow(12, 86, 12, 6); f.text(8, 46, "energy", 7.5, rot=-90)
f.text(134, 22, "nitrogen: 7 electrons", 8, "s", bold=True)
f.text(134, 40, "at most two per orbital,\nwith opposite spins", 7.5, "s"); f.text(134, 66, "equal orbitals fill singly first\n(Hund's rule)", 7.5, "s")
f.save("37C-05")

# 37D-01 Bloch sphere.
f = Fig()
f.circle(66, 48, 36); f.ellipse(66, 48, 36, 10, None, .6, 1)
f.arrow(66, 48, 66, 4, .7); f.text(73, 9, "|0⟩", 8, "s"); f.text(66, 93, "|1⟩", 8)
f.arrow(66, 48, 92, 24, 1.4); f.dot(92, 24, 2); f.text(97, 22, "|ψ⟩", 8.5, "s"); f.line(92, 24, 92, 54, .5, 2); f.line(66, 48, 92, 54, .5, 2)
f.arc(66, 48, 16, 43, 90, .6); f.text(75, 29, "θ", 8); f.text(80, 60, "φ", 8)
f.text(142, 26, "surface: every pure state", 7.5, "s"); f.text(142, 42, "north and south: 0 and 1", 7.5, "s"); f.text(142, 58, "equator: 50/50 when measured", 7.5, "s"); f.text(142, 74, "inside the sphere: noisy states", 7.5, "s")
f.save("37D-01")

# 37D-02 Bell circuit.
f = Fig()
for y, s in ((30, "|0⟩"), (66, "|0⟩")):
    f.text(18, y + 3, s, 9); f.line(30, y, 168, y)
f.box(52, 19, 22, 22, "H", "w", 9, bold=True); f.dot(112, 30, 3); f.line(112, 30, 112, 73); f.circle(112, 66, 7)
f.line(105, 66, 119, 66)
f.text(63, 54, "superpose", 7.5, ital=True); f.text(112, 86, "CNOT entangles", 7.5, ital=True)
f.text(178, 45, "(|00⟩ + |11⟩)/√2", 8.5, "s"); f.text(178, 60, "results always equal", 7.5, "s")
f.save("37D-02")

# 37D-03 Bell correlation.
f = Fig()
a = f.graph((0, 180), (-1, 1), "angle between detectors [°]", "correlation E", (0, 45, 90, 135, 180), (-1, 0, 1))
a.curve(lambda t: -cos(t * pi / 180)); a.data([(0, -1), (180, 1)], dash=1)
a.text(8, .55, "quantum theory and\nexperiment (solid)"); a.text(98, -.7, "best local hidden-variable\nmodel (dashed)")
f.save("37D-03")

# 37D-04 Relaxation and dephasing.
f = Fig()
a = f.graph((0, 300), (0, 1), "time [µs]", "signal", yt=(0, .5, 1))
a.curve(lambda t: exp(-t / 100)); a.curve(lambda t: .5 + .5 * exp(-t / 60) * cos(2 * pi * t / 40), dash=1)
a.text(150, .29, "excited population, T_1 = 100 µs"); a.text(120, .92, "superposition contrast, T_2 = 60 µs")
f.save("37D-04")

# 37D-05 Free-electron occupation.
f = Fig()
a = f.graph((0, 9), (0, 1.1), "electron energy [eV]", "occupancy", yt=(0, .5, 1))
kb = 8.617333e-5
for period, d in ((1, 0), (3000, 1)):
    a.curve(lambda E, *, period = period: 1 / (exp(min((E - 7) / (kb * period), 700)) + 1), dash=d, count=900)
a.vline(7, 2); a.text(6.9, .16, "E_F = 7.0 eV (copper)", "e"); a.text(1, .85, "all low states are full"); a.text(7.6, .5, "3000 K")
f.save("37D-05")

# 37D-06 Bands: nearly free electron model near the zone edge.
f = Fig()
a = f.graph((-1, 1), (0, 2.6), "wave number k [π/a]", "energy / E_0", (-1, -.5, 0, .5, 1), (0, 1, 2))
U = .3


def band(q: float, s: float):
    q = abs(q)
    e1, e2 = q * q, (q - 2) ** 2
    return (e1 + e2) / 2 + s * sqrt(((e1 - e2) / 2) ** 2 + U * U)


low, hi = band(1, -1), band(1, 1)
a.fill([(-1, hi), (1, hi)], low, "g"); a.curve(lambda q: band(q, -1)); a.curve(lambda q: band(q, 1) if band(q, 1) < 2.6 else None)
a.text(0, 1.0, "band gap: no states", "m", 7.5); a.text(0, .35, "valence band", "m", 7.5); a.text(0, 1.8, "conduction band", "m", 7.5)
f.save("37D-06")

# 37D-07 Laser processes.
f = Fig()
for x, t in ((8, "absorption"), (96, "spontaneous emission"), (184, "stimulated emission")):
    f.line(x + 14, 28, x + 54, 28, 1.3); f.line(x + 14, 68, x + 54, 68, 1.3); f.text(x + 34, 86, t, 7.5)
f.wave(6, 48, 36, 48, 4, 2.4, .8, True); f.arrow(42, 66, 42, 30); f.circle(42, 68, 2.6, "w"); f.dot(42, 28, 2.6)
f.arrow(120, 30, 120, 66); f.dot(120, 28, 2.6); f.wave(126, 48, 160, 48, 4, 2.4, .8, True)
f.wave(180, 48, 204, 48, 3, 2.4, .8, True); f.arrow(212, 30, 212, 66); f.dot(212, 28, 2.6)
f.wave(220, 42, 256, 42, 5, 2.4, .8, True); f.wave(220, 54, 256, 54, 5, 2.4, .8, True)
f.text(4, 24, "E_2", 8, "s"); f.text(4, 71, "E_1", 8, "s"); f.text(258, 14, "two equal photons", 7.5, "e")
f.save("37D-07")

# 37D-08 Superconducting transition and junction.
f = Fig()
a = f.axes(34, 9, 92, 63, (0, 15), (0, 1), "temperature [K]", "resistance", (0, 5, 9.3, 15), (0, 1))
a.data([(0, 0), (9.25, 0), (9.35, .6), (15, .74)]); a.text(1, .2, "exactly zero"); a.text(9, .84, "niobium", "e")
f.box(150, 34, 38, 26, "super-\nconductor", "g", 7); f.rect(188, 34, 7, 26, "k"); f.box(195, 34, 38, 26, "super-\nconductor", "g", 7)
f.line(140, 47, 150, 47); f.arrow(233, 47, 254, 47); f.text(191, 26, "thin barrier, ≈ 1 nm", 7.5); f.text(191, 76, "electron pairs tunnel through\nwithout any voltage", 7.5)
f.save("37D-08")

# 38C-01 Binding energy per nucleon from the semi-empirical mass formula, with measured light nuclei.
def bind(A: float, Z: float):
    N = A - Z
    d = 11.18 / sqrt(A) * (1 if Z % 2 == 0 and N % 2 == 0 else -1 if Z % 2 and N % 2 else 0)
    return 15.75 * A - 17.8 * A ** (2 / 3) - .711 * Z * (Z - 1) / A ** (1 / 3) - 23.7 * (A - 2 * Z) ** 2 / A + d


f = Fig(WIDE)
a = f.axes(40, 8, 300, 76, (0, 240), (0, 9.6), "mass number A", "B / A  [MeV]", (0, 40, 80, 120, 160, 200, 240), (0, 2, 4, 6, 8))
a.data([(A, max(bind(A, Z) for Z in range(1, A)) / A) for A in range(16, 241, 2)])
real = {"²H": (2, 1.112), "³He": (3, 2.573), "⁴He": (4, 7.074), "⁶Li": (6, 5.332), "¹²C": (12, 7.680), "¹⁶O": (16, 7.976), "⁵⁶Fe": (56, 8.790), "²³⁵U": (235, 7.591)}
a.dots(real.values())
for s, dx, dy, an in (("²H", 4, 3, "s"), ("³He", 4, 3, "s"), ("⁴He", 4, 6, "s"), ("⁶Li", 4, 3, "s"), ("⁵⁶Fe", 0, -4, "m"), ("²³⁵U", 0, -5, "m")):
    A, b = real[s]; f.text(a.X(A) + dx, a.Y(b) + dy, s, 7.5, an, bold=True)
f.bend(a.X(24), a.Y(1.4), a.X(38), a.Y(4), a.X(50), a.Y(7.4), 1.2); f.text(a.X(42), a.Y(2.2), "fusion releases energy", 7.5, "s")
f.arrow(a.X(228), a.Y(5.6), a.X(150), a.Y(7.2), 1.2); f.text(a.X(190), a.Y(4.4), "fission releases energy", 7.5)
f.text(446, 14, "energy released per kilogram of fuel", 8, bold=True)
for i, (s, v) in enumerate((("coal burning", 3.0e7), ("uranium-235 fission", 8.1e13), ("deuterium–tritium fusion", 3.4e14), ("matter + antimatter", 9.0e16))):
    y = 24 + 21 * i
    f.text(364, y + 6, s, 7.5, "s"); l = (log10(v) - 6) / 11 * 120
    f.rect(364, y + 9, l, 7, ("w", "g", "gg", "k")[i], .7)
    m, e = f"{v:.1e}".split("e+"); f.text(364 + l + 4, y + 15.5, f"{m} × 10^{{{int(e)}}} J/kg", 7.5, "s")
f.save("38C-01")

# 38C-02 Fission event.
f = Fig()
f.dot(10, 48, 3); f.arrow(14, 48, 40, 48); f.text(22, 40, "n", 8)
f.ellipse(62, 48, 20, 16, "l"); f.text(62, 51, "^{235}U", 8.5); f.arrow(86, 48, 104, 48)
f.ellipse(130, 48, 23, 13, "l"); f.text(130, 51, "unstable", 7.5); f.arrow(156, 42, 180, 26); f.arrow(156, 54, 180, 70)
f.node(192, 19, 12, "Kr", "g", 8); f.node(194, 76, 14, "Ba", "g", 8)
for y in (38, 48, 58):
    f.arrow(160, 48 + (y - 48) * .3, 210, y); f.dot(214, y, 2.6)
f.text(222, 51, "2–3 fast\nneutrons", 7.5, "s")
f.save("38C-02")

# 38C-03 Multiplication over generations.
f = Fig()
a = f.graph((0, 20), (.1, 10), "neutron generation", "neutrons N/N_0", None, ((.1, "0.1"), (1, "1"), (10, "10")), logy=True)
for kk, d, s, y in ((1.1, 1, "k = 1.1  supercritical", 5.6), (1, 0, "k = 1  steady power", 1.18), (.9, 2, "k = 0.9  dies out", .5)):
    a.curve(lambda g, *, kk = kk: kk ** g, dash=d); a.text(11.5 if kk != 1.1 else 9.5, y, s, "s" if kk < 1 or kk == 1 else "e")
f.save("38C-03")

# 38C-04 Cross-section as target area.
f = Fig()
f.poly([(96, 14), (140, 6), (140, 80), (96, 88)], .9, 0, "l", True)
for x, y in ((104, 28), (118, 18), (130, 34), (108, 52), (124, 58), (104, 74), (132, 70), (118, 40)):
    f.dot(x, y, 2.6)
for y in (24, 40, 56, 72):
    f.arrow(14, y, 88, y, .8)
f.text(46, 14, "neutron flux φ", 8); f.arrow(146, 40, 190, 34, .8); f.arrow(146, 58, 190, 64, .8)
f.text(196, 20, "each nucleus offers\nan effective area σ", 7.5, "s")
f.text(196, 52, "1 barn = 10^{−28} m^2", 7.5, "s"); f.text(196, 72, "attenuation: e^{−Nσx}", 7.5, "s")
f.save("38C-04")

# 38C-05 Coulomb barrier with nuclear well.
f = Fig()
a = f.graph((0, 12), (-1.2, 1.2), "separation of nuclei r", "potential energy", (), (0,))
a.data([(0, -1), (2, -1), (2.02, 1.0)] + [(r, 2 / r) for r in span(2.02, 12, 80)])
a.hline(.32, 1, x0=2.2); a.arrow(11.6, .32, 7, .32); a.text(11.8, .5, "incoming nucleus, energy ≪ barrier", "e")
a.text(2.6, .93, "Coulomb repulsion ∝ 1/r"); a.text(2.4, -.8, "strong force binds at about 1 fm")
f.wave(a.X(6.1), a.Y(.32), a.X(2.1), a.Y(.32), 4, 3, .8); a.text(3.2, -.05, "tunneling")
f.save("38C-05")

# 38C-06 Decay heat (Way–Wigner), one year of operation.
f = Fig()
a = f.graph((1, 1e7), (.001, .1), "time after shutdown [s]", "P / P_0", ((1, "1 s"), (60, "1 min"), (3600, "1 h"), (86400, "1 day"), (2.6e6, "1 month")), ((.001, "0.1%"), (.01, "1%"), (.1, "10%")), logx=True, logy=True)
T0 = 3.156e7
a.curve(lambda t: .0622 * (t ** -.2 - (t + T0) ** -.2))
def v_38c_06(t: float):
    return .0622 * (t ** -.2 - (t + T0) ** -.2)
v = v_38c_06
a.dots([(3600, v(3600)), (86400, v(86400))]); a.text(5200, v(3600) * 1.15, f"{v(3600) * 100:.1f}%"); a.text(1.2e5, v(86400) * 1.15, f"{v(86400) * 100:.1f}%")
f.save("38C-06")

# 38C-07 Net proton-proton chain.
f = Fig()
for i in range(4):
    f.node(16, 18 + 20 * i, 7, "p", "w", 8, bold=True)
f.arrow(32, 48, 62, 48)
for dx, dy, q in ((-7, -6, "p"), (7, -6, "n"), (-7, 7, "n"), (7, 7, "p")):
    f.node(84 + dx, 48 + dy, 7, q, "g" if q == "n" else "w", 8, bold=True)
f.text(84, 76, "helium-4", 7.5)
for y, s in ((22, "2 positrons: annihilate, heat"), (42, "2 neutrinos: escape in seconds"), (62, "photons: reach the surface after"), (72, "roughly 10^5 years of scattering")):
    f.text(142, y, s, 7.5, "s")
    if y != 72:
        f.arrow(108, 48 + (y - 45) * .25, 138, y - 2.5, .8)
f.save("38C-07")
