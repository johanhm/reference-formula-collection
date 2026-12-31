"""Draw rhetoric (53A) and presenting (53B) figures."""

from __future__ import annotations

from math import exp, radians, sin, tan

from figkit import WIDE, Fig, span

# ---- 53A
f = Fig(WIDE)
f.poly([(92, 8), (20, 100), (164, 100)], 1.3, 0, "w", True)
for x, y, s, a_ in ((92, 2 + 20, "speaker", "m"), (47, 95, "facts", "m"), (134, 95, "audience", "m")): f.text(x, y + 6 if s == "speaker" else y, s, 7.5, a_, ital=True)
f.text(92, 66, "message", 9, bold=True)
for i, (h, q, d, e) in enumerate((("ethos: trust", "“Why should I believe you?”", "competence, honesty, good will", "“I measured this myself, here are the raw data.”"), ("logos: reason", "“Is it true?”", "data, cause and effect, a clear chain", "“Loss falls 30%, so the fan is not needed.”"), ("pathos: feeling", "“Why should I care?”", "story, picture, people concerned", "“A driver stood at −20 °C with a child in the car.”"))):
    x = 184 + 120 * i; f.box(x, 6, 113, 16, h, "g", 8.5, bold=True); f.text(x + 56, 34, q, 7.6, ital=True); f.text(x + 56, 48, d, 7.2)
    words = e.split(" "); rows = [""]
    for w in words:
        if len(rows[-1]) + len(w) > 29: rows.append("")
        rows[-1] = (rows[-1] + " " + w).strip()
    for k, r in enumerate(rows): f.text(x + 56, 66 + 10 * k, r, 7.4)
f.text(361, 107, "kairos: say it at the right moment", 7.6, bold=True); f.save("53A-01")

f = Fig()
f.box(4, 30, 74, 26, "data:\n5 of 40 parts failed", "g", 7.2); f.box(168, 30, 90, 26, "claim:\nstop the delivery", "w", 7.6, bold=True, lw=1.3)
f.arrow(78, 43, 168, 43, 1.3); f.text(123, 38, "*probably* (qualifier)", 7)
f.box(80, 66, 86, 22, "warrant: such a rate\nmeans a series fault", "w", 7); f.arrow(123, 66, 123, 45, .9)
f.box(4, 66, 68, 22, "backing: statistics,\nfailure analysis", "w", 7); f.arrow(72, 77, 80, 77, .8)
f.box(172, 66, 86, 22, "rebuttal: unless the\ntest itself was wrong", "w", 7, dash=1); f.arrow(214, 66, 214, 57, .8)
f.text(4, 14, "Ask of every claim: what is it based on, and why does that support it?", 7.3, "s", ital=True); f.save("53A-02")

f = Fig()
for x, t, a_, b_, c_, end in ((4, "deduction: from rule to case", "all X7R capacitors lose value with DC bias", "C12 is X7R", "C12 loses value", "certain, if both lines are true"), (134, "induction: from cases to rule", "sample 1 … 50 passed", "sample 51 passed", "the whole batch is good", "likely, never certain")):
    f.text(x + 62, 10, t, 7.8, bold=True)
    f.box(x, 16, 124, 15, a_, "w", 6.6); f.box(x, 34, 124, 15, b_, "w", 7); f.line(x, 54, x + 124, 54, 1.3); f.box(x, 58, 124, 15, c_, "g", 7.2, bold=True); f.text(x + 62, 84, end, 7.2, ital=True)
f.save("53A-03")

f = Fig(); rows = (("against the person", "“He is new, what does he know?”"), ("straw man", "“So you want no tests at all?”"), ("false choice", "“Ship now or lose the customer.”"), ("after, so because of", "“New supplier in May, failures in June.”"), ("appeal to habit", "“We have always done it like this.”"), ("only survivors", "“Our old parts never fail”: the failed ones are gone"), ("sunk cost", "“We already spent two million.”"))
for i, (a_, b_) in enumerate(rows):
    f.rect(2, 2 + 12.8 * i, 258, 12.8, "l" if i % 2 == 0 else "w", 0); f.text(6, 11 + 12.8 * i, a_, 7.3, "s", bold=True); f.text(88, 11 + 12.8 * i, b_, 7.2, "s", ital=True)
f.save("53A-04")

f = Fig(); f.arrow(14, 84, 254, 84, .8); f.arrow(14, 84, 14, 8, .8); f.text(9, 46, "tension", 7.3, rot=-90)
f.poly([(16, 78), (62, 74), (78, 62), (112, 48), (142, 28), (164, 16)] , 1.5); f.poly([(164, 16), (190, 46), (214, 66), (250, 70)], 1.5)
for x, y, s, a_ in ((38, 68, "situation", "m"), (86, 36, "complication", "m"), (164, 11, "turning point", "m"), (222, 54, "solution", "s")): f.text(x if s != "solution" else 206, y, s, 7.6, a_, bold=True)
f.text(37, 91.5, "“We ship 200 a day.", 7, ital=True); f.text(116, 91.5, "Since May, 5 come back. Why?", 7, ital=True); f.text(214, 91.5, "One wrong washer.”", 7, ital=True); f.save("53A-05")

