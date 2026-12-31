"""Draw innovation (56A) and entrepreneurship (56B) figures."""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from math import exp, pi, sin

from figkit import WIDE, Fig, span


def table(f: Fig, cols: Sequence[tuple[float, str]], rows: Iterable[Sequence[object]], y: float =9, step: float =13, size: float =7.2, width: float | None =None, bold0: bool =True, italic: Iterable[int] =()):
    for x, h in cols: f.text(x, y, h, size, "s", bold=True)
    w = width or f.w - 2; x0 = cols[0][0] - 4; f.line(x0, y + 3.5, w, y + 3.5, .8)
    for i, r in enumerate(rows):
        Y = y + (i + 1) * step
        for k, ((x, _), t) in enumerate(zip(cols, r)): f.text(x, Y, t, size, "s", bold=bold0 and k == 0, ital=k in italic)
        f.line(x0, Y + step * .3, w, Y + step * .3, .25)

# ---- 56A innovation
f = Fig(WIDE); a = f.axes(30, 6, 262, 80, (0, 10), (0, 10.6), "effort, years", "performance", [], [], grid=False)
def s_56a_01(t: float, t0: float, top: float, k: float, base: float = 0):
    return base + top / (1 + exp(-k * (t - t0)))
growth_curve = s_56a_01
a.curve(lambda t: growth_curve(t, 2.2, 4.6, 1.9), 0, 6.8, 1.5); a.curve(lambda t: growth_curve(t, 6.4, 8.6, 1.25, .4), 3.0, 10, 1.5); a.hline(4.7, 1, .6, 3.6, 10)
a.text(.1, 2.3, "start", "s", ital=True); a.text(1.15, 3.6, "growth", "s", ital=True); a.text(4.3, 5.1, "limit of the old technology", "m"); a.text(4.6, .55, "new one: worse at first", "s"); a.text(9.9, 9.6, "new technology", "e")
table(f, ((312, "kind of innovation"), (410, "example")), (("small improvement", "motor 1% more efficient"), ("new combination", "electric motor and bicycle"), ("new technology", "LED instead of filament lamp"), ("new business model", "pay per flight hour, not per engine"), ("new process", "assembly line, 3D printing")), y=14, step=15, size=7.6, width=536); f.save("56A-01")

f = Fig(); a = f.axes(30, 6, 222, 66, (0, 10), (0, 10), "time", "performance", [], [], grid=False)
f.poly([(a.X(0), a.Y(4.4)), (a.X(10), a.Y(7.4)), (a.X(10), a.Y(5.2)), (a.X(0), a.Y(2.2))], 0, 0, "g", True); f.text(a.X(1.8), a.Y(3.4), "what customers need", 7.2, rot=-5.5)
a.curve(lambda t: 4.6 + .52 * t, w=1.4); a.curve(lambda t: .4 + .82 * t, 0, 10, 1.4, 1); a.text(.2, 8.6, "established product: too good, too expensive", "s"); a.text(6.4, 3.4, "newcomer: simple and cheap", "s"); f.save("56A-02")

f = Fig()
for x, y, s, t in ((58, 34, "desirable", ""), (106, 34, "feasible", ""), (82, 63, "viable", "")): f.circle(x, y, 29, None, 1.1)
f.text(49, 29, "desirable", 7.4, bold=True); f.text(116, 29, "feasible", 7.4, bold=True); f.text(82, 80, "viable", 7.4, bold=True); f.circle(82, 43, 6.5, "k", 0)
for i, (s, t) in enumerate((("desirable", "does anybody want it?"), ("feasible", "can we build it, may we?"), ("viable", "does it earn money?"), ("black", "the place to be"))): f.text(150, 14 + 21 * i, s, 7.6, "s", bold=True); f.text(150, 23.5 + 21 * i, t, 7.2, "s", ital=True)
f.save("56A-03")

f = Fig()
for x in (6, 131): f.poly([(x, 44), (x + 62, 14), (x + 125, 44), (x + 62, 74)], 1.1, 0, "l", True); f.line(x + 62, 14, x + 62, 74, .6, 2)
for x, s in ((40, "discover"), (98, "define"), (165, "develop"), (223, "deliver")): f.text(x, 47, s, 7.8, bold=True)
f.text(68, 9, "the right problem", 7.4, ital=True); f.text(193, 9, "the right solution", 7.4, ital=True); f.text(68, 87, "watch and ask users", 7.2); f.text(193, 87, "sketch, build, test, repeat", 7.2); f.save("56A-04")

