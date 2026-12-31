"""Draw the electronics figures (30A to 30K). Curves are computed from the formulas on the cards; asserts check the worked numbers."""

from __future__ import annotations

import itertools
from cmath import phase
from collections.abc import Callable
from math import (
    atan,
    cos,
    degrees,
    exp,
    log,
    log10,
    pi,
    radians,
    sin,
    sqrt,
    tan,
    tanh,
)

from figkit import WIDE, Point, span
from generate_29_circuits import Ckt, par, rk

KB, QE = 1.380649e-23, 1.602176634e-19
VT = KB * 300 / QE
def db(z: complex):
    return 20 * log10(abs(z))


# ---- 30A Semiconductor devices
def sheet_a():
    f = Ckt()
    for x0, imp, n in ((14, "P", True), (88, "B", False)):
        for i in range(3):
            f.line(x0 - 9, 16 + 20 * i, x0 + 49, 16 + 20 * i, .6); f.line(x0 + 20 * i, 7, x0 + 20 * i, 65, .6)
        for i in range(3):
            for k in range(3):
                me = i == k == 1
                f.node(x0 + 20 * i, 16 + 20 * k, 6, imp if me else "Si", "g" if me else "w", 7)
        if n:
            f.dot(x0 + 30, 26, 2); f.arrow(x0 + 32, 26, x0 + 48, 26, .7, s=4)
        else:
            f.circle(x0 + 30, 36, 2.2, "w"); f.bend(x0 + 30, 39, x0 + 30, 46, x0 + 38, 46, .7, s=4)
    f.text(34, 76, "n-type: donor P\ngives a free electron", 7); f.text(108, 76, "p-type: acceptor B\nleaves a hole", 7)
    def mun(N: float):
        return (88 + 1252 / (1 + .698e-17 * N)) * 1e-4      # m²/(V s), N in cm⁻³ (Arora model)
    def mup(N: float):
        return (54.3 + 407 / (1 + .374e-17 * N)) * 1e-4
    def rho(N: float, mu: Callable[[float], float]):
        return 1 / (QE * N * 1e6 * mu(N))
    a = f.axes(184, 8, 68, 62, (1e20, 1e25), (1e-5, 10), "doping [m⁻³]", "", [(1e20, "10^{20}"), (1e22, "10^{22}"), (1e24, "10^{24}")], [(1e-5, "10^{−5}"), (1e-3, "10^{−3}"), (.1, "0.1"), (10, "10")], logx=True, logy=True)
    a.curve(lambda N: rho(N * 1e-6, mun)); a.curve(lambda N: rho(N * 1e-6, mup), dash=1); a.text(4e22, 1.2, "*ρ* [Ω·m]", "s", 7.5); a.text(1.2e23, .05, "p", "s", 7.5); a.text(1.5e21, 1.5e-3, "n", "s", 7.5)
    f.save("30A-01")
    assert abs(rho(1e15, mun) - .047) < .001

    f = Ckt()
    xj, wp, wn = 78, 12, 34
    f.rect(8, 6, 70, 22, "l"); f.rect(78, 6, 82, 22, "w"); f.rect(xj - wp, 6, wp, 22, "g", .6); f.rect(xj, 6, wn, 22, "g", .6)
    for y in (12, 19, 26):
        f.text(xj - 6, y + .6, "−", 8); [f.text(xj + dx, y + .6, "+", 7) for dx in (6, 17, 28)]
    f.text(34, 20, "p", 9); f.text(138, 20, "n", 9); f.text(xj + 12, 37, "", 7); f.arrow(xj - wp, 33.5, xj + wn, 33.5, .6, both=True, s=3.6); f.text(xj + wn + 4, 36, "*w*", 8, "s")
    f.line(8, 42, 160, 42, .5); f.poly([(8, 42), (xj - wp, 42), (xj, 60), (xj + wn, 42), (160, 42)], 1.2); f.text(12, 54, "field *E*", 7.5, "s")
    pts = [(8, 86), (xj - wp, 86)] + [(xj - wp + t, 86 - 5 * (t / wp) ** 2) for t in span(0, wp, 10)] + [(xj + t, 81 - 14.3 * (1 - (1 - t / wn) ** 2)) for t in span(0, wn, 20)] + [(160, 66.7)]
    f.poly(pts, 1.2); f.text(12, 80, "potential", 7.5, "s"); f.arrow(150, 86, 150, 67.5, .6, both=True, s=3.6); f.line(112, 86, 160, 86, .5, 2); f.text(146, 79, "*V*_{bi}", 7.5, "e")
    vbi = .02585 * log(1e18 * 1e16 / 1e20); w = sqrt(2 * 11.7 * 8.854e-14 / 1.602e-19 * (1e-18 + 1e-16) * vbi) * 1e4
    assert abs(vbi - .833) < .002 and abs(w - .33) < .005
    a = f.axes(196, 10, 56, 58, (0, 20), (0, 1), "reverse voltage [V]", "", [0, 10, 20], [0, .5, 1]); a.curve(lambda v: 1 / sqrt(1 + v / .83)); a.text(6, .66, "capacitance\n*C*/*C*(0)", "s", 7)
    f.save("30A-02")

    f = Ckt()
    IS = 1e-14
    def I(v: float):
        return IS * (exp(v / VT) - 1)
    v0 = VT * log(1e-2 / IS + 1); rd = VT / 1e-2
    assert abs(rd - 2.585) < .001 and abs(VT * log(10) - .0595) < .0002
    a = f.axes(34, 9, 88, 63, (.5, .8), (0, 20), "voltage [V]", "current [mA]", [.5, .6, .7, .8], [0, 10, 20]); a.curve(lambda v: 1e3 * I(v), count=400)
    a.data([(v0 + d, 10 + 1e3 * d / rd) for d in (-.0258, .0232)], .8, 1); a.dots([(v0, 10)]); a.text(.70, 9.4, "slope 1/*r*_d", "e", 7.5)
    f.two("D", 40, 20, 84, 20); f.text(48, 30, "*I* →", 7.5, "m")
    b = f.axes(164, 9, 88, 63, (.2, .8), (1e-9, 1e-1), "voltage [V]", "current [A]", [.2, .4, .6, .8], [(1e-9, "1 n"), (1e-6, "1 µ"), (1e-3, "1 m")], logy=True); b.curve(I);
    v1 = VT * log(1e-6 / IS); f.line(b.X(v1), b.Y(1e-6), b.X(v1 + .0595), b.Y(1e-6), .8); f.line(b.X(v1 + .0595), b.Y(1e-6), b.X(v1 + .0595), b.Y(1e-5), .8); b.text(.55, 1.5e-7, "60 mV for\n10 × *I*", "s", 7.5)
    f.save("30A-03")

    f = Ckt()
    q = f.bjt(62, 56); f.term(62, 8, "*V*_{CC}", "l"); f.two("R", 62, 10, 62, 44, "*R*_C"); f.wire(*q.s, 62, 80); f.gnd(62, 80); f.two("R", 14, 56, *q.g, "*R*_B"); f.term(12, 56); f.cur(62, 68, 62, 78, "*I*_C + *I*_B", dx=6, dy=3, a="s"); f.text(38, 67, "*I*_B →", 7.5, "e"); f.wire(62, 41, 84, 41); f.j(62, 41); f.term(86, 41, "*V*_{CE}", "r");
    a = f.axes(152, 9, 100, 63, (0, 12), (0, 10), "*V*_{CE} [V]", "*I*_C [mA]", [0, 4, 8, 12], [0, 5, 10])
    for ib in (10, 20, 30, 40):
        a.curve(lambda v, *, ib = ib: .2 * ib * (1 - exp(-v / .12)) * (1 + v / 80), w=1); a.text(11.8, .2 * ib * 1.15 + .45, f"{ib} µA", "e", 6.5)
    a.data([(0, 8), (12, 0)], 1, 1); a.dots([(12 * (1 - 4.3 / 8), 4.3)]); a.text(1.0, 8.6, "load line", "s", 7)
    f.save("30A-04")

    f = Ckt()
    f.rect(8, 40, 110, 40, "l"); f.text(63, 74, "p body", 7.5); f.path("M14 40H40V52Q40 56 36 56H18Q14 56 14 52Z", .9, 0, "h1"); f.path("M86 40H112V52Q112 56 108 56H90Q86 56 86 52Z", .9, 0, "h1")
    f.rect(38, 35, 50, 5, "w"); f.rect(38, 24, 50, 11, "gg"); f.text(63, 32, "gate", 7.5); f.line(40, 41.8, 86, 41.8, 2.6); f.wire(63, 24, 63, 12); f.wire(27, 40, 27, 12); f.wire(99, 40, 99, 12); f.text(27, 9, "S", 8); f.text(63, 9, "G", 8); f.text(99, 9, "D", 8); f.text(27, 66, "n⁺", 7.5); f.text(99, 66, "n⁺", 7.5); f.arrow(63, 60, 63, 44.5, .6, s=4); f.text(63, 66, "channel", 7)
    a = f.axes(156, 9, 96, 63, (0, 5), (0, 5), "*V*_{DS} [V]", "*I*_D/*k* [V²]", [0, 1, 2, 3, 4, 5], [0, 2, 4])
    for vo in (1, 2, 3):
        a.curve(lambda v, *, vo = vo: (vo * v - v * v / 2) if v < vo else vo * vo / 2); a.text(4.9, vo * vo / 2 + (.25 if vo < 3 else -.55), f"*V*_{{ov}} = {vo} V", "e", 7)
    a.curve(lambda v: v * v / 2, 0, 3.16, .8, 1); a.text(.1, 3.9, "ohmic", "s", 7, ital=True); a.text(.1, 3.35, "region", "s", 7, ital=True)
    f.save("30A-05")

    f = Ckt()
    q = f.mos(84, 54); f.term(84, 5, "*V*_{DD}", "l"); f.wire(84, 7, 84, 11); f.two("R", 84, 11, 84, 36, "*R*_D"); f.wire(84, 36, *q.d); f.wire(*q.s, 84, 78); f.gnd(84, 78); f.wire(84, 39, 106, 39); f.j(84, 39); f.term(108, 39, "*v*_o", "b")
    y = q.g[1]; f.wire(*q.g, 46, y); f.two("C", 14, y, 46, y); f.term(12, y, "*v*_i", "b"); f.two("R", 46, 24, 46, y, "", 1); f.two("R", 46, y, 46, 86, ""); f.j(46, y); f.wire(46, 24, 46, 11, 84, 11); f.j(84, 11); f.gnd(46, 86)
    ts = span(0, 4 * pi, 160)
    paper_x, _ = f.trace(152, 8, 96, 22, [(t, .05 * sin(t)) for t in ts], (0, 4 * pi), (-1.1, 1.1)); f.text(148, 14, "*v*_i", 7.5, "e"); f.text(204, 14, "20 mV peak", 7)
    paper_x, _Y = f.trace(152, 38, 96, 44, [(t, -sin(t)) for t in ts], (0, 4 * pi), (-1.15, 1.15)); f.text(148, 63, "*v*_o", 7.5, "e"); f.text(204, 91, "0.4 V peak, inverted", 7)
    assert abs(4e-3 * 5e3 - 20) < 1e-9
    f.save("30A-06")

    f = Ckt()
    q = f.mos(34, 32); f.wire(*q.d, 34, 14); f.term(34, 12, "*V*_{DD}", "t"); f.term(10, q.g[1], "in", "b"); f.wire(*q.g, 12, q.g[1]); f.two("I", 34, 52, 34, 80); f.wire(*q.s, 34, 52); f.j(34, 48); f.wire(34, 48, 54, 48); f.term(56, 48, "out", "b"); f.gnd(34, 80)
    f.text(60, 82, "follower", 7.5, bold=True)
    q1, q2 = f.bjt(104, 56, fx=True), f.bjt(144, 56)
    f.wire(q1.g[0], 56, q2.g[0], 56); f.wire(104, 14, 104, 44); f.wire(144, 14, 144, 44); f.wire(104, 36, 124, 36, 124, 56); f.j(104, 36, 124, 56); f.wire(104, 68, 104, 78, 144, 78, 144, 68); f.gnd(124, 78); f.cur(104, 18, 104, 30, "*I*_{ref}", dx=-4, dy=3, a="e"); f.cur(144, 18, 144, 30, "*I*_{out}", dx=-4, dy=3, a="e"); f.text(124, 91, "current mirror", 7.5, bold=True)
    q1, q2 = f.bjt(194, 46), f.bjt(232, 46, fx=True)
    f.two("R", 194, 8, 194, 32); f.two("R", 232, 8, 232, 32); f.wire(194, 32, 194, 34); f.wire(232, 32, 232, 34); f.wire(194, 8, 232, 8); f.text(213, 18, "*R*_C", 7.5); f.wire(194, 58, 194, 62, 232, 62, 232, 58); f.two("I", 213, 62, 213, 86); f.gnd(213, 86); f.j(213, 62)
    f.wire(194, 31, 202, 31); f.wire(232, 31, 224, 31); f.circle(203, 31, 1.6, "w"); f.circle(223, 31, 1.6, "w"); f.text(213, 42, "*v*_{od}", 7.5); f.text(170, 43, "+", 7.5); f.text(256, 43, "−", 7.5);
    f.text(240, 80, "diff. pair", 7.5, bold=True)
    f.save("30A-07")

    f = Ckt()
    f.rect(10, 60, 92, 8, "gg")
    for x in range(12, 100, 11):
        f.rect(x, 68, 4, 18, "gg")
    f.rect(26, 56, 60, 4, "h1", .6); f.rect(26, 44, 60, 12, "w"); f.rect(44, 38, 24, 6, "k"); f.rect(36, 24, 40, 20, None, .7, 1)
    f.text(56, 19, "chip: *T*_j", 7.5); f.text(90, 53, "case *T*_c", 7.5, "s"); f.text(108, 68, "sink *T*_s", 7.5, "s"); f.text(108, 84, "air *T*_a", 7.5, "s")
    assert 85 + 5 * (1.5 + .5 + 8) == 135
    f.two("I", 150, 24, 150, 72, "", -1); f.text(150, 88, "*P* = 5 W", 7.5); f.wire(150, 24, 156, 24); f.arrow(140, 53, 140, 43, .8, s=4)
    paper_x = [156, 188, 220, 252]
    for k, (_, l) in enumerate((("JC", "1.5"), ("CS", "0.5"), ("SA", "8"))):
        f.two("R", paper_x[k], 24, paper_x[k + 1], 24); f.text((paper_x[k] + paper_x[k + 1]) / 2, 14, l, 7.5)
    f.wire(252, 24, 252, 72, 150, 72)
    for x in paper_x:
        f.dot(x, 24, 1.6)
    f.text(160, 38, "*T*_j = 135 °C", 7.5, "s"); f.text(248, 38, "*T*_a = 85 °C", 7.5, "e"); f.text(204, 52, "resistances in K/W", 7, ital=True)
    f.save("30A-08")


