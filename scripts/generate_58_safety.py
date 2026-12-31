"""Draw safety figures: machines and electricity (58A), explosion protection (58B), dangerous goods and exposure (58C)."""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from math import cos, exp, log, log10, radians, sin
from typing import TypedDict

from figkit import WIDE, Fig, Fill, span

FLAME = "M0,10 C-8,10 -9,2 -4.5,-2.5 C-4.4,0 -3,1.6 -1.6,.6 C-4,-4.5 -.5,-9 2.5,-11.5 C1.6,-6 8.6,-3 7.4,4 C6.6,8.2 4,10 0,10 Z"

def picto(f: Fig, name: str, x: float, y: float, s: float =1.0):
    """Simplified hazard symbol, about 22 units high at s = 1."""
    b = {
        "flame": f'<path d="{FLAME}"/>',
        "oxidizer": f'<path d="{FLAME}" transform="translate(0,-3.6) scale(.62)"/><circle cx="0" cy="6.2" r="4" fill="none" stroke="black" stroke-width="1.7"/><path d="M-9,11.6H9" stroke="black" stroke-width="1.8"/>',
        "skull": '<path d="M-6.4,-4.4 A6.4,6.6 0 1 1 6.4,-4.4 C6.4,-1.8 4.6,-1 4,.2 V3 H-4 V.2 C-4.6,-1 -6.4,-1.8 -6.4,-4.4 Z"/><g fill="white"><circle cx="-2.6" cy="-4" r="1.8"/><circle cx="2.6" cy="-4" r="1.8"/><path d="M0,-2 L1,.2 H-1 Z"/></g><path d="M-9,4.4 L9,10.4 M9,4.4 L-9,10.4" stroke="black" stroke-width="2.2" stroke-linecap="round"/>',
        "burst": '<path d="M0,-2.4 L2,-10 L3,-3.6 L9,-8 L5.6,-1.6 L11,0 L5.2,1.8 L7,7 L1.8,3.6 L-.6,9 L-2,3.6 L-8,6.4 L-4.8,1.4 L-10.6,-.4 L-4.6,-2 L-7.4,-8 L-2.4,-4 Z"/><circle cx="-9" cy="-4.6" r=".9"/><circle cx="9.6" cy="4.6" r=".9"/><circle cx="-3.4" cy="-9.4" r=".9"/>',
        "cylinder": '<g transform="rotate(-28)"><rect x="-9" y="-3.4" width="15" height="6.8" rx="3"/><rect x="5.4" y="-1.3" width="3.4" height="2.6"/><rect x="8.4" y="-2.4" width="1.8" height="4.8"/></g>',
        "corrosion": '<g fill="none" stroke="black" stroke-width="1.3"><path d="M-10,-9.6 L-3.4,-5.8 M-11,-7.6 L-4.4,-3.8 M10,-9.6 L3.4,-5.8 M11,-7.6 L4.4,-3.8"/></g><circle cx="-3.8" cy="-1.6" r="1.1"/><circle cx="-4.2" cy="1.6" r="1.1"/><circle cx="3.8" cy="-1.6" r="1.1"/><circle cx="4.2" cy="1.6" r="1.1"/><path d="M-10.6,5 H-6.4 L-4.6,7.4 L-2.6,5 H-1.4 V8.6 H-10.6 Z M1.4,5.4 C3,3.6 3.6,6.8 5,6.2 C6.6,5.4 8.6,4.4 10.6,5.4 V8.8 H1.4 Z"/>',
        "trefoil": '<circle r="1.7"/>' + "".join(f'<path d="M{2.7 * cos(radians(a - 30)):.2f},{2.7 * sin(radians(a - 30)):.2f} L{9.6 * cos(radians(a - 30)):.2f},{9.6 * sin(radians(a - 30)):.2f} A9.6,9.6 0 0 1 {9.6 * cos(radians(a + 30)):.2f},{9.6 * sin(radians(a + 30)):.2f} L{2.7 * cos(radians(a + 30)):.2f},{2.7 * sin(radians(a + 30)):.2f} A2.7,2.7 0 0 0 {2.7 * cos(radians(a - 30)):.2f},{2.7 * sin(radians(a - 30)):.2f} Z"/>' for a in (90, 210, 330)),
        "bio": '<g fill="none" stroke="black" stroke-width="2">' + "".join(f'<path d="M{4.6 * cos(radians(a)) + 4.4 * cos(radians(a - 38)):.2f},{4.6 * sin(radians(a)) + 4.4 * sin(radians(a - 38)):.2f} A4.4,4.4 0 1 0 {4.6 * cos(radians(a)) + 4.4 * cos(radians(a + 38)):.2f},{4.6 * sin(radians(a)) + 4.4 * sin(radians(a + 38)):.2f}"/>' for a in (-90, 30, 150)) + '</g><circle r="3.4" fill="none" stroke="black" stroke-width="1"/>',
        "mark": '<path d="M-2,-10 H2 L1.2,3 H-1.2 Z"/><circle cy="7" r="2.1"/>',
        "health": '<circle cy="-7" r="3.4"/><path d="M-8.4,9.6 V2 C-8.4,-2.6 -4,-3 0,-3 C4,-3 8.4,-2.6 8.4,2 V9.6 Z"/><path d="M0,-1.6 L1.2,2 L5,1 L2.2,3.8 L4.4,7.2 L.8,5.6 L0,9.2 L-.8,5.6 L-4.4,7.2 L-2.2,3.8 L-5,1 L-1.2,2 Z" fill="white"/>',
        "nature": '<path d="M-10,7.6 C-5,3 1,3.4 5,6.4 L9.4,4 L8.6,8 L9.4,11 L5,9 C1,11.4 -6,11.4 -10,7.6 Z"/><circle cx="-6" cy="7" r=".9" fill="white"/><path d="M-3,3 V-9.6 M-3,-1 L-7,-5 M-3,-3 L2,-7.4 M-3,-6 L-5.6,-9" stroke="black" stroke-width="1.5" fill="none"/>',
        "battery": '<rect x="-9" y="1" width="4.6" height="8"/><rect x="-3" y="-1" width="5" height="10"/><rect x="3.4" y="1" width="5.4" height="8"/><rect x="-7.6" y="-.4" width="1.8" height="1.4"/><rect x="-1.4" y="-2.4" width="1.8" height="1.4"/>',
    }[name]
    f.raw(f'<g transform="translate({x:.2f},{y:.2f}) scale({s})">{b}</g>')

