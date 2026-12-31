"""Draw the heat and mass transfer figures 23A and 23B."""
import itertools
import random
from collections.abc import Callable
from math import cosh, erf, exp, log, log10, pi, sqrt, tanh

from figkit import WIDE, Fig, span

SIG = 5.670374e-8
rng = random.Random(4)

# ---- 23A conduction and diffusion
f = Fig()
f.rect(28, 12, 46, 62, "g", .9); f.line(28, 20, 74, 60, 1.6); f.dot(28, 20); f.dot(74, 60); f.text(24, 23, "*T*_1", 8.5, "e"); f.text(78, 63, "*T*_2", 8.5, "s"); f.arrow(10, 44, 26, 44, 1.6); f.arrow(76, 44, 98, 44, 1.6); f.text(90, 38, "*q*″", 8.5); f.arrow(28, 82, 74, 82, .7, both=True, s=3); f.text(51, 90, "*L*", 8.5)
a = f.axes(166, 8, 88, 62, (.01, 1000), (0, 7), "conductivity k [W/(m K)]", "", ((.01, "0.01"), (1, "1"), (100, "100")), (), logx=True)
for i, (s, k) in enumerate((("copper", 400), ("aluminum", 237), ("steel", 50), ("glass", 1), ("water", .6), ("insulation", .04), ("air", .026))):
    y = 8 + 62 * (i + .5) / 7; f.rect(166, y - 2.8, a.X(k) - 166, 5.6, "gg", .6); f.text(163, y + 2.4, s, 7, "e")
f.save("23A-01")

f = Fig()
f.circle(50, 46, 34, "h1", .9); f.circle(50, 46, 14, "gg", .9); f.arrow(50, 46, 50 + 14 * .87, 46 - 14 * .5, .8, s=3); f.arrow(50, 46, 50 - 34 * .8, 46 + 34 * .6, .8, s=3); f.text(66, 42, "*r*_1", 8.5, "s", bg=True); f.text(34, 48, "*r*_2", 8.5, "e", bg=True); f.text(92, 16, "*h*", 9, "s"); f.arrow(76, 24, 90, 16, 1)
a = f.axes(136, 9, 114, 63, (2, 60), (0, .4), "outer radius r_2 [mm]", "heat loss [W/(m K)]", (2, 15, 30, 45, 60), (0, .2, .4))
k, h, r1 = .15, 10, .002
def loss(r: float):
    return 1 / (log(r / r1) / (2 * pi * k) + 1 / (2 * pi * r * h))
a.curve(lambda r: loss(r / 1000)); a.vline(15, 1, .7, 0, loss(.015)); a.dots([(15, loss(.015))], 2); a.dots([(2, loss(.002))], 2, "w"); a.text(17, .06, "*r*_{crit} = *k*/*h*", size=8); a.text(4, .1, "bare", size=7)
f.save("23A-02"); assert all(loss(.015) >= loss(r / 1000) for r in range(3, 60))

f = Fig(WIDE)
Rs = (1 / 8, .2 / .7, .1 / .04, 1 / 25); period = [20.0]; q = 25 / sum(Rs)
for r in Rs:
    period.append(period[-1] - q * r)
assert abs(q - 8.47) < .01 and abs(period[2] - 16.52) < .01
def Y(t: float):
    return 14 + (20 - t) * 54 / 25