# ---- 30B Analog and power electronics
def sheet_b():
    f = Ckt()
    q = f.amp(70, 42, 1.5); f.wire(*q.m, 30, q.m[1]); f.wire(*q.p, 30, q.p[1]); f.wire(*q.o, 116, 42); f.term(28, q.m[1], "*v*_−"); f.term(28, q.p[1], "*v*_+"); f.term(118, 42, "*v*_o", "b"); f.wire(64, 28, 64, 12); f.wire(64, 56, 64, 72); f.term(64, 11, "+12 V", "r"); f.term(64, 73, "−12 V", "r"); f.text(41, q.m[1] - 4, "*i* ≈ 0", 7)
    a = f.axes(172, 9, 80, 63, (-.5, .5), (-15, 15), "*v*_+ − *v*_− [mV]", "*v*_o [V]", [-.5, 0, .5], [-12, 0, 12]); a.data([(-.5, -11), (-.11, -11), (.11, 11), (.5, 11)]); a.hline(0, 0, .5); a.vline(0, 0, .5); a.text(.47, -5.5, "linear only\nin ±0.1 mV", "e", 7)
    f.save("30B-01")

    f = Ckt()
    q = f.amp(80, 48); y = q.m[1]; f.two("R", 14, y, 58, y, "*R*_i"); f.wire(58, y, *q.m); f.term(12, y, "*v*_i", "b"); f.two("R", 58, 16, 106, 16, "*R*_f"); f.wire(58, y, 58, 16); f.wire(106, 16, 106, 48); f.wire(*q.o, 112, 48); f.term(114, 48, "*v*_o", "b"); f.j(58, y, 106, 48); f.wire(*q.p, 64, q.p[1], 64, 64); f.gnd(64, 64); f.text(70, 87, "inverting: −*R*_f/*R*_i", 7.5)
    q = f.amp(200, 36, top="+"); f.wire(*q.p, 168, q.p[1]); f.term(166, q.p[1], "*v*_i"); f.wire(*q.o, 244, 36); f.term(246, 36, "*v*_o", "b"); f.wire(*q.m, 180, q.m[1], 180, 60); f.two("R", 180, 60, 232, 60, "*R*_f", -1, off=5); f.wire(232, 60, 232, 36); f.two("R", 180, 60, 180, 84, "*R*_g", -1); f.gnd(180, 84); f.j(180, 60, 232, 36); f.text(224, 87, "1 + *R*_f/*R*_g", 7.5)
    f.save("30B-02")

    f = Ckt()
    f.two("VAC", 12, 26, 12, 62)
    top, bot, xa, xb = 10, 78, 40, 64
    for x in (xa, xb):
        f.two("D", x, 44, x, top); f.two("D", x, bot, x, 44)
    f.wire(12, 26, 12, 20, 28, 20, 28, 38, xa, 38); f.wire(12, 62, 12, 68, 28, 68, 28, 50, 36, 50); f.wire(xa + 4, 50, xb, 50); f.arc(xa, 50, 4, 180, 0); f.j(xa, 38, xb, 50)
    f.wire(xa, top, 116, top); f.wire(xa, bot, 116, bot); f.j(xb, top, xb, bot); f.two("Cp", 90, top, 90, bot, "*C*", 1); f.two("R", 116, top, 116, bot, "", 1); f.j(90, top, 90, bot); f.text(122, 47, "load", 7, "s")
    a = f.axes(172, 9, 80, 63, (0, 20), (0, 13), "time [ms]", "voltage [V]", [0, 10, 20], [0, 5, 10])
    vp, C, IL = 12, 2200e-6, .8; pts, v = list[Point](), 10.6
    for k in range(-2000, 2001):
        t = k * 1e-5; s = max(0, abs(vp * sin(2 * pi * 50 * t)) - 1.4 + 0); v = max(s, v - IL / C * 1e-5)
        if k >= 0 and k % 8 == 0:
            pts.append((t * 1e3, v))
    a.curve(lambda t: max(0, abs(vp * sin(2 * pi * .05 * t)) - 1.4), w=.8, dash=1); a.data(pts, 1.4);
    assert abs(1 / (2 * 50 * 4700e-6) - 2.13) < .01
    f.save("30B-03")

    f = Ckt()
    q = f.mos(60, 18, "p", rot=90, fx=True)          # source left, gate below
    f.term(10, 18, "*V*_{in}", "t"); f.wire(12, 18, q.s[0], 18); f.wire(q.d[0], 18, 124, 18); f.term(126, 18, "*V*_{out}", "t")
    gx, gy = q.g
    f.poly([(70, 40), (70, 66), (50, 53)], .9, 0, "w", True); f.text(65.5, 50.5, "+", 8); f.text(65.5, 60.5, "−", 8)
    f.wire(gx, gy, gx, 53, 50, 53); f.two("R", 104, 18, 104, 48, "*R*_1"); f.two("R", 104, 48, 104, 78, "*R*_2"); f.wire(70, 48, 104, 48); f.gnd(104, 78); f.j(104, 18, 104, 48)
    f.wire(70, 58, 82, 58); f.text(85, 61, "*V*_{ref}", 7.5, "s"); f.two("Cp", 24, 18, 24, 62); f.gnd(24, 62); f.j(24, 18)
    a = f.axes(172, 9, 80, 63, (5, 24), (0, 4), "input voltage [V]", "loss [W]", [5, 12, 24], [0, 2, 4]); a.curve(lambda v: (v - 5) * .2); a.dots([(13.5, 1.7)]); a.text(13.2, 2.3, "13.5 V:\n1.7 W", "e", 7.5)
    f.save("30B-04")

    # synchronous buck converter
    f = Ckt(WIDE)
    Vi, Vo, L, fs, Co, Io = 12, 5, 10e-6, 4e5, 22e-6, 2; d_value = Vo / Vi; dI = (Vi - Vo) * d_value / (L * fs)
    assert abs(dI - .729) < .001 and abs(dI / (8 * fs * Co) - .0104) < .0001
    yt, yb, xc, xs, xo = 14, 88, 40, 92, 176
    f.term(12, yt, "*V*_i", "b"); f.wire(14, yt, xs, yt, xs, 24); h = f.mos(xs, 34); l = f.mos(xs, 68, diode=True); f.wire(xs, 46, xs, 56); f.wire(*l.s, xs, yb); f.two("C", xc, yt, xc, yb, "*C*_{in}", -1); f.wire(12, yb, 232, yb); f.wire(*h.d, xs, yt)
    ym = 51; f.two("Lc", xs, ym, xo, ym, "*L*"); f.wire(xo, ym, 230, ym); f.term(232, ym, "*V*_o", "t"); f.two("C", xo, ym, xo, yb, "*C*_o", -1); f.two("R", 212, ym, 212, yb, "load", 1); f.j(xs, ym, xo, ym, 212, ym, xc, yt, xc, yb, xs, yb, xo, yb, 212, yb); f.cur(xs + 14, ym, xs + 30, ym, "*i*_L", dy=11); f.text(xs + 11, 40, "S1", 7.5, "s"); f.text(xs + 22, 84, "S2", 7.5, "s")
    f.path(f"M{xc + 8} {yt + 7}H62V{yb - 7}H{xc + 8}Z", .8, 1); f.head(xc + 14, yt + 7, xc + 21, yt + 7, 4.5); f.text(55, 49, "hot", 7, ital=True); f.text(55, 57, "loop", 7, ital=True); f.gnd(140, yb)
    ts = [k / 400 * 2.4 for k in range(401)]
    x0_value, w_value = 306, 176
    def sw(t: float):
        return 1 if (t % 1) < d_value else 0
    def il_30b_05(t: float):
        return Io - dI / 2 + dI * ((t % 1) / d_value if (t % 1) < d_value else (1 - (t % 1)) / (1 - d_value))
    il = il_30b_05
    edges = sorted(ts + [k + e + s for k in (0, 1, 2) for e in (0, d_value) for s in (-1e-6, 1e-6) if 0 <= k + e + s <= 2.4])
    map_x, paper_y = f.trace(x0_value, 6, w_value, 18, [(t, Vi * sw(t)) for t in edges], (0, 2.4), (0, 13)); f.text(x0_value - 5, 15, "switch", 7.5, "e"); f.text(x0_value - 5, 23, "node", 7.5, "e"); f.line(x0_value, paper_y(Vo), map_x(2.4), paper_y(Vo), .7, 1); f.text(map_x(2.4) + 12, paper_y(Vo) + 2, "*V*_o = *DV*_i", 7.5, "s")
    f.text(map_x(d_value / 2), 14.5, "*DT*_s", 7)
    map_x, paper_y = f.trace(x0_value, 36, w_value, 30, [(t, il(t)) for t in edges], (0, 2.4), (0, 2.6)); f.text(x0_value - 5, 54, "*i*_L", 8, "e"); f.line(x0_value, paper_y(Io), map_x(2.4), paper_y(Io), .7, 1); f.text(map_x(2.4) + 12, paper_y(Io) + 3, "*I*_o", 7.5, "s")
    for k in (0, 1, 2):
        f.poly([(map_x(k), paper_y(0)), (map_x(k), paper_y(il(k))), (map_x(min(k + d_value, 2.4)), paper_y(il(min(k + d_value - 1e-9, 2.4)))), (map_x(min(k + d_value, 2.4)), paper_y(0))], .5, 0, "g", True)
    f.poly([(map_x(t), paper_y(il(t))) for t in edges], 1.3); f.text(map_x(d_value / 2), paper_y(.8), "S1", 7); f.text(map_x(.71), paper_y(.8), "S2", 7)
    q, vo, last = 0, list[Point](), edges[0]
    for t in edges:
        q += (il(t) - Io) * (t - last); last = t; vo.append((t, q))
    m = (max(v for _, v in vo) + min(v for _, v in vo)) / 2
    map_x, paper_y = f.trace(x0_value, 78, w_value, 22, [(t, v - m) for t, v in vo], (0, 2.4), (-.1, .1)); f.text(x0_value - 5, 89, "ripple", 7.5, "e"); f.text(map_x(2.4) + 12, 92, "Δ*V*_o", 7.5, "s"); f.text(map_x(1), 109, "*T*_s", 7.5); f.line(map_x(1), 6, map_x(1), 101, .5, 2); f.line(map_x(d_value), 6, map_x(d_value), 101, .5, 2)
    f.save("30B-05")

    f = Ckt()
    yt, yb = 20, 80
    f.two("V", 14, yt, 14, yb, "*V*_i", 1); f.two("Lc", 14, yt, 62, yt, "*L*"); q = f.mos(62, 56); f.wire(62, yt, *q.d); f.wire(*q.s, 62, yb); f.two("D", 62, yt, 98, yt); f.two("C", 98, yt, 98, yb, "*C*", -1); f.two("R", 118, yt, 118, yb); f.wire(98, yt, 126, yt); f.term(128, yt, "*V*_o", "t"); f.wire(14, yb, 118, yb); f.j(62, yt, 98, yt, 62, yb, 98, yb, 118, yt); f.text(66, 44, "S", 7.5, "s")
    d_value = .6; x0_value, w_value = 172, 76
    ed = sorted([k / 200 * 2.3 for k in range(201)] + [k + e + s for k in (0, 1, 2) for e in (0, d_value) for s in (-1e-6, 1e-6) if 0 <= k + e + s <= 2.3])
    def il_30b_06(t: float):
        return 2 - .4 + .8 * ((t % 1) / d_value if (t % 1) < d_value else (1 - (t % 1)) / (1 - d_value))
    il = il_30b_06
    map_x, paper_y = f.trace(x0_value, 7, w_value, 18, [(t, 0 if (t % 1) < d_value else 1) for t in ed], (0, 2.3), (0, 1.1)); f.text(x0_value - 4, 15, "switch", 7, "e"); f.text(x0_value - 4, 23, "voltage", 7, "e"); f.text(map_x(.3), paper_y(.35), "*DT*", 7)
    map_x, paper_y = f.trace(x0_value, 34, w_value, 21, [(t, il(t)) for t in ed], (0, 2.3), (0, 2.6), "*i*_L")
    map_x, paper_y = f.trace(x0_value, 64, w_value, 21, [(t, 0 if (t % 1) < d_value else il(t)) for t in ed], (0, 2.3), (0, 2.6), "*i*_D")
    f.save("30B-06")

    f = Ckt()
    E = .5 * 12 * 10 * 40e-9 * 4e5; assert abs(E - .96) < .001
    x0_value, w_value = 34, 136
    seg = [(0, 1, 0), (1, 1, 0), (1.35, 1, 1), (1.7, 0, 1), (3.3, 0, 1), (3.65, 1, 1), (4, 1, 0), (5, 1, 0)]
    map_x, paper_y = f.trace(x0_value, 8, w_value, 34, [(t, v) for t, v, _ in seg], (0, 5), (0, 1.15)); f.poly([(map_x(t), paper_y(i * .8)) for t, _, i in seg], 1.2, 1); f.text(map_x(.45), 9, "*v*_{DS}", 7.5); f.text(map_x(2.5), 14.5, "*i*_D", 7.5)
    def at(t: float, k: int):
        return next(a[k] + (b[k] - a[k]) * (t - a[0]) / (b[0] - a[0]) for a, b in itertools.pairwise(seg) if a[0] <= t <= b[0])
    pw = [(t, at(t, 1) * at(t, 2)) for t in span(0, 5, 300)]
    map_x, paper_y = f.trace(x0_value, 52, w_value, 30, pw, (0, 5), (0, 1.15)); f.poly([(map_x(t), paper_y(p)) for t, p in pw], 1.2, 0, "g"); f.line(map_x(1.7), paper_y(.07), map_x(3.3), paper_y(.07), 1.2); f.text(x0_value - 4, 70, "loss", 7.5, "e"); f.text(map_x(1.35), 91, "turn-on", 7); f.text(map_x(3.65), 91, "turn-off", 7); f.text(map_x(2.5), 77, "*I*^2*R*_{on}", 7)
    f.text(186, 24, "12 V, 10 A, 400 kHz,", 7.5, "s"); f.text(186, 34, "20 ns + 20 ns:", 7.5, "s"); f.text(186, 46, "1 W switching loss", 7.5, "s", bold=True); f.text(186, 66, "5 mΩ, half the time on:", 7.5, "s"); f.text(186, 78, "0.25 W conduction", 7.5, "s", bold=True); assert abs(100 * .5 * .005 - .25) < 1e-12
    f.save("30B-07")


