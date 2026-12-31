"""Draw strategy, marketing (51A) and operations (51B) figures."""
from collections.abc import Iterable
from math import exp, log, log2, pi, sqrt

import numpy as np
from figkit import Fig, Point, span

rng = np.random.default_rng(3)
f = Fig()
f.box(96, 34, 70, 26, "rivals in\nthe industry", "g", 7.5, bold=True)
for x, y, s, p, q in ((96, 4, "new entrants", (131, 21), (131, 34)), (96, 73, "substitutes", (131, 73), (131, 60)), (6, 38, "suppliers", (76, 47), (96, 47)), (186, 38, "customers", (186, 47), (166, 47))):
    f.box(x, y, 70, 18, s, "w", 7.5); f.arrow(*p, *q, 1.2)
f.text(8, 16, "entry barriers?", 7, "s", ital=True); f.text(8, 72, "how many, how special?", 7, "s", ital=True); f.text(254, 72, "how big, how easy to switch?", 7, "e", ital=True); f.save("51A-01")

f = Fig()
for i, s in enumerate(("company structure, finance, law", "people and skills", "technology development", "purchasing")): f.rect(10, 6 + 11 * i, 200, 11, "w", .8); f.text(110, 14 + 11 * i, s, 7.2)
for i, s in enumerate(("inbound\nlogistics", "production", "outbound\nlogistics", "marketing,\nsales", "service")):
    f.rect(10 + 40 * i, 50, 40, 32, "g", .8); f.text(30 + 40 * i, 68 if "\n" not in s else 64, s, 7)
f.poly([(210, 6), (252, 44), (210, 82)], 1.1, 0, "gg"); f.text(226, 47, "margin", 7.5, bold=True); f.save("51A-02")

f = Fig()
for x, y, s, t, fl in ((40, 6, "question mark", "invest or stop", "w"), (106, 6, "star", "invest, defend", "g"), (40, 42, "poor dog", "sell or close", "w"), (106, 42, "cash cow", "collect the cash", "gg")): f.rect(x, y, 66, 36, fl, 1); f.text(x + 33, y + 16, s, 8, bold=True); f.text(x + 33, y + 28, t, 7, ital=True)
f.text(28, 42, "market growth", 7.5, rot=-90); f.arrow(35, 76, 35, 8, .7, s=3); f.text(106, 92, "relative market share", 7.5); f.arrow(42, 84, 170, 84, .7, s=3); f.text(184, 26, "typical path:", 7.5, "s", bold=True); f.text(184, 38, "question mark → star\n→ cash cow", 7.5, "s"); f.text(184, 66, "cash from the cow pays\nfor the next question", 7.5, "s"); f.save("51A-03")

innovation_rate, imitation_rate = .03, .38
def F_(t: float):
    return (1 - exp(-(innovation_rate + imitation_rate) * t)) / (1 + imitation_rate / innovation_rate * exp(-(innovation_rate + imitation_rate) * t))
ts = log(imitation_rate / innovation_rate) / (innovation_rate + imitation_rate); f = Fig(); a = f.graph((0, 20), (0, 1.08), "years since launch", "share of market", (0, 5, 10, 15, 20), (0, .5, 1)); a.curve(F_); a.curve(lambda t: (innovation_rate + imitation_rate * F_(t)) * (1 - F_(t)) * 5, dash=1); a.vline(ts, 2, .6); a.text(10.5, .72, "buyers so far"); a.text(12.6, .3, "yearly sales (dashed, scaled)"); a.text(.3, .92, f"sales peak after {ts:.1f} years"); f.save("51A-04"); print("Bass peak", ts)

f = Fig(); cac, mm, ch = 300, 25, .02; cum: list[float] = [-cac]
for t in range(1, 49): cum.append(cum[-1] + mm * (1 - ch) ** (t - 1))
pb = next(i for i, v in enumerate(cum) if v >= 0); ltv = mm / ch; a = f.graph((0, 48), (-320, 520), "months", "cash per customer [EUR]", (0, 12, 24, 36, 48), (-300, 0, 300)); a.data(list(enumerate(cum))); a.hline(0, 0, .5); a.dots([(pb, cum[pb]), (0, -cac)], 2.3); a.text(pb + 1, -80, f"payback after {pb} months"); a.text(2.2, -285, "cost to win the customer: 300"); a.text(1, 420, f"25 per month, 2% leave each month: LTV = {ltv:.0f}"); f.save("51A-05"); print("payback", pb)

f = Fig()
def Y(v: float):
    return 84 - .72 * v
