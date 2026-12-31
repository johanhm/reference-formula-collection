"""Draw compliance (57A-63C) and part number/label (57D) figures."""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from datetime import date
from math import log10, sqrt
from random import Random

from figkit import WIDE, Fig, Point


def table(f: Fig, cols: Sequence[tuple[float, str]], rows: Iterable[Sequence[object]], y: float =9, step: float =13, size: float =7.2, width: float | None =None, bold0: bool =True, italic: Iterable[int] =()):
    for x, h in cols: f.text(x, y, h, size, "s", bold=True)
    w = width or f.w - 2; x0 = cols[0][0] - 4; f.line(x0, y + 3.5, w, y + 3.5, .8)
    for i, r in enumerate(rows):
        Y = y + (i + 1) * step
        for k, ((x, _), t) in enumerate(zip(cols, r)): f.text(x, Y, t, size, "s", bold=bold0 and k == 0, ital=k in italic)
        f.line(x0, Y + step * .3, w, Y + step * .3, .25)

# ---- Data Matrix ECC 200 (ISO/IEC 16022), digits only
def data_matrix(digits: str, n: int, ecc: int):
    """Return the n x n module matrix; the digit pairs must fill the symbol exactly."""
    data = [130 + int(digits[i:i + 2]) for i in range(0, len(digits), 2)]
    exp, log, x = [0] * 512, [0] * 256, 1
    for i in range(255): exp[i] = exp[i + 255] = x; log[x] = i; x <<= 1; x ^= 0x12D if x & 256 else 0
    def mul(a: int, b: int):
        return exp[log[a] + log[b]] if a and b else 0
    gen = [1]
    for i in range(1, ecc + 1): gen = [a ^ b for a, b in zip(gen + [0], [0] + [mul(c, exp[i]) for c in gen])]
    rem = data + [0] * ecc
    for i in range(len(data)):
        c = rem[i]
        for j, g in enumerate(gen): rem[i + j] ^= mul(g, c)
    code, m = data + rem[len(data):], n - 2; grid: list[list[int | None]] = [[None] * m for _ in range(m)]
    def put(r: int, c: int, k: int, b: int):
        if r < 0: r += m; c += 4 - (m + 4) % 8
        if c < 0: c += m; r += 4 - (m + 4) % 8
        grid[r][c] = code[k] >> (8 - b) & 1
    def utah(r: int, c: int, k: int):
        for b, (dr, dc) in enumerate(((-2, -2), (-2, -1), (-1, -2), (-1, -1), (-1, 0), (0, -2), (0, -1), (0, 0)), 1): put(r + dr, c + dc, k, b)
    corners = {1: ((m - 1, 0), (m - 1, 1), (m - 1, 2), (0, m - 2), (0, m - 1), (1, m - 1), (2, m - 1), (3, m - 1)),
               2: ((m - 3, 0), (m - 2, 0), (m - 1, 0), (0, m - 4), (0, m - 3), (0, m - 2), (0, m - 1), (1, m - 1)),
               3: ((m - 3, 0), (m - 2, 0), (m - 1, 0), (0, m - 2), (0, m - 1), (1, m - 1), (2, m - 1), (3, m - 1)),
               4: ((m - 1, 0), (m - 1, m - 1), (0, m - 3), (0, m - 2), (0, m - 1), (1, m - 3), (1, m - 2), (1, m - 1))}
    k, r, c = 0, 4, 0
    def corner(q: int):
        for b, (i, j) in enumerate(corners[q], 1): put(i, j, k, b)
    while r < m or c < m:
        for q, hit in ((1, r == m and c == 0), (2, r == m - 2 and c == 0 and m % 4), (3, r == m - 2 and c == 0 and m % 8 == 4), (4, r == m + 4 and c == 2 and not m % 8)):
            if hit: corner(q); k += 1
        while r >= 0 and c < m:
            if r < m and c >= 0 and grid[r][c] is None: utah(r, c, k); k += 1
            r -= 2; c += 2
        r += 1; c += 3
        while r < m and c >= 0:
            if r >= 0 and c < m and grid[r][c] is None: utah(r, c, k); k += 1
            r += 2; c -= 2
        r += 3; c += 1
    if grid[m - 1][m - 1] is None: grid[m - 1][m - 1] = grid[m - 2][m - 2] = 1; grid[m - 1][m - 2] = grid[m - 2][m - 1] = 0
    assert k == len(code) and all(v is not None for row in grid for v in row)
    full = [[int(j % 2 == 0) for j in range(n)]] + [[1] + [v for v in row if v is not None] + [(i + 1) % 2] for i, row in enumerate(grid)] + [[1] * n]
    return full, code