# ---- 30C Transmission lines
def sheet_c():
    f = Ckt()
    yt, yb = 26, 76
    f.term(10, yt); f.two("R", 12, yt, 46, yt, "*R*′Δ*x*"); f.two("L", 46, yt, 86, yt, "*L*′Δ*x*"); f.wire(86, yt, 156, yt); f.two("R", 104, yt, 104, yb, "*G*′Δ*x*", -1); f.two("C", 136, yt, 136, yb, "*C*′Δ*x*"); f.wire(12, yb, 156, yb); f.term(10, yb); f.j(104, yt, 104, yb, 136, yt, 136, yb)
    f.line(156, yt, 176, yt, .9, 1); f.line(156, yb, 176, yb, .9, 1); f.arrow(12, 88, 156, 88, .6, both=True, s=4); f.text(60, 85, "short piece Δ*x* of the line", 7)
    x_value, map_y = f.trace(190, 26, 58, 44, [(t, exp(-.18 * t) * cos(t)) for t in span(0, 4 * pi, 150)], (0, 4 * pi), (-1.05, 1.05)); f.poly([(x_value(t), map_y(exp(-.18 * t))) for t in span(0, 4 * pi, 40)], .7, 1); f.text(226, 20, "e^{−αx}", 7.5); f.text(219, 85, "wave on the line", 7, ital=True)
    f.save("30C-01")

    f = Ckt()
    f.rect(8, 42, 52, 12, "l"); f.rect(26, 38.5, 16, 3.5, "k", 0); f.rect(8, 54, 52, 3, "k", 0); f.text(34, 26, "microstrip", 7.5, bold=True); f.text(34, 70, "50 Ω: *w* ≈ 2*h*", 7.5); f.text(34, 80, "6.1 ns/m", 7.5)
    f.rect(74, 38, 52, 19, "l"); f.rect(74, 36, 52, 3, "k", 0); f.rect(74, 56, 52, 3, "k", 0); f.rect(94, 46, 12, 3, "k", 0); f.text(100, 26, "stripline", 7.5, bold=True); f.text(100, 70, "50 Ω", 7.5); f.text(100, 80, "6.9 ns/m", 7.5)
    f.circle(164, 47, 13.5, "l", 2.2); f.circle(164, 47, 3.4, "k", 0); f.text(164, 26, "coaxial", 7.5, bold=True); f.text(164, 70, "50 or 75 Ω", 7.5); f.text(164, 80, "≈ 5 ns/m", 7.5)
    for x in (222, 236):
        f.circle(x, 47, 7, "l"); f.circle(x, 47, 3, "k", 0)
    f.text(229, 26, "twisted pair", 7.5, bold=True); f.text(229, 70, "100 to 120 Ω", 7.5); f.text(229, 80, "≈ 5 ns/m", 7.5)
    assert abs(sqrt(3.35) / .299792458 - 6.1) < .02 and abs(sqrt(4.3) / .299792458 - 6.9) < .02
    f.save("30C-02")

    f = Ckt()                             # 3.3 V step, source 16.7 Ω, 50 Ω line, open end
    Vs, gs, gl = 3.3, (50 / 3 - 50) / (50 / 3 + 50), 1; v1 = Vs * 50 / (50 + 50 / 3); assert abs(gs + .5) < 1e-12 and abs(v1 - 2.475) < 1e-9
    xa, xb, y0, dy = 28, 108, 14, 15
    f.line(xa, y0 - 4, xa, 90, .9); f.line(xb, y0 - 4, xb, 90, .9); f.text(xa, 8, "source", 7.5); f.text(xb, 8, "open end", 7.5); w = v1; hist = list[float]()
    for k in range(5):
        p, r = (xa, xb) if k % 2 == 0 else (xb, xa)
        f.arrow(p, y0 + dy * k, r, y0 + dy * (k + 1), .9, s=4.5); ang = degrees(atan(dy / (xb - xa))) * (1 if k % 2 == 0 else -1)
        f.text((p + r) / 2, y0 + dy * (k + .5) - 2.5, f"{w + 1e-9 * (w > 0) - 1e-9 * (w < 0):+.2f} V".replace("-", "−"), 7, rot=round(ang, 1)); hist.append(w); w *= gl if k % 2 == 0 else gs
    f.text(xa - 5, y0 + 2 * dy + 2.5, "2*t*_d", 7, "e"); f.text(xa - 5, y0 + 4 * dy + 2.5, "4*t*_d", 7, "e"); f.text(xb + 5, y0 + dy + 2.5, "*t*_d", 7, "s"); f.text(xb + 5, y0 + 3 * dy + 2.5, "3*t*_d", 7, "s")
    a = f.axes(172, 9, 80, 63, (0, 12), (0, 5), "time/*t*_d", "open end [V]", [0, 4, 8, 12], [0, 3.3, 5]); pts, v, w = [(0, 0)], 0, v1
    for k in range(6):
        t = 1 + 2 * k; pts += [(t, v)]; v += 2 * w; pts += [(t, v)]; w *= gs
    a.data(pts + [(12, v)]); a.hline(3.3, 1); assert abs(pts[2][1] - 4.95) < 1e-9
    f.save("30C-03")

    f = Ckt()
    a = f.axes(146, 9, 106, 63, (0, .5), (0, 4), "line length *l*/*λ*", "|*Z*_{in}|/*Z*_0", [0, .125, .25, .375, .5], [0, 1, 2, 3, 4])
    def zin(zl: float, x: float):
        return (zl + 1j * tan(2 * pi * x)) / (1 + 1j * zl * tan(2 * pi * x))
    a.curve(lambda x: abs(zin(2, x)) if abs(x - .25) > 1e-6 else .5); a.curve(lambda x: min(9, abs(tan(2 * pi * x))), count=400, dash=1); a.text(.01, 3.5, "short circuit\n(dashed)", "s", 7); a.text(.25, .75, "*Z*_L = 2*Z*_0", "m", 7)
    f.term(8, 34); f.term(8, 58); f.line(10, 34, 84, 34, 2.4); f.line(10, 58, 84, 58, 2.4); f.wire(84, 34, 98, 34); f.wire(84, 58, 98, 58); f.two("BOX", 98, 34, 98, 58, "", 1); f.text(104, 49, "*Z*_L", 8, "s"); f.arrow(12, 68, 84, 68, .7, both=True, s=4); f.text(48, 78, "length *l*", 7.5); f.text(48, 48.5, "*Z*_0, *β*", 8); f.text(12, 24, "*Z*_{in} →", 8, "s")
    f.save("30C-04")

    f = Ckt()                             # CAN bus with two terminations
    yh, yl, xl, xr = 48, 66, 34, 228
    f.line(xl, yh, xr, yh, 1.6); f.line(xl, yl, xr, yl, 1.6);
    for x, s in ((xl, -1), (xr, 1)):
        f.rect(x - 3.2, yh + 2, 6.4, yl - yh - 4, "w"); f.line(x, yh, x, yh + 2); f.line(x, yl - 2, x, yl); f.text(x + 7 * s, 60, "120 Ω", 7.5, "s" if s > 0 else "e")
    for k, x in enumerate((74, 131, 188)):
        f.box(x - 21, 8, 42, 20, ("ECU 1", "ECU 2", "ECU 3")[k], "w", 7.5); f.wire(x - 6, 28, x - 6, yh); f.wire(x + 6, 28, x + 6, yl); f.j(x - 6, yh, x + 6, yl)
    f.text(102, 44, "CAN_H", 7); f.text(102, 75, "CAN_L", 7); f.text(131, 88, "keep the stubs to the nodes short", 7, ital=True)
    f.save("30C-05")

    f = Ckt()
    f.buf(20, 30, 8); f.wire(6, 30, 12, 30); f.wire(28.8, 30, 32, 30); f.two("R", 32, 30, 60, 30, "*R*_S"); f.line(60, 30, 104, 30, 2.6); f.text(82, 23, "*Z*_0", 8); f.wire(104, 30, 110, 30); f.buf(118, 30, 8);
    f.line(56, 30, 56, 46, .5, 2); f.text(56, 54, "A", 8); f.line(108, 30, 108, 46, .5, 2); f.text(108, 54, "B", 8); f.text(62, 70, "wave: half the voltage out,", 7, ital=True); f.text(62, 79, "doubled at the open end", 7, ital=True); f.dot(56, 30, 1.6); f.dot(108, 30, 1.6)
    def r_30c_06(t: float, t0: float):
        return max(0, min(1, (t - t0) / .25))
    r = r_30c_06
    ts = span(0, 5, 300)
    x_value, map_y = f.trace(160, 8, 86, 30, [(t, .5 * r(t, .5) + .5 * r(t, 2.5)) for t in ts], (0, 5), (0, 1.1), "A"); f.arrow(x_value(.5), 46, x_value(2.5), 46, .6, both=True, s=4); f.text(x_value(2.7), 49, "2*t*_d", 7.5, "s"); f.text(x_value(1.5), 19, "half", 7)
    x_value, map_y = f.trace(160, 54, 86, 30, [(t, r(t, 1.5)) for t in ts], (0, 5), (0, 1.1), "B")
    f.save("30C-06")

    f = Ckt()
    g = 1 / 3; rl = -20 * log10(g); assert abs(rl - 9.54) < .01 and abs((1 + .1) / (1 - .1) - 1.22) < .003 and abs((1 + g) / (1 - g) - 2) < 1e-12
    a = f.axes(34, 9, 128, 63, (0, 1.25), (0, 1.5), "distance from the load/*λ*", "|*V*|/|*V*^+|", [0, .25, .5, .75, 1, 1.25], [0, .5, 1, 1.5])
    def env(x: float, q: float):
        return abs(1 + q * (cos(4 * pi * x) - 1j * sin(4 * pi * x)))
    a.curve(lambda x: env(x, g)); a.curve(lambda x: 1, dash=1); a.text(.75, .42, "mismatch *Γ* = 1/3, VSWR = 2", "m", 7)
    for i, row in enumerate((("|*Γ*|", "RL [dB]", "VSWR"), ("0.03", "30", "1.07"), ("0.10", "20", "1.22"), ("0.32", "10", "1.92"), ("0.50", "6", "3.0"), ("1", "0", "∞"))):
        for x, s in zip((184, 212, 243), row):
            f.text(x, 14 + 13 * i, s, 7.5)
    f.line(172, 17.5, 258, 17.5, .6)
    f.save("30C-07")

    f = Ckt()
    def dl(q: float, s: float = 58e6):
        return sqrt(2 / (2 * pi * q * 4e-7 * pi * s))
    assert abs(dl(1e6) - 66.1e-6) < 2e-7 and abs(dl(50) - 9.35e-3) < 5e-5 and abs(dl(1e5) - .209e-3) < 1e-6
    for x, r, s in ((30, 0, "DC"), (88, 11, "high *f*")):
        f.circle(x, 36, 22, "gg"); f.circle(x, 36, r, "w", .6 if r else 0, 1); f.text(x, 72, s, 7.5)
    f.arrow(121, 36, 110.5, 36, .6, s=3.6); f.arrow(90, 36, 98.5, 36, .6, s=3.6); f.text(116, 30, "*δ*", 8); f.text(60, 86, "gray: area that carries the current", 7, ital=True)
    a = f.axes(166, 9, 86, 63, (50, 1e9), (1e-6, 1e-2), "frequency [Hz]", "", [(100, "100"), (1e4, "10 k"), (1e6, "1 M"), (1e8, "100 M")], [(1e-6, "1 µm"), (1e-4, "0.1 mm"), (1e-2, "10 mm")], logx=True, logy=True); a.curve(dl); a.text(2e5, 1.5e-3, "copper: *δ*", "s", 7.5)
    f.save("30C-08")


# ---- 30D Analog limits and noise
def sheet_d():
    import random
    rng = random.Random(4)
    f = Ckt()
    def en(R: float, T: float = 300):
        return sqrt(4 * KB * T * R)
    assert abs(en(1e3) * 1e9 - 4.07) < .01
    f.two("R", 30, 14, 30, 62, "real *R*", -1, off=6); f.text(50, 41, "=", 12); f.two("Vn", 76, 14, 76, 38, "*e*_n"); f.two("R", 76, 38, 76, 62, "ideal *R*"); f.term(30, 13); f.term(30, 63); f.term(76, 13); f.term(76, 63)
    f.poly([(12 + .8 * k, 82 + 2.6 * max(-2.4, min(2.4, rng.gauss(0, 1)))) for k in range(130)], .6)
    a = f.axes(166, 9, 86, 63, (10, 1e6), (.1, 1000), "resistance [Ω]", "*e*_n [nV/√Hz]", [(100, "100"), (1e4, "10 k"), (1e6, "1 M")], [(.1, "0.1"), (1, "1"), (10, "10"), (100, "100")], logx=True, logy=True); a.curve(lambda R: en(R) * 1e9); a.dots([(1e3, 4.07)]); a.text(1.6e3, 1.7, "1 kΩ: 4.1", "s", 7.5)
    f.save("30D-01")

    f = Ckt()
    q = f.amp(100, 40, top="+"); y = q.p[1]; f.two("V", 12, y + 8, 12, y + 42); f.wire(12, y + 8, 12, y); f.two("R", 12, y, 42, y, "*R*_S"); f.two("Vn", 42, y, 78, y, "*e*_n"); f.wire(78, y, *q.p); f.two("I", 78, y, 78, y + 42, "", 1); f.text(67, y + 24, "*i*_n", 7.5, "e"); f.j(78, y); f.wire(12, y + 42, 78, y + 42); f.wire(*q.m, 86, q.m[1], 86, 58, 122, 58, 122, 40, 114, 40); f.wire(122, 40, 128, 40); f.j(122, 40); f.gnd(46, y + 42)
    a = f.axes(166, 9, 86, 63, (10, 1e6), (.5, 1000), "source resistance [Ω]", "[nV/√Hz]", [(100, "100"), (1e4, "10 k"), (1e6, "1 M")], [(1, "1"), (10, "10"), (100, "100")], logx=True, logy=True)
    a.curve(lambda R: sqrt(4 + (1e-3 * R) ** 2 + (en(R) * 1e9) ** 2), w=1.5); a.curve(lambda R: 2, w=.8, dash=1); a.curve(lambda R: 1e-3 * R, w=.8, dash=2); a.curve(lambda R: en(R) * 1e9, w=.8, dash=3); a.text(13, 450, "dashed: *e*_n", "s", 7); a.text(13, 175, "dotted: *i*_n*R*_S", "s", 7); a.text(13, 68, "dash-dot: thermal", "s", 7)
    f.save("30D-02")

    f = Ckt()
    a = f.graph((0, 6), (0, 1.1), "frequency *f*/*f*_c", "|*H*/*H*(0)|²", yt=[0, .5, 1]); bn = pi / 2
    a.fill([(x, 1 / (1 + x * x)) for x in span(0, 6, 100)]); f.rect(a.X(0), a.Y(1), a.X(bn) - a.X(0), a.Y(0) - a.Y(1), None, 1, 1); a.curve(lambda x: 1 / (1 + x * x)); a.vline(1, 2, .6, 0, .5)
    a.text(1.72, .87, "rectangle with the same area: *B*_n = 1.57 *f*_c", "s", 7.5); a.text(2.4, .4, "one-pole low-pass", "s", 7.5); integ = sum(1 / (1 + ((k + .5) * .01) ** 2) * .01 for k in range(200000)); assert abs(integ - bn) < 1e-3
    f.save("30D-03")

    f = Ckt()
    a = f.graph((1, 1e7), (-10, 120), "frequency [Hz]", "gain [dB]", yt=[0, 40, 80, 120], logx=True); A0 = 1e5; fp = 1e6 / A0
    a.curve(lambda q: db(A0 / sqrt(1 + (q / fp) ** 2))); a.curve(lambda q: db(10 / sqrt(1 + (q / 1e5) ** 2)), dash=1); a.dots([(1e5, 20), (1e6, 0)]); a.hline(0, 0, .5)
    a.text(400, 77, "open loop *A*_{OL}, −20 dB per decade", "s", 7.5); a.text(3, 27, "closed loop, *G*_N = 10", "s", 7.5); a.text(1.5e5, 24, "100 kHz", "s", 7.5); a.text(9e6, 10.5, "GBW 1 MHz", "e", 7.5)
    f.save("30D-04")

    f = Ckt()
    fq, SR, Vp = 40e3, .5e6, 5; assert abs(SR / (2 * pi * Vp) - 15.9e3) < 50 and abs(2 * pi * fq * Vp - 1.2566e6) < 100
    a = f.graph((0, 60), (-5.5, 5.5), "time [µs]", "output [V]", xt=[0, 20, 40, 60], yt=[-5, 0, 5]); dt = 2e-8; v, pts = 0, list[Point]()
    for k in range(int(100e-6 / dt)):
        t = k * dt; tgt = Vp * sin(2 * pi * fq * t); v += max(-SR * dt, min(SR * dt, tgt - v))
        if t >= 40e-6 and k % 10 == 0:
            pts.append(((t - 40e-6) * 1e6, v))
    a.curve(lambda t: Vp * sin(2 * pi * fq * (t * 1e-6 + 40e-6)), 0, 60, dash=1); a.data(pts); a.hline(0, 0, .5);
    f.save("30D-05")

    f = Ckt()
    q = f.amp(126, 44, 1.2); y = q.m[1]
    f.two("R", 26, y, 88, y, "*R*_i = 1 kΩ"); f.wire(88, y, *q.m); f.wire(26, y, 26, y + 6); f.gnd(26, y + 6); f.wire(88, y, 88, 13); f.two("R", 88, 13, 160, 13, "*R*_f = 100 kΩ", -1, off=6); f.wire(160, 13, 160, 44); f.wire(*q.o, 172, 44); f.term(174, 44); f.j(88, y, 160, 44)
    yp = q.p[1]; f.wire(*q.p, 104, yp); f.two("V", 104, yp, 72, yp, "*V*_{os} = 1 mV", -1, off=12); f.wire(72, yp, 62, yp, 62, yp + 14); f.gnd(62, yp + 14); f.cur(94, y, 110, y, "*I*_B", dy=-5)
    f.text(180, 33, "output error:", 7.5, "s"); f.text(180, 47, "101 × 1 mV = 101 mV", 7.5, "s"); f.text(180, 59, "100 nA × 100 kΩ = 10 mV", 7.5, "s"); assert abs(101 * 1e-3 - .101) < 1e-12 and abs(1e-7 * 1e5 - .01) < 1e-12
    f.save("30D-06")

    f = Ckt()
    q = f.amp(92, 42); ym, yp = q.m[1], q.p[1]
    f.two("R", 14, ym, 52, ym, "*R*_1"); f.wire(52, ym, *q.m); f.two("R", 14, yp + 14, 52, yp + 14, "*R*_1", -1, off=5); f.wire(52, yp + 14, 66, yp + 14, 66, yp, *q.p); f.wire(52, ym, 52, 12); f.two("R", 52, 12, 120, 12, "*R*_2", -1, off=5); f.wire(120, 12, 120, 42); f.wire(*q.o, 128, 42); f.term(130, 42, "", "r"); f.two("R", 66, yp + 14, 66, 90 - 4, "*R*_2", 1); f.gnd(66, 86); f.j(52, ym, 120, 42, 66, yp + 14); f.term(12, ym, "", "l"); f.term(12, yp + 14, "", "l"); f.text(30, 52, "*v*_d, *v*_{cm}", 7.5, "m")
    def cm_30d_07(t: float):
        return db(2 / (4 * t))
    cm = cm_30d_07; assert abs(cm(.01) - 34) < .05 and abs(cm(.001) - 54) < .05
    a = f.axes(180, 9, 72, 63, (.0001, .01), (0, 100), "resistor tolerance", "CMRR [dB]", [(.0001, "0.01%"), (.001, "0.1%"), (.01, "1%")], [0, 40, 80], logx=True); a.curve(cm); a.dots([(.01, 34), (.001, 54)]); a.text(.0095, 20, "34 dB", "e", 7.5)
    f.save("30D-07")

    f = Ckt()

    def loop(pm: float):
        t = tan(radians(90 - pm)); k = sqrt(1 + t * t); return k, 1 / t      # T(s) = k/(s(1 + s/p)), |T(j1)| = 1
    a = f.axes(34, 7, 88, 28, (.1, 10), (-30, 30), "", "[dB]", [(.1, ""), (1, ""), (10, "")], [-20, 0, 20], logx=True); b = f.axes(34, 43, 88, 28, (.1, 10), (-180, -90), "frequency *ω*/*ω*_c", "phase", [(.1, "0.1"), (1, "1"), (10, "10")], [-180, -90], logx=True)
    for pm, d in ((60, 0), (25, 1)):
        k, p = loop(pm)
        def t_30d_08(w: float, *, k: float = k, p: float = p):
            return k / (1j * w * (1 + 1j * w / p))
        T = t_30d_08; assert abs(abs(T(1)) - 1) < 1e-9 and abs(180 + degrees(phase(T(1))) - pm) < 1e-9
        a.curve(lambda w, *, T = T: db(T(w)), dash=d); b.curve(lambda w, *, T = T: degrees(phase(T(w))) if phase(T(w)) < 0 else degrees(phase(T(w))) - 360, dash=d)
    a.hline(0, 0, .5); a.vline(1, 2); b.vline(1, 2); b.dots([(1, -120), (1, -155)]); b.text(1.25, -112, "PM 60°", "s", 7)
    c = f.axes(162, 9, 90, 63, (0, 15), (0, 1.8), "time *ω*_c*t*", "step response", [0, 5, 10, 15], [0, .5, 1, 1.5])
    for pm, d in ((60, 0), (25, 1)):
        k, p = loop(pm); r = rk(lambda t, x, *, k = k, p = p: [x[1], p * (k * (1 - x[0]) - x[1])], [0, 0], 15, 600); c.data([(t, x[0]) for t, x in r], dash=d)
    c.hline(1, 0, .5); c.text(5.2, 1.5, "25° (dashed)", "s", 7.5); c.text(6.2, .52, "60° (solid)", "s", 7.5)
    f.save("30D-08")


