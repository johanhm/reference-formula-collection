"""Draw the feedback control and system identification figures (33A, 33B) from simulated systems."""

from __future__ import annotations

from cmath import exp as cexp
from collections.abc import Callable
from math import cos, exp, log10, pi, sin, sqrt
from typing import cast

import numpy as np
from figkit import Fig, Point, span
from numpy.typing import NDArray

rng = np.random.default_rng(3)

# ---------------------------------------------------------------- 33A Feedback control
f = Fig()
y = 34
f.text(4, y - 4, "*r*", 8, "s"); f.arrow(4, y, 25, y); f.junction(30, y, "l+b-"); f.arrow(35, y, 62, y); f.text(48, y - 5, "*e*", 8); f.box(62, y - 11, 44, 22, "controller *C*", "g", 7); f.arrow(106, y, 129, y); f.text(116, y - 5, "*u*", 8); f.junction(134, y); f.arrow(139, y, 160, y); f.box(160, y - 11, 38, 22, "plant *G*", "g", 7); f.arrow(198, y, 256, y); f.text(250, y - 5, "*y*", 8); f.arrow(134, 10, 134, y - 5); f.text(139, 14, "disturbance *d*", 7.3, "s")
f.dot(218, y, 1.7); f.arrow(218, y, 218, 63); f.junction(218, 68); f.arrow(250, 68, 223, 68); f.text(251, 80, "sensor noise *n*", 7.3, "e"); f.flow([(213, 68), (30, 68), (30, y + 5)]); f.text(118, 64, "measured value", 7.3, ital=True); f.save("33A-01")

f = Fig()
f.text(43, 10, "series", 7.6, bold=True); f.arrow(2, 26, 12, 26); f.box(12, 17, 24, 18, "*G*_1", "g", 7.5); f.arrow(36, 26, 48, 26); f.box(48, 17, 24, 18, "*G*_2", "g", 7.5); f.arrow(72, 26, 84, 26); f.text(43, 84, "*G*_1 *G*_2", 8.5)
f.text(131, 10, "parallel", 7.6, bold=True); f.arrow(98, 34, 118, 34); f.dot(106, 34, 1.6); f.box(118, 25, 24, 18, "*G*_1", "g", 7.5); f.flow([(106, 34), (106, 60), (118, 60)]); f.box(118, 51, 24, 18, "*G*_2", "g", 7.5); f.arrow(142, 34, 152, 34); f.junction(157, 34); f.flow([(142, 60), (157, 60), (157, 39)]); f.arrow(162, 34, 170, 34); f.text(131, 84, "*G*_1 + *G*_2", 8.5)
f.text(221, 10, "feedback", 7.6, bold=True); f.arrow(182, 34, 190, 34); f.junction(195, 34, "b-"); f.arrow(200, 34, 209, 34); f.box(209, 25, 24, 18, "*G*", "g", 7.5); f.arrow(233, 34, 258, 34); f.dot(246, 34, 1.6); f.flow([(246, 34), (246, 60), (233, 60)]); f.box(209, 51, 24, 18, "*H*", "g", 7.5); f.flow([(209, 60), (195, 60), (195, 39)]); f.text(221, 84, "*G* / (1 + *G H*)", 8.5)
f.line(90, 14, 90, 86, .4, 2); f.line(176, 14, 176, 86, .4, 2); f.save("33A-02")

f = Fig()
a = f.graph((0, 5), (0, 1.12), "time t / τ", "y / K", ((0, "0"), (1, "1"), (2, "2"), (3, "3"), (4, "4"), (5, "5")), (0, .5, 1))
a.curve(lambda t: 1 - exp(-t)); f.line(a.X(0), a.Y(0), a.X(1), a.Y(1), .7, 1); a.hline(1, 1, .6)
for t, s in ((1, "63%"), (2, "86%"), (3, "95%"), (4, "98%")):
    v = 1 - exp(-t); a.vline(t, 2, .5); a.dots([(t, v)], 2.2); a.text(t + .06, v - .14, s)
a.text(1.12, .2, "the first tangent meets the final value at *t* = τ", size=7, bg=True); f.save("33A-03")