f.rect(92, 6, 74, 68, "g", .9); f.rect(166, 6, 58, 68, "h1", .9); f.text(129, 71, "brick 20 cm", 7.5, bg=False); f.text(195, 16, "insulation 10 cm", 7.2, bg=True)
f.poly([(40, Y(20)), (74, Y(20))] + [(74 + 18 * s, Y(20 - (20 - period[1]) * s * s)) for s in span(0, 1, 12)] + [(166, Y(period[2])), (224, Y(period[3]))] + [(224 + 14 * s, Y(-5 + (period[3] + 5) * (1 - s) ** 2)) for s in span(0, 1, 12)] + [(272, Y(-5))], 1.6)
f.text(38, Y(20) + 2, "20 °C", 7.5, "e"); f.text(274, Y(-5) + 3, "−5 °C", 7.5, "s"); f.text(89, Y(period[1]) + 9, "18.9", 7.2, "e"); f.text(162, Y(period[2]) + 12, "16.5", 7.2, "e"); f.text(228, Y(period[3]) - 3, "−4.7", 7.2, "s", bg=True); f.text(58, 46, "inside", 7.5, ital=True); f.text(256, 46, "outside", 7.5, ital=True)
xs = (64, 92, 166, 224, 252); f.line(48, 90, 64, 90); f.line(252, 90, 268, 90)
for x, paper_x in itertools.pairwise(xs):
    f.zigzag(x + 3, 90, paper_x - 3, 90, 3 if paper_x - x < 40 else 6, 3); f.line(x, 90, x + 3, 90); f.line(paper_x - 3, 90, paper_x, 90)
for x in xs:
    f.dot(x, 90, 1.7)
for x, s in zip((78, 129, 195, 238), ("0.125", "0.29", "2.5 K/W", "0.04")):
    f.text(x, 104, s, 7.5)
f.text(274, 88, "8.5 W", 7.5, "s"); f.arrow(268, 94, 296, 94, .8, s=4)
f.line(312, 6, 312, 106, .5)
x0 = 330
for i in range(8):
    f.rect(x0 + 12.3 * i, 14, 4, 34, "g", .7)
f.rect(x0, 48, 90, 9, "g", .8); f.rect(x0 + 24, 57, 42, 2.4, "h1", .5); f.rect(x0 + 24, 59.4, 42, 15, "w", .9); f.rect(x0 + 34, 67, 22, 5, "k", 0); f.rect(x0 - 8, 74.4, 106, 4, "dots", .7); f.text(x0 + 45, 90, "chip with 20 W loss", 7.5); f.text(x0 + 45, 101, "on a heat sink", 7.5)
paper_x = 452
for y, y2, r, s in ((94, 70, "0.5", "junction to case"), (70, 48, "0.2", "thermal pad"), (48, 14, "2.0", "heat sink to air")):
    f.zigzag(paper_x, y - 3, paper_x, y2 + 3, 4, 3); f.line(paper_x, y, paper_x, y - 3); f.line(paper_x, y2, paper_x, y2 + 3); f.text(paper_x - 8, (y + y2) / 2 + 2.5, r, 7.5, "e"); f.text(paper_x + 9, (y + y2) / 2 + 2.5, s, 7.2, "s", ital=True)
for y, s in ((94, "*T*_j = 94 °C"), (70, "84 °C"), (48, "80 °C"), (14, "air 40 °C")):
    f.dot(paper_x, y, 1.9); f.text(paper_x + 7, y + 3, s, 7.5, "s", bold=y in (94, 14))
f.arrow(paper_x, 108, paper_x, 97, 1.2); f.text(paper_x - 6, 107, "20 W", 7.5, "e")
assert 40 + 20 * 2.7 == 94
f.save("23A-03")

f = Fig()
a = f.graph((0, 100), (0, 1), "depth x [mm]", "(T − T_s)/(T_i − T_s)", yt=(0, .5, 1))
al = 1.3e-5
for i, t in enumerate((1, 10, 100)):
    a.curve(lambda x, *, t = t: erf(x / 1000 / (2 * sqrt(al * t))), dash=i); d = 2000 * sqrt(al * t); a.dots([(d, erf(1))], 2)
a.text(9, .62, "1 s", bg=True); a.text(26, .62, "10 s"); a.text(63, .62, "100 s"); a.text(98, .12, "dots: depth 2√(αt)", "e", ital=True)
f.save("23A-04"); assert abs(erf(1) - .843) < .001

