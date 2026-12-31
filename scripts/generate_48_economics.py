"""Draw the economics figures (48A micro, 48B macro) from small stated models."""
from math import pi, sin, sqrt

from figkit import Fig, span

f = Fig()  # demand P = 100 - Q, supply P = 20 + Q
a = f.graph((0, 80), (0, 110), "quantity Q", "price P", (0, 40, 80), (20, 60, 100))
f.poly([(a.X(0), a.Y(100)), (a.X(40), a.Y(60)), (a.X(0), a.Y(60))], 0, 0, "h1", True); f.poly([(a.X(0), a.Y(20)), (a.X(40), a.Y(60)), (a.X(0), a.Y(60))], 0, 0, "g", True)
a.curve(lambda q: 100 - q, 0, 80); a.curve(lambda q: 20 + q, 0, 80); a.dots([(40, 60)], 2.4); a.hline(60, 1, .6, 0, 40); a.text(44, 57, "equilibrium"); a.text(74, 34, "demand", "e"); a.text(66, 97, "supply", "e"); a.text(3, 66, "buyer surplus", bg=True); a.text(3, 47, "seller surplus", bg=True); f.save("48A-01")

f = Fig()
a = f.graph((0, 100), (0, 110), "quantity Q", "price, revenue", (0, 50, 100), (0, 50, 100)); a.curve(lambda q: 100 - q); a.curve(lambda q: q * (100 - q) / 25, dash=1); a.vline(50, 2, .6); a.dots([(50, 50), (50, 100)], 2); a.text(2, 70, "elastic: a lower price\nraises revenue", bg=True); a.text(98, 70, "inelastic: a lower price\ncuts revenue", "e", bg=True); a.text(53, 55, "|E| = 1"); a.text(66, 20, "demand", "e"); a.text(62, 100, "revenue (dashed)", "s"); f.save("48A-02")

def C(q: float):
    return 50 + 12 * q - 1.6 * q * q + .1 * q ** 3
def MC(q: float):
    return 12 - 3.2 * q + .3 * q * q
def AC(q: float):
    return C(q) / q
def AVC(q: float):
    return 12 - 1.6 * q + .1 * q * q
qm = min(span(1, 14, 5000), key=AC); f = Fig()
a = f.graph((0, 14), (0, 30), "quantity Q", "cost per unit", (0, 5, 10), (0, 10, 20, 30)); a.curve(MC, .1, 13); a.curve(AC, 1.75, 14, dash=1); a.curve(AVC, .1, 14, dash=2); a.dots([(qm, AC(qm)), (8, AVC(8))], 2.2); a.text(11.4, 26, "marginal cost", "e"); a.text(3.6, 23, "average cost (dashed)"); a.text(9.2, 3.4, "average variable (dotted)"); f.save("48A-03")

f = Fig()  # P = 100 - Q, MC = 20
a = f.graph((0, 100), (0, 110), "quantity Q", "price P", (0, 40, 80), (20, 60, 100)); f.rect(a.X(0), a.Y(60), a.X(40) - a.X(0), a.Y(20) - a.Y(60), "g", 0); f.poly([(a.X(40), a.Y(60)), (a.X(80), a.Y(20)), (a.X(40), a.Y(20))], 0, 0, "h1", True)
a.curve(lambda q: 100 - q); a.curve(lambda q: 100 - 2 * q, 0, 50, dash=1); a.hline(20, 0, 1); a.vline(40, 2, .6); a.dots([(40, 60), (80, 20)], 2.3); a.dots([(40, 20)], 2, "w"); a.text(43, 64, "one seller: MR = MC"); a.text(98, 32, "competition: P = MC", "e"); a.text(20, 38, "profit", "m"); a.text(62, 48, "lost trade", "s"); a.text(76, 9, "marginal cost", "e"); f.save("48A-04")

f = Fig()  # Cobb-Douglas x^.5 y^.5, budget 2x + y = 12
a = f.graph((0, 8), (0, 14), "good 1", "good 2", (0, 3, 6), (0, 6, 12)); a.curve(lambda x: 12 - 2 * x, 0, 6, w=1.5)
for u, d in ((sqrt(18), 0), (3, 1), (5.4, 1)):
    a.data([(x, u * u / x) for x in span(u * u / 14, 8, 160)], 1, d)
a.dots([(3, 6)], 2.5); a.text(3.35, 6.6, "best choice: the budget line\ntouches the highest curve", bg=True); a.text(4.6, .9, "budget line", "e"); a.text(7.9, 10.6, "dashed: less and more satisfaction", "e"); f.save("48A-05")

