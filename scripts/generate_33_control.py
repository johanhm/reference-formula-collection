"""Draw controller-design, modern-control and estimation figures (33C, 33D, 33E) by simulation."""

from __future__ import annotations

from collections.abc import Iterable
from math import cos, exp, pi, sin, sqrt

import numpy as np
from figkit import TALL, WIDE, Fig, Point, span
from scipy import linalg, signal

rng = np.random.default_rng(2)

# 33C-01 Cascade with feedforward.
f = Fig(WIDE)
y = 46
f.text(16, y + 3, "*r*", 9); f.arrow(22, y, 43, y); f.junction(48, y, "l+b−"); f.arrow(53, y, 74, y); f.box(74, y - 13, 62, 26, "outer PI\n(slow, speed)", "w", 7.5); f.arrow(136, y, 161, y); f.text(147, y - 5, "*i*_{ref}", 7.5)
f.junction(166, y, "l+b−"); f.arrow(171, y, 190, y); f.box(190, y - 13, 62, 26, "inner PI\n(fast, current)", "w", 7.5); f.arrow(252, y, 273, y); f.junction(278, y, "l+t+"); f.arrow(283, y, 304, y); f.box(304, y - 13, 62, 26, "actuator,\nwinding", "g", 7.5); f.arrow(366, y, 402, y); f.junction(407, y, "l+t−"); f.arrow(412, y, 430, y); f.box(430, y - 13, 58, 26, "inertia", "g", 7.5); f.arrow(488, y, 530, y); f.text(516, y - 5, "speed", 7.5)
f.flow([(384, y), (384, 80), (166, 80), (166, y + 5)]); f.dot(384, y); f.text(275, 76, "measured current", 7.5, ital=True); f.flow([(506, y), (506, 100), (48, 100), (48, y + 5)]); f.dot(506, y); f.text(275, 96, "measured speed", 7.5, ital=True)
f.flow([(30, y), (30, 12), (278, 12), (278, y - 5)]); f.dot(30, y); f.box(120, 3, 90, 18, "feedforward: inverse model", "w", 7.5); f.arrow(407, 14, 407, y - 5); f.text(407, 10, "load disturbance", 7.5)
f.save("33C-01")


def loop(kp: float, ki: float, kd: float, umax: float =1e9, aw: bool =False, T: float =30, r: float =1.0, dt: float =.005):
    """Unit-feedback PID on 1/((s+1)(0.4s+1)(0.2s+1))."""
    x = np.zeros(3); i_value = 0; out = list[tuple[float, float, float]](); ep = r
    for k in range(int(T / dt)):
        e = r - x[2]; d = (e - ep) / dt if k else 0; ep = e
        u0 = kp * e + ki * i_value + kd * d * (1 if k > 0 else 0); u = max(-umax, min(umax, u0))
        if not (aw and u != u0 and (u0 > 0) == (e > 0)):
            i_value += e * dt
        x = x + dt * np.array([(u - x[0]) / 1, (x[0] - x[1]) / .4, (x[1] - x[2]) / .2]); out.append((k * dt, x[2], u))
    return out


f = Fig()
a = f.graph((0, 12), (0, 1.6), "time [s]", "output", yt=(0, .5, 1, 1.5))
for i, g in enumerate(((1.0, 0, 0), (2.2, 1.7, 0), (3.6, 3.0, 1.15))):
    a.data([(t, y) for t, y, _ in loop(*g, T=12)][::10], dash=(2, 1, 0)[i])
a.hline(1, 1, .4); a.text(6, .22, "P only: error remains (dotted)"); a.text(4.6, 1.33, "PI: exact but slower (dashed)"); a.text(11.8, .75, "PID (solid)", "e"); f.save("33C-02")

f = Fig()
a = f.graph((0, 14), (0, 1.7), "time [s]", "output", yt=(0, .5, 1, 1.5))
for aw, d in ((False, 1), (True, 0)):
    a.data([(t, y) for t, y, _ in loop(3, 2.6, 0, umax=1.25, aw=aw, T=14)][::10], dash=d)
a.hline(1, 1, .4); a.text(4.4, 1.5, "integral keeps growing at the limit (dashed)", "s", 7); a.text(5.6, .7, "integral stopped (solid)"); f.save("33C-03")