f = Fig(); rows = (("rule of three", "“safe, simple, cheap”", "easy to remember"), ("contrast", "“not more tests, but better tests”", "sharpens the choice"), ("comparison", "“as thin as a hair, 70 µm”", "makes numbers visible"), ("question", "“what happens at −40 °C?”", "wakes up the audience"), ("repetition", "same key sentence at start and end", "stays in memory"), ("concrete detail", "“bolt 3 on the left side”", "sounds true, is checkable"))
f.text(6, 9, "device", 7.2, "s", bold=True); f.text(76, 9, "example", 7.2, "s", bold=True); f.text(188, 9, "effect", 7.2, "s", bold=True); f.line(2, 12, 260, 12, .8)
for i, r in enumerate(rows):
    y = 23 + 13 * i
    for x, t, k in zip((6, 76, 188), r, (0, 1, 0)): f.text(x, y, t, 7.1, "s", ital=bool(k))
    f.line(2, y + 3.5, 260, y + 3.5, .25)
f.save("53A-06")

f = Fig(); f.line(16, 62, 246, 62, 1.2)
for x, s in ((16, "against"), (74, "doubtful"), (131, "neutral"), (188, "in favor"), (246, "active")): f.line(x, 58, x, 66, 1); f.text(x, 76, s, 7.3)
f.dot(74, 62, 3); f.arrow(74, 52, 118, 52, 1.6); f.text(98, 46, "realistic for one talk", 7.4, bold=True)
f.bend(74, 38, 157, 4, 240, 52, 1, 1)
f.text(157, 16, "usually too much at once", 7.2, ital=True); f.text(131, 90, "Start where the listeners are, not where you are.", 7.4, ital=True); f.save("53A-07")

# ---- 53B
f = Fig(WIDE)
def X(t: float):
    return 34 + t * 24.4
f.arrow(34, 88, 530, 88, .9); f.arrow(34, 88, 34, 6, .9); f.text(22, 48, "attention", 7.5, rot=-90)
flat = [(t, .95 - .55 * (1 - exp(-t / 3)) + .45 * exp(-((t - 20) / 1.3) ** 2)) for t in span(0, 20, 120)]
f.poly([(X(t), 88 - 70 * v) for t, v in flat], 1, 1)
def lifted(t: float):
    v = .95 * exp(-t / 14)
    for s in (5.2, 9.8, 14.4): v += .42 * exp(-((t - s) / 1.0) ** 2) if t < s else .42 * exp(-((t - s) / 2.4) ** 2)
    return min(v + .5 * exp(-((t - 20) / 1.4) ** 2), 1)
f.poly([(X(t), 88 - 70 * lifted(t)) for t in span(0, 20, 200)], 1.5)
for a_, b_, s in ((0, 2, "opening"), (2, 6.5, "point 1"), (6.5, 11, "point 2"), (11, 15.5, "point 3"), (15.5, 17.6, "summary"), (17.6, 20, "request")): f.box(X(a_), 91, X(b_) - X(a_), 12, s, "g" if s in ("opening", "request") else "w", 7.2)
for t, s in ((5.2, "question"), (9.8, "live demo"), (14.4, "short story")): f.text(X(t), 88 - 70 * lifted(t) - 5, s, 7.4, ital=True, bg=True)
f.text(X(12.2), 66, "without changes (dashed)", 7.2, bg=True); f.text(530, 109, "20 minutes", 7.2, "e"); f.save("53B-01")

f = Fig(); a = f.graph((0, 30), (0, 4200), "talk time [min]", "words to speak", (5, 10, 15, 20, 30), (0, 1000, 2000, 3000, 4000))
a.curve(lambda t: 130 * t, w=1.5); a.curve(lambda t: 160 * t, dash=1, w=.9); a.curve(lambda t: 100 * t, dash=1, w=.9)
a.dots([(10, 1300)]); a.text(10.6, 700, "10 min: 1300 words,\n5–7 slides", "s", bg=True); a.text(23, 4000, "160/min: too fast", "e"); a.text(29.5, 2250, "100/min: calm", "e", bg=True); f.save("53B-02")

f = Fig()
f.rect(4, 12, 118, 70, "w", 1); f.text(10, 23, "Test results", 8, "s", bold=True)
for i in range(6): f.dot(12, 32 + 8 * i, 1); f.line(17, 32 + 8 * i, 60 + 50 * abs(sin(3 * i + 1)), 32 + 8 * i, 2.2)
f.text(63, 92, "topic title, list: must be read", 7.2, ital=True)
f.rect(140, 12, 118, 70, "w", 1); f.text(146, 23, "New glue halves the failures", 7.6, "s", bold=True)
f.line(158, 76, 248, 76, .8); f.rect(172, 34, 22, 42, "gg", .8); f.rect(214, 55, 22, 21, "k", .8); f.text(183, 31, "8%", 7.5); f.text(225, 52, "4%", 7.5, bold=True)
f.text(199, 92, "message as title, one picture as proof", 7.2, ital=True); f.save("53B-03")