f = Fig()
a = f.axes(34, 9, 134, 63, (0, 20), (0, 200), "time [min]", "temperature [°C]", (0, 5, 10, 15, 20), (0, 100, 200))
tau = 7850 * 460 * (.01 / 6) / 20 / 60
a.curve(lambda t: 20 + 180 * exp(-t / tau)); a.hline(20, 1, .6); a.dots([(tau, 20 + 180 / exp(1))], 2); a.vline(tau, 1, .6, 0, 20 + 180 / exp(1)); a.text(6.6, 120, "after *τ*: 37% of the\ndifference is left"); a.text(.4, 28, "air 20 °C")
f.circle(196, 32, 10, "gg", .9); f.text(196, 12, "ball", 7.5); f.zigzag(210, 32, 236, 32, 4, 3); f.line(206, 32, 210, 32); f.line(236, 32, 250, 32); f.text(223, 24, "1/(*hA*)", 7.5); f.line(196, 42, 196, 56); f.line(187, 56, 205, 56, 1.4); f.line(187, 60, 205, 60, 1.4); f.line(196, 60, 196, 70); f.line(190, 70, 202, 70); f.line(193, 72.5, 199, 72.5); f.text(210, 61, "*ρ c*_p *V*", 8, "s"); f.text(222, 86, "RC circuit", 7.5, ital=True)
f.save("23A-05"); assert abs(tau - 5.02) < .02 and 20 * .01 / 6 / 50 < .1

f = Fig()
f.rect(14, 10, 14, 66, "gg", .9)
for i in range(10):
    f.rect(28 + 7 * i, 38, 7, 10, "#" + format(int(150 + 9 * i), "02x") * 3, 0)
f.rect(28, 38, 70, 10, None, .9); f.arrow(42, 36, 42, 20, .9); f.arrow(62, 36, 62, 24, .9); f.arrow(82, 36, 82, 28, .9); f.arrow(42, 50, 42, 66, .9); f.arrow(62, 50, 62, 62, .9); f.arrow(82, 50, 82, 58, .9); f.text(21, 87, "*T*_b", 8.5); f.arrow(28, 80, 98, 80, .6, both=True, s=3); f.text(63, 90, "*L*", 8.5); f.text(66, 15, "*h*, *T*_∞", 8.5, "s"); f.text(106, 46, "*t*", 8.5)
a = f.axes(154, 9, 96, 63, (0, 50), (0, 1), "distance from base [mm]", "(T − T_∞)/(T_b − T_∞)", (0, 25, 50), (0, .5, 1))
eff = list[int]()
for i, k in enumerate((200, 50, 15)):
    m = sqrt(2 * 50 / (k * .002)); a.curve(lambda x, *, m = m: cosh(m * (.05 - x / 1000)) / cosh(m * .05), dash=i); eff.append(round(100 * tanh(m * .05) / (m * .05)))
a.text(49, .83, "aluminum, 83%", "e"); a.text(25, .6, "steel, 58%"); a.text(3, .1, "stainless, 34%")
f.save("23A-06"); assert eff == [83, 58, 34]

f = Fig()
f.rect(14, 8, 128, 40, None, .9)
c = 0
while c < 150:
    x, y = rng.random(), rng.random()
    if rng.random() < 1 - .92 * x:
        f.dot(17 + 122 * x, 11 + 34 * y, 1.1); c += 1
f.line(14, 84, 142, 84, .8); f.line(14, 84, 14, 54, .8); f.line(14, 57, 142, 82, 1.5); f.text(104, 64, "*C*_A falls", 7.5, "m"); f.arrow(60, 78, 90, 78, 1.4); f.text(52, 81, "*j*_A", 8.5, "e")
f.rect(172, 78, 80, 8, "h1", .8); f.line(172, 78, 252, 78, 1.2); f.path("M176 78Q190 50 250 44", .8, 1);
f.poly([(238 - 34 * (1 - (1 - min(1, y / 30)) ** 2), 78 - y) for y in span(0, 60, 60)], 1.4); f.text(243, 73, "*C*_s", 8.5, "s"); f.text(200, 22, "*C*_∞", 8.5, "e"); f.text(214, 10, "flowing fluid", 7.5); f.arrow(222, 76, 222, 58, .9); f.text(180, 40, "film", 7.5, "m", ital=True)
f.save("23A-07")

