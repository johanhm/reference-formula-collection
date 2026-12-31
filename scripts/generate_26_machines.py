"""Draw the pump, turbine, compressor and hydraulics figures 26A and 26B."""

from __future__ import annotations

from collections.abc import Callable, Iterable
from math import cos, exp, log, pi, radians, sin, sqrt, tan

from figkit import WIDE, Fig, Fill, Point, span


def HP(q: float):
    return 50 - .012 * q * q
def SY(q: float):
    return 10 + .02 * q * q
def ETA(q: float):
    return .8 * (1 - ((q - 34) / 34) ** 2)
Q0 = sqrt(40 / .032)
assert abs(HP(Q0) - SY(Q0)) < 1e-9 and abs(HP(Q0) - 35) < 1e-9

# ---- 26A
f = Fig()
S, y0 = 4.4, 16
f.poly([(10, y0), (96, y0), (206, y0), (206, y0 + 6.75 * S), (190, y0 + 6.75 * S), (178, y0 + 6.75 * S)] + [(178 - 10 * sin(t), y0 + 6.75 * S + 10 - 10 * cos(t)) for t in span(0, pi / 2, 10)] + [(168, 70), (168 - 2.25 * S, 70)] + [(168 - 2.25 * S - 10 + 10 * cos(t), y0 + 9 * S + 10 - 10 * sin(t)) for t in span(0, pi / 2, 10)] + [(148, y0 + 9 * S), (94, y0 + 9 * S)] + [(94 - 8 * sin(t), y0 + 9 * S + 8 - 8 * cos(t)) for t in span(0, pi / 2, 10)] + [(86, 70), (86 - S, 70), (86 - S, y0 + 10 * S), (10, y0 + 10 * S)], .9, 0, "g", True)
f.poly([(206, y0 - 5), (222, y0 + 3.375 * S), (206, y0 + 6.75 * S + 5)], .9, 0, "g", True)
f.head(83.8, 60, 83.8, 78, 7); f.head(163, 60, 163, 78, 9)
f.rect(54, y0 - 3, 12, 10 * S + 6, "w", .9); f.rect(116, y0 - 3, 12, 9 * S + 6, "w", .9); f.text(60, y0 + 24, "motor", 7.5, rot=-90); f.text(122, y0 + 22, "pump", 7.5, rot=-90)
f.text(30, 35, "electric", 7.5); f.text(30, 46, "10 kW", 8, bold=True); f.text(91, 38, "9 kW", 8, bold=True); f.text(172, 27, "water", 7.5); f.text(172, 38, "6.75 kW", 8, bold=True); f.text(83, 90, "1 kW heat", 7.5); f.text(163, 90, "2.25 kW losses", 7.5); f.text(228, y0 + 17, "*ρgQH*", 8.5, "s")
f.save("26A-01")

f = Fig()
cx, cy, r1, r2 = 56, 46, 15, 40
f.circle(cx, cy, r2, "l", .9); f.circle(cx, cy, r1, "w", .9, 1); f.circle(cx, cy, 5, "gg", .9)
sw = log(r2 / r1) / tan(radians(38))
for k in range(6):
    f.poly([(cx + r * cos(k * pi / 3 + log(r / r1) / tan(radians(38))), cy - r * sin(k * pi / 3 + log(r / r1) / tan(radians(38)))) for r in span(r1, r2, 24)], 2)
f.arc(cx, cy, 45, 200, 150, 1.1, arrow=True); f.text(8, 24, "ω", 9);
u, cm, be = 92, 34, radians(32); x0, y0 = 140, 74; cu = u - cm / tan(be)
f.arrow(x0, y0, x0 + u, y0, 1.6); f.arrow(x0, y0, x0 + cu, y0 - cm, 1.6); f.arrow(x0 + u, y0, x0 + cu, y0 - cm, 1.6); f.line(x0 + cu, y0 - cm, x0 + cu, y0, .6, 1); f.arc(x0 + u, y0, 24, 180 - 32, 180, .7)
f.text(x0 + u + 5, y0 + 3, "*u*_2", 9, "s"); f.text(x0 + cu / 2 - 5, y0 - cm / 2 - 3, "*c*_2", 9, "e"); f.text(x0 + cu + 32, y0 - cm / 2 - 7, "*w*_2", 9, "s"); f.arrow(x0, y0 + 7, x0 + cu, y0 + 7, .7, both=True, s=3); f.text(x0 + cu / 2, y0 + 17, "*c*_{u2}", 8.5); f.text(x0 + u - 30, y0 - 5, "β_2", 8.5, "e"); f.text(186, 14, "outlet of one blade channel", 7.5, ital=True)
f.save("26A-02")