f = Fig(); N = (100, 30, 8, 3, 1); L = ("ideas", "checked", "prototype", "launched", "success"); 
for i, (n_, s) in enumerate(zip(N, L)):
    h = 6 + 52 * (n_ / 100) ** .55; x = 6 + 52 * i; f.rect(x, 42 - h / 2, 36, h, ("w", "l", "g", "gg", "k")[i], .9); f.text(x + 18, 45, n_ if i < 4 else "", 8.6, bold=True); f.text(x + 18, 80, s, 7.3)
    if i < 4: f.line(x + 44, 12, x + 44, 72, .8, 1); f.poly([(x + 44, 6), (x + 48, 11), (x + 44, 16), (x + 40, 11)], .8, 0, "w", True)
f.text(232, 32, "1", 8.6, bold=True); f.text(131, 92, "diamond: decide go, change or stop", 7.3, ital=True); f.save("56A-05")

f = Fig(); T = ("principle observed", "concept described", "shown in the laboratory", "parts tested in the laboratory", "tested in a realistic environment", "prototype in a realistic environment", "prototype in real operation", "complete and qualified", "proven in use")
for i, s in enumerate(T): y = 85 - 9.8 * i; f.rect(6, y - 6.5, 20 + 13.5 * i, 8.6, ("w", "w", "w", "l", "l", "l", "g", "g", "gg")[i], .6); f.text(10, y, i + 1, 7.4, "s", bold=True); f.text(140, y, s, 7.2, "s")
f.save("56A-06")

f = Fig(); f.text(40, 9, "contradiction", 7.8, bold=True); f.arrow(16, 72, 118, 72, .8); f.arrow(16, 72, 16, 14, .8); f.text(67, 83, "strength", 7.4); f.text(9, 44, "light weight", 7.4, rot=-90)
f.poly([(24 + 86 * u, 24 + 40 * u ** 1.0) for u in span(0, 1, 10)], 1.2, 1); f.text(48, 58, "compromise", 7.2, ital=True); f.dot(104, 22, 3); f.arrow(68, 42, 99, 25, 1.1); f.text(98, 15, "honeycomb", 7.4, bold=True)
table(f, ((138, "principle"), (196, "example")), (("divide", "sections, modules"), ("take out", "engine outside"), ("do it before", "pre-stressed glass"), ("nest", "telescope"), ("other way round", "belt moves, not you"), ("use the harm", "heat from waste")), y=9, step=12.6, size=7.2); f.save("56A-07")

# ---- 56B entrepreneurship
f = Fig(WIDE); W = (4, 110, 216, 322, 428); h = 72
def cell(x: float, y: float, w: float, h_: float, s: str, t: str, fl: str ="w"): f.rect(x, y, w, h_, fl, .9); f.text(x + 5, y + 11, s, 7.6, "s", bold=True); f.text(x + 5, y + 21.5, t, 7, "s", ital=True)
cell(4, 4, 106, h, "partners", "sensor maker, test\nlaboratory, installer"); cell(110, 4, 106, h / 2, "activities", "software, support"); cell(110, 40, 106, h / 2, "resources", "algorithm, people, patent"); cell(216, 4, 106, h, "value", "find bearing damage\nthree weeks early:\nno unplanned stop", "g")
cell(322, 4, 106, h / 2, "relationship", "monthly report"); cell(322, 40, 106, h / 2, "channels", "service companies"); cell(428, 4, 107, h, "customers", "paper mills, food\nfactories with 50 to\n500 motors"); cell(4, 76, 265, 30, "costs", "people 80%, cloud, sensors, travel"); cell(269, 76, 266, 30, "income", "20 € per motor and month"); f.save("56B-01")

