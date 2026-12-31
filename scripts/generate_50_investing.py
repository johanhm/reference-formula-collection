"""Draw investing (50A) and derivatives (50B) figures; all numbers follow from the stated assumptions."""

from __future__ import annotations

from collections.abc import Callable
from math import erf, exp, log, pi, sqrt

import numpy as np
from figkit import Fig, span

rng = np.random.default_rng(12)
def Phi(x: float):
    return .5 * (1 + erf(x / sqrt(2)))
def phi(x: float):
    return exp(-x * x / 2) / sqrt(2 * pi)

f = Fig(); a = f.graph((0, 40), (0, 160), "years", "value [1000]", (0, 10, 20, 30, 40), (0, 50, 100, 150))
for i, r in enumerate((.07, .06, .05)): a.curve(lambda t, *, r = r: 10 * (1 + r) ** t, dash=i)
a.text(1, 140, "10 invested once at 7% before cost"); a.text(35, 128, f"no fee: {10 * 1.07 ** 40:.0f}", "e"); a.text(39.5, 72, f"1% fee (dashed): {10 * 1.06 ** 40:.0f}", "e", bg=True); a.text(39.5, 20, f"2% fee (dotted): {10 * 1.05 ** 40:.0f}", "e"); f.save("50A-01")

f = Fig(); r, tax, inf = .07, .25, .02; aft = r * (1 - tax); real = (1 + aft) / (1 + inf) - 1
a = f.graph((.3, 4.7), (0, 8.5), "", "% per year", ((1, "market"), (2, "after fee 0.5"), (3, "after tax 25%"), (4, "after inflation 2%")), (0, 2, 4, 6, 8)); n1 = .065; n2 = n1 * .75; n3 = 1.02; v3 = (1 + n2) / n3 - 1
for x, v in ((1, r), (2, n1), (3, n2), (4, v3)): a.bars([(x, 100 * v)], .55, "g" if x < 4 else "gg"); a.text(x, 100 * v + .5, f"{100 * v:.1f}%", "m", bold=True)
f.save("50A-02")

f = Fig(); mu, sg = .06, .16; a = f.graph((0, 20), (0, 9), "years", "value of 1", (0, 5, 10, 15, 20), (1, 3, 5, 7))
def q(t: float, z: float):
    return exp((mu - sg ** 2 / 2) * t + z * sg * sqrt(t))
T = span(0, 20, 100)
f.poly([(a.X(t), a.Y(q(t, 1.645))) for t in T] + [(a.X(t), a.Y(q(t, -1.645))) for t in reversed(T)], 0, 0, "l", True); a.curve(lambda t: q(t, 0)); a.curve(lambda t: exp(mu * t), dash=1)
for _ in range(2):
    w = np.concatenate([[0], np.cumsum(rng.normal(0, sqrt(20 / 240), 240))]); a.data([(20 * k / 240, exp((mu - sg ** 2 / 2) * 20 * k / 240 + sg * w[k])) for k in range(241) if exp((mu - sg ** 2 / 2) * 20 * k / 240 + sg * w[k]) < 9], .5)
a.text(.5, 7.8, "gray: 90% of outcomes"); a.text(.5, 6.6, "solid: median, dashed: mean"); a.text(.5, 5.4, "thin: two simulated paths"); f.save("50A-03")

f = Fig(); s0, rho = 30, .25; a = f.graph((1, 40), (0, 32), "number of shares", "volatility [%]", (1, 10, 20, 30, 40), (0, 15, 30))
def vol(n: float):
    return s0 * sqrt(1 / n + (1 - 1 / n) * rho)
a.curve(vol); a.hline(s0 * sqrt(rho), 1, .8); a.dots([(k, vol(k)) for k in (1, 5, 10, 20, 40)], 1.8); a.text(12, 22, "single risks average out"); a.text(39.5, 9.5, "market risk remains: 15%", "e"); f.save("50A-04")

m = np.array([.03, .07, .10]); sd = np.array([.06, .16, .26]); Co = np.array([[1, .1, .0], [.1, 1, .6], [0, .6, 1]]); V = np.outer(sd, sd) * Co; iV = np.linalg.inv(V); one = np.ones(3); A, B, C = one @ iV @ one, one @ iV @ m, m @ iV @ m; D = A * C - B * B
def sig(R: float):
    return sqrt((A * R * R - 2 * B * R + C) / D)