def diamond(f: Fig, x: float, y: float, r: float, name: str | None =None, num: str ="", fill: Fill ="w", lower: Fill =None, stripes: str | None =None, s: float | None =None, dy: float =-5):
    f.poly([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], 1.2, 0, fill, True)
    if lower: f.poly([(x - r, y), (x + r, y), (x, y + r)], .7, 0, lower, True)
    if stripes:
        for k in range(-3, 4):
            X = k * r / 4; h = r - abs(X); f.line(x + X, y - h, x + X, y + (h if stripes == "all" else 0), 2.1)
        if stripes == "half": f.line(x - r, y, x + r, y, .7)
    if name: picto(f, name, x, y + dy, s or r / 24)
    if num: f.text(x, y + r - 6, num, 6.8, bold=True, bg=stripes == "all")

def table(f: Fig, cols: Sequence[tuple[float, str]], rows: Iterable[Sequence[object]], y: float =9, step: float =13, size: float =7.2, width: float | None =None, bold0: bool =True, italic: Iterable[int] =()):
    for x, h in cols: f.text(x, y, h, size, "s", bold=True)
    w = width or f.w - 2; x0 = cols[0][0] - 4; f.line(x0, y + 3.5, w, y + 3.5, .8)
    for i, r in enumerate(rows):
        Y = y + (i + 1) * step
        for k, ((x, _), t) in enumerate(zip(cols, r)): f.text(x, Y, t, size, "s", bold=bold0 and k == 0, ital=k in italic)
        f.line(x0, Y + step * .3, w, Y + step * .3, .25)

# ---- 58A
f = Fig(WIDE)
for i, (s, t, fl) in enumerate((("eliminate", "no hazard left: automate, 24 V instead of 400 V", "gg"), ("substitute", "less dangerous: water-based cleaner", "gg"), ("protect technically", "guard, light curtain, interlock, ventilation", "g"), ("organize, warn", "training, lockout, signs, time limits", "l"), ("personal protection", "gloves, goggles, ear plugs: last choice", "w"))):
    d = 7 * i; f.poly([(8 + d, 6 + 19 * i), (152 - d, 6 + 19 * i), (146 - d, 22 + 19 * i), (14 + d, 22 + 19 * i)], .9, 0, fl, True); f.text(80, 17 + 19 * i, s, 7.4 if i < 4 else 7, bold=True); f.text(166, 17 + 19 * i, t, 7.4, "s")
