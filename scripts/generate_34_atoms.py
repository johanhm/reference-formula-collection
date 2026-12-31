"""Draw the periodic table, bonding, battery and corrosion figures (34C, 34D)."""

from __future__ import annotations

from math import exp, log10

from figkit import TALL, Fig

# Symbol, abridged standard atomic weight (mass number of a long-lived isotope in brackets).
DATA = """H 1.008,He 4.003,Li 6.94,Be 9.012,B 10.81,C 12.01,N 14.01,O 16.00,F 19.00,Ne 20.18,Na 22.99,Mg 24.31,Al 26.98,Si 28.09,P 30.97,S 32.06,Cl 35.45,Ar 39.95,K 39.10,Ca 40.08,Sc 44.96,Ti 47.87,V 50.94,Cr 52.00,Mn 54.94,Fe 55.85,Co 58.93,Ni 58.69,Cu 63.55,Zn 65.38,Ga 69.72,Ge 72.63,As 74.92,Se 78.97,Br 79.90,Kr 83.80,Rb 85.47,Sr 87.62,Y 88.91,Zr 91.22,Nb 92.91,Mo 95.95,Tc [97],Ru 101.1,Rh 102.9,Pd 106.4,Ag 107.9,Cd 112.4,In 114.8,Sn 118.7,Sb 121.8,Te 127.6,I 126.9,Xe 131.3,Cs 132.9,Ba 137.3,La 138.9,Ce 140.1,Pr 140.9,Nd 144.2,Pm [145],Sm 150.4,Eu 152.0,Gd 157.3,Tb 158.9,Dy 162.5,Ho 164.9,Er 167.3,Tm 168.9,Yb 173.0,Lu 175.0,Hf 178.5,Ta 180.9,W 183.8,Re 186.2,Os 190.2,Ir 192.2,Pt 195.1,Au 197.0,Hg 200.6,Tl 204.4,Pb 207.2,Bi 209.0,Po [209],At [210],Rn [222],Fr [223],Ra [226],Ac [227],Th 232.0,Pa 231.0,U 238.0,Np [237],Pu [244],Am [243],Cm [247],Bk [247],Cf [251],Es [252],Fm [257],Md [258],No [259],Lr [262],Rf [267],Db [268],Sg [269],Bh [270],Hs [269],Mt [277],Ds [281],Rg [282],Cn [285],Nh [286],Fl [290],Mc [290],Lv [293],Ts [294],Og [294]"""
EL = [e.split() for e in DATA.replace("\n", "").split(",")]
assert len(EL) == 118


def place(Z: int) -> tuple[float, int, str]:
    """Row, column and block of element Z in the 18-column table (f block below)."""
    for row, (first, size) in enumerate(((1, 2), (3, 8), (11, 8), (19, 18), (37, 18), (55, 32), (87, 32)), 1):
        if first <= Z < first + size:
            i = Z - first
            if size == 2:
                return row, 1 if i == 0 else 18, "s"
            if i < 2:
                return row, i + 1, "s"
            if size == 32 and 2 <= i < 16:
                return row + 2.35, i + 2, "f"
            col = i + 1 if size == 18 else 18 - (size - 1 - i)
            return row, col, "p" if col > 12 else "d"
    raise ValueError(f"Unknown atomic number: {Z}")


f = Fig(TALL)
W, H = 28.6, 29.5
for z, (sym, wt) in enumerate(EL, 1):
    row, col, blk = place(z)
    x, y = 14 + (col - 1) * W, 13 + (row - 1) * H
    f.rect(x, y, W, H, {"s": "w", "p": "#dcdcdc", "d": "#f0f0f0", "f": "#c4c4c4"}[blk], .6)
    f.text(x + 2, y + 7, z, 6, "s"); f.text(x + W / 2, y + 18.5, sym, 12, bold=True); f.text(x + W / 2, y + 26.6, wt, 6)
for g in range(1, 19):
    top = {1: 0, 18: 0}.get(g, 1 if g == 2 or g > 12 else 3)
    f.text(14 + (g - .5) * W, 10.5 + top * H, g, 7, bold=True)
for p in range(1, 8):
    f.text(7, 13 + (p - .42) * H, p, 7, bold=True)
f.box(116, 14, 58, 36, "", "w", lw=.8)
f.text(120, 24, "26", 8, "s"); f.text(145, 34, "Fe", 14, bold=True); f.text(145, 45, "55.85", 7.5)
f.line(130, 21, 184, 18, .5); f.text(187, 20.5, "atomic number *Z* = protons", 7.5, "s"); f.line(160, 43, 184, 42, .5); f.text(187, 45, "atomic weight (g/mol)", 7.5, "s")
for i, (b, s) in enumerate((("w", "s block"), ("#dcdcdc", "p block"), ("#f0f0f0", "d block: transition metals"), ("#c4c4c4", "f block"))):
    x = (116, 162, 208, 312)[i]
    f.rect(x, 56, 9, 9, b, .6); f.text(x + 12, 63.5, s, 7.5, "s")
