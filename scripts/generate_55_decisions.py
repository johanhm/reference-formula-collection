"""Draw negotiation (55A), decision (55B) and law (55C) figures."""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from math import exp

from figkit import WIDE, Fig, span


def table(f: Fig, cols: Sequence[tuple[float, str]], rows: Iterable[Sequence[object]], y: float =9, step: float =13, size: float =7.2, width: float | None =None, bold0: bool =True, italic: Iterable[int] =()):
    for x, h in cols: f.text(x, y, h, size, "s", bold=True)
    w = width or f.w - 2; x0 = cols[0][0] - 4; f.line(x0, y + 3.5, w, y + 3.5, .8)
    for i, r in enumerate(rows):
        Y = y + (i + 1) * step
        for k, ((x, _), t) in enumerate(zip(cols, r)): f.text(x, Y, t, size, "s", bold=bold0 and k == 0, ital=k in italic)
        f.line(x0, Y + step * .3, w, Y + step * .3, .25)

# ---- 55A
f = Fig(WIDE)
def x_55a_01(p: float):
    return 14 + (p - 20) * 3.6
paper_x = x_55a_01; f.arrow(14, 62, 262, 62, 1.1); f.text(258, 74, "price", 7.6, "e")
f.rect(paper_x(40), 45, paper_x(65) - paper_x(40), 17, "g", 0); f.text(paper_x(52.5), 56, "deal zone", 8.6, bold=True)
for p, s in ((40, "seller’s\nlimit 40"), (65, "buyer’s\nlimit 65")): f.line(paper_x(p), 40, paper_x(p), 66, 1.4); f.text(paper_x(p), 74, s, 7.4)
for p, s in ((30, "buyer’s first\noffer 30"), (78, "seller’s first\noffer 78")): f.dot(paper_x(p), 62, 2.4); f.text(paper_x(p), 43, s, 7.2, ital=True)
f.arrow(paper_x(65), 22, paper_x(40), 22, 1.1); f.text(paper_x(52.5), 17, "buyer wants to go left", 7.2); f.arrow(paper_x(40), 33, paper_x(65), 33, 1.1); f.text(paper_x(52.5), 30.5, "seller wants to go right", 7.2)
f.text(paper_x(52.5), 98, "value created: 65 − 40 = 25", 7.8, bold=True); f.text(paper_x(52.5), 108, "price only decides who gets how much of it", 7.2, ital=True)
table(f, ((300, "prepare in writing"), (396, "example: buying a sensor")), (("goal and limit", "goal 45, never above 65"), ("best alternative", "second source at 65, six months later"), ("their alternative", "free capacity, few other customers"), ("interests", "supply security / filling the line"), ("things to trade", "volume, forecast, payment time"), ("first offer", "30, with a reason (cost breakdown)"), ("walk away when", "above limit: thank them and leave")), y=10, step=13.2, size=7.4, width=536); f.save("55A-01")

f = Fig(); f.path("M0 34 Q20 30 40 34 T80 34 T120 34 T160 34", .9) ; f.poly([(66, 4), (92, 3), (116, 34), (46, 34)], 1.1, 0, "w", True); f.poly([(46, 34), (116, 34), (150, 52), (142, 82), (100, 92), (44, 90), (14, 74), (16, 50)], 1.1, 0, "g", True)
f.text(80, 26, "“10% less”", 7.4, bold=True)
for i, s in enumerate(("cost target of the boss", "fear of delivery stops", "wants to look successful", "needs a simple process")): f.text(80, 47 + 11 * i, s, 7.2)
f.text(168, 20, "position:", 7.6, "s", bold=True); f.text(168, 30, "what is demanded", 7.4, "s"); f.text(168, 52, "interests:", 7.6, "s", bold=True); f.text(168, 62, "why it is demanded", 7.4, "s"); f.text(168, 82, "ask “why?” and “what if?”", 7.4, "s", ital=True); f.save("55A-02")

f = Fig(); a = f.axes(34, 6, 118, 66, (0, 10), (0, 10), "value for A", "value for B", [], [], grid=False)
def fr(x: float):
    return 10 * (1 - (x / 10) ** 2.4) ** (1 / 1.6)