f.arrow(158, 8, 158, 98, 1); f.line(336, 4, 336, 106, .5, 2)
S = (("define use\nand misuse", 350, 8), ("find hazards", 416, 8), ("estimate\nrisk", 482, 8), ("small\nenough?", 482, 52), ("reduce", 416, 52), ("inform about\nthe rest", 482, 88))
for i, (s, x, y) in enumerate(S): f.box(x, y, 54, 22 if i < 5 else 20, s, "g" if i == 3 else "w", 7.2, r=2)
f.arrow(404, 19, 416, 19, .9); f.arrow(470, 19, 482, 19, .9); f.arrow(509, 30, 509, 52, .9); f.arrow(482, 63, 470, 63, .9); f.text(476, 59, "no", 6.8, ital=True); f.arrow(443, 52, 443, 30, .9); f.arrow(509, 74, 509, 88, .9); f.text(518, 83, "yes", 6.8, ital=True)
f.text(345, 98, "repeat for each hazard\nand each life phase", 7.2, "s", ital=True); f.save("58A-01")

f = Fig(); f.dot(12, 46, 2.4); lv = {}
def br(x0: float, y0: float, x1: float, y1: float, s: str, up: bool): f.line(x0, y0, x1 - 14, y1, .8); f.line(x1 - 14, y1, x1, y1, .8); f.text(x1 - 6, y1 - 3 if up else y1 + 8, s, 7, bold=True)
for a_, (n1_, y1) in enumerate((("S1", 25), ("S2", 67))):
    br(12, 46, 58, y1, n1_, a_ == 0)
    for b_, dy in enumerate((-10.5, 10.5)):
        y2 = y1 + dy; br(58, y1, 104, y2, f"F{b_ + 1}", b_ == 0)
        for c_, dz in enumerate((-5.2, 5.2)):
            y3 = y2 + dz; f.line(104, y2, 128, y3, .8); f.line(128, y3, 150, y3, .8); f.text(139, y3 - 1.6, f"P{c_ + 1}", 5.8)
            f.box(150, y3 - 4.8, 18, 9.4, {0: "a", 1: "b", 2: "c", 3: "d", 4: "e"}[a_ * 2 + b_ + c_], ("w", "l", "g", "gg", "h1")[0], 7.4, bold=True, lw=.6)
for i, (s, t) in enumerate((("S", "injury: 1 light, 2 serious"), ("F", "exposure: 1 rare, 2 often"), ("P", "escape: 1 possible, 2 hardly"), ("a … e", "needed level PL_r"))): f.text(174, 14 + 21 * i, s, 7.4, "s", bold=True); f.text(174, 22 + 21 * i, t, 6.9, "s")
f.save("58A-02")

f = Fig()
def x_58a_03(v: float):
    return 30 + (-4 - log10(v)) * 44
paper_x = x_58a_03
for k in range(4, 10): f.line(paper_x(10.0 ** -k), 14, paper_x(10.0 ** -k), 66, .4, 2); f.text(paper_x(10.0 ** -k), 76, f"10^{{−{k}}}", 7)
for s, hi, lo in (("a", 1e-4, 1e-5), ("b", 1e-5, 3e-6), ("c", 3e-6, 1e-6), ("d", 1e-6, 1e-7), ("e", 1e-7, 1e-8)): f.box(paper_x(hi), 18, paper_x(lo) - paper_x(hi), 17, s, "g" if s in "bd" else "w", 8, bold=True)
for k, hi, lo in ((1, 1e-5, 1e-6), (2, 1e-6, 1e-7), (3, 1e-7, 1e-8), (4, 1e-8, 1e-9)): f.box(paper_x(hi), 44, paper_x(lo) - paper_x(hi), 17, str(k), "w" if k % 2 else "g", 8, bold=True)
f.text(26, 30, "PL", 7.6, "e", bold=True); f.text(26, 56, "SIL", 7.6, "e", bold=True); f.text(140, 89, "dangerous failures per hour", 7.4); f.text(74, 56, "none", 7, "e", ital=True); f.save("58A-03")

