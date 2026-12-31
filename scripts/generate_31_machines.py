"""Draw the electrical machine and power system figures (31A, 31B); curves follow the formulas on the cards."""

from __future__ import annotations

from cmath import rect
from math import atan2, cos, exp, hypot, pi, radians, sin, sqrt, tanh

from figkit import Fig, Fill, Point, span

# ---------------------------------------------------------------- 31A Electrical machines
f = Fig()
def pol(x: float, y: float, r: float, a: float):
    return (x + r * cos(radians(a)), y - r * sin(radians(a)))


def ring(x: float, y: float, r0: float, r1: float, a: float, b: float, fill: Fill, lw: float =.7):
    f.poly([pol(x, y, r1, t) for t in span(a, b, 16)] + [pol(x, y, r0, t) for t in span(b, a, 16)], lw, 0, fill, True)


for k, (s, t) in enumerate((("DC motor", "brushes, simple"), ("induction", "robust, no magnets"), ("surface magnets", "smooth torque"), ("interior magnets", "wide speed range"))):
    x, y = 33 + 65.4 * k, 36
    f.circle(x, y, 30, "l")
    if k == 0:
        f.circle(x, y, 24, "w", .7); ring(x, y, 17.4, 24, 30, 150, "g"); ring(x, y, 17.4, 24, 210, 330, "w"); f.text(x, y - 18.5, "N", 6.6, bold=True); f.text(x, y + 23, "S", 6.6, bold=True); f.circle(x, y, 16, "g")
        for j in range(12):
            px, py = pol(x, y, 12.8, 15 + 30 * j); f.circle(px, py, 2, "w", .6)
            f.dot(px, py, .7) if j < 6 else (f.line(px - 1.2, py - 1.2, px + 1.2, py + 1.2, .5), f.line(px - 1.2, py + 1.2, px + 1.2, py - 1.2, .5))
        f.circle(x, y, 5, "w", .8); f.rect(x - 8, y - 2, 3, 4, "k", 0); f.rect(x + 5, y - 2, 3, 4, "k", 0)
    else:
        f.circle(x, y, 18.6, "w", .7)
        for j in range(12):
            f.circle(*pol(x, y, 23.2, 15 + 30 * j), 2.6, "w", .6)
        f.circle(x, y, 17, "g", .8)
        if k == 1:
            for j in range(16):
                f.circle(*pol(x, y, 14.2, 22.5 * j), 1.5, "k", 0)
        elif k == 2:
            for j in range(4):
                ring(x, y, 13, 17, 90 * j + 8, 90 * j + 82, "w" if j % 2 else "k", .6)
        else:
            for j in range(4):
                c = 90 * j
                for sg in (-1, 1):
                    (ax, ay), (bx, by) = pol(x, y, 9, c + 4 * sg), pol(x, y, 15.3, c + 32 * sg); f.line(ax, ay, bx, by, 2.8); f.line(ax, ay, bx, by, 0) if j % 2 == 0 else f.raw(f'<path d="M{ax:.2f} {ay:.2f}L{bx:.2f} {by:.2f}" stroke="white" stroke-width="1.6"/>')
        f.circle(x, y, 4, "w", .7)
    f.text(x, 78, s, 7.4, bold=True); f.text(x, 88, t, 7, ital=True)
f.save("31A-01")

f = Fig()
TB, NB = 200, 4000; PB = TB * 2 * pi * NB / 60 / 1000; assert abs(PB - 83.8) < .1
a = f.graph((0, 12000), (0, 240), "speed [rev/min]", "T [N·m]", ((0, "0"), (4000, "4000"), (8000, "8000"), (12000, "12 000")), (0, 100, 200))
def T(q: float):
    return TB if q <= NB else TB * NB / q
a.curve(T); a.curve(lambda q: T(q) * q / NB * 210 / TB, dash=1); a.vline(NB, 2, .6)
a.text(300, 216, "current limit", size=7); a.text(6600, 168, "voltage limit: weaken the field,\n*T* falls as 1 / *n*", size=7); a.text(11900, 219, "power 84 kW (dashed)", "e", size=7); a.text(4150, 12, "base speed", size=7); f.save("31A-02")