# ---- 23B convection, radiation, exchangers
f = Fig()
f.rect(12, 74, 104, 8, "h1", .8); f.line(12, 74, 116, 74, 1.4); f.poly([(12 + x, 74 - 3.1 * sqrt(x)) for x in span(0, 104, 60)], .9, 1); f.text(114, 40, "δ_T", 8.5, "e"); f.text(64, 92, "hot surface *T*_s", 7.5)
for y in (20, 32, 44):
    f.arrow(12, y, 12 + 20, y, .8)
f.text(14, 12, "flow at *T*_∞", 7.5, "s"); f.poly([(84 + 22 * (1 - y / 29) ** 2 if y < 29 else 84, 74 - y) for y in span(0, 46, 50)], 1.4); f.line(84, 74, 84, 24, .4, 2); f.text(88, 24, "*T* profile", 7.5, "s")
a = f.axes(182, 8, 72, 62, (1, 1e5), (0, 5), "h [W/(m² K)]", "", ((1, "1"), (100, "10^2"), (1e4, "10^4")), (), logx=True)
for i, (s, lo, hi) in enumerate((("gas, natural", 2, 25), ("gas, forced", 25, 250), ("liquid, natural", 50, 1000), ("liquid, forced", 100, 2e4), ("boiling", 2500, 1e5))):
    y = 8 + 62 * (i + .5) / 5; f.rect(a.X(lo), y - 3.6, a.X(hi) - a.X(lo), 7.2, "gg", .7); f.text(179, y + 2.4, s, 7, "e")
f.save("23B-01")

f = Fig()
a = f.graph((100, 1e6), (1, 1e4), "Reynolds number Re_D", "Nusselt number", ((100, "10^2"), (1e3, "10^3"), (1e4, "10^4"), (1e5, "10^5"), (1e6, "10^6")), ((1, "1"), (10, "10"), (100, "10^2"), (1000, "10^3"), (1e4, "10^4")), logx=True, logy=True)
f.rect(a.X(2300), a.y, a.X(1e4) - a.X(2300), a.h, "l", 0)
a.data([(100, 3.66), (2300, 3.66)], 1.5)
for i, (pr, s) in enumerate(((7, "water, Pr = 7"), (.7, "air, Pr = 0.7"))):
    a.curve(lambda r, *, pr = pr: .023 * r ** .8 * pr ** .4, 1e4, 1e6, dash=i)
a.text(480, 6, "laminar: 3.66", "m"); a.text(4800, 2, "transition", "m", 7, ital=True); a.text(1.0e5, 1100, "water, Pr = 7", "e"); a.text(1.0e6, 60, "air, Pr = 0.7 (dashed)", "e")
f.save("23B-02")

f = Fig()
f.rect(36, 16, 7, 62, "gg", .9); f.text(39, 89, "warm plate", 7.5); f.poly([(43 + 1.1 * (78 - y) ** .55 * 2, y) for y in span(78, 16, 60)], .8, 1)
for x, l in ((47, 26), (52, 44), (57, 34), (62, 16)):
    f.arrow(x, 70, x, 70 - l, .9, s=4)
f.arrow(94, 66, 74, 66, .8); f.text(98, 69, "cool air", 7.5, "s"); f.text(66, 13, "rising layer", 7.5, "s"); f.text(28, 48, "*L*", 8.5, "e"); f.arrow(32, 16, 32, 78, .6, both=True, s=3)
a = f.axes(166, 9, 84, 63, (0, 80), (0, 12), "T_s − T_∞ [K]", "h [W/(m² K)]", (0, 40, 80), (0, 4, 8, 12))
def hn(dT: float, L: float):
    return .59 * (9.81 / 300 * dT * L ** 3 / (15.9e-6 * 22.5e-6)) ** .25 * .0263 / L if dT > 0 else 0
for i, (L, s) in enumerate(((.03, "3 cm"), (.1, "10 cm"), (.5, "50 cm"))):
    a.data([(x, hn(x, L)) for x in span(.2, 80, 100) if hn(x, L) <= 12], 1.25, i); print(L, round(hn(20, L), 1), round(hn(60, L), 1))