f = Fig()
for i, (s, t) in enumerate((("category 0", "power off at once,\nmachine runs down"), ("category 1", "brake under power,\nthen power off"), ("category 2", "brake, power stays on\n(not for emergency)"))):
    x = 8 + 88 * i; f.text(x + 36, 9, s, 7.6, bold=True); f.arrow(x, 62, x + 78, 62, .7); f.arrow(x, 62, x, 14, .7)
    if i == 0: f.poly([(x, 24), (x + 16, 24)] + [(x + 16 + 50 * u, 24 + 38 * (1 - (1 - u) ** 2) ** .9) for u in span(0, 1, 20)], 1.5)
    else: f.poly([(x, 24), (x + 16, 24), (x + 42, 62)], 1.5)
    off = {0: 16, 1: 46, 2: 74}[i]; f.rect(x, 66, off, 5, "gg", .5)
    f.line(x + 16, 16, x + 16, 71, .5, 1); f.text(x + 38, 80, t, 6.8)
f.text(4, 38, "speed", 6.6, rot=-90); f.save("58A-04")

f = Fig(); f.rect(196, 18, 54, 52, "g", 1); f.text(223, 41, "press,\nmoving tool", 7.4); f.rect(108, 8, 5, 62, "w", 1)
for k in range(6): f.line(113, 14 + 10 * k, 121, 14 + 10 * k, .7, 2)
f.text(110, 79, "light curtain", 7.2); f.arrow(110, 54, 196, 54, .8, both=True); f.text(153, 50, "*S*", 8.4); f.line(28, 34, 74, 34, 6); f.line(74, 34, 82, 31, 2.4); f.line(74, 34, 83, 35, 2.4); f.arrow(86, 34, 104, 34, 1); f.text(54, 24, "hand, *K* = 2 m/s", 7.3)
f.text(131, 92, "*T* = 0.2 s, resolution 14 mm: *S* = 2000 · 0.2 = 400 mm + *Z*", 7.4); f.save("58A-05")

f = Fig(); a = f.axes(36, 6, 142, 66, (.1, 10000), (.01, 10), "current through the body [mA], 50 Hz", "time [s]", [(.1, "0.1"), (1, "1"), (10, "10"), (100, "100"), (1000, "1000")], [(.01, "0.01"), (.1, "0.1"), (1, "1"), (10, "10")], logx=True, logy=True)
B = [(200, .01), (100, .1), (35, .4), (10, 1.5), (5, 4), (5, 10)]; C = [(500, .01), (450, .1), (200, .3), (100, .5), (50, 1), (40, 3), (40, 10)]
f.poly([(a.X(i), a.Y(t)) for i, t in C] + [(a.X(1e4), a.Y(10)), (a.X(1e4), a.Y(.01))], 0, 0, "gg", True); f.poly([(a.X(i), a.Y(t)) for i, t in B] + [(a.X(i), a.Y(t)) for i, t in C[::-1]], 0, 0, "l", True)
for l in ([(.5, .01), (.5, 10)], B, C): f.poly([(a.X(i), a.Y(t)) for i, t in l], 1.2)
rcd = [(30, 10), (30, .3), (60, .15), (150, .04), (1e4, .04)]; f.poly([(a.X(i), a.Y(t)) for i, t in rcd], 1.5, 1)
for i, t, s in ((.22, .3, "1"), (2.2, .3, "2"), (17, 4.5, "3"), (900, 1.0, "4")): f.text(a.X(i), a.Y(t) + 3, s, 9, bold=True)
for i, (s, t) in enumerate((("1", "not felt"), ("2", "felt, no harm"), ("3", "cramp, no letting go"), ("4", "heart may stop"))): f.text(184, 16 + 13 * i, s, 7.8, "s", bold=True); f.text(193, 16 + 13 * i, t, 7.2, "s")
f.line(184, 70, 198, 70, 1.5, 1); f.text(202, 72.5, "30 mA residual", 7, "s"); f.text(202, 80.5, "current device", 7, "s"); f.save("58A-06")

f = Fig()
for i, s in enumerate(("disconnect completely", "secure against reconnection", "verify absence of voltage", "earth and short-circuit", "cover live parts nearby")): f.box(6, 5 + 16.4 * i, 13, 13, str(i + 1), "g", 8, bold=True); f.text(24, 14.5 + 16.4 * i, s, 7.6, "s")
a = f.axes(166, 10, 84, 58, (0, 5), (0, 800), "time [s]", "", [0, 1, 2, 3, 4, 5], [0, 400, 800])
def v_58a_07(t: float):
    return 800 * exp(-t)
