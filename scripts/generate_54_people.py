"""Draw psychology (54A), team (54B) and human-factor (54C) figures."""

from __future__ import annotations

from collections.abc import Callable, Iterable, Sequence
from math import comb, erf, exp, log2, sqrt

from figkit import WIDE, Fig, Point, span


def table(f: Fig, cols: Sequence[tuple[float, str]], rows: Iterable[Sequence[object]], y: float =9, step: float =13, size: float =7.2, width: float | None =None, bold0: bool =True, italic: Iterable[int] =()):
    """Compact text table: cols holds (x, heading)."""
    for x, h in cols: f.text(x, y, h, size, "s", bold=True)
    w = width or f.w - 2; f.line(2, y + 3.5, w, y + 3.5, .8)
    for i, r in enumerate(rows):
        Y = y + (i + 1) * step
        for k, ((x, _), t) in enumerate(zip(cols, r)): f.text(x, Y, t, size, "s", bold=bold0 and k == 0, ital=k in italic)
        f.line(2, Y + step * .3, w, Y + step * .3, .25)

# ---- 54A
f = Fig(WIDE)
table(f, ((6, "bias"), (104, "what happens"), (262, "at work"), (404, "what helps")), (
    ("confirmation", "we look for proof of what we believe", "test only the suspected part", "ask: what would prove me wrong?"),
    ("anchoring", "the first number pulls all others", "first price or first estimate", "estimate alone before you hear others"),
    ("availability", "what comes to mind seems frequent", "last failure dominates the risk list", "use counts, not memories"),
    ("overconfidence", "ranges are far too narrow", "“done in two weeks, surely”", "compare with past projects"),
    ("hindsight", "afterwards it was obvious", "blaming the person who decided", "write down reasons before the result"),
    ("halo effect", "one good trait colors all others", "nice supplier, so good quality", "score each criterion separately"),
    ("self-serving bias", "success is me, failure is others", "late: “the others were slow”", "ask first what you could have done")), step=13.4, italic=(2,)); f.save("54A-01")

f = Fig()
for x, s, t in ((44, "autonomy", "I can decide how"), (131, "competence", "I am getting better"), (218, "belonging", "my work matters to others")):
    f.box(x - 40, 8, 80, 17, s, "g", 8, bold=True); f.text(x, 35, t, 7.2, ital=True); f.arrow(x, 40, 131 + (x - 131) * .36, 56, .9)
f.box(86, 57, 90, 17, "inner motivation", "w", 8, bold=True, lw=1.3); f.text(131, 88, "pay must be fair; more control or bonus can push it down", 7.2, ital=True); f.save("54A-02")

f = Fig(); a = f.graph((0, 10), (0, 1.28), "stress, activation", "performance", [(1, "low"), (5, "medium"), (9, "high")], [])
a.curve(lambda x: exp(-((x - 6.3) / 2.6) ** 2), w=1.5); a.curve(lambda x: .92 * exp(-((x - 3.4) / 1.7) ** 2), w=1.3, dash=1)
a.text(2.6, 1.02, "difficult task", "m"); a.text(6.9, 1.09, "simple, trained task", "m"); a.text(.3, .12, "bored", ital=True); a.text(9.9, .5, "over-\nloaded", "e", ital=True); f.save("54A-03")

f = Fig(); a = f.axes(34, 6, 214, 68, (0, 10), (0, 10), "skill", "difficulty", [], [], grid=False)
f.poly([(a.X(0), a.Y(2.2)), (a.X(7.8), a.Y(10)), (a.X(10), a.Y(10)), (a.X(10), a.Y(7.8)), (a.X(2.2), a.Y(0)), (a.X(0), a.Y(0))], .8, 1, "g", True)
f.text(a.X(7.2), a.Y(6.9), "flow: full focus", 7.8, bold=True, rot=-17.6); f.text(a.X(2.3), a.Y(8), "worry", 8, ital=True); f.text(a.X(7.8), a.Y(1.6), "boredom", 8, ital=True)
pts = [(.6, .8), (1.9, 1.0), (2.2, 3.2), (3.6, 3.4), (3.9, 5.4), (5.1, 5.6)]; f.flow([(a.X(p), a.Y(q)) for p, q in pts], 1.3); f.save("54A-04")