f = Fig()
P = {("quiet", "quiet"): (-1, -1), ("quiet", "talk"): (-10, 0), ("talk", "quiet"): (0, -10), ("talk", "talk"): (-5, -5)}
f.text(118, 9, "player B", 7.5, bold=True); f.text(14, 58, "player A", 7.5, bold=True, rot=-90)
for j, s in enumerate(("quiet", "talk")):
    f.text(87 + 62 * j, 21, s, 7.5, ital=True); f.text(52, 44 + 32 * j, s, 7.5, "e", ital=True)
    for i, t in enumerate(("quiet", "talk")):
        x, y, v = 56 + 62 * j, 25 + 32 * i, P[(t, s)]; f.rect(x, y, 62, 32, "g" if (t, s) == ("talk", "talk") else "w", 1); f.text(x + 31, y + 19, f"{v[0]}, {v[1]}".replace("-", "−"), 9, bold=(t, s) == ("talk", "talk"))
for t in ("quiet", "talk"): assert P[("talk", t)][0] > P[("quiet", t)][0]
f.text(188, 34, "talking is better for\neach player, whatever\nthe other does", 7.5, "s"); f.text(188, 70, "result −5, −5 although\n−1, −1 was possible", 7.5, "s", bold=True); f.save("48A-06")

f = Fig()  # demand 100-Q, private 20+Q, external 20
a = f.graph((0, 80), (0, 110), "quantity Q", "price P", (0, 30, 40, 80), (20, 60, 100)); f.poly([(a.X(30), a.Y(70)), (a.X(40), a.Y(80)), (a.X(40), a.Y(60))], 0, 0, "h1", True); a.curve(lambda q: 100 - q); a.curve(lambda q: 20 + q); a.curve(lambda q: 40 + q, 0, 70, dash=1); a.dots([(40, 60), (30, 70)], 2.3); a.arrow(62, 82, 62, 102, both=True, s=3); a.text(60, 101, "outside cost", "e"); a.text(12, 20, "private cost"); a.text(2, 54, "true cost (dashed)", bg=True); a.text(66, 22, "demand", "e"); a.text(46, 47, "without tax", bg=True); a.text(27, 86, "best for all", "e"); f.save("48A-07")

f = Fig()
f.text(8, 14, "output of one worker per day", 7.5, "s", bold=True); f.line(6, 18, 150, 18, .7)
for i, r in enumerate((("", "pumps", "valves"), ("Company X", "6", "3"), ("Company Y", "1", "2"))):
    for x, s in zip((8, 82, 124), r): f.text(x, 30 + 13 * i, s, 7.8, "s", bold=(i == 0))
f.line(6, 34, 150, 34, .3)
f.text(8, 72, "one valve costs X two pumps, Y half a pump", 7.5, "s"); f.text(8, 86, "X makes pumps, Y valves: both gain by trading", 7.5, "s", bold=True)
a = f.axes(190, 10, 62, 50, (0, 3.6), (0, 7), "valves", "", (0, 2, 3), (0, 1, 6)); a.curve(lambda v: 6 - 2 * v, 0, 3); a.curve(lambda v: 1 - .5 * v, 0, 2, dash=1); a.text(1.5, 4.6, "X", bold=True); a.text(.55, 1.3, "Y", bold=True); f.text(172, 36, "pumps", 7.5, rot=-90); f.save("48A-08")

# ---- 48B
f = Fig()
f.box(12, 34, 62, 26, "households", "w", 8); f.box(188, 34, 62, 26, "companies", "g", 8); f.box(102, 38, 56, 18, "state, banks", "w", 7.5)
f.flow([(43, 34), (43, 12), (219, 12), (219, 34)]); f.text(131, 9, "spending on goods", 7.5); f.flow([(219, 60), (219, 84), (43, 84), (43, 60)]); f.text(131, 81, "wages and profit", 7.5); f.arrow(74, 43, 102, 43, .8); f.arrow(158, 43, 188, 43, .8); f.text(131, 31, "taxes, savings → public spending, investment", 7, ital=True); f.arrow(102, 52, 74, 52, .8, 1); f.text(131, 68, "dashed: transfers", 7, ital=True); f.save("48B-01")

f = Fig()
a = f.graph((0, 40), (0, 105), "years", "buying power of 100", (0, 10, 20, 30, 40), (0, 50, 100))
for i, r in enumerate((.02, .05, .10)):
    a.curve(lambda t, *, r = r: 100 / (1 + r) ** t, dash=i)