assert data_matrix("123456", 10, 5)[1][3:] == [114, 25, 5, 88, 102]  # example in the standard

def draw_matrix(f: Fig, m: Sequence[Sequence[int | bool]], x: float, y: float, s: float):
    f.path("".join(f"M{x + j * s:.2f} {y + i * s:.2f}h{s}v{s}h-{s}z" for i, row in enumerate(m) for j, v in enumerate(row) if v), 0, 0, "k")

# ---- 57A from rule to product
f = Fig(WIDE); matrix_b = (("use, market", "who, where,\nwhat for?"), ("list of rules", "law first, then\nstandards"), ("risk analysis", "what can\nhurt whom?"), ("design", "remove danger,\nthen protect, warn"), ("test", "own laboratory\nor outside"), ("technical file", "proof on paper,\nkept 10 years"), ("declare, mark", "signature,\nCE or E mark"), ("make, watch", "check series,\ncollect complaints"))
for i, (s, t) in enumerate(matrix_b):
    x = 4 + 67.4 * i; f.box(x, 14, 58, 24, s, ("w", "w", "l", "l", "g", "g", "gg", "gg")[i], 7.4, r=2, bold=True); f.text(x + 29, 51, t, 7, ital=True)
    if i < 7: f.arrow(x + 58, 26, x + 67.4, 26, 1)
f.line(4, 8, 260, 8, 1.2); f.text(132, 5, "before the first drawing is finished", 7.2); f.line(274, 8, 535, 8, 1.2); f.text(404, 5, "before the first sale, then as long as you sell", 7.2)
f.flow([(505, 68), (505, 78), (170, 78), (170, 68)], .9, 1); f.text(338, 75, "new product version, new standard or accident: look again", 7.2, ital=True)
f.text(270, 95, "“The laws do not say how to build it. They say what must not happen. Harmonized standards show one accepted way.”", 7.6); f.save("57A-01")

f = Fig(WIDE); C = ("vehicle", "vehicle\nelectronics", "machine", "electronic\ndevice", "radio\ndevice", "app,\nsoftware"); X = [262 + 50 * i for i in range(6)]
for x, s in zip(X, C): f.text(x, 6 if "\n" in s else 10, s, 7.2, bold=True)
f.text(6, 10, "rule in the European Union", 7.2, "s", bold=True); f.line(2, 17, 537, 17, .8)
R = (("vehicle approval", "Regulation (EU) 2018/858", "xx...."), ("machine safety", "Regulation (EU) 2023/1230", "..x..."), ("electrical safety", "Directive 2014/35/EU", "..oxo."), ("electromagnetic compatibility", "UN R10 or Directive 2014/30/EU", "xxxxx."), ("radio", "Directive 2014/53/EU", "oooox."), ("hazardous substances", "2011/65/EU; vehicles: own rule", "xxoxx."), ("batteries", "Regulation (EU) 2023/1542", "xooox."), ("cybersecurity", "UN R155 or (EU) 2024/2847", "xoooxx"), ("personal data, AI", "(EU) 2016/679, (EU) 2024/1689", "ooooox"))
for i, (a_, b_, m) in enumerate(R):
    y = 26.5 + 9.7 * i; f.text(6, y, a_, 7.2, "s", bold=True); f.text(118, y, b_, 6.9, "s"); f.line(2, y + 3, 537, y + 3, .25)
    for x, c in zip(X, m):
        if c != ".": f.circle(x, y - 2.4, 2.7, "k" if c == "x" else "w", .9)
f.save("57A-02")

