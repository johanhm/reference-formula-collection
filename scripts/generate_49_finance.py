"""Draw accounting and corporate-finance figures (49A, 49B). The example company is checked for consistency."""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence

from figkit import TALL, Fig

# Example company, one year.
rev, cogs, opex, dep, intr, tax = 1000, 600, 220, 50, 10, .25
ebit = rev - cogs - opex - dep; pbt = ebit - intr; ni = pbt * (1 - tax)
wc, capex, repay, div = 20, 80, 10, 20; cfo = ni + dep - wc; dcash = cfo - capex - repay - div
o = {"cash": 50, "inv": 200, "fix": 400, "pay": 100, "debt": 200, "eq": 350}
c = {"cash": o["cash"] + dcash, "inv": o["inv"] + 25, "fix": o["fix"] + capex - dep, "pay": o["pay"] + 5, "debt": o["debt"] - repay, "eq": o["eq"] + ni - div}
for b in (o, c): assert abs(b["cash"] + b["inv"] + b["fix"] - b["pay"] - b["debt"] - b["eq"]) < 1e-9
assert c["inv"] - o["inv"] - (c["pay"] - o["pay"]) == wc
def n(v: float):
    return f"{v:,.0f}".replace(",", " ").replace("-", "−")

f = Fig(TALL)


def table(x: float, y: float, w: float, title: str, rows: Iterable[tuple[str, object, bool | int]]):
    f.text(x + w / 2, y, title, 8.5, bold=True); f.line(x, y + 4.5, x + w, y + 4.5, .9); y += 16
    at: dict[str, float] = {}
    for s, v, b in rows:
        if s == "-":
            f.line(x, y - 8, x + w, y - 8, .5); y += 3; continue
        f.text(x + 4, y, s, 8, "s", bold=bool(b)); f.text(x + w - 4, y, v, 8, "e", bold=bool(b)); at[s] = y - 3; y += 13.4
    return at


def sheet_(x: float, t: str, b: Mapping[str, float]):
    return table(x, 62, 140, t, (("cash", n(b["cash"]), False), ("stock, customer bills", n(b["inv"]), False), ("machines, buildings", n(b["fix"]), False), ("-", "", 0), ("assets", n(b["cash"] + b["inv"] + b["fix"]), True), ("-", "", 0), ("supplier bills", n(b["pay"]), False), ("loans", n(b["debt"]), False), ("equity", n(b["eq"]), False), ("-", "", 0), ("claims", n(b["pay"] + b["debt"] + b["eq"]), True)))


L = sheet_(4, "Balance sheet, 1 January", o); R = sheet_(395, "Balance sheet, 31 December", c)
I = table(198, 10, 144, "Income statement, year", (("revenue", n(rev), False), ("material, production", n(-cogs), False), ("operating cost", n(-opex), False), ("depreciation", n(-dep), False), ("-", "", 0), ("operating profit (EBIT)", n(ebit), True), ("interest", n(-intr), False), ("tax 25%", n(-pbt * tax), False), ("-", "", 0), ("net profit", n(ni), True)))
K = table(198, 152, 144, "Cash flow statement, year", (("profit after tax", n(ni), False), ("+ depreciation", n(dep), False), ("− more working capital", n(-wc), False), ("-", "", 0), ("operating cash flow", n(cfo), True), ("investment", n(-capex), False), ("loan repayment", n(-repay), False), ("dividend", n(-div), False), ("-", "", 0), ("change of cash", "+" + n(dcash), True)))
f.flow([(344, I["net profit"]), (356, I["net profit"]), (356, K["profit after tax"]), (344, K["profit after tax"])], .9)
f.flow([(342, I["net profit"] - 0), (372, I["net profit"]), (372, R["equity"]), (393, R["equity"])], .9)
f.flow([(342, K["change of cash"]), (384, K["change of cash"]), (384, R["cash"]), (393, R["cash"])], .9)
f.flow([(342, K["investment"]), (378, K["investment"]), (378, R["machines, buildings"]), (393, R["machines, buildings"])], .7, 1)
f.arrow(148, 118, 190, 118, 1.2); f.text(169, 112, "one year", 7.5, ital=True)
f.text(74, 232, "The balance sheet is a photo:\nwhat is owned and who paid for it.", 7.5, ital=True); f.text(465, 232, "The two statements are the film\nbetween the photos.", 7.5, ital=True)
f.text(74, 270, "equity: +90 profit − 20 dividend", 7.5); f.text(465, 270, "machines: +80 investment − 50 wear", 7.5); f.save("49A-01")
A = c["cash"] + c["inv"] + c["fix"]; print("ROE", ni / rev, rev / A, A / c["eq"], ni / c["eq"], "current", (c["cash"] + c["inv"]) / c["pay"], "debt/EBITDA", c["debt"] / (ebit + dep), "cover", ebit / intr, "equity ratio", c["eq"] / A)