f = Fig()
for i, (z, p, s) in enumerate(((1 / 3, 3, "lead: adds phase"), (3, 1 / 3, "lag: adds low-frequency gain"))):
    a = f.axes(32 + 124 * i, 14, 96, 26, (.03, 30), (-15, 25) if i == 0 else (-5, 25), "", "dB" if i == 0 else "", (), (0, 20), logx=True)
    def G(w: float, *, i: int = i, p: float = p, z: float = z):
        return (1j * w / z + 1) / (1j * w / p + 1) * (1 if i == 0 else 9)
    a.curve(lambda w: 20 * np.log10(abs(G(w)))); f.text(80 + 124 * i, 9, s, 7.5, bold=True)
    a = f.axes(32 + 124 * i, 48, 96, 26, (.03, 30), (-60, 60), "ω/ω_0", "phase" if i == 0 else "", ((.1, "0.1"), (1, "1"), (10, "10")), (-45, 0, 45), logx=True)
    a.curve(lambda w: np.degrees(np.angle(G(w))))
f.save("33C-04")

f = Fig()
a = f.graph((-5, 1), (-3, 3), "Re s", "Im s", yt=(-2, 0, 2))
f.rect(a.X(0), a.y, a.X(1) - a.X(0), a.h, "l", 0)
K = np.concatenate([np.linspace(0, 1, 60), np.linspace(1, 60, 500)])
prev = np.array([-4, -2, 0], complex); tr: list[list[Point]] = [[], [], []]
for k in K:
    rt = list(map(complex, np.roots([1, 6, 8, k]))); new = list[complex]()
    for p in prev:
        j = min(range(len(rt)), key=lambda q: abs(rt[q] - p)); new.append(rt.pop(j))
    prev = np.array(new)
    for q in range(3):
        tr[q].append((new[q].real, new[q].imag))
for q in tr:
    a.data([p for p in q if -5 <= p[0] <= 1], 1.2)
for p in (0, -2, -4):
    x, yy = a.X(p), a.Y(0); f.line(x - 3, yy - 3, x + 3, yy + 3, 1.2); f.line(x - 3, yy + 3, x + 3, yy - 3, 1.2)
a.dots([(0, sqrt(8)), (0, -sqrt(8))], 2, "w"); a.text(-.75, 2.35, "K = 48: limit", "e"); a.text(.5, -1.5, "unstable", "m"); a.text(-4.8, 1.6, "× = open-loop poles (K = 0)"); f.save("33C-05")

f = Fig()
a = f.graph((.02, 50), (-60, 60), "frequency ω [rad/s]", "|L| [dB]", ((.1, "0.1"), (1, "1"), (10, "10")), (-40, 0, 40), logx=True)
a.curve(lambda w: 20 * np.log10(abs(20 * (1j * w + .3) / (1j * w * (1j * w + 3) * (1j * w / 25 + 1)) * .6))); a.hline(0, 0, .5)
f.poly([(a.X(.02), a.Y(24)), (a.X(.25), a.Y(24)), (a.X(.25), a.y + a.h), (a.X(.02), a.y + a.h)], 0, 0, "h1", True); f.poly([(a.X(22), a.y), (a.X(50), a.y), (a.X(50), a.Y(-22)), (a.X(22), a.Y(-22))], 0, 0, "h1", True)
a.text(.45, 46, "stay above: follow, reject"); a.text(18, 28, "stay below: noise,\nmodel error", "e"); a.text(1.6, -36, "slope near −20 dB/decade\nat the crossover", "m"); f.save("33C-06")

f = Fig()
f.text(8, 33, "*r*", 9); f.arrow(13, 30, 27, 30); f.junction(32, 30, "l+b−"); f.arrow(37, 30, 52, 30); f.box(52, 18, 36, 24, "C(s)", "w", 8); f.arrow(88, 30, 128, 30); f.box(128, 18, 62, 24, "G(s) e^{−sτ}", "g", 8); f.arrow(190, 30, 246, 30); f.text(250, 24, "*y*", 9)
f.text(159, 12, "plant with delay", 7.5, ital=True); f.box(112, 56, 60, 22, "Ĝ(s)(1 − e^{−sτ})", "w", 7.5); f.flow([(104, 30), (104, 67), (112, 67)]) ; f.dot(104, 30); f.flow([(172, 67), (212, 67)]) ; f.junction(217, 67, "l+t+"); f.flow([(217, 30), (217, 62)]); f.dot(217, 30); f.flow([(217, 72), (217, 92), (32, 92), (32, 35)]); f.text(142, 88, "model predicts the output without delay", 7.5, ital=True); f.save("33C-07")

