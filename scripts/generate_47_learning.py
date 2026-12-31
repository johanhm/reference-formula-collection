"""Draw the machine-learning figures (47A, 47B); every curve is computed from a small real experiment."""

from __future__ import annotations

import itertools
from collections.abc import Callable
from math import cos, exp, pi, sin, sqrt
from typing import cast

import numpy as np
from figkit import WIDE, Fig, Point, span
from numpy.typing import NDArray
from scipy.stats import norm

rng = np.random.default_rng(6)

# 47A-01 Training and validation error of an over-flexible model, plain gradient descent.
def truth(x: NDArray[np.float64]) -> NDArray[np.float64]:
    return np.sin(2 * pi * x)
W, B = rng.normal(0, 9, 80), rng.uniform(0, 2 * pi, 80)
def phi(x: NDArray[np.float64]) -> NDArray[np.float64]:
    return np.cos(np.outer(x, W) + B) * sqrt(2 / 80)
xt = np.sort(rng.uniform(0, 1, 18)); yt = truth(xt) + rng.normal(0, .35, 18); xv = np.linspace(.02, .98, 200); yv = truth(xv) + rng.normal(0, .35, 200)
A, V, w, tr, va = phi(xt), phi(xv), np.zeros(80), list[Point](), list[Point]()
step = 1 / np.linalg.eigvalsh(A.T @ A / 18).max()
H, h, keep = np.eye(80) - step * A.T @ A / 18, step * A.T @ yt / 18, set(np.unique(np.logspace(0, 5, 60).astype(int)).tolist())
lam, Q = np.linalg.eigh(H); g0 = Q.T @ h
for k in sorted(keep):
    # closed form of k gradient steps: w_k = (I + H + ... + H^(k-1)) h
    w = Q @ (g0 * np.where(1 - lam > 1e-12, (1 - lam ** k) / np.where(1 - lam > 1e-12, 1 - lam, 1), k))
    tr.append((k, ((A @ w - yt) ** 2).mean())); va.append((k, ((V @ w - yv) ** 2).mean()))
f = Fig(); top = max(v for _, v in va + tr)
a = f.graph((1, 1e5), (0, .65), "training steps", "mean square error", [(10.0 ** e, f"10^{e}" if e else "1") for e in range(6)], (0, .2, .4, .6), logx=True)
a.data([p for p in tr if p[1] < .65], dash=1); a.data([p for p in va if p[1] < .65])
def evaluate_47a_01(p: Point):
    return p[1]
best = min(va, key=evaluate_47a_01)
a.vline(best[0], 2, .7); a.dots([best], 2); a.text(best[0] * 1.25, .56, "stop here"); a.text(2.2e4, .3, "validation", "m"); a.text(2.2e4, .1, "training (dashed)", "m"); f.save("47A-01")
print("early stopping at step", best[0], "validation error", round(best[1], 3), "end", round(va[-1][1], 3))

f = Fig()
a = f.graph((-3, 3), (-1.3, 1.3), "parameter θ_1", "θ_2", yt=(-1, 0, 1))
for c in (.15, .6, 1.5, 3, 5):
    f.poly([(a.X(min(max(sqrt(2 * c) * cos(t), -3), 3)), a.Y(min(max(sqrt(2 * c / 8) * sin(t), -1.3), 1.3))) for t in span(0, 2 * pi, 160)], .4)
for lr, n, d in ((.225, 14, 0), (.03, 40, 1)):
    p = np.array([-2.7, .95]); P = [(p[0], p[1])]
    for _ in range(n):
        p = p - lr * p * np.array([1, 8]); P.append((p[0], p[1]))
    a.data(P, 1.2 if d == 0 else 1, d)
    if d == 0:
        a.dots(P, 1.5)
a.text(.55, 1.08, "large step: fast, zigzag (solid)", bg=True); a.text(.55, -1.05, "small step: smooth, slow (dashed)", bg=True); f.save("47A-02")