f = Fig(); f.line(16, 10, 16, 74, 2); f.text(16, 86, "screen", 7.2); f.circle(150, 42, 3, "k"); f.text(150, 58, "last row", 7.2)
f.line(150, 42, 16, 26, .6); f.line(150, 42, 16, 58, .6); f.arrow(16, 80 - 8, 150, 80 - 8, .7, both=True); f.text(84, 69, "distance *D*", 7.4, bg=True)
f.arrow(24, 27.5, 24, 56.5, .8, both=True); f.text(29, 45, "*h*", 8, "s"); f.arc(150, 42, 34, 173, 187, .8); f.text(107, 45, "*θ*", 8, bg=True)
h = 1000 * 8 * tan(radians(20 / 60)); assert abs(h - 46.5) < .3
for i, (t, b) in enumerate((("*D* = 8 m, *θ* = 20′:", 0), ("*h* ≈ 47 mm", 1), ("16:9 screen, 1 m high,", 0), ("slide 19 cm high:", 0), ("about 25 pt or more", 1))): f.text(172, 20 + 13 * i, t, 7.5, "s", bold=bool(b))
f.save("53B-04")

f = Fig(); f.box(94, 2, 74, 14, "What do you show?", "g", 7.5, bold=True)
for i, (s, t) in enumerate((("compare", "bars"), ("change", "line"), ("relation", "dots"), ("spread", "histogram"), ("share", "stacked bar"))):
    x = 27 + 52 * i; f.line(131, 16, x, 27, .6); f.text(x, 35, s, 7.4, ital=True)
    if i == 0: [f.rect(x - 16 + 9 * k, 74 - q, 7, q, "g", .8) for k, q in enumerate((30, 22, 14, 9))]
    if i == 1: f.poly([(x - 16, 70), (x - 8, 60), (x, 63), (x + 8, 50), (x + 17, 44)], 1.3)
    if i == 2: [f.dot(x - 15 + 4 * k, 70 - 3 * k + 7 * sin(5 * k), 1.5) for k in range(9)]
    if i == 3: [f.rect(x - 17 + 5 * k, 74 - q, 5, q, "g", .7) for k, q in enumerate((4, 12, 24, 30, 19, 9, 3))]
    if i == 4: [f.rect(x - 18 + p, 52, q, 14, fl, .8) for p, q, fl in ((0, 18, "gg"), (18, 11, "g"), (29, 7, "w"))]
    if i < 4: f.line(x - 19, 74, x + 19, 74, .7)
    f.text(x, 85, t, 7.6, bold=True)
f.save("53B-05")

f = Fig(); f.arrow(14, 74, 256, 74, .7); f.text(8, 42, "pitch, volume", 7.2, rot=-90)
f.poly([(16 + t, 47 - 1.2 * sin(t / 3)) for t in span(0, 74, 90)], 1); f.text(53, 85, "monotone: nobody listens", 7.2, ital=True)
def voice(t: float): return 40 - 16 * sin(t / 11) * exp(-((t - 40) / 45) ** 2) - 7 * sin(t / 4.1)
f.poly([(104 + t, voice(t)) for t in span(0, 60, 120)], 1.3); f.arrow(166, 58, 196, 58, .8, both=True); f.text(181, 69, "pause 1–2 s", 7.4, bold=True); f.poly([(198 + t, 30 - 12 * sin(t / 6)) for t in span(0, 50, 90)], 2)
f.text(134, 85, "lively", 7.2, ital=True); f.text(223, 14, "key message: slower, lower", 7.2, ital=True); f.save("53B-06")

f = Fig(); steps = ("listen\nto the end", "pause,\nbreathe", "repeat in\nown words", "answer\nin one line", "check:\n“is that it?”")
for i, s in enumerate(steps):
    f.box(3 + 52 * i, 16, 44, 26, s, "g" if i == 3 else "w", 7.2, r=3)
    if i < 4: f.arrow(47 + 52 * i, 29, 55 + 52 * i, 29, .9)
f.text(6, 60, "do not know:", 7.4, "s", bold=True); f.text(58, 60, "“I do not know. You get the answer by Friday.”", 7.4, "s", ital=True)
f.text(6, 73, "too detailed:", 7.4, "s", bold=True); f.text(58, 73, "“Good point, let us look at it together afterwards.”", 7.4, "s", ital=True)
f.text(6, 86, "attack:", 7.4, "s", bold=True); f.text(58, 86, "answer the fact inside the question, not the tone", 7.4, "s", ital=True); f.save("53B-07")
