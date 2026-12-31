"""Draw robotics, drive (46A) and embedded-system (46B) figures; schedules, CRC and kinematics are computed."""

from __future__ import annotations

from math import atan2, cos, exp, pi, sin, sqrt

import numpy as np
from figkit import WIDE, Fig, Point, span
from numpy.typing import NDArray

f = Fig(WIDE)
y1, y2 = 30, 66
f.text(8, y1 + 3, "*n*_{ref}", 8.5, "s"); f.arrow(28, y1, 43, y1); f.junction(48, y1, "l+b−"); f.arrow(53, y1, 66, y1); f.box(66, y1 - 11, 44, 22, "speed PI", "w", 7.5); f.arrow(110, y1, 135, y1); f.text(122, y1 - 5, "*i*_{q,ref}", 7.5); f.junction(140, y1, "l+b−"); f.arrow(145, y1, 158, y1); f.box(158, y1 - 11, 44, 22, "current PI", "w", 7.5)
f.text(98, y2 + 3, "*i*_{d,ref} = 0", 7.5); f.arrow(120, y2, 135, y2); f.junction(140, y2, "l+b−"); f.arrow(145, y2, 158, y2); f.box(158, y2 - 11, 44, 22, "current PI", "w", 7.5)
f.arrow(202, y1, 228, y1); f.text(214, y1 - 5, "*v*_q", 7.5); f.arrow(202, y2, 228, y2); f.text(214, y2 - 5, "*v*_d", 7.5); f.box(228, 18, 40, 60, "inverse\nPark\n(rotate\nback)", "w", 7.5); f.arrow(268, 48, 286, 48); f.box(286, 34, 48, 28, "pulse-width\nmodulation", "w", 7.5); f.arrow(334, 48, 352, 48); f.box(352, 34, 46, 28, "three-phase\ninverter", "g", 7.5)
for d in (-7, 0, 7):
    f.line(398, 48 + d, 432, 48 + d, .9)
f.circle(450, 48, 19, "g", 1.1); f.text(450, 45, "motor", 7.5); f.text(450, 55, "M 3~", 7.5); f.line(469, 48, 484, 48, 1.6); f.box(484, 37, 34, 22, "encoder", "w", 7.2)
f.dot(410, 48, 1.4); f.dot(420, 55, 1.4); f.flow([(410, 48), (410, 96), (334, 96)]); f.line(420, 55, 420, 96); f.line(420, 96, 410, 96); f.box(252, 84, 82, 22, "Clarke, Park: to d, q", "w", 7.5); f.flow([(252, 90), (124, 90), (124, 82), (140, 82), (140, 71)]) ; f.text(190, 87, "*i*_d", 7.5); f.flow([(252, 101), (116, 101), (116, 50), (140, 50), (140, 35)]); f.text(190, 99, "*i*_q", 7.5)
f.flow([(501, 59), (501, 109), (293, 109), (293, 106)], .7, 1); f.text(478, 105, "angle θ", 7.5); f.flow([(501, 37), (501, 6), (48, 6), (48, 25)]); f.text(275, 9, "speed *n*", 7.5, bg=True); f.save("46A-01")

f = Fig()
def frame(x: float, y: float, a: float, s: str, n: str):
    f.arrow(x, y, x + 30 * cos(a), y - 30 * sin(a), 1.2); f.arrow(x, y, x - 30 * sin(a), y - 30 * cos(a), 1.2); f.text(x + 36 * cos(a), y - 36 * sin(a) + 3, "*x*_" + n, 8.5); f.text(x - 36 * sin(a), y - 36 * cos(a) + 3, "*y*_" + n, 8.5); f.dot(x, y)
frame(30, 78, 0, "", "A"); frame(116, 62, .5, "", "B"); f.arrow(30, 78, 113, 62.6, .8, 1); f.text(66, 62, "shift *p*", 7.5); f.arc(116, 62, 20, -28, 0, .7); f.line(116, 62, 146, 62, .5, 1); f.text(150, 58, "θ", 8.5, "s"); f.text(176, 26, "a point known in frame B\nis converted to frame A", 7.5, "s"); f.text(176, 58, "a chain of joints is a\nproduct of matrices", 7.5, "s"); f.save("46A-02")