# ---- 30E CMOS logic and timing
def sheet_e():
    f = Ckt()
    p, n = f.mos(60, 26, "p", fy=True), f.mos(60, 62); f.term(60, 6, "*V*_{DD}", "r"); f.wire(60, 8, *p.s); f.wire(*p.d, *n.d); f.wire(*n.s, 60, 80); f.gnd(60, 80); f.wire(*p.g, 32, p.g[1], 32, n.g[1], *n.g); f.wire(18, 44, 32, 44); f.term(16, 44, "in", "b"); f.j(32, 44, 60, 44); f.wire(60, 44, 92, 44); f.two("C", 92, 44, 92, 80, "*C*_L"); f.gnd(92, 80)
    f.bend(70, 18, 84, 22, 86, 40, .7, 1, s=4); f.text(82, 20, "charge", 7, "s", ital=True); f.bend(86, 50, 84, 62, 70, 72, .7, 1, s=4)
    def p_30e_01(V: float, q: float):
        return .15 * 20e-12 * V * V * q * 1e6 * 1e3
    P = p_30e_01; assert abs(P(5, 100) - 7.5) < 1e-9 and abs(P(3.3, 100) - 3.27) < .01
    a = f.axes(166, 9, 86, 63, (0, 200), (0, 15), "clock frequency [MHz]", "power [mW]", [0, 100, 200], [0, 5, 10, 15])
    for V, d, x, y in ((5, 0, 116, 11.2), (3.3, 1, 178, 7.6), (1.8, 2, 178, 2.7)):
        a.curve(lambda q, *, V = V: P(V, q), dash=d); a.text(x, y, f"{V} V", "e", 7.5)
    f.save("30E-01")

    f = Ckt()
    Vd, Vt = 3.3, .7

    def idn(vg: float, vd: float):
        o = vg - Vt; return 0 if o <= 0 else o * vd - vd * vd / 2 if vd < o else o * o / 2

    def vtc(vi: float):
        lo, hi = 0, Vd
        for _ in range(40):
            m = (lo + hi) / 2; lo, hi = (lo, m) if idn(vi, m) * (1 + .02 * m) > idn(Vd - vi, Vd - m) * (1 + .02 * (Vd - m)) else (m, hi)
        return lo
    a = f.axes(35, 9, 66, 63, (0, 3.3), (0, 3.3), "input [V]", "output [V]", [0, 1, 2, 3], [0, 1, 2, 3]); a.data([(v, vtc(v)) for v in span(0, 3.3, 400)]); a.data([(0, 0), (3.3, 3.3)], .6, 2);
    X1, X2, w, y0, s = 134, 200, 40, 84, 22
    def y_30e_02(v: float, *, scale: float = s):
        return y0 - scale * v
    Y = y_30e_02
    f.rect(X1, Y(3.3), w, s * .9, "g"); f.rect(X1, Y(.4), w, s * .4, "g"); f.rect(X2, Y(3.3), w, s * 1.3, "g"); f.rect(X2, Y(.8), w, s * .8, "g"); f.rect(X1, Y(3.3), w, s * 3.3); f.rect(X2, Y(3.3), w, s * 3.3)
    f.text(X1 + 20, 8, "driver output", 7.5); f.text(X2 + 20, 8, "receiver input", 7.5); f.text(X1 + 20, Y(2.85) + 2.5, "high", 7.5); f.text(X2 + 20, Y(2.65) + 2.5, "high", 7.5); f.text(X1 + 20, Y(.2) + 2.5, "low", 7); f.text(X2 + 20, Y(.4) + 2.5, "low", 7.5); f.text(X2 + 20, Y(1.4) + 2.5, "undefined", 7, ital=True)
    for v1, v2, l1, l2, m in ((2.4, 2.0, "*V*_{OH} 2.4", "*V*_{IH} 2.0", "*NM*_H"), (.4, .8, "*V*_{OL} 0.4", "*V*_{IL} 0.8", "*NM*_L")):
        f.line(X1 + w, Y(v1), X2 - 2, Y(v1), .6, 1); f.line(X1 + w + 2, Y(v2), X2, Y(v2), .6, 1); f.text(X1 - 3, Y(v1) + 2.5, l1.split()[0], 7, "e"); f.text(X2 + w + 3, Y(v2) + 2.5, l2.split()[0], 7, "s"); f.arrow(188, Y(v1), 188, Y(v2), .7, both=True, s=3)
    f.text(187, Y(2.75), "*NM*_H", 7); f.text(187, Y(.95), "*NM*_L", 7)
    f.save("30E-02")

    f = Ckt()
    f.two("V", 16, 24, 16, 72, "*V*_{DD}", 1); f.two("SW", 16, 24, 46, 24); f.two("R", 46, 24, 84, 24, "*R*_{on} = 100 Ω"); f.two("C", 84, 24, 84, 72, "*C*_L", 1); f.wire(16, 72, 84, 72); f.text(50, 87, "output stage as a resistor", 7, ital=True)
    a = f.axes(158, 9, 94, 63, (0, 12), (0, 1), "time [ns]", "output/*V*_{DD}", [0, 4, 8, 12], [0, .5, 1])
    for tau, d in ((2, 0), (4, 1)):
        a.curve(lambda t, *, tau = tau: 1 - exp(-t / tau), dash=d); a.dots([(tau * log(2), .5)])
    a.hline(.5, 2); a.text(11.8, .3, "20 pF: *t*_{pd} = 1.4 ns", "e", 7); a.text(11.8, .12, "40 pF: *t*_{pd} = 2.8 ns", "e", 7)
    assert abs(2 * log(2) - 1.386) < .001 and abs(log(9) - 2.197) < .001
    f.save("30E-03")

    f = Ckt()
    f.rect(12, 22, 38, 42, "w"); f.text(18, 36, "D", 8, "s"); f.text(44, 36, "Q", 8, "e"); f.poly([(12, 50), (19, 54), (12, 58)], .9); f.wire(2, 33, 12, 33); f.wire(2, 54, 12, 54); f.wire(50, 33, 60, 33); f.text(31, 78, "D flip-flop", 7.5)
    x0_value_2, xe = 92, 166
    f.rect(xe - 26, 34, 26, 22, "g", 0); f.rect(xe, 34, 14, 22, "gg", 0)
    f.text(x0_value_2 - 5, 21, "CLK", 7.5, "e"); f.text(x0_value_2 - 5, 47, "D", 7.5, "e"); f.text(x0_value_2 - 5, 73, "Q", 7.5, "e")
    f.wire(x0_value_2, 25, xe - 3, 25, xe + 3, 13, xe + 40, 13, xe + 46, 25, 252, 25, w=1.2)
    for a1, b1, y in ((x0_value_2, xe - 36, 44), (xe - 36, xe + 26, 44), (xe + 26, 252, 44)):
        l_value, r_value = a1 + (4 if a1 > x0_value_2 else 0), b1 - (4 if b1 < 252 else 0); pts = ([(a1, y)] if a1 > x0_value_2 else []) + [(l_value, y - 6), (r_value, y - 6)] + ([(b1, y)] if b1 < 252 else []); f.poly(pts, 1.1); f.poly([(x, 2 * y - v) for x, v in pts], 1.1)
    f.text(xe - 3, 47, "valid data", 7.5)
    xq = xe + 34
    for a1, b1, y in ((x0_value_2, xq, 70), (xq, 252, 70)):
        l_value, r_value = a1 + (4 if a1 > x0_value_2 else 0), b1 - (4 if b1 < 252 else 0); pts = ([(a1, y)] if a1 > x0_value_2 else []) + [(l_value, y - 6), (r_value, y - 6)] + ([(b1, y)] if b1 < 252 else []); f.poly(pts, 1.1); f.poly([(x, 2 * y - v) for x, v in pts], 1.1)
    f.text((x0_value_2 + xq) / 2, 73, "old", 7.5); f.text((xq + 252) / 2, 73, "new", 7.5); f.line(xe, 8, xe, 37, .6, 2); f.line(xe, 51, xe, 90, .6, 2); f.text(xe - 13, 33, "*t*_{setup}", 7); f.text(xe + 9, 33, "*t*_{hold}", 7, "m"); f.arrow(xe, 84, xq, 84, .7, both=True, s=4); f.text(xq + 4, 87, "*t*_{CQ}", 7.5, "s")
    f.save("30E-04")

    f = Ckt(WIDE)
    def ff(x: float, s: str):
        f.rect(x, 18, 32, 40, "w"); f.text(x + 5, 32, "D", 7.5, "s"); f.text(x + 27, 32, "Q", 7.5, "e"); f.poly([(x, 46), (x + 6, 50), (x, 54)], .9); f.text(x + 16, 13, s, 7.5)
    ff(26, "launch"); ff(184, "capture"); f.wire(12, 29, 26, 29); f.wire(58, 29, 88, 29); f.path("M100 14Q84 14 88 27Q78 38 94 42Q102 52 120 46Q140 52 144 40Q158 32 144 22Q138 10 122 14Q110 6 100 14Z", .9, 0, "l"); f.text(118, 27, "logic and", 7.5); f.text(118, 36, "wiring", 7.5); f.wire(149, 29, 184, 29); f.wire(216, 29, 230, 29)
    f.wire(12, 82, 176, 82, 176, 50, 184, 50); f.wire(20, 82, 20, 50, 26, 50); f.j(20, 82); f.box(84, 74, 54, 16, "clock skew", "w", 7.5); f.text(14, 95, "CLK", 7.5); f.arrow(60, 38, 82, 38, .6, s=4); f.text(70, 49, "*t*_{CQ}", 7.5); f.text(118, 63, "*t*_{comb}", 7.5)
    assert 1 + 5 + 1.5 + .5 == 8 and abs(1 - .4 - .6) < 1e-12
    x0_value_2, s = 296, 21                       # 21 points per nanosecond
    def x_30e_05(t: float, *, scale: float = s):
        return x0_value_2 + scale * t
    X = x_30e_05
    f.text(x0_value_2 - 6, 16, "CLK", 7.5, "e"); f.wire(X(-.2), 20, X(-.08), 20, X(.08), 8, X(3.92), 8, X(4.08), 20, X(7.92), 20, X(8.08), 8, X(10.6), 8, w=1.2); f.line(X(0), 4, X(0), 106, .6, 2); f.line(X(8), 4, X(8), 106, .6, 2); f.text(X(4), 30, "*T*_{clk} = 8 ns", 7.5); f.arrow(X(0), 34, X(8), 34, .6, both=True, s=4)
    f.text(x0_value_2 - 6, 52, "setup", 7.5, "e")
    for t, d, l, c in ((0, 1, "*t*_{CQ} 1", "w"), (1, 5, "*t*_{comb,max} 5", "l"), (6, 1.5, "*t*_{setup} 1.5", "g"), (7.5, .5, "", "gg")):
        f.box(X(t), 42, s * d, 15, l, c, 7, .8)
    f.text(X(8) + 4, 52, "*t*_{unc} 0.5", 7, "s"); f.text(x0_value_2 - 6, 80, "hold", 7.5, "e"); f.rect(X(0), 70, s * 1, 15, "gg", .8); f.text(X(1) + 5, 80, "*t*_{hold} + *t*_{skew} = 1", 7.5, "s"); f.rect(X(0), 88, s * .4, 13, "w", .8); f.rect(X(.4), 88, s * .8, 13, "l", .8); f.text(X(1.2) + 5, 97, "*t*_{CQ,min} 0.4 + *t*_{comb,min} 0.8 > 1", 7.5, "s")
    f.save("30E-05")

    f = Ckt()
    for x, s in ((40, "FF 1"), (84, "FF 2")):
        f.rect(x, 26, 24, 34, "w"); f.poly([(x, 48), (x + 5, 52), (x, 56)], .9); f.text(x + 5, 38, "D", 7, "s"); f.text(x + 20, 38, "Q", 7, "e")
    f.wire(18, 35, 40, 35); f.wire(64, 35, 84, 35); f.wire(108, 35, 122, 35); f.wire(18, 78, 78, 78, 78, 52, 84, 52); f.wire(34, 78, 34, 52, 40, 52); f.j(34, 78); f.text(16, 30, "async.", 7, "s"); f.text(24, 88, "CLK of receiver", 7.5, "s"); f.bend(74, 14, 74, 22, 74, 32, .7, s=4); f.text(74, 11, "may be metastable", 7, ital=True); f.text(118, 30, "safe", 7, ital=True)
    def m_30e_06(t: float):
        return exp(t * 1e-9 / 50e-12) / (100e-12 * 100e6 * 1e6) / 3.156e7
    m = m_30e_06; assert 1.5e-3 < m(1) < 1.6e-3 and 7e5 < m(2) < 8e5
    a = f.axes(176, 9, 76, 63, (.5, 2.5), (1e-6, 1e10), "resolution time [ns]", "MTBF [years]", [.5, 1, 1.5, 2, 2.5], [(1e-6, "10^{−6}"), (1, "1"), (1e6, "10^6")], logy=True); a.curve(m); a.dots([(1, m(1)), (2, m(2))])
    f.save("30E-06")

    f = Ckt()
    import random
    rng = random.Random(11); nz = [rng.gauss(0, 1) for _ in range(400)]; T = 200
    vin = [1.55 - 1.25 * cos(2 * pi * k / T) + .2 * (nz[k] + .6 * nz[k + 1]) for k in range(T + 1)]
    a = f.axes(34, 6, 112, 46, (0, T), (0, 3.3), "", "input [V]", [], [0, 1.2, 2, 3.3]); a.data(list(enumerate(vin)), .9); a.hline(2.0); a.hline(1.2); f.text(149, a.Y(2) + 2.5, "*V*_{T+}", 7.5, "s"); f.text(149, a.Y(1.2) + 2.5, "*V*_{T−}", 7.5, "s")
    def out(hi: float, lo: float):
        q, r = 0, list[tuple[int, int]]()
        for k, v in enumerate(vin):
            nq = 1 if v > hi else 0 if v < lo else q
            if nq != q: r += [(k, q), (k, nq)]
            q = nq
        return [(0, 0)] + r + [(T, q)]
    one, two = out(1.6, 1.6), out(2, 1.2); assert len(one) > len(two) == 6
    for y, pts, s in ((58, one, "single threshold"), (76, two, "with hysteresis")):
        f.poly([(34 + 112 * t / T, y + 10 - 10 * v) for t, v in pts], 1); f.text(150, y + 8, s, 7, "s")
    b = f.axes(206, 6, 46, 40, (0, 3.3), (-.1, 1.15), "", "", [(1.2, "1.2"), (2, "2.0")], []); b.data([(0, 0), (2, 0), (2, 1), (3.3, 1)], 1.2); b.data([(1.2, 0), (1.2, 1), (2, 1)], 1.2); f.head(b.X(2), b.Y(.45), b.X(2), b.Y(.62), 4.5); f.head(b.X(1.2), b.Y(.6), b.X(1.2), b.Y(.42), 4.5); f.text(200, 28, "out", 7, "e")
    f.save("30E-07")


