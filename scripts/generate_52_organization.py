"""Draw organization, planning and structure figures (52D)."""

from __future__ import annotations

from collections.abc import Iterable
from math import log, log2

from figkit import Fig

f = Fig(); a = f.graph((1, 1000), (1, 1000), "number of items *N*", "looks needed", [1, 10, 100, 1000], [1, 10, 100, 1000], logx=True, logy=True)
a.curve(lambda n_: max((n_ + 1) / 2, 1), w=1.4, dash=1); a.curve(lambda n_: max(log2(n_), 1), w=1.6)
a.dots([(1000, 500), (1000, 10)], 2); a.text(60, 130, "unsorted: *N*/2", "e"); a.text(800, 17, "sorted: log_2 *N*", "e", bg=True); f.save("52D-01")

f = Fig()
def T(w: float):
    return log(1000) / log(w) * (1 + .125 * w)
a = f.graph((2, 40), (0, 16), "entries per folder *w*", "time to find [s]", [2, 8, 16, 24, 32, 40], [0, 4, 8, 12, 16]); a.curve(T, 2, 40, 1.5)
best = min(range(2, 41), key=T); assert best in (7, 8); a.dots([(best, T(best))], 2.4)
a.text(8.5, 3.0, f"best near {best} entries,\n{log(1000)/log(best):.0f} to 4 levels deep"); a.text(3.6, 13.6, "too deep:\nmany clicks", ital=True); a.text(39, 14.6, "too wide: long lists", "e", ital=True); f.save("52D-02")

f = Fig()
rows = ((0, "project/", 1, "one folder per project"), (1, "README.md", 0, "purpose, structure, rules, owner"), (1, "01_requirements/", 1, "numbers keep the working order"), (1, "02_design/", 1, ""), (2, "2026-12-29_filter-board_v03.pdf", 0, ""), (1, "03_test/", 1, "same names in every project"), (1, "99_archive/", 1, "old, but not deleted"))
for i, (d, s, b, c) in enumerate(rows):
    y = 11 + 11 * i; x = 8 + 14 * d
    if d: f.line(x - 9, y - 3, x - 2, y - 3, .7)
    f.text(x, y, s.replace("_", "\\_"), 7.6, "s", bold=bool(b))
    if c: f.text(256, y, c, 7, "e", ital=True)
f.line(13, 13, 13, 74, .7); f.line(27, 46, 27, 52, .7)
f.text(88, 90, "date first: sorts itself", 7); f.text(166, 90, "content", 7); f.text(214, 90, "version", 7)
f.arrow(74, 83, 56, 57.5, .7); f.arrow(158, 83, 105, 57.5, .7); f.arrow(204, 83, 134, 57.5, .7); f.save("52D-03")

f = Fig()
S = (("sort", "remove what\nis not needed"), ("set in order", "a fixed place\nfor everything"), ("shine", "clean, and\nfind defects"), ("standardize", "same rules\nfor everyone"), ("sustain", "short check\nevery week"))
for i, (s, t) in enumerate(S):
    x = 3 + 52 * i; f.box(x, 12, 45, 17, s, "g", 7.3, bold=True); f.text(x + 22.5, 41, t, 6.9)
    if i < 4: f.arrow(x + 45, 20.5, x + 52, 20.5, .9)
f.flow([(233, 58), (233, 64), (25, 64), (25, 58)], 1, 1); f.text(131, 73, "repeat: without effort, order gets lost again", 7.4, ital=True, bg=True)
f.text(131, 89, "“A place for everything, and everything in its place.”", 7.4); f.save("52D-04")