f = Fig(WIDE)
f.rect(16, 84, 60, 18, "g", 0); f.poly([(16, 76), (16, 102), (76, 102), (76, 76)], 1.4); f.line(16, 84, 76, 84, .9); f.rect(132, 22, 56, 22, "g", 0); f.poly([(132, 12), (132, 44), (188, 44), (188, 12)], 1.4); f.line(132, 22, 188, 22, .9)
f.poly([(62, 94), (92, 94)], 1.4); f.poly([(104, 82), (104, 34), (132, 34)], 1.4); f.circle(104, 94, 12, "w", 1.2); f.poly([(97, 90), (111, 90), (104, 82.6)], .9, 0, "gg", True); f.poly([(99, 54), (109, 68), (99, 68), (109, 54)], .9, 0, "w", True); f.text(114, 64, "valve", 7.5, "s"); f.text(121, 97, "pump", 7.5, "s"); f.arrow(104, 50, 104, 40, 1.1)
f.line(188, 22, 214, 22, .5, 1); f.line(76, 84, 90, 84, .5, 1); f.line(116, 84, 214, 84, .5, 1); f.arrow(208, 22, 208, 84, .8, both=True, s=4); f.text(204, 56, "Δ*z*", 9, "e")
a = f.axes(266, 8, 222, 76, (0, 50), (0, 60), "flow Q [L/s]", "head H [m]", (0, 10, 20, 30, 40, 50), (0, 20, 40, 60))
a.curve(HP, w=1.6); a.curve(SY, 0, 49.9, w=1.6); a.curve(lambda q: 10 + .05 * q * q, 0, 31.6, w=.9, dash=2); a.curve(lambda q: 60 * ETA(q), w=1, dash=1); qt = sqrt(40 / .062)
a.dots([(Q0, 35)], 2.6); a.dots([(qt, HP(qt))], 2.2, "w"); a.text(1.2, 53.5, "pump curve"); a.text(5.5, 3.5, "system curve"); a.text(37, 8, "operating point: 35 L/s at 35 m", "m"); a.arrow(36, 14.5, 35.45, 31.5, w=.6, s=3); a.text(32.3, 53.5, "valve partly closed", "s", 7, ital=True); a.text(9.6, 28, "efficiency", "e", 7.2)
f.line(488, 8, 488, 84, .8)
for v in (0, 50, 100):
    f.text(491, a.Y(.6 * v) + 2.4, f"{v}%", 7, "s")
f.save("26A-03"); print("throttled point", round(qt, 1), round(HP(qt), 1), "hydraulic power", round(1000 * 9.81 * Q0 / 1000 * 35 / 1000, 1), "kW")

f = Fig()
a = f.axes(34, 9, 92, 63, (0, 50), (0, 55), "flow [L/s]", "head [m]", (0, 25, 50), (0, 25, 50)); a.curve(lambda q: .028 * q * q, w=.9, dash=1)
for s in (1, .8, .6):
    a.curve(lambda q, *, s = s: 50 * s * s - .012 * q * q, w=1.3); q = s * Q0; a.dots([(q, .028 * q * q)], 2); a.text(1.5, 50 * s * s - 8.4, f"{100 * s:.0f}% speed", size=6.8)
a = f.axes(168, 9, 84, 63, (0, 100), (0, 1), "flow [%]", "shaft power / full", (0, 50, 80, 100), (0, .5, 1))
def P(q: float):
    return q * HP(q) / ETA(q) if q > .01 else 50 / (1.6 / 34)
a.curve(lambda x: P(x / 100 * Q0) / P(Q0), dash=1); a.curve(lambda x: (x / 100) ** 3, w=1.5); a.dots([(80, .512)], 2); a.text(50, .69, "throttle valve", "m"); a.text(40, .4, "speed control", "m")
f.save("26A-04"); assert abs(.8 ** 3 - .512) < 1e-9