zig = [(5, 1), (5, 2), (6, 2), (6, 3), (7, 3), (7, 4), (8, 4), (8, 5), (9, 5), (9, 6)]
f.poly([(14 + (c + 7) * W, 13 + r * H) for c, r in zig], 2.2)
f.text(116, 78, "left of the thick line: metals; right of it: non-metals", 7.5, "s")
f.text(22, 13 + 7.35 * H + 16, "57–70: La to Yb", 7.2, "s"); f.text(22, 13 + 8.35 * H + 16, "89–102: Ac to No", 7.2, "s")
f.save("34C-01")

# 34C-02 Orbital filling order.
f = Fig()
order = [["1s"], ["2s", "2p"], ["3s", "3p", "3d"], ["4s", "4p", "4d", "4f"], ["5s", "5p", "5d"], ["6s", "6p"]]
def P(r: float, c: float):
    return (34 + 24 * c, 12 + 14.6 * r)
for total in range(7):
    cells = [(r, total - r) for r in range(6) if 0 <= total - r < len(order[r]) ]
    if cells:
        (x0, y0), (x1, y1) = P(*min(cells)), P(*max(cells))
        f.arrow(x0 + 13, y0 - 9, x1 - 13, y1 + 6.5, .6, s=4)
for r, row in enumerate(order):
    for c, s in enumerate(row):
        x, y = P(r, c); f.circle(x, y, 6.6, "w", 0); f.text(x, y + 2.6, s, 8)
f.text(146, 18, "Fe (26): [Ar] 3d^6 4s^2", 8, "s"); f.text(146, 34, "Cu (29): [Ar] 3d^{10} 4s^1", 8, "s"); f.text(146, 44, "exception: a full d shell wins", 7.5, "s", ital=True)
f.text(146, 64, "capacity: s 2, p 6, d 10, f 14", 7.5, "s"); f.text(146, 78, "outer electrons set the chemistry", 7.5, "s")
f.save("34C-02")

# 34C-03 First ionization energies.
IE = [13.598, 24.587, 5.392, 9.323, 8.298, 11.260, 14.534, 13.618, 17.423, 21.565, 5.139, 7.646, 5.986, 8.152, 10.487, 10.360, 12.968, 15.760, 4.341, 6.113]
f = Fig()
a = f.graph((0, 21), (0, 27), "atomic number Z", "energy [eV]", (1, 5, 10, 15, 20), (0, 10, 20))
a.data(list(enumerate(IE, 1)), .9); a.dots(list(enumerate(IE, 1)))
for z, s, dy in ((2, "He", 1), (10, "Ne", 1), (18, "Ar", 1), (3, "Li", -3.6), (11, "Na", -3.6), (19, "K", -3.6)):
    a.text(z + (.35 if dy > 0 else 0), IE[z - 1] + dy, s, "s" if dy > 0 else "m", bold=True)
f.save("34C-03")

# 34C-04 Bond character by electronegativity difference.
f = Fig()
f.arrow(14, 58, 252, 58, 1.1)
def x_34c_04(d: float):
    return 18 + d / 3.3 * 224
paper_x = x_34c_04
for d in (0, 1, 2, 3):
    f.line(paper_x(d), 55, paper_x(d), 61, .8); f.text(paper_x(d), 70, d, 7.5)
f.text(131, 82, "electronegativity difference Δχ (Pauling)", 7.5)
for d, s, up in ((0, "H–H", 0), (.35, "C–H", 1), (.96, "H–Cl", 0), (1.24, "H–O", 1), (2.23, "Na–Cl", 0), (3.0, "Li–F", 1)):
    f.dot(paper_x(d), 58, 2.2); f.text(paper_x(d), 48 - 10 * up, s, 7.5, bold=True); f.line(paper_x(d), 50 - 10 * up, paper_x(d), 56, .4)
for x0, x1, s in ((0, .5, "covalent"), (.5, 1.7, "polar covalent"), (1.7, 3.2, "ionic")):
    f.arrow(paper_x(x0) + 1, 18, paper_x(x1) - 1, 18, .7, both=True, s=3.5); f.text((paper_x(x0) + paper_x(x1)) / 2, 12, s, 8)
for d in (.5, 1.7):
    f.line(paper_x(d), 14, paper_x(d), 58, .5, 1)
f.save("34C-04")