# ---- 30F Power devices and protection
def sheet_f():
    f = Ckt()
    Vz, R = 5.1, 390; hi = (16 - Vz) / R; lo = (9 - Vz) / R; assert abs(lo - .010) < 1e-6 and abs(hi - .02795) < 1e-4 and abs(hi * Vz - .1425) < .001 and abs(hi * hi * R - .305) < .001
    f.term(14, 22, "9–16 V", "t"); f.two("R", 16, 22, 62, 22, "390 Ω"); f.wire(62, 22, 116, 22); f.two("Z", 62, 72, 62, 22, "5.1 V", 1, off=9) ; f.two("R", 104, 22, 104, 72, "load\n5 mA", 1); f.gnd(62, 72); f.gnd(104, 72); f.term(118, 22, "*V*_Z", "t"); f.j(62, 22, 104, 22); f.cur(62, 27, 62, 37, "*I*_Z", dx=-5, dy=3, a="e")
    a = f.axes(182, 9, 70, 63, (0, 6), (0, 30), "reverse voltage [V]", "*I*_Z [mA]", [0, 2, 4, 6], [0, 10, 20, 30])
    def iz(v: float):
        return 1e3 * max(0, (v - 5.0) / 10) + .02 * exp(1.15 * v) * .3
    a.curve(iz, count=300)
    a.text(4.7, 23, "used range:\n5 to 28 mA", "e", 7); a.hline(5, 2, .7, 3.3, 5.4); a.hline(28, 2, .7, 3.3, 5.6)
    f.save("30F-01")

    f = Ckt()
    f.term(10, 22, "*V*_{bat}", "t"); f.two("F", 12, 22, 44, 22); f.wire(44, 22, 82, 22); f.two("TVS", 56, 22, 56, 70); f.gnd(56, 70); f.box(82, 14, 32, 30, "ECU", "w", 7.5); f.wire(98, 44, 98, 70); f.gnd(98, 70); f.j(56, 22); assert abs(600 / 38.9 - 15.4) < .03
    a = f.axes(156, 9, 96, 63, (0, 45), (0, 18), "voltage [V]", "current [A]", [0, 10, 20, 30, 40], [0, 5, 10, 15]); a.data([(0, 0), (26.7, 0), (28, .2), (38.9, 15.4), (40.3, 17.4)]); a.vline(24, 1); a.dots([(38.9, 15.4)]); a.text(23, 8, "stand-off\n*V*_{RWM} = 24", "e", 7); a.text(37.4, 15.8, "*V*_C = 38.9", "e", 7); a.text(33.5, 1.2, "*V*_{BR} ≈ 28", "s", 7)
    f.save("30F-02")

    f = Ckt()
    def vf(i: float, IS: float, n: float, r: float): return n * VT * log(i / IS + 1) + i * r
    a = f.axes(34, 9, 88, 63, (0, 1.2), (0, 10), "forward voltage [V]", "current [A]", [0, .4, .8, 1.2], [0, 5, 10])
    for IS, n_, r, d in ((2e-5, 1.05, .012, 0), (3e-10, 1.6, .012, 1)):
        a.data([(vf(i, IS, n_, r), i) for i in span(0, 10, 200)], dash=d)
    a.text(.47, 6.6, "Schottky", "s", 7.5); a.text(.9, 3, "pn", "e", 7.5)
    x_value_2, y_value = f.trace(160, 12, 90, 58, [(0, 1), (3, 1), (5.4, -.75), (6.2, -.1), (7, 0), (10, 0)], (0, 10), (-.9, 1.2), dash=1); f.poly([(x_value_2(4.37), y_value(0)), (x_value_2(5.4), y_value(-.75)), (x_value_2(6.2), y_value(-.1)), (x_value_2(7), y_value(0))], 0, 0, "g", True); f.poly([(x_value_2(t), y_value(v)) for t, v in ((0, 1), (3, 1), (5.4, -.75), (6.2, -.1), (7, 0), (10, 0))], 1.2, 1); f.poly([(x_value_2(t), y_value(v)) for t, v in ((0, 1.0), (3, 1.0), (4.37, 0), (4.6, -.12), (4.8, 0), (10, 0))], 1.2); f.arrow(x_value_2(0), y_value(0), x_value_2(10) + 6, y_value(0), .6, s=4); f.text(x_value_2(6.3), y_value(-.62), "*Q*_{rr}", 7.5, "s"); f.text(x_value_2(5.0), y_value(.55), "turn-off current", 7.5, "s"); f.text(157, 16, "*i*", 7.5, "e")
    f.text(206, 86, "recovery only in the pn diode", 7, ital=True)
    f.save("30F-03")

    f = Ckt()
    a = f.axes(34, 9, 104, 63, (0, 50), (0, 3), "current [A]", "voltage drop [V]", [0, 25, 50], [0, 1, 2, 3]); a.curve(lambda i: 1.0 + .02 * i if i > .3 else 1.0 * (i / .3) ** .2); a.curve(lambda i: .06 * i, dash=1); a.dots([(25, 1.5)]); a.text(33, 1.15, "IGBT", "s", 7.5); a.text(36, 2.55, "MOSFET 60 mΩ", "e", 7.5); assert abs(1 + .02 * 25 - .06 * 25) < 1e-12
    x_value_2, y_value = f.trace(178, 12, 70, 54, [(0, 0), (2.6, 0), (3.6, 1), (10, 1)], (0, 10), (0, 1.15), dash=2); tail = [(0, .85), (3.5, .85), (4.1, .28)] + [(4.1 + t, .28 * exp(-t / 1.6)) for t in span(0, 5.9, 40)]; f.poly([(x_value_2(4.1), y_value(0))] + [(x_value_2(t), y_value(v)) for t, v in tail[2:]] + [(x_value_2(10), y_value(0))], 0, 0, "g", True); f.poly([(x_value_2(t), y_value(v)) for t, v in tail], 1.2); f.text(x_value_2(7), y_value(.42), "tail current", 7.5, "m"); f.text(x_value_2(1.2), y_value(.93), "*i*_C", 7.5); f.text(x_value_2(6), y_value(1) - 4, "*v*_{CE}", 7.5); f.text(213, 80, "turn-off", 7.5, ital=True)
    f.save("30F-04")

    f = Ckt()
    def lim(V: float, e: float, mu: float, Ec: float):
        return 4 * V * V / (e * 8.854e-14 * mu * (Ec * 1e6) ** 3) * 1e3
    a = f.axes(40, 9, 110, 63, (100, 1e4), (1e-3, 1e5), "blocking voltage [V]", "", [(100, "100"), (1e3, "1 k"), (1e4, "10 k")], [(1e-3, "10^{−3}"), (.1, "0.1"), (10, "10"), (1e3, "10^3"), (1e5, "10^5")], logx=True, logy=True); f.text(14, 40.5, "*R*_{on}*A* [mΩ·cm²]", 7.5, rot=-90)
    for (e, mu, Ec), d in (((11.7, 1350, .3), 0), ((9.7, 950, 2.8), 1), ((9.0, 1200, 3.3), 2)):
        a.curve(lambda V, *, Ec = Ec, e = e, mu = mu: lim(V, e, mu, Ec), dash=d)
    a.text(500, 900, "Si", "e", 7.5); a.text(1000, .012, "SiC, GaN", "s", 7.5); assert 90 < lim(1000, 11.7, 1350, .3) < 120 and 400 < lim(1000, 11.7, 1350, .3) / lim(1000, 9.7, 950, 2.8) < 520
    for i, row in enumerate((("", "Si", "4H-SiC", "GaN"), ("gap [eV]", "1.1", "3.3", "3.4"), ("*E*_c [MV/cm]", "0.3", "2.8", "3.3"), ("*λ* [W/(m·K)]", "150", "370", "≈ 200"))):
        for x, s, an in zip((160, 212, 231, 253), row, "smmm"):
            f.text(x, 22 + 15 * i, s, 6.6, an)
    f.line(160, 26.5, 260, 26.5, .6)
    f.save("30F-05")

    f = Ckt()
    f.rect(8, 38, 112, 10, "g"); f.rect(8, 48, 112, 18, "l"); f.rect(8, 66, 112, 16, "w"); f.text(64, 45.6, "AlGaN", 7); f.text(64, 61, "GaN", 7.5); f.text(64, 77, "silicon substrate", 7.5); f.line(8, 49.6, 120, 49.6, 1.6, 1)
    for x, w, s in ((12, 16, "S"), (40, 14, "G"), (100, 16, "D")):
        f.rect(x, 28 if s != "G" else 30, w, 20 if s != "G" else 8, "gg"); f.wire(x + w / 2, 28 if s != "G" else 30, x + w / 2, 18); f.text(x + w / 2, 14, s, 8)
    f.text(64, 91, "dashed: channel of free electrons", 7, ital=True)
    def co_30f_06(v: float):
        return 450 / (1 + v / 25) ** .9 + 55
    Co = co_30f_06
    def e_30f_06(V: float):
        return sum(v * Co(v) for v in [(k + .5) * V / 400 for k in range(400)]) * V / 400 * 1e-12 * 1e6
    E = e_30f_06
    a = f.axes(166, 9, 86, 63, (0, 400), (0, 12), "drain voltage [V]", "energy [µJ]", [0, 200, 400], [0, 5, 10]); a.curve(E, count=60); a.text(210, 5.6, "*E*_{oss}", "e", 7.5); assert abs(5e-9 * 5 * 1e6 - .025) < 1e-12
    f.save("30F-06")

    f = Ckt()
    q = f.mos(92, 48); f.box(6, q.g[1] - 8, 24, 16, "driver", "w", 7); f.two("R", 30, q.g[1], 66, q.g[1], "*R*_g", -1); f.wire(66, q.g[1], *q.g); f.wire(*q.d, 92, 12); f.wire(*q.s, 92, 78); f.gnd(92, 78)
    f.wire(66, q.g[1], 66, 26); f.two("C", 66, 26, 92, 26, "*C*_{GD}"); f.wire(66, q.g[1], 66, 70); f.two("C", 66, 70, 92, 70, "*C*_{GS}", -1); f.j(66, q.g[1], 92, 26, 92, 70); f.text(98, 14, "D", 7.5); f.arrow(38, 44, 56, 44, .7, s=4); f.text(47, 40, "*I*_g", 7.5)
    X0, W = 134, 114
    vg = [(0, 0), (2, 2), (3, 4), (5.5, 4), (9, 12), (10, 12)]; x_value_2, y_value = f.trace(X0, 8, W, 40, vg, (0, 10), (0, 13)); f.text(X0 - 4, 30, "*v*_{GS}", 7.5, "e"); f.text(x_value_2(4.25), y_value(4) - 4, "plateau", 7); f.line(x_value_2(3), 8, x_value_2(3), 86, .5, 2); f.line(x_value_2(5.5), 8, x_value_2(5.5), 86, .5, 2); f.line(x_value_2(2), 28, x_value_2(2), 86, .5, 2)
    x_value_2, y_value = f.trace(X0, 56, W, 28, [(0, 1), (3, 1), (5.5, .05), (10, .03)], (0, 10), (0, 1.15)); f.poly([(x_value_2(t), y_value(v)) for t, v in ((0, 0), (2, 0), (3, .75), (10, .75))], 1.2, 1); f.text(X0 - 4, 66, "*v*_{DS}", 7.5, "e"); f.text(x_value_2(8), y_value(.75) - 3, "*i*_D", 7.5); f.text(x_value_2(4.25), 91.5, "*Q*_{GD}", 7.5); assert (12 - 4) / 8 == 1 and 10e-9 / 1 == 10e-9
    f.save("30F-07")

    f = Ckt()
    a = f.graph((.1, 200), (.1, 500), "drain–source voltage [V]", "current [A]", [.1, 1, 10, 100], [.1, 1, 10, 100], logx=True, logy=True); Ron, Im, Vm = .01, 200, 100
    for P, s, d in ((200, "DC", 0), (750, "1 ms", 1), (2500, "100 µs", 2)):
        def cur_30f_08(v: float, *, P: float = P):
            return min(v / Ron, Im, P / v)
        cur = cur_30f_08; a.data([(v, cur(v)) for v in [.1 * 1000 ** (k / 300) for k in range(301)]] + [(Vm, .1)], 1.3, d)
    a.text(.55, 25, "limit by *R*_{DS(on)}", "s", 7.5); a.text(2.2, 280, "peak current", "s", 7.5); a.text(21, 4.2, "DC: 200 W", "e", 7.5); a.text(108, 1.2, "max.\n*V*_{DS}", "s", 7); a.text(44, 125, "100 µs", "s", 7.5); a.text(20, 11.5, "1 ms", "s", 7)
    assert abs(150 / .75 - 200) < 1e-9 and abs(150 / .2 - 750) < 1e-9
    f.save("30F-08")


# ---- 30G Real capacitors
def sheet_g():
    f = Ckt()
    f.rect(10, 24, 86, 40, "l"); f.rect(4, 24, 8, 40, "gg"); f.rect(94, 24, 8, 40, "gg")
    for i in range(6):
        y = 30 + 5.6 * i; f.line(12 if i % 2 else 22, y, 84 if i % 2 else 94, y, 1.6)
    f.text(53, 17, "ceramic capacitor, cut open", 7.5); f.text(53, 77, "many plates in parallel", 7, ital=True)
    y = 34; f.term(124, y); f.two("R", 126, y, 162, y, "ESR"); f.two("L", 162, y, 204, y, "ESL"); f.wire(204, y, 212, y); f.two("C", 212, y, 242, y, "*C*"); f.wire(212, y, 212, 60); f.two("R", 212, 60, 242, 60, "*R*_{leak}", -1); f.wire(242, 60, 242, y); f.wire(242, y, 252, y); f.term(254, y); f.j(212, y, 242, y); f.text(166, 60, "ESR 5–50 mΩ\nESL 0.5–2 nH", 7.5)
    f.save("30G-01")

    f = Ckt()
    def zc_30g_02(q: float, C: float, R: float, L: float):
        return R + 1j * (2 * pi * q * L - 1 / (2 * pi * q * C))
    zc = zc_30g_02; assert abs(1 / (2 * pi * sqrt(1e-9 * 1e-6)) - 5.03e6) < 1e4
    a = f.graph((1e4, 1e9), (.001, 100), "frequency [Hz]", "|*Z*| [Ω]", [(1e4, "10 k"), (1e5, "100 k"), (1e6, "1 M"), (1e7, "10 M"), (1e8, "100 M"), (1e9, "1 G")], [(.001, "0.001"), (.01, "0.01"), (.1, "0.1"), (1, "1"), (10, "10"), (100, "100")], logx=True, logy=True)
    for C, R, d in ((10e-6, .005, 1), (1e-6, .03, 0), (1e-7, .02, 2)):
        a.curve(lambda q, *, C = C, R = R: abs(zc(q, C, R, 1e-9)), dash=d, count=400)
    a.dots([(5.03e6, .03)]); a.text(1.25e4, .06, "10 µF", "s", 7.5); a.text(6e4, 5, "1 µF", "s", 7.5); a.text(3.4e5, 9, "100 nF", "s", 7.5); a.text(8e6, .005, "1 µF: self-resonance at 5 MHz", "s", 7.5); a.text(1.3e8, 6, "all: 1 nH", "e", 7.5)
    f.save("30G-02")

    f = Ckt()
    ox, oy = 48, 14
    f.arrow(ox, oy, ox + 60, oy, 1); f.text(ox + 58, oy - 5, "*I*", 8); f.arrow(ox, oy, ox, oy + 68, 1.2); f.text(ox - 5, oy + 60, "1/(*ωC*)", 7.5, "e"); f.arrow(ox, oy + 68, ox + 20, oy + 68, 1.2); f.text(ox + 24, oy + 71, "ESR", 7.5, "s"); f.arrow(ox, oy, ox + 20, oy + 68, 1.2, 1); f.text(ox + 20, oy + 40, "*Z*", 8, "s"); f.arc(ox, oy, 34, -90, -73.6, .7); f.text(ox + 5, oy + 46, "*δ*", 8)
    a = f.axes(166, 9, 86, 63, (0, 4), (0, .5), "ripple current [A rms]", "heat [W]", [0, 1, 2, 3, 4], [0, .25, .5]); assert abs(4 * .03 - .12) < 1e-12
    for r, d in ((10, 1), (30, 0), (100, 2)):
        a.curve(lambda i, *, r = r: i * i * r / 1e3, dash=d)
    a.dots([(2, .12)]); a.text(1.55, .30, "100 mΩ", "e", 7); a.text(3.45, .43, "30 mΩ", "e", 7); a.text(3.9, .05, "10 mΩ", "e", 7)
    f.save("30G-03")

    f = Ckt()
    a = f.graph((0, 1), (0, 1.2), "DC voltage/rated voltage", "*C*/*C*(0)", [0, .25, .5, .75, 1], [0, .5, 1])
    for v1, d in ((1.15, 0), (.42, 1)):
        a.curve(lambda v, *, v1 = v1: 1 / (1 + (v / v1) ** 1.8), dash=d)
    a.curve(lambda v: 1, dash=2); a.text(.99, 1.06, "C0G (class 1)", "e", 7.5); a.text(.7, .76, "X7R, large case", "s", 7.5); a.text(.55, .42, "X5R, small case, high *C*", "s", 7.5)
    f.save("30G-04")

    f = Ckt()
    a = f.axes(34, 9, 104, 63, (-75, 150), (-90, 30), "temperature [°C]", "Δ*C* [%]", [-55, 25, 85, 125], [-80, -40, 0])
    f.rect(a.X(-30), a.Y(22), a.X(85) - a.X(-30), a.Y(-82) - a.Y(22), "l", .8, 2); f.rect(a.X(-55), a.Y(15), a.X(125) - a.X(-55), a.Y(-15) - a.Y(15), "g", .9); f.line(a.X(-55), a.Y(0), a.X(125), a.Y(0), 1.6); f.text(a.X(35), a.Y(-11), "X7R: ±15%", 7); f.text(a.X(28), a.Y(-55), "Y5V", 7.5)
    b = f.axes(180, 9, 72, 63, (1, 1e5), (.84, 1.02), "hours since heating", "*C*/*C*_{ref}", [(1, "1"), (100, "100"), (1e4, "10^4")], [.85, .9, .95, 1], logx=True); b.curve(lambda t: 1 - .025 * log10(t)); b.text(8, .885, "−2.5% per\ndecade", "s", 7); assert abs(1 - .025 * 4 - .9) < 1e-12
    f.save("30G-05")

    f = Ckt()
    def life(T: float, L0: float = 2000, T0: float = 105):
        return L0 * 2 ** ((T0 - T) / 10)
    assert life(85) == 8000 and life(65) == 32000
    a = f.axes(98, 9, 154, 63, (45, 105), (1e3, 3e5), "hot-spot temperature [°C]", "life [h]", [45, 65, 85, 105], [(1e3, "1000"), (1e4, "10^4"), (1e5, "10^5")], logy=True); a.curve(life); a.curve(lambda T: life(T, 5000), dash=1); a.dots([(105, 2000), (85, 8000), (65, 32000)]); a.text(84, 4300, "2000 h type", "e", 7.5); a.text(72, 82000, "5000 h type (dashed)", "s", 7.5); a.hline(8760 * 5, 2, .6); a.text(46, 26000, "5 years", "s", 7)
    f.rect(18, 24, 34, 46, "w"); f.ellipse(35, 24, 17, 5, "l"); f.line(28, 22, 42, 26, .7); f.line(28, 26, 42, 22, .7); f.rect(18, 26, 7, 44, "gg", 0); f.text(38, 52, "Al", 8); f.wire(28, 70, 28, 80); f.wire(42, 70, 42, 80); f.text(35, 90, "vent on top", 7, ital=True)
    f.save("30G-06")

    f = Ckt()
    f.two("C", 34, 20, 34, 70, "*C*", -1); f.two("R", 62, 20, 62, 70, "", 1); f.wire(34, 20, 62, 20); f.two("SW", 62, 20, 100, 20); f.two("R", 100, 20, 100, 70, "*R*_{dis}", 1); f.wire(34, 70, 100, 70); f.j(62, 20, 62, 70); f.text(69, 41, "*R*_{leak}", 7.5, "s"); f.text(66, 86, "active or passive discharge", 7, ital=True)
    t60 = 10 * log(400 / 60); assert abs(t60 - 19) < .05
    a = f.axes(166, 9, 86, 63, (0, 40), (0, 400), "time [s]", "voltage [V]", [0, 10, 20, 30, 40], [0, 200, 400]); a.curve(lambda t: 400 * exp(-t / 10)); a.hline(60, 1); a.dots([(t60, 60)]); a.text(20, 90, "60 V after 19 s", "s", 7.5)
    f.save("30G-07")

    f = Ckt()
    f.text(12, 10, "800 V", 7.5, "s"); f.wire(38, 14, 80, 14); f.j(38, 14)
    for y in (14, 44):
        f.two("Cp", 38, y, 38, y + 30, "", -1); f.two("R", 80, y, 80, y + 30, "*R*", 1)
    f.wire(38, 44, 80, 44); f.wire(38, 74, 80, 74); f.j(38, 44, 80, 44, 38, 74, 80, 14, 80, 74); f.gnd(38, 74); f.text(27, 31, "*C*_1", 7.5, "e"); f.text(27, 61, "*C*_2", 7.5, "e"); f.text(100, 40, "balancing", 7, "s", ital=True); f.text(100, 49, "resistors", 7, "s", ital=True)
    a = f.axes(176, 9, 76, 63, (0, 100), (0, 5), "voltage [V]", "energy [J]", [0, 50, 100], [0, 1.25, 5]); a.fill([(v, .5e-3 * v * v) for v in span(0, 50, 30)]); a.curve(lambda v: .5e-3 * v * v); a.dots([(50, 1.25), (100, 5)]); a.text(10, 3.6, "1000 µF", "s", 7.5); assert abs(.5e-3 * 2500 - 1.25) < 1e-12
    f.save("30G-08")