f = Fig()
f.rect(10, 74, 58, 14, "g", 0); f.poly([(10, 64), (10, 88), (68, 88), (68, 64)], 1.4); f.line(10, 74, 68, 74, .9); f.poly([(46, 82), (46, 34), (72, 34)], 1.6); f.circle(84, 34, 12, "w", 1.2); f.poly([(78, 27), (78, 41), (96, 34)], .9, 0, "gg", True); f.arrow(96, 34, 114, 34, 1.2); f.arrow(30, 74, 30, 34, .8, both=True, s=4); f.line(26, 34, 44, 34, .5, 1); f.text(26, 56, "4 m", 7.5, "e"); f.text(72, 26, "*p*_s", 8, "e"); f.text(84, 60, "air pressure\npushes the\nwater up", 7.2, "s", ital=True)
a = f.axes(166, 9, 88, 63, (0, 4), (0, 15), "", "absolute pressure [m]", ((0, "tank"), (1.6, "inlet"), (2.4, "rotor")), (0, 5, 10, 15))
a.data([(0, 10.35), (1.6, 5.05), (2.0, 4.6), (2.4, 2.6), (2.8, 6), (3.3, 13), (3.5, 15)], 1.5); a.hline(.24, 1); a.hline(4.97, 1); a.dots([(1.6, 5.05), (2.4, 2.6)], 2); a.text(.08, .9, "20 °C: *p*_v = 0.2 m", size=6.8); a.text(.08, 3.1, "80 °C: *p*_v = 5 m", size=6.8); f.text(210, 91, "path of the water", 7.5)
f.save("26A-05")

f = Fig()
for cx, kind, s, t in ((36, 0, "radial", "10–30"), (98, 1, "radial, wide", "30–70"), (162, 2, "mixed flow", "70–160"), (226, 3, "axial", "160–400")):
    for sg in (-1, 1):
        def X(r: float, *, cx: float = cx, sg: int = sg):
            return cx + sg * r
        if kind < 3:
            ri, rh, ro, ys, yh, ye = ((8, 2.6, 28, 34, 29, 0), (12, 3.4, 26, 36, 26, 0), (16, 4, 25, 40, 17, 11))[kind]
            def q_26a_06(A: Point, B: Point, C: Point):
                return [((1 - t) ** 2 * A[0] + 2 * t * (1 - t) * B[0] + t * t * C[0], (1 - t) ** 2 * A[1] + 2 * t * (1 - t) * B[1] + t * t * C[1]) for t in span(0, 1, 20)]
            q = q_26a_06
            sh = q((ri, 58), (ri, ys + (4 if kind == 2 else 0)), (ro, ys - (6 if kind == 2 else 0))); hb = q((rh, 50 if kind else 44), (rh, yh + (8 if kind == 2 else 0)), (ro - (7 if kind == 2 else 0), yh))
            f.poly([(X(a), b) for a, b in sh] + [(X(a), b) for a, b in hb[::-1]], .9, 0, "g", True)
        else:
            f.poly([(X(5), 30), (X(24), 26), (X(24), 38), (X(5), 46)], .9, 0, "g", True); f.line(X(25.5), 16, X(25.5), 60, 1.2)
    f.rect(cx - (2.4 if kind < 3 else 5), 12, 4.8 if kind < 3 else 10, 34 if kind != 3 else 38, "gg", .7); f.line(cx, 6, cx, 64, .4, 3); f.arrow(cx + (0 if kind < 3 else 14), 70, cx + (0 if kind < 3 else 14), 56, 1.1, s=4)
    f.text(cx, 80, s, 7.5); f.text(cx, 91, t, 8, bold=True)

f.save("26A-06")