rf = .02; wt = iV @ (m - rf); wt /= wt.sum(); rt, st = wt @ m, sqrt(wt @ V @ wt)
f = Fig(); a = f.graph((0, 30), (0, 13), "risk (volatility) [%]", "expected return [%]", (0, 10, 20, 30), (0, 5, 10)); a.data([(100 * sig(R), 100 * R) for R in span(float(B / A), .118, 120) if sig(R) < .3], 1.6); a.data([(100 * sig(R), 100 * R) for R in span(.012, float(B / A), 60)], .8, 2); a.curve(lambda x: 100 * rf + x * (rt - rf) / st, 0, 22, dash=1); a.dots([(100 * u, 100 * v) for u, v in zip(sd, m)], 2, "w"); a.dots([(100 * st, 100 * rt)], 2.6); a.text(7, 2.9, "bonds"); a.text(17, 6.1, "shares"); a.text(26.5, 8.7, "small shares", "m"); a.text(100 * st + 1.0, 100 * rt - 1.4, "best mix"); a.text(1, 11, "dashed: mix with a safe deposit"); f.save("50A-05"); print("tangency", wt.round(2), rt, st)

f = Fig(); a = f.graph((0, 2), (0, 13), "beta β", "expected return [%]", (0, .5, 1, 1.5, 2), (2, 7, 12)); a.curve(lambda b: 2 + 5 * b); a.dots([(0, 2), (1, 7)], 2.3); a.text(.05, 1.0, "safe rate"); a.text(1.04, 5.7, "whole market, β = 1"); a.dots([(1.4, 11)], 2.3, "w"); a.arrow(1.4, 9.2, 1.4, 10.6, both=True, s=3); a.text(1.36, 10.8, "alpha: return above the line", "e"); f.save("50A-06")

f = Fig(); ret = rng.normal(.0045, .045, 120); ret[52:62] -= .055; W = np.concatenate([[1], np.cumprod(1 + ret)]); pk = np.maximum.accumulate(W); dd = 1 - W / pk; k = int(dd.argmax()); j = int(W[:k + 1].argmax()); top = float(W.max()) * 1.15
a = f.graph((0, 120), (0, top), "months", "value of 1", (0, 24, 48, 72, 96, 120), (0, 1, 2)); a.data(list(enumerate(W)), 1.1); a.data(list(enumerate(pk)), .6, 1); a.arrow(k, W[j], k, W[k], both=True, s=3); a.text(119, .5, f"drawdown {100 * dd[k]:.0f}%: needs\n+{100 * (1 / (1 - dd[k]) - 1):.0f}% to recover", "e"); a.text(2, .15, "dashed: highest value so far"); f.save("50A-07"); print("drawdown", dd[k])

f = Fig(); a = f.graph((0, 6), (0, 60), "lasting growth g [%]", "price / dividend", (0, 2, 4, 6), (0, 20, 40, 60)); a.curve(lambda g: 1 / (.08 - g / 100), 0, 6); a.curve(lambda g: 1 / (.10 - g / 100), dash=1); a.text(3.2, 32, "r = 8%", "e"); a.text(5.9, 12, "r = 10% (dashed)", "e"); a.dots([(3, 20), (5, 1 / .03)], 2.2); a.text(.2, 50, "growth 3% → 5%: price up 67%.\nHopes, not facts, move the price"); f.save("50A-08")

# ---- 50B
def bond(y: float, T: int, c: float = 4):
    return sum(c / (1 + y) ** t for t in range(1, T + 1)) + 100 / (1 + y) ** T
f = Fig(); a = f.graph((0, 8), (40, 220), "market yield y [%]", "bond price", (0, 2, 4, 6, 8), (100, 150, 200))
for i, T_ in enumerate((30, 10, 2)): a.curve(lambda y, *, T_ = T_: bond(y / 100, T_), dash=i)
a.dots([(4, 100)], 2.3); a.text(3.2, 200, "solid: 30 years, dashed: 10 years,\ndotted: 2 years to repayment"); a.text(4.1, 125, "coupon 4%: price 100 at y = 4%"); f.save("50B-01"); print("bond 30y 4->5%", bond(.05, 30))

f = Fig(); a = f.graph((0, 12), (96, 108), "months to delivery", "forward price", (0, 3, 6, 9, 12), (96, 100, 104)); a.curve(lambda t: 100 * exp(.05 * t / 12)); a.curve(lambda t: 100 * exp(-.03 * t / 12), dash=1); a.dots([(0, 100)], 2.3); a.text(.4, 105.5, "carry costs money: forward above spot"); a.text(.4, 97.3, "carry pays (dividend, scarcity): below"); a.text(11.8, 101, "spot today 100", "e"); f.save("50B-02")