# ---- 30H Real inductors and resistors
def sheet_h():
    f = Ckt()
    def lam(i: float):
        return 1.0 * i + 9.0 * 7 * tanh(i / 7)          # µVs, 10 µH at small current
    def d_30h_01(i: float):
        return 1.0 + 9.0 / math_cosh2(i / 7)
    d = d_30h_01
    a = f.axes(34, 9, 92, 63, (0, 20), (0, 100), "current [A]", "flux linkage [µVs]", [0, 10, 20], [0, 50, 100]); a.curve(lam); i0 = 10; a.data([(0, 0), (i0, lam(i0))], .8, 2); a.data([(i0 - 5, lam(i0) - 5 * d(i0)), (i0 + 6, lam(i0) + 6 * d(i0))], .8, 1); a.dots([(i0, lam(i0))]); a.text(6.8, 25, "*λ*/*i* (dotted)", "s", 7.5); a.text(10.2, 45, "slope = *L*_{diff}", "s", 7.5); assert abs(d(0) - 10) < 1e-9 and 2.8 < d(10) < 2.9
    f.text(200, 14, "constant *L*: voltage makes a ramp", 7, ital=True);
    x_value_3, y_value_2 = f.trace(160, 22, 86, 24, [(0, 1), (1, 1), (1, -1), (2, -1), (2, 1), (3, 1), (3, -1), (3.6, -1)], (0, 3.6), (-1.15, 1.15), "*v*"); x_value_3, y_value_2 = f.trace(160, 58, 86, 24, [(0, .4), (1, 1), (2, .4), (3, 1), (3.6, .64)], (0, 3.6), (0, 1.1), "*i*")
    f.save("30H-01")

    f = Ckt()
    a = f.axes(34, 9, 92, 63, (0, 20), (0, 1.1), "current [A]", "*L*/*L*(0)", [0, 5, 10, 15, 20], [0, .5, 1])
    def soft(i: float):
        return 1 / (1 + (i / 18) ** 1.8)
    def hard(i: float):
        return .12 + .88 / (1 + exp((i - 12) / .8))
    a.curve(hard); a.curve(soft, dash=1); a.hline(.8, 2); isat = next(i for i in span(0, 20, 2000) if hard(i) < .8); a.vline(isat, 2, .7, 0, .8); a.text(isat - .4, .08, "*I*_{sat}", "e", 7.5); a.text(12.3, .93, "powder", "s", 7.5); a.text(14, .22, "ferrite", "s", 7.5)

    def ripple(offs: float, L0: float =1.0, T: float =3.4):
        i, pts, dt = offs, list[Point](), .001
        for k in range(int(T / dt)):
            t = k * dt; i += (4.2 if t % 1 < .5 else -4.2) / (hard(i) if offs > 9 else 1) * dt; pts.append((t, i))
        return pts
    x_value_3, y_value_2 = f.trace(170, 12, 70, 62, ripple(6), (0, 3.4), (0, 19), "*i*_L"); f.poly([(x_value_3(t), y_value_2(v)) for t, v in ripple(10.4)], 1.2, 1); f.line(x_value_3(0), y_value_2(isat), x_value_3(3.4), y_value_2(isat), .7, 2); f.text(x_value_3(3.4) + 3, y_value_2(isat) + 2.5, "*I*_{sat}", 7, "s"); f.text(x_value_3(1.7), y_value_2(3), "normal ripple", 7); f.text(209, 87, "above *I*_{sat} the current runs away", 7, ital=True)
    f.save("30H-02")

    f = Ckt()
    for r in range(3):
        for c in range(4):
            x, y = 26 + 21 * c, 22 + 21 * r; f.circle(x, y, 8.6, "w"); f.path(f"M{x - 8.6} {y}A8.6 8.6 0 0 1 {x} {y - 8.6}A13 13 0 0 0 {x} {y + 8.6}A8.6 8.6 0 0 1 {x - 8.6} {y}Z", 0, 0, "gg"); f.circle(x, y, 8.6, None)
    f.text(58, 88, "winding: current pushed to one side", 7, ital=True); f.rect(4, 8, 6, 72, "l")
    a = f.axes(166, 9, 86, 63, (-40, 140), (.6, 1.6), "winding temperature [°C]", "*R*/*R*_{20}", [-40, 20, 80, 140], [.75, 1, 1.25, 1.5])
    def cu(T: float):
        return 1 + .00393 * (T - 20)
    a.curve(cu); a.dots([(20, 1), (100, cu(100))]); a.text(92, 1.38, "100 °C: +31%", "e", 7.5); assert abs(cu(100) - 1.314) < .001
    f.save("30H-03")

    f = Ckt()
    def pv(q: float, B: float):
        return 375 * (q / 1e5) ** 1.5 * (B / 200) ** 2.6
    a = f.axes(134, 9, 118, 63, (20, 400), (1, 3000), "peak flux density [mT]", "loss [kW/m³]", [(25, "25"), (50, "50"), (100, "100"), (200, "200"), (400, "400")], [(1, "1"), (10, "10"), (100, "100"), (1000, "1000")], logx=True, logy=True)
    for q, dd, s, x, y in ((1e5, 0, "100 kHz", 150, 40), (3e5, 1, "300 kHz", 60, 260)):
        a.curve(lambda B, *, q = q: min(1e9, pv(q, B)), dash=dd); a.text(x, y, s, "s" if q < 2e5 else "e", 7.5)
    ox, oy = 48, 42
    f.arrow(ox - 40, oy, ox + 42, oy, .6, s=4); f.arrow(ox, oy + 36, ox, oy - 36, .6, s=4); f.text(ox + 40, oy + 9, "*H*", 8); f.text(ox + 5, oy - 32, "*B*", 8, "s")
    for s, g in ((1, "l"), (.5, "gg")):
        up = [(h, tanh(2.2 * (h - .18)) + .0 + (tanh(2.2 * 1.18) - tanh(2.2 * .82)) / 2) for h in span(-1, 1, 40)]; f.poly([(ox + 34 * s * h, oy - 30 * s * b) for h, b in up] + [(ox - 34 * s * h, oy + 30 * s * b) for h, b in up], 1, 0, g, True)
    f.line(ox - 36, oy, ox + 36, oy, .5); f.line(ox, oy - 30, ox, oy + 30, .5); f.text(ox, 90, "loop area = energy per cycle", 7, ital=True)
    f.save("30H-04")

    f = Ckt()
    f.term(14, 40); f.wire(16, 40, 26, 40); f.two("L", 26, 28, 66, 28, "1 µH"); f.two("R", 66, 28, 98, 28, "1 Ω"); f.two("C", 26, 58, 98, 58, "10 pF", -1); f.wire(26, 28, 26, 58); f.wire(98, 28, 98, 58); f.wire(98, 40, 108, 40); f.term(110, 40); f.j(26, 40, 98, 40); f.text(62, 88, "winding capacitance in parallel", 7, ital=True)
    def z_30h_05(q: float):
        return par(1 + 2j * pi * q * 1e-6, 1 / (2j * pi * q * 1e-11))
    z = z_30h_05; fs = 1 / (2 * pi * sqrt(1e-17)); assert abs(fs - 50.3e6) < 1e5
    a = f.axes(166, 9, 86, 63, (1e5, 1e9), (.5, 2e5), "frequency [Hz]", "|*Z*| [Ω]", [(1e5, "0.1 M"), (1e6, "1 M"), (1e7, "10 M"), (1e8, "0.1 G"), (1e9, "1 G")], [(1, "1"), (100, "100"), (1e4, "10 k")], logx=True, logy=True, size=6.6); a.curve(lambda q: abs(z(q)), count=900); a.text(fs * .55, 3e4, "50 MHz", "e", 7.5); a.text(4e6, 6, "*ωL*", "s", 7.5); a.text(1.5e8, 700, "capacitor", "s", 6.6)
    f.save("30H-05")

    f = Ckt()
    a = f.graph((-55, 155), (-1.5, 1.5), "temperature [°C]", "change of *R* [%]", [-55, 25, 85, 125, 155], [-1, 0, 1])
    for ppm, dd in ((100, 0), (25, 1)):
        for s in (1, -1):
            a.curve(lambda T, *, ppm = ppm, s = s: s * ppm * 1e-4 * (T - 25), dash=dd)
    a.hline(0, 0, .5); a.dots([(125, 1)]); assert abs(100e-6 * 100 * 100 - 1) < 1e-12
    a.text(82, 1.05, "±100 ppm/K: 1% at 100 K", "e", 7.5); a.text(40, -1.05, "dashed: ±25 ppm/K", "e", 7.5)
    f.save("30H-06")

    f = Ckt()
    a = f.axes(166, 9, 86, 63, (0, 170), (0, 1.2), "ambient [°C]", "*P*/*P*_{rated}", [0, 70, 155], [0, .5, 1]); a.data([(0, 1), (70, 1), (155, 0)]); a.fill([(0, 1), (70, 1), (155, 0)]); a.data([(0, 1), (70, 1), (155, 0)]); a.dots([(125, 30 / 85)]); a.text(60, .42, "allowed", "m", 7.5); f.text(a.X(168), a.Y(1.02), "125 °C: 35%", 7, "e"); assert abs(30 / 85 - .353) < .001
    x0, w = 14, 112
    def x_30h_07(t: float):
        return x0 + w * (t + 3.6) / 7.2
    x_value_3 = x_30h_07
    def g_30h_07(t: float, s: float, h: float):
        return h * exp(-t * t / 2 / s / s)
    g = g_30h_07
    f.line(x0, 66, x0 + w + 4, 66, .8); pts = [(x_value_3(t), 66 - g(t, .33, 46)) for t in span(-1, 1, 60)]; f.poly(pts, 1.2, 0, "g"); pts = [(x_value_3(t), 66 - g(t, 1.0, 15)) for t in span(-3.6, 3.6, 80)]; f.poly(pts, 1.1, 1); f.line(x_value_3(-1), 66, x_value_3(-1), 26, .7, 2); f.line(x_value_3(1), 66, x_value_3(1), 26, .7, 2); f.arrow(x_value_3(-1), 28, x_value_3(1), 28, .01, s=.01); f.text(x_value_3(0), 14, "delivered: ±1%", 7.5); f.text(x_value_3(0), 77, "*R*_n", 8); f.text(x_value_3(0), 89, "dashed: after temperature and aging", 7, ital=True)
    f.save("30H-07")

    f = Ckt()
    E = 25 * 10 * 1e-3; assert E == .25 and E * 10 == 2.5
    x_value_3, y_value_2 = f.trace(34, 10, 98, 58, [(0, 0), (.4, 0), (.4, 1), (.7, 1), (.7, 0), (3.4, 0), (3.4, 1), (3.7, 1), (3.7, 0), (4.6, 0)], (0, 4.6), (0, 1.15), "*p*"); f.rect(x_value_3(.4), y_value_2(1), x_value_3(.7) - x_value_3(.4), y_value_2(0) - y_value_2(1), "g", 1); f.rect(x_value_3(3.4), y_value_2(1), x_value_3(3.7) - x_value_3(3.4), y_value_2(0) - y_value_2(1), "g", 1); f.text(x_value_3(.85), y_value_2(.9), "250 W, 0.25 J", 7.5, "s"); f.line(x_value_3(0), y_value_2(.1), x_value_3(4.6), y_value_2(.1), .8, 1); f.text(x_value_3(2.05), y_value_2(.17), "average 2.5 W", 7.5); f.arrow(x_value_3(.4), 76, x_value_3(3.4), 76, .6, both=True, s=4); f.text(x_value_3(1.9), 87, "0.1 s", 7.5)
    a = f.axes(180, 9, 72, 63, (1e-5, 10), (1, 1e4), "pulse length [s]", "power [W]", [(1e-5, "10 µ"), (1e-3, "1 m"), (.1, "0.1"), (10, "10")], [(1, "1"), (100, "100"), (1e4, "10 k")], logx=True, logy=True); a.curve(lambda t: min(2000, max(3, .5 / t))); a.dots([(1e-3, 250)]); a.text(.004, 700, "limit", "s", 7.5)
    f.save("30H-08")


def math_cosh2(x: float):
    return ((exp(x) + exp(-x)) / 2) ** 2