f.rect(30, Y(40), 60, Y(0) - Y(40), "gg", .9); f.text(60, Y(18), "cost 40", 8); f.rect(30, Y(70), 60, Y(40) - Y(70), "g", .9); f.text(60, Y(52), "profit 30", 8); f.rect(30, Y(100), 60, Y(70) - Y(100), "w", .9); f.text(60, Y(82), "gain of buyer 30", 7.5)
for v, s in ((40, "lowest price: cost"), (70, "price 70"), (100, "value to the customer 100")): f.line(90, Y(v), 104, Y(v), .7); f.text(108, Y(v) + 3, s, 7.5, "s", bold=(v == 70))
f.text(108, 74, "margin = 30/70 = 43% of the price", 7.5, "s"); f.text(108, 86, "markup = 30/40 = 75% on the cost", 7.5, "s"); f.save("51A-06")

f = Fig(); f.rect(10, 40, 12, 12, "g", 1); ev = .6 * 90 + .4 * -50; best = max(ev, 20); assert ev == 34
f.line(22, 46, 76, 24, .9); f.line(22, 46, 76, 76, .9); f.text(46, 28, "develop", 7.5, "e") ; f.text(44, 72, "buy", 7.5, "e"); f.circle(83, 24, 7, "w", 1); f.line(90, 24, 146, 12, .9); f.line(90, 24, 146, 42, .9); f.text(116, 11, "works, 60%", 7.5); f.text(112, 44, "fails, 40%", 7.5); f.text(150, 15, "+90", 8.5, "s"); f.text(150, 45, "−50", 8.5, "s"); f.line(76, 76, 146, 76, .9); f.text(150, 79, "+20 for sure", 8.5, "s"); f.text(178, 26, "expected value\n0.6 · 90 − 0.4 · 50 = 34", 7.5, "s", bold=True); f.text(20, 92, "square: decision, circle: chance", 7.2, "s", ital=True); f.save("51A-07")

f = Fig()
for r, y, fl, t in ((41, 47, "w", "total"), (28, 58, "g", "reachable"), (15, 70, "gg", "realistic")): f.circle(52, y, r, fl, 1); f.text(52, y - r + 11, t, 7.4, bold=True)
f.text(110, 14, "from the top", 7.6, "s", bold=True); f.text(110, 25, "10 million cars × 2 sensors × 3 €: 60 M€", 7.2, "s"); f.text(110, 36, "× 30% suitable × 10% share: 1.8 M€", 7.2, "s")
f.line(108, 44, 258, 44, .5); f.text(110, 58, "from the bottom", 7.6, "s", bold=True); f.text(110, 69, "4 customers × 150 000 pieces × 3 €: 1.8 M€", 7.2, "s"); f.text(110, 84, "both agree: plausible", 7.4, "s", ital=True); assert abs(10e6 * 2 * 3 * .3 * .1 - 4 * 150000 * 3) < 1
f.save("51A-08")

# ---- 51B
f = Fig(); arr = np.cumsum(rng.exponential(1.0, 16)); dep, t = list[float](), 0
for x in arr: t = max(t, x) + rng.uniform(.6, 1.1); dep.append(t)
a = f.graph((0, max(dep) + .5), (0, 17), "time", "orders", (), (0, 5, 10, 15))
def st(T_: Iterable[float]) -> list[Point]:
    return [z for k, x in enumerate(T_) for z in ((x, k), (x, k + 1))]
f.poly([(a.X(u), a.Y(v)) for u, v in st(arr)] + [(a.X(u), a.Y(v)) for u, v in reversed(st(dep))], 0, 0, "l", True); a.data([(0, 0)] + st(arr), 1.3); a.data([(0, 0)] + st(dep), 1.3, 1); k = 10; a.arrow(arr[k], k + .5, dep[k], k + .5, both=True, s=3); a.text(.5, 14.5, "solid: orders in\ndashed: orders out"); a.text(dep[k] + .3, k - 1.7, "*W*: time of one order"); a.text(max(dep), 2.2, "vertical gap *L*: orders in progress", "e"); f.save("51B-01")

f = Fig()
for i, (s, c) in enumerate((("place", 90), ("solder", 75), ("test", 45), ("pack", 80))):
    x = 14 + 40 * i; f.rect(x, 72 - .62 * c, 28, .62 * c, "gg" if c == 45 else "g", .9); f.text(x + 14, 68 - .62 * c, str(c), 7.5, bold=(c == 45)); f.text(x + 14, 82, s, 7.5)
f.line(8, 72 - .62 * 45, 172, 72 - .62 * 45, .8, 1); f.line(8, 72, 172, 72, .7); f.text(180, 26, "the line makes 45 per hour:\nonly improving the test\nstation helps", 7.2, "s"); f.text(180, 66, f"OEE = 0.90 · 0.95 · 0.98\n= {100 * .9 * .95 * .98:.0f}%", 7.5, "s", bold=True); f.save("51B-02")