L1, L2 = 40, 32
def fk(a: float, b: float):
    return ((L1 * cos(a), L1 * sin(a)), (L1 * cos(a) + L2 * cos(a + b), L1 * sin(a) + L2 * sin(a + b)))
f = Fig(); x0, y0 = 34, 82; px, py = 52, 30; c2 = (px ** 2 + py ** 2 - L1 ** 2 - L2 ** 2) / (2 * L1 * L2)
f.arc(x0, y0, L1 + L2, -1, 90, .5, 1)
for sg, d in ((1, 0), (-1, 1)):
    b = sg * np.arccos(c2); a_ = atan2(py, px) - atan2(L2 * sin(b), L1 + L2 * cos(b)); e, h = fk(a_, b); assert abs(h[0] - px) + abs(h[1] - py) < 1e-9
    f.poly([(x0, y0), (x0 + e[0], y0 - e[1]), (x0 + h[0], y0 - h[1])], 2.2 if d == 0 else 1.2, d); f.circle(x0 + e[0], y0 - e[1], 3, "w")
    if sg == 1:
        f.arc(x0, y0, 16, 0, a_ * 180 / pi, .7); f.text(x0 + 21, y0 - 1, "θ_1", 7.5, "s"); f.line(x0 + e[0], y0 - e[1], x0 + e[0] + 18 * cos(a_), y0 - e[1] - 18 * sin(a_), .5, 1)
f.circle(x0, y0, 4, "g"); f.dot(x0 + px, y0 - py, 3); f.text(x0 + px + 6, y0 - py - 3, "(*x*, *y*)", 8, "s"); f.line(18, 86, 120, 86, .8); f.text(136, 22, "one target, two solutions:", 7.5, "s", bold=True); f.text(136, 36, "solid and dashed elbow", 7.5, "s"); f.text(136, 56, "dashed arc: limit of reach;\nthere the arm is stretched\nand loses one direction", 7.5, "s"); f.save("46A-03")

f = Fig(); x0, y0 = 26, 76; S = 1.35
f.line(16, y0, 150, y0, .6)
for a_, b in ((1.25, -1.75), (.98, -1.2), (.52, -.35)):
    e, h = fk(a_, b); f.poly([(x0, y0), (x0 + S * e[0], y0 - S * e[1]), (x0 + S * h[0], y0 - S * h[1])], 1, 0); f.circle(x0 + S * e[0], y0 - S * e[1], 2, "w", .8)
    J = np.array([[-h[1], -L2 * sin(a_ + b)], [h[0], L2 * cos(a_ + b)]]); U, s, _ = np.linalg.svd(J); k = .3
    f.poly([(x0 + S * h[0] + k * v[0], y0 - S * h[1] - k * v[1]) for v in ((U @ np.diag(s) @ np.array([cos(t), sin(t)])) for t in span(0, 2 * pi, 80))], .9, 0, None, True); f.dot(x0 + S * h[0], y0 - S * h[1], 1.6)
f.circle(x0, y0, 3.5, "g"); f.text(160, 24, "ellipse: hand speeds for\nunit joint speeds", 7.5, "s"); f.text(160, 52, "flat ellipse: near a singular\npose, one direction needs\nvery fast joints", 7.5, "s"); f.save("46A-04")

f = Fig()
tt = np.linspace(0, 4, 801); acc = np.where(tt < 1, 1, np.where(tt > 3, -1, 0.0)); vel = np.where(tt < 1, tt, np.where(tt > 3, 4 - tt, 1))
def smooth(u: NDArray[np.float64]):
    return .5 - .5 * np.cos(pi * np.clip(u, 0, 1))
