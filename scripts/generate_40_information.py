"""Draw the discrete-mathematics and information figures of sheets 40A and 40B; all numbers are computed."""

from __future__ import annotations

from heapq import heapify, heappop, heappush
from itertools import combinations, combinations_with_replacement, permutations, product
from math import cos, erfc, gcd, log2, log10, pi, sin, sqrt

from figkit import Fig, Point


def gate(f: Fig, kind: str, x: float, y: float, h: float =20):
    """AND or XOR symbol with its input side at x; returns the output point."""
    r = h / 2
    if kind == "and":
        f.path(f"M{x} {y - r}H{x + r}A{r} {r} 0 0 1 {x + r} {y + r}H{x}Z", 1.1, 0, "w"); return x + 2 * r, y
    f.path(f"M{x} {y - r}Q{x + r * .55} {y} {x} {y + r}Q{x + r * 1.5} {y + r} {x + 2.3 * r} {y}Q{x + r * 1.5} {y - r} {x} {y - r}Z", 1.1, 0, "w")
    f.path(f"M{x - 4} {y - r}Q{x - 4 + r * .55} {y} {x - 4} {y + r}", 1.1); return x + 2.3 * r, y


# ---- 40A
f = Fig()
f.text(20, 9, "*a* in?", 7.5); f.text(20, 31, "*b* in?", 7.5); f.text(20, 54, "*c* in?", 7.5)
def X(lev: float, i: float):
    return 48 + 200 * (i + .5) / 2 ** lev
for lev in range(3):
    for i in range(2 ** lev):
        for d in (0, 1):
            x, y, x2, y2 = X(lev, i), 6 + 22 * lev, X(lev + 1, 2 * i + d), 28 + 22 * lev
            f.line(x, y, x2, y2, .8); f.text((x + x2) / 2 + (6 if d else -6), (y + y2) / 2 + (1 if lev < 2 else 2), "1" if d == 1 else "0", 7)
        f.dot(X(lev, i), 6 + 22 * lev, 2)
for i in range(8):
    s = f"{i:03b}"; f.text(X(3, i), 80, s, 7.5); f.text(X(3, i), 91, "∅" if i == 0 else "{" + ",".join(c for c, b in zip("abc", s) if b == "1") + "}", 7.2, ital=True)
f.save("40A-01")