f = Fig()
KE, RA = .04, .5
a = f.graph((0, 320), (0, 1.1), "speed ω [rad/s]", "torque [N·m]", (0, 100, 200, 300), (0, .5, 1))
for V, d in ((12, 0), (8, 1), (4, 2)):
    a.curve(lambda w, *, V = V: KE * (V - KE * w) / RA, 0, V / KE, dash=d); a.dots([((V - .24 * RA / KE) / KE, .24)], 2)
a.hline(.24, 0, .5); a.text(296, .27, "load 0.24 N·m", "e", size=7); a.text(100, .73, "12 V (solid)"); a.text(10, 1.0, "start: 24 A, 0.96 N·m"); a.text(318, .4, "no load: *V* / *k*", "e"); f.arrow(a.X(306), a.Y(.37), a.X(301), a.Y(.02), .6, s=4); a.text(122, .1, "8 V"); a.text(22, .06, "4 V"); f.save("31A-03")

f = Fig()
a = f.axes(16, 9, 108, 58, (0, 360), (-1.15, 1.15), "electrical angle ωt [°]", "", (0, 90, 180, 270, 360), (), grid=False); a.hline(0, 0, .5)
def cur(k: float, th: float):
    return cos(radians(th - 120 * k))
for k, d in ((0, 0), (1, 1), (2, 2)):
    a.curve(lambda th, *, k = k: cur(k, th), dash=d)
for j, th in enumerate((0, 60, 120)):
    a.vline(th, 0, .4); x, y = 154 + 41 * j, 34; f.circle(x, y, 18, "w"); vx = sum(cur(k, th) * cos(radians(120 * k)) for k in range(3)); vy = sum(cur(k, th) * sin(radians(120 * k)) for k in range(3)); assert abs(hypot(vx, vy) - 1.5) < 1e-9
    for k in range(3):
        for sg, off in ((1, 90), (-1, 270)):
            px, py = pol(x, y, 14.6, 120 * k + off); c = cur(k, th) * sg; f.circle(px, py, 2.4, "w", .6)
            if c > .05:
                f.dot(px, py, .9)
            elif c < -.05:
                f.line(px - 1.6, py - 1.6, px + 1.6, py + 1.6, .6); f.line(px - 1.6, py + 1.6, px + 1.6, py - 1.6, .6)
    f.arrow(x - 7 * vx / 1.5, y + 7 * vy / 1.5, x + 10.5 * vx / 1.5, y - 10.5 * vy / 1.5, 1.6); f.text(x, 63, f"{th}°", 7.3)
f.text(70, 5.5, "currents a (solid), b, c", 7); f.text(195, 77, "constant field, 1.5 times one phase,", 7.2, ital=True); f.text(195, 86, "turns with the current", 7.2, ital=True); f.save("31A-04")

f = Fig()
SB, NS = .2, 1500
def tq(n_: float):
    return 0 if n_ == NS else 2 / ((1 - n_ / NS) / SB + SB / (1 - n_ / NS))
a = f.graph((0, 2700), (-1.2, 1.2), "speed [rev/min]", "T / T_b", (0, 500, 1000, 1500, 2000, 2500), (-1, 0, 1))
a.curve(tq, 0, 2700, count=400); a.hline(0, 0, .5); a.vline(NS, 1, .6); a.dots([(1200, 1), (0, tq(0)), (1455, tq(1455))], 2.2)
a.text(1120, 1.07, "breakdown torque", "e", size=7); a.text(40, .55, "start", size=7); a.text(1400, .2, "rated: 3% slip", "e", size=7); a.text(1540, .72, "synchronous speed 1500", size=7); a.text(700, -.55, "motor, *s* > 0", "m", bold=True); a.text(2100, -.45, "generator, *s* < 0", "m", bold=True); f.save("31A-05")