f = Fig()
pump_arrangements: tuple[tuple[str, Callable[[float], float], float], ...] = (
    ("parallel", lambda q: 50 - .012 * (q / 2) ** 2, 40 / .023),
    ("series", lambda q: 2 * HP(q), 90 / .044),
)
for i, (t, fn, k2) in enumerate(pump_arrangements):
    a = f.axes(34 + 120 * i, 14, 94, 58, (0, 80), (0, 105), "flow Q [L/s]", "head [m]" if i == 0 else "", (0, 20, 40, 60, 80), (0, 50, 100)); f.text(81 + 120 * i, 9, t, 7.5, bold=True)
    a.curve(HP, 0, 64, w=1, dash=1); a.curve(fn, 0, 80, w=1.5); a.curve(SY, w=1); q = sqrt(k2); a.dots([(Q0, 35)], 2, "w"); a.dots([(q, SY(q))], 2.2); print(t, round(q, 1), f"+{100 * (q / Q0 - 1):.0f}%")
    a.text(41 if i == 0 else q + 4, 58 if i == 0 else SY(q) - 3, f"+{100 * (q / Q0 - 1):.0f}% flow", "e" if i == 0 else "s"); a.text(65, 97, "system", "e"); a.text(2, 38, "one", size=6.8); a.text(2, 55 if i == 0 else 84, "two", size=6.8)
f.save("26A-07")

# ---- 26B
f = Fig()
a = f.graph((.1, 1000), (1, 2000), "flow Q [m³/s]", "net head H [m]", ((.1, "0.1"), (1, "1"), (10, "10"), (100, "100"), (1000, "1000")), ((1, "1"), (10, "10"), (100, "100"), (1000, "1000")), logx=True, logy=True)
def PG(p: Iterable[Point]):
    return [(a.X(q), a.Y(h)) for q, h in p]
f.poly(PG([(1, 2), (1, 14), (12, 50), (300, 70), (1000, 24), (1000, 5), (100, 2)]), 1, 0, "h2", True); f.poly(PG([(.5, 20), (.5, 160), (3, 500), (50, 700), (250, 400), (800, 100), (800, 40), (60, 20)]), 1, 0, "g", True); f.poly(PG([(.1, 120), (.1, 900), (1, 1800), (20, 1800), (50, 900), (50, 420), (2, 120)]), 1.1, 0, None, True)
for p, x in ((1e5, .1), (1e6, 1), (1e7, 10), (1e8, 100), (1e9, 1000)):
    q0, q1 = max(.1, p / (.9 * 9810 * 2000)), min(1000, p / (.9 * 9810)); a.data([(q0, p / (.9 * 9810 * q0)), (q1, p / (.9 * 9810 * q1))], .5, 2)
a.text(1.1, 420, "Pelton", "m", 8, bold=True, bg=True); a.text(22, 95, "Francis", "m", 8, bold=True); a.text(30, 7, "Kaplan", "m", 8, bold=True, bg=True)
for p, s, h in ((1e5, "0.1 MW", 30), (1e7, "10 MW", 1.5), (1e8, "100 MW", 1.5)):
    a.text(p / (.9 * 9810 * h), h * .93, s, "m", 6.6, bg=True)
f.save("26B-01")

f = Fig()
cx, cy, ra = 76, 42, 20
def bl(x: float, a_: float, b_: float):
    return a_ + (b_ - a_) / (1 + exp(-x / 13))
def R(x: float):
    return ra * sqrt(1 / (1 - (1 / 3) * (1 + 2 / (1 + exp(-(x) / 14)) - 1)))   # radius from continuity: c = c1 (1 - 2a s), a = 1/3
up = [(cx + x, cy - R(x)) for x in span(-66, 58, 80)]; dn = [(cx + x, cy + R(x)) for x in span(58, -66, 80)]
k = ra / R(0); up = [(x, cy - (cy - y) * k) for x, y in up]; dn = [(x, cy + (y - cy) * k) for x, y in dn]
f.poly(up + dn, 0, 0, "l", True); f.poly(up, 1.1, 1); f.poly(dn, 1.1, 1); f.ellipse(cx, cy, 2.6, ra, "gg", .9); f.rect(cx - 5, cy - 2.4, 12, 4.8, "k", 0); f.line(cx + 3, cy + 2, cx + 3, 84, 2)
for x, l in ((14, 36), (cx - 24, 0), (100, 12)):
    if l:
        for dy in (-9, 9):
            f.arrow(x, cy + dy, x + l, cy + dy, 1.2)