f = Fig()
option_positions: tuple[tuple[str, Callable[[float], float]], ...] = (
    ("buy call", lambda x: max(x - 100, 0) - 8),
    ("buy put", lambda x: max(100 - x, 0) - 8),
    ("sell call", lambda x: 8 - max(x - 100, 0)),
    ("sell put", lambda x: 8 - max(100 - x, 0)),
)
for i, (s, fn) in enumerate(option_positions):
    a = f.axes(8 + 64 * i, 16, 54, 56, (70, 130), (-24, 24), "", "", ((100, "K"),), (), grid=False); a.hline(0, 0, .5); a.curve(fn, count=121, w=1.5); f.text(35 + 64 * i, 10, s, 7.5, bold=True)
f.text(131, 92, "horizontal: share price at expiry; vertical: profit (premium 8)", 7.2, ital=True); f.save("50B-03")

f = Fig(); a = f.graph((0, 1), (60, 160), "years", "share price", (0, .5, 1), (80, 100, 120, 140))
for _ in range(9):
    w = np.concatenate([[0], np.cumsum(rng.normal(0, sqrt(1 / 200), 200))]); a.data([(t / 200, min(max(100 * exp((.05 - .02) * t / 200 + .2 * w[t]), 60), 160)) for t in range(201)], .45)
for z, d in ((1.96, 1), (-1.96, 1), (0, 0)): a.curve(lambda t, *, z = z: 100 * exp(.03 * t + z * .2 * sqrt(t)), dash=d, w=1.4)
a.text(.02, 148, "dashed: 95% range for σ = 20%"); f.save("50B-04")


def bs(S: float, K: float =100, T: float =.5, r: float =.03, s: float =.25):
    d1 = (log(S / K) + (r + s * s / 2) * T) / (s * sqrt(T)); return S * Phi(d1) - K * exp(-r * T) * Phi(d1 - s * sqrt(T)), Phi(d1), phi(d1) / (S * s * sqrt(T))


f = Fig(); a = f.graph((60, 140), (0, 45), "share price S", "call value", (60, 80, 100, 120, 140), (0, 20, 40)); a.curve(lambda S: bs(S)[0]); a.curve(lambda S: bs(S, T=.05)[0], dash=1); a.curve(lambda S: max(S - 100, 0), w=.7, dash=2, count=161); a.dots([(100, bs(100)[0])], 2.3); a.text(98.5, 12, f"six months left: {bs(100)[0]:.1f}", "e"); a.text(118, 8, "dashed: 18 days left\ndotted: at expiry"); f.save("50B-05"); C0 = bs(100)[0]; print("call", C0, "put", C0 - 100 + 100 * exp(-.015))

f = Fig()
for i, (s, j, yr, yt) in enumerate((("delta: slope", 1, (0, 1.05), (0, .5, 1)), ("gamma: bend", 2, (0, .065), (0, .03, .06)))):
    a = f.axes(30 + 128 * i, 14, 94, 58, (60, 140), yr, "share price S", "", (60, 100, 140), yt); a.curve(lambda S, *, j = j: bs(S)[j]); a.curve(lambda S, *, j = j: bs(S, T=.08)[j], dash=1); f.text(77 + 128 * i, 9, s, 7.5, bold=True)
f.save("50B-06")

f = Fig(); u, d = 1.1, .9; X = (22, 100, 178)
for k in range(3):
    for j in range(k + 1):
        y = 40 + (2 * j - k) * 15; S = 100 * u ** (k - j) * d ** j
        if k < 2:
            for q_ in (0, 1): f.line(X[k] + 14, y, X[k + 1] - 14, 40 + (2 * (j + q_) - k - 1) * 15, .8)
        cv = {(0, 0): 5.25, (1, 0): 10.5, (1, 1): 0, (2, 0): 21, (2, 1): 0, (2, 2): 0}[k, j]; f.box(X[k] - 14, y - 9, 32, 18, f"{S:.0f}\n{cv:g}", "g" if k == 0 else "w", 7)
assert abs(.25 * 21 - 5.25) < 1e-9
f.text(24, 91, "now", 7.5); f.text(102, 91, "step 1", 7.5); f.text(180, 91, "step 2", 7.5); f.text(204, 24, "upper: share\nlower: call,\nK = 100, r = 0", 7.2, "s"); f.text(204, 64, "q = 0.5", 7.5, "s", bold=True); f.save("50B-07")

z = 1.6449; es = phi(z) / .05; f = Fig(); a = f.graph((-3.5, 3.8), (0, .45), "loss [σ]", "density", ((0, "0"), (z, "VaR"), (es, "ES") if es - z > .3 else (3, "3")), ()); a.fill([(x, phi(x)) for x in span(z, 3.8, 60)], 0, "gg"); a.curve(phi); a.vline(z, 0, 1); a.vline(es, 1, .9); a.text(2.2, .2, "worst 5% of days"); a.text(-3.4, .37, f"VaR 95% = {z:.2f} σ"); a.text(-3.4, .29, f"mean of the tail: ES = {es:.2f} σ"); f.save("50B-08")