f = Fig(); a = f.axes(34, 8, 148, 62, (0, 5), (0, 100), "", "recalled [%]", [(1.1, "after 5 min"), (3.9, "after 1 week")], [0, 50, 100])
for x0, v in ((1.1, (83, 78, 71)), (3.9, (40, 56, 61))):
    for k, q in enumerate(v): a.bars([(x0 + (k - 1) * .66, q)], .6, ("w", "g", "k")[k]); f.text(a.X(x0 + (k - 1) * .66), a.Y(q) - 2.5, q, 6.8)
for i, (s, fl) in enumerate((("4 study periods", "w"), ("3 study, 1 recall", "g"), ("1 study, 3 recall", "k"))): f.rect(192, 14 + 15 * i, 8, 8, fl, .8); f.text(204, 21 + 15 * i, s, 7.2, "s")
f.text(192, 66, "self-testing wins", 7.4, "s", bold=True); f.text(192, 76, "in the long run", 7.4, "s", bold=True); f.save("54A-05")

f = Fig()
def v_54a_06(x: float):
    return x ** .88 if x >= 0 else -2.25 * (-x) ** .88
v = v_54a_06
def X(x: float):
    return 131 + x * 1.1
def y_54a_06(y: float):
    return 40 - y * .40
Y = y_54a_06
f.arrow(12, 40, 252, 40, .8); f.arrow(131, 90, 131, 4, .8); f.poly([(X(x), Y(v(x))) for x in span(-100, 100, 161) if Y(v(x)) < 90], 1.6)
f.text(252, 50, "gain", 7.5, "e"); f.text(14, 36, "loss", 7.5, "s"); f.text(137, 9, "felt value", 7.5, "s")
for x in (45, -45): f.line(X(x), 40, X(x), Y(v(x)), .7, 1); f.line(X(x), Y(v(x)), 131, Y(v(x)), .7, 1); f.dot(X(x), Y(v(x)), 2.1)
f.text(136, Y(v(-45)) + 2, "a loss of 45 feels", 7.3, "s"); f.text(136, Y(v(-45)) + 11, "about twice as strong as a gain of 45", 7.3, "s"); f.save("54A-06")

f = Fig(); a = f.axes(34, 8, 120, 62, (50, 100), (50, 100), "“I am … % sure”", "really correct [%]", [50, 75, 100], [50, 75, 100]); a.curve(lambda x: x, dash=1, w=.9)
P = [(50, 52), (60, 57), (70, 62), (80, 68), (90, 74), (100, 81)]; a.data(P, 1.4); a.dots(P, 1.8); a.text(64, 84, "ideal", "e")
f.text(170, 16, "typical: too sure", 7.6, "s", bold=True)
for i, s in enumerate(("Brier score of a forecast:", "80% said, it happens: 0.04", "80% said, it does not: 0.64", "always 50%: 0.25", "lower is better")): f.text(170, 31 + 11.5 * i, s, 7.2, "s", ital=i == 4)
assert abs((.8 - 1) ** 2 - .04) < 1e-9 and abs(.8 ** 2 - .64) < 1e-9; f.save("54A-07")

# ---- 54B
f = Fig(WIDE); x0, y0, w = 34, 8, 200
f.arrow(x0, y0 + 84, x0 + w + 6, y0 + 84, .8); f.arrow(x0, y0 + 84, x0, y0 - 4, .8); f.text(x0 + w / 2, 104, "giving direction", 7.5); f.text(26, 50, "giving support", 7.5, rot=-90)
for i, (cx, cy, s, t) in enumerate(((1, 1, "S1 direct", "say what, how, when"), (1, 0, "S2 coach", "explain, ask, decide"), (0, 0, "S3 support", "ask, listen, encourage"), (0, 1, "S4 delegate", "agree on goal, let go"))):
    x, y = x0 + 3 + cx * 98, y0 + cy * 42; f.rect(x, y, 95, 39, "g" if i in (0, 2) else "w", .8); f.text(x + 47, y + 16, s, 8.4, bold=True); f.text(x + 47, y + 29, t, 7.2, ital=True)
f.text(252, 14, "situation", 7.6, "s", bold=True); f.text(400, 14, "style", 7.6, "s", bold=True); f.line(248, 18, 535, 18, .8)
for i, (p, q) in enumerate((("new to the task, motivated", "S1: clear steps, short checks"), ("some skill, first disappointments", "S2: explain reasons, praise progress"), ("able, but unsure or unmotivated", "S3: questions instead of answers"), ("able and willing", "S4: goal, limits, resources, trust"))):
    f.text(252, 32 + 14 * i, p, 7.5, "s"); f.text(400, 32 + 14 * i, q, 7.5, "s"); f.line(248, 36.5 + 14 * i, 535, 36.5 + 14 * i, .25)