f.text(30, 45, "*c*_1", 9); f.text(110, 45, "*c*_2 = *c*_1/3", 8.5); f.text(cx, 13, "rotor area *A*", 7.5)
a = f.axes(182, 9, 70, 63, (0, 1), (0, .7), "slowing c_2/c_1", "power coefficient", ((0, "0"), (1 / 3, "1/3"), (1, "1")), (0, .2, .4, .6))
def cp(x: float):
    return .5 * (1 + x) * (1 - x * x)
a.curve(cp, w=1.4); a.dots([(1 / 3, cp(1 / 3))], 2); a.text(.42, .63, "0.593")
f.save("26B-02"); assert abs(cp(1 / 3) - 16 / 27) < 1e-9


def gear(f: Fig, cx: float, cy: float, z: int, m: float, rot: float =0.0, fill: Fill ="gg"):
    r, p, pts = z * m / 2, 2 * pi / z, list[Point]()
    for k in range(z):
        c = rot + k * p
        for da, rr in ((-.33, -1.1), (-.24, 0), (-.13, .95), (.13, .95), (.24, 0), (.33, -1.1)):
            pts.append((cx + (r + rr * m) * cos(c + da * p), cy + (r + rr * m) * sin(c + da * p)))
    f.poly(pts, .8, 0, fill, True); f.circle(cx, cy, 3, "w", .8)


f = Fig()
m, z = 3.3, 11; r = m * z / 2; cx, cy = 74, 45; ro = r + m + .8
al = .52
f.poly([(cx + ro * cos(t), cy - r + ro * sin(t)) for t in span(pi - al + pi * 0, 2 * pi + al, 60)][0:] + [(cx + ro * cos(t), cy + r + ro * sin(t)) for t in span(-al, pi + al, 60)], 0, 0, "l", True)
f.rect(cx - ro - 12, cy - 9, 2 * ro + 24, 18, "l", 0); f.poly([(cx - 42, cy - 9)] + [(cx + ro * cos(t), cy - r + ro * sin(t)) for t in span(pi - .42, 2 * pi + .42, 60)] + [(cx + 42, cy - 9)], 1.4); f.poly([(cx - 42, cy + 9)] + [(cx + ro * cos(t), cy + r + ro * sin(t)) for t in span(pi + .42, -.42, 60)] + [(cx + 42, cy + 9)], 1.4)
gear(f, cx, cy - r, z, m, pi / 2); gear(f, cx, cy + r, z, m, pi / 2 + pi / z * 1 + (0))
f.arrow(cx - 50, cy, cx - 27, cy, 1.4); f.arrow(cx + 27, cy, cx + 50, cy, 1.4); f.text(cx - 40, cy - 13, "in", 7.5, "e"); f.text(cx + 42, cy - 13, "out", 7.5, "s"); f.arc(cx, cy - r, 9, 150, 30, .9, arrow=True); f.arc(cx, cy + r, 9, 210, 330, .9, arrow=True)
a = f.axes(172, 9, 80, 63, (0, 250), (0, 20), "pressure [bar]", "flow Q [L/min]", (0, 100, 200), (0, 5, 10, 15, 20)); a.hline(15, 1, .9, 0, 250); a.data([(0, 15), (200, 14.25), (250, 14.0)], 1.5); a.text(8, 16.8, "ideal *V*_d *n*"); a.text(8, 10.6, "real"); a.arrow(45, 12, 60, 14.4, w=.5, s=3); a.text(242, 5.2, "10 mL/rev,\n1500 rev/min", "e")
f.save("26B-03"); assert .010 * 1500 == 15