f = Fig()
def step2(z: float, w: float =1) -> Callable[[float], float]:
    if z < 1:
        d = sqrt(1 - z * z); return lambda t: 1 - exp(-z * w * t) * (cos(w * d * t) + z / d * sin(w * d * t))
    return lambda t: 1 - exp(-w * t) * (1 + w * t)
Z = .3; g = step2(Z); mp = exp(-pi * Z / sqrt(1 - Z * Z)); tp = pi / sqrt(1 - Z * Z); assert abs(g(tp) - 1 - mp) < 1e-9
ts = max(t for t in span(0, 20, 4000) if abs(g(t) - 1) > .02)
a = f.graph((0, 18), (0, 1.55), "time ω_n t", "y / final value", (0, 5, 10, 15), (0, .5, 1))
f.rect(a.X(0), a.Y(1.05), a.w, a.Y(.95) - a.Y(1.05), "g", 0); a.curve(g, count=400); a.curve(step2(1), dash=1); a.curve(step2(.7), dash=2); a.dots([(tp, g(tp))], 2.2)
f.arrow(a.X(tp), a.Y(1), a.X(tp), a.Y(g(tp)) + 2.5, .8, both=True, s=3.6); a.text(tp + .35, 1.42, "overshoot 37%"); a.text(6.7, .45, "damping ζ = 0.3 (solid), 0.7 (dotted),\n1 (dashed)"); a.text(17.9, 1.12, "±5% band", "e", size=7); f.save("33A-04"); print("overshoot", mp, "ts 2%", ts, "4/zeta", 4 / Z, "zeta .7", exp(-pi * .7 / sqrt(.51)))

f = Fig()
f.poly([(20, 8), (76, 8), (76, 80), (20, 80)], 0, 0, "g"); f.arrow(12, 44, 122, 44, .7); f.arrow(76, 84, 76, 5, .7); f.text(118, 54, "Re *s*", 7.3); f.text(81, 11, "Im *s*", 7.3, "s")
def cross(x: float, y: float):
    f.line(x - 2.8, y - 2.8, x + 2.8, y + 2.8, 1.3); f.line(x - 2.8, y + 2.8, x + 2.8, y - 2.8, 1.3)
for x, y in ((36, 44), (58, 26), (58, 62)):
    cross(x, y)
f.line(76, 44, 58, 26, .6, 1); f.text(49, 74, "stable", 7.6, "m", bold=True); f.text(100, 74, "unstable", 7.6, "m", bold=True); f.text(36, 37, "fast", 7); f.text(54, 20, "oscillating", 7, "m")
f.arrow(136, 44, 256, 44, .7); f.arrow(196, 86, 196, 3, .7); f.circle(196, 44, 33, "g", 1); f.line(163, 44, 229, 44, .7); f.line(196, 11, 196, 77, .7); f.text(246, 54, "Re *z*", 7.3); f.text(201, 8, "Im *z*", 7.3, "s"); f.text(231, 40, "1", 7.3, "s"); f.text(180, 60, "stable", 7.6, "m", bold=True); f.text(244, 74, "unstable", 7.6, "m", bold=True)
Ts = .02
for x, y in ((36, 44), (58, 26), (58, 62)):
    q = cexp(complex(x - 76, 44 - y) * Ts); cross(196 + 33 * q.real, 44 - 33 * q.imag)
f.save("33A-05")

KB = 1.5
def L(w: float):
    return KB / (1j * w * (1 + 1j * w) * (1 + 1j * w / 8))
