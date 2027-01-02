"""Draw communication (52A, 52B) and project-management (52C) figures."""
from math import cos, log10, pi, sin

import numpy as np
from figkit import TALL, Fig, span
from scipy.stats import beta

rng = np.random.default_rng(8)
f = Fig(TALL)
y = 56
for x, w, s, t, fl in ((6, 70, "sender", "idea in the head", "g"), (112, 78, "encode", "words, drawing, number", "w"), (228, 84, "channel", "meeting, mail, chat", "w"), (350, 78, "decode", "own experience", "w"), (464, 70, "receiver", "picture in the head", "g")):
    f.rect(x, y - 20, w, 40, fl, 1.1, r=4); f.text(x + w / 2, y - 2, s, 9, bold=True); f.text(x + w / 2, y + 11, t, 7.2, ital=True)
for a_, b_ in ((76, 112), (190, 228), (312, 350), (428, 464)): f.arrow(a_, y, b_, y, 1.4)
f.arrow(270, 12, 270, 36, 1.2); f.text(270, 9, "noise: jargon, stress, other language, too much detail", 8, ital=True)
f.flow([(499, 76), (499, 104), (41, 104), (41, 76)], 1.2, 1); f.text(270, 99, "feedback: the receiver says in own words what was understood", 8, ital=True); f.line(6, 118, 533, 118, .5)
hd = (("in electronics", 8), ("in communication", 146), ("what to do", 322)); rows = (("limited bandwidth", "people keep about four new things in mind", "one message, at most three or four points"), ("signal-to-noise ratio", "side stories hide the point", "remove everything that does not help the reader"), ("encoding must match the decoder", "same word, different meaning", "define terms, use the reader’s language, show an example"), ("redundancy corrects errors", "one form is easily misread", "say it and draw it; repeat the key number"), ("checksum, acknowledge", "“OK” proves nothing", "ask: “what will you do next?”"), ("impedance matching", "a manager and a tester need different depth", "adapt level of detail to the listener"), ("synchronous or asynchronous", "interrupting costs others their focus", "talk for conflict and unclear topics, write for facts"), ("latency", "waiting for answers stops the work", "state by when you need the answer and what happens if not"))
for s, x in hd: f.text(x, 131, s, 8.5, "s", bold=True)
f.line(6, 136, 533, 136, .9)
for i, r in enumerate(rows):
    yy = 149 + 18.2 * i
    for (_, x), s in zip(hd, r): f.text(x, yy, s, 8, "s")
    f.line(6, yy + 5.5, 533, yy + 5.5, .25)
f.save("52A-01")

f = Fig()
for i, (x, y) in enumerate(((14, 20), (40, 14), (70, 22), (94, 16), (26, 38), (56, 40), (84, 42), (12, 58), (42, 62), (68, 60), (97, 64), (30, 76))):
    f.circle(x, y, 4, ("w", "g", "k")[i % 3], .9)
