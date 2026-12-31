"""Draw the combustion, engine and cycle figures 27A and 27B."""

from __future__ import annotations

from math import cos, exp, log, pi, radians, sin, sqrt

from figkit import WIDE, Fig, Fill, Point, span
from generate_22_thermo import water

K = 2 / 7

# ---- 27A
f = Fig()
def atoms(x: float, y: float, kind: str):
    r = {"C": 7.5, "O": 6.5, "H": 4}
    parts = {"CH4": (("H", -9, -7), ("H", 9, -7), ("H", -9, 7), ("H", 9, 7), ("C", 0, 0)), "O2": (("O", -5.5, 0), ("O", 5.5, 0)), "CO2": (("O", -11, 0), ("O", 11, 0), ("C", 0, 0)), "H2O": (("H", -7, 5), ("H", 7, 5), ("O", 0, 0))}[kind]
    for a_, dx, dy in parts:
        f.circle(x + dx, y + dy, r[a_], {"C": "#777", "O": "gg", "H": "w"}[a_], .8); f.text(x + dx, y + dy + (2.6 if a_ != "H" else 2), a_, 7.5 if a_ != "H" else 5.6)
atoms(30, 38, "CH4"); f.text(56, 41, "+", 11); atoms(80, 26, "O2"); atoms(80, 50, "O2"); f.arrow(104, 38, 130, 38, 1.6, s=6); f.text(117, 30, "heat", 7.5, ital=True); atoms(158, 38, "CO2"); f.text(188, 41, "+", 11); atoms(214, 24, "H2O"); atoms(214, 50, "H2O")
for x, s, m in ((30, "CH_4", "16 g"), (80, "2 O_2", "64 g"), (158, "CO_2", "44 g"), (214, "2 H_2O", "36 g")):
    f.text(x, 74, s, 8); f.text(x, 86, m, 8, bold=True)
f.text(117, 86, "80 g = 80 g", 7.5, ital=True); f.save("27A-01"); assert 16 + 64 == 44 + 36
def st(x: float, y: float, o: float = 0):
    return (x + y / 4 - o / 2) * 32 / .232 / (12.01 * x + 1.008 * y + 16 * o)
print("AFR methane, ethanol, hydrogen, CH1.85, CH1.8:", [round(v, 1) for v in (st(1, 4), st(2, 6, 1), st(0, 2), st(1, 1.85), st(1, 1.8))])

f = Fig()
a = f.graph((.75, 1.4), (0, 1.1), "air ratio λ", "relative amount", (.8, .9, 1, 1.1, 1.2, 1.3, 1.4), (0, .5, 1))
f.rect(a.X(.99), a.y, a.X(1.01) - a.X(.99), a.h, "gg", 0)
a.curve(lambda x: exp(-((x - 1.07) / (.12 if x < 1.07 else .13)) ** 2), w=1.4); a.curve(lambda x: .05 + 1.0 / (1 + exp((x - .87) / .034)), dash=1); a.curve(lambda x: .22 + 5.5 * (x - 1.1) ** 2 + (12 * (x - 1.22) ** 2 if x > 1.22 else 0), dash=2)
a.text(1.135, .9, "nitrogen oxides"); a.text(.878, .78, "carbon\nmonoxide"); a.text(1.03, .29, "unburned fuel", "s", 7); a.text(.76, .12, "rich", "s", 7.5, bold=True); a.text(1.39, .12, "lean", "e", 7.5, bold=True)
f.save("27A-02")

f = Fig()
a = f.axes(76, 6, 176, 64, (.5, 200), (0, 6), "energy density [MJ/kg] and [MJ/L]", "", ((1, "1"), (3, "3"), (10, "10"), (30, "30"), (100, "100")), (), logx=True)
for i, (s, m, v) in enumerate((("diesel", 42.8, 35.8), ("gasoline", 43, 32), ("ethanol", 26.8, 21.2), ("liquid methane", 50, 21), ("hydrogen, 700 bar", 120, 4.8), ("lithium-ion cells", .9, 2.5))):
    y = 6 + 64 * (i + .5) / 6; f.rect(76, y - 4.3, a.X(m) - 76, 4.1, "#888", .5); f.rect(76, y - .2, a.X(v) - 76, 4.1, "l", .5); f.text(73, y + 2.4, s, 7, "e")
