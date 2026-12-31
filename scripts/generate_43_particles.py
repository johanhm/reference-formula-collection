"""Draw the particle-physics figures of chapter 43."""

from __future__ import annotations

from math import exp, pi, sin, sqrt

from figkit import TALL, WIDE, Fig, span

BAR = "\u0304"

# 43A-01 Standard Model table (left) and coupling map (right).
f = Fig(TALL)
f.text(150, 10, "Matter: spin ½ fermions", 9, bold=True)
f.text(289, 10, "Force: spin 1", 9, bold=True)
for i, s in enumerate(("1st generation", "2nd", "3rd")):
    f.text(80 + 64 * i, 21, s, 7, ital=True)
cells = [
    [("u", "up", "2.2 MeV"), ("c", "charm", "1.27 GeV"), ("t", "top", "173 GeV")],
    [("d", "down", "4.7 MeV"), ("s", "strange", "93 MeV"), ("b", "bottom", "4.18 GeV")],
    [("e", "electron", "0.511 MeV"), ("μ", "muon", "105.7 MeV"), ("τ", "tau", "1.777 GeV")],
    [("ν_e", "e-neutrino", "< 1 eV"), ("ν_μ", "μ-neutrino", "< 1 eV"), ("ν_τ", "τ-neutrino", "< 1 eV")]]
charge = ("+⅔", "−⅓", "−1", "0")
for r, row in enumerate(cells):
    y = 26 + 56 * r
    for c, (sym, name, mass) in enumerate(row):
        x = 50 + 64 * c
        f.rect(x, y, 60, 52, "g" if r < 2 else "w", .9, r=3)
        f.text(x + 30, y + 24, sym, 17, bold=True)
        f.text(x + 30, y + 35.5, name, 7.5)
        f.text(x + 30, y + 45.5, mass, 7)
        f.text(x + 56, y + 9.5, charge[r], 7.5, "e")
f.text(14, 82, "QUARKS", 8.5, bold=True, rot=-90)
f.text(24, 82, "color charge: strong force", 7, rot=-90)
f.text(14, 194, "LEPTONS", 8.5, bold=True, rot=-90)
f.text(24, 194, "no color charge", 7, rot=-90)
for r, (sym, name, mass, q) in enumerate((("g", "gluon", "0", "0"), ("γ", "photon", "0", "0"), ("Z", "Z boson", "91.19 GeV", "0"), ("W^±", "W boson", "80.4 GeV", "±1"))):
    y = 26 + 56 * r
    f.rect(258, y, 62, 52, "w", 1.6, r=3)
    f.text(289, y + 24, sym, 17, bold=True)
    f.text(289, y + 35.5, name, 7.5)
    f.text(289, y + 45.5, mass, 7)
    f.text(316, y + 9.5, q, 7.5, "e")
f.rect(50, 252, 270, 26, "w", 1.6, r=3)
f.text(74, 270, "H", 17, bold=True)
f.text(196, 262.5, "Higgs boson, spin 0, 125.2 GeV, charge 0", 7.5)
f.text(196, 272.5, "its field gives mass to W, Z, quarks and charged leptons", 7.5)
f.text(180, 291, "Top right of a box: electric charge in units of *e*. Each fermion also has an antiparticle.", 7)
f.line(334, 6, 334, 290, .5)
f.text(438, 10, "Which field connects to which", 9, bold=True)
N = {"q": (374, 92, "quarks", "g"), "l": (438, 92, "e, μ, τ", "w"), "n": (502, 92, "neutrinos", "w"),
     "g": (374, 208, "gluon", "w"), "a": (438, 208, "photon", "w"), "w": (502, 208, "W, Z", "w"), "h": (438, 32, "Higgs", "w")}
E = [("q", "g", 2.4, 0), ("q", "a", .9, 0), ("l", "a", .9, 0), ("q", "w", .9, 1), ("l", "w", .9, 1), ("n", "w", .9, 1), ("h", "q", .9, 2), ("h", "l", .9, 2)]
for a, b, w, d in E:
    f.line(N[a][0], N[a][1], N[b][0], N[b][1], w, d)