f = Fig()
f.box(90, 6, 82, 22, f"return on equity\n{100 * ni / c['eq']:.0f}%", "g", 7.5, bold=True)
for i, (s, v, h) in enumerate((("profit margin", f"{100 * ni / rev:.0f}%", "price, cost"), ("asset turnover", f"{rev / A:.2f}", "speed, small stock"), ("equity multiplier", f"{A / c['eq']:.2f}", "loans: more risk"))):
    x = 10 + 86 * i; f.box(x, 48, 70, 24, f"{s}\n{v}", "w", 7.5); f.text(x + 35, 84, h, 7.5, ital=True); f.line(x + 35, 48, x + 35, 38, .8)
    if i: f.text(x - 8, 63, "×", 10)
f.line(45, 38, 217, 38, .8); f.arrow(131, 38, 131, 28, .8); f.save("49A-02")

f = Fig()
f.text(8, 10, "question", 7.5, "s", bold=True); f.text(98, 10, "ratio", 7.5, "s", bold=True); f.text(212, 10, "example", 7.5, "e", bold=True); f.text(256, 10, "healthy", 7.5, "e", bold=True); f.line(6, 14, 258, 14, .7)
for i, r in enumerate((("pay the next bills?", "current assets / short debt", f"{(c['cash'] + c['inv']) / c['pay']:.1f}", "> 1.5"), ("without selling stock?", "cash + receivables / short debt", "1.4", "> 1"), ("carry the interest?", "EBIT / interest", f"{ebit / intr:.0f}", "> 4"), ("repay the loans?", "net debt / EBITDA", f"{(c['debt'] - c['cash']) / (ebit + dep):.1f}", "< 3"), ("survive losses?", "equity / assets", f"{100 * c['eq'] / A:.0f}%", "> 30%"))):
    y = 28 + 14.4 * i
    for x, s, an in zip((8, 98, 212, 256), r, "ssee"): f.text(x, y, s, 7.3, an)
    f.line(6, y + 4.4, 258, y + 4.4, .25)
f.save("49A-03")

f = Fig(); fixed_cost, unit_price, unit_cost = 400, 50, 30; q = fixed_cost / (unit_price - unit_cost)
a = f.graph((0, 40), (0, 2000), "units sold [thousand]", "thousand EUR", (0, 10, 20, 30, 40), (0, 400, 1000, 2000)); f.poly([(a.X(0), a.Y(0)), (a.X(q), a.Y(unit_price * q)), (a.X(0), a.Y(fixed_cost))], 0, 0, "h1", True); f.poly([(a.X(q), a.Y(unit_price * q)), (a.X(40), a.Y(2000)), (a.X(40), a.Y(fixed_cost + unit_cost * 40))], 0, 0, "g", True)
a.curve(lambda x: unit_price * x); a.curve(lambda x: fixed_cost + unit_cost * x, dash=1); a.hline(fixed_cost, 2, .7); a.dots([(q, unit_price * q)], 2.4); a.text(q + 1, 760, f"break-even: {q:.0f} 000 units"); a.text(24, 1700, "revenue", "e"); a.text(39.5, 960, "total cost (dashed)", "e"); a.text(39.5, 170, "fixed cost 400 (dotted)", "e"); a.text(4, 1000, "loss area hatched"); f.save("49A-04")

f = Fig()
def x_49a_05(d: float):
    return 20 + 2.05 * d