f = Fig(); a = f.graph((0, 1), (0, 12), "utilization ρ", "waiting / work time", ((0, "0%"), (.5, "50%"), (.8, "80%"), (1, "100%")), (0, 1, 4, 9)); a.curve(lambda r: r / (1 - r), 0, .922); a.curve(lambda r: .25 * r / (1 - r), 0, .979, dash=1); a.dots([(.5, 1), (.8, 4), (.9, 9)], 2.2); a.text(.76, 9.4, "random arrivals and work", "e"); a.text(.6, 6.8, "90% busy: waiting takes 9 times\nas long as the work itself", "e"); a.text(.42, 2.6, "dashed: half the variation", "e"); f.save("51B-03")

f = Fig(); D, S, H = 12000, 60, 2.5; Qe = sqrt(2 * D * S / H); a = f.graph((0, 2000), (0, 3600), "order quantity", "cost per year", (0, 500, 1000, 1500, 2000), (0, 1000, 2000, 3000)); a.curve(lambda x: D * S / x + H * x / 2, 210, 2000); a.curve(lambda x: D * S / x, 205, 2000, dash=1); a.curve(lambda x: H * x / 2, dash=2); a.dots([(Qe, sqrt(2 * D * S * H))], 2.3); a.text(Qe, 2350, f"best: {Qe:.0f} pieces", "m"); a.text(1980, 3100, "total", "e"); a.text(1980, 700, "ordering (dashed)", "e"); a.text(1980, 1500, "storage (dotted)", "e", bg=True); f.save("51B-04"); print("EOQ", Qe)

f = Fig(); a = f.graph((0, 30), (0, 130), "days", "", (0, 10, 20, 30), ((25, "safety"), (55, "reorder"))); lv, pts, nxt, od = 120.0, list[Point](), None, 0
for k in range(301):
    t = k / 10; pts.append((t, lv)); lv -= .62 * (1 + .8 * np.sin(1.3 * t) * np.sin(.37 * t))
    if lv < 55 and nxt is None: nxt = t + 5; a.dots([(t, lv)], 2.2)
    if nxt is not None and t >= nxt: pts.append((t + .05, lv)); lv += 80; nxt = None
f.rect(a.X(0), a.Y(25), a.w, a.Y(0) - a.Y(25), "g", 0); a.data(pts, 1.3); a.hline(55, 1, .6); a.text(12.4, 112, "dot: order placed, arrives 5 days later"); a.text(29.5, 9, "safety stock covers late or large demand", "e"); f.save("51B-05")

f = Fig(); a = f.graph((1, 1000), (0, 105), "units made in total", "cost per unit [%]", (1, 10, 100, 1000), (0, 50, 100), logx=True)
for b, d in ((.9, 1), (.8, 0)): a.curve(lambda n, *, b = b: 100 * n ** log2(b), dash=d)
a.text(150, 56, "90% curve (dashed)"); a.text(1.3, 20, "80% curve: each doubling saves 20%"); f.save("51B-06")

cu, co = 30, 10; cr = cu / (cu + co); z = .6745; f = Fig(); a = f.graph((40, 160), (0, .023), "demand", "probability", ((60, "60"), (100, "100"), (100 + 20 * z, f"{100 + 20 * z:.0f}"), (150, "150")), ())
def nd(x: float):
    return exp(-((x - 100) / 20) ** 2 / 2) / (20 * sqrt(2 * pi))
a.fill([(x, nd(x)) for x in span(40, 100 + 20 * z, 80)], 0, "g"); a.curve(nd); a.vline(100 + 20 * z, 0, 1.1); a.text(94, .005, "75%: demand is met", "m"); a.text(41, .0205, "order 113, above the mean:\na missing unit costs more\nthan one left over"); f.save("51B-07"); print("critical ratio", cr)

f = Fig(); ops = (42, 25, 31, 38, 22, 28); takt = 60; st_, cur, load = list[list[int]](), list[int](), 0
for o_ in ops:
    if load + o_ > takt: st_.append(cur); cur, load = list[int](), 0
    cur.append(o_); load += o_
st_.append(cur); print("stations", st_, sum(ops) / takt)
for i, s in enumerate(st_):
    y = 76
    for j, o_ in enumerate(s): f.rect(20 + 38 * i, y - .95 * o_, 26, .95 * o_, "wg"[j % 2], .9); f.text(33 + 38 * i, y - .475 * o_ + 3, str(o_), 7.5); y -= .95 * o_
    f.text(33 + 38 * i, 87, f"station {i + 1}", 7)
f.line(12, 76, 176, 76, .7); f.line(12, 76 - .95 * takt, 176, 76 - .95 * takt, 1, 1); f.text(180, 22, "takt 60 s", 8, "s", bold=True); f.text(180, 42, f"work {sum(ops)} s in {len(st_)} stations:\nbalance {100 * sum(ops) / takt / len(st_):.0f}%", 7.5, "s"); f.text(180, 70, "numbers: seconds\nper work step", 7.2, "s", ital=True); f.save("51B-08")
