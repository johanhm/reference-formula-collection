"""Draw logic, set, relation and proof figures (01A, 01B)."""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from math import acos, cos, pi, sin

from figkit import WIDE, Fig, Fill, span


def ring(cx: float, cy: float, r: float, a: float, b: float):
    """Points on a circle from angle a to b [rad], counterclockwise on paper."""
    return [(cx + r * cos(t), cy - r * sin(t)) for t in span(a, b, 40)]


def venn(f: Fig, cx: float, cy: float, r: float, d: float, part: str, fill: Fill ="gg"):
    """Two circles with centers cx ± d; shade the named region."""
    q = acos(d / r)
    left, right = (cx - d, cy), (cx + d, cy)
    lens = ring(*left, r, -q, q) + ring(*right, r, pi - q, pi + q)
    if part == "or":
        f.circle(*left, r, fill, 0); f.circle(*right, r, fill, 0)
    elif part == "and":
        f.poly(lens, 0, 0, fill, True)
    elif part == "minus":
        f.poly(ring(*left, r, q, 2 * pi - q) + ring(*right, r, pi + q, pi - q), 0, 0, fill, True)
    elif part == "nand":
        f.poly(lens, 0, 0, "w", True)
    elif part == "nor":
        f.circle(*left, r, "w", 0); f.circle(*right, r, "w", 0)
    f.circle(*left, r); f.circle(*right, r)


def gate(f: Fig, x: float, y: float, kind: str, out: bool =False, inv: bool =False, h: float =20):
    """Distinctive-shape AND or OR gate, 26 wide, with optional bubbles."""
    t, b = y - h / 2, y + h / 2
    if kind == "and":
        f.path(f"M{x} {t}H{x + 13}A{h / 2 + 2} {h / 2} 0 0 1 {x + 13} {b}H{x}Z", 1, 0, "l")
        x0 = x; xe = x + 13 + h / 2 + 2
    else:
        f.path(f"M{x} {t}Q{x + 16} {t} {x + 27} {y}Q{x + 16} {b} {x} {b}Q{x + 7} {y} {x} {t}Z", 1, 0, "l")
        x0 = x + 2.6; xe = x + 27
    for s in (-5, 5):
        if inv:
            f.circle(x0 - 2.2, y + s, 2.2, "w", .9)
        f.line(x - 14, y + s, x0 - (4.4 if inv else 0), y + s)
    if out:
        f.circle(xe + 2.2, y, 2.2, "w", .9); xe += 4.4
    f.line(xe, y, xe + 12, y)
    return xe + 12


# ---- 01A
f = Fig()
f.box(3, 8, 66, 22, "axioms\nassumed to be true", "g", 7); f.box(3, 36, 66, 22, "definitions\nfix the meaning", "g", 7)
f.box(88, 22, 46, 22, "lemma\nhelping result", "w", 7); f.box(150, 20, 46, 26, "theorem\nproved", "w", 7.5, 1.3); f.box(212, 22, 47, 22, "corollary\nfollows easily", "w", 7)
f.flow([(69, 19), (78, 19), (78, 33), (88, 33)]); f.poly([(69, 47), (78, 47), (78, 33)]); f.arrow(134, 33, 150, 33); f.arrow(196, 33, 212, 33)
f.box(88, 66, 46, 22, "conjecture\nnot yet proved", "w", 7, dash=1); f.flow([(134, 77), (173, 77), (173, 46)], dash=1); f.text(178, 72, "a proof makes it a theorem", 7, "s", ital=True)
f.arrow(88, 77, 69, 77, dash=1); f.box(3, 66, 66, 22, "false: one\ncounterexample", "w", 7); f.save("01A-01")

f = Fig()
cols = ("*P*", "*Q*", "*P* ∧ *Q*", "*P* ∨ *Q*", "*P* ⊕ *Q*", "*P* ⇒ *Q*", "*P* ⇔ *Q*")
def evaluate_01a_02(p: float, q: float):
    return p
def evaluate_01a_02_2(p: float, q: float):
    return q
def evaluate_01a_02_3(p: float, q: float):
    return p and q