ws = np.logspace(-2, 3, 200001); Lw = KB / (1j * ws * (1 + 1j * ws) * (1 + 1j * ws / 8)); mag = np.abs(Lw); ph = np.degrees(np.unwrap(np.angle(Lw)))
wc = ws[np.argmin(abs(mag - 1))]; w180 = ws[np.argmin(abs(ph + 180))]; pm = 180 + float(np.interp(float(wc), ws, ph)); gm = 1 / float(np.interp(float(w180), ws, mag)); print("wc", wc, "w180", w180, "PM", pm, "GM", gm, 20 * log10(gm))
f = Fig()
tk = ((.1, ""), (1, ""), (10, "")); a = f.axes(38, 5, 214, 32, (.1, 30), (-50, 45), "", "gain [dB]", ((.1, ""), (1, ""), (10, "")), (-40, 0, 40), logx=True); a.curve(lambda w: 20 * log10(abs(L(w)))); a.hline(0, 0, .6)
b = f.axes(38, 44, 214, 32, (.1, 30), (-270, -80), "", "phase [°]", ((.1, "0.1"), (1, "1"), (10, "10")), ((-270, "−270"), (-180, "−180"), (-90, "−90")), logx=True); b.data([(w, np.interp(float(w), ws, ph)) for w in np.logspace(-1, log10(30), 160)]); b.hline(-180, 0, .6)
for w in (wc, w180):
    f.line(a.X(w), 5, a.X(w), 76, .5, 2)
f.arrow(a.X(w180), a.Y(0), a.X(w180), a.Y(-20 * log10(gm)), 1.2, both=True, s=3.4); f.arrow(b.X(wc), b.Y(-180), b.X(wc), b.Y(-180 + pm), 1.2, both=True, s=3.4)
f.text(a.X(w180) + 4, a.Y(10), f"gain margin {20 * log10(gm):.1f} dB", 7, "s"); f.text(b.X(wc) - 4, b.Y(-218), f"phase margin {pm:.0f}°", 7, "e"); f.text(145, 91, "angular frequency [rad/s]", 7.5); f.save("33A-06")

f = Fig()
def nyq(x0: float, K: float, title: str):
    cx, cy, S = x0 + 84, 44, 26; f.arrow(x0 + 4, cy, x0 + 116, cy, .6); f.arrow(cx, 82, cx, 4, .6); f.circle(cx, cy, S, None, .6); pts = [(cx + S * K / KB * L(w).real, cy - S * K / KB * L(w).imag) for w in np.logspace(-1.2, 2, 700)]
    pts = [p for p in pts if x0 + 3 < p[0] < x0 + 118 and 3 < p[1] < 80]; f.flow(pts, 1.4); f.dot(cx - S, cy, 2.6); f.text(x0 + 60, 91, title, 7.5, "m", bold=True); return cx - S, cy
x1, y1 = nyq(4, 4, "stable: −1 stays outside"); f.text(x1 - 4, y1 - 5, "−1", 7.5, "e"); x2, y2 = nyq(138, 18, "gain too high: −1 enclosed"); f.text(x2 + 3, y2 + 10, "−1", 7.5, "s"); f.line(131, 8, 131, 84, .4, 2); f.save("33A-07")
assert abs(gm * KB - 9) < .01

# PID on a second-order plant with a step disturbance, simulated with small steps
def sim(kp: float, ki: float, kd: float, T: float =14, dt: float =.002):
    x1 = x2 = i = 0; out = list[Point](); tf = .03; df = 0
    for k in range(int(T / dt)):
        t = k * dt; e = (1 if t >= .5 else 0) - x1; dd = (-x1 - df) / tf; df += dt * dd; i += ki * e * dt; u = kp * e + i + kd * dd - (.5 if t > 8 else 0); x1 += dt * x2; x2 += dt * (u - x1 - 1.2 * x2)
        if k % 25 == 0:
            out.append((t, x1))
    return out
f = Fig()
a = f.graph((0, 14), (0, 1.5), "time [s]", "output y", (0, 5, 10), (0, .5, 1)); a.data([(0, 0), (.5, 0), (.5, 1), (14, 1)], .6)
P_, PI_, PID_ = sim(3, 0, 0), sim(3, 1.6, 0), sim(3, 2.2, 1.8); a.data(P_, .9, 2); a.data(PI_, .9, 1); a.data(PID_, 1.5)
f.arrow(a.X(8), a.Y(1.42), a.X(8), a.Y(1.1), .7, s=4); a.text(8.15, 1.32, "disturbance"); a.text(13.9, .39, "P (dotted): stays off target", "e", size=7); a.text(13.9, .22, "PI (dashed): exact, but swings", "e", size=7); a.text(13.9, .05, "PID (solid): exact and damped", "e", size=7); f.save("33A-08"); print("P end", P_[-1], "PID end", PID_[-1], "peaks", max(v for _, v in P_), max(v for _, v in PI_), max(v for _, v in PID_))