f.text(252, 95, "The same person can need S4 for one task and S1 for another.", 7.6, "s", ital=True); f.text(252, 106, "In an emergency: S1 for everybody.", 7.6, "s", ital=True); f.save("54B-01")

f = Fig(); f.arrow(20, 72, 256, 72, .8); f.arrow(20, 72, 20, 2, .8); f.text(13, 38, "performance", 7.3, rot=-90)
K = [(20, 48), (45, 44), (72, 58), (98, 64), (124, 52), (156, 32), (196, 17), (252, 12)]
def smooth(p: Sequence[Point], m: int =14):
    out = list[Point]()
    for i in range(len(p) - 1):
        a_, b_, c_, d_ = p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, len(p) - 1)]
        for t in span(0, 1, m):
            x, y = tuple(.5 * (2 * b_[k] + (c_[k] - a_[k]) * t + (2 * a_[k] - 5 * b_[k] + 4 * c_[k] - d_[k]) * t * t + (3 * b_[k] - a_[k] - 3 * c_[k] + d_[k]) * t ** 3) for k in (0, 1))
            out.append((x, y))
    return out
f.poly(smooth(K), 1.6)
for x in (66, 118, 182): f.line(x, 4, x, 72, .6, 1)
for x, s, t in ((43, "forming", "polite, unsure"), (92, "storming", "conflict on roles"), (150, "norming", "rules agreed"), (218, "performing", "works by itself")): f.text(x, 81, s, 7.6, bold=True); f.text(x, 89.5, t, 6.7, ital=True)
f.text(92, 14, "leader: clarify", 6.9, ital=True); f.text(43, 14, "give goal", 6.9, ital=True); f.text(150, 14, "involve", 6.9, ital=True); f.text(218, 34, "remove obstacles", 6.9, ital=True); f.save("54B-02")

f = Fig()
for i, (s, t, y) in enumerate((("credibility *C*", "I know my subject and its limits", 12), ("reliability *R*", "I do what I said, on time", 29), ("openness *I*", "it is safe to tell me something", 46))): f.box(6, y - 8, 74, 14, s, "g", 7.5, bold=True); f.text(88, y + 2, t, 7.4, "s", ital=True)
f.line(6, 58, 256, 58, 1.2); f.box(6, 63, 74, 14, "self-interest *S*", "gg", 7.5, bold=True); f.text(88, 73, "is it about me or about us?", 7.4, "s", ital=True); f.text(131, 91, "built slowly by many small kept promises, lost quickly by one lie", 7.2); f.save("54B-03")

f = Fig()
for i, (s, t) in enumerate((("tell", "I decide and inform you"), ("sell", "I decide and explain why"), ("consult", "you advise, I decide"), ("agree", "we decide together"), ("advise", "I advise, you decide"), ("inquire", "you decide and tell me"), ("delegate", "you decide, no report needed"))):
    x, y = 6 + 17 * i, 81 - 11.4 * i; f.rect(x, y - 9.4, 256 - x, 11.4, ("w", "l", "l", "g", "g", "gg", "gg")[i], .6); f.text(x + 5, y - 1.5, f"{i + 1}  {s}", 7.4, "s", bold=True); f.text(250, y - 1.5, t, 7.2, "e", ital=True)
f.text(131, 91, "bottom: leader decides; top: team decides", 7.2); f.save("54B-04")

f = Fig(); f.arrow(24, 80, 256, 80, .8); f.arrow(24, 80, 24, 4, .8); f.text(140, 91, "high standards, clear goals", 7.4); f.text(17, 42, "safe to speak up", 7.4, rot=-90)
for x, y, s, t, fl in ((28, 7, "comfort", "nice, but little progress", "w"), (142, 7, "learning", "mistakes are reported early", "g"), (28, 44, "apathy", "nobody cares", "w"), (142, 44, "fear", "problems are hidden", "gg")): f.rect(x, y, 110, 33, fl, .8); f.text(x + 55, y + 14, s, 8.4, bold=True); f.text(x + 55, y + 25, t, 7.2, ital=True)
f.save("54B-05")