f.save("27A-03")

f = Fig()


def engine(f: Fig, x: float, head: float, cyc: float, th: float, r: float, l: float, bore: float, wall: float, fill: Fill ="l", valves: tuple[int, int] =(0, 0), skirt: float =16, crank: bool =True):
    """Slider-crank engine cylinder; th is the crank angle after top dead center in degrees, clockwise."""
    t = radians(th); pin = cyc - r * cos(t) - sqrt(l * l - (r * sin(t)) ** 2); b = bore / 2
    f.rect(x - b, head, bore, pin - skirt - head, fill, 0); f.rect(x - b + .6, pin - skirt, bore - 1.2, skirt + 3, "gg", .9)
    f.path(f"M{x - b} {wall}V{head}H{x + b}V{wall}", 1.6)
    for s, op in zip((-1, 1), valves):
        vx, d = x + s * b * .48, 4 if op else 0
        f.line(vx, head - 9 + d, vx, head + d + 1, 1.1); f.line(vx - b * .32, head + d + 1, vx + b * .32, head + d + 1, 2)
    f.line(x, pin, x + r * sin(t), cyc - r * cos(t), 2.2); f.circle(x, pin, 1.7, "w", .8)
    if crank:
        f.circle(x, cyc, r, None, .6, 1); f.dot(x, cyc, 1.6); f.line(x, cyc, x + r * sin(t), cyc - r * cos(t), 2.2); f.circle(x + r * sin(t), cyc - r * cos(t), 1.7, "w", .8)
    return pin - skirt


tdc, bdc = 78 - 12 - 36 - 15, 78 + 12 - 36 - 15
engine(f, 74, tdc - 5, 78, 62, 12, 36, 44, 63, "l", (0, 0), 15)
for y, s in ((tdc, "TDC"), (bdc, "BDC")):
    f.line(98, y, 138, y, .5, 1); f.text(142, y + 2.5, s, 7.5, "s")
f.arrow(120, tdc, 120, bdc, .8, both=True, s=4); f.text(125, (tdc + bdc) / 2 + 3, "stroke *S*", 8, "s");
f.text(30, 25, "gas", 7.5); f.arrow(38, 23, 60, 19, .5, s=3)
f.rect(196, 14, 40, 7, "h1", .9); f.rect(196, 21, 40, 50, "l", .9); f.text(241, 20, "*V*_c", 8.5, "s"); f.text(216, 48, "*V*_d", 9); f.arrow(196, 79, 236, 79, .7, both=True, s=4); f.text(216, 90, "bore *B*", 8)
f.save("27A-04"); print("engine", round(pi / 4 * 1.3 ** 2 * 1.6 * 6, 2), "L")

f = Fig(WIDE)
for i, (s, th, v, d) in enumerate((("1 intake", 70, (1, 0), 1), ("2 compression", 300, (0, 0), -1), ("3 power", 50, (0, 0), 1), ("4 exhaust", 290, (0, 1), -1))):
    x = 36 + 74 * i; y = engine(f, x, 15, 80, th, 10.5, 32, 36, 62, ("w", "l", "#999", "l")[i], v, 17); f.text(x, 107, s, 8, bold=True)
    f.arrow(x + 26, 34 if d > 0 else 52, x + 26, 52 if d > 0 else 34, 1.1, s=4)
    if i == 0:
        f.arrow(x - 26, 6, x - 13, 12, .9, s=4)
    if i == 2:
        f.poly([(x - 1, 17), (x + 2, 21), (x - 2, 22), (x + 1, 27)], 1.2)
    if i == 3:
        f.arrow(x + 13, 12, x + 26, 5, .9, s=4)
Vd, r_, g_ = .5, 10., 1.32; Vc = Vd / (r_ - 1)
def V(t: float):
    return Vc + Vd / 2 * (1 - cos(t) + 3.2 - sqrt(3.2 ** 2 - sin(t) ** 2))