# ---------------------------------------------------------------- 33B State models & identification
f = Fig()
y = 40
f.arrow(4, y, 22, y); f.text(9, y - 5, "*u*", 8); f.box(22, y - 9, 22, 18, "*B*", "g", 8); f.arrow(44, y, 65, y); f.junction(70, y); f.arrow(75, y, 104, y); f.text(89, y - 5, "*ẋ*", 8); f.box(104, y - 11, 26, 22, "∫ d*t*", "w", 8); f.arrow(130, y, 176, y); f.text(143, y - 5, "*x*", 8); f.box(176, y - 9, 22, 18, "*C*", "g", 8); f.arrow(198, y, 219, y); f.junction(224, y); f.arrow(229, y, 256, y); f.text(249, y - 5, "*y*", 8)
f.dot(154, y, 1.7); f.flow([(154, y), (154, 74), (129, 74)]); f.box(105, 65, 24, 18, "*A*", "g", 8); f.flow([(105, 74), (70, 74), (70, y + 5)]); f.dot(14, y, 1.7); f.flow([(14, y), (14, 13), (105, 13)]); f.box(105, 4, 24, 18, "*D*", "g", 8); f.flow([(129, 13), (224, 13), (224, y - 5)]); f.text(212, 76, "state *x*: the memory\nof the system", 7.3, "m", ital=True); f.save("33B-01")

f = Fig()
xd = np.array([.5, 1.2, 1.8, 2.9, 3.6, 4.4, 5.3, 6.1, 7.0, 7.6]); yd = .8 + .55 * xd + np.array([.5, -.45, .55, -.5, .1, .62, -.55, .15, .45, -.4]); Phi = np.column_stack([np.ones_like(xd), xd]); th = np.linalg.lstsq(Phi, yd, rcond=None)[0]; res = yd - Phi @ th; assert np.allclose(Phi.T @ res, 0)
a = f.axes(34, 9, 110, 63, (0, 8), (0, 6), "input u", "output y", (0, 2, 4, 6, 8), (0, 2, 4, 6)); a.curve(lambda u: th[0] + th[1] * u, w=1.4)
for u, v in zip(xd, yd):
    f.line(a.X(u), a.Y(v), a.X(u), a.Y(th[0] + th[1] * u), .8, 1); f.circle(a.X(u), a.Y(v), 2, "k", 0)
f.poly([(160, 78), (238, 78), (256, 56), (178, 56)], .8, 0, "g", True); f.arrow(178, 70, 236, 64, 1.3); f.arrow(178, 70, 236, 16, 1.3); f.arrow(236, 64, 236, 19, .9, 1, s=4); f.poly([(230.5, 64.6), (230.5, 59), (236, 58.4)], .6); f.text(200, 38, "y", 8.5, bold=True); f.text(212, 75, "Φ*θ*", 8); f.text(240, 41, "error", 7.3, "s"); f.text(205, 90, "shortest error is at a right angle", 7, ital=True); f.save("33B-02"); print("theta", th)

f = Fig()
rn = np.random.default_rng(11); u1 = rn.normal(0, 1, 25); u2 = u1 + rn.normal(0, .12, 25); X = np.column_stack([u1, u2]); yy = X @ np.array([1.0, .5]) + rn.normal(0, .35, 25)
def pth(lam: float):
    return np.linalg.solve(X.T @ X + lam * np.eye(2), X.T @ yy)
a = f.graph((.001, 1000), (-1.5, 3), "λ, relative scale", "parameters θ", ((.001, "0.001"), (.1, "0.1"), (10, "10"), (1000, "1000")), (-1, 0, 1, 2, 3), logx=True); a.hline(0, 0, .5); lam = np.logspace(-3, 3, 200)
a.data([(l, pth(l)[0]) for l in lam]); a.data([(l, pth(l)[1]) for l in lam], dash=1); a.hline(1, 2, .6); a.hline(.5, 2, .6); f.save("33B-03"); print("ridge", pth(0), pth(1))