# 47A-03 Bias and variance of polynomial fits, averaged over many repeated experiments.
x = np.linspace(0, 1, 15); xs = np.linspace(.03, .97, 80); s2 = .25 ** 2; rows = list[tuple[int, float, float]]()
for d in range(9):
    F = (np.vander(xs, d + 1) @ np.polyfit(x, truth(x)[:, None] + rng.normal(0, .25, (15, 600)), d)).T
    rows.append((d, ((F.mean(0) - truth(xs)) ** 2).mean(), F.var(0).mean()))
f = Fig()
a = f.graph((0, 8), (0, .4), "model flexibility (polynomial degree)", "mean square error", range(0, 9, 2), (0, .1, .2, .3, .4))
a.data([(d, b) for d, b, _ in rows], 1, 1); a.data([(d, v) for d, _, v in rows], 1, 2); a.data([(d, b + v + s2) for d, b, v in rows], 1.5); a.hline(s2, 3, .5)
a.text(3.5, .345, "solid: total error, best near degree 3–5"); a.text(3.5, .29, "dashed: bias²"); a.text(3.5, .235, "dotted: variance"); a.text(3.5, .18, "dash-dot: noise σ², cannot be removed"); f.save("47A-03")

# 47A-04 Constrained least squares: contact of the error ellipse with the L1 and L2 ball.
M = np.array([[1.0, .35], [.35, .8]]); c = np.array([1.75, .85]); f = Fig()
constraint_shapes: tuple[tuple[str, Callable[[float], NDArray[np.float64]]], ...] = (
    ("lasso, L_1: corners", lambda t: np.array([cos(t), sin(t)]) / (abs(cos(t)) + abs(sin(t)))),
    ("ridge, L_2: round", lambda t: np.array([cos(t), sin(t)])),
)
for i, (name, ball) in enumerate(constraint_shapes):
    a = f.axes(24 + 128 * i, 14, 100, 66, (-1.4, 3.1), (-1.3, 1.9), "", "", (), ())
    a.hline(0, 0, .4); a.vline(0, 0, .4); bd = [ball(t) for t in span(0, 2 * pi, 720)]; f.poly([(a.X(u), a.Y(v)) for u, v in bd], 1, 0, "g", True)
    q = min(bd, key=lambda p: (p - c) @ M @ (p - c)); r = (q - c) @ M @ (q - c); L = np.linalg.cholesky(np.linalg.inv(M))
    for k in (.25, 1):
        f.poly([(a.X(u), a.Y(v)) for u, v in (c + sqrt(k * r) * L @ np.array([cos(t), sin(t)]) for t in span(0, 2 * pi, 120)) if v < 1.9], .7, 1 if k < 1 else 0)
    a.dots([q], 2.4); a.dots([c], 1.8, "w"); f.text(74 + 128 * i, 9, name, 7.5, bold=True); a.text(q[0] + .1, q[1] - .32, f"({q[0]:.1f}, {abs(q[1]):.1f})", bg=True)
f.text(131, 91, "open circle: free optimum; black dot: result (*w*_1, *w*_2)", 7.5, ital=True); f.save("47A-04")

u = np.concatenate([rng.normal(1.8, .8, 22), rng.normal(4.0, .8, 22)]); y = np.concatenate((np.zeros(22), np.ones(22))); design = np.column_stack((u, np.ones(44))); logit_coefficients = np.zeros(2)
for _ in range(30):
    probability = 1 / (1 + np.exp(-design @ logit_coefficients))
    curvature = design.T @ (design * (probability * (1 - probability))[:, None]) + 1e-6 * np.eye(2)
    gradient = design.T @ (y - probability)
    logit_coefficients += np.linalg.solve(curvature, gradient)