paper_x = x_49a_05
f.line(paper_x(0), 48, paper_x(108), 48, 1.2)
for d, s in ((0, "buy parts"), (60, "sell"), (105, "customer pays")): f.line(paper_x(d), 43, paper_x(d), 53, 1.2)
f.arrow(paper_x(0), 28, paper_x(60), 28, .8, both=True, s=3); f.text(paper_x(30), 23, "stock 60 days", 7.5); f.arrow(paper_x(60), 28, paper_x(105), 28, .8, both=True, s=3); f.text(paper_x(82), 23, "customer takes 45 days", 7.5); f.text(paper_x(0), 40, "buy", 7.5, "s"); f.text(paper_x(60), 40, "sell", 7.5); f.text(paper_x(105), 40, "get paid", 7.5, "e")
f.rect(paper_x(30), 62, paper_x(105) - paper_x(30), 14, "g", .8); f.text(paper_x(67), 72, "75 days of own money tied up", 7.5, bold=True); f.line(paper_x(30), 44, paper_x(30), 62, .7, 1); f.text(paper_x(0), 72, "supplier 30 days", 7.5, "s"); f.text(paper_x(30), 88, "pay the supplier", 7.5); f.arrow(paper_x(30), 84, paper_x(30), 77, .7, s=3); f.save("49A-05")

# ---- 49B
f = Fig()
a = f.graph((0, 30), (0, 1050), "years", "value of 100", (0, 10, 20, 30), (100, 500, 1000))
for i, r in enumerate((.08, .05, .02)): a.curve(lambda t, *, r = r: 100 * (1 + r) ** t, dash=i)
a.text(1, 940, f"after 30 years:\n8% (solid): {100 * 1.08 ** 30:.0f}\n5% (dashed): {100 * 1.05 ** 30:.0f}\n2% (dotted): {100 * 1.02 ** 30:.0f}"); f.save("49B-01"); assert round(100 / 1.08 ** 10) == 46

f = Fig(); PV, i_, N = 200, .04, 25; An = PV * i_ / (1 - (1 + i_) ** -N); bal, rows = PV, list[tuple[int, float, float]]()
for t in range(1, N + 1): z = bal * i_; rows.append((t, z, An - z)); bal -= An - z
assert abs(bal) < 1e-9
a = f.graph((0, 26), (0, 16), "year", "payment [1000 EUR]", (1, 5, 10, 15, 20, 25), (0, 5, 10))
a.bars([(t, An) for t, _, _ in rows], .8, "w"); a.bars([(t, z) for t, z, _ in rows], .8, "gg"); a.text(1, 14, f"loan 200, 4%, 25 years: {An:.1f} per year, {An * N - PV:.0f} interest in total"); a.text(14.5, 8, "repayment (white)", bg=True); a.text(2.6, 1.6, "interest (gray)", bg=True); f.save("49B-02"); print("annuity", An, An * N - PV)

cf = (-100, 30, 40, 40, 30)
def npv(r: float, c_: Sequence[float] = cf):
    return sum(x / (1 + r) ** t for t, x in enumerate(c_))
N10 = npv(.10); f = Fig()
a = f.graph((-.6, 6), (-110, 60), "year", "cash flow", ((0, "0"), (1, "1"), (2, "2"), (3, "3"), (4, "4"), (5.3, "NPV")), (-100, 0, 40)); a.bars([(t, x) for t, x in enumerate(cf)], .56, "w"); a.bars([(t, x / 1.1 ** t) for t, x in enumerate(cf) if t], .56, "g"); a.bars([(5.3, N10)], .56, "k"); a.hline(0, 0, .6); a.text(1, -40, "white: cash flow\ngray: value today at 10%"); a.text(5.3, N10 + 10, f"+{N10:.1f}", "m", bold=True); f.save("49B-03")

lo, hi = 0, .5
for _ in range(60): lo, hi = ((lo + hi) / 2, hi) if npv((lo + hi) / 2) > 0 else (lo, (lo + hi) / 2)
f = Fig(); a = f.graph((0, .3), (-25, 45), "discount rate", "net present value", ((0, "0%"), (.1, "10%"), (.2, "20%"), (.3, "30%")), (-20, 0, 20, 40)); a.curve(npv); a.hline(0, 0, .5); a.dots([(lo, 0), (.1, N10)], 2.3); a.text(lo + .006, 5, f"internal rate {100 * lo:.1f}%"); a.text(.106, N10 + 4, f"NPV {N10:.1f} at 10%"); f.save("49B-04"); print("irr", lo, "npv", N10)