f = Fig()
x, y = 52, 46
f.circle(x, y, 40, "l"); f.circle(x, y, 28, "w", .7); f.circle(x, y, 26, "g", .8)
ring(x, y, 20, 26, -25, 85, "k"); ring(x, y, 20, 26, 155, 265, "w")
f.arrow(x, y, *pol(x, y, 46, 30), 1.1); f.arrow(x, y, *pol(x, y, 46, 120), 1.1); f.text(*pol(x, y - 1, 53, 30), "*d*", 8.5); f.text(x - 30, y - 38, "*q*", 8.5)
f.arrow(x, y, *pol(x, y, 34, 148), 1.8); f.text(x - 34, y - 21, "*i*_s", 8, bg=True)
def ax_31a_06(p: float):
    return 222 + 82 * p
ax = ax_31a_06
def ay_31a_06(q: float):
    return 76 - 62 * q
ay = ay_31a_06
f.arrow(118, 76, 258, 76, .7); f.arrow(222, 80, 222, 4, .7); f.text(253, 72, "*i*_d", 8); f.text(231, 9, "*i*_q", 8)
f.poly([(ax(cos(radians(t))), ay(sin(radians(t)))) for t in span(76, 180, 60)], 1.3)
LD, LQ, PSI = .55, .9, .55
for wb, d in ((1.1, 1), (1.8, 2)):
    f.poly([(ax(p), ay(q)) for t in span(0, 180, 160) for p, q in [((cos(radians(t)) / wb - PSI) / LD, sin(radians(t)) / wb / LQ)] if -1.25 <= p <= .38], .9, d)
mt = list[Point]()
best = None
for i in span(.05, 1, 30):
    best = max(span(90, 170, 320), key=lambda t: PSI * i * sin(radians(t)) + (LD - LQ) * i * i * sin(radians(t)) * cos(radians(t))); mt.append((i * cos(radians(best)), i * sin(radians(best))))
assert best is not None
f.flow([(ax(0), ay(0))] + [(ax(p), ay(q)) for p, q in mt], 1.4); print("best angle at full current", best)
f.text(188, 91, "solid: current limit; dashed, dotted: voltage limit", 7); f.text(161, 52, "faster", 7, ital=True); f.arrow(163, 17, 163, 38, .7, s=4); f.save("31A-06")

f = Fig()
f.rect(24, 14, 92, 66, "g"); f.rect(42, 32, 56, 30, "w")
for k in range(6):
    f.poly([(20, 36 + 4.4 * k), (46, 34 + 4.4 * k)], 1.1); 
for k in range(3):
    f.poly([(94, 40 + 6 * k), (120, 38 + 6 * k)], 1.1)
f.line(4, 36, 20, 36); f.line(4, 58, 20, 58); f.line(120, 38, 136, 38); f.line(120, 50, 136, 50)
f.rect(33, 23, 74, 48, None, .8, 1, 6); f.arrow(66, 23, 74, 23, .8); f.text(70, 11, "flux Φ", 7.3); f.text(6, 49, "*V*_1", 8); f.text(131, 47, "*V*_2", 8); f.text(33, 90, "*N*_1", 8); f.text(108, 90, "*N*_2", 8)
a = f.axes(172, 9, 82, 63, (0, 1.2), (0, 2), "H [kA/m]", "B [T]", (0, .5, 1), (0, 1, 2))
def b(h: float):
    return 1.62 * tanh(h / .16) + .16 * h
a.curve(b); a.dots([(.28, b(.28))], 2.2); a.text(.36, 1.25, "stay below\nthe knee", size=7); f.save("31A-07")