f = Fig()
a = f.graph((0, 6), (-.08, 1.12), "feature x", "probability", yt=(0, .5, 1))
a.curve(lambda t: 1 / (1 + exp(-(logit_coefficients[0] * t + logit_coefficients[1])))); a.dots([(p, 0) for p in u[:22] if p > 0], 1.8, "w"); a.dots([(p, 1) for p in u[22:] if p < 6], 1.8); x0 = -logit_coefficients[1] / logit_coefficients[0]; a.vline(x0, 1, .7)
a.text(x0 - .1, .75, "decision limit", "e"); a.text(.3, .15, "class 0 (open)"); a.text(5.9, .82, "class 1 (black)", "e"); f.save("47A-05")

S = np.array([[1.0, .72], [.72, .8]]); Z = rng.multivariate_normal([0, 0], S, 90); ev, U = np.linalg.eigh(np.cov(Z.T)); f = Fig()
a = f.axes(30, 6, 104, 66, (-3.2, 3.2), (-2.6, 2.6), "x_1", "x_2", (-2, 0, 2), (-2, 0, 2)); a.dots([tuple(z) for z in Z if abs(z[0]) < 3.1 and abs(z[1]) < 2.5], .7)
for i in (0, 1):
    v = U[:, i] * (1 if U[0, i] > 0 else -1) * 2 * sqrt(ev[i]); f.arrow(a.X(0), a.Y(0), a.X(v[0]), a.Y(v[1]), 2.2)
sh = ev[1] / ev.sum(); f.text(150, 24, f"long arrow, axis 1:\n{100 * sh:.0f}% of the variance", 7.5, "s"); f.text(150, 52, f"short arrow, axis 2:\n{100 * (1 - sh):.0f}% (could be dropped)", 7.5, "s"); f.text(150, 80, "arrow length 2√λ", 7.5, "s", ital=True); f.save("47A-06")

G = np.concatenate([rng.normal(m, .42, (26, 2)) for m in ((1, 1), (3.4, 1.5), (2.2, 3.1))]); c_value = np.array([[.4, 2.6], [1.6, .4], [4.0, 3.2]]); trail = [c_value.copy()]
lab = None
for _ in range(12):
    lab = np.argmin(((G[:, None] - c_value[None]) ** 2).sum(2), 1); c_value = np.array([G[lab == k].mean(0) if (lab == k).any() else c_value[k] for k in range(3)]); trail.append(c_value.copy())
f = Fig()
a = f.axes(30, 6, 118, 66, (-.2, 4.8), (-.2, 4.4), "x_1", "x_2", (0, 2, 4), (0, 2, 4))
for k in range(3):
    assert lab is not None
    pts = [tuple(g) for g in G[lab == k]]
    if k < 2:
        a.dots(pts, 1.5, "kw"[k])
    else:
        for q in pts:
            f.rect(a.X(q[0]) - 1.4, a.Y(q[1]) - 1.4, 2.8, 2.8, "gg", .6)
    a.data([tuple(t[k]) for t in trail], .8, 1); cx, cy = a.X(c_value[k][0]), a.Y(c_value[k][1]); f.line(cx - 4, cy - 4, cx + 4, cy + 4, 2); f.line(cx - 4, cy + 4, cx + 4, cy - 4, 2)
f.text(162, 24, "crosses: final centers", 7.5, "s"); f.text(162, 40, "dashed: path from the\nstarting guess", 7.5, "s"); f.text(162, 66, "three marks: three\ngroups found", 7.5, "s"); f.save("47A-07")

f = Fig()
a = f.axes(34, 6, 92, 66, (0, 1), (0, 1), "false positive rate", "true positive rate", (0, .5, 1), (0, .5, 1))
for d, k in ((2, 0), (1, 1)):
    a.curve(lambda q, *, d = d: float(norm.cdf(norm.ppf(min(max(q, 1e-9), 1 - 1e-9)) + d)), dash=k, count=300)
a.curve(lambda q: q, w=.6, dash=2)
f.text(140, 18, f"solid: good, AUC {norm.cdf(2 / sqrt(2)):.2f}", 7.5, "s"); f.text(140, 31, f"dashed: weak, AUC {norm.cdf(1 / sqrt(2)):.2f}", 7.5, "s"); f.text(140, 44, "dotted: pure guessing, 0.50", 7.5, "s"); f.text(140, 64, "moving the threshold moves\nalong the curve", 7.5, "s", ital=True); f.save("47A-08")