a.text(24, 68, f"2%: {100 / 1.02 ** 40:.0f} left after 40 years"); a.text(24, 40, f"5% (dashed): {100 / 1.05 ** 40:.0f}"); a.text(3, 12, f"10% (dotted): {100 / 1.1 ** 40:.0f}"); f.save("48B-02")

f = Fig()
a = f.graph((0, 10), (-6, 6), "inflation [%]", "real rate [%]", yt=(-5, 0, 5)); a.curve(lambda p: ((1.04) / (1 + p / 100) - 1) * 100); a.curve(lambda p: 4 - p, dash=1); a.hline(0, 0, .5); a.text(4.3, .8, "savings lose value beyond this point"); a.dots([(4, 0)], 2.2); a.text(.3, -4.4, "deposit paying 4%; dashed: simple difference"); f.save("48B-03")

f = Fig()
a = f.graph((0, 8), (0, 13), "inflation π [%]", "policy rate [%]", (0, 2, 4, 6, 8), (0, 4, 8, 12))
for y_, d in ((0, 0), (2, 1), (-2, 2)):
    a.curve(lambda p, *, y_ = y_: max(0, 1 + p + .5 * (p - 2) + .5 * y_), dash=d)
a.dots([(2, 3)], 2.2); a.text(2.2, 1.6, "target: 2% inflation, 3% rate"); a.text(.3, 11, "dashed: overheated, output 2% above normal"); a.text(.3, 9, "dotted: weak, output 2% below normal"); f.save("48B-04")

al, s_, dl = .33, .25, .08; ks = (s_ / dl) ** (1 / (1 - al)); f = Fig()
a = f.graph((0, 12), (0, 2.5), "capital per worker k", "per worker", ((0, "0"), (ks, "k∗"), (12, "12")), (0, 1, 2)); a.curve(lambda k: k ** al); a.curve(lambda k: s_ * k ** al, dash=1); a.curve(lambda k: dl * k, dash=2); a.dots([(ks, dl * ks)], 2.4); a.text(7.6, 1.68, "output"); a.text(5.4, .12, "saving (dashed)"); a.text(11.8, 1.2, "wear and growth (dotted)", "e"); f.save("48B-05"); print("Solow k*", round(ks, 2))

f = Fig()
def g(t: float):
    return 1.4 * sin(2 * pi * t / 8 - .6)
a = f.graph((0, 20), (96, 116), "years", "output (index)", (0, 5, 10, 15, 20), (100, 110))
def tr(t: float):
    return 98 + .8 * t
a.curve(lambda t: tr(t) + 1.7 * g(t)); a.curve(tr, dash=1); a.text(4.2, 107, "boom: prices rise,\njobs easy to find", "m"); a.text(10, 98.5, "recession: low orders, unemployment", "s"); a.text(.3, 113, "long-run trend (dashed)"); f.save("48B-06")

f = Fig()
f.box(14, 12, 70, 22, "100 EUR today", "w", 8); f.box(172, 12, 76, 22, "103.00 EUR", "w", 8); f.arrow(84, 23, 172, 23); f.text(128, 18, "invest at 3%", 7.5); f.flow([(49, 34), (49, 62)]); f.text(54, 51, "spot 1.10", 7.5, "s"); f.box(14, 62, 70, 22, "110 USD", "g", 8); f.arrow(84, 73, 172, 73); f.text(128, 68, "invest at 5%", 7.5); f.box(172, 62, 76, 22, "115.50 USD", "g", 8); f.flow([(210, 62), (210, 34)]); F = 1.10 * 1.05 / 1.03; f.text(206, 51, f"forward {F:.4f}", 7.5, "e", bold=True); assert abs(115.5 / F - 103) < 1e-9; f.save("48B-07")

f = Fig()
a = f.graph((0, 30), (40, 160), "years", "debt [% of output]", (0, 10, 20, 30), (50, 100, 150))
for i, (r, g_, pb) in enumerate(((.02, .04, 0), (.05, .03, 0), (.05, .03, 2))):
    d, pts = 80, [(0, 80)]
    for t in range(1, 31): d = d * (1 + r) / (1 + g_) - pb; pts.append((t, d))
    a.data(pts, dash=i); print("debt", round(d, 1))
a.text(1, 140, "rate 5%, growth 3%: snowball (dashed)"); a.text(29.5, 91, "same, 2% budget surplus (dotted)", "e"); a.text(1, 45, "rate 2%, growth 4%: shrinks (solid)"); f.save("48B-08")