f = Fig()
for i, (s, u, ex, fl) in enumerate((("you declare", "CE\n ", "most electronics,\nnormal machines,\nmost software", "w"), ("test body checks", "CE 0123\nnumber of the body", "explosion protection,\ndangerous machines,\nmedical, pressure", "l"), ("authority approves", "E4\nmark in a circle", "vehicles, their\nsystems and\nparts", "g"))):
    x = 3 + 87 * i; f.rect(x, 3, 82, 89, fl, .9, r=2); f.text(x + 41, 14, s, 7.8, bold=True); a, b = u.split("\n"); f.text(x + 41, 32, a, 11, bold=True); f.text(x + 41, 42, b, 6.8, ital=True)
    if i == 2: f.circle(x + 41, 28.2, 9, None, 1.1)
    f.line(x + 6, 49, x + 76, 49, .4); f.text(x + 41, 60, ex, 7.2)
f.save("57A-03")

f = Fig(); table(f, ((6, "in the file"), (106, "answers the question")), (("description, drawings, parts", "what is it, how is it built?"), ("risk assessment", "what can go wrong, what did you do?"), ("list of standards and laws", "against what did you check?"), ("calculations, test reports", "how do you know it is safe?"), ("instructions, warnings, label", "what does the user know?"), ("declaration of conformity", "who is responsible?")), y=9, step=13.2, size=7.3); f.save("57A-04")

def P(p: float, k: float):
    return 1 - (1 - p) ** k
assert abs(P(.05, 14) - .51) < .005 and P(.05, 59) > .95 > P(.05, 58)
f = Fig(); y = 24; f.line(14, y, 250, y, 1.2)
for x, s, t, fl in ((26, "documents", "stage 1", "w"), (72, "on site", "stage 2", "gg"), (128, "small audit", "year 1", "l"), (182, "small audit", "year 2", "l"), (236, "full audit", "year 3", "gg")): f.circle(x, y, 6, fl, 1); f.text(x, y - 11, s, 7.2, bold=True); f.text(x, y + 16, t, 7.2)
table(f, ((6, "who audits"), (84, "example"), (182, "goal")), (("yourself", "internal audit, yearly", "find problems first"), ("your customer", "process audit VDA 6.3", "get the order"), ("outside body", "ISO 9001, IATF 16949", "certificate")), y=56, step=11.4, size=7.2); f.save("57A-05")

f = Fig(); table(f, ((6, "market"), (62, "vehicles"), (156, "electronics")), (("EU", "approval by authority, E mark", "own declaration, CE"), ("Great Britain", "own approval scheme", "UKCA, or CE"), ("USA", "own declaration: FMVSS", "FCC; UL or similar"), ("China", "certificate CCC", "CCC; radio: SRRC"), ("Japan", "approval, UN rules", "PSE; radio: Giteki"), ("many others", "UN rules accepted", "CB report helps")), y=9, step=13.2, size=7.2); f.save("57A-06")

# ---- 57B vehicle approval and EMC
f = Fig(WIDE); matrix_b = (("test", "technical service\ntests one type"), ("approval", "authority gives\na number"), ("production", "every piece like\nthe approved one"), ("certificate", "paper for each\nvehicle: register"), ("in use", "checks; recall\nif dangerous"))
for i, (s, t) in enumerate(matrix_b):
    x = 4 + 61 * i; f.box(x, 20, 51, 24, s, ("w", "g", "l", "l", "w")[i], 7.6, r=2, bold=True); f.text(x + 26, 57, t, 7, ital=True)
    if i < 4: f.arrow(x + 51, 32, x + 61, 32, 1)
f.text(154, 88, "change of the approved design: report it, extend the approval", 7.3); f.line(312, 6, 312, 104, .5)
f.circle(346, 46, 22, "w", 2); f.text(344, 54, "E", 24, bold=True); f.text(357, 58, "4", 12, bold=True); f.text(386, 53, "10 R – 07 2439", 17, "s", bold=True)
for x, x_, Y, s in ((350, 372, 90, "country: 1 Germany, 2 France,\n3 Italy, 4 Netherlands, 5 Sweden"), (396, 404, 17, "rule: UN Regulation\nNo. 10, EMC"), (449, 466, 17, "series of\namendments"), (482, 498, 90, "approval\nnumber")):
    f.text(x_, Y, s, 7); f.line(x, (70 if x == 350 else 58) if Y > 50 else 38, x if x == 350 else x_, Y - 9 if Y > 50 else Y + 11, .5)