Q = 1.05; dt = pi / 1800
def burn(t: float):
    return 1 - exp(-5 * max(0, min(1, (t + radians(12)) / radians(48))) ** 3)
p, t, L_, w_value = .95, -pi, list[Point](), 0.0
while t < pi:
    dV = V(t + dt) - V(t); p2 = p + ((g_ - 1) * Q * 10 * (burn(t + dt) - burn(t)) - g_ * p * dV) / V(t + dt / 2)
    w_value += (p + p2) / 2 * dV; p = p2; t += dt; L_.append((V(t), p))
imep = w_value / Vd; print("IMEP", round(imep, 1), "bar, peak", round(max(q for _, q in L_)), "bar, heat", Q, "kJ")
a = f.axes(338, 6, 188, 76, (0, .6), (0, 60), "cylinder volume [L]", "pressure [bar]", (0, .2, .4, .6), (0, 20, 40, 60))
f.rect(a.X(Vc), a.Y(imep), a.X(Vc + Vd) - a.X(Vc), a.Y(0) - a.Y(imep), "h1", .7); a.data(L_[::8] + [(Vc + Vd, 1.1), (Vc, 1.1), (Vc, .9), (Vc + Vd, .9)], 1.5)
a.text(.2, 29, "3 power"); a.text(.36, 20, f"mean effective pressure: {imep:.0f} bar", "m", 7.2); a.arrow(.42, 18.5, .47, imep + .3, w=.5, s=3)
f.save("27A-05")

f = Fig()
a = f.axes(34, 9, 186, 63, (800, 1900), (0, 3), "speed [rev/min]", "torque [kN m]", (800, 1000, 1200, 1400, 1600, 1800), (0, 1, 2, 3))
def t_27a_06(n: float):
    return 2.5 * min(1, .72 + .28 * (n - 800) / 120) if n < 920 else 2.5 if n <= 1300 else 2.5 * 1300 / n
T = t_27a_06
def P(n: float):
    return 2 * pi * n / 60 * T(n)
a.curve(T, 800, 1850, 1.5); a.curve(lambda n: P(n) / 500 * 3, 800, 1850, 1.3, 1); f.line(220, 9, 220, 72, .8)
for v in (0, 250, 500):
    f.text(223, a.Y(v / 500 * 3) + 2.4, v, 7, "s")
f.text(250, 40, "power [kW]", 7.5, rot=-90); a.text(1000, 2.62, "torque"); a.text(1120, 1.2, "power (dashed)")
f.save("27A-06"); assert abs(60000 / (2 * pi) - 9549.3) < .1 and round(100 * 3.6e6 / (.19 * 42.8e6)) == 44; print("truck power", round(P(1300)))

f = Fig()
T1, pr = 293, 2.5; t2 = T1 * (1 + (pr ** K - 1) / .75); T3 = 323; dens = pr * T1 / T3; print("compressor outlet", round(t2 - 273), "°C, density ratio", round(dens, 2))
f.poly([(52, 22), (72, 32), (72, 48), (52, 58)], 1, 0, "g", True); f.poly([(100, 32), (120, 22), (120, 58), (100, 48)], 1, 0, "gg", True); f.line(72, 40, 100, 40, 2.4); f.text(62, 43, "C", 8, bold=True); f.text(111, 43, "T", 8, bold=True)
f.rect(152, 10, 30, 22, "w", 1); f.poly([(152, 21), (157, 21), (160, 15), (164, 27), (168, 15), (172, 27), (175, 21), (182, 21)], .9); f.text(167, 43, "cooler", 7.5)
f.rect(204, 30, 36, 34, "l", 1.1); f.text(222, 50, "engine", 8)
f.arrow(28, 28, 52, 28, 1.2); f.flow([(72, 32), (72, 21), (152, 21)], 1.2); f.flow([(182, 21), (222, 21), (222, 30)], 1.2); f.flow([(222, 64), (222, 72), (136, 72), (136, 28), (120, 28)], 1.4, 1); f.flow([(110, 53), (110, 68)], 1.2, 1)
f.text(26, 18, "1 bar, 20 °C", 7.2, "m"); f.text(110, 16, f"2.5 bar, {t2 - 273:.0f} °C", 7.2); f.text(222, 15, "2.5 bar, 50 °C", 7.2); f.text(178, 81, "hot exhaust gas", 7.2, ital=True); f.text(62, 70, "compressor", 7.2); f.text(110, 78, "turbine", 7.2); f.text(60, 91, f"air density × {dens:.1f}", 7.5, bold=True)
f.save("27A-07")