f = Fig()
y = 24
f.dot(6, y, 1.6); f.line(6, y, 22, y); f.zigzag(22, y, 46, y, 4, 3); f.coil(54, y, 80, y, 5, 3.4); f.line(46, y, 54, y); f.line(80, y, 176, y); f.text(34, y - 8, "*R*_1", 7.6); f.text(67, y - 8, "*X*_1", 7.6)
f.dot(108, y, 1.6); f.line(108, y, 108, 38); f.line(94, 38, 122, 38); f.line(94, 38, 94, 42); f.zigzag(94, 42, 94, 64, 4, 3); f.line(94, 64, 94, 68); f.line(122, 38, 122, 42); f.coil(122, 42, 122, 64, 4, 3.4); f.line(122, 64, 122, 68); f.line(94, 68, 122, 68); f.line(108, 68, 108, 80); f.text(86, 56, "*R*_{Fe}", 7.6, "e"); f.text(131, 56, "*X*_m", 7.6, "s")
f.line(140, y, 146, y); f.zigzag(146, y, 170, y, 4, 3); f.line(170, y, 178, y); f.coil(178, y, 204, y, 5, 3.4); f.line(204, y, 236, y); f.text(158, y - 8, "*R*′_2", 7.6); f.text(191, y - 8, "*X*′_2", 7.6); f.rect(231, 38, 10, 26, "g"); f.line(236, y, 236, 38); f.line(236, 64, 236, 80); f.line(6, 80, 236, 80); f.dot(6, 80, 1.6); f.text(8, 55, "*V*_1", 8); f.text(251, 54, "load", 7)
f.arrow(208, 18, 226, 18, .8, s=4); f.text(217, 13, "*I*′_2", 7.6); f.text(50, 91, "copper loss", 7, ital=True); f.text(108, 91, "iron loss, magnetizing", 7, ital=True); f.text(180, 91, "copper loss", 7, ital=True)
f.save("31A-08")

# ---------------------------------------------------------------- 31B Power systems
f = Fig()
a = f.graph((0, 20), (-.25, 1.25), "time [ms], 50 Hz", "power / total P", (0, 5, 10, 15, 20), (0, .5, 1))
PHI = radians(36.87)
def pw(t: float, k: float):
    return 2 / 3 / cos(PHI) * cos(2 * pi * t / 20 - 2 * pi * k / 3) * cos(2 * pi * t / 20 - 2 * pi * k / 3 - PHI)
for k, d in ((0, 0), (1, 1), (2, 2)):
    a.curve(lambda t, *, k = k: pw(t, k), dash=d, w=.9)
assert all(abs(sum(pw(t, k) for k in range(3)) - 1) < 1e-9 for t in span(0, 20, 50))
a.hline(1, 0, 1.7); a.hline(0, 0, .5); a.text(.2, 1.07, "sum of the three phases: constant"); f.save("31B-01")

f = Fig()
f.circle(16, 26, 10, "w"); f.text(16, 28.6, "~", 10); f.line(26, 26, 66, 26, 1.2); f.line(46, 14, 46, 38, 2); f.circle(75, 26, 9, None); f.circle(87, 26, 9, None); f.line(96, 26, 124, 26, 1.2); f.line(110, 14, 110, 38, 2); f.zigzag(124, 26, 164, 26, 6, 3.4); f.line(164, 26, 214, 26, 1.2); f.line(190, 14, 190, 38, 2); f.arrow(214, 26, 232, 26, 1.2); f.text(236, 28.5, "load", 7.3, "s")
f.text(38, 10, "110 kV", 7.3); f.text(112, 10, "20 kV", 7.3); f.text(144, 14, "line", 7.3); f.text(81, 49, "10 MVA", 7)
rows = (("", "transformer", "line", "sum"), ("in ohms at 20 kV", "4.0", "6.0", "10.0"), ("per unit", "0.10", "0.15", "0.25"))
for r, row in enumerate(rows):
    for c, s in enumerate(row):
        f.text((4, 104, 166, 222)[c], 63 + 11.5 * r, s, 7.3, "s" if c == 0 else "m", bold=r == 0 or r == 2)
f.line(4, 66, 258, 66, .8); f.save("31B-02")
ZB = 20e3 ** 2 / 10e6; IB = 10e6 / sqrt(3) / 20e3; assert ZB == 40 and abs(IB - 288.7) < .1 and abs(IB / .25 - 1155) < 1