# ---- 33D
f = Fig()
f.text(8, 33, "*r*", 9); f.arrow(13, 30, 22, 30); f.box(22, 19, 24, 22, "*N*", "w", 9); f.arrow(46, 30, 61, 30); f.junction(66, 30, "l+b−"); f.arrow(71, 30, 104, 30); f.text(86, 25, "*u*", 8.5); f.box(104, 16, 78, 28, "ẋ = *A*x + *B*u", "g", 8.5); f.arrow(182, 30, 214, 30); f.box(214, 19, 22, 22, "*C*", "w", 9); f.arrow(236, 30, 256, 30); f.text(249, 25, "*y*", 8.5); f.flow([(198, 30), (198, 72), (150, 72)]); f.dot(198, 30); f.box(118, 61, 32, 22, "*K*", "w", 9); f.flow([(118, 72), (66, 72), (66, 35)]); f.text(202, 60, "all states x", 7.5, "s", ital=True); f.save("33D-01")

A = np.array([[0, 1], [0, 0]]); B = np.array([[0], [1]])
f = Fig()
a = f.graph((0, 5), (-1.2, 1.4), "time [s]", "position", yt=(-1, 0, 1))
x, xh, pts, est = np.array([1., 0.]), np.array([-1., 0.]), list[Point](), list[Point]()
Lg = signal.place_poles(A.T, np.array([[1.], [0.]]), [-4, -5]).gain_matrix.T
for k in range(1000):
    y_ = x[0]; u = np.array([-1.5 * x[0] - 1.6 * x[1]]); x, xh = x + .005 * (A @ x + B @ u), xh + .005 * (A @ xh + B @ u + (Lg @ [y_ - xh[0]])); pts.append((k * .005, x[0])); est.append((k * .005, xh[0]))
a.data(pts); a.data(est, dash=1); a.text(1.5, .72, "true state"); a.text(.5, -.85, "estimate starts wrong, then follows (dashed)"); f.save("33D-02")

f = Fig()
a = f.axes(34, 9, 92, 63, (0, 6), (-.2, 1.05), "time [s]", "position", (0, 2, 4, 6), (0, .5, 1)); b = f.axes(166, 9, 86, 63, (0, 6), (-3.4, .6), "time [s]", "effort u", (0, 2, 4, 6), (-3, -2, -1, 0))
for i, rho in enumerate((.1, 1, 10)):
    Kq = B.T @ linalg.solve_continuous_are(A, B, np.diag([1, 0]), np.array([[rho]])) / rho; x = np.array([1., 0.]); map_point, U = list[Point](), list[Point]()
    for k in range(1200):
        u = -(Kq @ x); map_point.append((k * .005, x[0])); U.append((k * .005, u[0])); x = x + .005 * (A @ x + B @ u)
    a.data(map_point, dash=i); b.data(U, dash=i)
b.text(1.6, -1.5, "R = 0.1 solid\nR = 1 dashed\nR = 10 dotted"); f.save("33D-03")

f = Fig()
a = f.graph((-5, 10), (0, 1.25), "time steps", "output", ((-5, "past"), (0, "now"), (10, "horizon")), ())
f.rect(a.X(0), a.y, a.X(10) - a.X(0), a.h, "l", 0); a.hline(1.0, 1); a.text(-4.8, .88, "target"); a.hline(1.14, 0, .6); f.rect(a.X(-5), a.Y(1.25), a.w, a.Y(1.14) - a.Y(1.25), "h1", 0)
a.data([(k, .12 + .27 * ((k + 5) / 5) ** 1.5) for k in span(-5, 0, 20)], 1.3); a.dots([(k, 1 - .61 * exp(-k * .42)) for k in range(11)], 1.8)
us = (.75, .75, .52, .4, .34, .3, .3, .3, .3, .3)
f.poly([p for k, v in enumerate(us) for p in ((a.X(k), a.Y(v * .6)), (a.X(k + 1), a.Y(v * .6)))], 1); a.text(9.8, .3, "planned inputs: use only the first", "e"); a.text(3.2, .66, "predicted outputs"); a.text(9.8, 1.165, "limit", "e", bold=True, bg=True); f.save("33D-04")