f.text(54, 91, "12 loose items", 7.5); f.arrow(108, 46, 130, 46)
for g_ in range(3):
    f.rect(140 + 38 * g_, 24, 32, 44, "w", .7, 1, r=4)
    for j in range(4): f.circle(149 + 38 * g_ + 14 * (j % 2), 36 + 18 * (j // 2), 4, ("w", "g", "k")[g_], .9)
f.text(194, 91, "three groups: easy to keep", 7.5, bold=True); f.save("52A-02")

f = Fig(); f.arrow(26, 82, 252, 82, .8); f.arrow(26, 82, 26, 6, .8); f.text(139, 93, "stays available and searchable", 7.5); f.text(15, 46, "fast answers, emotion", 7.5, rot=-90)
for x, y, s in ((62, 17, "face to face"), (92, 30, "video call"), (116, 45, "phone"), (150, 50, "chat"), (182, 62, "e-mail"), (218, 70, "report")): f.dot(x, y, 2); f.text(x + 5, y + 3, s, 7.5, "s")
f.text(252, 16, "upper left: conflict, new ideas", 7.2, "e", ital=True); f.text(252, 30, "lower right: facts, decisions", 7.2, "e", ital=True); f.save("52A-03")

f = Fig()
for n, cx in ((4, 32), (8, 96)):
    pt = [(cx + 24 * cos(2 * pi * k / n - pi / 2), 42 + 24 * sin(2 * pi * k / n - pi / 2)) for k in range(n)]
    for i in range(n):
        for j in range(i): f.line(*pt[i], *pt[j], .4)
    for q in pt: f.circle(*q, 3, "g", .9)
    f.text(cx, 82, f"{n} people: {n * (n - 1) // 2} paths", 7.5)
a = f.axes(164, 8, 88, 62, (2, 20), (0, 200), "people", "", (2, 10, 20), (0, 45, 190)); a.curve(lambda n: n * (n - 1) / 2); a.dots([(10, 45), (20, 190)], 2); f.save("52A-04")

# Ebbinghaus 1885, study time saved when relearning. Values from Murre and Dros 2015.
MINUTES_AND_PERCENT_SAVED = ((20, 58.2), (60, 44.2), (540, 35.8), (1440, 33.7), (2880, 27.8), (8640, 25.4), (44640, 21.1))
TIME_TICKS = ((20, "20 min"), (60, "1 h"), (540, "9 h"), (1440, "1 day"), (8640, "6 days"), (44640, "31 days"))
f = Fig(); a = f.graph((10, 1e5), (0, 75), "time since learning", "study time saved [%]", TIME_TICKS, (0, 25, 50, 75), logx=True)
a.curve(lambda minutes: 184 / (log10(minutes) ** 1.25 + 1.84))
a.dots(MINUTES_AND_PERCENT_SAVED, 2.2); a.text(75, 53, "fast at first", ital=True); a.text(2400, 37, "then slowly", ital=True); f.save("52A-05")

# ---- 52B
f = Fig(); f.poly([(66, 6), (18, 84), (114, 84)], 1.1, 0, "w", True); f.line(46.3, 38, 85.7, 38, .8); f.line(33, 60, 99, 60, .8); f.text(66, 33.5, "answer", 7, bold=True); f.text(66, 52, "2–4 reasons", 7.5); f.text(66, 76, "data, details, history", 7.5); f.text(126, 24, "1  what I recommend or need", 7.5, "s", bold=True); f.text(126, 50, "2  why, in groups without overlap", 7.5, "s"); f.text(126, 76, "3  proof, for those who want it", 7.5, "s"); f.save("52B-01")

f = Fig(); a = f.graph((5, 40), (0, 118), "words per sentence", "reading ease", (10, 20, 30, 40), (30, 60, 90))
def fl_52b_02(w: float, s: float):
    return 206.835 - 1.015 * w - 84.6 * s
reading_ease = fl_52b_02
for s, d in ((1.4, 0), (1.7, 1), (2.0, 2)): a.curve(lambda w, *, s = s: max(reading_ease(w, s), 0), dash=d)
a.text(39.5, 106, "syllables per word: 1.4 solid, 1.7 dashed, 2.0 dotted", "e"); a.text(39.5, 92, "above 60: easy for most readers", "e"); f.save("52B-02"); print("flesch", reading_ease(15, 1.4), reading_ease(30, 1.7))

f = Fig(); f.box(8, 10, 246, 24, "", "w"); f.text(16, 20, "unclear", 7, "s", bold=True); f.text(16, 30, "“We should look at the capacitor problem soon.”", 8, "s", ital=True); f.arrow(131, 35, 131, 45, 1); f.box(8, 46, 246, 40, "", "g"); f.text(16, 56, "clear", 7, "s", bold=True); f.text(16, 67, "“Anna, please test 20 capacitors C12 at 85 °C", 8, "s", ital=True); f.text(16, 79, "and send me the leakage values by Friday 12:00.”", 8, "s", ital=True); f.save("52B-03")

f = Fig(); f.box(8, 8, 246, 22, "", "w"); f.text(16, 22, "bad: “The controller must react fast to overheating.”", 8, "s", ital=True)
x = 8
for w, s, t in ((74, "When T > 105 °C", "trigger"), (52, "the ECU", "system"), (24, "shall", "duty"), (96, "switch off the output\nwithin 100 ms.", "measurable answer")): f.rect(x, 44, w, 26, "g", .9); f.text(x + w / 2, 60 if "\n" not in s else 55, s, 7.5); f.text(x + w / 2, 81, t, 7.2, ital=True); x += w
f.save("52B-04")

f = Fig()
for i, (s, t) in enumerate((("situation", "“In Monday’s\nreview …"), ("behavior", "… you stopped\nmy talk twice."), ("effect", "I lost the thread\nand time.”"), ("wish", "“Please wait until\nthe questions.”"))):
    x = 6 + 65 * i; f.box(x, 14, 54, 20, s, "g", 8, bold=True); f.text(x + 27, 52, t, 7, ital=True)
    if i < 3: f.arrow(x + 54, 24, x + 65, 24, 1)
f.text(131, 86, "describe what a camera would have seen, not the person", 7.5, bold=True); f.save("52B-05")

f = Fig()
for x, s in ((60, "A"), (200, "B")): f.box(x - 14, 4, 28, 14, s, "g", 8, bold=True); f.line(x, 18, x, 90, .7, 1)
for y, s, d in ((34, "“set the limit to 4.2 V”", 1), (54, "“limit to 4.2 V, correct?”", -1), (74, "“correct”", 1)): f.arrow(60 if d > 0 else 200, y, 200 if d > 0 else 60, y, 1.1); f.text(130, y - 4, s, 8, ital=True)
f.save("52B-06")

f = Fig(); f.arrow(36, 80, 172, 80, .8); f.arrow(36, 80, 36, 4, .8); f.text(104, 91, "care for the other side", 7.5); f.text(26, 42, "own goal", 7.5, rot=-90)
for x, y, s in ((66, 18, "compete"), (142, 18, "solve together"), (104, 42, "compromise"), (66, 68, "avoid"), (142, 68, "give in")): f.box(x - 27, y - 8, 54, 16, s, "g" if s == "solve together" else "w", 7.2)
f.text(182, 22, "urgent or safety:\ncompete", 7.2, "s"); f.text(182, 46, "long-term partner:\nsolve together", 7.2, "s"); f.text(182, 70, "small matter:\navoid or give in", 7.2, "s"); f.save("52B-07")

f = Fig()
for i, (s, t) in enumerate((("compare", "bars"), ("change", "line"), ("relation", "scatter"), ("spread", "histogram"), ("process", "flow"))):
    x = 8 + 50 * i; f.line(x, 14, x, 60, .7); f.line(x, 60, x + 42, 60, .7); f.text(x + 21, 72, s, 7.5, bold=True); f.text(x + 21, 83, t, 7.5, ital=True)
    if i == 0:
        for k, h in enumerate((36, 26, 16)): f.rect(x + 5 + 12 * k, 60 - h, 8, h, "g", .8)
    if i == 1: f.poly([(x + 2, 50), (x + 12, 44), (x + 22, 46), (x + 32, 30), (x + 40, 22)], 1.3)
    if i == 2:
        for k in range(12): u = rng.uniform(3, 39); f.dot(x + u, 56 - u * .8 + rng.normal(0, 4), 1.2)
    if i == 3:
        for k, h in enumerate((5, 14, 30, 36, 22, 9, 3)): f.rect(x + 1 + 5.8 * k, 60 - h, 5.8, h, "g", .6)
    if i == 4:
        f.rect(x - 1, 12, 44, 50, "w", 0); f.box(x + 6, 16, 30, 12, "", "w"); f.arrow(x + 21, 28, x + 21, 40); f.box(x + 6, 40, 30, 12, "", "g")
f.save("52B-08")

# ---- 52C
f = Fig(); f.box(96, 4, 70, 16, "new control unit", "g", 7.5, bold=True)
for i, (s, sub) in enumerate((("hardware", ("schematic", "layout", "samples")), ("software", ("driver", "control", "test bench")), ("release", ("EMC test", "documents", "training")))):
    x = 14 + 84 * i; f.line(131, 20, 131, 26, .8); f.line(x + 33, 26, 131, 26, .8); f.line(x + 33, 26, x + 33, 32, .8); f.box(x, 32, 66, 14, s, "w", 7.5, bold=True)
    for j, t in enumerate(sub): f.line(x + 5, 46, x + 5, 56 + 14 * j, .7); f.line(x + 5, 56 + 14 * j, x + 12, 56 + 14 * j, .7); f.text(x + 15, 59 + 14 * j, t, 7.3, "s")
f.save("52C-01")

tasks = {"A": (3, ""), "B": (5, "A"), "C": (2, "A"), "D": (4, "B"), "E": (3, "C"), "F": (2, "DE")}; ef, lf = dict[str, int](), dict[str, int]()
for k, (d, p) in tasks.items(): ef[k] = d + max([ef[q] for q in p] or [0])
T = max(ef.values())
for k in reversed(tasks): lf[k] = min([lf[q] - tasks[q][0] for q in tasks if k in tasks[q][1]] or [T])
f = Fig(); pos = {"A": (8, 38), "B": (70, 12), "C": (70, 64), "D": (132, 12), "E": (132, 64), "F": (194, 38)}
for k, (d, p) in tasks.items():
    for q in p:
        x0, y0 = pos[q]; x1, y1 = pos[k]; crit = ef[k] == lf[k] and ef[q] == lf[q]; f.arrow(x0 + 44, y0 + 11, x1, y1 + 11, 2 if crit else .8)
for k, (d, p) in tasks.items(): x, y = pos[k]; c = ef[k] == lf[k]; f.box(x, y, 44, 22, "", "g" if c else "w"); f.text(x + 22, y + 9.5, f"{k}: {d} days", 7.2, bold=c); f.text(x + 22, y + 18.5, f"{ef[k] - d}–{ef[k]}" + ("" if c else f", slack {lf[k] - ef[k]}"), 6.6)
f.text(131, 48, f"thick: critical path, {T} days", 7.5, bold=True); f.save("52C-02"); print("CPM", T, {k: lf[k] - ef[k] for k in tasks})

o, m, p_ = 4, 6, 14; te, sd = (o + 4 * m + p_) / 6, (p_ - o) / 6; f = Fig(); al, be = 1 + 4 * (m - o) / (p_ - o), 1 + 4 * (p_ - m) / (p_ - o)
a = f.graph((3, 15), (0, .29), "days", "probability", ((o, "4 best"), (m, "6"), (te, "7"), (p_, "14 worst")), ()); a.curve(lambda t: beta.pdf((t - o) / (p_ - o), al, be) / (p_ - o)); a.vline(te, 1, 1); a.vline(m, 2, .7); a.text(7.2, .262, "expected 7 (dashed)"); a.text(8.8, .19, "most likely is not the average:\ndelays have a long tail"); f.save("52C-03"); print("PERT", te, sd)

BAC = 100
def pv(t: float):
    return BAC * (3 * (t / 12) ** 2 - 2 * (t / 12) ** 3)
f = Fig(); now = 6; PV, EV, AC = pv(6), 40, 55; a = f.graph((0, 16), (0, 150), "months", "cost [1000 EUR]", (0, 6, 12, 16), (0, 40, 100, BAC * AC / EV)); a.curve(pv, 0, 12, dash=1); a.data([(t, EV * (pv(t) / PV)) for t in span(0, 6, 40)], 1.4); a.data([(t, AC * (pv(t) / PV)) for t in span(0, 6, 40)], 1, 2); a.vline(now, 1, .6); a.dots([(6, PV), (6, EV), (6, AC)], 2); a.text(5.6, 72, "spent 55 (dotted)", "e"); a.text(6.4, 26, "earned 40 (solid)"); a.text(12.2, 100, "plan 100 (dashed)", "s") ; a.text(.3, 128, f"cost index 40/55 = {EV / AC:.2f}: forecast {BAC * AC / EV:.0f}"); f.save("52C-04"); print("EVM", PV, EV / AC, EV / PV, BAC * AC / EV)

f = Fig()
for i in range(5):
    for j in range(5):
        s = (i + 1) * (j + 1); f.rect(34 + 26 * j, 66 - 14 * i, 26, 14, "#9a9a9a" if s >= 15 else "#d0d0d0" if s >= 6 else "#ffffff", .5); f.text(47 + 26 * j, 75.5 - 14 * i, str(s), 7)
f.text(22, 50, "likely →", 7.5, rot=-90); f.text(99, 90, "damage →", 7.5); f.text(176, 22, "dark: act now", 7.5, "s", bold=True); f.text(176, 36, "gray: reduce, watch", 7.5, "s"); f.text(176, 50, "white: accept", 7.5, "s"); f.text(176, 72, "avoid, reduce,\ntransfer or accept", 7.5, "s", ital=True); f.save("52C-05")

f = Fig()
for x, y, s, t, fl in ((40, 6, "keep satisfied", "short, regular news", "w"), (118, 6, "work closely", "decide together", "g"), (40, 42, "watch", "little effort", "w"), (118, 42, "keep informed", "allies and experts", "w")): f.rect(x, y, 78, 36, fl, 1); f.text(x + 39, y + 16, s, 8, bold=True); f.text(x + 39, y + 28, t, 7, ital=True)
f.arrow(35, 77, 35, 7, .7, s=3); f.text(27, 42, "power", 7.5, rot=-90); f.arrow(41, 84, 194, 84, .7, s=3); f.text(118, 93, "interest", 7.5); f.text(202, 18, "RACI per task:", 7.5, "s", bold=True); f.text(202, 31, "R does it\nA answers for it\nC is asked\nI is told", 7.5, "s"); f.text(202, 82, "exactly one A", 7.5, "s", ital=True); f.save("52C-06")

f = Fig(); L = (("customer needs", 8, 8), ("system design", 24, 30), ("part design", 40, 52)); R = (("use in the field", 184, 8), ("system test", 168, 30), ("part test", 152, 52))
for (s, x, y), (t, u, v) in zip(L, R): f.box(x, y, 70, 14, s, "w", 7.3); f.box(u, v, 70, 14, t, "g", 7.3); f.arrow(u, v + 7, x + 70, y + 7, .7, 1, s=3)
f.box(96, 74, 70, 14, "build", "gg", 7.3); f.arrow(76, 66, 98, 74, .9); f.arrow(164, 74, 186, 66, .9)
for (s, x, y), (t, u, v) in zip(L[:2], R[:2]): f.arrow(x + 28, y + 14, x + 34, y + 22, .9); f.arrow(u + 36, v + 22, u + 42, v + 14, .9)
f.save("52C-07")

f = Fig()
def out(n: float):
    return n - .06 * n * (n - 1) / 2
a = f.graph((1, 30), (0, 16), "people in one team", "useful output", (1, 5, 10, 17, 25, 30), (0, 5, 10, 15)); a.curve(lambda n: n, 1, 16, dash=1); a.curve(lambda n: max(out(n), 0), 1, 30); nb = max(range(1, 31), key=out); a.dots([(nb, out(nb))], 2.4); a.text(17.4, 14, "without coordination (dashed)"); a.text(12, 3.6, "each pair costs 6%\nof one person"); f.save("52C-08"); print("team", nb, out(nb))