f = Fig()
f.zigzag(20, 20, 52, 20, 5, 3); f.coil(62, 20, 96, 20, 6, 3.6); f.line(6, 20, 20, 20); f.line(52, 20, 62, 20); f.line(96, 20, 116, 20); f.dot(6, 20, 1.6); f.dot(116, 20, 1.6); f.dot(6, 52, 1.6); f.dot(116, 52, 1.6); f.line(6, 52, 116, 52); f.text(36, 12, "*R*", 8); f.text(79, 12, "*X*", 8); f.text(8, 39, "*V*_s", 8, "s"); f.text(114, 39, "*V*_r", 8, "e"); f.arrow(50, 30, 72, 30, .8); f.text(61, 40, "*I*", 8)
O = (134, 60); S = 88; I, th, R, XL = .32, radians(30), .35, .9; vr = 1 + 0j; ir = rect(I, -th); vs = vr + ir * (R + 1j * XL)
def P(z: complex):
    return (O[0] + S * z.real, O[1] - S * z.imag)
f.arrow(*O, *P(vr), 1.4); f.arrow(*O, *P(ir * 1.6), 1.1); f.arrow(*P(vr), *P(vr + ir * R), 1, s=4); f.arrow(*P(vr + ir * R), *P(vs), 1); f.arrow(*O, *P(vs), 1.4)
f.text(*(P(vr * .55)[0], P(vr)[1] + 9), "*V*_r", 8); f.text(P(vs * .55)[0] - 2, P(vs * .55)[1] - 5, "*V*_s", 8); f.text(P(ir * 1.6)[0] + 3, P(ir * 1.6)[1] + 7, "*I*", 8, "s"); f.text(P(vr + ir * R)[0] + 5, P(vr + ir * R)[1] + 4, "*R I*", 7.6, "s"); f.text(P(vs)[0] + 2, P(vs)[1] - 6, "*jX I*", 7.6, "m"); f.arc(*O, 26, 0, -30, .6); f.text(O[0] + 34, O[1] + 9.5, "θ", 7.5)
f.text(60, 72, f"example: *V*_s is {100 * (abs(vs) - 1):.0f}% higher", 7.2); f.text(60, 81, f"estimate {100 * I * (R * cos(th) + XL * sin(th)):.0f}%", 7.2); f.save("31B-03"); print("drop", abs(vs) - 1, I * (R * cos(th) + XL * sin(th)))

f = Fig()
a = f.graph((0, 180), (0, 1.12), "power angle δ [°]", "P / P_{max}", (0, 30, 60, 90, 120, 150, 180), (0, .5, 1))
f.rect(a.X(90), a.y, a.X(180) - a.X(90), a.h, "l", 0); a.curve(lambda d: sin(radians(d))); a.dots([(30, .5), (150, .5)], 2.2); a.hline(.5, 1, .6, 0, 150); a.text(35, .37, "normal: δ about 30°"); a.text(135, .92, "unstable:", "m", bold=True); a.text(118, .3, "more angle,\nless power", "m"); a.text(88, 1.03, "limit at 90°", "e"); f.save("31B-04")

f = Fig()
for x, y, s, t in ((26, 24, "1", "slack: sets *V*, δ"), (120, 24, "2", "generator: *P*, *V*"), (73, 72, "3", "load: *P*, *Q*")):
    f.node(x, y, 9, s, "g" if s == "1" else "w", 8, bold=True)
f.line(35, 24, 111, 24); f.line(31, 32, 66, 65); f.line(115, 32, 80, 65); f.text(73, 20, "*y*_{12}", 7.5); f.text(42, 55, "*y*_{13}", 7.5, "e"); f.text(104, 55, "*y*_{23}", 7.5, "s"); f.text(4, 10, "slack: *V*, δ", 7.2, "s"); f.text(144, 10, "generator: *P*, *V*", 7.2, "e"); f.text(73, 91, "load: *P*, *Q*", 7.2)
M = (("*y*_{12}+*y*_{13}", "−*y*_{12}", "−*y*_{13}"), ("−*y*_{12}", "*y*_{12}+*y*_{23}", "−*y*_{23}"), ("−*y*_{13}", "−*y*_{23}", "*y*_{13}+*y*_{23}"))
for r in range(3):
    for c in range(3):
        f.text(179 + 33 * c, 34 + 17 * r, M[r][c], 6.8)
