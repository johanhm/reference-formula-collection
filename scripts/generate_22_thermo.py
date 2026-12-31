"""Draw the thermodynamics figures 22A and 22B; also provides saturated-water data for sheet 27B."""

from __future__ import annotations

import itertools
from math import exp, log

from figkit import WIDE, Fig, span

R_W, TC, PC, RHOC = 461.526, 647.096, 22.064e6, 322.0
CP, CV, R = 1005.0, 718.0, 287.0


def water(T: float):
    """Saturated water at T [K]: p [Pa], v_f, v_g [m³/kg], h_f, h_g [J/kg], s_f, s_g [J/(kg K)] (IAPWS supplementary equations)."""
    q, t = 1 - T / TC, T / TC
    a = ((-7.85951783, 1), (1.84408259, 1.5), (-11.7866497, 3), (22.6807411, 3.5), (-15.9618719, 4), (1.80122502, 7.5))
    S, dS = sum(c * q ** e for c, e in a), sum(c * e * q ** (e - 1) for c, e in a)
    p = PC * exp(S / t)
    dp = -p / T * (log(p / PC) + dS)
    rf = RHOC * (1 + sum(c * q ** (e / 3) for c, e in ((1.99274064, 1), (1.09965342, 2), (-.510839303, 5), (-1.75493479, 16), (-45.5170352, 43), (-6.74694450e5, 110))))
    rg = RHOC * exp(sum(c * q ** (e / 6) for c, e in ((-2.03150240, 2), (-2.68302940, 4), (-5.38626492, 8), (-17.2991605, 18), (-44.7586581, 37), (-63.9201063, 71))))
    d = (-5.65134998e-8, 2690.66631, 127.287297, -135.003439, .981825814)
    al = 1000 * (-1135.905627715 + d[0] * t ** -19 + d[1] * t + d[2] * t ** 4.5 + d[3] * t ** 5 + d[4] * t ** 54.5)
    ph = 1000 / TC * (2319.5246 + 19 / 20 * d[0] * t ** -20 + d[1] * log(t) + 9 / 7 * d[2] * t ** 3.5 + 5 / 4 * d[3] * t ** 4 + 109 / 107 * d[4] * t ** 53.5)
    return p, 1 / rf, 1 / rg, al + T / rf * dp, al + T / rg * dp, ph + dp / rf, ph + dp / rg