a.text(24, 9.9, "3 cm", "e"); a.text(60, 8.6, "10 cm"); a.text(60, 3.2, "50 cm")
f.save("23B-03")

f = Fig()
a = f.graph((0, 500), (0, 20), "surface temperature [°C]", "heat flux [kW/m²]", (0, 100, 200, 300, 400, 500), (0, 5, 10, 15, 20))
def rad(t: float, e: float):
    return e * SIG * ((t + 273.15) ** 4 - 293.15 ** 4) / 1000
a.curve(lambda t: rad(t, .9), 20); a.curve(lambda t: rad(t, .1), 20, dash=1); a.curve(lambda t: .01 * (t - 20), 20, w=.6)
a.text(400, 13.2, "ε = 0.9: paint, oxide", "e"); a.text(410, 5.1, "convection", "m"); a.text(390, .4, "ε = 0.1: bare metal", "m", bg=True)
f.save("23B-04")

f = Fig()
h_, c_, kB = 6.62607015e-34, 299792458, 1.380649e-23
def E(lam: float, T: float):
    return 2 * pi * h_ * c_ ** 2 / (lam * 1e-6) ** 5 / (exp(min(700, h_ * c_ / (lam * 1e-6 * kB * T))) - 1) * 1e-6
a = f.graph((.1, 100), (1, 1e9), "wavelength λ [µm]", "W/(m² µm)", ((.1, "0.1"), (1, "1"), (10, "10"), (100, "100")), ((1, "1"), (1e3, "10^3"), (1e6, "10^6"), (1e9, "10^9")), logx=True, logy=True)
f.rect(a.X(.38), a.y, a.X(.75) - a.X(.38), a.h, "g", 0)
for i, (period, s) in enumerate(((5772, "Sun 5772 K"), (1000, "glowing 1000 K"), (300, "300 K"))):
    pk = 2898 / period; a.data([(10 ** u, E(10 ** u, period)) for u in span(-1, 2, 300) if E(10 ** u, period) >= 1], 1.25, i); a.dots([(pk, E(pk, period))], 1.9)
a.text(1.1, 1.6e8, "Sun, 5772 K"); a.text(3.1, 1.2e3, "1000 K", "m"); a.text(9.7, 3, "300 K", "m")
f.save("23B-05"); assert abs(2898 / 5772 - .502) < .001

f = Fig()
ntu, cr = 1.5, 2 / 3
par = ep = None
for i, s in enumerate(("parallel flow", "counterflow")):
    a = f.axes(34 + 120 * i, 14, 98, 58, (0, 1), (0, 100), "position along area", "temperature" if i == 0 else "", (), (0, 50, 100) if i == 0 else ())
    f.text(83 + 120 * i, 9, s, 7.5, bold=True)
    if i == 0:
        def g(x: float):
            return 1 - exp(-ntu * (1 + cr) * x)
        def h_23b_06(x: float):
            return 90 - 80 * g(x) / (1 + cr)
        h_value = h_23b_06
        def c_23b_06(x: float):
            return 10 + 80 * cr * g(x) / (1 + cr)
        c_value = c_23b_06
    else:
        ep = (1 - exp(-ntu * (1 - cr))) / (1 - cr * exp(-ntu * (1 - cr))); D0 = 90 - (10 + 80 * cr * ep)
        def D(x: float, *, D0: float = D0):
            return D0 * exp(-ntu * (1 - cr) * x)
        def h_23b_06_2(x: float, *, D0: float = D0):
            return 90 - (D0 - D(x)) / (1 - cr)
        h_value = h_23b_06_2
        def c_23b_06_2(x: float, *, h_value: Callable[[float], float] = h_value):
            return h_value(x) - D(x)
        c_value = c_23b_06_2
    a.curve(h_value, w=1.4); a.curve(c_value, w=1.4); f.head(a.X(.4), a.Y(h_value(.4)), a.X(.46), a.Y(h_value(.46)))
    f.head(*((a.X(.4), a.Y(c_value(.4)), a.X(.46), a.Y(c_value(.46))) if i == 0 else (a.X(.6), a.Y(c_value(.6)), a.X(.54), a.Y(c_value(.54)))))
    for x in (.03, .97):
        a.arrow(x, h_value(x) - 2, x, c_value(x) + 2, w=.5, both=True, s=2.5)
    a.text(.07, 48 if i == 0 else 62, "Δ*T*_1", size=8); a.text(.93, 47 if i == 0 else 22, "Δ*T*_2", "e", 8) if i else a.arrow(.8, 28, .955, 46, w=.4, s=2.5)
    if i == 0:
        a.text(.78, 20, "Δ*T*_2", "m", 8); par = (90 - h_value(1)) / 80
    a.text(.5, 73 if i == 0 else 74, "hot", "m"); a.text(.42, 14, "cold", "m")