f.poly([(438, 32), (529, 44), (530, 170), (502, 208)], .9, 2)
f.poly([(374, 208), (374, 236), (352, 236), (352, 216)], 2.4)
f.poly([(438, 208), (470, 234), (502, 208)], .9)
f.poly([(502, 208), (502, 238), (527, 238), (527, 216)], .9, 1)
for x, y, s, fill in N.values():
    f.rect(x - 25, y - 11, 50, 22, fill, 1.2 if y > 150 or y < 50 else .9, r=8)
    f.text(x, y + 2.6, s, 8, bold=True)
for i, (w, d, s) in enumerate(((2.4, 0, "strong: color charge"), (.9, 0, "electromagnetic: electric charge"), (.9, 1, "weak: all fermions, also W and Z"), (.9, 2, "Higgs: proportional to mass"))):
    y = 254 + 10.5 * i
    f.line(352, y, 382, y, w, d)
    f.text(389, y + 2.5, s, 7.5, "s")
f.save("43A-01")

# 43A-02 Quanta of one field mode.
f = Fig()
f.line(24, 84, 24, 6); f.arrow(24, 84, 24, 4)
f.text(17, 44, "energy", 7.5, rot=-90)
for k in range(4):
    y = 78 - 20 * k
    f.line(34, y, 92, y, 1.2)
    f.text(96, y + 2.5, ("vacuum", "1 quantum", "2 quanta", "3 quanta")[k], 7.5, "s")
f.arrow(63, 78, 63, 59); f.text(68, 70, "ħω", 8, "s")
for k, a in enumerate((1.2, 9, 15)):
    y = 77 - 31 * k if k else 80
    y = (82, 58, 24)[k]
    f.poly([(150 + t, y - a * sin(2 * pi * t / 34)) for t in span(0, 102, 200)], 1)
f.text(200, 92, "larger wave amplitude = more quanta", 7.5)
f.save("43A-02")

# 43A-03 Matter and antimatter charges.
f = Fig()
f.line(131, 6, 131, 90, .6, 1)
f.text(66, 11, "particle", 8, bold=True); f.text(196, 11, "antiparticle", 8, bold=True)
for y, a, b, qa, qb, name in ((30, "e^−", "e^+", "−1", "+1", "electron / positron"), (54, "u", "u" + BAR, "+⅔", "−⅔", "up / anti-up"), (78, "ν", "ν" + BAR, "0", "0", "neutrino / antineutrino")):
    f.node(24, y, 9, a, size=9, bold=True); f.text(38, y + 3, "charge " + qa, 7.5, "s")
    f.node(238, y, 9, b, "g", 9, bold=True); f.text(224, y + 3, "charge " + qb, 7.5, "e")
    f.text(131, y + 14, name, 7, bg=True, ital=True)
    f.arrow(104, y, 158, y, both=True, s=4)
f.save("43A-03")

# 43A-04 Quark content.
f = Fig()
for x, name, qs, total in ((46, "proton", "uud", "+⅔ +⅔ −⅓ = +1"), (131, "neutron", "udd", "+⅔ −⅓ −⅓ = 0")):
    f.circle(x, 40, 28, "l")
    map_point = ((x - 12, 32), (x + 12, 32), (x, 53))
    for i in range(3):
        a, b = map_point[i], map_point[(i + 1) % 3]
        f.coil(*a, *b, 5, 2, .6)
    for (px, py), q in zip(map_point, qs):
        f.node(px, py, 7, q, "gg" if q == "d" else "w", 8.5, bold=True)
    f.text(x, 78, name, 8, bold=True); f.text(x, 89, total, 7.5)
f.ellipse(216, 40, 30, 17, "l")
f.coil(205, 40, 228, 40, 5, 2, .6)
f.node(203, 40, 7, "u", size=8.5, bold=True); f.node(229, 40, 7, "d" + BAR, "gg", 8.5, bold=True)
f.text(216, 78, "pion π^+", 8, bold=True); f.text(216, 89, "+⅔ +⅓ = +1", 7.5)
f.save("43A-04")

# 43A-05 Yukawa versus Coulomb.
f = Fig()
a = f.graph((0, 4), (-3, 0), "distance r / λ", "V (scaled)", yt=(0, -1, -2, -3))
a.curve(lambda r: -1 / max(r, .01), .05); a.curve(lambda r: -exp(-r) / max(r, .01), .05, dash=1)
a.text(2.1, -1.0, "massless carrier (photon): 1/r"); a.arrow(2.05, -.93, 1.75, -.62, s=4)
a.text(1.0, -1.95, "massive carrier: cut off beyond λ"); a.arrow(.98, -1.85, .6, -1.0, s=4)
f.save("43A-05")