f.save("57B-01")

f = Fig(); f.box(4, 6, 74, 26, "first audit:\ncan you do it?", "w", 7.2, r=2); f.box(94, 6, 74, 26, "control plan", "l", 7.6, r=2, bold=True); f.box(184, 6, 74, 26, "check samples\nfrom production", "g", 7.2, r=2); f.arrow(78, 19, 94, 19, 1); f.arrow(168, 19, 184, 19, 1)
f.box(184, 56, 74, 26, "within limits:\nrecord it", "w", 7.2, r=2); f.box(94, 56, 74, 26, "outside: more tests,\nstop, repair", "gg", 7.2, r=2); f.arrow(238, 32, 238, 56, 1); f.text(242, 47, "yes", 7, "s"); f.arrow(204, 32, 150, 56, 1); f.text(170, 41, "no", 7); f.arrow(118, 56, 118, 32, 1, 1)
f.text(41, 49, "in the plan:", 7.2, bold=True); f.text(41, 60, "what, how often,\nhow many, who,\nlimit, marking", 7.2, ital=True); f.save("57B-02")

f = Fig(); f.box(6, 34, 58, 26, "source", "gg", 7.8, bold=True); f.box(198, 34, 58, 26, "victim", "g", 7.8, bold=True); f.text(35, 69, "switching converter,\nmotor, phone", 7, ital=True); f.text(227, 69, "radio, sensor,\ncontroller", 7, ital=True)
f.wave(66, 22, 194, 22, 7, 4, .9, True); f.text(131, 12, "radiated: through the air", 7.3); f.line(64, 47, 198, 47, 1.3); f.text(131, 43, "conducted: through cables", 7.3)
f.line(116, 47, 116, 53, .8); f.line(110, 53, 122, 53, 1.2); f.line(110, 56, 122, 56, 1.2); f.line(116, 56, 116, 62, .8); f.line(111, 62, 121, 62, .9); f.text(144, 62, "filter", 7, ital=True)
f.text(66, 91, "emission: do not disturb", 7.3, bold=True); f.text(192, 91, "immunity: do not be disturbed", 7.3, bold=True); f.save("57B-03")

def limit(x: float, top: float =0): return top + (62 - 25.13 * log10(x / 30) if x < 75 else 52 + 15.13 * log10(x / 75) if x < 400 else 63)
assert abs(limit(74.99) - 52) < .1 and abs(limit(399.9) - 63) < .1 and round(10 ** (63 / 20) / 1000, 1) == 1.4
f = Fig(); a = f.axes(30, 6, 224, 62, (30, 1000), (10, 70), "frequency [MHz]", "field [dBµV/m]", [30, 75, 200, 400, 1000], [20, 40, 60], logx=True)
r = Random(4); pts = list[Point]()
for i in range(230):
    x = 30 * (1000 / 30) ** (i / 229); v = 24 + 9 * log10(x / 30) + r.gauss(0, 1.6)
    if i % 17 == 0 and x < 520: v += 17 - 8 * abs(log10(x / 110))
    pts.append((x, v))
a.data(pts, .7); a.curve(limit, w=1.5); a.curve(lambda x: limit(x) - 10, w=1.2, dash=1); a.text(420, 65, "broadband", "s", bg=True); a.text(420, 47, "narrowband", "s", bg=True); a.text(34, 14, "measured example", "s", ital=True, bg=True); f.save("57B-04")

assert round(sqrt(30 * 30) / 1) == 30
f = Fig(); a = f.axes(92, 4, 160, 68, (1, 300), (0, 4), "test field [V/m]", "", [1, 3, 10, 30, 100, 300], [], logx=True)
for i, (s, lo, hi, fl) in enumerate((("home", 1, 3, "w"), ("industry", 1, 10, "l"), ("vehicle, by law", 1, 30, "g"), ("carmaker, often", 1, 100, "gg"))):
    y = 3.5 - i; f.rect(a.X(lo), a.Y(y + .32), a.X(hi) - a.X(lo), a.Y(0) - a.Y(.64), fl, .9); f.text(86, a.Y(y) + 2.5, s, 7.4, "e")