f = Fig(); a = f.axes(40, 8, 120, 62, (0, 1), (0, .12), "share of capital", "yearly cost", ((0, "0"), (.4, "40%"), (1, "100%")), ((0, "0"), (.05, "5%"), (.10, "10%")), grid=False); f.rect(a.X(0), a.Y(.0375), a.X(.4) - a.X(0), a.Y(0) - a.Y(.0375), "g", .9); f.rect(a.X(.4), a.Y(.1), a.X(1) - a.X(.4), a.Y(0) - a.Y(.1), "w", .9); w_ = .4 * .0375 + .6 * .1; a.hline(w_, 1, 1.2); f.text(a.X(.2), a.Y(.012), "loan", 7.5); f.text(a.X(.7), a.Y(.03), "equity", 7.5)
f.text(172, 22, "loan 5%, after 25% tax: 3.75%", 7.2, "s"); f.text(172, 36, "equity 10%", 7.2, "s"); f.text(172, 56, f"average {100 * w_:.1f}%: the return\na project must beat", 7.2, "s", bold=True); f.save("49B-05"); print("wacc", w_)

f = Fig(); wac, g = .08, .02; fc = [10 * 1.08 ** t for t in range(5)]; pv = [x / (1 + wac) ** (t + 1) for t, x in enumerate(fc)]; tv = fc[-1] * (1 + g) / (wac - g); ptv = tv / (1 + wac) ** 5
a = f.graph((.4, 7.6), (0, 200), "year", "value", ((1, "1"), (2, "2"), (3, "3"), (4, "4"), (5, "5"), (6.6, "after 5")), (0, 100, 200)); a.bars([(t + 1, x) for t, x in enumerate(pv)], .6, "g"); a.bars([(6.6, ptv)], .9, "gg"); a.text(.7, 160, f"five years: {sum(pv):.0f}, afterwards: {ptv:.0f}\n{100 * ptv / (ptv + sum(pv)):.0f}% of the value lies beyond year 5"); f.save("49B-06"); print("dcf", sum(pv), ptv)

f = Fig(); a = f.graph((0, 20), (-10, 50), "return on all assets [%]", "return on equity [%]", (0, 5, 10, 15, 20), (0, 20, 40))
for i, de in enumerate((0, 1, 2)): a.curve(lambda r, *, de = de: r + (r - 5) * de, dash=i)
a.dots([(5, 5)], 2.4); a.hline(0, 0, .5); a.text(5.4, .8, "at the loan rate, debt changes nothing"); a.text(.5, 42, "solid: no debt\ndashed: D/E = 1\ndotted: D/E = 2"); f.save("49B-07")

base = {"price": 1.0, "volume": 1.0, "cost": 1.0, "invest": 1.0, "rate": 1.0}


def val(**k: float):
    d = {**base, **k}; y_ = [100 * d["price"] * d["volume"] - 60 * d["cost"] * d["volume"] - 5] * 4; return -100 * d["invest"] + sum(x / (1 + .1 * d["rate"]) ** (t + 1) for t, x in enumerate(y_))


b0 = val(); sw = sorted(((abs(val(**{k: 1.1}) - val(**{k: .9})), k, val(**{k: .9}), val(**{k: 1.1})) for k in base), reverse=True); f = Fig()
def x_49b_08(v_: float):
    return 158 + 1.75 * (v_ - b0)
paper_x = x_49b_08
for i, (_, k, lo_, hi_) in enumerate(sw):
    y = 16 + 13.6 * i; f.rect(min(paper_x(lo_), paper_x(hi_)), y, abs(paper_x(hi_) - paper_x(lo_)), 9.5, "g", .8); f.text(66, y + 7.5, {"price": "selling price", "cost": "unit cost", "volume": "units sold", "invest": "investment", "rate": "discount rate"}[k], 7.5, "e")
    f.text(max(paper_x(lo_), paper_x(hi_)) + 3, y + 7.5, f"{max(lo_, hi_) - b0:+.0f}", 7, "s"); f.text(min(paper_x(lo_), paper_x(hi_)) - 3, y + 7.5, f"{min(lo_, hi_) - b0:+.0f}".replace("-", "−"), 7, "e")
f.line(paper_x(b0), 11, paper_x(b0), 86, 1); f.text(paper_x(b0), 8, f"base value {b0:.0f}", 7.5, bold=True); f.save("49B-08")
