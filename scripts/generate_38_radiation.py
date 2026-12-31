"""Draw nuclide, decay and radiation figures (38A, 38B)."""

from __future__ import annotations

import itertools
import random
from math import cos, exp, log, pi, sin, sqrt

from figkit import TALL, WIDE, Fig

NA, YEAR, LN2 = 6.02214076e23, 365.25 * 86400, log(2)
rnd = random.Random(5)


def nucleus(f: Fig, x: float, y: float, Z: int, N: int, r: float =3.1, spread: float | None =None):
    """Nucleons in a sunflower arrangement: gray protons, white neutrons, evenly mixed."""
    A = Z + N; pts = [(k + .5, (k * 2.39996)) for k in range(A)]
    kinds = [int((k + 1) * Z / A) > int(k * Z / A) for k in range(A)]
    s = (spread or 1.02) * r
    for (q, t), p in sorted(zip(pts, kinds), key=lambda e: -e[0][0]):
        f.circle(x + s * sqrt(q) * cos(t) * 1.15, y + s * sqrt(q) * sin(t) * 1.15, r, "gg" if p else "w", .7)


# ---- 38A-01 Nuclide notation and carbon isotopes.
f = Fig()
f.text(24, 38, "14", 11, "e"); f.text(24, 53, "6", 11, "e"); f.text(26, 50, "C", 22, "s")
f.text(58, 26, "mass number *A*", 7.5, "s"); f.line(56, 24, 25, 32, .5); f.text(58, 38, "= protons + neutrons", 7.5, "s"); f.text(58, 62, "charge number *Z*", 7.5, "s"); f.line(56, 60, 26, 52, .5); f.text(58, 74, "= protons", 7.5, "s")
f.line(134, 6, 134, 88, .5)
for i, (N, s1) in enumerate(((6, "stable"), (7, "stable"), (8, "decays"))):
    x = 158 + 38 * i; nucleus(f, x, 38, 6, N, 3.6); f.text(x, 66, f"^{{{6 + N}}}C", 9, bold=True); f.text(x, 77, s1, 7.5)
f.text(196, 12, "gray: 6 protons, white: neutrons", 7.5); f.text(196, 90, "same element, same chemistry", 7.5, ital=True); f.save("38A-01")

# ---- 38A-02 Mass defect of helium-4.
mp, mn, ma = 1.007276467, 1.008664916, 4.001506179
dm = 2 * mp + 2 * mn - ma; Eb = dm * 931.49410; assert abs(dm - .030377) < 1e-6 and abs(Eb - 28.296) < .002
f = Fig(); t = .13; cx, cy, L = 82, 20, 52
lx, ly, rx, ry = cx - L * cos(t), cy + L * sin(t), cx + L * cos(t), cy - L * sin(t)
f.line(lx, ly, rx, ry, 2); f.poly([(cx, 20), (cx - 7, 84), (cx + 7, 84)], .9, 0, "l", True); f.line(cx - 24, 84, cx + 24, 84, 1.4); f.dot(cx, 20, 2.4)
for x, y in ((lx, ly), (rx, ry)):
    f.line(x, y, x - 20, y + 36, .6); f.line(x, y, x + 20, y + 36, .6); f.line(x - 22, y + 36, x + 22, y + 36, 1.4)
for k, g in enumerate(("gg", "gg", "w", "w")): f.circle(lx - 13.5 + 9 * k, ly + 31.6, 3.9, g, .8)
nucleus(f, rx, ry + 28.8, 2, 2, 3.9); f.text(lx, ly + 47, "4.0319 u", 7.8); f.text(rx, ry + 47, "4.0015 u", 7.8)
f.text(158, 22, "missing: 0.0304 u", 7.8, "s", bold=True); f.text(158, 36, "× 931.5 MeV per u", 7.8, "s"); f.text(158, 50, "= 28.3 MeV released", 7.8, "s"); f.text(158, 70, "7.1 MeV per nucleon:\nvery tightly bound", 7.5, "s", ital=True); f.save("38A-02")