# 34C-05 Morse curve of H2.
f = Fig()
a = f.graph((0, 4), (-5, 5), "distance between nuclei [Å]", "energy [eV]", yt=(-4, 0, 4))
D, equilibrium_distance, bond_scale = 4.75, .741, 1.94
a.curve(lambda r: D * (1 - exp(-bond_scale * (r - equilibrium_distance))) ** 2 - D, .2); a.hline(0, 1)
a.arrow(equilibrium_distance, -.1, equilibrium_distance, -4.55, both=True, s=4); a.text(1.2, -4.0, "← depth *D*_e = 4.75 eV"); a.text(.95, 3.0, "nuclei repel"); a.text(2.2, -1.6, "electrons shared between\nthe nuclei attract")
a.dots([(equilibrium_distance, -4.75)]); a.text(.2, -4.6, "0.74 Å")
f.save("34C-05")

# 34D-01 Lennard-Jones and typical energies.
f = Fig()
a = f.axes(30, 9, 92, 63, (.9, 2.5), (-1.3, 2), "distance r/σ", "V/ε", (1, 1.5, 2), (-1, 0, 1))
a.curve(lambda r: 4 * (r ** -12 - r ** -6)); a.hline(0, 1)
f.text(200, 10, "typical strength [kJ/mol]", 7.5, bold=True)
for i, (s, lo, hi, t) in enumerate((("dispersion", .3, 10, "0.1–10"), ("dipole–dipole", 2, 20, "2–20"), ("hydrogen bond", 10, 40, "10–40"), ("covalent bond", 150, 1000, "150–1000"))):
    y = 24 + 19 * i
    def x_34d_01(v: float):
        return 188 + 20 * (log10(v) + .5)
    paper_x = x_34d_01
    f.text(184, y + 3, s, 7.5, "e"); f.rect(paper_x(lo), y - 3, paper_x(hi) - paper_x(lo), 7, "g" if i < 3 else "k", .6)
f.text(222, 94, "logarithmic scale", 7, ital=True)
f.save("34D-01")

# 34D-02 VSEPR shapes.
f = Fig()
for x, name, ang, kind in ((26, "linear", "180°", "CO_2"), (78, "trigonal", "120°", "BF_3"), (131, "tetrahedral", "109.5°", "CH_4"), (184, "pyramidal", "107°", "NH_3"), (236, "bent", "104.5°", "H_2O")):
    ends = {"linear": ((-16, 0), (16, 0)), "trigonal": ((0, -17), (-15, 9), (15, 9)), "tetrahedral": ((0, -17), (-15, 8), (15, 8), (5, 14)), "pyramidal": ((-14, 10), (14, 10), (3, 15)), "bent": ((-14, 11), (14, 11))}[name]
    for dx, dy in ends:
        f.line(x, 36, x + dx, 36 + dy, 1.3)
    for k in range({"pyramidal": 1, "bent": 2}.get(name, 0)):
        ox = 0 if name == "pyramidal" else (-7 if k == 0 else 7)
        f.ellipse(x + ox, 25, 4, 7, "dots", .6, rot=ox * 3)
    for dx, dy in ends:
        f.circle(x + dx, 36 + dy, 4.2, "w")
    f.circle(x, 36, 6, "gg"); f.text(x, 66, kind, 8, bold=True); f.text(x, 77, name, 7.5); f.text(x, 88, ang, 7.5)
f.save("34D-02")

# 34D-03 Functional groups.
f = Fig()
rows = (("alcohol", "R–OH", "ethanol"), ("aldehyde", "R–CHO", "formaldehyde"), ("ketone", "R–CO–R′", "acetone"), ("carboxylic acid", "R–COOH", "acetic acid"), ("ester", "R–COO–R′", "polyester"), ("amine", "R–NH_2", "epoxy hardener"), ("amide", "R–CO–NH–R′", "nylon, protein"))
f.text(8, 9, "group", 7.5, "s", bold=True); f.text(92, 9, "structure", 7.5, "s", bold=True); f.text(178, 9, "example", 7.5, "s", bold=True); f.line(6, 12.5, 256, 12.5, .7)
for i, (g, s, e) in enumerate(rows):
    y = 22.5 + 11.4 * i
    f.text(8, y, g, 7.5, "s"); f.text(92, y, s, 8, "s"); f.text(178, y, e, 7.5, "s"); f.line(6, y + 3, 256, y + 3, .25)
f.save("34D-03")

# 34D-04 Polymer stiffness against temperature.
f = Fig()
a = f.graph((-50, 250), (.1, 1e4), "temperature [°C]", "stiffness [MPa]", (0, 100, 200), ((1, "1"), (100, "100"), (10000, "10^4")), logy=True)
def step(T: float, T0: float, w: float):
    return 1 / (1 + exp((T - T0) / w))