# ---- 47B
f = Fig(WIDE)
f.text(90, 9, "physics", 8.5, bold=True); f.text(270, 9, "shared mathematics", 8.5, bold=True); f.text(450, 9, "machine learning", 8.5, bold=True); f.line(8, 13, 531, 13, .8)
rows = (("energy is minimized", "*θ*′ = *θ* − η ∇*L*", "loss is minimized by training"), ("Boltzmann distribution, temperature", "*p*_i = exp(−*E*_i/*T*) / Σ_j exp(−*E*_j/*T*)", "softmax, sampling temperature"), ("entropy", "*H* = − Σ *p* ln *p*", "cross-entropy loss, information"), ("Brownian motion, heat flow", "d*x* = *f* d*t* + *g* d*W*", "diffusion models for images"), ("symmetry gives conservation laws", "*f*(*g* · *x*) = *g* · *f*(*x*)", "convolution, equivariant networks"), ("optimal path (least action)", "min ∫ cost d*t*", "optimal control, reinforcement learning"), ("spin glass, memory in magnets", "*E* = −½ Σ *w*_{ij} *s*_i *s*_j", "Hopfield network, Boltzmann machine"))
for i, (p, m, q) in enumerate(rows):
    y = 24 + 13.2 * i; f.text(90, y, p, 8); f.text(270, y, m, 9); f.text(450, y, q, 8); f.arrow(182, y - 3, 204, y - 3, .7, both=True, s=3); f.arrow(336, y - 3, 358, y - 3, .7, both=True, s=3)
    if i < 6:
        f.line(8, y + 4.4, 531, y + 4.4, .25)
f.save("47B-01")

f = Fig()
L_ = ((40, (22, 46, 70)), (98, (14, 36, 58, 80)), (156, (30, 62)))
for (x0, a0), (x1, a1) in itertools.pairwise(L_):
    for p in a0:
        for q in a1:
            f.line(x0, p, x1, q, .4)
for (x0, a0), s in zip(L_, "wgw"):
    for p in a0:
        f.circle(x0, p, 6.5, s, 1)
f.text(18, 49, "*x*", 9); f.text(174, 49, "*ŷ*", 9); f.box(196, 35, 48, 22, "loss *L*", "w", 8); f.arrow(180, 46, 196, 46); f.arrow(60, 5, 140, 5, 1); f.text(150, 8, "values", 7.5, "s"); f.arrow(140, 91, 60, 91, 1, 1); f.text(150, 93, "gradients", 7.5, "s"); f.save("47B-02")

img = np.zeros((7, 9)); img[:, 4:] = 1; img[2:5, 6:8] = 0; ker = np.array([[-1, 0, 1]] * 3)
out = np.array([[(img[i:i + 3, j:j + 3] * ker).sum() for j in range(7)] for i in range(5)])
f = Fig(); s = 10
for i in range(7):
    for j in range(9):
        f.rect(8 + s * j, 12 + s * i, s, s, "#ffffff" if img[i, j] else "#8a8a8a", .3)
f.rect(8 + 3 * s, 12 + s * 1, 3 * s, 3 * s, None, 1.8)
for i in range(3):
    for j in range(3):
        f.rect(114 + 13 * j, 27 + 13 * i, 13, 13, "w", .5); f.text(120.5 + 13 * j, 36.5 + 13 * i, str(ker[i, j]).replace("-", "−"), 7.5)
for i in range(5):
    for j in range(7):
        g = int(255 - 85 * abs(out[i, j]) * .85); f.rect(178 + s * j, 22 + s * i, s, s, f"#{g:02x}{g:02x}{g:02x}", .3)