# ---- 38A-03 Stable nuclides and the uranium-238 decay chain.
STABLE = """1:1,2|2:3,4|3:6,7|4:9|5:10,11|6:12,13|7:14,15|8:16,17,18|9:19|10:20,21,22|11:23|12:24,25,26|13:27|14:28,29,30|15:31|16:32,33,34,36|17:35,37|18:36,38,40|19:39,41|20:40,42,43,44,46|21:45|22:46,47,48,49,50|23:51|24:50,52,53,54|25:55|26:54,56,57,58|27:59|28:58,60,61,62,64|29:63,65|30:64,66,67,68,70|31:69,71|32:70,72,73,74|33:75|34:74,76,77,78,80|35:79,81|36:80,82,83,84,86|37:85|38:84,86,87,88|39:89|40:90,91,92,94|41:93|42:92,94,95,96,97,98|44:96,98,99,100,101,102,104|45:103|46:102,104,105,106,108,110|47:107,109|48:106,108,110,111,112,114|49:113|50:112,114,115,116,117,118,119,120,122,124|51:121,123|52:120,122,123,124,125,126|53:127|54:126,128,129,130,131,132,134|55:133|56:132,134,135,136,137,138|57:139|58:136,138,140,142|59:141|60:142,143,145,146,148|62:144,149,150,152,154|63:153|64:154,155,156,157,158,160|65:159|66:156,158,160,161,162,163,164|67:165|68:162,164,166,167,168,170|69:169|70:168,170,171,172,173,174,176|71:175|72:176,177,178,179,180|73:181|74:180,182,183,184,186|76:184,187,188,189,190,192|77:191,193|78:192,194,195,196,198|79:197|80:196,198,199,200,201,202,204|81:203,205|82:204,206,207,208"""
ST = [(int(z), int(a)) for z, row in (r.split(":") for r in STABLE.split("|")) for a in row.split(",")]
assert 245 < len(ST) < 256 and 43 not in {z for z, _ in ST} and 61 not in {z for z, _ in ST}
f = Fig(TALL); s = 1.6; x0, y0 = 30, 186
f.text(148, 10, "About 250 stable nuclides form a narrow valley", 8.5, bold=True)
def x_38a_03(N: float):
    return x0 + s * N
def y_38a_03(Z: float):
    return y0 - s * Z
X, Y = x_38a_03, y_38a_03
for m in (20, 28, 50, 82, 126):
    f.raw(f'<path d="M{X(m):.1f} {y0}V{Y(98):.1f}" stroke="#c4c4c4" stroke-width=".6"/>'); f.text(X(m), Y(98) - 2, m, 6.8)
for m in (20, 28, 50, 82):
    f.raw(f'<path d="M{x0} {Y(m):.1f}H{X(150):.1f}" stroke="#c4c4c4" stroke-width=".6"/>'); f.text(x0 - 3, Y(m) + 2.5, m, 6.8, "e")
f.arrow(x0, y0, X(154), y0, .8); f.arrow(x0, y0, x0, Y(101), .8); f.line(X(0), Y(0), X(92), Y(92), .7, 1); f.text(X(60), Y(66), "*N* = *Z*", 7.5, "e")
f.text(X(75), y0 + 12, "neutrons *N*", 7.8); f.text(8, Y(50), "protons *Z*", 7.8, rot=-90)
f.raw('<path d="' + "".join(f"M{X(a - z) - s / 2:.1f} {Y(z) - s / 2:.1f}h{s}v{s}h-{s}z" for z, a in ST) + '" fill="black"/>')
for z, a in ((90, 232), (92, 235), (92, 238)): f.rect(X(a - z) - s / 2, Y(z) - s / 2, s, s, "w", .5)
f.text(X(3), Y(75), "too many protons:", 7.5, "s", bg=True); f.text(X(3), Y(69.5), "β^+ or electron capture", 7.5, "s", bg=True)
f.text(X(87), Y(41.5), "too many neutrons: β^−", 7.5, "s", bg=True); f.text(X(137), Y(89.5), "too heavy: α", 7.5, "e", bg=True); f.text(X(143.5), Y(95.5), "U", 7.5, bold=True); f.text(X(134), Y(80), "Pb", 7.5, bold=True)
gx, c0, g = X(117), 152, 12.5                                          # decay directions, magnified
f.rect(gx - 2.6 * g, c0 - 2.2 * g, 5.2 * g, 4.5 * g, "w", .7); f.rect(gx - 4, c0 - 4, 8, 8, "k", 0)
for dN, dZ, lab, lx, ly in ((-2, -2, "α", -2.1, -1.35), (-1, 1, "β^−", -1.75, 1.35), (1, -1, "β^+", 1.75, -1.3)):
    k = .62 if abs(dN) == 2 else 1.05; f.arrow(gx, c0, gx + g * dN * k, c0 - g * dZ * k, 1.2, s=4.5); f.text(gx + g * lx, c0 - g * ly + (2 if ly > 0 else 3), lab, 8.5)