a.curve(lambda T: 10 ** (.6 + 2.8 * step(T, 90, 7) - 3.2 * (1 - step(T, 190, 10))))
a.curve(lambda T: 10 ** (.9 + 2.5 * step(T, 90, 7)), dash=1); a.curve(lambda T: 10 ** (2.1 + 1.3 * step(T, 90, 9) - 6 * (1 - step(T, 230, 4))), dash=2)
a.vline(90, 1, .5); a.text(86, .2, "glass transition *T*_g", "e"); a.text(196, 600, "semi-crystalline (dotted)", "m"); a.text(205, 28, "cross-linked (dashed)", "e"); a.text(180, .25, "amorphous", "e")
f.save("34D-04")

# 34D-05 Catalysed path.
f = Fig()
a = f.graph((0, 10), (-3, 6), "reaction coordinate", "free energy", (), ())
def g_34d_05(x: float, m: float, s: float):
    return exp(-((x - m) / s) ** 2)
barrier = g_34d_05
def base(x: float):
    return -2 / (1 + exp(-(x - 5) * 2.2))
a.curve(lambda x: base(x) + 6 * barrier(x, 5, 1.25)); a.curve(lambda x: base(x) + 2.8 * barrier(x, 3.9, .8) + 3.0 * barrier(x, 6, .8), dash=1)
a.arrow(1.2, 0, 1.2, 4.9, both=True, s=4); a.hline(4.95, 2, .5, 1, 5); a.text(1.4, 3.6, "*E*_a without"); a.text(6.7, 3.6, "without catalyst"); a.text(7.0, .9, "with catalyst:\ntwo smaller steps"); a.text(.1, -.9, "reactants"); a.text(9.9, -1.3, "products", "e")
f.save("34D-05")

# 34D-06 Lithium-ion cell.
f = Fig()
f.rect(28, 22, 52, 60, "g"); f.rect(80, 22, 76, 60, "l"); f.rect(156, 22, 52, 60, "gg"); f.line(118, 22, 118, 82, 1.2, 1)
for y in (34, 46, 58, 70):
    f.line(32, y, 76, y, .5); f.line(160, y, 204, y, .5)
for x, y in ((44, 40), (62, 52), (50, 64)):
    f.node(x, y, 5.5, "Li", "w", 6.5)
f.arrow(66, 40, 172, 40, 1); f.text(98, 35.5, "Li^+", 8)
f.poly([(22, 52), (22, 10), (102, 10)], .9); f.box(102, 4, 32, 12, "load", "w", 7.5); f.flow([(134, 10), (214, 10), (214, 52), (209, 52)], .9); f.line(22, 52, 28, 52)
f.text(168, 7, "electrons, discharging", 7.5, "s")
f.text(54, 92, "graphite (−)", 7.5, bold=True); f.text(118, 92, "electrolyte, separator", 7.5); f.text(182, 92, "metal oxide (+)", 7.5, bold=True)
f.save("34D-06")

# 34D-07 Terminal voltage under load.
f = Fig()
a = f.graph((0, 100), (2.8, 4.4), "capacity used [%]", "cell voltage [V]", yt=(3, 3.5, 4))
def ocv(q: float):
    return 4.18 - .0062 * q - .55 * exp((q - 100) / 5)
a.curve(ocv); a.curve(lambda q: ocv(q) - .06, dash=1); a.curve(lambda q: ocv(q) - .30, dash=2)
a.text(98, 4.12, "open circuit", "e"); a.text(3, 3.4, "3C: large *IR* drop (dotted)"); a.text(3, 3.05, "cut-off reached earlier at high current")
a.hline(2.95, 1, .5)
f.save("34D-07")

# 34D-08 Galvanic corrosion cell.
f = Fig()
f.rect(14, 40, 234, 44, "l"); f.rect(40, 30, 60, 30, "w"); f.rect(162, 30, 60, 30, "g")
f.poly([(70, 30), (70, 14), (192, 14), (192, 30)], 1.1); f.arrow(110, 14, 146, 14, 1.1); f.text(128, 9, "electrons", 7.5)
f.text(70, 48, "zinc: anode", 7.5, bold=True); f.text(192, 48, "steel: cathode", 7.5, bold=True)
f.arrow(56, 58, 56, 76); f.text(62, 74, "Zn^{2+} dissolves", 7.5, "s"); f.text(192, 74, "O_2 + 2H_2O + 4e^− → 4OH^−", 7.5)
f.text(131, 93, "electrolyte (water with salts)", 7.5, ital=True)
f.save("34D-08")