f.arrow(99, 46, 112, 46); f.arrow(155, 46, 175, 46); f.text(53, 91, "image, 3 × 3 window", 7.5); f.text(133, 80, "kernel", 7.5); f.text(213, 84, "output: vertical edges", 7.5); f.save("47B-03")

words = ["the", "robot", "stops", "as", "it", "is", "hot"]
score = np.array([[2, 1.5, 0, 0, 0, 0, 0], [1.2, 2, 1, 0, .5, 0, .6], [0, 2.2, 1.6, .2, .2, .2, .8], [0, .4, 1.6, 1.4, .3, .8, 1.2], [.3, 3, .6, .1, 1.2, .2, .7], [0, .5, .4, .4, 1.4, 1.3, 1.6], [0, 1.7, .5, .3, 1.5, .8, 1.8]])
At = np.exp(score) / np.exp(score).sum(1, keepdims=True); f = Fig()
for i in range(7):
    f.text(56, 22.5 + 9.6 * i, words[i], 7.5, "e", bold=words[i] == "it"); f.text(68 + 18 * i, 91, words[i], 6.5)
    for j in range(7):
        g = int(255 - 330 * min(At[i, j], .7)); f.rect(59 + 18 * j, 15 + 9.6 * i, 18, 9.6, f"#{g:02x}{g:02x}{g:02x}", .3)
f.rect(59, 15 + 9.6 * 4, 126, 9.6, None, 1.5); f.text(122, 10, "looks at (key)", 7.5, ital=True); f.text(192, 42, f"row “it”:\n{100 * At[4, 1]:.0f}% of the\nweight on “robot”", 7.5, "s", bold=True); f.text(192, 80, "darker: more", 7.5, "s", ital=True); f.save("47B-04")

f = Fig()
for i, ab in enumerate((1, .6, .2, 0)):
    a = f.axes(12 + 63 * i, 17, 50, 42, (-3, 3), (0, 1.05), "", "", (), ()); s = sqrt(ab * .04 + 1 - ab); a.curve(lambda t, *, ab = ab, s = s: .5 * (norm.pdf(t, sqrt(ab), s) + norm.pdf(t, -sqrt(ab), s)), w=1.2); f.text(37 + 63 * i, 69, ("data", "some noise", "more noise", "pure noise")[i], 7.5)
f.arrow(60, 9, 200, 9); f.text(131, 6, "forward: add noise (fixed)", 7.5, ital=True); f.arrow(200, 77, 60, 77, 1.2, 1); f.text(131, 88, "reverse: remove noise step by step (learned)", 7.5, ital=True); f.save("47B-05")

# 47B-06 The same polynomial fitted to early data only, and to data plus the oscillator equation (linear least squares).
z0, w0 = .12, 2 * pi * .5; wd = w0 * sqrt(1 - z0 ** 2)
def ex(t: float):
    return exp(-z0 * w0 * t) * (cos(wd * t) + z0 / sqrt(1 - z0 ** 2) * sin(wd * t))
from numpy.polynomial import chebyshev as Ch

n, T = 22, 6.0; td = np.linspace(.1, 1.9, 9); yd = np.array([ex(t) for t in td]) + rng.normal(0, .03, 9); tc = np.linspace(0, T, 120)
def m_47b_06(t: float | NDArray[np.float64]) -> float | NDArray[np.float64]:
    return 2 * t / T - 1
m = m_47b_06; I = np.eye(n)
D0 = cast(NDArray[np.float64], Ch.chebvander(m(td), n - 1))
collocation = m(tc)

def residual_column(coefficients: NDArray[np.float64]) -> NDArray[np.float64]:
    first = cast(NDArray[np.float64], Ch.chebder(coefficients))
    second = cast(NDArray[np.float64], Ch.chebder(coefficients, 2))
    velocity = cast(NDArray[np.float64], Ch.chebval(collocation, first))
    acceleration = cast(NDArray[np.float64], Ch.chebval(collocation, second))
    displacement = cast(NDArray[np.float64], Ch.chebval(collocation, coefficients))
    return acceleration * (2 / T) ** 2 + 2 * z0 * w0 * (2 / T) * velocity + w0 ** 2 * displacement