assert par is not None and ep is not None
print("effectiveness parallel/counter", round(par, 3), round(ep, 3), round(ep / par, 2)); assert abs(ep / par - 1.2) < .01
f.save("23B-06")

f = Fig()
a = f.graph((0, 5), (0, 1), "number of transfer units NTU", "effectiveness ε", (0, 1, 2, 3, 4, 5), (0, .5, 1))
a.curve(lambda x: 1 - exp(-x)); a.curve(lambda x: (1 - exp(-.5 * x)) / (1 - .5 * exp(-.5 * x)), dash=1); a.curve(lambda x: x / (1 + x), dash=2); a.curve(lambda x: (1 - exp(-2 * x)) / 2, w=.7)
a.text(1.25, .87, "C_r = 0", "e"); a.text(4.95, .64, "counterflow, C_r = 1 (dotted)", "e"); a.text(4.95, .37, "parallel flow, C_r = 1 (thin)", "e"); a.text(3.6, .865, "C_r = 0.5", "m", bg=True)
f.save("23B-07")

f = Fig()
a = f.graph((1, 1000), (1, 1e4), "surface superheat T_s − T_{sat} [K]", "flux [kW/m²]", ((1, "1"), (10, "10"), (100, "100"), (1000, "1000")), ((1, "1"), (10, "10"), (100, "100"), (1000, "10^3"), (1e4, "10^4")), logx=True, logy=True)
mu, hfg, rl, rv, sg, cp, pr = 279e-6, 2257e3, 957.9, .5956, .0589, 4217, 1.76
def nuc(d: float):
    return mu * hfg * sqrt(9.8 * (rl - rv) / sg) * (cp * d / (.0128 * hfg * pr)) ** 3 / 1000
chf = .149 * hfg * sqrt(rv) * (sg * 9.8 * (rl - rv)) ** .25 / 1000; dmax = 18 * (chf / nuc(18)) ** (1 / 3); qmin = .09 * rv * hfg * (9.8 * sg * (rl - rv) / (rl + rv) ** 2) ** .25 / 1000
def film(d: float):
    return qmin * (d / 120) ** .75 + .8 * SIG * ((d + 373) ** 4 - 373 ** 4) / 1000
q5 = nuc(5); a.data([(1, q5 * .2 ** 1.25), (5, q5)]); a.data([(d, nuc(d)) for d in span(5, dmax, 40)], 1.6); a.data([(d, 10 ** (log10(chf) + (log10(film(120)) - log10(chf)) * (log10(d / dmax) / log10(120 / dmax)))) for d in span(dmax, 120, 30)], 1, 1); a.curve(film, 120, 1000)
a.dots([(dmax, chf)], 2.2); a.text(dmax * 1.25, 2600, "critical heat flux"); a.arrow(dmax * 1.2, chf, 940, chf, w=.7, dash=1); a.text(170, 330, "burnout jump", "m", bg=True); a.text(8.6, 280, "bubbles", "e"); a.text(3.3, 1.7, "natural convection", "m"); a.text(330, 8, "vapor film", "m")
f.save("23B-08"); print(f"critical heat flux {chf:.0f} kW/m² at {dmax:.0f} K, minimum {qmin:.0f} kW/m²"); assert abs(chf - 1258) < 5 and abs(nuc(18) - 836) < 3