vs = np.where(tt < 1, smooth(tt), np.where(tt > 3, smooth(4 - tt), 1)); acs = np.gradient(vs, tt)
a = f.axes(40, 4, 116, 26, (0, 4), (0, 1.25), "", "speed", (0, 1, 2, 3, 4), ((1, "*v*"),)); a.data(list(zip(tt, vel))); a.data(list(zip(tt, vs)), 1, 1)
a = f.axes(40, 41, 116, 30, (0, 4), (-1.9, 1.9), "time [s]", "accel.", (0, 1, 2, 3, 4), ((-1, "−*a*"), (1, "*a*"))); a.data(list(zip(tt, acc))); a.data(list(zip(tt, acs)), 1, 1); a.hline(0, 0, .4)
f.text(168, 18, "solid: trapezoid, sudden\nforce at the corners", 7.5, "s"); f.text(168, 48, "dashed: smooth start and\nstop, needs 57% more\npeak acceleration", 7.5, "s"); f.save("46A-05")

f = Fig()
cyc = ((0, .2, 6), (.2, .7, 1.5), (.7, .9, -3), (.9, 1.2, 0)); rms = sqrt(sum((b - a_) * T * T for a_, b, T in cyc) / 1.2)
a = f.graph((0, 1.2), (-4, 7), "time in cycle [s]", "torque [N·m]", (0, .2, .7, .9, 1.2), (-3, 0, 1.5, 6))
for s_, e_, period in cyc:
    a.fill([(s_, period), (e_, period)], 0, "g")
a.data([q for s_, e_, T in cyc for q in ((s_, T), (e_, T))], 1.3); a.hline(0, 0, .5); a.hline(rms, 1, .9); a.text(1.18, rms + .45, f"rms {rms:.1f} N·m: heating limit", "e"); a.text(.22, 5.9, "peak 6 N·m: magnetic and current limit"); f.save("46A-06")

f = Fig()
def sq(t: float, ph: float):
    return 1 if (t - ph) % 1 < .5 else 0
for j, (n, ph) in enumerate((("A", 0), ("B", .25))):
    y0 = 28 + 26 * j; f.text(20, y0 - 4, n, 9, "e", bold=True); f.poly([(28 + 34 * t, y0 - 14 * sq(t, ph)) for t in np.linspace(0, 3.99, 800)], 1.2)
for k in range(16):
    x = 28 + 34 * (k * .25); f.line(x, 62, x, 70, 1)
f.text(20, 69, "count", 7.5, "e"); f.text(96, 84, "4 counts per line period", 7.5, ital=True); f.text(172, 22, "B lags A by 90°: forward", 7.5, "s"); f.text(172, 34, "B leads A by 90°: backward", 7.5, "s"); f.text(172, 58, "1000 lines: 4000 counts,\n0.09° per count", 7.5, "s", bold=True); f.save("46A-07")

# ---- 46B
f = Fig()
x, u = 16, 14.4
for n, s, fl in ((1, "", "k"), (7, "propagation", "w"), (5, "phase 1", "g"), (3, "phase 2", "w")):
    f.rect(x, 30, n * u, 22, fl, 1); f.text(x + n * u / 2, 44, s, 7.5); x += n * u
for k in range(17):
    f.line(16 + k * u, 52, 16 + k * u, 56, .5)
xs = 16 + 13 * u; f.arrow(xs, 14, xs, 30, 1.3); f.text(xs, 11, "sample point: 13/16 = 81%", 7.5, bold=True); f.text(20, 24, "sync", 7.5); f.arrow(16, 66, 16 + 16 * u, 66, .7, both=True, s=3); f.text(131, 77, "one bit = 16 time quanta of 125 ns = 2 µs", 7.5); f.text(131, 90, "bit rate 500 kbit/s", 7.5, bold=True); f.save("46B-01")

A, B = "10110100", "10011010"; bus, lost = "", None
for i, (p, q) in enumerate(zip(A, B)):
    bus += str(min(int(p) if lost is None else 1, int(q)))
    if lost is None and int(p) > int(bus[-1]): lost = i