f = Fig()
a = f.axes(34, 6, 100, 66, (-2, 2), (-2, 2), "x_1", "x_2", (-1, 0, 1), (-1, 0, 1))
for r in (.5, 1, 1.5):
    f.poly([(a.X(r * cos(t)), a.Y(r * 1.15 * sin(t))) for t in span(0, 2 * pi, 80)], .5, 1)
x = np.array([1.55, .9]); map_point = list[Point]()
for k in range(1600):
    map_point.append((x[0], x[1])); x = x + .01 * np.array([x[1], -1.3 * x[0] - .55 * x[1]])
a.data(map_point, 1.2); a.dots([(0, 0)], 2)
f.text(148, 24, "dashed: levels of constant *V*", 7.5, "s"); f.text(148, 40, "every path crosses them inwards,\nso it must end at the origin", 7.5, "s"); f.text(148, 70, "like energy lost to friction", 7.5, "s", ital=True); f.save("33D-05")

f = Fig()
a = f.graph((-2, 2), (-2, 2), "error e", "rate of error", (-1, 0, 1), (-1, 0, 1))
a.curve(lambda e: -1.2 * e, dash=1); x = np.array([-1.7, .4]); map_point = list[Point]()
for k in range(5000):
    map_point.append((x[0], x[1])); s_ = x[1] + 1.2 * x[0]; x = x + .002 * np.array([x[1], -1.2 * x[1] - 3.2 * (1 if s_ > 0 else -1 if s_ < 0 else 0)])
a.data(map_point[::3], 1); a.dots([map_point[0], (0, 0)], 2); a.text(.75, -.45, "surface *s* = 0"); a.text(-1.05, 1.6, "1 reach the surface"); a.text(-.4, 1.0, "2 slide to zero"); f.save("33D-06")

f = Fig()
f.box(90, 8, 82, 22, "uncertainty Δ,  ‖Δ‖ ≤ 1", "g", 7.5); f.box(90, 46, 82, 24, "closed loop *M*(s)", "w", 8); f.flow([(172, 19), (206, 19), (206, 52), (172, 52)]); f.flow([(90, 52), (56, 52), (56, 19), (90, 19)]); f.arrow(236, 64, 172, 64); f.text(240, 60, "*w*", 9); f.arrow(90, 64, 26, 64); f.text(20, 60, "*z*", 9)
f.text(131, 86, "disturbance *w* in, error *z* out: keep the worst-case gain small", 7.5, ital=True); f.save("33D-07")

f = Fig()
f.text(8, 63, "*r*", 9); f.arrow(14, 60, 62, 60); f.box(62, 48, 52, 24, "controller", "w", 8); f.arrow(114, 60, 146, 60); f.text(130, 55, "*u*", 8.5); f.box(146, 48, 46, 24, "plant", "g", 8); f.arrow(192, 60, 252, 60); f.text(246, 54, "*y*", 9); f.box(62, 8, 52, 22, "adjustment", "w", 8); f.flow([(88, 30), (88, 48)]); f.text(93, 42, "gains", 7.5, "s"); f.flow([(222, 60), (222, 19), (114, 19)]); f.dot(222, 60); f.text(168, 14, "operating point or model error", 7.5, ital=True); f.flow([(222, 60), (222, 88), (76, 88), (76, 72)]); f.save("33D-08")