f = Fig()
S = "abc"
L = [["".join(p) for p in product(S, repeat=2)], ["".join(p) for p in permutations(S, 2)], ["".join(p) for p in combinations_with_replacement(S, 2)], ["".join(p) for p in combinations(S, 2)]]
assert [len(v) for v in L] == [9, 6, 6, 3]
f.text(96, 9, "with repetition", 7.5, bold=True); f.text(206, 9, "without repetition", 7.5, bold=True); f.text(8, 34, "order\ncounts", 7.5, "s", bold=True); f.text(8, 70, "order\nignored", 7.5, "s", bold=True)
for k, (words, form) in enumerate(zip(L, ("*n^k* = 9", "*P*(*n*, *k*) = 6", "*C*(*n* + *k* − 1, *k*) = 6", "*C*(*n*, *k*) = 3"))):
    x, y = 96 + 110 * (k % 2), 14 + 39 * (k // 2); f.rect(x - 54, y, 108, 37, "l" if k in (0, 3) else "w", .8); f.text(x, y + 11, form, 8)
    half = 5 if len(words) > 6 else len(words); f.text(x, y + 22, "  ".join(words[:half]), 7.5, ital=True); f.text(x, y + 32, "  ".join(words[half:]) if len(words) > 6 else ("∗∗| |   ∗|∗|   …   | |∗∗" if k == 2 else ""), 7.5, ital=k != 2)
f.save("40A-02")

f = Fig()
def n_(*d: float):
    return sum(all(v % q == 0 for q in d) for v in range(1, 101))
only: dict[tuple[int, ...], int] = {}
for v in range(1, 101):
    t = tuple(q for q in (2, 3, 5) if v % q == 0); only[t] = only.get(t, 0) + 1
assert n_(2) + n_(3) + n_(5) == 103 and n_(2, 3) + n_(2, 5) + n_(3, 5) == 32 and n_(30) == 3 and 100 - only[()] == 74
for (x, y) in ((52, 33), (84, 33), (68, 59)):
    f.circle(x, y, 26, None, 1)
for t, x, y in (((2,), 40, 28), ((3,), 96, 28), ((5,), 68, 76), ((2, 3), 68, 23), ((2, 5), 50, 52), ((3, 5), 86, 52), ((2, 3, 5), 68, 43)):
    f.text(x, y + 2.5, str(only[t]), 8, bold=t == (2, 3, 5))
f.text(20, 14, "by 2", 7.5, "e"); f.text(116, 14, "by 3", 7.5, "s"); f.text(98, 78, "by 5", 7.5, "s")
for k, s in enumerate(("50 + 33 + 20 = 103", "− (16 + 10 + 6) = −32", "+ 3", "= 74 numbers")):
    f.text(152, 24 + 15 * k, s, 8, "s", bold=k == 3)
f.line(150, 58.5, 240, 58.5, .7); f.save("40A-03")

f = Fig()
P = [(24, 26), (76, 12), (128, 26), (24, 72), (76, 56), (128, 76), (178, 46)]
E = [(0, 1), (1, 2), (0, 3), (0, 4), (1, 4), (3, 4), (4, 5), (2, 5), (2, 6)]; tree = {(0, 1), (1, 2), (0, 3), (1, 4), (4, 5), (2, 6)}
deg = [sum(v in e for e in E) for v in range(7)]; assert sum(deg) == 2 * len(E) and len(tree) == 6
seen = {0}
while True:
    new = {b for a, b in tree if a in seen} | {a for a, b in tree if b in seen}
    if new <= seen: break
    seen |= new
assert len(seen) == 7
for e in E:
    f.line(*P[e[0]], *P[e[1]], 2 if e in tree else .8, 0 if e in tree else 1)
for v, (x, y) in enumerate(P):
    f.node(x, y, 8, str(deg[v]), "w", 8, bold=True)
f.text(206, 22, "9 edges", 7.5, "s"); f.text(206, 34, "degrees: 18", 7.5, "s"); f.text(206, 62, "tree: 7 vertices,\n6 edges", 7.5, "s"); f.save("40A-04")

f = Fig()
A = [[0, 1, 1, 0], [0, 0, 1, 1], [0, 0, 0, 1], [1, 0, 0, 0]]
A2 = [[sum(A[i][k] * A[k][j] for k in range(4)) for j in range(4)] for i in range(4)]; assert A2[0][3] == 2
Q = [(18, 45), (58, 16), (58, 74), (98, 45)]
for i in range(4):
    for j in range(4):
        if A[i][j] and (i, j) != (3, 0):
            (x, y), (x_, y_) = Q[i], Q[j]; d_value = sqrt((x_ - x) ** 2 + (y_ - y) ** 2); u, v = (x_ - x) / d_value, (y_ - y) / d_value; f.arrow(x + 8 * u, y + 8 * v, x_ - 8.5 * u, y_ - 8.5 * v, 1.6 if (i, j) in ((0, 1), (0, 2), (1, 3), (2, 3)) else .9)
f.bend(92, 51, 60, 48, 26.5, 47, .9)
for k, (x, y) in enumerate(Q):
    f.node(x, y, 8, str(k + 1), "gg" if k in (0, 3) else "w", 8, bold=True)
for m, (m_value, x0, s) in enumerate(((A, 134, "*A*"), (A2, 202, "*A*²"))):
    f.text(x0 + 22, 12, s, 9)
    for i in range(4):
        for j in range(4):
            if m and (i, j) == (0, 3): f.circle(x0 + 5 + 11.5 * j, 28.5 + 14 * i, 6.5, "gg", .8)
            f.text(x0 + 5 + 11.5 * j, 31 + 14 * i, str(m_value[i][j]), 8, bold=bool(m and (i, j) == (0, 3)))
    f.poly([(x0 - 1, 20), (x0 - 5, 20), (x0 - 5, 78), (x0 - 1, 78)], .8); f.poly([(x0 + 45, 20), (x0 + 49, 20), (x0 + 49, 78), (x0 + 45, 78)], .8)
f.text(191, 90, "row = from, column = to", 7.5, ital=True); f.save("40A-05")

f = Fig()
cx, cy, R = 62, 46, 27
f.circle(cx, cy, R, None, 1)
for k in range(8):
    t = pi / 2 - k * pi / 4; f.line(cx + (R - 3) * cos(t), cy - (R - 3) * sin(t), cx + (R + 3) * cos(t), cy - (R + 3) * sin(t), 1); f.text(cx + (R + 9.5) * cos(t), cy - (R + 9.5) * sin(t) + 2.5, str(k), 8, bold=k == 3)
f.arrow(cx, cy, cx + 20 * cos(-pi / 4), cy + 20 * sin(pi / 4), 1.3); f.arc(cx, cy, 13, 90, -36, .8, arrow=True)
f.text(130, 22, "3 ≡ 11 ≡ 19 ≡ −5  (mod 8)", 8, "s", bold=True); f.text(130, 38, "6 + 5 = 11 ≡ 3", 8, "s"); f.text(130, 52, "7 · 5 = 35 ≡ 3", 8, "s"); f.text(130, 66, "−5 = −1 · 8 + 3", 8, "s"); f.text(130, 82, "8-bit counter: 250 + 10 ≡ 4", 8, "s")
assert all(v % 8 == 3 for v in (3, 11, 19, -5, 35)) and (250 + 10) % 256 == 4; f.save("40A-06")

f = Fig()
a, b = 34, 20; k = 2.35; x, y, w, h = 10, 6, a, b; steps = list[tuple[int, int, int, int]](); col = ("g", "w", "gg", "k"); lev = 0
f.rect(10, 6, 34 * k, 20 * k, None, 1); f.text(10 + 17 * k, 64, "34", 7.5); f.text(96, 6 + 10 * k + 2.5, "20", 7.5)
while w and h:
    q, r = divmod(max(w, h), min(w, h)); s = min(w, h); steps.append((max(w, h), q, s, r))
    for _ in range(q):
        f.rect(x, y, s * k, s * k, col[lev % 4], .8)
        if s >= 6: f.text(x + s * k / 2, y + s * k / 2 + 3, str(s), 8)
        if w >= h: x += s * k; w -= s
        else: y += s * k; h -= s
    lev += 1
assert steps[-1][2] == gcd(34, 20) == 2
for j, (p, q, s, r) in enumerate(steps):
    f.text(126, 16 + 13 * j, f"{p} = {q} · {s} + {r}", 8, "s")
f.text(204, 55, "→ gcd = 2", 8, "s", bold=True); f.text(126, 73, "backwards: 3 · 34 − 5 · 20 = 2", 7.5, "s"); f.text(126, 87, "inverse: 3 · 3 = 9 ≡ 1 (mod 8)", 7.5, "s"); assert 3 * 34 - 5 * 20 == 2
f.save("40A-07")

f = Fig()
x0, y0, w, h = 72, 22, 25, 17
f.text(x0 + 2.5 * w, 8, "remainder modulo 5", 7.5); f.text(20, y0 + 1.5 * h + 2, "remainder\nmodulo 3", 7.5, "m")
for j in range(5): f.text(x0 + w * (j + .5), 18, str(j), 7.5, bold=True)
for i in range(3): f.text(x0 - 7, y0 + h * (i + .5) + 2.6, str(i), 7.5, bold=True)
for v in range(15):
    f.box(x0 + w * (v % 5), y0 + h * (v % 3), w, h, str(v), "gg" if v == 8 else "w", 8, .7, bold=v == 8)
f.text(231, 40, "0, 1, 2, …\nrun diagonally\nand wrap round", 7.5); f.text(131, 88, "*x* = 2·5·2 + 3·3·2 = 38 ≡ 8 (mod 15)", 8); assert (2 * 5 * 2 + 3 * 3 * 2) % 15 == 8 and 5 * 2 % 3 == 1 and 3 * 2 % 5 == 1
f.save("40A-08")

# ---- 40B
f = Fig()
f.text(8, 21, "*A*", 9, "s"); f.text(8, 33, "*B*", 9, "s"); f.line(18, 18, 56, 18); f.line(18, 30, 56, 30); ox, oy = gate(f, "xor", 56, 24, 22); f.line(56, 18, 59, 18); f.line(56, 30, 59, 30); f.line(ox, oy, 112, 24); f.text(116, 27, "sum", 8, "s")
f.dot(30, 18); f.dot(40, 30); f.poly([(30, 18), (30, 72), (54, 72)]); f.poly([(40, 30), (40, 60), (54, 60)]); ox, oy = gate(f, "and", 54, 66, 22); f.line(ox, oy, 112, 66); f.text(116, 69, "carry", 8, "s"); f.text(66, 45, "XOR", 7.5); f.text(66, 88, "AND", 7.5)
for x, s in zip((166, 184, 212, 240), ("*A*", "*B*", "sum", "carry")):
    f.text(x, 14, s, 8, bold=True)
f.line(156, 19, 254, 19, .9); f.line(196, 6, 196, 84, .7)
for k, (p, q) in enumerate(product((0, 1), repeat=2)):
    for x, v in zip((166, 184, 212, 240), (p, q, p ^ q, p & q)):
        f.text(x, 33 + 15 * k, str(v), 8.5, bold=bool(v and x > 200))
f.text(212, 91, "1 + 1 = binary 10", 7.5, ital=True); f.save("40B-01")

f = Fig()
bits = "10110110"; u = int(bits, 2); s = u - 256; assert (u, s, f"{u:X}") == (182, -74, "B6") and sum(int(c) * v for c, v in zip(bits, (-128, 64, 32, 16, 8, 4, 2, 1))) == s
for i, c in enumerate(bits):
    x = 60 + 23.5 * i; f.box(x, 22, 23.5, 16, c, "gg" if c == "1" else "w", 9.5, bold=c == "1"); f.text(x + 11.7, 48, str(2 ** (7 - i)), 7.5); f.text(x + 11.7, 59, ("−" if i == 0 else "") + str(2 ** (7 - i)), 7.5, bold=i == 0)
f.text(54, 48, "unsigned", 7.5, "e"); f.text(54, 59, "signed", 7.5, "e")
for i, c in enumerate("B6"):
    x = 60 + 94 * i; f.poly([(x + 2, 19), (x + 2, 15), (x + 92, 15), (x + 92, 19)], .8); f.text(x + 47, 11, "hex " + c, 8)
f.text(154, 75, "unsigned: 128 + 32 + 16 + 4 + 2 = 182", 7.8); f.text(154, 87, "signed: −128 + 32 + 16 + 4 + 2 = −74", 7.8); f.save("40B-02")

def H(*p: float):
    return -sum(q * log2(q) for q in p if q > 0)
f = Fig()
a = f.axes(34, 9, 110, 63, (0, 1), (0, 1.08), "probability *p* of heads", "*H*  [bit]", (0, .5, 1), (0, .5, 1))
a.curve(lambda p: H(p, 1 - p)); a.dots([(.5, 1), (.9, H(.9, .1))], 2.2); a.vline(.5, 2)
f.text(160, 14, "example", 7.5, "s", bold=True); f.text(256, 14, "*H*  [bit]", 7.5, "e", bold=True); f.line(158, 18, 258, 18, .8)
for k, (nme, v) in enumerate((("fair coin", H(.5, .5)), ("coin 90 : 10", H(.9, .1)), ("die", log2(6)), ("DNA letter", 2.0), ("byte, random", 8.0))):
    f.text(160, 29 + 12.5 * k, nme, 7.5, "s"); f.text(256, 29 + 12.5 * k, f"{v:.2f}", 7.5, "e"); f.line(158, 33 + 12.5 * k, 258, 33 + 12.5 * k, .3)
f.save("40B-03")

f = Fig()
hx, hy, hxy = 1.0, 1.0, 1 + H(.9, .1); I = hx + hy - hxy; K = 146; x0 = 26; assert abs(I - .531) < .001
for x in (x0 + K * (hxy - 1), x0 + K):
    f.line(x, 26, x, 74, .8, 1)
f.rect(x0, 8, K * hxy, 16, "w"); f.text(x0 + K * hxy / 2, 18.7, f"both together: *H*(*X*, *Y*) = {hxy:.2f} bit", 7.5)
f.rect(x0, 30, K, 16, "g"); f.text(x0 + K / 2, 40.7, "sent: *H*(*X*) = 1 bit", 7.5); f.rect(x0 + K * (hxy - 1), 52, K, 16, "g"); f.text(x0 + K * (hxy - 1) + K / 2, 62.7, "received: *H*(*Y*) = 1 bit", 7.5)
f.rect(x0 + K * (hxy - 1), 74, K * I, 16, "gg"); f.text(x0 + K * (hxy - 1) + K * I / 2, 84.7, f"*I* = {I:.2f} bit", 7.8, bold=True)
f.text(x0 + K * (hxy - 1) / 2, 84, "*H*(*X*|*Y*)", 7.5); f.arrow(x0, 74, x0 + K * (hxy - 1), 74, .7, both=True, s=3.5); f.text(x0 + K + K * (hxy - 1) / 2, 84, "*H*(*Y*|*X*)", 7.5); f.arrow(x0 + K, 74, x0 + K * hxy, 74, .7, both=True, s=3.5)
f.save("40B-04")

f = Fig()
pr = {"A": .45, "B": .25, "C": .15, "D": .10, "E": .05}
q = [(p, i, s) for i, (s, p) in enumerate(pr.items())]; heapify(q); cnt = 9; code = {s: "" for s in pr}; merges = list[float]()
while len(q) > 1:
    p0, _, s0 = heappop(q); p1, _, s1 = heappop(q)
    for c in s0: code[c] = "1" + code[c]
    for c in s1: code[c] = "0" + code[c]
    merges.append(round(p0 + p1, 2)); heappush(q, (p0 + p1, cnt, s1 + s0)); cnt += 1
lb = sum(pr[c] * len(code[c]) for c in pr); assert abs(lb - 2) < 1e-9 and round(H(*pr.values()), 2) == 1.98 and sum(2 ** -len(v) for v in code.values()) == 1
pos: dict[str, Point] = {}
inner = sorted({v[:m] for v in code.values() for m in range(len(v))}, key=len)
for m, node in enumerate(inner):
    pos[node] = (216 - 23 * m, 9 + 18 * m)
for c, v in code.items():
    par = pos[v[:-1]]; d = -1 if v[-1] == "0" else 1; pos[v] = (par[0] + 23 * d, par[1] + 18)
for v, (x, y) in pos.items():
    if v:
        x_, y_ = pos[v[:-1]]; f.line(x_, y_, x, y, .9); f.text((x + x_) / 2 + (7 if v[-1] == "1" else -7), (y + y_) / 2 + 0, v[-1], 7)
for m, node in enumerate(inner):
    lab = sum(p for c, p in pr.items() if code[c].startswith(node)); x, y = pos[node]; f.box(x - 10, y - 6, 20, 12, f"{lab:.2f}", "w", 7, .8)
for c, v in code.items():
    x, y = pos[v]; f.box(x - 10, y - 6, 20, 12, c, "gg", 8, .8, bold=True)
f.text(10, 12, "symbol", 7.5, "s", bold=True); f.text(56, 12, "*p_i*", 7.5, bold=True); f.text(84, 12, "code", 7.5, bold=True); f.line(8, 16, 98, 16, .8)
for k, (c, p) in enumerate(pr.items()):
    f.text(20, 27 + 13 * k, c, 7.8, bold=True); f.text(56, 27 + 13 * k, f"{p:.2f}", 7.8); f.text(84, 27 + 13 * k, code[c], 7.8)
f.save("40B-05")

f = Fig()
def c3(s: str) -> Point:
    return (64 + 46 * (int(s[0]) - .5) + 24 * (int(s[1]) - .5), 48 - 44 * (int(s[2]) - .5) - 17 * (int(s[1]) - .5))
W = [f"{i:03b}" for i in range(8)]
def dH(a: str, b: str):
    return sum(x != y for x, y in zip(a, b))
for word in W:
    for other_word in W:
        if word < other_word and dH(word, other_word) == 1: f.line(*c3(word), *c3(other_word), .8, 0)
for word in W:
    x, y = c3(word); near = min(("000", "111"), key=lambda c: dH(word, c)); f.circle(x, y, 5.5 if word in ("000", "111") else 4, "k" if word == "111" else ("gg" if near == "111" else "w"), 1.8 if word == "000" else .9); f.text(x + (-8 if word[0] == "0" else 8), y + 2.5, word, 7.5, "e" if word[0] == "0" else "s", bold=word in ("000", "111"), bg=False)
f.text(138, 22, "sent 000, received 010:", 7.8, "s"); f.text(138, 34, "distance 1 to 000", 7.8, "s"); f.text(138, 46, "distance 2 to 111", 7.8, "s"); f.text(138, 58, "→ decide for 000", 7.8, "s", bold=True); f.text(138, 78, "white: read as 000\ngray: read as 111", 7.5, "s", ital=True); f.save("40B-06")

f = Fig()
C3 = [(54, 32), (92, 32), (73, 62)]
f.circle(*C3[0], 26, None, 1.1); f.circle(*C3[1], 26, None, 1.1); f.circle(*C3[2], 26, None, 1.1)
d_value = {"d1": (73, 21, 1), "d2": (52, 50, 0), "d3": (94, 50, 1), "d4": (73, 42, 1)}      # received word with d2 flipped
sent = {"d1": 1, "d2": 1, "d3": 1, "d4": 1}
par = [sent["d1"] ^ sent["d2"] ^ sent["d4"], sent["d1"] ^ sent["d3"] ^ sent["d4"], sent["d2"] ^ sent["d3"] ^ sent["d4"]]
grp = (("d1", "d2", "d4"), ("d1", "d3", "d4"), ("d2", "d3", "d4")); chk = [(par[k] + sum(d_value[d][2] for d in g)) % 2 for k, g in enumerate(grp)]; assert chk == [1, 0, 1]
for d, (x, y, v) in d_value.items():
    if d == "d2": f.circle(x, y, 7, "gg", .9)
    f.text(x, y + 2.8, str(v), 9, bold=True)
for (x, y), v in zip(((40, 27), (106, 27), (73, 77)), par):
    f.text(x, y + 2.8, str(v), 9)
f.text(6, 12, "check 1", 7.5, "s"); f.text(116, 12, "check 2", 7.5, "s"); f.text(100, 80, "check 3", 7.5, "s"); f.text(24, 72, "*d*_2 wrong", 7.5, bold=True); f.arrow(32, 65, 45, 55, .8)
for k, s in enumerate((f"circle 1: 0 + 1 + 1 + {par[0]:d}: odd", f"circle 2: 1 + 1 + 1 + {par[1]:d}: even", f"circle 3: 0 + 1 + 1 + {par[2]:d}: odd")):
    f.text(158, 26 + 14 * k, s, 7.8, "s")
f.text(158, 74, "only *d*_2 lies in 1 and 3\nbut not in 2 → flip it", 7.8, "s", bold=True); f.save("40B-07")

f = Fig()
a = f.graph((-5, 40), (0, 10), "signal-to-noise ratio *S*/*N*  [dB]", "bit/s per Hz", (0, 10, 20, 30), (0, 2, 4, 6, 8, 10))
def cap(d: float):
    return log2(1 + 10 ** (d / 10))
a.curve(cap)
def Qf(x: float):
    return erfc(x / sqrt(2)) / 2
for m, s in ((2, "QPSK"), (4, "16-QAM"), (6, "64-QAM"), (8, "256-QAM")):
    m_value = 2 ** m; lo, hi = 0.0, 45.0
    for _ in range(60):
        md = (lo + hi) / 2; ber = 4 / m * (1 - 1 / sqrt(m_value)) * Qf(sqrt(3 * 10 ** (md / 10) / (m_value - 1)))
        lo, hi = (md, hi) if ber > 1e-5 else (lo, md)
    a.dots([(lo, m)], 2.2); a.text(lo + 1, m - .95, s, "s", 7.5); gap = lo - 10 * log10(2 ** m - 1)
    if m == 4: f.arrow(a.X(lo) - 3, a.Y(4), a.X(10 * log10(15)) + 2, a.Y(4), .8, both=True, s=4); a.text(15.8, 2.9, f"{gap:.0f} dB", "m", 7.5); assert 7 < gap < 9
a.text(6, 6.6, "Shannon limit:\nnothing above the curve", "m", 7.5); f.save("40B-08")
print("40A, 40B written", code)