# 43B-01 Weak decays at quark level and annihilation.
f = Fig(WIDE)


def fermion(x: float, y: float, X: float, Y: float, back: bool =False, w: float =1):
    f.line(x, y, X, Y, w)
    mx, my = (x + X) / 2, (y + Y) / 2
    d = -.06 if back else .06
    f.head(mx - (X - x) * d, my - (Y - y) * d, mx + (X - x) * d, my + (Y - y) * d, 5.5)


for ox, title, a, b, quarks, boson, up, dn in ((0, "β^− decay: n → p + e^− + ν" + BAR + "_e", "n", "p", (("d", "u"), ("u", "u"), ("d", "d")), "W^−", "e^−", "ν" + BAR + "_e"),
                                          (182, "β^+ decay: p → n + e^+ + ν_e", "p", "n", (("u", "d"), ("u", "u"), ("d", "d")), "W^+", "ν_e", "e^+")):
    f.text(ox + 82, 9, title, 8.5, bold=True)
    f.rect(ox + 13, 56, 10, 48, "g", 0, r=4); f.rect(ox + 142, 56, 10, 48, "g", 0, r=4)
    for k, (q1, q2) in enumerate(quarks):
        y = 64 + 16 * k
        f.text(ox + 18, y + 2.6, q1, 8.5, bold=(k == 0)); f.text(ox + 147, y + 2.6, q2, 8.5, bold=(k == 0))
        if k:
            fermion(ox + 25, y, ox + 140, y)
        else:
            fermion(ox + 25, y, ox + 72, y, w=1.3); fermion(ox + 72, y, ox + 140, y, w=1.3); f.dot(ox + 72, y, 2.2)
    f.text(ox + 7, 83, a, 10, bold=True); f.text(ox + 159, 83, b, 10, bold=True)
    f.wave(ox + 72, 64, ox + 104, 36, 4.5, 2.6, 1); f.dot(ox + 104, 36, 2.2)
    f.text(ox + 78, 45, boson, 8.5, "e", bold=True)
    fermion(ox + 104, 36, ox + 140, 20, back=(up == "e^+")); fermion(ox + 104, 36, ox + 140, 46, back=dn != "ν_e")
    f.text(ox + 144, 22, up, 8.5, "s"); f.text(ox + 144, 49, dn, 8.5, "s")
f.line(176, 4, 176, 106, .5); f.line(362, 4, 362, 106, .5)
f.text(450, 9, "Annihilation: e^− + e^+ → 2γ", 8.5, bold=True)
f.text(376, 32, "e^−", 9); f.text(376, 92, "e^+", 9)
fermion(384, 30, 448, 36); fermion(384, 88, 448, 82, back=True); fermion(448, 36, 448, 82)
f.dot(448, 36, 2.2); f.dot(448, 82, 2.2)
f.wave(448, 36, 514, 26, 6, 2.6, 1); f.wave(448, 82, 514, 92, 6, 2.6, 1)
f.text(520, 29, "γ", 9, "s"); f.text(520, 95, "γ", 9, "s")
f.text(482, 56, "511 keV each\n(pair at rest)", 7.5)
f.arrow(384, 106, 440, 106, .7); f.text(445, 108.5, "time", 7.5, "s", ital=True)
f.save("43B-01")

# 43B-02 PET geometry.
f = Fig()
f.circle(70, 47, 42, "g"); f.circle(70, 47, 33, "w")
for k in range(24):
    from math import cos
    t = k * pi / 12
    f.line(70 + 33 * cos(t), 47 + 33 * sin(t), 70 + 42 * cos(t), 47 + 42 * sin(t), .5)
f.ellipse(70, 47, 20, 14, "l")
f.wave(76, 44, 100, 27, 5, 2, .9, True); f.wave(76, 44, 44, 67, 6, 2, .9, True); f.dot(76, 44, 2.6)
f.text(126, 22, "ring of gamma detectors", 7.5, "s"); f.line(108, 25, 123, 20, .5)
f.text(126, 42, "positron meets electron:", 7.5, "s"); f.text(126, 52, "two 511 keV photons, back to back", 7.5, "s"); f.line(80, 44, 123, 40, .5)
f.text(126, 72, "both arrive within nanoseconds:", 7.5, "s"); f.text(126, 82, "the source lies on that line", 7.5, "s")
f.save("43B-02")