f.rect(a.X(100), a.Y(.82), a.X(200) - a.X(100), a.Y(0) - a.Y(.64), "w", .9, 1); f.save("57B-05")

f = Fig(WIDE); table(f, ((6, "test"), (122, "what happens"), (322, "what you must pass")), (("radiated emission", "antenna at 1 m, 30 to 1000 MHz", "below the limit curves"), ("radiated immunity", "30 V/m, or 60 mA into the cables, 20 to 2000 MHz", "safety functions do not change"), ("electrostatic discharge", "contact and air discharge, up to ±15 kV and more", "no damage, recovers by itself"), ("supply voltage", "engine start, load dump, short pulses, wrong polarity", "agreed function class for every pulse"), ("temperature, humidity", "−40 °C to +85, +105 or +125 °C, fast changes", "works during and after the test"), ("vibration, shock", "random profile for the place in the vehicle", "nothing breaks, no lost contact"), ("dust, water, salt", "IP6K7, IP6K9K, salt spray", "inside clean and dry"), ("high voltage", "insulation measured after water and crash", "≥ 100 Ω/V for DC, ≥ 500 Ω/V for AC"), ("fire", "strip of interior material, horizontal flame", "burns at most 100 mm per minute")), y=8, step=10.9, size=7.4); f.save("57B-06")

# ---- 57C software, data, batteries
f = Fig(WIDE)
t0 = date(2024, 1, 1)

def timeline_x(d: date) -> float:
    return 12 + 515 * (d - t0).days / (date(2029, 1, 1) - t0).days

f.line(8, 56, 531, 56, 1.4)
for y in range(2024, 2030): f.line(timeline_x(date(y, 1, 1)), 52, timeline_x(date(y, 1, 1)), 60, .8)
for y in range(2024, 2029): f.text(timeline_x(date(y, 7, 1)), 64.5, y, 7, bold=True, bg=True)
E = ((date(2024, 7, 7), 40, "s", "7 July: vehicle cybersecurity (UN R155)"), (date(2025, 9, 12), 28, "m", "12 Sept.: Data Act"), (date(2026, 8, 2), 40, "e", "2 Aug.: AI must be labeled"), (date(2026, 12, 9), 16, "e", "9 Dec.: liability also for software"), (date(2027, 2, 18), 16, "s", "18 Feb.: battery passport"), (date(2027, 12, 11), 28, "s", "11 Dec.: Cyber Resilience Act complete"), (date(2028, 9, 1), 40, "e", "1 Sept.: vehicle recycling"),
     (date(2026, 9, 11), 80, "e", "11 Sept.: report attacks (Cyber Resilience Act)"), (date(2027, 1, 20), 96, "s", "20 Jan.: Machinery Regulation"), (date(2027, 12, 2), 80, "s", "2 Dec.: high-risk AI"), (date(2028, 8, 2), 104, "e", "2 Aug.: AI inside regulated products"))
for d, y, an, s in E:
    x = timeline_x(d); f.line(x, 56, x, y + (3 if y < 56 else -8), .6); f.dot(x, 56, 2.2); f.text(x + {"s": -2, "e": 2, "m": 0}[an], y, s, 7.2, an)
f.save("57C-01")

f = Fig(); S = ((54, 17, "find threats"), (102, 45, "protect"), (84, 80, "test"), (24, 80, "update"), (8, 45, "watch"))
for i, (x, y, s) in enumerate(S): f.box(x - 6, y - 9, 50 if i else 56, 18, s, ("l", "w", "w", "g", "g")[i], 7.4, r=2)
for p in ((100, 26, 116, 36), (124, 54, 116, 71), (78, 80, 68, 80), (34, 71, 28, 54), (30, 36, 48, 26)): f.arrow(*p, 1)
for i, (s, t) in enumerate((("process certificate", "for the company, at most 3 years"), ("approval", "for each vehicle type"), ("report to the authority", "at least once a year"), ("software identity", "version readable in the vehicle"))): f.text(160, 13 + 21 * i, s, 7.4, "s", bold=True); f.text(160, 22 + 21 * i, t, 7, "s", ital=True)
f.save("57C-02")