# ---- 33E Kalman filter
f = Fig(TALL)
f.text(132, 10, "The cycle", 9, bold=True)
f.box(18, 20, 228, 66, "", "l", r=5); f.text(132, 32, "1  Predict: move the belief with the model", 8.5, bold=True); f.text(132, 49, "x̂^{−} = *F* x̂ + *B* u", 9.5); f.text(132, 65, "*P*^{−} = *F P F*^T + *Q*", 9.5); f.text(132, 80, "uncertainty grows by the process noise *Q*", 7.5, ital=True)
f.box(18, 122, 228, 98, "", "w", r=5); f.text(132, 134, "2  Update: correct it with the measurement z", 8.5, bold=True); f.text(132, 151, "*K* = *P*^{−}*H*^T (*H P*^{−}*H*^T + *R*)^{−1}", 9.5); f.text(132, 168, "x̂ = x̂^{−} + *K* (z − *H* x̂^{−})", 9.5); f.text(132, 184, "*P* = (*I* − *K H*) *P*^{−}", 9.5); f.text(132, 198, "*K* near 0: trust the model.  *K* near *H*^{−1}: trust the sensor.", 7.5, ital=True); f.text(132, 212, "uncertainty shrinks", 7.5, ital=True)
f.arrow(96, 86, 96, 122, 1.4); f.arrow(168, 122, 168, 86, 1.4); f.text(90, 107, "prediction", 7.5, "e"); f.text(174, 107, "next step", 7.5, "s")
f.text(132, 238, "Example values for one dimension", 8.5, bold=True); f.text(132, 252, "prediction 20.0 ± 2.0, sensor 23.0 ± 1.0 (standard deviations)", 7.5); f.text(132, 265, "*K* = 4 / (4 + 1) = 0.8", 7.5); f.text(132, 278, "result 20 + 0.8 · 3 = 22.4 ± 0.89: better than either source", 7.5, bold=True)
f.line(262, 6, 262, 292, .5)
f.text(404, 10, "Two beliefs become one sharper belief", 9, bold=True)
def gaussian(x: float, m: float, s: float) -> float:
    return exp(-((x - m) / s) ** 2 / 2) / (s * sqrt(2 * pi))
a = f.axes(296, 20, 226, 92, (13, 28), (0, .5), "measured quantity", "belief", (15, 20, 25), ())
a.fill([(x, gaussian(x, 22.4, sqrt(.8))) for x in span(18, 27, 80)]); a.curve(lambda x: gaussian(x, 20, 2), dash=1); a.curve(lambda x: gaussian(x, 23, 1), dash=2); a.curve(lambda x: gaussian(x, 22.4, sqrt(.8)))
a.text(16.8, .15, "prediction", "e", 7.5); a.text(24.6, .24, "measurement", size=7.5); a.text(21.0, .42, "combined", "e", 7.5)
f.text(404, 152, "Tracking a car: position from a noisy sensor", 9, bold=True)
a = f.axes(296, 162, 226, 104, (0, 40), (-6, 90), "time step", "position [m]", (0, 10, 20, 30, 40), (0, 40, 80))
dt = 1.0; F_ = np.array([[1, dt], [0, 1]]); H = np.array([[1., 0]]); Q = .06 * np.array([[dt ** 4 / 4, dt ** 3 / 2], [dt ** 3 / 2, dt ** 2]]); Rm = 36.0
x = np.array([0., 2.]); xh, map_point = np.array([0., 0.]), np.diag([100., 25.]); T_, M_, E_, V_ = list[Point](), list[Point](), list[Point](), list[float]()
for k in range(41):
    if k:
        x = F_ @ x + np.array([.5, 1]) * rng.normal(0, .24)
    z = x[0] + rng.normal(0, 6); xh, map_point = F_ @ xh if k else xh, F_ @ map_point @ F_.T + Q if k else map_point
    S_ = (H @ map_point @ H.T)[0, 0] + Rm; Kk = (map_point @ H.T)[:, 0] / S_; xh = xh + Kk * (z - xh[0]); map_point = (np.eye(2) - np.outer(Kk, H[0])) @ map_point
    T_.append((k, x[0])); M_.append((k, z)); E_.append((k, xh[0])); V_.append(1.96 * sqrt(map_point[0, 0]))
f.poly([(a.X(k), a.Y(min(v + s, 90))) for (k, v), s in zip(E_, V_)] + [(a.X(k), a.Y(max(v - s, -6))) for (k, v), s in reversed(list(zip(E_, V_)))], 0, 0, "#e2e2e2", True)
a.data(T_, .8, 1); a.dots([p for p in M_ if -6 < p[1] < 90], 1.5, "w"); a.data(E_, 1.3)
a.text(1, 80, "circles: measurements", size=7.5); a.text(1, 71, "solid: estimate, dashed: truth", size=7.5); a.text(39, 4, "gray: 95% range", "e", 7.5)
def rms(s: Iterable[Point]):
    return sqrt(np.mean([(p[1] - q[1]) ** 2 for p, q in zip(s, T_)][5:]))