f = Fig()
def C(k: int, p: float):
    return sum(comb(k, j) * p ** j * (1 - p) ** (k - j) for j in range(k // 2 + 1, k + 1))
a = f.graph((1, 25), (0, 1.2), "number of independent people (odd)", "majority is right", [1, 5, 9, 13, 17, 21, 25], [0, .25, .5, .75, 1]); ks = range(1, 26, 2)
for p, d in ((.7, 0), (.6, 0), (.45, 1)): a.data([(k, C(k, p)) for k in ks], 1.3, d); a.dots([(k, C(k, p)) for k in ks], 1.4)
print("jury", C(9, .7), C(9, .6), C(9, .45)); a.text(9, 1.06, "each 70% right"); a.text(21.5, .71, "60%"); a.text(11, .14, "45%: worse than one alone"); f.save("54B-06")

f = Fig(); f.arrow(16, 78, 256, 78, .8); f.arrow(16, 78, 16, 6, .8); f.text(250, 88, "time", 7.3, "e"); f.text(10, 42, "energy, mood", 7.3, rot=-90)
f.poly(smooth([(16, 40), (44, 38), (70, 26), (96, 48), (124, 68), (154, 56), (190, 34), (250, 18)]), 1.6)
for x, y, s in ((30, 30, "shock"), (76, 19, "refusal"), (124, 75, "low point"), (174, 62, "trying out"), (226, 14, "new routine")): f.text(x, y, s, 7.4, bold=True)
f.text(76, 88, "inform, listen", 7, ital=True); f.text(146, 88, "allow mistakes, help", 7, ital=True); f.text(204, 40, "show results", 7, "s", ital=True); f.save("54B-07")

# ---- 54C
f = Fig(WIDE)
for i, (s, holes) in enumerate((("design", ((26, 5), (60, 7), (78, 4))), ("procedure", ((22, 4), (44, 6), (62, 5.5))), ("training", ((34, 6), (61, 5), (76, 5))), ("check", ((24, 5), (58, 6), (42, 4))))):
    x = 60 + 50 * i; f.poly([(x, 16), (x + 22, 6), (x + 22, 82), (x, 92)], 1, 0, "g", True)
    for y, r in holes: f.ellipse(x + 11, y, r * .8, r, "w", .8)
    f.text(x + 11, 104, s, 7.5)
f.arrow(18, 60.5, 268, 60.5, 1.6); f.text(16, 52, "error", 7.8, "s", bold=True); f.text(276, 57, "harm", 7.8, "s", bold=True)
f.text(316, 14, "kind of error", 7.6, "s", bold=True); f.text(410, 14, "example and remedy", 7.6, "s", bold=True); f.line(312, 18, 535, 18, .8)
for i, (p, q, r) in enumerate((("slip", "wrong button pressed", "shape, distance, confirmation"), ("lapse", "one screw forgotten", "checklist, counted parts"), ("mistake", "wrong diagnosis", "training, second opinion"), ("violation", "guard removed to save time", "make the safe way the easy way"))):
    y = 31 + 20 * i; f.text(316, y, p, 7.6, "s", bold=True); f.text(410, y, q, 7.4, "s", ital=True); f.text(410, y + 9, r, 7.4, "s"); f.line(312, y + 12.5, 535, y + 12.5, .25)
f.save("54C-01")

f = Fig(); a = f.graph((0, 16), (0, 1), "number of choices *n*", "reaction time [s]", [1, 2, 4, 8, 12, 16], [0, .2, .4, .6, .8, 1]); a.curve(lambda k: .2 + .15 * log2(k + 1), 1, 16, 1.5)
a.dots([(k, .2 + .15 * log2(k + 1)) for k in (1, 2, 4, 8, 16)]); a.text(8.6, .36, "8 choices: 0.68 s\n1 choice: 0.35 s"); assert abs(.2 + .15 * log2(9) - .6755) < 1e-3; f.save("54C-02")

f = Fig(); f.circle(30, 46, 3, "k"); f.arrow(33, 46, 128, 46, 1.2); f.rect(128, 24, 20, 44, "g", 1); f.line(138, 20, 138, 72, .5, 2); f.arrow(30, 80, 138, 80, .7, both=True); f.text(84, 77, "distance *D*", 7.4); f.arrow(128, 17, 148, 17, .7, both=True); f.text(138, 13, "width *W*", 7.4)
a = f.axes(186, 10, 68, 54, (0, 6), (0, 1.2), "difficulty [bit]", "time [s]", [0, 2, 4, 6], [0, .5, 1]); a.curve(lambda i: .1 + .15 * i, w=1.4); f.save("54C-03")

f = Fig(); a = f.axes(14, 10, 150, 60, (1450, 2050), (0, 1.15), "body height [mm]", "", [1500, 1600, 1700, 1800, 1900, 2000], [])
def g(m: float, s: float) -> Callable[[float], float]:
    return (lambda x: exp(-((x - m) / s) ** 2 / 2))
a.curve(g(1650, 65), w=1.4, dash=1); a.curve(g(1780, 70), w=1.4)
lo, hi = 1650 - 1.645 * 65, 1780 + 1.645 * 70; print("P5 P95", lo, hi); a.vline(lo, 0, 1, 0, .5); a.vline(hi, 0, 1, 0, .5); a.text(1600, 1.05, "women", "m"); a.text(1845, 1.05, "men", "m"); a.text(lo - 6, .52, "P5", "e"); a.text(hi + 6, .52, "P95")
for i, (s, t) in enumerate((("reach", "fit the small person: P5"), ("clearance", "fit the tall person: P95"), ("adjust", "chair, desk, seat: P5 to P95"))): f.text(172, 18 + 25 * i, s, 7.6, "s", bold=True); f.text(172, 28 + 25 * i, t, 7, "s", ital=True)
f.save("54C-04")

f = Fig()
f.circle(70, 17, 7, "w", 1.1); f.poly([(68, 24), (66, 56)], 3.2); f.poly([(66, 56), (92, 57), (92, 84), (100, 84)], 3.2); f.poly([(67, 31), (68, 46), (92, 47)], 2.2)
f.line(52, 60, 80, 60, 2); f.line(54, 60, 51, 30, 2); f.line(66, 60, 66, 80, 1.6); f.line(54, 86, 78, 86, 1.6); f.line(66, 80, 66, 86, 1.6)
f.line(88, 50, 160, 50, 1.6); f.line(152, 50, 152, 87, 1.6); f.rect(134, 15, 3, 26, "gg", .8); f.line(136, 41, 140, 50, 1.2)
f.arrow(77, 16, 133, 16, .7, both=True); f.text(105, 11, "50–75 cm", 7.3); f.line(77, 17, 133, 29, .5, 2); f.text(108, 36, "slightly down", 6.9, ital=True)
f.arc(68, 46, 8, 0, 90, .7); f.text(34, 47, "elbow 90°", 7.2); f.text(34, 73, "knee 90°", 7.2); f.line(40, 88, 165, 88, .5)
for i, s in enumerate(("top of screen at or", "below eye height", "forearms supported", "light 500 lx, no glare", "change position often:", "sit, stand, walk")): f.text(172, 14 + 12.5 * i, s, 7.4, "s", bold=i > 3)
f.save("54C-05")

f = Fig(); a = f.axes(16, 8, 232, 60, (-3.5, 5.5), (0, 1.12), "strength of the signal", "", [], []); d, c = 2, 1.2
def n0_54c_06(x: float):
    return exp(-x * x / 2)
def n1_54c_06(x: float):
    return exp(-(x - d) ** 2 / 2)
n0, n1 = n0_54c_06, n1_54c_06
a.fill([(x, n1(x)) for x in span(-3.5, c, 60)], fill="h1"); a.fill([(x, n0(x)) for x in span(c, 5.5, 60)], fill="gg"); a.curve(n0, w=1.3, dash=1); a.curve(n1, w=1.4); a.vline(c, 0, 1.3)
def Phi(z: float):
    return .5 * (1 + erf(z / sqrt(2)))
miss, false = Phi(c - d), 1 - Phi(c); print("miss", miss, "false alarm", false)
a.text(-1.1, .93, "good part", "e"); a.text(3.1, .93, "defect"); a.text(c + .1, 1.03, "limit"); f.text(a.X(-3.3), a.Y(.66), f"missed defects\n(hatched): {miss * 100:.0f}%", 7.2, "s"); f.text(a.X(5.4), a.Y(.66), f"false alarms\n(gray): {false * 100:.0f}%", 7.2, "e"); f.save("54C-06")

f = Fig(); a = f.graph((0, 24), (0, 1.1), "time of day", "alertness", [0, 4, 8, 12, 16, 20, 24], [])
a.data(smooth([(0, .42), (2, .22), (4, .13), (6, .3), (8, .62), (10.5, .88), (12.5, .76), (14.5, .6), (16.5, .74), (19.5, .92), (22, .68), (24, .42)]), 1.5)
a.text(5.2, .1, "lowest from 3 to 5 h", "s"); a.text(14.4, .42, "dip after lunch", "m"); a.text(9.5, .97, "peak", "m"); a.text(22.6, .98, "second peak", "m"); f.save("54C-07")