# ---- 27B
G = 1.4


def loop(name: str, r: float, rc: float, lab: str):
    f = Fig(); otto = rc == 1
    a = f.axes(34, 9, 106, 63, (0, 1.08), (0, 70), "volume v/v_1", "pressure p/p_1", ((1 / r, f"1/{r:g}"), (.5, "0.5"), (1, "1")), (0, 20, 40, 60))
    p2 = r ** G; p3 = 55 if otto else p2; v3 = rc / r; v2 = 1 / r; p4 = p3 * v3 ** G
    comp = [(v, v ** -G) for v in span(1, v2, 80)]; ex = [(v, p3 * (v3 / v) ** G) for v in span(v3, 1, 80)]
    f.poly([(a.X(x), a.Y(y)) for x, y in comp + [(v2, p3)] + ex], 1.4, 0, "g", True); a.dots([(1, 1), (v2, p2), (v3, p3), (1, p4)], 1.9)
    a.text(1.035, -1, "1", size=8); a.text(v2 - .025 if otto else v2, p2 + (-4 if otto else 4), "2", "e" if otto else "m", 8); a.text(v3 + .03, p3 + 1, "3", size=8); a.text(1, p4 + 4, "4", "m", 8)
    f.arrow(a.X(v2) + 34, a.Y(48), a.X((v2 + v3) / 2) + (3 if otto else 10), a.Y(48 if otto else p2 - 1.2), .9, s=4) if otto else f.arrow(a.X(v3) + 26, a.Y(40), a.X(v3) - 2, a.Y(p2) + 2, .9, s=4)
    f.text((a.X(v2) + 37) if otto else a.X(v3) + 29, a.Y(46) if otto else a.Y(38), "heat in", 7.5, "s"); f.text(a.X(.78), a.Y(13), "heat out", 7.5, "m") 
    b = f.axes(184, 9, 68, 63, (1, 24), (0, .8), "compression ratio r", "efficiency", (5, 10, 15, 20), (0, .2, .4, .6, .8))
    def eta(x: float, c: float):
        return 1 - x ** (1 - G) * (1 if c == 1 else (c ** G - 1) / (G * (c - 1)))
    if otto:
        b.curve(lambda x: eta(x, 1), 1, 24, 1.4); b.dots([(r, eta(r, 1))], 2); b.text(11, .45, "60% at r = 10")
    else:
        b.curve(lambda x: eta(x, 1), 1, 24, .9, 2); b.curve(lambda x: eta(x, 2), 4, 24, 1.4); b.curve(lambda x: eta(x, 4), 6, 24, .9, 1); b.dots([(r, eta(r, 2))], 2); b.text(3, .68, "dotted: Otto", "s", 6.8); b.text(9.5, .2, "r_c = 4\n(dashed)", "s", 7)
    f.save(name); return eta(r, rc)


e1, e2 = loop("27B-01", 10, 1, ""), loop("27B-02", 18, 2, ""); print("Otto", round(e1, 3), "Diesel", round(e2, 3)); assert round(100 * e1) == 60 and round(100 * e2) == 63