f.text(gx + 17, c0 - 14, "γ: stays", 7.2)
f.text(148, 216, "Why more neutrons than protons?", 8, bold=True); f.text(148, 229, "Every proton repels all other protons, but the strong nuclear force only\nreaches the nearest neighbors. Extra neutrons add binding without repulsion.\nBeyond lead (*Z* = 82) even that is not enough: no nuclide is stable.", 7.8)
f.text(148, 266, "Gray lines: magic numbers 20, 28, 50, 82, 126, filled shells as in atoms.\nNuclei with these numbers are especially stable. White: thorium-232,\nuranium-235 and uranium-238, so long-lived that they still exist.", 7.8)
f.line(283, 4, 283, 294, .5)
f.text(411, 10, "Decay chain of uranium-238", 8.5, bold=True)
CH = [("U", 92, 238), ("Th", 90, 234), ("Pa", 91, 234), ("U", 92, 234), ("Th", 90, 230), ("Ra", 88, 226), ("Rn", 86, 222), ("Po", 84, 218), ("Pb", 82, 214), ("Bi", 83, 214), ("Po", 84, 214), ("Pb", 82, 210), ("Bi", 83, 210), ("Po", 84, 210), ("Pb", 82, 206)]
def u_38a_03(z: float):
    return 303 + 22 * (z - 82)
def v_38a_03(a: float):
    return 26 + 30.5 * (238 - a) / 4
U, V = u_38a_03, v_38a_03
steps = {"α": 0, "β": 0}
for (e1, z1, a1), (e2, z2, a2) in itertools.pairwise(CH):
    if a1 == a2: steps["β"] += 1; assert z2 == z1 + 1; f.arrow(U(z1) + 8.5, V(a1), U(z2) - 8.5, V(a2), .9, s=3.4)
    else: steps["α"] += 1; assert (z1 - z2, a1 - a2) == (2, 4); f.arrow(U(z1) - 5, V(a1) + 6.5, U(z2) + 5, V(a2) - 6.5, .9, s=4); f.text((U(z1) + U(z2)) / 2 - 5, (V(a1) + V(a2)) / 2 - 1, "α", 8, "e")
assert steps == {"α": 8, "β": 6}
for e, z, a in CH: f.box(U(z) - 8.5, V(a) - 6.5, 17, 13, f"^{{{a}}}{e}", "gg" if e == "Rn" else "w" if a > 206 else "g", 7.2, .8)
for a, z, side, s_ in ((238, 92, "e", "4.5 billion years"), (234, 90, "e", "24 days, 1.2 minutes, 246 000 years"), (230, 90, "s", "75 000 years"), (226, 88, "s", "1600 years"), (222, 86, "s", "3.8 days: radon, a gas"), (218, 84, "s", "3.1 minutes"), (214, 84, "s", "27 min, 20 min, 0.16 ms"), (210, 84, "s", "22 years, 5 days, 138 days"), (206, 82, "s", "stable")):
    f.text(U(z) + (12 if side == "s" else -12), V(a) + 2.6, s_, 7.5, side)
f.text(350, V(206) + 2.6, "down left: 8 α steps, right: 6 β^− steps", 7.5, "s")
f.text(411, 291, "Each jump turns the nucleus into another element.", 7.8, ital=True); f.save("38A-03")

# ---- 38A-04 Decay law with a simulated sample.
f = Fig()
a = f.graph((0, 5), (0, 1.05), "time in half-lives *t*/*T*_{½}", "*N*/*N*_0", (0, 1, 2, 3, 4, 5), ((0, "0"), (.25, "¼"), (.5, "½"), (1, "1")))
a.curve(lambda t: 2 ** -t); M = 40; times = sorted(-log(rnd.random()) / LN2 for _ in range(M)); st = [(0, 1.0)]
for k, t in enumerate(times):
    if t > 5: break
    st += [(t, 1 - k / M), (t, 1 - (k + 1) / M)]