voltage = v_58a_07; a.curve(voltage, w=1.5); a.hline(60, 1); t60 = log(800 / 60); a.dots([(t60, 60)], 2); a.text(1.3, 640, "1 mF, 1 kΩ", "s"); a.text(2.0, 200, f"60 V after {t60:.1f} s", "s"); print("discharge", t60, .5 * 1e-3 * 800 ** 2); f.save("58A-07")

# ---- 58B
f = Fig(WIDE); f.ellipse(82, 32, 74, 28, "l", .8, 1); f.ellipse(82, 32, 40, 21, "g", .8); f.rect(30, 44, 104, 58, "w", 1.4); f.line(30, 44, 82, 34, 1.4); f.line(134, 44, 82, 34, 1.4); f.poly([(30, 44), (82, 34), (134, 44), (134, 72), (30, 72)], 1.2, 0, "h1", True)
f.rect(31, 72, 102, 29, "dots", .6); f.rect(78, 24, 8, 12, "w", 1); f.line(74, 23, 90, 23, 1.2); f.text(82, 90, "petrol", 8, bg=True); f.text(82, 61, "zone 0", 8, bold=True, bg=True); f.text(82, 18, "zone 1", 7.6, bold=True); f.text(28, 30, "zone 2", 7.4, bold=True)
f.line(4, 102, 162, 102, .8)
table(f, ((176, "zone gas (dust)"), (246, "explosive mixture"), (346, "category"), (394, "level")), (("0 (20)", "always or long", "1G (1D)", "Ga (Da)"), ("1 (21)", "sometimes in normal use", "2G (2D)", "Gb (Db)"), ("2 (22)", "rarely, only a short time", "3G (3D)", "Gc (Dc)")), y=10, step=12, size=7.4, width=432)
M = ((190, "Ex", "mark"), (222, "II", "group II:\nnot mines"), (258, "2 G", "category 2,\ngas"), (306, "Ex", "standard\nIEC 60079"), (344, "db", "flameproof\nenclosure"), (384, "IIC", "gas group\n(hydrogen)"), (422, "T4", "surface\nbelow 135 °C"), (468, "Gb", "level of\nprotection"))
f.rect(172, 60, 326, 17, "g", .8)
for i, (x, s, t) in enumerate(M):
    if i == 0: f.poly([(x + 10 * cos(radians(60 * k)), 68.5 + 7.4 * sin(radians(60 * k))) for k in range(6)], 1, 0, "w", True); f.text(x, 71, "εx", 7.6, bold=True)
    else: f.text(x, 72, s, 8.8, bold=True)
    f.line(x, 77, x, 84, .5); f.text(x, 91, t, 6.8)
f.text(486, 14, "example:", 7.4, bold=True); f.text(486, 26, "motor next to\na filling hose", 7.2, ital=True); f.save("58B-01")

f = Fig()
def x_58b_02(v: float):
    return 62 + log10(v) * 92
paper_x = x_58b_02
for v in (1, 2, 5, 10, 20, 50, 100): f.line(paper_x(v), 6, paper_x(v), 74, .35, 2); f.text(paper_x(v), 83, v, 7)
for i, (s, lo, hi) in enumerate((("hydrogen", 4, 77), ("acetylene", 2.3, 100), ("ethanol", 3.1, 19), ("methane", 4.4, 17), ("propane", 1.7, 10.9), ("petrol", 1.4, 7.6))): y = 9 + 11 * i; f.text(57, y + 6.5, s, 7.4, "e"); f.rect(paper_x(lo), y, paper_x(hi) - paper_x(lo), 8, "g", .8); f.text(paper_x(lo) + 3, y + 6.3, f"{lo:g}", 6.6, "s"); f.text(paper_x(hi) - 3, y + 6.3, f"{hi:g}", 6.6, "e")
f.text(154, 92.5, "volume share in air [%]", 7.4); f.save("58B-02")

f = Fig(); T = (("T1", 450), ("T2", 300), ("T3", 200), ("T4", 135), ("T5", 100), ("T6", 85)); f.text(6, 13, "group", 7.2, "s", bold=True)
for k, (s, v) in enumerate(T): f.text(52 + 37.6 * k, 9, s, 7.6, bold=True); f.text(52 + 37.6 * k, 18, f"{v} °C", 6.8)
g = (("IIA", {0: "methane\nammonia", 1: "propane\nbutane", 2: "petrol\ndiesel"}), ("IIB", {1: "ethylene\nethanol", 3: "diethyl\nether"}), ("IIC", {0: "hydrogen", 1: "acetylene", 5: "carbon\ndisulfide"}))
for i, (s, d) in enumerate(g):
    y = 23 + 20 * i; f.text(13, y + 13, s, 8, bold=True)
    for k in range(6): f.box(33.6 + 37.6 * k, y, 36.8, 19, d.get(k, ""), "g" if k in d else "w", 6.7, lw=.5)