R0 = np.column_stack([residual_column(I[k]) for k in range(n)])
cp = np.linalg.lstsq(np.concatenate((D0, .05 * R0)), np.concatenate((yd, np.zeros(120))), rcond=None)[0]; cdt = np.polyfit(td, yd, 5); f = Fig()
a = f.graph((0, 6), (-1.3, 1.5), "time [s]", "position", yt=(-1, 0, 1))
a.data([(t, float(cast(np.float64, np.polyval(cdt, t)))) for t in np.linspace(0, 6, 400) if abs(cast(np.float64, np.polyval(cdt, t))) < 1.3], 1, 2); a.data([(t, ex(t)) for t in np.linspace(0, 6, 200)], .8, 1); a.data([(t, float(cast(np.float64, Ch.chebval(m(t), cp)))) for t in np.linspace(0, 6, 300)], 1.4); a.dots(list(zip(td, yd)), 1.9, "w")
err = max(abs(ex(t) - float(cast(np.float64, Ch.chebval(m(t), cp)))) for t in np.linspace(0, 6, 200)); print("physics-informed fit, largest error", round(err, 3))
a.text(2.6, 1.22, "circles: only data used"); a.text(3.1, .82, "solid: data + equation, dashed: truth"); a.text(2.9, -1.12, "dotted: data only, fails outside"); f.save("47B-06")

# 47B-07 Value iteration in a small grid world.
R, Cn, wall, goal, pit = 4, 6, {(1, 1), (1, 2), (2, 4)}, (0, 5), (1, 5); Vv = np.zeros((R, Cn)); mv = {"→": (0, 1), "←": (0, -1), "↑": (-1, 0), "↓": (1, 0)}; gm = .9


def nxt(i: int, j: int, d: tuple[int, int]):
    p = (i + d[0], j + d[1]); return p if 0 <= p[0] < R and 0 <= p[1] < Cn and p not in wall else (i, j)


def rew(p: tuple[int, int]):
    return 1.0 if p == goal else -1.0 if p == pit else 0.0
def val(i: int, j: int, d: tuple[int, int]) -> float:
    return rew(nxt(i, j, d)) + (0 if nxt(i, j, d) in (goal, pit) else gm * float(Vv[nxt(i, j, d)]))
for _ in range(60):
    Vv = np.array([[0 if (i, j) in wall or (i, j) in (goal, pit) else max(val(i, j, d) for d in mv.values()) for j in range(Cn)] for i in range(R)], dtype=np.float64)
f = Fig()
f.box(14, 12, 62, 22, "agent (policy π)", "w", 7.5); f.box(14, 62, 62, 22, "environment", "g", 7.5); f.flow([(22, 34), (22, 62)]); f.flow([(68, 62), (68, 34)]); f.text(26, 51, "action", 7, "s"); f.text(84, 46, "state,\nreward", 7, "s"); f.line(114, 8, 114, 90, .4)
for i in range(R):
    for j in range(Cn):
        x0, y0 = 124 + 21.5 * j, 8 + 19 * i; p = (i, j); f.rect(x0, y0, 21.5, 19, "#555555" if p in wall else "#ffffff", .5)
        if p == goal: f.text(x0 + 10.7, y0 + 12.5, "+1", 8, bold=True)
        elif p == pit: f.text(x0 + 10.7, y0 + 12.5, "−1", 8, bold=True)
        elif p not in wall:
            k = max(mv, key=lambda q: val(i, j, mv[q])); d = mv[k]; f.arrow(x0 + 10.7 - 4 * d[1], y0 + 5.5 - 3 * d[0], x0 + 10.7 + 4 * d[1], y0 + 5.5 + 3 * d[0], .8, s=3); f.text(x0 + 10.7, y0 + 16.5, f"{Vv[i, j]:.2f}", 6.5)
f.save("47B-07")