a.data(st, .6)
for k in (1, 2): f.poly([(a.X(k - 1), a.Y(2.0 ** -k)), (a.X(k), a.Y(2.0 ** -k)), (a.X(k), a.Y(0))], .6, 1)
a.dots([(k, 2.0 ** -k) for k in range(6)], 2); a.text(1.25, .83, "smooth: average of very many nuclei", "s", 7.5); a.text(1.25, .68, "steps: 40 nuclei, each decays by chance", "s", 7.5); f.save("38A-04")

# ---- 38A-05 Growth of a short-lived daughter: radium-226 and radon-222.
Aact = LN2 / (1600 * YEAR) * NA / 226.025; assert abs(Aact - 3.66e10) < 2e8
f = Fig(); l2 = LN2 / 3.8235
a = f.graph((0, 30), (0, 1.2), "time in a closed box [days]", "activity *A*/*A*_1", (0, 3.8, 10, 20, 30), (0, .5, 1))
a.hline(1, 1, 1.1); a.curve(lambda t: 1 - exp(-l2 * t)); a.curve(lambda t: exp(-l2 * t), dash=2); f.poly([(a.X(0), a.Y(.5)), (a.X(3.8235), a.Y(.5)), (a.X(3.8235), a.Y(0))], .5, 2)
a.text(29.5, 1.07, "radium (dashed): practically constant", "e", 7.5); a.text(11.5, .7, "radon grows until it decays", "s", 7.5); a.text(11.5, .56, "as fast as it is made", "s", 7.5); a.text(11.5, .22, "radon alone, without radium (dotted)", "s", 7.5); f.save("38A-05")

# ==== 38B-01 The kinds of decay.
f = Fig(WIDE)
P = (("alpha (α)", "^{241}Am → ^{237}Np + α", "*Z* − 2, *A* − 4", "smoke detector"), ("beta minus (β^−)", "^{14}C → ^{14}N + e^− + ν̄", "*Z* + 1, *A* same", "dating old wood"), ("beta plus (β^+)", "^{18}F → ^{18}O + e^+ + ν", "*Z* − 1, *A* same", "PET scanner"), ("gamma (γ)", "^{99m}Tc → ^{99}Tc + γ", "*Z* and *A* same", "medical imaging"))
for i, (t, eq, ch, use) in enumerate(P):
    x = 68 + 134 * i
    if i: f.line(x - 67, 4, x - 67, 107, .5)
    f.text(x, 10, t, 8.5, bold=True); nucleus(f, x - 24, 42, (12, 6, 9, 11)[i], (15, 8, 9, 15)[i], 3.6)
    f.text(x, 79, eq, 8); f.text(x, 91, ch, 7.8); f.text(x, 103, use, 7.5, ital=True)
f.arrow(66, 42, 86, 42, 1.2); nucleus(f, 97, 42, 2, 2, 3.6); f.text(97, 63, "He nucleus", 7.5)
f.arrow(196, 38, 232, 26, 1.2); f.dot(236, 25, 2.4); f.text(238, 20, "electron", 7.5); f.arrow(196, 46, 232, 58, .8, 1); f.text(240, 67, "antineutrino", 7.5)
f.arrow(331, 38, 366, 26, 1.2); f.circle(370, 25, 2.4, "w", .9); f.text(372, 20, "positron", 7.5); f.arrow(331, 46, 366, 58, .8, 1); f.text(372, 67, "neutrino", 7.5)
f.wave(468, 42, 512, 42, 5, 3, .9, True); f.text(494, 32, "photon", 7.5); f.text(494, 57, "141 keV", 7.5)
f.save("38B-01")