f = Fig(WIDE)
h1, s1, h3, s3 = 191.8, .6492, 3231.7, 6.9235; wp = .00101 * (3000 - 10); h2 = h1 + wp; w = water(318.96); sg4, hg4 = w[6] / 1000, w[4] / 1000
x4 = (s3 - s1) / (sg4 - s1); h4 = h1 + x4 * (hg4 - h1); et = ((h3 - h4) - wp) / (h3 - h2); print(f"Rankine: x4 {x4:.3f}, h4 {h4:.0f}, efficiency {et:.3f}, pump share {wp / (h3 - h4):.4f}"); assert abs(w[0] / 1000 - 10) < .1 and abs(et - .341) < .002
f.rect(70, 12, 54, 26, "gg", 1.1); f.text(97, 28, "boiler", 8); f.poly([(186, 28), (210, 18), (210, 58), (186, 48)], 1.1, 0, "g", True); f.rect(150, 74, 56, 22, "l", 1.1); f.text(178, 88, "condenser", 8); f.circle(84, 85, 9, "w", 1.1); f.poly([(89, 79), (89, 91), (76, 85)], .8, 0, "gg", True)
f.flow([(124, 20), (186, 20), (186, 28)], 1.3); f.flow([(210, 58), (210, 85), (206, 85)], 1.3); f.arrow(150, 85, 93, 85, 1.3); f.flow([(75, 85), (52, 85), (52, 25), (70, 25)], 1.3)
f.arrow(97, 1, 97, 12, 1.8, s=5); f.text(103, 8, "*q*_{in}", 8.5, "s"); f.arrow(210, 38, 240, 38, 1.8, s=5); f.text(222, 32, "*w*_t", 8.5); f.arrow(178, 96, 178, 109, 1.8, s=5); f.text(184, 107, "*q*_{out}", 8.5, "s"); f.arrow(84, 108, 84, 95, 1.2, s=4); f.text(90, 107, "*w*_p", 8.5, "s")
for x, y, s in ((120, 81, "1"), (46, 60, "2"), (156, 16, "3"), (217, 72, "4")):
    f.text(x, y, s, 9, bold=True)
f.text(198, 41, "turbine", 7)
f.text(84, 74, "pump", 7.2)
a = f.axes(300, 6, 226, 76, (0, 9), (0, 450), "entropy s [kJ/(kg K)]", "temperature [°C]", (0, 2, 4, 6, 8), (0, 100, 200, 300, 400))
Ts = span(275, 646.9, 120); W_ = [water(t) for t in Ts]; ws = water(506.99); assert abs(ws[0] / 1e6 - 3) < .02
f.poly([(a.X(s1), a.Y(45.8)), (a.X(s1), a.Y(46.1))] + [(a.X(water(t)[5] / 1000), a.Y(t - 273.15)) for t in span(319.2, 506.99, 40)] + [(a.X(ws[6] / 1000), a.Y(233.8))] + [(a.X(s), a.Y(t)) for t, s in ((250, 6.2893), (300, 6.5412), (350, 6.7450), (400, s3))] + [(a.X(s3), a.Y(45.8))], 1.6, 0, "g", True)
a.data([(w_[5] / 1000, t - 273.15) for t, w_ in zip(Ts, W_)] + [(w_[6] / 1000, t - 273.15) for t, w_ in reversed(list(zip(Ts, W_)))], .9, 1)
a.dots([(s1, 45.8), (s3, 400), (s3, 45.8)], 2); a.text(.55, 60, "1, 2", "e", 8, bold=True); a.text(s3 + .12, 402, "3", size=8, bold=True); a.text(s3 + .12, 25, "4", size=8, bold=True); a.text(4.3, 246, "boiling at 30 bar", "m", 7.2); a.text(4.0, 57, "condensing at 0.1 bar", "m", 7.2); a.text(4.2, 140, "net work", "m", 8); a.text(3.5, 390, "saturation curve (dashed)", "e", 7.2, ital=True)
f.save("27B-03")

f = Fig()
f.poly([(20, 32), (44, 42), (44, 58), (20, 68)], 1, 0, "g", True); f.poly([(88, 42), (112, 32), (112, 68), (88, 58)], 1, 0, "g", True); f.line(44, 50, 88, 50, 2.4); f.rect(52, 12, 28, 18, "gg", 1); f.text(66, 24, "flame", 7.5); f.flow([(44, 42), (44, 21), (52, 21)], 1.2); f.flow([(80, 21), (88, 21), (88, 42)], 1.2); f.arrow(4, 50, 20, 50, 1.2); f.arrow(112, 50, 134, 50, 1.8, s=5); f.text(125, 44, "*w*", 9); f.flow([(112, 68), (112, 84)], 1.2, s=4); f.arrow(66, 2, 66, 12, 1.4, s=4); f.text(72, 8, "fuel", 7.5, "s")
for x, y, s in ((8, 44, "1"), (38, 24, "2"), (94, 24, "3"), (118, 82, "4")):
    f.text(x, y, s, 8.5, bold=True)