f = Fig(); f.arrow(8, 20, 256, 20, 1.2)
for x, s, t in ((22, "attack\nknown", "0"), (82, "early\nwarning", "24 h"), (146, "details", "72 h"), (222, "final report", "14 days after the fix")): f.dot(x, 20, 2.6); f.text(x, 12, t, 7.4, bold=True); f.text(x, 32, s, 7.2)
table(f, ((6, "product with software"), (128, "who checks")), (("normal, most products", "you, with your own file"), ("important: router, password tool", "you with a standard, or a body"), ("critical: smart card, meter gateway", "outside body")), y=52, step=11.8, size=7.2); f.save("57C-03")

f = Fig(); W = ((4, "forbidden", "scoring people, hidden manipulation", "k"), (26, "high risk", "hiring, credit, brakes: risk file, human control", "gg"), (48, "transparency", "chatbot, generated pictures: say it", "g"), (70, "minimal", "spam filter, game: no duty", "w"))
for i, (y, s, t, fl) in enumerate(W):
    a_, b_ = 6 + 14 * i, 6 + 14 * (i + 1); f.poly([(66 - a_, y), (66 + a_, y), (66 + b_, y + 20), (66 - b_, y + 20)] if i else [(66, 0), (66, 0), (66 + 18.5, 24), (66 - 18.5, 24)], .9, 0, fl, True)
    f.text(142, y + 9, s, 7.6, "s", bold=True); f.text(142, y + 18, t.split(": ")[0], 7, "s", ital=True)
f.save("57C-04")

f = Fig(); f.circle(24, 24, 6, "w", 1); f.path("M13 46Q13 32 24 32Q35 32 35 46Z", .9, 0, "w"); f.text(24, 57, "person", 7.6, bold=True); f.text(24, 67, "has the rights", 7, ital=True)
f.box(84, 16, 68, 32, "company", "g", 7.8, r=2, bold=True); f.text(118, 60, "controller: decides\nwhy and how", 7, ital=True); f.box(194, 16, 62, 32, "cloud provider", "l", 7.6, r=2, bold=True); f.text(225, 60, "processor: only\non instruction", 7, ital=True)
f.arrow(40, 28, 84, 28, 1); f.text(62, 24, "data", 7); f.arrow(84, 39, 40, 39, 1, 1); f.text(62, 48, "answer in\none month", 6.8); f.arrow(152, 32, 194, 32, 1); f.text(173, 27, "contract", 7)
f.text(131, 88, "outside the EU: only with an accepted protection level", 7.3, bold=True); f.save("57C-05")

f = Fig(WIDE); f.rect(8, 26, 64, 42, "g", 1.2, r=3); f.rect(18, 20, 10, 6, "gg", .9); f.rect(52, 20, 10, 6, "gg", .9); f.box(24, 34, 26, 26, "QR", "w", 9, bold=True); f.text(40, 82, "every battery has\nits own identity", 7, ital=True); f.arrow(76, 47, 96, 47, 1.1)
for i, (s, t, fl) in enumerate((("everybody", "maker, chemistry, capacity, carbon footprint, recycled share, warranty", "w"), ("repair, reuse, recycling", "dismantling, spare parts, state of health, accidents", "l"), ("authorities", "test reports, proof of the values", "g"))):
    y = 6 + 33 * i; f.rect(100, y, 262, 28, fl, .9, r=2); f.text(108, y + 11, s, 7.6, "s", bold=True); f.text(108, y + 21.5, t, 7.1, "s", ital=True)
a = f.axes(404, 10, 128, 74, (0, 4), (0, 100), "", "from recycling [%]", [], [0, 50, 100]); 
for i, (s, p, q) in enumerate((("cobalt", 16, 26), ("lithium", 6, 12), ("nickel", 6, 15), ("lead", 85, 85))):
    for d, v, fl in ((.18, p, "w"), (.5, q, "gg")): f.rect(a.X(i + d), a.Y(v), a.X(.32) - a.X(0), a.Y(0) - a.Y(v), fl, .8)
    f.text(a.X(i + .5), 94, s, 7); f.text(a.X(i + .5), a.Y(q) - 3, f"{p}/{q}" if p != q else p, 6.8)