def evaluate_01a_02_4(p: float, q: float):
    return p or q
def evaluate_01a_02_5(p: float, q: float):
    return p != q
def evaluate_01a_02_6(p: float, q: float):
    return (not p) or q
def evaluate_01a_02_7(p: float, q: float):
    return p == q
fn = (evaluate_01a_02, evaluate_01a_02_2, evaluate_01a_02_3, evaluate_01a_02_4, evaluate_01a_02_5, evaluate_01a_02_6, evaluate_01a_02_7)
names = ("", "", "and", "or", "exclusive or", "implies", "if and only if")
x = 10
for k, (c, g, nm) in enumerate(zip(cols, fn, names)):
    w = 24 if k < 2 else 38
    f.text(x + w / 2, 9, c, 8); f.text(x + w / 2, 88, nm, 7, ital=True)
    for i, (p, q) in enumerate(((True, True), (True, False), (False, True), (False, False))):
        v = g(p, q); f.box(x, 14 + 16 * i, w, 16, "T" if v else "F", ("gg" if k > 1 else "g") if v else "w", 7.5, .7)
    x += w + (5 if k == 1 else 0)
f.save("01A-02")

f = Fig()
for y, a, b, part, s in ((22, "and", "or", "nand", "¬(*P* ∧ *Q*)"), (67, "or", "and", "nor", "¬(*P* ∨ *Q*)")):
    xe = gate(f, 24, y, a, out=True); f.text(6, y - 2, "*P*", 7.5); f.text(6, y + 8.5, "*Q*", 7.5)
    f.text(84, y + 3, "=", 11); gate(f, 110, y, b, inv=True)
    f.rect(172, y - 20, 84, 36, "gg", .8); venn(f, 214, y - 2, 14, 7, part); f.text(199.5, y + .5, "*P*", 7.5); f.text(228.5, y + .5, "*Q*", 7.5)
f.text(38, 44, "NAND", 7); f.text(38, 89, "NOR", 7); f.text(124, 44, "inverted inputs", 7); f.text(124, 89, "inverted inputs", 7); f.text(214, 44, "gray: true", 7, ital=True); f.save("01A-03")

f = Fig()
for i, (nm, a, m, b) in enumerate((("direct", "assume *P*", "valid steps", "*Q* is true"), ("contrapositive", "assume ¬*Q*", "valid steps", "¬*P* is true"), ("contradiction", "assume *P* and ¬*Q*", "valid steps", "impossible"))):
    y = 6 + 30 * i
    f.text(3, y + 14, nm, 7.5, "s", bold=True); f.box(62, y, 70, 22, a, "w", 7.5); f.arrow(132, y + 11, 194, y + 11, 1); f.text(161, y + 7, m, 7, ital=True); f.box(194, y, 62, 22, b, "g" if i < 2 else "gg", 7.5)
f.save("01A-04")

f = Fig()
for k, (part, s, w) in enumerate((("or", "*A* ∪ *B*", "in *A* or in *B*"), ("and", "*A* ∩ *B*", "in both"), ("minus", "*A* ∖ *B*", "in *A*, not in *B*"))):
    cx = 34 + 64 * k; venn(f, cx, 34, 19, 10, part); f.text(cx - 17, 36.5, "*A*", 8); f.text(cx + 17, 36.5, "*B*", 8); f.text(cx, 70, s, 9); f.text(cx, 84, w, 7.2, ital=True)
f.rect(200, 12, 56, 44, "gg", .9); f.circle(228, 34, 15, "w"); f.text(228, 37, "*A*", 8); f.text(206, 21, "*U*", 8); f.text(228, 70, "*A*^c", 9); f.text(228, 84, "in *U*, not in *A*", 7.2, ital=True); f.save("01A-05")