# 43B-03 Pair production near a nucleus.
f = Fig()
f.wave(14, 52, 104, 52, 9, 3, 1, True); f.text(58, 40, "γ, *E* ≥ 1.022 MeV", 8)
f.dot(108, 52, 2.4)
pts1 = [(108 + t, 52 - .0085 * t * t) for t in span(0, 66, 30)]; pts2 = [(108 + t, 52 + .0085 * t * t) for t in span(0, 66, 30)]
f.flow(pts1, 1.1); f.flow(pts2, 1.1)
f.text(180, 16, "e^−", 10); f.text(180, 94, "e^+", 10)
f.node(108, 78, 9, "Z^+", "g", 7.5); f.line(108, 55, 108, 69, .6, 2)
f.text(92, 77, "nucleus takes up", 7.5, "e"); f.text(92, 87, "recoil momentum", 7.5, "e")
f.text(222, 47, "curving opposite\nways in a\nmagnetic field", 7.5)
f.save("43B-03")

# 43B-04 Two-flavor oscillation.
f = Fig()
a = f.graph((0, 2000), (0, 1), "distance L [km] at E = 1 GeV", "probability", xt=(0, 500, 1000, 1500, 2000), yt=(0, .5, 1))
def p_43b_04(L: float):
    return .99 * sin(1.267 * 2.5e-3 * L) ** 2
a.curve(p_43b_04); a.curve(lambda L: 1 - p_43b_04(L), dash=1)
a.text(1000, .54, "ν_μ remains", "m", bg=False); a.text(500, .58, "appears\nas ν_τ", "m", bg=False)
f.save("43B-04")

# 43B-05 Conservation bookkeeping.
f = Fig()
cols = (("", 30), ("n", 84), ("p", 126), ("e^−", 168), ("ν" + BAR + "_e", 208), ("", 243))
f.text(84, 14, "n", 9, bold=True); f.text(104, 14, "→", 9); f.text(126, 14, "p", 9, bold=True); f.text(147, 14, "+", 9); f.text(168, 14, "e^−", 9, bold=True); f.text(188, 14, "+", 9); f.text(208, 14, "ν" + BAR + "_e", 9, bold=True)
f.line(6, 20, 256, 20, .8)
for r, (name, v) in enumerate((("electric charge", ("0", "+1", "−1", "0")), ("baryon number", ("1", "1", "0", "0")), ("lepton number", ("0", "0", "+1", "−1")), ("spin", ("½", "½", "½", "½")))):
    y = 35 + 17 * r
    f.text(8, y, name, 7.5, "s")
    for x, s in zip((84, 126, 168, 208), v):
        f.text(x, y, s, 8.5)
    f.text(243, y, ("0 = 0", "1 = 1", "0 = 0", "allowed")[r], 7.5, bold=True)
    f.line(6, y + 5, 256, y + 5, .3)
f.save("43B-05")

# 43B-06 Higgs potential.
f = Fig()
a = f.graph((-1.5, 1.5), (-1.1, 1), "field value φ / v", "V (scaled)", xt=(-1, 0, 1), yt=(-1, 0, 1))
a.curve(lambda x: (x * x - 1) ** 2 - 1)
f.circle(a.X(0), a.Y(0) - 4, 4, "gg"); f.circle(a.X(1), a.Y(-1) - 4, 4, "k")
f.flow([(a.X(.1), a.Y(.08)), (a.X(.45), a.Y(-.18)), (a.X(.78), a.Y(-.72))], .9, 1)
a.text(0, .72, "symmetric point:\nunstable", "m"); a.text(.0, -.86, "vacuum, v = 246 GeV", "m")
f.save("43B-06")

# 43B-07 Dirac energy branches.
f = Fig()
a = f.graph((-2, 2), (-2.4, 2.4), "momentum p / (m c)", "E / (m c²)", xt=(-2, -1, 0, 1, 2), yt=(-2, -1, 0, 1, 2))
a.curve(lambda p: sqrt(1 + p * p)); a.curve(lambda p: -sqrt(1 + p * p), dash=1)
a.arrow(0, -.95, 0, .95, both=True, s=4); a.text(.08, -.15, "gap 2 m c^2")
a.text(-1.9, .35, "particle"); a.text(-1.9, -.65, "antiparticle")
f.save("43B-07")