f.text(468, 105, "white: from 2031, gray: from 2036", 7, ital=True); f.save("57C-06")

# ---- 57D part numbers and labels
f = Fig(WIDE); f.text(120, 9, "number with meaning", 7.8, bold=True); f.text(120, 34, "SCR – M8 – 30 – 88 – ZN", 15, bold=True)
for x, s in ((49, "screw"), (87, "thread"), (120, "length"), (154, "class"), (191, "zinc")): f.line(x, 38, x, 45, .6); f.text(x, 53, s, 7, ital=True)
f.text(120, 70, "+ people can read it", 7.3); f.text(120, 81, "− rules explode, meaning changes, too long", 7.3); f.text(120, 92, "good for: standard parts, small catalogs", 7.3, ital=True)
f.line(252, 4, 252, 100, .5); f.text(392, 9, "number without meaning", 7.8, bold=True); f.text(392, 34, "10 427 358", 15, bold=True); f.text(392, 53, "the next free number; name, material and size are fields in the database", 7, ital=True)
f.text(392, 70, "+ never wrong, short, easy to extend", 7.3); f.text(392, 81, "− you need a good search", 7.3); f.text(392, 92, "good for: companies with many products (usual today)", 7.3, ital=True); f.save("57D-01")

f = Fig(); f.box(72, 3, 118, 20, "part is changed", "w", 7.6, r=2, bold=True); f.poly([(131, 30), (212, 48), (131, 66), (50, 48)], 1, 0, "l", True); f.text(131, 46, "old and new part\nexchangeable both ways?", 7.2)
f.arrow(131, 23, 131, 30, 1); f.flow([(50, 48), (32, 48), (32, 70)], 1); f.flow([(212, 48), (230, 48), (230, 70)], 1); f.text(36, 60, "yes", 7.2, "s"); f.text(226, 60, "no", 7.2, "e"); f.box(4, 70, 92, 22, "new revision\n10 427 358 rev. B → C", "w", 7.2, r=2); f.box(166, 70, 92, 22, "new part number\n10 431 902 rev. A", "g", 7.2, r=2); f.save("57D-02")

f = Fig(); table(f, ((6, "number"), (72, "names"), (178, "example")), (("part number", "one kind of part", "10 427 358"), ("revision", "state of the design", "C"), ("drawing number", "the document", "10 427 358-D01"), ("batch, lot", "made together", "2026-W53-2"), ("serial number", "exactly one piece", "00012345"), ("order code", "how the customer buys it", "TS-200-24V-M12")), y=9, step=13.2, size=7.3); f.save("57D-03")