def main():
    p, vf, vg, hf, hg, _sf, sg = water(373.1243)
    assert abs(p - 101325) < 60 and abs(vg - 1.673) < .002 and abs(hf - 419.1e3) < 300 and abs(hg - 2675.6e3) < 500 and abs(sg - 7354) < 3

    # ---- 22A
    f = Fig()
    a = f.graph((0, 3200), (-20, 130), "heat added to 1 kg of ice at −20 °C [kJ]", "temperature [°C]", (0, 1000, 2000, 3000), (0, 50, 100))
    q: list[float] = [0]
    for dq in (2.1 * 20, 334, 419, 2257, 2.04 * 20):
        q.append(q[-1] + dq)
    period = (-20, 0, 0, 100, 100, 120)
    a.data(list(zip(q, period)), 1.4); a.text(700, 42, "water warms: 419 kJ"); a.text(1900, 110, "boiling at 1 atm: 2257 kJ", "m"); a.text(420, -14, "ice melts: 334 kJ"); a.arrow(405, -10, 260, -2, w=.5, s=3); a.text(3120, 78, "steam", "m"); a.arrow(3130, 88, 3080, 104, w=.5, s=3)
    f.save("22A-01")

    f = Fig()
    a = f.graph((0, 2), (0, 400), "specific volume v [m³/kg]", "pressure p [kPa]", (0, .5, 1, 1.5, 2), (0, 100, 200, 300, 400))
    for i, period in enumerate((900, 600, 300)):
        a.curve(lambda v, *, period = period: R * period / v / 1000, .1, 2, dash=(2, 1, 0)[i])
    a.dots([(R * 300 / 101325, 101.325)], 2); a.text(.8, 9, "300 K, 1 atm: 1.18 kg/m³", "s")
    for period in (600, 900):
        a.text(1.05, R * period / 1050 - 10, f"{period} K", "m", bg=True)
    f.save("22A-02")
    assert abs(101325 / (R * 300) - 1.177) < .001

    f = Fig()
    f.rect(14, 22, 78, 44, "l", 0); f.path("M118 20H14V68H118", 2); f.rect(92, 22.5, 9, 43, "gg", .9); f.line(101, 44, 128, 44, 2.4); f.arrow(108, 34, 132, 34, .9); f.text(136, 47, "*W*", 9, "s")
    f.text(53, 41, "gas", 7.5); f.text(53, 52, "*p*, *V*, *T*, *U*", 7.5); f.arrow(36, 88, 36, 70, 1.4); f.arrow(64, 88, 64, 70, 1.4); f.text(50, 84, "*Q*", 9)
    a = f.axes(172, 10, 80, 60, (0, 4), (0, 4.4), "", "", (), (), False); f.text(212, 81, "volume *V*", 7.5); f.text(164, 40, "pressure *p*", 7.5, rot=-90)
    def pv(v: float):
        return 3.6 * v ** -.9
    a.fill([(v, pv(v)) for v in span(1, 3.4, 40)]); a.curve(pv, 1, 3.4); a.vline(1, 1, .5, 0, pv(1)); a.vline(3.4, 1, .5, 0, pv(3.4)); a.dots([(1, pv(1)), (3.4, pv(3.4))]); a.text(1.1, 3.75, "1", size=8); a.text(3.5, 1.4, "2", size=8); a.text(2.1, .7, "*W*", "m", 9)
    f.save("22A-03")

    f = Fig()
    for x, lab, up in ((14, "constant volume", 0), (138, "constant pressure", 10)):
        f.text(x + 25, 9, lab, 7.5, bold=True); f.path(f"M{x} 16V60H{x + 50}V16", 1.6); y = 34 - up; f.rect(x + .8, y + 5, 48.4, 54.2 - y, "l", 0); f.rect(x + .8, y, 48.4, 5, "gg", .8); f.text(x + 25, 54, "1 kg air", 7.5); f.arrow(x + 25, 76, x + 25, 63, 1.4)
        if up:
            f.rect(x + 14, y - 8, 22, 8, "g", .8); f.arrow(x + 58, 39, x + 58, 23, .9); f.line(x + 50, 34, x + 62, 34, .5, 1)
        else:
            f.line(x - 3, y - 2.6, x + 53, y - 2.6, 2.2)
    f.text(71, 34, "locked", 7.5, "s"); f.text(202, 24, "piston rises:", 7.5, "s"); f.text(202, 34, "work 287 J", 7.5, "s"); f.text(39, 86, "heat 718 J", 7.5); f.text(163, 86, "heat 1005 J = 718 J + 287 J", 7.5); f.text(70, 48, "+1 K", 8, "s"); f.text(204, 52, "+1 K", 8, "s")
    f.save("22A-04"); assert CP - CV == R

    f = Fig(WIDE)
    f.rect(62, 22, 116, 62, "l", .9, 1, 8); f.text(120, 48, "control volume", 7.5, ital=True); f.text(120, 59, "steady: nothing accumulates", 7.2, ital=True)
    f.rect(12, 62, 50, 14, "w", 0); f.line(12, 62, 62, 62); f.line(12, 76, 62, 76); f.arrow(16, 69, 58, 69, 1.3); f.text(34, 57, "1:  *h*_1, *c*_1, *z*_1", 7.5); f.line(178, 28, 228, 28); f.line(178, 42, 228, 42); f.arrow(182, 35, 224, 35, 1.3); f.text(206, 54, "2:  *h*_2, *c*_2, *z*_2", 7.5)
    f.arrow(96, 104, 96, 86, 1.4); f.text(102, 101, "heat *q*", 7.5, "s"); f.arrow(140, 22, 140, 4, 1.4); f.text(146, 12, "shaft work *w*", 7.5, "s"); f.line(250, 6, 250, 106, .5)
    X = (284, 338, 394, 450, 508)
    for x, t, e in zip(X, ("nozzle", "turbine", "compressor", "throttle", "heat exchanger"), ("½(*c*_2^2 − *c*_1^2)\n= *h*_1 − *h*_2", "*w* = *h*_1 − *h*_2", "−*w* = *h*_2 − *h*_1", "*h*_2 = *h*_1", "*q* = *h*_2 − *h*_1")):
        f.text(x, 14, t, 7.5, bold=True); f.text(x, 84, e, 8)
    x = X[0]; f.poly([(x - 20, 30), (x + 18, 40), (x + 18, 56), (x - 20, 66)], 1, 0, "g", True); f.arrow(x - 16, 48, x - 4, 48, 1); f.arrow(x - 2, 48, x + 28, 48, 1)
    x = X[1]; f.poly([(x - 12, 42), (x + 12, 30), (x + 12, 66), (x - 12, 54)], 1, 0, "g", True); f.flow([(x - 12, 24), (x - 12, 42)], 1); f.flow([(x + 12, 66), (x + 12, 74)], 1, s=4); f.arrow(x + 12, 48, x + 27, 48, 1.2); f.text(x + 22, 42, "*w*", 8)
    x = X[2]; f.poly([(x - 12, 30), (x + 12, 42), (x + 12, 54), (x - 12, 66)], 1, 0, "g", True); f.flow([(x - 12, 74), (x - 12, 66)], 1, s=4); f.flow([(x + 12, 42), (x + 12, 24)], 1); f.arrow(x - 28, 48, x - 12, 48, 1.2); f.text(x - 22, 42, "|*w*|", 8)
    x = X[3]; f.poly([(x - 11, 40), (x + 11, 56), (x + 11, 40), (x - 11, 56)], 1, 0, "g", True); f.line(x - 25, 48, x - 11, 48, 1.1); f.arrow(x + 11, 48, x + 26, 48, 1.1); f.text(x - 18, 42, "*p*_1", 8); f.text(x + 19, 42, "*p*_2", 8)
    x = X[4]; f.rect(x - 20, 34, 40, 28, "g", 1); f.flow([(x - 26, 48), (x - 12, 48), (x - 8, 40), (x, 56), (x + 8, 40), (x + 12, 48), (x + 27, 48)], 1.1); f.arrow(x, 76, x, 62, 1.2); f.text(x + 7, 73, "*q*", 8)
    f.save("22A-05")

    f = Fig()
    a = f.graph((0, 4), (0, 1.15), "volume ratio v/v_1", "pressure ratio p/p_1", (0, 1, 2, 3, 4), (0, .5, 1))
    a.fill([(v, v ** -1.4) for v in span(1, 3, 50)]); a.curve(lambda v: 1, 1, 3); a.curve(lambda v: 1 / v, 1, 3, dash=1); a.curve(lambda v: v ** -1.4, 1, 3, 1.4); a.data([(1, 1), (1, .15)], 1.25, 2)
    a.dots([(1, 1)], 2.2); a.text(.93, 1.04, "1", "e", 8); a.text(3.06, .97, "n = 0", bg=True); a.text(3.06, .32, "n = 1"); a.text(3.06, .16, "n = γ = 1.4"); a.text(.92, .4, "n → ∞", "e")
    f.save("22A-06")

    f = Fig()
    f.text(98, 9, "system pushes at constant *p*", 7.2, ital=True); f.text(6, 60, "heat from\nsurroundings\nat constant *T*", 7.2, "s", ital=True)
    for x, y, s in ((58, 16, "*U*"), (178, 16, "*H*"), (58, 60, "*F*"), (178, 60, "*G*")):
        f.box(x, y, 34, 20, s, "w", 11, r=3)
    f.arrow(94, 26, 176, 26, 1.1); f.text(135, 22, "+ *pV*", 8.5); f.arrow(94, 70, 176, 70, 1.1); f.text(135, 66, "+ *pV*", 8.5); f.arrow(75, 38, 75, 58, 1.1); f.text(80, 51, "− *TS*", 8.5, "s"); f.arrow(195, 38, 195, 58, 1.1); f.text(200, 51, "− *TS*", 8.5, "s")
    f.text(218, 24, "enthalpy", 7.5, "s"); f.text(218, 34, "(flow)", 7.5, "s"); f.text(218, 69, "Gibbs", 7.5, "s"); f.text(218, 79, "energy", 7.5, "s"); f.text(53, 25, "internal\nenergy", 7.5, "e"); f.text(75, 90, "Helmholtz energy", 7.5)
    f.save("22A-07")

    # ---- 22B
    f = Fig()
    f.box(14, 8, 82, 15, "hot, *T*_H", "gg", 8); f.box(14, 74, 82, 15, "cold, *T*_C", "l", 8); f.node(55, 48, 12, "engine", "w", 7); f.arrow(55, 23, 55, 36, 2.4, s=7); f.arrow(55, 60, 55, 74, 1.4); f.arrow(67, 48, 92, 48, 1.8, s=6); f.text(62, 32, "*Q*_H", 8, "s"); f.text(62, 70, "*Q*_C", 8, "s"); f.text(96, 51, "*W*", 9, "s")
    a = f.axes(152, 9, 96, 62, (0, 10), (0, 10), "", "", (), (), False); f.text(200, 81, "entropy *S*", 7.5); f.text(144, 40, "temperature *T*", 7.5, rot=-90)
    y1, y2 = a.Y(873.15 / 100), a.Y(293.15 / 100); x1, x2 = a.X(2), a.X(8.4); f.rect(x1, y2, x2 - x1, a.Y(0) - y2, "h1", 0); f.rect(x1, y1, x2 - x1, y2 - y1, "g", 1.2); f.text((x1 + x2) / 2, (y1 + y2) / 2 + 3, "*W* = *Q*_H − *Q*_C", 8); f.text((x1 + x2) / 2, a.Y(1.1), "*Q*_C", 8.5, bg=True); f.text(a.x + 2, y1 + 3, "*T*_H", 8, "s"); f.text(a.x + 2, y2 + 3, "*T*_C", 8, "s"); f.head(x1 + 20, y1, x1 + 36, y1); f.head(x2 - 20, y2, x2 - 36, y2)
    f.save("22B-01"); assert abs(1 - 293.15 / 873.15 - .664) < .001

    f = Fig()
    f.box(12, 18, 62, 34, "500 K", "gg", 9); f.box(188, 18, 62, 34, "300 K", "l", 9); f.rect(74, 26, 114, 18, "h1", .8); f.arrow(82, 35, 182, 35, 2.4, s=7); f.text(131, 20, "1000 J through a wall", 7.5)
    f.text(43, 64, "−1000/500", 7.5); f.text(43, 76, "= −2.00 J/K", 8, bold=True); f.text(219, 64, "+1000/300", 7.5); f.text(219, 76, "= +3.33 J/K", 8, bold=True); f.text(131, 64, "generated in the wall", 7.5); f.text(131, 76, "*S*_{gen} = +1.33 J/K", 8, bold=True); f.text(131, 89, "lost work at 300 K surroundings: 300 K · 1.33 J/K = 400 J", 7.2, ital=True)
    f.save("22B-02"); assert abs(1000 / 300 - 2 - 4 / 3) < 1e-9

    f = Fig()
    a = f.graph((-.5, .7), (200, 650), "entropy change Δs [kJ/(kg K)]", "temperature [K]", (-.5, -.25, 0, .25, .5), (200, 300, 400, 500, 600))
    for pr, d in ((1, 0), (4, 1), (16, 2)):
        def iso(s: float, *, pr: float = pr):
            return 300 * exp((s * 1000 + R * log(pr)) / CP)
        a.curve(iso, dash=d)
    T2 = 300 * 4 ** (2 / 7); T2a = 300 + (T2 - 300) / .8; ds = CP * log(T2a / T2) / 1000
    a.arrow(0, 300, 0, T2, w=1.6); a.arrow(0, 300, ds, T2a, w=.9); a.dots([(0, 300)], 2); a.text(.03, 262, "300 K"); a.text(-.02, 335, "ideal", "e"); a.text(.075, 385, "real"); a.text(.5, 300 * exp(500 / CP) - 14, "1 bar", "m", bg=True); a.text(.24, 300 * exp((240 + R * log(4)) / CP) - 12, "4 bar", "m", bg=True); a.text(-.22, 300 * exp((-220 + R * log(16)) / CP) - 14, "16 bar", "m", bg=True)
    f.save("22B-03"); assert abs(T2 - 446) < 1 and abs(T2a - 482) < 1

    f = Fig()
    a = f.graph((0, 1500), (0, 1), "temperature of the heat source [°C]", "useful share 1 − T_0/T", (0, 500, 1000, 1500), (0, .5, 1))
    def sh(c: float):
        return 1 - 293.15 / (c + 273.15)
    a.fill([(c, sh(c)) for c in span(20, 1500, 80)]); a.curve(sh, 20, 1500)
    for c, s, dx, dy in ((60, "hot water, 60 °C: 12%", 60, -.02), (200, "steam, 200 °C: 38%", 50, -.04), (1000, "flame gas, 1000 °C: 77%", 0, .1)):
        a.dots([(c, sh(c))], 2); a.text(c + dx, sh(c) + dy, s, "s" if dx else "e")
    f.save("22B-04"); assert [round(100 * sh(c)) for c in (60, 200, 1000)] == [12, 38, 77]

    f = Fig()
    a = f.graph((-60, 450), (1, 1e9), "temperature [°C]", "pressure [Pa]", (0, 100, 200, 300, 400), ((1, "1"), (1e3, "10^3"), (1e6, "10^6"), (1e9, "10^9")), logy=True)
    def sub(T: float):
        return 611.657 * exp(273.16 / T * sum(c * (T / 273.16) ** e for c, e in ((-21.2144006, .00333333333), (27.3203819, 1.20666667), (-6.1059813, 1.70333333))))
    def melt(T: float):
        return 611.657 * (1 + sum(c * (1 - (T / 273.16) ** e) for c, e in ((.119539337e7, 3), (.808183159e5, 25.75), (.33382686e4, 103.75))))
    a.data([(T - 273.15, sub(T)) for T in span(213.15, 273.16, 40)]); a.data([(T - 273.15, water(T)[0]) for T in span(273.16, TC, 120)], 1.5); a.data([(T - 273.15, melt(T)) for T in span(251.165, 273.16, 200)])
    a.dots([(.01, 611.7), (TC - 273.15, PC)], 2); a.dots([(100, 101325)], 2, "w"); a.text(12, 90, "triple point: 0.01 °C, 612 Pa"); a.text(TC - 273.15 - 6, 1.1e8, "critical point: 374 °C, 22.1 MPa", "e"); a.text(112, 3.2e4, "100 °C, 1 atm"); a.text(-22, 1.5e5, "ice", "m"); a.text(110, 6e6, "liquid", "m", ital=True); a.text(300, 3e3, "vapor", "m", ital=True)
    f.save("22B-05"); assert abs(sub(253.15) - 103.2) < .5 and abs(water(363.15)[0] - 70.18e3) < 60

    f = Fig()
    a = f.graph((5e-4, 100), (0, 420), "specific volume v [m³/kg]", "temperature [°C]", ((.001, "0.001"), (.01, "0.01"), (.1, "0.1"), (1, "1"), (10, "10"), (100, "100")), (0, 100, 200, 300, 400), logx=True)
    Ts = span(285, 646.9, 160); W = [water(T) for T in Ts]
    a.data([(w[1], T - 273.15) for T, w in zip(Ts, W)] + [(1 / RHOC, TC - 273.15)] + [(w[2], T - 273.15) for T, w in reversed(list(zip(Ts, W)))], 1.4)
    for x in (.01, .1, .5):
        a.data([(w[1] + x * (w[2] - w[1]), T - 273.15) for T, w in zip(Ts, W)], .6, 2)
    a.data([(vf, 100), (vg, 100)] + [(R_W * (100 + 273.15 + d) / 101325 * (.985 + .015 * min(1, d / 200)), 100 + d) for d in span(0, 320, 30)], 1, 1)
    a.dots([(vf, 100), (vg, 100)], 2); a.text(.00088, 118, "*f*", "e", 8); a.text(2.1, 112, "*g*", size=8); a.text(.045, 107, "1 atm: *x* from 0 to 1", "m", bg=True); a.text(4.6, 330, "superheated\nsteam"); a.text(.012, 210, "wet steam", "m", ital=True, bg=True)
    f.save("22B-06"); assert 1595 < vg / vf < 1610

    f = Fig()
    a = f.graph((.4, 4), (0, 2), "reduced volume v/v_c", "reduced pressure p/p_c", (.5, 1, 2, 3, 4), (0, .5, 1, 1.5, 2))
    def vdw(v: float, t: float):
        return 8 * t / (3 * v - 1) - 3 / v ** 2
    t = .9; lo, hi = .3, .72
    v1 = pm = v3 = None
    for _ in range(60):  # Maxwell equal-area construction by bisection on pressure
        pm = (lo + hi) / 2 if _ else .647
        rts = list[float]()
        g = span(.45, 6, 6000)
        for u, w in itertools.pairwise(g):
            if (vdw(u, t) - pm) * (vdw(w, t) - pm) <= 0:
                rts.append((u + w) / 2)
        v1, v3 = rts[0], rts[-1]
        area = 8 * t / 3 * log((3 * v3 - 1) / (3 * v1 - 1)) + 3 / v3 - 3 / v1 - pm * (v3 - v1)
        lo, hi = (pm, hi) if area > 0 else (lo, pm)
        if hi - lo < 1e-5:
            break
    assert v1 is not None and pm is not None and v3 is not None
    a.curve(lambda v: vdw(v, 1.2), .5, 4); a.curve(lambda v: vdw(v, 1.0), .5, 4); a.curve(lambda v: vdw(v, t), .5, v1); a.data([(v1, pm), (v3, pm)]); a.curve(lambda v: vdw(v, t), v3, 4); a.curve(lambda v: vdw(v, t), v1, v3, .8, 1)
    a.dots([(1, 1)], 2.2); a.text(1.05, 1.08, "critical point"); a.text(2.0, 1.32, "T = 1.2 T_c"); a.text(3.95, .87 - .06, "T = T_c", "e"); a.text(1.5, .12, "0.9 T_c: flat part is liquid + vapor"); a.arrow(1.45, .3, 1.32, .6, w=.5, s=3)
    f.save("22B-07"); print(f"van der Waals saturation at 0.9 Tc: p = {pm:.3f} pc, v = {v1:.2f} and {v3:.2f} vc"); assert abs(pm - .647) < .002

    f = Fig()
    a = f.axes(18, 9, 208, 63, (0, 40), (0, 30), "air temperature [°C]", "", (0, 10, 20, 30, 40), ())
    def om(T: float, r: float):
        return 622 * r * water(T + 273.16)[0] / (101325 - r * water(T + 273.16)[0])
    f.line(226, 9, 226, 72, .8)
    for v in (0, 10, 20, 30):
        f.text(229, a.Y(v) + 2.4, v, 7, "s"); a.hline(v, 0, .3)
    f.text(251, 40, "ω [g/kg]", 7.5, rot=-90)
    for r in (1, .8, .6, .4, .2):
        a.curve(lambda T, *, r = r: om(T, r), w=1.4 if r == 1 else .7)
    a.text(26.6, 27.4, "100%", "e"); a.text(33.4, 28, "80%", "m", bg=True); a.text(37.7, 25.2, "60%", "m", bg=True); a.text(38, 16.8, "40%", "m", bg=True); a.text(38, 8.2, "20%", "m", bg=True)
    w0 = om(25, .6); lo, hi = 10., 25.
    for _ in range(50):
        m = (lo + hi) / 2; lo, hi = (m, hi) if om(m, 1) < w0 else (lo, m)
    a.arrow(25, w0, lo, w0, w=1.3); a.dots([(25, w0)], 2.2); a.vline(lo, 1, .7, 0, w0); a.text(lo - .5, 1.6, "dew point 16.7 °C", "e", bg=True); a.text(25.6, w0 - 2.6, "25 °C, 60%", bg=True); a.text(3, 22.5, "φ = 100%: saturated")
    f.save("22B-08"); print(f"dew point {lo:.2f} °C, humidity ratio {w0:.2f} g/kg"); assert abs(lo - 16.7) < .1


if __name__ == "__main__":
    main()