# ---- 38B-02 Discrete and continuous spectra.
f = Fig()
a = f.axes(18, 12, 94, 58, (5.3, 5.6), (0, 1.1), "energy [MeV]", "", ((5.3, "5.3"), (5.4, "5.4"), (5.5, "5.5"), (5.6, "5.6")), ())
for e, p in ((5.486, .848), (5.443, .131), (5.388, .0166)): f.line(a.X(e), a.Y(0), a.X(e), a.Y(p / .9), 2.2)
f.text(9, 42, "number", 7.3, rot=-90); a.text(5.31, .62, "5.486 MeV", "s", 7.5); f.text(65, 8, "alpha, americium-241", 7.5)
me, Q = 510.999, 156.5
def beta(K: float):
    if not 0 < K < Q: return 0
    W = K + me; p = sqrt(K * K + 2 * K * me); eta = 7 / 137.036 * W / p
    return p * W * (Q - K) ** 2 * 2 * pi * eta / (1 - exp(-2 * pi * eta))
ks = [Q * (k + .5) / 2000 for k in range(2000)]; bm = max(map(beta, ks)); mean = sum(k * beta(k) for k in ks) / sum(map(beta, ks)); assert abs(mean - 49) < 1.5
a = f.axes(150, 12, 102, 58, (0, 170), (0, 1.1), "electron energy [keV]", "", (0, 49, 100, 156), ())
a.fill([(k, beta(k) / bm) for k in ks[::20]], 0, "l"); a.curve(lambda k: beta(k) / bm, .3, Q); a.vline(49, 1, .7, 0, 1); f.text(201, 8, "beta, carbon-14", 7.5); a.text(82, .84, "the neutrino", "s", 7.2); a.text(82, .69, "takes the rest", "s", 7.2); a.text(52, .12, "mean", "s", 7.2); f.save("38B-02")

# ---- 38B-03 Attenuation of 1 MeV photons (NIST mass attenuation coefficients).
MU = {"lead": .0710 * 11.35, "iron": .0600 * 7.874, "concrete": .0650 * 2.3, "water": .0707 * 1.0}
f = Fig()
a = f.graph((0, 60), (1e-3, 1), "thickness [cm]", "share passing", (0, 10, 20, 30, 40, 50, 60), [(1, "1"), (.1, "0.1"), (.01, "0.01"), (.001, "0.001")], logy=True)
for (s_, mu), d in zip(MU.items(), (0, 1, 3, 2)): a.curve(lambda x, *, mu = mu: exp(-mu * x), 0, min(60, log(1000) / mu), dash=d)
a.text(1.2, .0016, "lead", "s", 7.5); a.text(16, .0016, "iron", "s", 7.5); a.text(31, .0016, "concrete", "s", 7.5); a.text(47, .0125, "water", "s", 7.5)
half = {k: LN2 / v for k, v in MU.items()}; assert [round(v, 1) for v in half.values()] == [.9, 1.5, 4.6, 9.8]
a.text(59.5, .42, "half stopped by: lead 0.9, iron 1.5,\nconcrete 4.6, water 9.8 cm", "e", 7.5); f.save("38B-03")

# ---- 38B-04 What stops which radiation.
f = Fig()
for x, w, fl, s_ in ((74, 2.5, "w", "paper"), (112, 7, "g", "aluminum\n5 mm"), (152, 13, "k", "lead\n10 cm"), (204, 26, "dots", "water\n1 m")): f.rect(x, 6, w, 66, fl, .8); f.text(x + w / 2, 80, s_, 7.2)
for y, s_, xe, d in ((14, "alpha", 73, 0), (30, "beta", 114, 0), (46, "gamma", 0, 0), (62, "neutrons", 218, 1)):
    f.text(8, y + 2.6, s_, 7.8, "s", bold=True)
    if s_ == "gamma":
        f.wave(46, y, 152, y, 15, 2.6, .9); f.wave(165, y, 186, y, 3, 1.1, .7, True)
    else:
        f.arrow(46, y, xe, y, 1.5 if s_ == "alpha" else 1, d, s=4.5)
        if s_ != "alpha" and xe < 200: f.line(xe - 1, y - 3, xe - 1, y + 3, 1)
f.save("38B-04")