f.arrow(27, 24, 27, 82, .8); f.text(131, 92, "right and down: easier to ignite, stricter equipment", 7.2, ital=True); f.save("58B-03")

f = Fig()
def case(x: float, y: float, k: str):
    lw = {"d": 3, "t": 2}.get(k, 1); fl = {"m": "gg", "q": "dots", "o": "g"}.get(k, "w"); f.rect(x - 14, y - 9, 28, 18, fl, lw)
    if k not in "ei": f.raw(f'<path transform="translate({x},{y}) scale(.48)" d="M0,-9 L2,-3 L9,-4 L4,0 L8,6 L1,3 L-3,9 L-3,2 L-9,1 L-4,-2 L-6,-8 L-1,-4 Z" fill="white" stroke="black" stroke-width="1.6"/>')
    if k == "d": f.arrow(x + 5, y, x + 24, y, .8, 1)
    if k == "p": [f.arrow(x - 24, y + d, x - 15, y + d, .8) for d in (-5, 5)]; f.text(x + 10, y - 3, "+", 8)
    if k == "e": f.line(x - 8, y, x + 8, y, 2); f.circle(x - 8, y, 2.4, "w"); f.circle(x + 8, y, 2.4, "w")
    if k == "i": f.zigzag(x - 10, y, x + 10, y)