for x, sg in ((162, 1), (260, -1)):
    f.poly([(x + 3 * sg, 23), (x, 23), (x, 74), (x + 3 * sg, 74)], 1)
f.text(212, 14, "*Y* =", 8); f.text(212, 87, "0 where no line exists", 7.2, ital=True); f.save("31B-05")

f = Fig()
A = rect(1, 2 * pi / 3); v0, v1, v2 = rect(.24, radians(40)), rect(.8, radians(-12)), rect(.36, radians(50)); va, vb, vc = v0 + v1 + v2, v0 + A * A * v1 + A * v2, v0 + A * v1 + A * A * v2
assert abs((va + A * vb + A * A * vc) / 3 - v1) < 1e-12 and abs((va + A * A * vb + A * vc) / 3 - v2) < 1e-12
sets = (("unbalanced", (va, vb, vc)), ("positive", (v1, A * A * v1, A * v1)), ("negative", (v2, A * v2, A * A * v2)), ("zero", (v0, v0, v0)))
for k, (s, vs3) in enumerate(sets):
    x, y = (30, 108, 178, 236)[k], 44
    f.text(x, 88, s, 7.5, bold=True)
    for j, v in enumerate(vs3):
        dx = (j - 1) * 6 if k == 3 else 0; X_, Y_ = x + dx + 27 * v.real, y - 27 * v.imag; f.arrow(x + dx, y, X_, Y_, 1.2, (0, 1, 2)[j], s=4)
        if k < 3:
            f.text(X_ + 6.5 * v.real / abs(v), Y_ + 2.5 - 6.5 * v.imag / abs(v), "abc"[j], 7.5, ital=True)
    if k < 3:
        f.text((73, 148, 208)[k], 47, "=+"[k > 0], 11)
f.save("31B-06"); print("sequence", [round(abs(v), 2) for v in (v0, v1, v2)])

f = Fig()
RX = .1; kap = 1.02 + .98 * exp(-3 * RX); tau = 1 / (2 * pi * 50 * RX) * 1000
def sc(t: float):
    return sin(2 * pi * t / 20 - pi / 2 + atan2(RX, 1) * 0) + exp(-t / tau)
a = f.graph((0, 120), (-1.2, 2.1), "time [ms]", "i / √2 I_k", (0, 20, 40, 60, 80, 100, 120), (-1, 0, 1, 2))
a.curve(sc, count=600); a.curve(lambda t: exp(-t / tau), dash=1); a.hline(0, 0, .5); pk = max(sc(t) for t in span(0, 20, 400)); a.dots([(10, pk)], 2.2); a.text(14, 1.82, f"peak κ = {kap:.2f} for *R*/*X* = 0.1"); a.text(66, 1.2, "direct part fades (dashed)", bg=True); f.save("31B-07"); print("kappa", kap, pk, tau)

f = Fig()
def idmt(m: float, tms: float):
    return tms * .14 / (m ** .02 - 1)
a = f.graph((100, 10000), (.05, 100), "current [A]", "time [s]", ((100, "100"), (1000, "1000"), (10000, "10 000")), ((.1, "0.1"), (1, "1"), (10, "10"), (100, "100")), logx=True, logy=True)
a.curve(lambda i: idmt(i / 200, .1), 215, 10000); a.curve(lambda i: idmt(i / 500, .15) , 540, 10000, dash=1)
isc = 3000; t1, t2 = idmt(isc / 200, .1), idmt(isc / 500, .15); a.vline(isc, 2, .6); f.arrow(a.X(isc), a.Y(t1), a.X(isc), a.Y(t2), .8, both=True, s=3.6)
a.text(2800, .36, f"{t2 - t1:.2f} s", "e", size=7); a.text(250, .16, "near the load (solid)", size=7); a.text(2800, 9, "near the source (dashed)", "e", size=7); a.text(3250, 45, "fault 3 kA", size=7); f.save("31B-08"); print("protection", t1, t2)
