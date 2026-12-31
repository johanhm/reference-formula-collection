"""Draw the algorithm figures of sheets 39A and 39B; every example is computed by running the algorithm."""

from __future__ import annotations

from collections.abc import Callable, Iterable, Mapping
from heapq import heappop, heappush
from math import log2

from figkit import WIDE, Fig, Fill, Point


def cells(f: Fig, x: float, y: float, vals: Iterable[object], w: float =14, h: float =13, fills: Mapping[int, Fill] | None =None, size: float =7.5, lw: float =.8):
    """Row of array cells."""
    for i, v in enumerate(vals):
        f.box(x + i * w, y, w, h, "" if v is None else str(v), (fills or {}).get(i, "w"), size, lw)
    return f


# ---- 39A
f = Fig(WIDE)
a = f.axes(40, 8, 190, 78, (1, 1000), (1, 1e6), "input size *n*", "steps", ((1, "1"), (10, "10"), (100, "100"), (1000, "1000")), ((1, "1"), (100, "10²"), (1e4, "10^4"), (1e6, "10^6")), logx=True, logy=True)
growth_curves: tuple[tuple[Callable[[float], float], float, float], ...] = (
    (lambda n: log2(n), 1000, 2),
    (lambda n: n, 1000, 1),
    (lambda n: n * log2(n), 1000, 2),
    (lambda n: n * n, 1000, 1),
    (lambda n: n ** 3, 100, 1),
    (lambda n: 2 ** n, log2(1e6), 1),
)
for fn, hi, lo in growth_curves:
    a.curve(fn, lo, hi, 1.2)
a.text(300, 2.6, "log *n*", "m", 7.5); a.text(500, 190, "*n*", "m", 7.5); a.text(560, 1.2e3, "*n* log *n*", "m", 7); a.text(330, 2.2e5, "*n*²", "e", 7.5); a.text(94, 1.9e5, "*n*³", "s", 7.5); a.text(12.6, 1.2e5, "2*^n*", "e", 7.5)
paper_x = (276, 338, 390, 442, 500)
for x, s in zip(paper_x, ("class", "*n* = 10", "10³", "10^6", "10^9")):
    f.text(x, 13, s, 7.5, bold=True)
f.line(250, 17, 532, 17, .8)
def years(n: float):
    return 1e9 * n / 3.156e16
assert round(1e18 / 1e9 / 3.156e7) == 32 and round(1e12 / 1e9 / 60) == 17 and abs(log2(1e9) - 30) < .2
for k, row in enumerate((("log_2 *n*", "3 ns", "10 ns", "20 ns", "30 ns"), ("*n*", "10 ns", "1 µs", "1 ms", "1 s"), ("*n* log_2 *n*", "33 ns", "10 µs", "20 ms", "30 s"), ("*n*²", "0.1 µs", "1 ms", "17 min", "32 years"), ("*n*³", "1 µs", "1 s", "32 years", "hopeless"), ("2*^n*", "1 µs", "hopeless", "hopeless", "hopeless"))):
    y = 28 + 13.2 * k
    for x, s in zip(paper_x, row):
        f.text(x, y, s, 7.5)
    f.line(250, y + 4, 532, y + 4, .3)
f.save("39A-01")

f = Fig()
a = f.graph((0, 20), (0, 420), "input size *n*", "steps", (0, 5, 10, 15, 20), (0, 200, 400), grid=False)
def g(n: float):
    return n * n / 2 + 3 * n + 8
f.rect(a.X(8), a.y, a.X(20) - a.X(8), a.h, "l", 0); a.curve(lambda n: n * n, dash=1); a.curve(lambda n: n * n / 2, dash=2); a.curve(g, w=1.5); a.vline(8, 0, .7); a.dots([(8, 64)], 2.2); assert g(8) == 64 and all(g(n) <= n * n for n in range(8, 400))
a.text(16.4, 330, "*C g* = *n*²  (*C* = 1)", "e", 7.5); a.text(12.3, 40, "lower bound *n*²/2 (dotted)", "s", 7.5); a.text(18.4, 187, "*f*", "m", 8); a.text(7.7, 380, "*n*_0 = 8", "e", 7.5)
f.save("39A-02")