f.text(32, 82, "compressor", 7.2); f.text(88, 78, "turbine", 7.2)
a = f.axes(170, 9, 82, 63, (0, 1.1), (200, 1400), "entropy s", "temperature [K]", (), (300, 700, 1300)); cp = 1.005; t2, T4 = 300 * 8 ** K, 1300 * 8 ** -K
top_ = [(cp * log(T / t2), T) for T in span(t2, 1300, 40)]; bot = [(cp * log(T / 300), T) for T in span(T4, 300, 40)]
sh = .1; f.poly([(a.X(s + sh), a.Y(t)) for s, t in [(0, 300)] + top_ + bot], 1.4, 0, "g", True)
a.dots([(sh, 300), (sh, t2), (top_[-1][0] + sh, 1300), (top_[-1][0] + sh, T4)], 1.8)
for s, t, l, an in ((sh - .03, 290, "1", "e"), (sh - .03, t2, "2", "e"), (top_[-1][0] + sh + .04, 1270, "3", "s"), (top_[-1][0] + sh + .04, T4 - 60, "4", "s")):
    a.text(s, t, l, an, 8)
f.save("27B-04"); print("Brayton", round(1 - 8 ** -K, 3), "back work", round((t2 - 300) / (1300 - T4), 2))

f = Fig()
y0 = 40
f.path(f"M24 {y0 - 26}Q46 {y0 - 32} 84 {y0 - 27}L96 {y0 - 23}M24 {y0 + 26}Q46 {y0 + 32} 84 {y0 + 27}L96 {y0 + 23}", 2)
f.path(f"M44 {y0 - 13}Q70 {y0 - 17} 100 {y0 - 13}L122 {y0 - 7}M44 {y0 + 13}Q70 {y0 + 17} 100 {y0 + 13}L122 {y0 + 7}", 1.5); f.poly([(24, y0), (33, y0 - 6), (100, y0 - 4), (112, y0), (100, y0 + 4), (33, y0 + 6)], .9, 0, "gg", True)
for x, h in ((35, 26),):
    for s in (-1, 1):
        f.poly([(x, y0 + 6 * s), (x + 5, y0 + 6 * s), (x + 3, y0 + h * s), (x + 1, y0 + h * s)], .8, 0, "g", True)
for x in (52, 58, 64, 90, 95):
    for s in (-1, 1):
        f.line(x, y0 + 5 * s, x, y0 + 13 * s, 1.6)
for s in (-1, 1):
    f.rect(70, y0 + (8 if s > 0 else -13), 14, 5, "#888", .5)
for y in (-18, 18):
    f.arrow(4, y0 + y, 20, y0 + y, 1); f.arrow(100, y0 + y, 128, y0 + y, 1.1)
f.arrow(118, y0, 150, y0, 1.6, s=5); f.text(10, y0 + 3, "*c*_0", 8.5); f.text(142, y0 - 5, "*c*_e", 8.5); f.arrow(66, 80, 30, 80, 2, s=6); f.text(72, 83, "thrust *F*", 8, "s")
a = f.axes(184, 9, 68, 63, (1, 5), (0, 1), "speed ratio c_e/c_0", "efficiency η_p", (1, 2, 3, 4, 5), (0, .5, 1)); a.curve(lambda x: 2 / (1 + x), w=1.4); a.dots([(1.4, 2 / 2.4), (3, .5)], 2); a.text(1.65, .85, "large fan"); a.text(3.1, .56, "pure jet")
f.save("27B-05")