f = Fig()
f.arrow(4, 27, 26, 27); f.text(9, 22, "*u*_k", 8); f.box(26, 17, 34, 20, "delay *d*", "w", 7.3); f.arrow(60, 27, 82, 27); f.box(82, 17, 28, 20, "*B*(*z*)", "g", 7.5); f.arrow(110, 27, 137, 27); f.junction(142, 27); f.arrow(147, 27, 172, 27); f.box(172, 14, 42, 26, "1 / *A*(*z*)", "g", 7.5); f.arrow(214, 27, 256, 27); f.text(247, 22, "*y*_k", 8); f.arrow(142, 6, 142, 22); f.text(148, 11, "noise *e*_k", 7.5, "s")
f.text(4, 60, "one row of the table:", 7.5, "s", bold=True); f.text(4, 76, "*y*_7", 8, "s"); f.text(20, 76, "=", 8)
for k, s in enumerate(("−*y*_6", "−*y*_5", "*u*_4", "*u*_3")):
    f.rect(30 + 32 * k, 66, 32, 15, "g" if k < 2 else "w", .8); f.text(46 + 32 * k, 76, s, 8)
f.text(162, 76, "·  [*a*_1  *a*_2  *b*_0  *b*_1]", 8, "s"); f.text(62, 91, "old outputs", 7, ital=True); f.text(126, 91, "old inputs, *d* = 3", 7, ital=True); f.save("33B-04")

f = Fig()
Ts, tau, K = .5, 2.0, 1.5; ad = exp(-Ts / tau); bd = K * (1 - ad); n = 41; u = np.array([0] * 4 + [1] * 14 + [.3] * 11 + [.8] * 12); yv = [0.0]
for k in range(n - 1):
    yv.append(ad * yv[-1] + bd * u[k])
ym = np.array(yv) + rng.normal(0, .035, n); M = np.column_stack([ym[:-1], u[:-1]]); ah, bh = np.linalg.lstsq(M, ym[1:], rcond=None)[0]; th_, Kh = -Ts / np.log(ah), bh / (1 - ah); print("fit", ah, bh, "tau", th_, "K", Kh)
a = f.graph((0, 20), (0, 1.75), "time [s]", "u, y", (0, 5, 10, 15, 20), (0, .5, 1, 1.5)); a.data([(q, u[min(n - 1, int(q / Ts + 1e-9))]) for q in span(0, 20, 800)], .8, 1); ys = [0.0]
for k in range(n - 1):
    ys.append(ah * ys[-1] + bh * u[k])
a.data([(k * Ts, v) for k, v in enumerate(ys)], 1.2); a.dots([(k * Ts, max(0, v)) for k, v in enumerate(ym)], 1.6); a.text(9.4, 1.5, f"fit: τ = {th_:.1f} s, *K* = {Kh:.2f}"); a.text(14.7, .12, "input *u* (dashed)", size=7); f.save("33B-05")

f = Fig()
def rls(lam: float):
    r2 = np.random.default_rng(5); map_point, t_, o = 100.0, 0.0, list[Point]()
    for k in range(200):
        ph_ = r2.normal(); tr = 1 if k < 90 else 1.8; y_ = tr * ph_ + r2.normal(0, .35); G_ = map_point * ph_ / (lam + ph_ * map_point * ph_); t_ += G_ * (y_ - ph_ * t_); map_point = (map_point - G_ * ph_ * map_point) / lam; o.append((k, max(0, min(2.4, t_))))
    return o
a = f.graph((0, 200), (0, 2.4), "sample k", "estimate θ", (0, 50, 100, 150, 200), (0, 1, 2)); a.data([(0, 1), (90, 1), (90, 1.8), (200, 1.8)], .6); a.data(rls(1.0), 1.2, 1); a.data(rls(.92), 1.2); a.text(104, .45, "λ = 0.92 (solid): follows, noisier"); a.text(104, .15, "λ = 1 (dashed): never forgets"); a.text(4, 2.05, "true value (thin) jumps at *k* = 90"); f.save("33B-06")