assert bus == B and lost == 2
f = Fig()
for j, (n, s) in enumerate((("node A", A), ("node B", B), ("bus", bus))):
    y0 = 26 + 27 * j; f.text(44, y0 - 3, n, 7.5, "e", bold=(j == 2)); pts = list[Point]()
    for i, c in enumerate(s):
        v = int(c) if not (j == 0 and i > lost) else 1; pts += [(50 + 16 * i, y0 - 13 * v), (66 + 16 * i, y0 - 13 * v)]
    if j == 0:
        f.poly(pts[:2 * lost + 2], 1.4); f.poly(pts[2 * lost + 1:], .8, 1)
    else:
        f.poly(pts, 1.4)
    if j != 0:
        for i, c in enumerate(s):
            f.text(58 + 16 * i, y0 - 3.5 if c == "1" else y0 - 4, c, 6.5)
f.line(50 + 16 * (lost + 1), 6, 50 + 16 * (lost + 1), 84, .6, 2); f.text(184, 20, "A sends 1, reads 0:\nstops, retries later", 7.2, "s"); f.text(184, 50, "B never notices", 7.2, "s"); f.text(184, 74, "0 is dominant:\nlowest identifier wins", 7.2, "s", bold=True); f.save("46B-02")

f = Fig()
rows = (("I²C", "0.1–5 Mbit/s", "2, shared clock", "sensors on one board"), ("SPI", "10–100 Mbit/s", "3 + 1 per device", "memory, converters"), ("UART", "to about 5 Mbit/s", "2, no clock", "debug, modules"), ("LIN", "20 kbit/s", "1", "doors, seats, lamps"), ("CAN", "1 Mbit/s", "2, twisted pair", "vehicle, machines"), ("CAN FD", "5–8 Mbit/s data", "2, twisted pair", "newer vehicles"), ("Ethernet T1", "10 Mbit/s–10 Gbit/s", "2, twisted pair", "cameras, backbone"))
cx = (6, 58, 126, 190)
for x, s in zip(cx, ("bus", "data rate", "signal wires", "typical use")):
    f.text(x, 9, s, 7.5, "s", bold=True)
f.line(4, 12.5, 258, 12.5, .7)
for i, r in enumerate(rows):
    y = 22 + 11.4 * i
    for x, s in zip(cx, r):
        f.text(x, y, s, 7.2, "s", bold=(x == 6))
    f.line(4, y + 3, 258, y + 3, .25)
f.save("46B-03")

f = Fig()
a = f.graph((0, 2), (0, 1.08), "time [µs]", "voltage / V_{DD}", (0, .5, 1, 1.5, 2), (0, .3, .7, 1))
for R, d in ((2.2, 0), (10, 1)):
    a.curve(lambda t, *, R = R: 1 - exp(-t / (R * .2)), dash=d)
a.hline(.3, 2, .5); a.hline(.7, 2, .5); a.text(.95, .8, "2.2 kΩ: rises in 0.37 µs"); a.text(.95, .2, "10 kΩ (dashed): 1.7 µs, too slow\nfor 100 kbit/s (limit 1 µs)"); f.save("46B-04"); print("rise", .8473 * 2.2 * .2, .8473 * 10 * .2, "Rmax 1us/200pF", 1e-6 / (.8473 * 200e-12))

tasks = ((4, 1), (6, 1), (12, 3)); rem, run = [0] * 3, list[int | None]()
for t in range(12):
    for i, (period, c_value) in enumerate(tasks):
        if t % period == 0: rem[i] += c_value
    k = next((i for i in range(3) if rem[i]), None)
    if k is not None: rem[k] -= 1
    run.append(k)
assert not any(rem)
f = Fig()
def X(t: float):
    return 62 + 16 * t