f = Fig(WIDE)
h1, h2, h3 = 239.2, 275.4, 95.5; cop = (h1 - h3) / (h2 - h1); print("COP cooling", round(cop, 2), "heating", round((h2 - h3) / (h2 - h1), 2)); assert abs(cop - 3.97) < .01
f.rect(84, 12, 82, 20, "gg", 1.1); f.text(125, 25, "condenser", 8); f.rect(84, 78, 82, 20, "l", 1.1); f.text(125, 91, "evaporator", 8); f.circle(206, 55, 12, "w", 1.2); f.poly([(199, 51), (213, 51), (206, 43.5)], .9, 0, "gg", True); f.poly([(37, 49), (49, 61), (37, 61), (49, 49)], 1, 0, "w", True)
f.flow([(166, 88), (206, 88), (206, 67)], 1.3); f.flow([(206, 43), (206, 22), (166, 22)], 1.3); f.flow([(84, 22), (43, 22), (43, 49)], 1.3); f.flow([(43, 61), (43, 88), (84, 88)], 1.3)
f.arrow(125, 12, 125, 0, 2, s=5); f.text(132, 7, "heat to the warm room", 7.5, "s"); f.arrow(125, 111, 125, 98, 2, s=5); f.text(132, 108, "heat from the cold side", 7.5, "s"); f.arrow(246, 55, 218, 55, 1.6, s=5); f.text(236, 49, "work", 7.5); f.text(188, 58, "compressor", 7.2, "e"); f.text(55, 58, "throttle", 7.2, "s")
for x, y, s in ((214, 80, "1"), (214, 34, "2"), (36, 34, "3"), (36, 80, "4")):
    f.text(x, y, s, 9, bold=True)
a = f.axes(312, 6, 214, 76, (0, 320), (.05, 6), "enthalpy h [kJ/kg]", "pressure [bar]", (0, 100, 200, 300), ((.1, "1"), (.2, "2"), (.5, "5"), (1, "10"), (2, "20"), (5, "50")), logy=True)
tab = ((-40, .0512, 0, 225.9), (-30, .0844, 12.6, 232.2), (-20, .1328, 25.5, 238.4), (-10, .2007, 38.5, 244.5), (0, .293, 51.8, 250.5), (10, .4149, 65.4, 256.2), (20, .5721, 79.3, 261.6), (30, .7706, 93.6, 266.7), (40, 1.0171, 108.3, 271.3), (50, 1.3186, 123.5, 275.3), (60, 1.6828, 139.4, 278.5), (70, 2.1182, 156.1, 280.5), (80, 2.6353, 174.2, 280.7), (90, 3.2469, 194.8, 277.9), (100, 3.9751, 224.7, 259.4))
a.data([(l, p) for _, p, l, _ in tab] + [(241.6, 4.059)] + [(g, p) for _, p, _, g in reversed(tab)], .9, 1)
f.poly([(a.X(h), a.Y(p)) for h, p in ((h1, .14), (h2, .8), (h3, .8), (h3, .14))], 1.7, 0, None, True)
for A, B in (((h3 + 90, .8), (h3 + 60, .8)), ((h3 + 50, .14), (h3 + 85, .14)), ((h3, .45), (h3, .3)), ((h1 + 17, .34), (h1 + 21, .4))):
    f.head(a.X(A[0]), a.Y(A[1]), a.X(B[0]), a.Y(B[1]), 6)
a.dots([(h1, .14), (h2, .8), (h3, .8), (h3, .14)], 2.2); a.text(h1 + 5, .107, "1", size=8.5, bold=True); a.text(h2 + 4, .85, "2", size=8.5, bold=True); a.text(h3 - 4, .9, "3", "e", 8.5, bold=True); a.text(h3 - 5, .15, "4", "e", 8.5, bold=True)
a.text(185, .96, "condensing at 31 °C", "m", 7.2); a.text(168, .168, "evaporating at −19 °C", "m", 7.2); a.text(h3 + 5, .34, "throttle", "s", 7.2); a.text(h1 + 27, .28, "work", "s", 7.2); a.text(40, 1.7, "liquid", "m", 7.5, ital=True); a.text(302, 1.9, "gas", "m", 7.5, ital=True); a.text(205, 1.75, "liquid + vapor", "m", 7.5, ital=True)
f.save("27B-06")