f = Fig()
for k, (on, s, w) in enumerate(((range(8), "∀*x* : *P*(*x*)", "true for all"), ((1, 2, 6), "∃*x* : *P*(*x*)", "at least one"), ((5,), "∃!*x* : *P*(*x*)", "exactly one"), ((0, 1, 2, 3, 4, 6, 7), "¬∀*x* : *P*(*x*)", "one counterexample"))):
    x0 = 5 + 64.5 * k; f.rect(x0, 8, 58, 48, "w", .8, r=6)
    for i in range(8):
        px, py = x0 + 9 + 13.4 * (i % 4), 21 + 21 * (i // 4) + (3 if i % 2 else -2)
        f.circle(px, py, 4, "k" if i in on else "w", .9)
    f.text(x0 + 29, 71, s, 8.2); f.text(x0 + 29, 85, w, 7.2, ital=True)
f.save("01A-06")

f = Fig()
for x, y, w, h, s, ex, paper_x, fl in ((2, 3, 257, 87, "ℂ", "2 + 3*i*\n*i*", 234, "w"), (8, 9, 202, 75, "ℝ", "√2\nπ, *e*", 186, "l"), (14, 15, 148, 63, "ℚ", "½\n−0.75", 137, "w"), (20, 21, 92, 51, "ℤ", "−1\n−20", 91, "l"), (26, 27, 44, 39, "ℕ", "0, 1\n2, 3, …", 48, "w")):
    f.rect(x, y, w, h, fl, .9, r=8); f.text(paper_x, 40, s, 11); f.text(paper_x, 53, ex, 7.5)
f.save("01A-07")

f = Fig()
f.rect(24, 18, 58, 44, "g", 1); f.rect(82, 18, 36, 44, "h1", 1); f.text(53, 43, "*ab*", 9); f.text(100, 43, "*ac*", 9, bg=True); f.text(16, 43, "*a*", 9); f.text(53, 73, "*b*", 9); f.text(100, 73, "*c*", 9)
f.arrow(24, 10, 118, 10, .7, both=True, s=3.5); f.text(71, 13, "*b* + *c*", 8, bg=True); f.text(71, 88, "area counted two ways", 7.2, ital=True)
f.arrow(140, 56, 258, 56, .8)
def x_01a_08(v: float):
    return 146 + 17 * v
paper_x = x_01a_08
for v, s in ((1, "*a*"), (2.2, "*b*"), (4.2, "*a* + *c*"), (5.4, "")):
    f.dot(paper_x(v), 56, 2.2); f.text(paper_x(v), 69, s, 8)
for v in (1, 2.2):
    f.bend(paper_x(v), 52, paper_x(v + 1.6), 22, paper_x(v + 3.2), 52, .8)
f.text(paper_x(5.75), 44, "*b* + *c*", 8, "m"); f.text(paper_x(3.2), 24, "+ *c*", 8); f.text(199, 88, "a shift keeps the order", 7.2, ital=True); f.save("01A-08")

# ---- 01B
f = Fig()
def x_01b_01(v: float):
    return 62 + 34 * v
paper_x = x_01b_01
for y, lo, s, w in ((26, 2, "*P*", "*x* > 2"), (56, 0, "*Q*", "*x* > 0")):
    f.line(paper_x(-.8), y, paper_x(4.8), y, .6); f.arrow(paper_x(lo), y, paper_x(5), y, 3, s=8); f.circle(paper_x(lo), y, 3, "w", 1); f.text(6, y + 3, s + ":  " + w, 8, "s"); f.text(paper_x(lo) - 6, y - 5, str(lo), 7.5)
f.rect(paper_x(2), 12, paper_x(4.8) - paper_x(2), 56, None, .6, 1); f.text(paper_x(3.4), 45, "*P* true: *Q* must be true", 7.5) ; f.line(paper_x(1), 26, paper_x(1), 70, .6, 1); f.circle(paper_x(1), 26, 2.4, "w", .9); f.dot(paper_x(1), 56, 2.6)
f.text(paper_x(1), 80, "*x* = 1: *Q* is true but *P* is false", 7.5, "m"); f.text(paper_x(1), 90, "so the converse *Q* ⇒ *P* fails", 7.5, "m", ital=True); f.save("01B-01")

f = Fig()
for k, (own, s, w) in enumerate((((3, 1, 4, 0, 2), "∀*x* ∃*y* : *P*(*x*, *y*)", "every *x* has its own *y*"), ((3,) * 5, "∃*y* ∀*x* : *P*(*x*, *y*)", "one *y* serves every *x*"))):
    x0, y0, c = 32 + 130 * k, 8, 12
    if k:
        f.rect(x0, y0 + c * 1, 5 * c, c, "g", 0)
    for i in range(6):
        f.line(x0 + c * i, y0, x0 + c * i, y0 + 5 * c, .5); f.line(x0, y0 + c * i, x0 + 5 * c, y0 + c * i, .5)
    for i, j in enumerate(own):
        f.dot(x0 + c * (i + .5), y0 + c * (4.5 - j), 3)
    f.text(x0 - 8, y0 + 33, "*y*", 8); f.text(x0 + 70, y0 + 58, "*x*", 8); f.text(x0 + 30, 78, s, 8.2); f.text(x0 + 30, 90, w, 7.2, ital=True)
f.save("01B-02")

f = Fig()
venn(f, 58, 38, 26, 14, "and", "g"); f.text(33, 41, "8", 9); f.text(58, 41, "4", 9); f.text(83, 41, "5", 9); f.text(22, 12, "*A*: 12", 7.5); f.text(96, 12, "*B*: 9", 7.5); f.text(58, 80, "12 + 9 − 4 = 17 elements in *A* ∪ *B*", 7.5)
assert 8 + 4 + 5 == 12 + 9 - 4 == 17
P = {"∅": (200, 85), "{a}": (164, 61), "{b}": (200, 61), "{c}": (236, 61), "{a,b}": (164, 35), "{a,c}": (200, 35), "{b,c}": (236, 35), "{a,b,c}": (200, 10)}
sub = {k: set(k.strip("{}∅").replace(",", "")) for k in P}
assert len(P) == 2 ** 3
for a in P:
    for b in P:
        if sub[a] < sub[b] and len(sub[b]) == len(sub[a]) + 1:
            f.line(P[a][0], P[a][1] - 4, P[b][0], P[b][1] + 4, .6)
for s, (x, y) in P.items():
    f.text(x, y + 2.6, s.replace("a", "*a*").replace("b", "*b*").replace("c", "*c*"), 7.5, bg=True)
f.save("01B-03")

f = Fig()
for r in range(3):
    x = 12 + 40 * r; f.rect(x, 18, 32, 54, ("l", "g", "gg")[r], .9, r=8); f.text(x + 16, 12, f"[{r}]", 8.5, bold=True)
    for k in range(4):
        f.text(x + 16, 30 + 12 * k, str(r + 3 * k), 8)
f.text(68, 86, "equal remainder after division by 3", 7.2, ital=True)
D = {1: (188, 78), 2: (170, 57), 3: (210, 57), 4: (156, 34), 6: (194, 34), 12: (176, 11)}
for a, a_point in D.items():
    for b, b_point in D.items():
        if b > a and b % a == 0 and not any(a < c < b and c % a == 0 and b % c == 0 for c in D):
            f.line(*a_point, *b_point, .8)
for v, (x, y) in D.items():
    f.node(x, y, 7, str(v), "w", 7.5, .8)
f.text(258, 14, "order by\n“divides”", 7.2, "e", ital=True); f.text(258, 86, "4 and 6: no order", 7.2, "e", ital=True); f.save("01B-04")

f = Fig(WIDE)


def mapping(x: float, sets: Sequence[int], maps: Iterable[Iterable[tuple[int, int]]], title: str, note: str, gap: float =48, ys: Sequence[float] | None =None):
    """Sets are point counts; maps join them from left to right."""
    pos = list[tuple[float, list[float]]]()
    for k, m in enumerate(sets):
        cx = x + gap * k; yy = [50 + 15 * (i - (m - 1) / 2) for i in range(m)]; pos.append((cx, yy)); f.ellipse(cx, 50, 11, 30, ("l", "w", "l")[k % 3], .9)
        f.text(cx, 16, "*" + "ABC"[k] + "*", 8.5)
        for y in yy:
            f.dot(cx, y, 2.2)
    for k, m in enumerate(maps):
        for i, j in m:
            f.arrow(pos[k][0] + 3, pos[k][1][i], pos[k + 1][0] - 3, pos[k + 1][1][j], .9, s=4)
    mid = x + gap * (len(sets) - 1) / 2; f.text(mid, 94, title, 8, bold=True); f.text(mid, 106, note, 7.3, ital=True)
    return pos


mapping(30, (2, 3), [((0, 0), (0, 1), (1, 2))], "not a function", "one input, two outputs")
mapping(132, (2, 3), [((0, 0), (1, 2))], "injective (one-to-one)", "no output is hit twice")
mapping(240, (3, 2), [((0, 0), (1, 0), (2, 1))], "surjective (onto)", "every output is hit")
mapping(342, (3, 3), [((0, 1), (1, 0), (2, 2))], "bijective", "both: the inverse *f*^{−1} exists")
p = mapping(434, (3, 3, 3), [((0, 0), (1, 1), (2, 1)), ((0, 1), (1, 2), (2, 2))], "composition *g* ∘ *f*", "first *f*, then *g*", 44)
f.text(456, 28, "*f*", 8.5); f.text(500, 28, "*g*", 8.5)
f.save("01B-05")

f = Fig()
def x_01b_06(v: float):
    return 66 + 92 * v
paper_x = x_01b_06
for y, cl, s in ((28, False, "*A* = (0, 1)"), (66, True, "*B* = [0, 1]")):
    f.line(8, y, 254, y, .6); f.line(paper_x(0), y, paper_x(1), y, 3.4); f.rect(8, y - 4, paper_x(0) - 8, 8, "h1", 0); f.rect(paper_x(1), y - 4, 254 - paper_x(1), 8, "h1", 0)
    for v in (0, 1):
        f.circle(paper_x(v), y, 3.2, "k" if cl else "w", 1.1)
    f.text(paper_x(.5), y - 8, s, 8)
f.text(35, 13, "lower bounds", 7.5); f.text(208, 13, "upper bounds", 7.5); f.text(paper_x(0), 44, "inf *A* = 0", 7.8); f.text(paper_x(1), 44, "sup *A* = 1", 7.8); f.text(paper_x(.5), 44, "neither is in *A*", 7.2, ital=True)
f.text(paper_x(0), 82, "min *B* = 0", 7.8); f.text(paper_x(1), 82, "max *B* = 1", 7.8); f.text(paper_x(.5), 82, "both are in *B*", 7.2, ital=True); f.save("01B-06")

f = Fig()
f.line(6, 66, 132, 66, 1)
for k, th in enumerate((52, 40, 27, 13, 0, 0)):
    x, h, w = 22 + 19 * k, 40, 5; a = th * pi / 180; u, v = (sin(a), -cos(a)), (cos(a), sin(a))
    q = [(x, 0), (x + h * u[0], h * u[1]), (x + h * u[0] - w * v[0], h * u[1] - w * v[1]), (x - w * v[0], -w * v[1])]
    dy = 66 - max(p[1] for p in q); f.poly([(p[0], p[1] + dy) for p in q], .9, 0, "g", True)
    f.text(x - 2, 76, ("0", "1", "2", "3", "*n*", "*n*+1")[k], 7.2)
f.arrow(4, 30, 22, 40, 1.3); f.text(10, 24, "start", 7.5); f.text(68, 88, "each case tips the next", 7.2, ital=True)
c, x0, y0 = 12, 168, 14
for i in range(4):
    for j in range(5):
        f.rect(x0 + c * j, y0 + c * i, c, c, "gg" if j <= i else "w", .7)
f.text(x0 - 7, y0 + 27, "*n*", 8.5); f.text(x0 + 30, y0 - 4, "*n* + 1", 8.5); f.text(x0 + 30, 76, "gray = half of *n*(*n* + 1)", 7.5); f.text(x0 + 30, 87, "here 1 + 2 + 3 + 4 = 10", 7.5)
assert sum(range(5)) == 4 * 5 // 2
f.save("01B-07")