# ---- 38B-05 Dose quantities.
assert abs(1 / 4186 * 1e3 - .239) < 1e-3
f = Fig()
f.box(6, 8, 50, 26, "source\nBq = decays/s", "w", 7.2); f.arrow(56, 21, 72, 21, 1); f.box(72, 8, 46, 26, "energy\nGy = J/kg", "g", 7.2); f.arrow(95, 34, 95, 52, 1); f.text(100, 46, "× *w*_R", 8, "s"); f.box(72, 52, 46, 26, "risk\nSv = J/kg", "gg", 7.2); f.text(6, 56, "1 Gy heats", 7.5, "s", ital=True); f.text(6, 66, "water by only", 7.5, "s", ital=True); f.text(6, 76, "0.24 mK", 7.5, "s", ital=True)
f.line(138, 6, 138, 88, .5); f.text(200, 13, "radiation weight *w*_R", 7.8, bold=True)
for i, (s_, w) in enumerate((("photons, electrons", 1), ("protons", 2), ("neutrons, slow", 2.5), ("neutrons, 1 MeV", 20.7), ("alpha particles", 20))):
    y = 21 + 13.5 * i; f.text(205, y + 6.5, s_, 7.2, "e"); f.rect(208, y, 1.75 * w, 8, "gg", .7); f.text(211 + 1.75 * w, y + 6.5, f"{w:g}" if w < 20.5 else "21", 7, "s")
assert abs(5 + 17 * exp(-log(2 * 1) ** 2 / 6) - 20.7) < .1 and abs(2.5 + 18.2 * exp(-log(1e-8) ** 2 / 6) - 2.5) < .01
f.save("38B-05")

# ---- 38B-06 Geiger tube and its pulses.
f = Fig()
f.rect(18, 22, 84, 30, "l", 1.2, r=5); f.line(30, 37, 118, 37, 1.1); f.wave(28, 2, 52, 30, 4, 2.2, .8, True); f.text(62, 14, "radiation frees electrons", 7.5, "s")
for q in range(9): f.dot(55 + 1.5 * (q % 3) + 6 * (q // 3), 32 + (q * 5) % 7 - 3, .9)
f.text(16, 62, "gas-filled tube,", 7.5, "s"); f.text(16, 71, "wire at +500 V", 7.5, "s"); f.zigzag(118, 37, 118, 62, 4, 3); f.line(118, 62, 118, 70, .9); f.line(112, 70, 124, 70, 1); f.line(115, 73, 121, 73, .8); f.dot(118, 37, 1.8); f.arrow(118, 37, 142, 37, .9); f.text(16, 86, "one particle, one avalanche, one pulse", 7.5, "s", ital=True)
f.line(150, 44, 254, 44, .5); f.arrow(150, 44, 150, 20, .6, s=3.5); f.text(156, 19, "voltage", 7.2, "s"); f.text(254, 53, "time", 7.2, "e")
for x in (164, 186, 226): f.poly([(x, 44), (x + 1, 26)] + [(x + 1 + k, 44 - 18 * exp(-k / 3.6)) for k in range(1, 14)], 1)
f.poly([(193, 44), (194, 38)] + [(194 + k, 44 - 6 * exp(-k / 3)) for k in range(1, 5)], .7, 2)
f.arrow(186, 60, 200, 60, .7, both=True, s=2.8); f.text(193, 70, "dead time *τ*: second", 7.5); f.text(193, 79, "particle is missed", 7.5); f.save("38B-06")

# ---- 38B-07 Doses in daily life.
f = Fig()
a = f.axes(112, 6, 138, 68, (1e-3, 1e4), (0, 7), "effective dose [mSv], logarithmic", "", [(1e-3, "0.001"), (1e-1, "0.1"), (10, "10"), (1000, "1000")], (), logx=True)
for i, (s_, v, fl) in enumerate((("dental X-ray", .005, "g"), ("flight of 10 hours", .05, "g"), ("public limit, 1 year", 1, "w"), ("nature, 1 year", 2.4, "gg"), ("CT scan of the chest", 7, "g"), ("worker limit, 1 year", 20, "w"), ("deadly without care", 4000, "k"))):
    y = 8 + 9.4 * i; f.rect(a.x, y, a.X(v) - a.x, 6.4, fl, .7); f.text(108, y + 5.6, s_, 7.2, "e")
    if v < 1000: f.text(a.X(v) + 3, y + 5.6, f"{v:g}", 6.8, "s", bg=True)
f.save("38B-07")