f = Fig(); P = ((60, 20, "build"), (104, 62, "measure"), (16 + 6, 62, "learn"))
for x, y, s in P: f.circle(x + 6, y, 17, "g", 1); f.text(x + 6, y + 2.6, s, 7.6, bold=True)
f.arrow(80, 32, 100, 48, 1.1); f.arrow(92, 66, 46, 66, 1.1); f.arrow(36, 47, 54, 31, 1.1)
for i, (s, t) in enumerate((("riskiest assumption first", "“factories let us measure”"), ("smallest test", "one motor, one week, by hand"), ("number fixed before", "3 of 10 pay for a trial"), ("then decide", "continue, change direction or stop"))): f.text(142, 13 + 21 * i, s, 7.5, "s", bold=True); f.text(142, 22.5 + 21 * i, t, 7.2, "s", ital=True)
f.save("56B-02")

f = Fig(); a = f.graph((0, 12), (0, 100), "months after the first use", "still active [%]", [0, 3, 6, 9, 12], [0, 50, 100]); a.curve(lambda t: 38 + 62 * exp(-t / 1.6), w=1.5); a.curve(lambda t: 100 * exp(-t / 3.0), w=1.3, dash=1); a.text(7, 45, "levels off: they need it"); a.text(.25, 13, "to zero: not needed", "s"); f.save("56B-03")

f = Fig(); a = f.graph((0, 36), (-3.8, 4), "month", "money in total [100 k€]", [0, 12, 24, 36], [-2, 0, 2, 4])
def c(t: float):
    return -2.4 * sin(pi * min(t, 20) / 26) ** 1.2 if t < 13 else -2.4 + .0098 * (t - 13) ** 2 * 1.15
a.hline(0, 0, .7); a.curve(c, w=1.6); a.dots([(13, -2.4)], 2.2); a.text(13, -3.5, "deepest point: money needed", "m"); a.text(6.4, -.7, "valley of death", "s", ital=True); a.text(26, .6, "back to zero", "e"); f.save("56B-04")

f = Fig(); D = (("start", 100, 0, 0), ("angel", 80, 20, 0), ("round A", 64, 16, 20)); assert abs(.8 * .8 - .64) < 1e-9
for i, (s, p, q, r) in enumerate(D):
    x = 10 + 48 * i; y = 78
    for v, fl in ((p, "g"), (q, "w"), (r, "gg")):
        if v: f.rect(x, y - v * .62, 34, v * .62, fl, .8); f.text(x + 17, y - v * .31 + 2.6, f"{v}%", 7.4, bold=fl == "g"); y -= v * .62
    f.text(x + 17, 88, s, 7.4)
for i, (s, t) in enumerate((("investor pays 1 M€ for 20%", 1), ("post-money value: 1/0.20 = 5 M€", 0), ("pre-money value: 4 M€", 0), ("64% of 5 M€ is more than", 0), ("100% of a small company", 0))): f.text(156, 22 + 13 * i, s, 7.3, "s", bold=bool(t))
f.save("56B-05")

f = Fig(); table(f, ((6, "money from"), (76, "fits when"), (182, "what it costs")), (("customers", "they pay before delivery", "nothing: the best money"), ("own savings", "small start, first tests", "your risk: set a limit"), ("public grants", "research, new technology", "paperwork, waiting"), ("business angel", "team and first prototype", "10 to 25% of shares"), ("venture capital", "very fast growth possible", "control, pressure to sell"), ("bank loan", "steady income, machines", "interest, guarantee")), y=9, step=13, size=7.3); f.save("56B-06")

f = Fig(); scale = ("talk to 20\npossible users", "sell before\nyou build", "simplest\nversion", "first 10\nhappy customers", "repeatable\nsales", "grow the\nteam")
for i, s in enumerate(scale):
    x, y = 4 + 88 * (i % 3), 6 + 36 * (i // 3); f.box(x, y, 78, 24, f"{s}", ("w", "g")[i == 1], 7.4, r=2)
    if i % 3 < 2: f.arrow(x + 78, y + 12, x + 88, y + 12, .9)
f.flow([(219, 30), (219, 36), (43, 36), (43, 42)], .9)
f.text(131, 78, "beside your job: check contract, side work and inventions first", 7.3, bold=True); f.text(131, 89, "ask about the last time, not “would you buy this?”", 7.3, ital=True); f.save("56B-07")