f = Fig()
N, sg = 256, 60; fs = 100.; w = np.hanning(N); uu = rng.normal(0, 1, N * sg); A1 = exp(-2 * pi * 5 / fs); yy = np.zeros(N * sg)
for k in range(1, N * sg):
    yy[k] = A1 * yy[k - 1] + (1 - A1) * uu[k - 1]
yn = yy + rng.normal(0, .12, N * sg); Su = np.zeros(N // 2 + 1); Sy = np.zeros_like(Su); Suy = np.zeros(N // 2 + 1, dtype=complex)
for i in range(sg):
    a_ = np.fft.rfft(w * uu[i * N:(i + 1) * N]); b_ = np.fft.rfft(w * yn[i * N:(i + 1) * N]); Su = Su + abs(a_) ** 2; Sy = Sy + abs(b_) ** 2; Suy = Suy + np.conj(a_) * b_
fr = np.fft.rfftfreq(N, 1 / fs); Gh = Suy / Su; coh = abs(Suy) ** 2 / Su / Sy
def Gt(q: float):
    return abs((1 - A1) / (cexp(2j * pi * q / fs) - A1))
a = f.axes(34, 9, 92, 63, (.5, 50), (-30, 5), "frequency [Hz]", "|G| [dB]", ((1, "1"), (10, "10"), (50, "50")), (-20, 0), logx=True); a.curve(lambda q: 20 * log10(Gt(q)), w=1.3); a.dots([(q, 20 * log10(abs(v))) for q, v in list(zip(fr, Gh))[2:14:2] + list(zip(fr, Gh))[14:-1:7]], 1.6); a.text(.6, -20, "true (line),\nmeasured (dots)", size=7)
b = f.axes(162, 9, 92, 63, (.5, 50), (0, 1.08), "frequency [Hz]", "coherence", ((1, "1"), (10, "10"), (50, "50")), (0, .5, 1), logx=True); b.data(list(zip(fr[2:], coh[2:])), 1.2); b.text(.6, .3, "low: noise\nor nonlinear", size=7); f.save("33B-07"); print("coh", coh[3], coh[-5])

f = Fig()
rn = np.random.default_rng(8); xs = np.sort(rn.uniform(0, 1, 14)); xt = np.sort(rn.uniform(0.03, .97, 200))
def fn(q: NDArray[np.float64]) -> NDArray[np.float64]:
    return np.sin(2 * pi * q)
yt, yv_ = fn(xs) + rn.normal(0, .2, 14), fn(xt) + rn.normal(0, .2, 200); tr_, va_ = list[Point](), list[Point]()
for d in range(1, 10):
    c = np.polynomial.Chebyshev.fit(xs, yt, d); tr_.append((d, sqrt(np.mean((c(xs) - yt) ** 2)))); va_.append((d, min(1.2, sqrt(np.mean((c(xt) - yv_) ** 2)))))
print([round(v, 2) for _, v in tr_], [round(v, 2) for _, v in va_])
a = f.axes(34, 9, 92, 63, (.5, 9.5), (0, 1), "polynomial degree", "RMSE", (2, 4, 6, 8), (0, .5, 1)); a.data(tr_, .9, 1); a.data([p for p in va_ if p[1] <= 1], 1.4); a.dots([p for p in va_ if p[1] <= 1], 1.8); a.text(1.2, .82, "new data (solid),\ntraining data", size=7)
e_ = rng.normal(0, 1, 200); r_ = np.array([np.dot(e_[:200 - l], e_[l:]) for l in range(16)], dtype=np.float64); r_ /= r_[0]; b = f.axes(162, 9, 92, 63, (-.7, 15.7), (-.4, 1.08), "shift l", "residual ACF", (0, 5, 10, 15), (0, .5, 1), grid=False); f.rect(b.X(-.7), b.Y(.139), b.w, b.Y(-.139) - b.Y(.139), "g", 0); b.hline(0, 0, .5)
for l, v in enumerate(r_):
    f.line(b.X(l), b.Y(0), b.X(l), b.Y(v), 1.3)
b.text(3, .7, "inside the band:\nonly noise is left", size=7); f.save("33B-08"); print("acf", cast(NDArray[np.float64], np.round(r_, 2)))