f = Fig()
D, d, A1 = 50, 28, pi * .05 ** 2 / 4; A2 = A1 - pi * .028 ** 2 / 4; q = 40 / 60000
F1, F2, v1, v2 = A1 * 2e7 / 1000, A2 * 2e7 / 1000, q / A1, q / A2
for y, ext in ((10, 1), (54, 0)):
    px = 78 if ext else 62
    f.rect(16, y, 108, 30, "w", 0); f.rect(16, y, px - 16, 30, "g" if ext else "w", 0); f.rect(px + 8, y, 124 - px - 8, 30, "w" if ext else "g", 0); f.rect(px + 8, y + 6.6, 172 - px - 8 - (0 if ext else 16), 16.8, "gg", .9); f.rect(px, y + .6, 8, 28.8, "#999", .9)
    f.path(f"M124 {y + 6}V{y}H16V{y + 30}H124V{y + 24}", 1.6); f.line(24, y, 24, y - 6, 1.6); f.line(114, y + 30 if ext else y, 114, y + 36 if ext else y - 6, 1.6)
    f.text(46 if ext else 38, y + 18, "200 bar" if ext else "tank", 7.5)
    if ext:
        f.arrow(174, y + 15, 194, y + 15, 1.6)
    else:
        f.arrow(178, y + 15, 158, y + 15, 1.6)
    f.text(200 if ext else 184, y + 8, "extend" if ext else "retract", 7.5, "s", bold=True); f.text(200 if ext else 184, y + 19, f"{F1 if ext else F2:.1f} kN", 7.5, "s"); f.text(200 if ext else 184, y + 30, f"{v1 if ext else v2:.2f} m/s", 7.5, "s")
f.text(97, 51, "200 bar", 7.2, "m")
f.save("26B-04"); print("cylinder", round(F1, 1), round(F2, 1), round(v1, 3), round(v2, 3))

f = Fig()
f.rect(8, 20, 26, 48, "g", 0); f.poly([(8, 10), (8, 68), (34, 68), (34, 62)], 1.4); f.line(34, 10, 34, 50, 1.4); f.line(8, 20, 34, 20, .9); f.rect(34, 50, 56, 12, "l", 0); f.rect(90, 49, 32, 14, "gg", 0); f.line(34, 50, 90, 50, 1.3); f.line(34, 62, 90, 62, 1.3); f.line(90, 49, 122, 49, 1.3); f.line(90, 63, 122, 63, 1.3); f.line(90, 49, 90, 63, 1.1, 1); f.rect(122, 44, 5, 24, "k", 0)
f.arrow(44, 56, 66, 56, 1.2); f.text(72, 59, "*c*", 9, "s"); f.arrow(104, 40, 84, 40, 1.1); f.text(108, 43, "wave *a*", 7.5, "s"); f.text(106, 59, "*p* + Δ*p*", 7.2); f.text(124, 77, "valve", 7.5); f.arrow(34, 82, 122, 82, .6, both=True, s=3); f.text(72, 91, "*L*", 8.5)
a = f.axes(172, 9, 80, 63, (-1, 8), (-1.4, 1.4), "time in units of L/a", "pressure / (ρ a Δc)", (0, 2, 4, 6, 8), (-1, 0, 1));
a.data([(-1, 0), (0, 0), (0, 1), (2, 1), (2, -1), (4, -1), (4, 1), (6, 1), (6, -1), (8, -1)], 1.4)
f.save("26B-05")

CP, RG = 1005.0, 287.0