# ---- 30I EMC and power integrity
def sheet_i():
    f = Ckt()
    f.box(6, 16, 30, 38, "source", "w", 7); f.box(116, 16, 30, 38, "load", "w", 7); f.wire(36, 24, 116, 24, w=1.2); f.wire(36, 46, 116, 46, w=1.2); f.line(4, 78, 150, 78, 2.2)
    f.arrow(48, 19, 64, 19, 1, s=4); f.arrow(64, 51, 48, 51, 1, s=4); f.text(56, 14, "*i*_d", 7.5); f.text(56, 61, "*i*_d", 7.5); f.arrow(82, 19, 98, 19, 1, 1, s=4); f.arrow(82, 51, 98, 51, 1, 1, s=4); f.text(92, 14, "*i*_{cm}/2", 7.5); f.text(92, 61, "*i*_{cm}/2", 7.5); f.two("C", 131, 54, 131, 78, "*C*_p", 1, off=9) ; f.wire(21, 54, 21, 78); f.arrow(98, 72.5, 58, 72.5, 1, 1, s=4); f.text(78, 88, "ground, chassis: returns *i*_{cm}", 7, ital=True)
    ed = [(0, 2.5), (1, 2.5), (1.15, 3.5), (2.6, 3.5), (2.75, 2.5), (4, 2.5)]
    def x_30i_01(t: float):
        return 184 + 15 * t
    x_value_4 = x_30i_01
    def y_30i_01(v: float):
        return 78 - 18 * (v - .5)
    y_value_3 = y_30i_01
    f.poly([(x_value_4(t), y_value_3(v)) for t, v in ed], 1.2); f.poly([(x_value_4(t), y_value_3(5 - v)) for t, v in ed], 1.2); f.line(x_value_4(0), y_value_3(2.5), x_value_4(4), y_value_3(2.5), .7, 2); f.arrow(x_value_4(1.55), y_value_3(1.5), x_value_4(1.55), y_value_3(3.5), .7, both=True, s=4); f.text(x_value_4(1.68), y_value_3(2.72), "2 V", 7, "s"); f.text(x_value_4(3.0), y_value_3(3.4), "CAN_H", 7, "s"); f.text(x_value_4(3.0), y_value_3(1.45), "CAN_L", 7, "s"); f.text(x_value_4(0) - 3, y_value_3(2.5) + 2.5, "2.5 V", 7, "e"); f.text(218, 88, "mean stays constant", 7, ital=True)
    f.save("30I-01")

    f = Ckt()
    for x0, w, s in ((10, 60, "large loop"), (92, 60, "return below the trace")):
        h = 44 if x0 < 50 else 7
        f.rect(x0, 24, w, h, "l", 1.2); f.head(x0 + w / 2, 24, x0 + w / 2 + 5, 24, 5); f.head(x0 + w / 2 + 5, 24 + h, x0 + w / 2, 24 + h, 5); f.box(x0 - 5, 24 + h / 2 - 6, 10, 12, "", "w"); f.text(x0 + w / 2, 80 if h > 20 else 48, s, 7, ital=True)
    for x in (26, 40, 54):
        f.circle(x, 46, 3, None, .6); f.line(x - 2, 44, x + 2, 48, .6); f.line(x - 2, 48, x + 2, 44, .6)
    f.text(40, 62, "flux: large *L*, *M*", 7); f.text(122, 58, "flux almost cancels", 7)
    a = f.axes(192, 9, 60, 63, (0, 2), (0, 20), "d*I*/d*t* [A/ns]", "voltage [V]", [0, 1, 2], [0, 10, 20]); a.curve(lambda x: 10 * x); a.curve(lambda x: x, dash=1); a.dots([(1, 10)]); a.text(.95, 13, "10 nH", "e", 7.5); a.text(1.95, 3.4, "1 nH", "e", 7.5)
    f.save("30I-02")

    f = Ckt()
    h, _l = f.mos(40, 26), f.mos(40, 60); f.wire(40, 38, 40, 48); f.wire(40, 14, 40, 8); f.wire(40, 72, 40, 80); f.gnd(40, 80); f.wire(40, 43, 92, 43); f.j(40, 43); f.text(68, 38, "switch node", 7); f.two("C", 76, 43, 76, 70, "*C*_p", 1); f.line(56, 70, 100, 70, 2.4); f.text(106, 72.5, "heat sink", 7, "s"); f.j(76, 43); f.wire(76, 70, 76, 84); f.arrow(76, 84, 58, 84, .8, s=4); f.text(82, 89, "back through ground", 7, "s", ital=True)
    ts = [(0, 0), (1, 0), (1.3, 1), (3, 1), (3.3, 0), (5, 0)]
    x_value_4, y_value_3 = f.trace(172, 10, 78, 24, ts, (0, 5), (0, 1.1), "*v*"); x_value_4, y_value_3 = f.trace(172, 44, 78, 34, [(0, 0), (1, 0), (1, 1), (1.3, 1), (1.3, 0), (3, 0), (3, -1), (3.3, -1), (3.3, 0), (5, 0)], (0, 5), (-1.1, 1.1), "*i*_{cm}"); f.text(x_value_4(1.55), y_value_3(.65), "50 V/ns × 20 pF = 1 A", 7, "s"); f.text(214, 89, "a pulse at every edge", 7, ital=True); assert abs(50e9 * 20e-12 - 1) < 1e-12
    f.save("30I-03")

    f = Ckt()
    def zc_30i_04(q: float, C: float, R: float, L: float):
        return R + 1j * (2 * pi * q * L - 1 / (2 * pi * q * C))
    zc = zc_30i_04
    def reg(q: float):
        return .002 + 2j * pi * q * 20e-9
    def bulk(q: float):
        return zc(q, 100e-6, .015, 4e-9)
    def c1(q: float):
        return zc(q, 10e-6, .005, 1.5e-9)
    def c2(q: float):
        return zc(q, 100e-9, .02, .5e-9) / 6
    a = f.graph((1e3, 1e8), (.001, 1), "frequency [Hz]", "|*Z*| [Ω]", [(1e3, "1 k"), (1e4, "10 k"), (1e5, "100 k"), (1e6, "1 M"), (1e7, "10 M"), (1e8, "100 M")], [(.001, "1 m"), (.01, "10 m"), (.1, "100 m"), (1, "1")], logx=True, logy=True)
    for z, dd in ((reg, 2), (bulk, 1), (c1, 1), (c2, 1)):
        a.curve(lambda q, *, z = z: abs(z(q)), w=.7, dash=dd, count=300)
    def tot(q: float):
        return abs(par(reg(q), bulk(q), c1(q), c2(q)))
    a.curve(tot, w=1.6, count=500); a.hline(.05, 3); pk = max(tot(10 ** k) for k in span(6, 7.6, 600)); assert .03 < pk < .4
    a.text(1.2e3, .06, "target 50 mΩ", "s", 7.5); a.text(1.3e3, .0037, "regulator", "s", 7); a.text(1.55e4, .16, "100 µF", "s", 7); a.text(1.0e5, .22, "10 µF", "s", 7); a.text(2.7e7, .0022, "6 × 100 nF", "s", 7)
    f.save("30I-04")

    f = Ckt()
    f.rect(6, 52, 126, 4, "l", .7); f.rect(6, 66, 126, 3, "gg", .7); f.rect(6, 76, 126, 3, "gg", .7); f.rect(6, 56, 126, 26, None, .7); f.text(136, 69, "GND", 7, "s") ; f.text(136, 80, "VDD", 7, "s")
    f.rect(78, 26, 46, 22, "g"); f.text(101, 34, "IC", 8); f.rect(84, 48, 6, 4, "k", 0); f.rect(112, 48, 6, 4, "k", 0); f.rect(38, 36, 28, 12, "w"); f.rect(38, 36, 6, 12, "gg"); f.rect(60, 36, 6, 12, "gg"); f.text(52, 31, "*C*", 8); f.line(60, 50.5, 90, 50.5, 2.2); f.line(28, 50.5, 44, 50.5, 2.2)
    f.line(30, 52, 30, 66, 2); f.line(70, 52, 70, 76, 2); f.line(115, 52, 115, 66, 2)
    f.poly([(50, 42), (74, 42), (87, 44), (87, 40), (114, 40), (114, 62), (31, 62), (31, 42), (44, 42)], .8, 1); f.text(66, 91, "dashed: keep this loop small", 7, ital=True); f.head(98, 40, 104, 40, 4.5)
    l_value_2, _R, c_value, dI, tr = 1e-9, .01, 1e-6, 1, 10e-9; assert abs(l_value_2 * dI / tr - .1) < 1e-12 and abs(100e-9 * dI / c_value - .1) < 1e-12
    pts = [(0, 0), (20, 0), (20, .1), (30, .11), (30, .01)] + [(30 + t, .01 + t * 1e-9 / c_value * 1.0) for t in (0, 90)]; x_value_4, y_value_3 = f.trace(186, 14, 62, 60, [(t, -v) for t, v in pts], (0, 125), (-.13, .012), "*V*_{DD}", lw=1.3); f.text(x_value_4(33), y_value_3(-.095), "*L*: 0.1 V", 7, "s"); f.text(x_value_4(75), y_value_3(-.122), "*C*: slow ramp", 7, "m"); f.text(215, 88, "1 A step in 10 ns", 7, ital=True)
    f.save("30I-05")

    f = Ckt()
    l_value_2, c_value = 4.7e-6, 10e-6; f0 = 1 / (2 * pi * sqrt(l_value_2 * c_value)); Rd = sqrt(l_value_2 / c_value); Cd = 4 * c_value; assert abs(f0 - 23.2e3) < 100 and abs(Rd - .686) < .001
    f.term(10, 22, "", "t"); f.two("L", 12, 22, 52, 22, "*L*"); f.wire(52, 22, 122, 22); f.term(124, 22); f.two("C", 52, 22, 52, 74, "*C*", -1); f.two("R", 86, 22, 86, 48, "*R*_d"); f.two("Cp", 86, 48, 86, 74, "*C*_d"); f.j(52, 22, 86, 22); f.gnd(52, 74); f.gnd(86, 74); f.text(12, 14, "supply", 7, "m"); f.text(122, 14, "converter", 7); f.text(69, 91, "*L* = 4.7 µH, *C* = 10 µF", 7, ital=True)
    def sh(q: float, damp: float):
        return par(1 / (2j * pi * q * c_value), 20, *([Rd + 1 / (2j * pi * q * Cd)] if damp else []))
    def H(q: float, damp: float):
        return sh(q, damp) / (sh(q, damp) + 2j * pi * q * l_value_2 + .01)
    a = f.axes(166, 9, 86, 63, (1e3, 1e6), (-60, 40), "frequency [Hz]", "gain [dB]", [(1e3, "1 k"), (1e4, "10 k"), (1e5, "100 k"), (1e6, "1 M")], [-40, 0, 40], logx=True); a.curve(lambda q: db(H(q, 0)), dash=1, count=400); a.curve(lambda q: db(H(q, 1)), count=400); a.text(3.6e4, 25, "undamped", "s", 7.5); a.text(1.5e3, -22, "damped", "s", 7.5)
    f.save("30I-06")

    f = Ckt()
    for cx, s, cm in ((46, "common mode: flux adds", True), (132, "differential: flux cancels", False)):
        f.circle(cx, 42, 24, "g"); f.circle(cx, 42, 13, "w")
        for k in range(5):
            x = cx - 13 + 6.5 * k; dy = 2.2 * (k - 2) ** 2 * .6
            f.line(x - 1.5, 15 + dy, x + 1.5, 31.5 + dy * .5, 1.3); f.line(x - 1.5, 69 - dy, x + 1.5, 52.5 - dy * .5, 1.3)
        f.wire(cx - 40, 10, cx - 15, 10, cx - 14.5, 20); f.wire(cx + 14, 20, cx + 15, 10, cx + 38, 10); f.wire(cx - 40, 74, cx - 15, 74, cx - 14.5, 64); f.wire(cx + 14, 64, cx + 15, 74, cx + 38, 74); f.head(cx - 32, 10, cx - 25, 10, 5); f.head(*((cx - 32, 74, cx - 25, 74) if cm else (cx - 25, 74, cx - 32, 74)), 5); f.text(cx, 89, s, 7, ital=True)
        f.arc(cx, 42, 9, 220, -40, .8, arrow=True) if cm else None; f.text(cx, 44.5, "*Φ*" if cm else "0", 7.5)
    f.text(182, 30, "*L* = 100 µH, *k* = 0.99:", 7.5, "s"); f.text(182, 44, "common 199 µH", 7.5, "s", bold=True); f.text(182, 56, "differential 1 µH", 7.5, "s", bold=True); assert abs(100 * 1.99 - 199) < 1e-9
    f.save("30I-07")

    f = Ckt()
    x0, w = 14, 234
    def x_30i_08(d: float):
        return x0 + w * d / 120
    x_value_4 = x_30i_08
    f.line(x0, 24, x0 + w, 24, 1)
    for d in range(0, 121, 10):
        f.line(x_value_4(d), 24, x_value_4(d), 24 - (5 if d % 20 == 0 else 3), .8)
        if d % 20 == 0:
            f.text(x_value_4(d), 15, str(d), 7.5); f.text(x_value_4(d), 34, ("1 µV", "10 µV", "100 µV", "1 mV", "10 mV", "100 mV", "1 V")[d // 20], 7.5)
    f.text(x_value_4(120) + 8, 6.5, "dBµV", 7, "e")
    y = 54; f.term(18, y, "+12 V", "b"); f.wire(20, y, 34, y); f.two("L", 34, y, 74, y, "5 µH", -1, off=6); f.wire(74, y, 176, y); f.box(176, 46, 40, 34, "ECU\nunder test", "w", 7); f.two("C", 92, y, 92, 72, "0.1 µF", 1); f.wire(92, 72, 92, 76, 128, 76); f.box(128, 68, 34, 16, "receiver", "g", 7) ; f.j(92, y); f.text(145, 92 - 1, "50 Ω input", 7); f.text(52, 82, "artificial network", 7, ital=True); f.wire(196, 80, 196, 84); f.gnd(196, 84)
    assert abs(20 * log10(1 / 1e-6) - 120) < 1e-9 and abs(10 * log10((1e-6) ** 2 / 50 / 1e-3) + 107) < .02
    f.save("30I-08")


# ---- 30J Sensor and signal conditioning
def sheet_j():
    f = Ckt(WIDE)
    f.term(60, 8, "*V*_{ex} = 5 V", "r"); T, L, r_value_2, B = (60, 14), (30, 52), (90, 52), (60, 90); f.wire(60, 10, *T)
    f.two("R", *T, *L); f.two("R", *T, *r_value_2); f.two("R", *L, *B); f.two("R", *r_value_2, *B); f.j(*T, *L, *r_value_2, *B); f.gnd(*B); f.text(36, 27, "*R*−Δ*R*", 7, "e"); f.text(83, 27, "*R*+Δ*R*", 7, "s"); f.text(37, 81, "*R*+Δ*R*", 7, "e"); f.text(83, 81, "*R*−Δ*R*", 7, "s"); f.text(60, 54.5, "sensor", 7, ital=True)
    a1, a2 = f.amp(180, 24, top="+"), f.amp(180, 88, top="−"); f.wire(*r_value_2, 126, 52, 126, a1.p[1], *a1.p); f.wire(*L, 14, 52, 14, 106, 126, 106, 126, a2.p[1], *a2.p)
    f.wire(*a1.m, 158, a1.m[1], 158, 42); f.wire(*a2.m, 158, a2.m[1], 158, 70); f.two("R", 158, 42, 158, 70, "*R*_G", -1); f.two("R", 158, 42, 206, 42, "*R*_1", -1, off=5); f.two("R", 158, 70, 206, 70, "*R*_1", 1, off=5); f.wire(206, 42, 206, 24); f.wire(206, 70, 206, 88); f.wire(*a1.o, 206, 24); f.wire(*a2.o, 206, 88); f.j(158, 42, 158, 70, 206, 24, 206, 88)
    f.two("R", 206, 24, 252, 24, "*R*_2"); f.two("R", 206, 88, 252, 88, "*R*_2", -1, off=5); a3 = f.amp(280, 56); f.wire(252, 24, 252, a3.m[1], *a3.m); f.wire(252, 88, 252, a3.p[1], *a3.p); f.two("R", 252, 24, 316, 24, "*R*_2"); f.wire(316, 24, 316, 56); f.wire(*a3.o, 324, 56); f.two("R", 252, 88, 316, 88, "*R*_2", -1, off=5); f.term(318, 88, "*V*_{ref}", "r"); f.j(252, 24, 252, 88, 316, 56)
    f.rect(140, 6, 180, 98, None, .7, 2);
    f.two("R", 324, 56, 374, 56, "1 kΩ"); f.two("C", 374, 56, 374, 88, "10 nF"); f.gnd(374, 88); f.j(374, 56); f.wire(374, 56, 412, 56); f.box(412, 42, 40, 28, "ADC", "g", 8); f.line(452, 56, 480, 56, 2); f.text(486, 58.5, "digital", 7.5, "s"); f.line(462, 60, 468, 52, .8)
    f.text(348, 32, "filter against\naliasing", 7, ital=True); f.text(330, 14, "dotted: instrumentation amplifier in one IC", 7.5, "s", ital=True)
    rg = 20e3 / 199; assert abs(1 + 20e3 / rg - 200) < 1e-9 and abs(200 * .010 - 2) < 1e-12 and abs(rg - 100.5) < .01; fc = 1 / (2 * pi * 1e3 * 1e-8); assert abs(fc - 15.9e3) < 50
    f.save("30J-01")

    f = Ckt()
    q = f.amp(82, 46, top="−"); y = q.m[1]; f.two("R", 14, y, 54, y, "*R*"); f.wire(54, y, *q.m); f.term(12, y, "*v*_i", "b"); f.wire(54, y, 54, 16); f.two("C", 54, 16, 110, 16, "*C*"); f.wire(110, 16, 110, 46); f.wire(*q.o, 116, 46); f.term(118, 46, "*v*_o", "b"); f.wire(*q.p, 64, q.p[1], 64, 64); f.gnd(64, 64); f.j(54, y, 110, 46); f.text(66, 88, "swap *R* and *C*: differentiator", 7, ital=True)
    sq = [(0, 1), (1, 1), (1, -1), (2, -1), (2, 1), (3, 1), (3, -1), (4, -1)]; f.trace(162, 10, 86, 26, sq, (0, 4), (-1.15, 1.15), "*v*_i"); f.trace(162, 48, 86, 26, [(0, .5), (1, -.5), (2, .5), (3, -.5), (4, .5)], (0, 4), (-.75, .75), "*v*_o"); f.text(205, 88, "square wave in, triangle out", 7, ital=True)
    f.save("30J-02")

    f = Ckt()
    r_value_2, C1, C2 = 1e4, 2.2e-9, 1.1e-9; f0 = 1 / (2 * pi * r_value_2 * sqrt(C1 * C2)); assert abs(f0 - 10.23e3) < 20 and abs(.5 * sqrt(C1 / C2) - .7071) < 1e-4
    q = f.amp(114, 46, top="+"); y = q.p[1]; f.term(8, y, "", "l"); f.two("R", 10, y, 46, y, "*R*"); f.two("R", 46, y, 84, y, "*R*"); f.wire(84, y, *q.p); f.two("C", 84, y, 84, 74, "*C*_2", -1); f.gnd(84, 74); f.wire(46, y, 46, 14); f.two("C", 46, 14, 136, 14, "*C*_1", -1); f.wire(136, 14, 136, 46); f.wire(*q.o, 142, 46); f.term(144, 46); f.wire(*q.m, 98, q.m[1], 98, 66, 136, 66, 136, 46); f.j(46, y, 84, y, 136, 46); f.text(8, y + 11, "*v*_i", 7.5)
    a = f.axes(188, 9, 64, 63, (.1, 10), (-40, 10), "*f*/*f*_0", "gain [dB]", [(.1, "0.1"), (1, "1"), (10, "10")], [-40, -20, 0], logx=True)
    for Q, dd in ((.707, 0), (2, 1)):
        a.curve(lambda u, *, Q = Q: db(1 / (1 - u * u + 1j * u / Q)), dash=dd)
    a.text(.12, -13, "*Q* = 0.71", "s", 7.5); a.text(1.6, 3.5, "*Q* = 2", "s", 7)
    f.save("30J-03")

    f = Ckt()
    Rf, Cin, G = 1e5, 50e-12, 1e7; Cf = sqrt(Cin / (2 * pi * Rf * G)); assert abs(Cf - 2.82e-12) < .01e-12
    q = f.amp(86, 48); y = q.m[1]; f.wire(*q.m, 26, y); f.two("PD", 26, 78, 26, y); f.gnd(26, 78); f.wire(*q.p, 68, q.p[1], 68, 66); f.gnd(68, 66); f.wire(56, y, 56, 14); f.two("R", 56, 28, 114, 28); f.text(103, 25, "*R*_f", 7.5); f.two("C", 56, 14, 114, 14, "", 1); f.text(76, 11, "*C*_f", 7.5); f.wire(114, 14, 114, 48); f.wire(*q.o, 122, 48); f.term(124, 48, "*v*_o", "b"); f.j(56, y, 56, 28, 114, 28, 114, 48); f.cur(28, y, 54, y, "*I*", dy=-4)

    def zt(q: float, cf: float):
        s = 2j * pi * q; Zf = 1 / (1 / Rf + s * cf); beta = 1 / (1 + Zf * s * Cin); T = G / (1j * q) * beta; return abs(Zf / Rf * T / (1 + T))
    a = f.axes(170, 9, 82, 63, (1e4, 1e7), (-20, 25), "frequency [Hz]", "*Z*/*R*_f [dB]", [(1e4, "10 k"), (1e5, "100 k"), (1e6, "1 M"), (1e7, "10 M")], [-20, 0, 20], logx=True); a.curve(lambda q: db(zt(q, .05e-12)), dash=1, count=300); a.curve(lambda q: db(zt(q, Cf)), count=300); a.text(1.3e4, 14, "without *C*_f:\npeak, ringing", "s", 7); a.text(1.3e4, -10, "with 2.8 pF", "s", 7.5)
    f.save("30J-04")

    f = Ckt()
    def rn(T: float, B: float = 3435):
        return 1e4 * exp(B * (1 / (T + 273.15) - 1 / 298.15))
    assert abs(rn(25) - 1e4) < 1e-6
    f.term(34, 8, "5 V", "r"); f.two("R", 34, 10, 34, 42, "10 kΩ", 1); f.two("NTC", 34, 42, 34, 76, "10 kΩ at 25 °C", 1, off=8); f.gnd(34, 76); f.two("R", 34, 42, 104, 42); f.two("C", 104, 42, 104, 66); f.gnd(104, 66); f.wire(104, 42, 120, 42); f.term(122, 42, "ADC", "t"); f.j(34, 42, 104, 42)
    a = f.axes(166, 9, 86, 63, (-40, 150), (0, 5), "temperature [°C]", "output [V]", [-40, 25, 85, 150], [0, 2.5, 5]); a.curve(lambda T: 5 * rn(T) / (rn(T) + 1e4)); a.dots([(25, 2.5)]); a.hline(4.85, 2); a.text(148, 4.1, "above: wire broken", "e", 7)
    f.save("30J-05")

    f = Ckt()
    f.rect(26, 24, 60, 16, "g"); f.rect(4, 20, 22, 24, "gg"); f.rect(86, 20, 22, 24, "gg"); f.text(56, 35, "*R*_s", 8); f.head(8, 32, 18, 32, 6); f.head(94, 32, 104, 32, 6); f.text(13, 15, "*I*", 8); f.wire(24, 44, 24, 58, 50, 58); f.wire(88, 44, 88, 58, 62, 58); f.dot(24, 41, 1.8); f.dot(88, 41, 1.8)
    f.poly([(43, 58), (69, 58), (56, 80)], .9, 0, "w", True); f.text(50, 65, "+", 8); f.text(62, 65, "−", 8); f.wire(56, 80, 56, 88); f.text(62, 89, "*G* · *I* · *R*_s", 7.5, "s")
    x1, x2 = 154, 216
    for x, hi in ((x1, False), (x2, True)):
        f.term(x, 12); f.wire(x, 14, x, 18)
        if hi:
            f.two("R", x, 18, x, 44, "*R*_s"); f.box(x - 9, 44, 18, 16, "load", "w", 7); f.wire(x, 60, x, 74); f.gnd(x, 74)
        else:
            f.box(x - 9, 18, 18, 16, "load", "w", 7); f.two("R", x, 34, x, 66, "*R*_s"); f.wire(x, 66, x, 74); f.gnd(x, 74)
    f.text(x1 + 4, 90.5, "low side", 7.5); f.text(x2 + 4, 90.5, "high side", 7.5); assert abs(100 * 1e-4 - .01) < 1e-12 and abs(100 ** 2 * 1e-4 - 1) < 1e-12
    f.save("30J-06")

    f = Ckt()
    f.term(10, 28, "*v*_i", "t"); f.two("R", 12, 28, 48, 28, "*R*"); f.two("C", 48, 28, 48, 62, "*C*", -1); f.gnd(48, 62); f.two("SW", 48, 28, 78, 28); f.wire(78, 28, 90, 28); f.two("C", 90, 28, 90, 62, "*C*_{S}", 1); f.gnd(90, 62); f.j(48, 28); f.rect(56, 12, 62, 64, None, .7, 2); f.text(87, 87, "input of the ADC", 7, ital=True)
    a = f.axes(156, 9, 96, 63, (0, 8), (0, 8), "input/Δ", "digital code", [0, 2, 4, 6, 8], [0, 2, 4, 6, 8]); st = [(0, 0)]
    for k in range(1, 8):
        st += [(k - .5, k - 1), (k - .5, k)]
    a.data(st + [(8, 7)]); a.data([(0, 0), (8, 8)], .7, 1); a.text(3.2, 1.4, "error ≤ ±Δ/2", "s", 7.5); assert abs(6.02 * 12 + 1.76 - 74) < .01 and abs(13 * log(2) - 9.01) < .01
    f.save("30J-07")


# ---- 30K Automotive power and interface circuits
def sheet_k():
    f = Ckt(WIDE)
    y = 34
    def frame(x0: float, name: str, loss: str):
        f.term(x0 + 8, y, "battery", "t", 7); f.box(x0 + 128, y - 12, 30, 40, "ECU", "w", 7.5); f.wire(x0 + 143, y + 28, x0 + 143, 78); f.gnd(x0 + 143, 78); f.text(x0 + 74, 98, name, 7.5, bold=True); f.text(x0 + 74, 108, loss, 7.5)
    frame(4, "Schottky diode", "10 A × 0.5 V = 5 W"); f.wire(14, y, 60, y); f.two("S", 60, y, 90, y); f.wire(90, y, 132, y)
    frame(186, "P-channel MOSFET, high side", "(10 A)² × 5 mΩ = 0.5 W"); q = f.mos(250, y, "p", rot=-90, diode=True); f.wire(196, y, q.d[0], y); f.wire(q.s[0], y, 314, y); gx, gy = q.g; f.wire(gx, gy, gx, 60); f.two("R", gx, 60, gx, 82, "", 1); f.text(gx - 8, 73, "100 kΩ", 7, "e"); f.gnd(gx, 82); f.two("Z", gx, 58, 296, 58, "12 V", -1, off=8); f.wire(296, 58, 296, y); f.j(gx, 58, 296, y); f.text(q.d[0] - 3, y - 4, "D", 7); f.text(q.s[0] + 4, y - 4, "S", 7)
    frame(368, "ideal-diode controller", "N-channel: small and low loss"); q = f.mos(432, y, "n", rot=90, fx=True, diode=True); lo, hi = q.s[0], q.d[0]; assert lo < hi; f.wire(378, y, lo, y); f.wire(hi, y, 496, y); gx, gy = q.g; f.box(gx - 14, 62, 40, 18, "controller", "w", 7); f.wire(gx, gy, gx, 62); f.wire(lo - 6, y, lo - 6, 71, gx - 14, 71); f.wire(hi + 14, y, hi + 14, 71, gx + 26, 71); f.j(lo - 6, y, hi + 14, y); f.text(lo - 1, y - 4, "S", 7, "e"); f.text(hi + 2, y - 4, "D", 7, "s")
    f.save("30K-01")

    f = Ckt()
    Lc, Rc, Vb = .1, 60, 12; I0 = Vb / Rc; tau = Lc / Rc; tc = tau * log(1 + I0 * Rc / (40 - Vb)); td = tau * log(1 + I0 * Rc / .7); assert abs(tc - .594e-3) < 1e-6 and abs(td - 4.83e-3) < 1e-5 and abs(.5 * Lc * I0 ** 2 - 2e-3) < 1e-12
    for x, kind in ((26, 0), (90, 1)):
        f.term(x, 8); f.wire(x, 10, x, 14); f.two("Lc", x, 14, x, 48, "relay" if not kind else "", -1, off=8); q = f.mos(x, 64); f.wire(x, 48, x, 52); f.wire(x, 76, x, 80); f.gnd(x, 80)
        if not kind:
            f.wire(x, 12, x + 22, 12, x + 22, 20); f.two("D", x + 22, 48, x + 22, 20); f.wire(x + 22, 48, x + 22, 50, x, 50); f.j(x, 12, x, 50)
        else:
            f.wire(x, 50, x + 20, 50, x + 20, 52); f.two("Z", x + 20, 78, x + 20, 52, "40 V", 1, off=8); f.wire(x + 20, 78, x, 78); f.j(x, 50, x, 78)
    f.text(33, 7, "12 V", 7, "s"); f.text(97, 7, "12 V", 7, "s")
    a = f.axes(172, 9, 80, 63, (-1, 6), (0, .25), "time [ms]", "coil current [A]", [0, 2, 4, 6], [0, .1, .2])
    def cur_30k_02(t: float, V: float):
        return I0 if t < 0 else max(0, (I0 + V / Rc) * exp(-t * 1e-3 / tau) - V / Rc)
    cur = cur_30k_02; a.curve(lambda t: cur(t, .7), dash=1, count=400); a.curve(lambda t: cur(t, 28), count=400); a.text(1.9, .1, "diode: slow", "s", 7.5); a.text(.7, .2, "40 V clamp:\n0.6 ms", "s", 7)
    f.save("30K-02")

    f = Ckt()
    xl, xr = 40, 112
    f.wire(xl, 10, xr, 10); f.wire(xl, 82, xr, 82); f.term(76, 8); f.wire(76, 10, 76, 10); f.gnd(76, 82); f.text(82, 7, "*V*_{bat}", 7, "s")
    for x, m, n1, n2 in ((xl, False, "S1", "S2"), (xr, True, "S3", "S4")):
        _a1, _b1 = f.mos(x, 26, fx=m), f.mos(x, 66, fx=m); f.wire(x, 10, x, 14); f.wire(x, 38, x, 54); f.wire(x, 78, x, 82); f.j(x, 46); s = -1 if not m else 1; f.text(x + 14 * s, 18, n1, 7.5, "e" if not m else "s"); f.text(x + 14 * s, 58, n2, 7.5, "e" if not m else "s")
    f.two("M", xl, 46, xr, 46)
    for i, row in enumerate((("on", "motor"), ("S1, S4", "forward"), ("S3, S2", "reverse"), ("S2, S4", "brake"), ("none", "coast"), ("S1, S2", "short circuit!"))):
        for x, s in zip((162, 218), row):
            f.text(x, 14 + 12.4 * i, s, 7.5, bold=i in (0, 5))
    f.line(144, 17, 252, 17, .6); f.text(198, 90, "dead time prevents the last line", 7, ital=True)
    f.save("30K-03")

    f = Ckt()
    f.rect(8, 22, 34, 48, "l"); f.text(25, 42, "driver", 7.5); f.text(25, 51, "IC", 7.5); q = f.mos(104, 34, diode=False); f.wire(*q.d, 104, 10); f.term(104, 8, "*V*_{bat}", "r"); y = q.g[1]; f.wire(42, y, 48, y); f.two("R", 48, y, q.g[0], y, "*R*_g", 1); f.wire(*q.s, 104, 62); f.wire(42, 62, 128, 62); f.term(130, 62); f.text(126, 74, "switch node", 7, "m"); f.j(104, 62)
    f.text(74, 55, "gate loop: *L*", 7, ital=True)
    f.two("C", 25, 82, 74, 82); f.wire(25, 70, 25, 82); f.wire(74, 82, 88, 82, 88, 62); f.j(88, 62); f.text(55, 77, "*C*_{boot}", 7.5, "s")
    Lg, Ci = 10e-9, 2e-9; Rc_ = 2 * sqrt(Lg / Ci); assert abs(Rc_ - 4.47) < .01 and abs(50e-9 / .2 - 250e-9) < 1e-15
    def sim(R: float):
        return rk(lambda t, x: [x[1] / Ci, (12 - x[0] - R * x[1]) / Lg], [0, 0], 100e-9, 800)
    a = f.axes(180, 9, 72, 63, (0, 100), (0, 22), "time [ns]", "gate voltage [V]", [0, 50, 100], [0, 12, 20])
    for R, dd in ((1.0, 1), (4.47, 0)):
        a.data([(t * 1e9, x[0]) for t, x in sim(R)], dash=dd)
    a.text(38, 17.6, "1 Ω", "s", 7.5); a.text(98, 5, "4.5 Ω: clean", "e", 7.5)
    f.save("30K-04")

    f = Ckt()
    Lp, Cp, Rs, Cs = 5e-9, .5e-9, sqrt(5e-9 / .5e-9), 1.5e-9; fr = 1 / (2 * pi * sqrt(Lp * Cp)); assert abs(fr - 100.7e6) < 1e5 and abs(Rs - 3.16) < .01 and abs(Cs * 144 * 4e5 - .0864) < 1e-6
    f.term(10, 24, "*V*_{bat}", "t"); f.two("SW", 12, 24, 36, 24, "S1", 1, off=10); f.two("L", 36, 24, 76, 24, "*L*_p"); f.wire(76, 24, 120, 24); f.two("C", 82, 24, 82, 74, "*C*_p", -1); f.gnd(82, 74); f.two("R", 114, 24, 114, 48, "*R*_{sn}", 1); f.two("C", 114, 48, 114, 74, "*C*_{sn}", 1); f.gnd(114, 74); f.j(82, 24, 114, 24); f.wire(120, 24, 128, 24); f.term(130, 24); f.text(131, 14, "node", 7)
    base = rk(lambda t, x: [x[1] / Cp, (12 - x[0] - .35 * x[1]) / Lp], [0, 0], 60e-9, 1500)
    sn = rk(lambda t, x: [(x[1] - (x[0] - x[2]) / Rs) / Cp, (12 - x[0] - .35 * x[1]) / Lp, (x[0] - x[2]) / Rs / Cs], [0, 0, 0], 60e-9, 1500)
    a = f.axes(180, 9, 72, 63, (0, 60), (0, 25), "time [ns]", "node voltage [V]", [0, 20, 40, 60], [0, 12, 24]); a.data([(t * 1e9, x[0]) for t, x in base], .8, 1); a.data([(t * 1e9, x[0]) for t, x in sn], 1.4); a.text(58, 21.5, "dashed: no snubber", "e", 7); assert max(x[0] for _, x in sn) < 18 < max(x[0] for _, x in base)
    f.save("30K-05")

    f = Ckt()
    y = 32
    f.term(56, 6, "12 V", "r"); f.two("R", 56, 8, 56, y, "1.2 kΩ", 1, off=6); f.two("SW", 16, y + 6, 16, 72, "", 1); f.wire(16, y + 6, 16, y, 56, y); f.gnd(16, 72); f.text(26, 60, "contact", 7, "s", ital=True)
    f.wire(56, y, 66, y); f.two("R", 66, y, 98, y, "10 kΩ", -1); f.two("C", 98, y, 98, 72, "100 nF", -1, off=8); f.gnd(98, 72); f.wire(98, y, 122, y); f.two("D", 114, y, 114, 10, "", 1); f.term(114, 8, "5 V", "r"); f.buf(130, y, 7); f.wire(137.7, y, 142, y); f.j(56, y, 98, y, 114, y); f.line(51, 14, 51, 84, .7, 2); f.text(47, 90, "harness", 7, "e"); f.text(55, 90, "ECU", 7, "s")
    bounce = [(0, 1), (1, 1), (1, 0), (1.25, 0), (1.25, 1), (1.45, 1), (1.45, 0), (1.6, 0), (1.6, 1), (1.75, 1), (1.75, 0), (6, 0)]
    def lvl(t: float):
        return next(v for (a, v), (b, _) in reversed(list(itertools.pairwise(bounce))) if a <= t and a != b)
    v, filt = 1.0, list[Point]()
    for k in range(6000):
        t = k * 1e-3; v += (lvl(t) - v) * 1e-3 / 1.0; filt.append((t, v))
    f.trace(176, 10, 72, 26, bounce, (0, 6), (0, 1.15)); f.text(172, 26, "contact", 7, "e"); f.trace(176, 48, 72, 28, filt, (0, 6), (0, 1.15)); f.text(172, 60, "after", 7, "e"); f.text(172, 68, "1 ms RC", 7, "e"); f.text(212, 90, "bounce is filtered out", 7, ital=True)
    f.save("30K-06")

    f = Ckt()
    f.box(6, 14, 34, 18, "sensor", "w", 7.5); f.box(88, 14, 34, 18, "ECU", "w", 7.5); f.wire(40, 20, 88, 20); f.text(64, 16, "signal", 7); f.wire(23, 32, 23, 62); f.wire(105, 32, 105, 62); f.two("R", 23, 62, 105, 62, "5 mΩ wire", -1, off=6); f.wire(105, 62, 116, 62, 116, 74); f.gnd(116, 74); f.wire(12, 62, 23, 62); f.arrow(4, 62, 17, 62, 1.6); f.text(4, 52, "20 A", 7.5, "s"); f.j(23, 62, 105, 62, 116, 62); f.text(64, 87, "wrong: shared ground, 0.1 V error", 7, ital=True); assert abs(20 * .005 - .1) < 1e-12
    x = 140
    f.box(x, 14, 34, 18, "sensor", "w", 7.5); q = f.amp(224, 23, .8, top="+"); f.wire(x + 34, q.p[1], *q.p); f.wire(x + 34, q.m[1], *q.m); f.wire(*q.o, 244, 23); f.text(194, 14, "signal pair", 7); f.wire(x + 17, 32, x + 17, 46, 238, 46, 238, 74); f.gnd(238, 74); f.text(196, 43, "own ground wire", 7); f.arrow(146, 62, 170, 62, 1.6); f.wire(168, 62, 238, 62, w=1.6); f.text(158, 57, "20 A", 7.5); f.j(238, 62); f.text(196, 87, "right: join grounds at one point", 7, ital=True)
    f.save("30K-07")


if __name__ == "__main__":
    for sheet in (sheet_a, sheet_b, sheet_c, sheet_d, sheet_e, sheet_f, sheet_g, sheet_h, sheet_i, sheet_j, sheet_k):
        sheet()