for i, (period, c_value) in enumerate(tasks):
    y0 = 24 + 21 * i; f.text(56, y0 - 3, f"{c_value} ms every {period} ms", 7, "e"); f.line(X(0), y0, X(12), y0, .6)
    for t in range(0, 13, period): f.arrow(X(t), y0 - 15, X(t), y0, .7, s=3)
    for t, k in enumerate(run):
        if k == i: f.rect(X(t), y0 - 9, 16, 9, ("g", "gg", "g")[i], .8)
for t in range(0, 13, 2): f.text(X(t), 77, str(t), 7)
f.text(158, 91, f"time [ms]; load {sum(C / T for T, C in tasks) * 100:.0f}%, every deadline met", 7.5); f.save("46B-05")

f = Fig()
bits = "00101100"; val = int(bits, 2) / 16
for i, c in enumerate(bits):
    f.rect(30 + 24 * i, 20, 24, 20, "gg" if i == 0 else "w" if i < 4 else "g", 1); f.text(42 + 24 * i, 34, c, 10); f.text(42 + 24 * i, 53, ("−8", "4", "2", "1", "½", "¼", "⅛", "1/16")[i], 7.5)
f.text(42, 14, "sign", 7.5); f.text(90, 14, "integer bits", 7.5); f.text(174, 14, "fraction bits", 7.5); f.line(126, 16, 126, 44, 1.8); f.text(126, 72, f"2 + ½ + ¼ = {val:g},  stored as {int(bits, 2)} = {val:g} · 2^4", 8.5, bold=True); f.text(126, 88, "range −8 to 7.9375, step 0.0625", 7.5); f.save("46B-06")

f = Fig()
msg, g_ = "1101", "1011"; row = list(msg + "000"); steps = list[tuple[int, str]]()
for i in range(4):
    if row[i] == "1":
        steps.append((i, "".join(row))); row = [str(int(c) ^ int(g_[k - i])) if i <= k < i + 4 else c for k, c in enumerate(row)]
rem_ = "".join(row)[-3:]; y = 9
f.text(12, y, "message + 000", 7.5, "s"); f.text(12, y + 13, "divide (XOR)", 7.5, "s")
for i, s in steps:
    for k, c in enumerate(s):
        if k >= i: f.text(92 + 11 * k, y, c, 8.5)
    for k, c in enumerate(g_): f.text(92 + 11 * (i + k), y + 9, c, 8.5, ital=True)
    f.line(87 + 11 * i, y + 11.5, 97 + 11 * (i + 3), y + 11.5, .6); y += 18.5
for k, c in enumerate(rem_): f.text(92 + 11 * (4 + k), y, c, 8.5, bold=True)
f.text(180, 20, "generator 1011", 7.5, "s"); f.text(180, 32, "= *x*^3 + *x* + 1", 7.5, "s"); f.text(180, 56, f"remainder {rem_}", 7.5, "s", bold=True); f.text(180, 70, f"send {msg} {rem_}", 7.5, "s", bold=True); f.text(180, 84, "receiver: remainder 0", 7.5, "s"); print("CRC", rem_, len(steps), y); f.save("46B-07")

f = Fig()
name = {10: "D", 9: "C", 8: "B", 7: "A"}; fill = {10: "#8a8a8a", 9: "#b4b4b4", 8: "#d6d6d6", 7: "#efefef"}
for s in (1, 2, 3):
    bx = 40 + 72 * (s - 1); f.text(bx + 31, 9, ("S1 light", "S2 severe", "S3 fatal")[s - 1], 7.5, bold=True)
    for c in (1, 2, 3):
        f.text(bx + 21 * c - 11, 90, f"C{c}", 7)
        for e in (1, 2, 3, 4):
            t = s + c + e; f.rect(bx + 21 * (c - 1), 13 + 17 * (e - 1), 21, 17, fill.get(t, "#ffffff"), .5); f.text(bx + 21 * c - 10.5, 24.5 + 17 * (e - 1), name.get(t, "QM"), 7.5, bold=t in name)
for e in (1, 2, 3, 4): f.text(34, 24.5 + 17 * (e - 1), f"E{e}", 7.5, "e")
f.save("46B-08")