def hs(name: str, T1: float, T2s: float, T2: float, pr: float, comp: bool):
    f = Fig(); s2 = CP * log(T2 / T2s) / 1000
    lo, hi = (250, 700) if comp else (600, 1450)
    a = f.axes(34, 9, 138, 63, (-.12, .3), (lo * CP / 1000, hi * CP / 1000), "entropy s", "enthalpy h [kJ/kg]", (), (300, 500, 700) if comp else (800, 1100, 1400))
    def iso(s: float, T: float):
        return T * exp(s * 1000 / CP) * CP / 1000
    a.curve(lambda s: iso(s, T1), w=.8); a.curve(lambda s: iso(s, T2s), w=.8)
    h1, h2s, h2 = (T * CP / 1000 for T in (T1, T2s, T2))
    a.arrow(0, h1, 0, h2s, w=1.2, dash=1); a.arrow(0, h1, s2, h2, w=1.8); a.dots([(0, h1), (0, h2s), (s2, h2)], 2)
    a.text(-.012, h2s + (12 if comp else -88), "2s", "e", 8); a.text(s2 + .014, h2 + (-50 if comp else 34), "2", "s", 8); a.text(-.012, h1 + (12 if comp else 16), "1", "e", 8)
    a.text(-.11, iso(-.115, T2s if comp else T1) + (30 if comp else 55), "*p*_2" if comp else "*p*_1", "s", 8); a.text(-.11, iso(-.115, T1 if comp else T2s) + (30 if comp else 55), "*p*_1" if comp else "*p*_2", "s", 8)
    a.hline(h1, 2, .5, 0, .3); a.hline(h2s, 2, .5, 0, .225); a.hline(h2, 2, .5, s2, .3); a.arrow(.21, h1, .21, h2s, w=.8, both=True, s=4); a.arrow(.275, h1, .275, h2, w=.8, both=True, s=4); a.text(.2, (h1 + h2s) / 2 - 8, "ideal", "e", bg=True); a.text(.29, (h1 + h2) / 2 - 8, "real", "s", 7.5, bg=True)
    x, y = 224, 40
    f.poly([(x - 14, y - 22), (x + 14, y - 10), (x + 14, y + 10), (x - 14, y + 22)] if comp else [(x - 14, y - 10), (x + 14, y - 22), (x + 14, y + 22), (x - 14, y + 10)], 1.1, 0, "g", True)

    if comp:
        f.arrow(x - 14, y + 38, x - 14, y + 22, 1.2, s=4); f.arrow(x + 14, y - 10, x + 14, y - 30, 1.2, s=4); f.text(x - 9, y + 37, "1", 8, "s"); f.text(x + 19, y - 22, "2", 8, "s"); f.arrow(x + 34, y, x + 14, y, 1.6); f.text(x + 26, y - 5, "work", 7.2)
    else:
        f.arrow(x - 14, y - 30, x - 14, y - 10, 1.2, s=4); f.arrow(x + 14, y + 22, x + 14, y + 38, 1.2, s=4); f.text(x - 19, y - 22, "1", 8, "e"); f.text(x + 19, y + 36, "2", 8, "s"); f.arrow(x + 14, y, x + 34, y, 1.6); f.text(x + 27, y - 5, "work", 7.2)
    f.save(name)


T2s = 300 * 8 ** (2 / 7); T2 = 300 + (T2s - 300) / .8; hs("26B-06", 300, T2s, T2, 8, True); T4s = 1300 * 8 ** (-2 / 7); T4 = 1300 - .88 * (1300 - T4s); hs("26B-07", 1300, T4s, T4, 8, False); print("compressor", round(T2s), round(T2), "turbine", round(T4s), round(T4)); assert (round(T2s), round(T2)) == (543, 604)

f = Fig()
a = f.graph((0, .9), (0, 10), "specific volume v [m³/kg]", "pressure p [bar]", (0, .2, .4, .6, .8), (0, 1, 3, 5, 7, 9))
def v_26b_08(p: float, p1: float, v1: float):
    return v1 * (p1 / p) ** (1 / 1.4)
v = v_26b_08; V1 = RG * 300 / 1e5; Vi = RG * 300 / 3e5
sv = [(v(p, 1, V1), p) for p in span(3, 9, 30)] + [(v(p, 3, Vi), p) for p in span(9, 3, 30)]
f.poly([(a.X(x), a.Y(y)) for x, y in sv], 0, 0, "h1", True)
a.data([(v(p, 1, V1), p) for p in span(1, 9, 60)], 1.4); a.data([(v(p, 3, Vi), p) for p in span(3, 9, 40)], 1.4); a.data([(RG * 300 / (p * 1e5), p) for p in span(1, 9, 60)], 1, 1); a.data([(v(3, 1, V1), 3), (Vi, 3)], 1.4); f.head(a.X(.36), a.Y(3), a.X(.31), a.Y(3))
a.data([(0, 9), (v(9, 1, V1), 9)], .7); a.data([(0, 1), (V1, 1)], .7); a.dots([(V1, 1), (Vi, 3), (v(3, 1, V1), 3)], 2); a.text(.41, 3.3, "intercooler at 3 bar"); a.arrow(.36, 6.9, .165, 6.6, w=.5, s=3); a.text(.37, 6.6, "work saved"); a.text(.84, 1.7, "start", "m"); a.text(.47, 4.9, "dashed: constant temperature", size=7)
f.save("26B-08"); w1, w2 = 9 ** (2 / 7) - 1, 2 * (3 ** (2 / 7) - 1); print("intercooling saves", round(100 * (1 - w2 / w1), 1), "%")