f.text(404, 295, f"typical error: sensor {rms(M_):.1f} m, filter {rms(E_):.1f} m; the speed is estimated as well", 7.5)
f.save("33E-01")
print(f"Kalman example rms: sensor {rms(M_):.2f} m, filter {rms(E_):.2f} m")

f = Fig()
f.text(6, 25, "gyro rate", 7.5, "s"); f.arrow(44, 22, 62, 22); f.box(62, 11, 34, 22, "∫ dt", "w", 8); f.arrow(96, 22, 116, 22); f.box(116, 11, 58, 22, "high-pass", "w", 8); f.flow([(174, 22), (206, 22), (206, 42)]); f.text(6, 73, "accelerometer", 7.5, "s"); f.arrow(58, 70, 116, 70); f.box(116, 59, 58, 22, "low-pass", "w", 8); f.flow([(174, 70), (206, 70), (206, 52)]); f.junction(206, 47); f.arrow(211, 47, 250, 47); f.text(232, 42, "angle", 8)
f.text(145, 45, "both with the same τ", 7.5, ital=True); f.text(80, 45, "drifts slowly", 7, ital=True); f.text(80, 91, "noisy, but right on average", 7, ital=True); f.save("33E-02")

f = Fig()
a = f.graph((-2, 3), (-1, 4.4), "state x", "measurement h(x)", yt=(0, 2, 4))
def h(x: float):
    return .45 * x * x + .4 * x
a.curve(h); a.curve(lambda x: h(1.2) + (.9 * 1.2 + .4) * (x - 1.2), -.2, 2.9, dash=1); a.dots([(1.2, h(1.2))], 2.2)
for x in (.3, 1.2, 2.1):
    a.dots([(x, -.7)], 2, "w"); f.arrow(a.X(x), a.Y(-.55), a.X(x), a.Y(h(x)) + 3, .5, 2, s=3)
a.text(-1.9, 3.3, "EKF: straight line at the\nestimate (dashed)"); a.text(-.2, -.8, "UKF: send chosen points", "e"); f.save("33E-03")

f = Fig()
pw = rng.normal(0, 1, 70)
for i, (s, y0) in enumerate((("move", 16), ("weigh", 44), ("resample", 72))):
    f.text(8, y0 + 8, s, 8, "s", bold=True); f.line(56, y0 + 10, 252, y0 + 10, .5)
def X(v: float):
    return 152 + 30 * v
def like(v: float):
    return exp(-((v - 1.1) / .35) ** 2 / 2) + .75 * exp(-((v + 1.2) / .3) ** 2 / 2)
W_ = np.array([like(v) for v in pw]) + 1e-6
for v, w_ in zip(pw, W_):
    f.dot(X(v), 21, 1.3); f.circle(X(v), 50, .5 + 3 * w_, "g", .5)
for v in rng.choice(pw, 70, p=W_ / W_.sum()):
    f.dot(X(v + rng.normal(0, .07)), 77 + rng.uniform(-3, 3), 1.3)
f.poly([(X(v), 40 - 8 * like(v)) for v in span(-3, 3, 100)], .7, 1); f.save("33E-04")

f = Fig()
f.box(150, 10, 60, 24, "plant", "g", 8); f.box(150, 58, 60, 24, "Kalman filter", "w", 7.5); f.box(50, 58, 56, 24, "gain −*K*", "w", 8); f.flow([(210, 22), (238, 22), (238, 70), (210, 70)]); f.text(228, 17, "*y*", 8.5); f.arrow(150, 70, 106, 70); f.text(128, 65, "x̂", 9); f.flow([(50, 70), (26, 70), (26, 22), (150, 22)]); f.text(86, 17, "*u*", 8.5); f.flow([(130, 22), (130, 48), (166, 48), (166, 58)], .7, 1); f.dot(130, 22); f.arrow(180, 1, 180, 10, .7); f.text(186, 7, "noise", 7, "s"); f.save("33E-05")