for i, (k, s, t) in enumerate((("d", "d  flameproof", "holds the\nexplosion inside"), ("e", "e  increased safety", "no sparks,\nlarge clearances"), ("i", "i  intrinsic safety", "too little energy\nto ignite"), ("p", "p  pressurized", "clean gas keeps\nvapor out"), ("m", "m  encapsulated", "cast in\nresin"), ("o", "o  liquid", "under\noil"), ("q", "q  powder", "filled with\nquartz sand"), ("t", "t  dust-tight", "enclosure for\ndust zones"))):
    x, y = 32 + 66 * (i % 4), 11.5 + 47.5 * (i // 4); case(x, y, k); f.text(x, y + 17, s, 6.8, bold=True); f.text(x, y + 24.2, t, 6.1)
f.save("58B-04")

f = Fig(); f.line(10, 20, 26, 20, 1); f.rect(26, 16, 18, 8, "w", 1); f.line(26, 20, 44, 20, .7); f.text(35, 12, "fuse", 7); f.line(44, 20, 88, 20, 1); f.rect(88, 16, 24, 8, "w", 1); f.text(100, 12, "300 Ω", 7); f.line(112, 20, 158, 20, 1); f.line(10, 68, 158, 68, 1); f.line(66, 20, 66, 38, 1); f.poly([(59, 50), (73, 50), (66, 38)], 1, 0, "w", True); f.line(59, 36, 59, 38, 1); f.line(59, 38, 73, 38, 1); f.line(73, 38, 73, 40, 1); f.line(66, 50, 66, 68, 1); f.dot(66, 20, 1.6); f.dot(66, 68, 1.6); f.text(80, 47, "28 V", 7.2, "s")
f.line(66, 68, 66, 74, 1); [f.line(66 - w_, 74 + 2.6 * k, 66 + w_, 74 + 2.6 * k, 1) for k, w_ in enumerate((7, 4.5, 2))]
f.line(126, 6, 126, 84, .8, 1); f.box(158, 14, 26, 60, "sensor", "w", 7); f.text(62, 92, "safe area", 7.2, ital=True); f.text(158, 92, "hazardous area", 7.2, ital=True)
I = 28 / 300; P = 28 * I / 4; print("barrier", I, P)
for i, s in enumerate(("*U*_o = 28 V", f"*I*_o = {I * 1000:.0f} mA", f"*P*_o = {P:.2f} W")): f.text(194, 26 + 15 * i, s, 7.8, "s")
f.text(194, 72, "cable C and L", 7.2, "s"); f.text(194, 81, "count, too", 7.2, "s"); f.save("58B-05")

f = Fig()
def x_58b_06(v: float):
    return 98 + (log10(v) + 2) * 38
paper_x = x_58b_06
for k in range(-2, 3): f.line(paper_x(10.0 ** k), 4, paper_x(10.0 ** k), 75, .35, 2); f.text(paper_x(10.0 ** k), 84, f"{10.0 ** k:g}", 7)
def body(u: float):
    return .5 * 150e-12 * u * u * 1000
print("body spark mJ", body(2000), body(10000))
for i, (s, lo, hi, fl) in enumerate((("hydrogen, acetylene", .017, .02, "k"), ("ethylene", .07, .085, "k"), ("petrol, propane", .2, .3, "k"), ("flour, plastic dust", 1, 100, "g"), ("person at 2 kV", body(2000), 0, "o"), ("person at 10 kV", body(10000), 0, "o"))):
    y = 11 + 11.5 * i; f.text(93, y + 2.5, s, 7.2, "e", ital=fl == "o")
    if fl == "o": f.circle(paper_x(lo), y, 3, "w", 1.2); f.text(paper_x(lo) + 7, y + 2.5, f"{lo:.1f} mJ", 7, "s")
    else: f.rect(paper_x(lo), y - 3.4, max(paper_x(hi) - paper_x(lo), 4), 6.8, fl, .7)
f.text(174, 93, "energy that ignites [mJ]", 7.4); f.save("58B-06")

f = Fig(); table(f, ((6, "class"), (36, "what burns"), (134, "put out with")), (("A", "wood, paper, fabric", "water, foam, powder"), ("B", "petrol, solvent, plastic melt", "foam, CO₂, powder"), ("C", "gas", "close the valve, powder"), ("D", "magnesium, aluminum", "special powder, dry sand"), ("F", "cooking oil", "wet chemical, never water"), ("–", "live electrical device", "switch off, then CO₂"), ("L", "lithium-ion battery", "much water: cool for hours")), y=8, step=11.6, size=7.2); f.save("58B-07")

# ---- 58C
f = Fig(WIDE); l = ("burst", "flame", "cylinder", "skull", "flame", "flame", "flame", "flame", "oxidizer", "flame", "skull", "bio", "trefoil", "corrosion", None, "battery")
class DiamondStyle(TypedDict, total=False):
    fill: Fill
    lower: Fill
    stripes: str

D: tuple[tuple[str, str, str, DiamondStyle], ...] = (("1", "explosives", "orange", {}), ("2.1", "flammable gas", "red", {}), ("2.2", "other gas", "green", {}), ("2.3", "toxic gas", "white", {}), ("3", "flammable liquid", "red", {}), ("4.1", "flammable solid", "white, red", {"stripes": "all"}), ("4.2", "self-heating", "white, red", {"lower": "g"}), ("4.3", "dangerous wet", "blue", {"fill": "g"}),
     ("5.1", "oxidizer", "yellow", {}), ("5.2", "organic peroxide", "red, yellow", {"lower": "l"}), ("6.1", "toxic", "white", {}), ("6.2", "infectious", "white", {}), ("7", "radioactive", "yellow, white", {"lower": "w"}), ("8", "corrosive", "white, black", {"lower": "k"}), ("9", "other hazards", "white, black", {"stripes": "half"}), ("9A", "lithium battery", "white, black", {"stripes": "half"}))
for i, ((num, t, c, kw), p) in enumerate(zip(D, l)):
    x, y = 34 + 67.3 * (i % 8), 19.8 + 54.5 * (i // 8); r = 19.5
    name = p
    if num == "4.1": f.poly([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], 1.2, 0, "w", True); diamond(f, x, y, r, None, "", **kw); f.circle(x, y - 3, 8.5, "w", 0); picto(f, "flame", x, y - 3, .75); f.text(x, y + r - 6, num, 6.8, bold=True, bg=True)
    else:
        diamond(f, x, y, r, name if num != "9A" else None, "" if num == "8" else num.replace("9A", "9"), s=.68, dy=-5.6, **kw)
        if num == "8": f.raw(f'<text x="{x}" y="{y + r - 5}" font-family="Libertinus Serif" font-size="7.4" font-weight="bold" text-anchor="middle" fill="white">8</text>')
        if num == "9A": picto(f, "battery", x, y + 2.5, .72)
    f.text(x, y + r + 6.2, t, 6.6, bold=True); f.text(x, y + r + 12.6, c, 6.2, ital=True)
f.save("58C-01")

f = Fig(); f.rect(10, 8, 78, 50, "g", 2.4); f.line(10, 33, 88, 33, 2.4); f.text(49, 27, "33", 17, bold=True); f.text(49, 52, "1203", 17, bold=True); f.text(49, 70, "orange plate on a truck", 7.2, ital=True); f.text(49, 80, "33: highly flammable", 7.2); f.text(49, 89, "1203: petrol", 7.2)
table(f, ((108, "digit"), (136, "danger")), (("2", "gas escapes"), ("3", "flammable liquid"), ("4, 5", "flammable solid, oxidizing"), ("6, 8", "toxic, corrosive"), ("9", "violent reaction"), ("33", "doubled: stronger"), ("X", "never use water")), y=9, step=11.6, size=7.3); f.save("58C-02")

f = Fig(); table(f, ((6, "UN 38.3 test"), (96, "simulates")), (("T.1, T.2", "low pressure in flight; heat and cold"), ("T.3, T.4", "vibration; shock"), ("T.5, T.6", "short circuit; impact or crush"), ("T.7, T.8", "overcharge; forced discharge")), y=8, step=11.4, size=7.3)
table(f, ((6, "number"), (58, "alone"), (100, "with equipment"), (176, "example")), (("li-ion", "UN 3480", "UN 3481", "5 Ah · 3.6 V = 18 Wh"), ("li-metal", "UN 3090", "UN 3091", "button cell")), y=66, step=11.4, size=7.3); f.save("58C-03")

f = Fig()
for i, (p, s, t) in enumerate((("burst", "explosive", "H200"), ("flame", "flammable", "H224"), ("oxidizer", "oxidizing", "H271"), ("cylinder", "gas pressure", "H280"), ("corrosion", "corrosive", "H314"), ("skull", "acute toxic", "H300"), ("mark", "irritant", "H315"), ("health", "long-term harm", "H350"), ("nature", "environment", "H410"))):
    x, y = (28 + 52 * i, 16) if i < 5 else (54 + 52 * (i - 5), 62); f.poly([(x, y - 14), (x + 14, y), (x, y + 14), (x - 14, y)], 1.4, 0, "w", True); picto(f, p, x, y, .62); f.text(x, y + 21, s, 6.8, bold=True); f.text(x, y + 28.5, t, 6.4)
f.save("58C-04")

f = Fig(); table(f, ((6, "class"), (40, "power, visible beam"), (132, "danger")), (("1", "enclosed or very weak", "safe in normal use"), ("2", "up to 1 mW", "blink reflex protects"), ("3R", "up to 5 mW", "low risk; do not stare"), ("3B", "up to 500 mW", "direct beam injures the eye"), ("4", "above 500 mW", "stray light, skin, fire")), y=9, step=12.4, size=7.4); f.text(131, 85, "1M, 2M: dangerous when viewed through a lens or telescope", 7.2, ital=True); f.save("58C-05")

f = Fig(); a = f.axes(34, 8, 128, 60, (80, 110), (.02, 10), "sound level [dB(A)]", "time per day [h]", [80, 85, 90, 95, 100, 105, 110], [(.1, "0.1"), (1, "1"), (8, "8")], logy=True); a.curve(lambda L_: 8 * 2 ** (-(L_ - 85) / 3), 84, 110, 1.6); a.dots([(85, 8), (100, 8 * 2 ** -5)], 2.2); a.text(100.6, .34, "15 min")
for i, (s, t) in enumerate((("80", "offer ear protection"), ("85", "must wear it"), ("87", "never exceed at the ear"))): f.text(172, 18 + 21 * i, f"{s} dB(A)", 7.6, "s", bold=True); f.text(172, 27.5 + 21 * i, t, 7.2, "s")
f.text(172, 84, "+3 dB = double energy", 7.2, "s", ital=True); f.save("58C-06")

f = Fig(); a = f.graph((0, 60), (0, 1.5), "time [min]", "gas share [%]", [0, 15, 30, 45, 60], [0, .5, 1, 1.5]); room_volume, gas_release = 30, .3
for Q, d in ((20, 1), (60, 0)): a.curve(lambda t, *, Q = Q: 100 * gas_release / Q * (1 - exp(-Q * t / 60 / room_volume)), dash=d, w=1.5); print("vent", Q, 100 * gas_release / Q)
a.hline(1, 2, .8); a.text(59, 1.05, "limit 1% = 25% of lower limit of hydrogen", "e"); a.text(41, .68, "20 m³/h", "e"); a.text(46, .22, "60 m³/h", "s"); a.text(1, 1.33, "room 30 m³, leak 0.3 m³/h", "s"); f.save("58C-07")