a.fill([(x, fr(x)) for x in span(0, 9.999, 80)], fill="l"); a.curve(fr, 0, 9.9999, 1.4)
d = (2, 3); best = max(span(2, 9.9, 800), key=lambda x: (x - d[0]) * (fr(x) - d[1])); a.dots([d, (4.2, 4.6)], 2, "w"); a.dots([(best, fr(best))], 2.6)
f.flow([(a.X(4.2) + 2, a.Y(4.6) - 2), (a.X(best) - 3, a.Y(fr(best)) + 3)], 1.1); a.text(2, 1.4, "no deal", "m"); a.text(4.6, 3.2, "split in the middle", "m")
for i, (s, b) in enumerate((("best joint result", 1), ("give what is cheap for you", 0), ("and valuable for them:", 0), ("volume against price,", 0), ("payment time against stock", 0))): f.text(164, 18 + 12 * i, s, 7.4, "s", bold=bool(b))
f.line(162, 15, a.X(best) + 4, a.Y(fr(best)) - 1, .6); f.save("55A-03"); print("nash", best, fr(best))

f = Fig(); offers: list[float] = [100]
for c in (10, 5, 2.5, 1.25): offers.append(offers[-1] - c)
a = f.axes(34, 8, 124, 62, (.5, 5.5), (75, 105), "offer number", "price", [1, 2, 3, 4, 5], [80, 90, 100])
for i, p in enumerate(offers):
    f.line(a.X(i + .5), a.Y(p), a.X(i + 1.5), a.Y(p), 1.6)
    if i < 4: f.line(a.X(i + 1.5), a.Y(p), a.X(i + 1.5), a.Y(offers[i + 1]), .7, 1)
a.hline(80, 1); a.text(.7, 77, "you are near 80", "s"); f.text(168, 18, "steps 10, 5, 2.5, 1.25", 7.4, "s", bold=True); f.text(168, 30, "say: the limit is close", 7.4, "s"); f.text(168, 50, "equal steps say:", 7.4, "s"); f.text(168, 60, "keep on asking", 7.4, "s", ital=True); f.text(168, 80, "every step has a price:", 7.4, "s"); f.text(168, 90, "“if you …, then I …”", 7.4, "s", ital=True); assert 100 - 10 / (1 - .5) == 80; f.save("55A-04")

f = Fig(); y = 80
for s, v, fl in (("material, chips", 38, "w"), ("manufacturing, test", 24, "l"), ("overhead, development", 20, "g"), ("margin", 18, "gg")): h = v * .72; f.rect(14, y - h, 44, h, fl, .8); f.text(62, y - h / 2 + 2.5, f"{s} {v}", 7.2, "s"); y -= h
f.text(36, 90, "price 100", 7.6, bold=True); y = 80
for s, v, fl in (("price", 40, "w"), ("quality, returns", 9, "l"), ("freight, stock", 8, "g"), ("qualification, change", 10, "gg")): f.rect(158, y - v, 34, v, fl, .8); f.text(196, y - v / 2 + 2.5, s, 7.2, "s"); y -= v
f.text(175, 90, "real cost", 7.6, bold=True); f.save("55A-05")