f = Fig(); a = f.graph((0, 100), (0, 10), "searches per month", "hours in one year", [0, 25, 50, 75, 100], [0, 2, 4, 6, 8, 10])
a.curve(lambda k: k * 12 * 30 / 3600, w=1.2, dash=1); a.curve(lambda k: 3 + k * 12 * 5 / 3600, w=1.5)
k0 = 3 * 3600 / (12 * 25); assert k0 == 36; a.dots([(k0, k0 * .1)], 2.4); a.vline(k0, 2, .6, 0, 3.6)
a.text(64, 8.1, "unsorted,\n30 s each", "e"); a.text(98, 2.5, "3 h of tidying, then 5 s each", "e"); a.text(k0 + 2, .8, "pays from 36"); f.save("52D-05")

f = Fig()
for i, (x, y) in enumerate(((22, 20), (92, 20), (22, 62), (92, 62))): f.box(x - 16, y - 11, 32, 22, ("v3", "v3 final", "v2", "v3 new")[i], ("w", "g", "gg", "w")[i], 7.2)
for p, q in (((38, 20), (76, 20)), ((38, 62), (76, 62)), ((22, 31), (22, 51)), ((92, 31), (92, 51)), ((38, 31), (76, 51)), ((76, 31), (38, 51))): f.arrow(*p, *q, .7, both=True)
f.text(57, 88, "4 copies: 6 links to check", 7.4, ital=True); f.line(131, 6, 131, 84, .5, 2)
f.box(178, 31, 40, 22, "source", "g", 8, bold=True)
for x, y, s in ((158, 14, "report"), (238, 14, "drawing"), (158, 70, "order"), (238, 70, "test plan")): f.box(x - 18, y - 8, 36, 16, s, "w", 7.2); f.arrow(198 + (x - 198) * .52, 42 + (y - 42) * .42, 198 + (x - 198) * .72, 42 + (y - 42) * .70, .9)
f.text(198, 88, "1 source: 4 links, always right", 7.4, bold=True); f.save("52D-06")

f = Fig()
def bar(y: float, seq: Iterable[tuple[str, float]], unit: float):
    t = 0
    for k, d in seq:
        f.rect(38 + t * unit, y, d * unit, 13, {"A": "w", "B": "g", "C": "gg", "-": "k"}[k], .7)
        if k != "-" and d * unit > 7: f.text(38 + (t + d / 2) * unit, y + 9.5, k, 7.2)
        t += d
    return t
u = 15.5
f.text(6, 18, "one at", 7.2, "s"); f.text(6, 27, "a time", 7.2, "s"); end1 = bar(12, (("A", 4), ("B", 4), ("C", 4)), u)
for i, s in enumerate(("A done", "B done", "C done")): f.text(38 + 4 * (i + 1) * u, 35, s, 7, "e")
mix = [(k, 1) if j == 0 else (k, .2 if k == "-" else 1) for _ in range(4) for k0_ in "ABC" for j, k in enumerate((k0_, "-"))][:-1]
f.text(6, 56, "all at", 7.2, "s"); f.text(6, 65, "once", 7.2, "s")
end2 = bar(50, mix, u)
f.text(38 + end2 * u, 73, "A, B and C all finish here", 7.2, "e"); f.text(131, 88, "black: time lost by finding back into the work", 7.2, ital=True)
print("finish", end1, end2, "mean one at a time", (4 + 8 + 12) / 3); f.save("52D-07")

f = Fig(); f.arrow(18, 82, 254, 82, .8); f.arrow(18, 82, 18, 4, .8); f.text(136, 92, "urgent", 7.4); f.text(12, 44, "important", 7.4, rot=-90)
for x, y, t, d, fl in ((22, 8, "plan it", "learning, prevention, structure:\nreserve fixed time", "g"), (138, 8, "do it now", "line stopped, safety,\ncustomer deadline", "w"), (22, 46, "drop it", "old lists, reports\nnobody reads", "w"), (138, 46, "delegate or limit", "many mails, some meetings,\nother people’s priorities", "w")):
    f.rect(x, y, 112, 34, fl, .8); f.text(x + 56, y + 11, t, 8, bold=True); f.text(x + 56, y + 21, d, 6.9)
f.save("52D-08")