f = Fig()
A, key = [2, 3, 5, 7, 8, 11, 13, 16, 18, 21, 23, 27, 30, 34, 38, 41], 23
assert A == sorted(A)
l, r, y = 0, 16, 10
cells(f, 19, y, A, 14, 14, {10: "gg"}); y = 30; step = 0
while l < r:
    m = l + (r - l) // 2; step += 1
    f.line(19 + 14 * l + 1, y + 4, 19 + 14 * r - 1, y + 4, 2); f.dot(19 + 14 * m + 7, y + 4, 3.2)
    f.text(19 + 14 * m + 7, y + 14.5, f"{A[m]:d} {'<' if A[m] < key else '≥'} 23", 7)
    f.text(12, y + 6.5, str(step), 7.5, "e", bold=True)
    l, r = (m + 1, r) if A[m] < key else (l, m); y += 15.3
assert A[l] == key
assert step == 4
f.save("39A-03")

f = Fig()
d_value = [5, 2, 8, 1, 9, 3, 7, 4]; run = 1; y = 6; rows = [d_value]
while run < 8:
    d_value = [v for i in range(0, 8, 2 * run) for v in sorted(d_value[i:i + 2 * run])]; rows.append(d_value); run *= 2
for k, row in enumerate(rows):
    run = 2 ** k; gap = 6
    for i, v in enumerate(row):
        x = 62 + 17 * i + gap * (i // run) - gap * (8 / run - 1) / 2; f.box(x, y, 17, 13, str(v), "g" if k == 3 else "w", 7.5, .8)
    f.text(8, y + 9, ("input", "runs of 2", "runs of 4", "sorted")[k], 7.5, "s")
    if k < 3:
        for i in range(0, 8, 2 * run):
            c = [62 + 17 * j + gap * (j // run) - gap * (8 / run - 1) / 2 for j in (i, i + run)]
            for q in c:
                f.arrow(q + 8.5 * run, y + 13, 62 + 17 * (i + run) + gap * (i // (2 * run)) - gap * (4 / run - 1) / 2, y + 24, .6, s=3)
    y += 24
f.text(240, 48, "log_2 8 = 3\nlevels", 7.5); f.save("39A-04")

f = Fig()
for x, s in ((40, "structure"), (124, "find by index"), (180, "search key"), (232, "insert")):
    f.text(x, 10, s, 7.5, bold=True)
f.line(4, 14, 258, 14, .8)
for k, (name, *row) in enumerate((("array", "1", "*n*", "*n*"), ("linked list", "*n*", "*n*", "1 (place known)"), ("balanced tree", "log *n*", "log *n*", "log *n*"), ("hash table", "—", "1 on average", "1 on average"))):
    y = 24 + 18.6 * k
    f.text(46, y + 2, name, 7.5, "s")
    for x, s in zip((124, 180, 232), row):
        f.text(x, y + 2, s, 7.5)
    f.line(4, y + 9, 258, y + 9, .3)
    if k == 0:
        cells(f, 8, y - 5, [None] * 4, 8, 9)
    elif k == 1:
        for j in range(3):
            f.rect(6 + 13 * j, y - 4, 7, 7, "w", .8)
            if j < 2: f.arrow(13 + 13 * j, y - .5, 19 + 13 * j, y - .5, .7, s=3)
    elif k == 2:
        for p, q in (((24, -6), (15, 0)), ((24, -6), (33, 0)), ((15, 0), (10, 6)), ((15, 0), (20, 6)), ((33, 0), (28, 6)), ((33, 0), (38, 6))):
            f.line(p[0], y + p[1] * .9, q[0], y + q[1] * .9, .6)
        for q in ((24, -6), (15, 0), (33, 0), (10, 6), (20, 6), (28, 6), (38, 6)):
            f.dot(q[0], y + q[1] * .9, 1.7)
    else:
        for j in range(3):
            f.rect(9, y - 6 + 4.6 * j, 7, 4.6, "w", .7)
        f.arrow(16, y - 3.7, 23, y - 3.7, .6, s=3); f.rect(23, y - 6, 6, 4.6, "g", .7); f.arrow(16, y + 5.5, 23, y + 5.5, .6, s=3); f.rect(23, y + 3.2, 6, 4.6, "g", .7); f.arrow(29, y + 5.5, 34, y + 5.5, .6, s=3); f.rect(34, y + 3.2, 6, 4.6, "g", .7)
f.save("39A-05")

f = Fig()
P = {"a": (60, 12), "b": (28, 38), "c": (60, 38), "d": (92, 38), "e": (14, 70), "f": (44, 70), "g": (76, 70), "h": (106, 70)}
N = {"a": "bcd", "b": "aef", "c": "ag", "d": "ah", "e": "b", "f": "bg", "g": "cfh", "h": "dg"}
assert all(u in N[v] for u in N for v in N[u])


def bfs(s: str):
    out, tree, q = [s], list[tuple[str, str]](), [s]
    while q:
        u = q.pop(0)
        for v in N[u]:
            if v not in out: out.append(v); tree.append((u, v)); q.append(v)
    return out, tree


def dfs(u: str, out: list[str], tree: list[tuple[str, str]]):
    out.append(u)
    for v in N[u]:
        if v not in out: tree.append((u, v)); dfs(v, out, tree)
    return out, tree


for k, (o, t) in enumerate((bfs("a"), dfs("a", [], []))):
    dx = 7 + 128 * k
    for u, neighbors in N.items():
        for v in neighbors:
            if u < v:
                on = (u, v) in t or (v, u) in t; f.line(P[u][0] + dx, P[u][1], P[v][0] + dx, P[v][1], 1.6 if on else .7, 0 if on else 1)
    for u, (x, y) in P.items():
        f.node(x + dx, y, 7, str(o.index(u) + 1), "g" if u == "a" else "w", 8, bold=True)
    f.text(60 + dx, 91, ("breadth first: ring by ring", "depth first: deep, then back")[k], 7.5)
f.save("39A-06")

f = Fig()
for k in range(4):
    y, cnt = 4 + 20 * k, 2 ** k; w = 160 / cnt
    for i in range(cnt):
        f.box(8 + w * i + 1.5, y, w - 3, 12, ("*n*", "*n*/2", "*n*/4", "1")[k] if k < 3 else "1", "g", 7.5, .8)
        if k < 3:
            c = 8 + w * (i + .5)
            for d in (-1, 1):
                f.line(c, y + 12, c + d * w / 4, y + 20, .6)
    f.text(180, y + 9, ("1 · *n*", "2 · *n*/2", "4 · *n*/4", "")[k] + (" = *n*" if k < 3 else "*n* · 1 = *n*"), 7.5, "s")
f.text(88, 90, "log_2 *n* halvings until size 1", 7.5); f.text(180, 90, "sum: *n* log_2 *n*", 7.5, "s", bold=True); f.arrow(250, 6, 250, 76, .8, both=True, s=4)
f.save("39A-07")

# ---- 39B
f = Fig()
Q = [6, 2, 8, 3, 9, 1, 7, 4, 5]
B, i = Q[:], 0
for j in range(8):
    if B[j] < B[8]: B[i], B[j] = B[j], B[i]; i += 1
B[i], B[8] = B[8], B[i]
assert all(v < B[i] for v in B[:i]) and all(v > B[i] for v in B[i + 1:])
for k, (voltage, piv) in enumerate(((Q, 8), (B, i))):
    x0 = 14 + 132 * k; f.line(x0 - 4, 72, x0 + 112, 72, .8)
    for j, v in enumerate(voltage):
        f.rect(x0 + 12 * j, 72 - 6.4 * v, 10.5, 6.4 * v, "k" if j == piv else ("g" if v < voltage[piv] else "w"), .8); f.text(x0 + 12 * j + 5.2, 80.5, str(v), 7.5)
    if k:
        f.text(x0 + 6 * i, 91, "smaller", 7.5); f.text(x0 + 12 * i + 6 + 6 * (9 - i), 91, "larger", 7.5)
f.text(68, 91, "before; pivot black", 7.5); f.arrow(130, 42, 142, 42, 1); f.save("39B-01")

f = Fig()
r_value = [329, 457, 657, 839, 436, 720, 355]; cols = [r_value]
for d in (1, 10, 100):
    r_value = sorted(r_value, key=lambda v: v // d % 10); cols.append(r_value)
assert r_value == sorted(r_value)
for k, col in enumerate(cols):
    x = 38 + 62 * k; f.text(x, 9, ("input", "by ones", "by tens", "by hundreds")[k], 7.5, bold=True)
    for j, v in enumerate(col):
        s = str(v)
        if k:
            q = 3 - k; f.rect(x - 7.9 + 5.2 * q, 13.5 + 10.6 * j, 5.4, 10.6, "gg", 0)
        for c in range(3):
            f.text(x - 5.2 + 5.2 * c, 22 + 10.6 * j, s[c], 8.5)
    if k < 3: f.arrow(x + 18, 50, x + 42, 50, 1)
f.save("39B-02")

f = Fig()
KEYS = [50, 21, 58, 17, 32, 49, 10]
for j in range(7):
    y = 4 + 11.6 * j; f.box(22, y, 16, 11.6, "", "g", 7, .8); f.text(17, y + 8.3, str(j), 7, "e"); x = 38
    for v in KEYS:
        if v % 7 == j: f.arrow(x, y + 5.8, x + 10, y + 5.8, .7, s=3.5); f.box(x + 10, y + 1.3, 17, 9, str(v), "w", 7, .8); x += 27
a = f.axes(156, 9, 96, 62, (0, 1), (0, 10), "load factor *α*", "steps", (0, .5, 1), (0, 5, 10))
a.curve(lambda q: 1 / (1 - q), 0, .95); a.curve(lambda q: 1 + q, dash=1); a.text(.66, 7.6, "random\nprobing", "e", 7.5); a.text(.04, 2.6, "chains (dashed)", "s", 7.5); a.vline(.7, 2)
f.save("39B-03")

f = Fig()
T7 = {40: (62, 12), 20: (32, 40), 60: (92, 40), 10: (17, 68), 30: (47, 68), 50: (77, 68), 70: (107, 68)}
for p, q in ((40, 20), (40, 60), (20, 10), (20, 30), (60, 50), (60, 70)):
    on = (p, q) in ((40, 60), (60, 50)); f.line(*T7[p], *T7[q], 2 if on else .8)
for v, (x, y) in T7.items():
    f.node(x, y, 8, str(v), "gg" if v in (40, 60, 50) else "w", 7.5)
f.text(62, 90, "balanced: 50 found in 3 steps", 7.5)
pts = [(146 + 14.5 * k, 10 + 10.2 * k) for k in range(7)]
f.poly(pts, .8)
for (x, y), v in zip(pts, sorted(T7)):
    f.node(x, y, 6.6, str(v), "gg" if v <= 50 else "w", 6.8)
f.text(144, 80, "from sorted input:\na list, 5 steps", 7.5, "s"); f.save("39B-04")

f = Fig()
Hp: list[int] = []
for v in (7, 3, 9, 1, 4, 12, 5):
    heappush(Hp, v)
assert all(Hp[(j - 1) // 2] <= Hp[j] for j in range(1, 7))
XY = [(131, 10), (81, 34), (181, 34), (56, 58), (106, 58), (156, 58), (206, 58)]
for j in range(1, 7):
    f.line(*XY[(j - 1) // 2], *XY[j], .8)
for j, (x, y) in enumerate(XY):
    f.node(x, y, 8, str(Hp[j]), "gg" if j == 0 else "w", 8, bold=True); f.text(x + (-10 if j % 2 else 10), y - 4, str(j), 6.8, "e" if j % 2 else "s")
cells(f, 75, 74, Hp, 16, 13, {0: "gg"}, 8)
for j in range(7): f.text(83 + 16 * j, 94, str(j), 6.8)
f.text(70, 83, "array", 7.5, "e"); f.text(20, 14, "smallest at the top", 7.5, "s", ital=True); f.save("39B-05")

f = Fig()
a = f.graph((0, 34), (0, 36), "append number", "steps", (1, 10, 20, 30), (0, 10, 20, 30), grid=False)
cap, tot, cost, avg = 1, 0, list[Point](), list[Point]()
for k in range(1, 34):
    c = 1
    if k > cap: c += cap; cap *= 2
    tot += c; cost.append((k, c)); avg.append((k, tot / k)); assert tot < 3 * k
a.bars(cost, .7, "gg", .6); a.data(avg, 1.4); a.dots(avg, 1.1); a.text(32.2, 33.6, "copy 32", "e", 7.5); a.text(16.3, 19.5, "copy 16", "e", 7.5); a.text(20, 5, "average below 3", "s", 7.5, bg=True); f.save("39B-06")

f = Fig()
U, voltage = "LASER", "PHASE"
M = [[i + j if i * j == 0 else 0 for j in range(6)] for i in range(6)]
for i in range(1, 6):
    for j in range(1, 6):
        M[i][j] = min(M[i - 1][j] + 1, M[i][j - 1] + 1, M[i - 1][j - 1] + (U[i - 1] != voltage[j - 1]))
assert M[5][5] == 3
i = j = 5; way = [(5, 5)]; ops = list[str]()
while i or j:
    if i and j and M[i][j] == M[i - 1][j - 1] + (U[i - 1] != voltage[j - 1]): ops.append("" if U[i - 1] == voltage[j - 1] else f"replace {U[i - 1]} by {voltage[j - 1]}"); i, j = i - 1, j - 1
    elif i and M[i][j] == M[i - 1][j] + 1: ops.append(f"delete {U[i - 1]}"); i -= 1
    else: ops.append(f"insert {voltage[j - 1]}"); j -= 1
    way.append((i, j))
x0, y0, w, h = 34, 15, 19, 12.6
for i in range(6):
    f.text(x0 - 9, y0 + h * i + 9, ("–" + U)[i], 7.5, bold=True); f.text(x0 + w * (i + .5), y0 - 4, ("–" + voltage)[i], 7.5, bold=True)
    for j in range(6):
        f.box(x0 + w * j, y0 + h * i, w, h, str(M[i][j]), "gg" if (i, j) in way else "w", 7.5, .6, bold=(i, j) in way)
f.text(168, 26, "path back from the corner:", 7.5, "s", ital=True)
for k, s in enumerate([s for s in reversed(ops) if s]):
    f.text(168, 41 + 12 * k, s, 7.8, "s")
f.text(168, 81, "A, S, E match: free", 7.8, "s"); f.save("39B-07")

f = Fig()
G = {"s": (24, 44), "a": (82, 16), "b": (82, 72), "c": (150, 16), "d": (150, 72), "t": (212, 44)}
E_ = {("s", "a"): 4, ("s", "b"): 1, ("b", "a"): 2, ("a", "c"): 5, ("b", "d"): 8, ("a", "d"): 7, ("c", "d"): 2, ("c", "t"): 3, ("d", "t"): 4}
dist, prev, heap = {"s": 0}, dict[str, str](), [(0, "s")]
while heap:
    du, u = heappop(heap)
    if du > dist[u]: continue
    for (p, q), wt in E_.items():
        if p == u and du + wt < dist.get(q, 1e9): dist[q] = du + wt; prev[q] = p; heappush(heap, (dist[q], q))
assert dist["t"] == 11
for (p, q), wt in E_.items():
    (x, y), (paper_x, Y) = G[p], G[q]; L = ((paper_x - x) ** 2 + (Y - y) ** 2) ** .5; on = prev[q] == p
    f.arrow(x + 10 * (paper_x - x) / L, y + 10 * (Y - y) / L, paper_x - 10.5 * (paper_x - x) / L, Y - 10.5 * (Y - y) / L, 1.9 if on else .7, s=6 if on else 4)
    f.text((x + paper_x) / 2 + (0), (y + Y) / 2 + 2.6, str(wt), 7.5, bg=True)
for u, (x, y) in G.items():
    f.node(x, y, 9.5, str(dist[u]), "gg" if u in "st" else "w", 8.5, bold=True)
f.text(24, 63, "*s*", 8.5); f.text(212, 63, "*t*", 8.5); f.save("39B-08")
print("39A, 39B written")