f = Fig(); f.text(90, 11, "other side", 7.4); f.text(65, 21, "fair", 7.4, ital=True); f.text(117, 21, "tricks", 7.4, ital=True); f.text(14, 56, "me", 7.4, rot=-90); f.text(38, 40, "fair", 7.4, "e", ital=True); f.text(38, 70, "tricks", 7.4, "e", ital=True)
for i, (s, fl) in enumerate((("3, 3", "g"), ("0, 5", "w"), ("5, 0", "w"), ("1, 1", "w"))): f.box(40 + 52 * (i % 2), 26 + 28 * (i // 2), 50, 26, s, fl, 8.4)
a = f.axes(178, 10, 74, 60, (0, 12), (0, 40), "meeting", "", [0, 6, 12], [0, 20, 40]); a.data([(k, 3 * k) for k in range(13)], 1.4); a.data([(0, 0)] + [(k, 5 + (k - 1)) for k in range(1, 13)], 1.2, 1); a.text(6.6, 33, "fair", "e"); a.text(11.8, 8.5, "tricks", "e"); f.save("55A-06")

f = Fig(); table(f, ((6, "tactic"), (92, "calm answer")), (("time pressure", "“Then let us agree on what is ready today.”"), ("“take it or leave it”", "ignore it, go on asking about interests"), ("good guy, bad guy", "“Who decides? Please let me talk to both.”"), ("late extra wish", "“Yes, if we open the price again.”"), ("personal attack", "break of ten minutes, back to the facts"), ("silence", "stay silent too: do not lower your own offer")), step=13.2); f.save("55A-07")

# ---- 55B
f = Fig(WIDE); f.arrow(14, 56, 262, 56, 1.8); f.box(264, 40, 66, 32, "connector\nfails in the field", "g", 7.4, bold=True)
for i, (s, c) in enumerate((("people", "wrong crimp tool"), ("machine", "worn die"), ("method", "no pull test"), ("material", "tin too thin"), ("measurement", "gauge not checked"), ("environment", "vibration, salt"))):
    x = 62 + 76 * (i % 3); up = i < 3; y = 16 if up else 96; f.line(x, y, x + 32, 56, 1.1); f.text(x - 2, y - 4 if up else y + 10, s, 7.8, bold=True); yy = 34 if up else 78; f.line(x - 38, yy + (3), x + 16, yy + 3, .6); f.text(x - 38, yy, c, 6.8, "s", ital=True)
f.text(346, 12, "five times why", 8, "s", bold=True); f.line(342, 16, 535, 16, .8)
for i, s in enumerate(("Why did it fail? The contact resistance rose.", "Why? The crimp was loose.", "Why? The die was worn.", "Why was it not replaced? Nobody counts strokes.", "Why? The maintenance plan has no rule for it.")): f.text(346 + 5 * i, 30 + 14 * i, f"{i + 1}  {s}", 7.4, "s")
f.arrow(384, 91, 398, 101, 1); f.text(404, 104, "fix the plan, not only the crimp", 7.6, "s", bold=True); f.save("55B-01")

f = Fig()
for i, (s, t) in enumerate((("D1", "team"), ("D2", "describe problem"), ("D3", "protect customer"), ("D4", "find root cause"), ("D5", "choose correction"), ("D6", "do and verify"), ("D7", "prevent repetition"), ("D8", "thank the team"))):
    c, r = i % 4, i // 4; x = 4 + 65 * c; y = 8 + 44 * r; f.box(x, y, 58, 15, s, "g" if s in ("D3", "D4") else "w", 8.4, bold=True); f.text(x + 29, y + 24, t, 7)
    if c < 3: f.arrow(x + 58, y + 7.5, x + 65, y + 7.5, .8)
f.flow([(233, 36), (233, 42), (33, 42), (33, 51)], .8); f.text(66, 88, "within 24 hours: D3", 7.3, "m", bold=True); f.text(196, 88, "typical: 10 days to D5", 7.3, "m"); f.save("55B-02")

f = Fig(); V = (("solder", 42), ("crack", 27), ("label", 12), ("dirt", 8), ("bent pin", 6), ("other", 5)); assert sum(v for _, v in V) == 100
a = f.axes(34, 8, 200, 60, (0, 6), (0, 100), "", "share [%]", [(i + .5, s) for i, (s, _) in enumerate(V)], [0, 50, 100], grid=False); t = 0; pts = [(0, 0)]
for i, (s, v) in enumerate(V): a.bars([(i + .5, v)], .8, "g"); t += v; pts.append((i + 1, t))
a.data(pts, 1.4); a.dots(pts[1:], 1.8); a.hline(80, 1); a.text(2.1, 62, "two causes of six: 69%"); f.text(131, 91, "sum curve: cumulative share", 7.2, ital=True); f.save("55B-03")

f = Fig(); W = (4, 3, 2, 1); scale = ((4, 2, 5, 3), (3, 5, 4, 4)); tot = [sum(w * s for w, s in zip(W, r)) for r in scale]; print("matrix", tot)
table(f, ((6, "criterion"), (84, "weight"), (122, "supplier A"), (176, "supplier B")), [(c, w, f"{scale[0][i]}  → {w * scale[0][i]}", f"{scale[1][i]}  → {w * scale[1][i]}") for i, (c, w) in enumerate(zip(("quality", "delivery", "price", "support"), W))] + [("sum", sum(W), str(tot[0]), str(tot[1]))], step=12.6, size=7.6, width=232)
f.text(6, 84, "Change the weights a little: does the winner stay the same?", 7.4, "s", ital=True); f.save("55B-04")

f = Fig(); a = f.graph((0, 10), (0, 10), "time spent on analysis", "cost", [], [])
def e(x: float):
    return 8.5 * exp(-x / 1.8) + .5
def w__55b_05(x: float):
    return .62 * x
waiting_cost = w__55b_05
a.curve(e, dash=1, w=1); a.curve(waiting_cost, dash=2, w=1); a.curve(lambda x: e(x) + waiting_cost(x), w=1.6); m = min(span(0, 10, 500), key=lambda x: e(x) + waiting_cost(x)); a.dots([(m, e(m) + waiting_cost(m))], 2.3); a.vline(m, 1, .6, 0, e(m) + waiting_cost(m))
a.text(.9, 8.4, "total"); a.text(8.3, 1.4, "error"); a.text(8.6, 4.3, "delay"); a.text(m + .2, 4.6, "decide here"); f.save("55B-05")

f = Fig()
f.box(4, 34, 16, 14, "", "w"); f.text(12, 60, "launch?", 7.2)
for y, s in ((16, "launch"), (68, "wait")): f.line(20, 41, 58, y, 1); f.text(38, 24 if y == 16 else 66, s, 7.2, "e")
f.circle(62, 16, 5, "w"); 
for y, s, p in ((8, "+100", "0.6 good"), (28, "−60", "0.4 bad")): f.line(67, 16, 100, y, .9); f.text(104, y + 3, f"{s}  ({p})", 7.2, "s")
f.text(62, 72, "0", 7.6, "s")
ev = .6 * 100 - .4 * 60; perfect = .6 * 100; print("EVPI", perfect - ev); f.line(166, 6, 166, 88, .5, 2)
for i, (s, b) in enumerate((("launch now:", 0), ("0.6·100 − 0.4·60 = 36", 0), ("with perfect knowledge:", 0), ("0.6·100 + 0.4·0 = 60", 0), ("a test is worth at most", 0), ("60 − 36 = 24", 1))): f.text(172, 14 + 13 * i, s, 7.4, "s", bold=bool(b))
f.save("55B-06")

f = Fig(); cols = ("design", "buying", "quality", "lead"); f.text(6, 12, "task", 7.4, "s", bold=True)
for k, s in enumerate(cols): f.text(118 + 40 * k, 12, s, 7.4, bold=True)
f.line(2, 16, 260, 16, .8)
for i, (t, r) in enumerate((("select component", "RCCA"), ("negotiate price", "CRIA"), ("release test plan", "CIRA"), ("approve change", "RCCA"))):
    y = 30 + 14 * i; f.text(6, y, t, 7.4, "s")
    for k, c in enumerate(r): f.box(109 + 40 * k, y - 9, 18, 12, c, {"R": "g", "A": "gg", "C": "w", "I": "w"}[c], 7.6, bold=c in "RA", lw=.6)
f.text(131, 88, "R does it · A answers for it (exactly one) · C is asked · I is told", 7.2, ital=True); f.save("55B-07")

# ---- 55C
f = Fig(WIDE); 
for i, (s, w_, fl) in enumerate((("law: EU regulation, directive, national act", 212, "gg"), ("harmonized standards: the technical detail", 176, "g"), ("contract, customer requirements", 138, "l"), ("company rules, drawings", 100, "w"))): f.box(8 + (212 - w_) / 2, 8 + 21 * i, w_, 19, s, fl, 7)
f.text(114, 103, "what is higher wins", 7.4, ital=True); f.arrow(228, 88, 228, 10, .9)
scale = ("which laws\napply?", "standards\nand tests", "risk\nassessment", "technical file,\nmanual", "declaration of\nconformity", "CE mark,\nsell", "watch the\nmarket")
for i, s in enumerate(scale):
    c, r = i % 4, i // 4; x = 250 + 73 * c; y = 14 + 46 * r; f.box(x, y, 64, 26, s, "g" if i == 5 else "w", 7.3, r=2)
    if i not in (3, 6): f.arrow(x + 64, y + 13, x + 73, y + 13, .9)
f.flow([(501, 40), (501, 50), (282, 50), (282, 60)], .9); f.text(500, 71, "keep the file", 7.2, ital=True); f.text(500, 81, "10 years", 7.2, ital=True); f.text(391, 103, "The CE mark is the maker’s own statement, not a quality seal.", 7.5, ital=True); f.save("55C-01")

f = Fig()
for i, s in enumerate(("defect", "damage", "causal link")): f.box(6 + 62 * i, 8, 50, 18, s, "g", 7.8, bold=True); f.text(62 + 62 * i, 21, "+" if i < 2 else "=", 10)
f.box(194, 8, 62, 18, "liability", "w", 8, bold=True, lw=1.3)
for i, (s, t) in enumerate((("design", "safe concept, state of science and technology"), ("production", "constant quality, tests, traceability"), ("instruction", "warn of foreseeable misuse, too"), ("observation", "collect complaints; warn, update, recall"))): f.text(6, 44 + 13 * i, s, 7.4, "s", bold=True); f.text(70, 44 + 13 * i, t, 7.3, "s"); f.line(2, 48 + 13 * i, 260, 48 + 13 * i, .25)
f.save("55C-02")

f = Fig()
def x_55c_03(m: float):
    return 14 + m * 4.6
paper_x = x_55c_03; f.line(14, 46, paper_x(36), 46, 1.3); f.line(paper_x(36), 46, paper_x(36) + 10, 46, 1.3, 1); f.arrow(paper_x(36) + 10, 46, 252, 46, 1.3)
for m, s, up in ((0, "file:\nfirst day counts", 1), (12, "priority ends:\nfile abroad", 0), (18, "published:\neverybody reads", 1), (30, "enter\ncountries", 0)):
    f.line(paper_x(m), 41, paper_x(m), 51, 1.2); f.text(paper_x(m) if m else 8, 19 if up else 72, s, 7.3, "m" if m else "s"); f.text(paper_x(m), 38 if up else 61, f"{m} months" if m else "0", 7.2, bold=True)
f.line(244, 41, 244, 51, 1.2); f.text(256, 19, "ends after\n20 years", 7.3, "e"); f.text(131, 92, "publish nothing before filing: not even a talk or a post", 7.3, ital=True); f.save("55C-03")

f = Fig(); table(f, ((6, "right"), (78, "protects"), (188, "lasts")), (("patent", "technical invention", "20 years"), ("design", "look of a product", "up to 25 years (EU)"), ("trademark", "name, logo", "10 years, renewable"), ("copyright", "text, code, picture", "life + 70 years"), ("trade secret", "protected know-how", "while secret"), ("topography", "chip layout", "10 years")), step=13.2, size=7.4); f.save("55C-04")

f = Fig(); map_point = ((44, "factory"), (84, "carrier"), (120, "ship"), (172, "port"), (208, "place"), (246, "duty")); f.line(44, 84, 246, 84, .8)
for x, s in map_point: f.line(x, 8, x, 86, .35, 2); f.text(x, 93.5, s, 7)
for i, (s, r, c) in enumerate((("EXW", 0, 0), ("FCA", 1, 1), ("FOB", 2, 2), ("CIF", 2, 3), ("DAP", 4, 4), ("DDP", 5, 5))):
    y = 12 + 12.6 * i; f.text(8, y + 3, s, 7.8, "s", bold=True); a_, b_ = map_point[r][0], map_point[c][0]
    if r: f.rect(44, y - 3, a_ - 44, 6, "gg", .7)
    if b_ > a_: f.rect(a_, y - 3, b_ - a_, 6, "w", .7, 1)
    f.dot(a_, y, 2.8)
f.save("55C-05")

f = Fig(); table(f, ((6, "principle"), (82, "in practice")), (("reason", "consent, contract, law or real interest"), ("fixed purpose", "do not reuse data for something else"), ("only what is needed", "age instead of date of birth"), ("short storage", "delete on a date fixed before"), ("security", "encrypt, limit access, record access"), ("rights of people", "see, correct, delete, take along")), step=12.4, size=7.4); f.text(131, 92, "data leak: report to the authority within 72 hours", 7.3, ital=True)
f.save("55C-06")

f = Fig(); Q = ("Is it legal?", "Is anybody\nin danger?", "Would I say it\nin public?", "Fair if roles\nwere swapped?")
for i, s in enumerate(Q):
    x = 4 + 65 * i; f.box(x, 8, 56, 26, s, "w", 7.2); 
    if i < 3: f.arrow(x + 56, 21, x + 65, 21, .8)
    f.arrow(x + 28, 34, x + 28, 46, .8)
f.text(131, 56, "if one answer is bad: stop and speak up", 7.8, bold=True)
for i, s in enumerate(("colleague", "your lead", "safety or\nlegal office", "ombudsperson", "authority")):
    f.box(4 + 52 * i, 63 , 46, 19, s, ("w", "l", "g", "g", "gg")[i], 6.8)
    if i < 4: f.arrow(50 + 52 * i, 72.5, 56 + 52 * i, 72.5, .8)
f.text(131, 92, "write down facts, date and your warning", 7.2, ital=True); f.save("55C-07")