pn, sn = "10427358", "00012345"; m, _ = data_matrix(pn + sn, 14, 10)
f = Fig(WIDE); f.rect(118, 4, 300, 102, "w", 1.6, r=5); f.text(130, 20, "Example Sensors AB", 10.5, "s", bold=True); f.text(130, 31, "Storgatan 1, 123 45 Exempelstad, Sweden", 7, "s"); f.text(130, 41, "www.example.com", 7, "s")
f.text(130, 57, "Temperature sensor TS-200", 8.6, "s", bold=True); f.text(130, 69, "P/N 10 427 358  rev. C", 7.8, "s"); f.text(130, 80, "S/N 00012345    2026-W53", 7.8, "s"); f.text(130, 91, "24 V DC   50 mA   IP67", 7.8, "s"); f.text(130, 101, "−40 °C … +85 °C", 7.8, "s")
draw_matrix(f, m, 372, 11, 2.6)
f.arc(330, 88, 8, 55, 305, 2.2); f.arc(347, 88, 8, 55, 305, 2.2); f.line(340, 88, 348, 88, 2)  # CE mark, two open circles
f.path("M278 79L292 79L290 95L280 95Z", 1.1); f.line(276, 79, 294, 79, 1.4); f.line(274, 76, 297, 98, 1.3); f.line(297, 76, 274, 98, 1.3); f.rect(277, 100, 17, 3, "k", 0); f.circle(282, 96, 1.8, "w", .9)
f.circle(392, 87, 9, "w", 1.3); f.text(390.5, 91, "E", 10, bold=True); f.text(396.5, 92.5, "4", 5.5, bold=True); f.text(392, 103, "10 R – 07 2439", 5.4)
for y, s, tx, ty in ((14, "maker and address", 128, 17), (54, "name and type", 128, 54), (66, "part number, revision", 128, 66), (78, "serial number, date", 128, 77), (90, "electrical data", 128, 88), (102, "limits of use", 128, 98.5)): f.text(104, y + 2, s, 7.2, "e"); f.line(107, y, tx, ty, .5)
for y, s, x_, Y_ in ((24, "code for scanners:\npart and serial number", 410, 26), (50, "bin: collect separately", 298, 77), (68, "CE: at least 5 mm high", 354, 81), (90, "E mark: vehicle\napproval, ≥ 6 mm", 402, 88)): f.text(430, y + 2 - (4 if "\n" in s else 0), s, 7.2, "s"); f.line(427, y, x_, Y_, .5)
f.save("57D-04")

f = Fig(); table(f, ((6, "product"), (76, "must be on it (main points)")), (("machine", "maker, address, type, year, serial no., CE, weight"), ("electronic device", "maker, address, type, batch, ratings, CE, bin"), ("vehicle part", "maker’s mark, E mark, approval number"), ("battery", "bin, Cd or Pb if present, capacity, QR code"), ("chemical", "maker, pictograms, danger and safety phrases"), ("transport box", "UN number, class label, address (58C)")), y=9, step=13.2, size=7.1); f.save("57D-05")

d = "200123456789"; w = [3 if i % 2 else 1 for i in range(12)]; s = sum(int(a_) * b_ for a_, b_ in zip(d, w)); c = -s % 10
assert -sum(int(a_) * b_ for a_, b_ in zip("400638133393", w)) % 10 == 1  # published example
f = Fig(); f.text(4, 13, "digit", 7.2, "s", ital=True); f.text(4, 27, "times", 7.2, "s", ital=True)
for i, (a_, b_) in enumerate(zip(d, w)): x = 34 + 14 * i; f.rect(x - 6.5, 4, 13, 13, "w", .6); f.text(x, 13.4, a_, 8.2); f.text(x, 27, b_, 7.2)
f.rect(34 + 14 * 12 - 6.5, 4, 13, 13, "gg", 1); f.text(34 + 14 * 12, 13.4, c, 8.2, bold=True); f.text(131, 40, f"sum = {s}, next ten = {s + c}, check digit = {c}", 7.6, bold=True)
G = ["0001101", "0011001", "0010011", "0111101", "0100011", "0110001", "0101111", "0111011", "0110111", "0001011"]; PAR = ["LLLLLL", "LLGLGG", "LLGGLG", "LLGGGL", "LGLLGG", "LGGLLG", "LGGGLL", "LGLGLG", "LGLGGL", "LGGLGL"]
def inv(q: str):
    return "".join("10"[int(k)] for k in q)
full = d + str(c)
bits = "101" + "".join(G[int(z)] if q == "L" else inv(G[int(z)])[::-1] for z, q in zip(full[1:7], PAR[int(full[0])])) + "01010" + "".join(inv(G[int(z)]) for z in full[7:]) + "101"; assert len(bits) == 95
f.path("".join(f"M{12 + i * .95:.2f} 50h.95v{32 if i < 3 or 45 <= i < 50 or i > 91 else 28}h-.95z" for i, b_ in enumerate(bits) if b_ == "1"), 0, 0, "k"); f.text(35, 86, full[1:7], 7); f.text(80, 86, full[7:], 7); f.text(7, 86, full[0], 7)
draw_matrix(f, m, 142, 50, 2.4); f.text(186, 58, "Data Matrix: 16 digits on\n5 mm; readable with\n10 to 25% damage", 7.2, "s"); f.save("57D-06")
