"""Draw the fluid mechanics figures 24A and 24B."""

from __future__ import annotations

import random
from collections.abc import Callable
from math import cos, log10, pi, sin, sqrt, tan

from figkit import WIDE, Fig, span

rng = random.Random(7)

# ---- 24A
f = Fig()
y0, yb = 28, 74
f.poly([(14, y0), (30, y0), (30, 64), (48, 64), (38, y0), (84, y0), (74, 64), (92, 64), (92, y0), (102, y0), (102, yb), (14, yb)], 0, 0, "g", True)
f.poly([(14, 16), (14, yb), (102, yb), (102, 16)], 1.3); f.poly([(30, 16), (30, 64), (48, 64), (36, 16)], 1.3); f.poly([(86, 16), (74, 64), (92, 64), (92, 16)], 1.3)
for x, paper_x in ((14, 30), (39, 83), (92, 102)):
    f.line(x, y0, paper_x, y0, .9)
f.arrow(114, y0, 114, 69, .8, both=True, s=4); f.line(102, y0, 118, y0, .4, 1); f.line(14, 69, 118, 69, .6, 1); f.text(119, 50, "*h*", 9, "s"); f.text(58, 88, "*p* equal along the dashed line", 7.2); f.text(61, 11, "*p*_0", 8.5)
f.poly([(188, 14), (188, 70)] + [(203 - 15 * cos(t), 70 + 12 * sin(t)) for t in span(0, pi, 20)] + [(218, 70), (218, 14)], 10.4)
f.b.append('<path d="M188 13V70' + "".join(f"L{203 - 15 * cos(t):.2f} {70 + 12 * sin(t):.2f}" for t in span(0, pi, 20)) + 'V13" fill="none" stroke="white" stroke-width="8.4"/>')
f.b.append('<path d="M188 56V70' + "".join(f"L{203 - 15 * cos(t):.2f} {70 + 12 * sin(t):.2f}" for t in span(0, pi, 20)) + 'V34" fill="none" stroke="#bbb" stroke-width="8.4"/>')
f.line(183.8, 56, 192.2, 56, .9); f.line(213.8, 34, 222.2, 34, .9); f.line(192, 56, 238, 56, .4, 1); f.line(222, 34, 238, 34, .4, 1); f.arrow(234, 34, 234, 56, .8, both=True, s=4); f.text(239, 48, "Δ*h*", 8.5, "s"); f.text(188, 9, "*p*_1", 8.5); f.text(218, 9, "*p*_2", 8.5); f.text(203, 66, "ρ_m", 8.5)
f.save("24A-01")

f = Fig()
f.poly([(40, 40), (40, 80), (188, 80), (188, 40), (120, 40), (120, 70), (58, 70), (58, 40)], 0, 0, "g", True)
f.poly([(40, 16), (40, 80), (188, 80), (188, 16)], 1.6); f.poly([(58, 16), (58, 70), (120, 70), (120, 16)], 1.6)
f.rect(41, 34, 16, 7, "gg", .9); f.rect(121, 34, 66, 7, "gg", .9); f.line(49, 34, 49, 20, 2); f.arrow(49, 4, 49, 20, 1.3); f.text(55, 11, "*F*_1", 9, "s"); f.rect(138, 18, 32, 16, "w", .9); f.text(154, 29, "load", 7.5); f.arrow(154, 18, 154, 3, 2.6, s=7); f.text(161, 11, "*F*_2 = 10 *F*_1", 8.5, "s")
f.arrow(30, 34, 30, 60, .8, s=4); f.text(26, 50, "*s*_1", 8.5, "e"); f.arrow(198, 41, 198, 34, .8, s=4); f.text(203, 41, "*s*_2 = *s*_1/10", 8.5, "s"); f.text(89, 78, "oil at pressure *p*", 7.5); f.text(49, 91, "area *A*_1", 7.5); f.text(154, 91, "area *A*_2 = 10 *A*_1", 7.5)
f.save("24A-02")

f = Fig()
b_, hh, dr, zG = 74, 40, 22, 11
BM = b_ ** 2 / (12 * dr); wl = 46
assert dr / 2 + BM > zG
for cx, th, lab in ((66, 0, "upright"), (190, 18, "tilted by 18°")):
    f.rect(cx - 56, wl, 112, 30, "l", 0)
    a = th * pi / 180
    def P(x: float, z: float, *, a: float = a, cx: float = cx):
        return (cx + x * cos(a) + (z - dr) * sin(a), wl + x * sin(a) - (z - dr) * cos(a))
    f.poly([P(-b_ / 2, hh), P(-b_ / 2, 0), P(b_ / 2, 0), P(b_ / 2, hh)], 0, 0, "w", True)
    f.poly([P(-b_ / 2, dr - b_ / 2 * tan(a)), P(-b_ / 2, 0), P(b_ / 2, 0), P(b_ / 2, dr + b_ / 2 * tan(a))], 0, 0, "g", True)
    f.poly([P(-b_ / 2, hh), P(-b_ / 2, 0), P(b_ / 2, 0), P(b_ / 2, hh)], 1.3); f.line(cx - 56, wl, cx + 56, wl, .9)
    G, B, M = P(0, zG), P(b_ ** 2 * tan(a) / (12 * dr), dr / 2 + b_ ** 2 * tan(a) ** 2 / (24 * dr)), P(0, dr / 2 + BM)
    f.arrow(*G, G[0], 91, 1.3); f.arrow(B[0], 92, B[0], B[1] + 2, 1.3) if th else f.arrow(B[0] + 12, 91, B[0] + 12, 62, 1.3)
    if th:
        f.line(*B, *M, .6, 1); f.line(*P(0, 0), *P(0, hh + 6), .4, 3); f.dot(*M, 1.8); f.text(M[0] - 5, M[1] - 2, "*M*", 8.5, "e"); f.text(G[0] - 4, G[1] + 3, "*G*", 8.5, "e"); f.text(B[0] + 4, B[1] + 3, "*B*", 8.5, "s"); f.dot(*B, 1.8)
    else:
        f.text(G[0] - 4, G[1] + 3, "*G*", 8.5, "e"); f.text(G[0] - 5, 90, "weight", 7.5, "e"); f.text(B[0] + 17, 90, "*F*_B", 8.5, "s")
    f.dot(*G, 1.8); f.text(cx, 10, lab, 7.5, bold=True)
f.save("24A-03")

f = Fig()
cy = 42
wall = [(14, 28), (110, 28), (142, 14), (248, 14)]
f.poly([(14, cy - 28), (110, cy - 28), (142, cy - 14), (248, cy - 14)], 1.5); f.poly([(14, cy + 28), (110, cy + 28), (142, cy + 14), (248, cy + 14)], 1.5)
f.rect(30, cy - 27.2, 18, 54.4, "g", .6, 1); f.rect(156, cy - 13.2, 72, 26.4, "g", .6, 1)
f.arrow(30, cy, 48, cy, 1.6); f.arrow(156, cy, 228, cy, 1.6); f.text(53, cy + 3, "*c*_1", 9, "s"); f.text(192, cy - 18, "*c*_2 = 4 *c*_1", 8.5); f.arrow(90, cy - 28, 90, cy + 28, .6, both=True, s=3); f.text(94, cy + 12, "*D*", 8.5, "s"); f.arrow(148, cy - 14, 148, cy + 14, .6, both=True, s=3); f.text(145, cy + 24, "*D*/2", 8.5, "s")
f.text(131, 88, "gray: the same volume passes each section in the same time", 7.5, ital=True)
f.save("24A-04")

f = Fig()
D1, D2 = 13, 7.8; cy = 70; r2 = (D1 / D2) ** 4; kk = 3.2; top = 10
def R(x: float):
    return D1 if x < 46 or x > 116 else D2 if 66 <= x <= 78 else (D1 + (D2 - D1) * (1 - cos(pi * (x - 46) / 20)) / 2 if x < 66 else D2 + (D1 - D2) * (1 - cos(pi * (x - 78) / 38)) / 2)
f.poly([(x, cy - R(x)) for x in span(10, 146, 90)] + [(x, cy + R(x)) for x in span(146, 10, 90)], 0, 0, "g", True)
f.poly([(x, cy - R(x)) for x in span(10, 146, 90)], 1.4); f.poly([(x, cy + R(x)) for x in span(10, 146, 90)], 1.4)
f.line(10, top, 146, top, .7, 1); f.text(150, top + 2.5, "energy line", 7.2, "s", ital=True)
for x, hd in ((32, kk), (72, kk * r2), (134, kk + 3)):
    f.rect(x - 3, top - 4, 6, cy - R(x) - top + 4.6, "w", 0); f.rect(x - 3, top + hd, 6, cy - R(x) - top - hd + 1, "g", 0); f.line(x - 3, top - 4, x - 3, cy - R(x), .8); f.line(x + 3, top - 4, x + 3, cy - R(x), .8); f.line(x - 3, top + hd, x + 3, top + hd, .8)
f.arrow(14, cy, 30, cy, 1.3); f.arrow(52, cy, 52 + 16 * (D1 / D2) ** 2, cy, 1.3); f.arrow(82, top, 82, top + kk * r2, .7, both=True, s=3); f.text(86, 28, "½*c*_2^2/*g*", 8, "s"); f.text(38, 92, "slow", 7.5); f.text(72, 92, "fast", 7.5)
x = 176; f.path(f"M{x + 71} 22V58.2H{x + 12}Q{x + 7} 58.2 {x + 7} 55Q{x + 7} 51.8 {x + 12} 51.8H{x + 64.6}V22", .9, 0, "w"); f.path(f"M{x + 8} 55H{x + 67.8}V26", 2, 0)
f.b.append(f'<path d="M{x + 7} 55H{x + 67.8}V24" fill="none" stroke="#bbb" stroke-width="2.6"/>')
for yy in (40, 70):
    f.arrow(x - 6, yy, x + 24, yy, .8)
f.arrow(x - 10, 55, x + 4, 55, .8); f.text(x + 11, 34, "static *p*", 7.5, "s"); f.arrow(x + 36, 37, x + 40, 50, .5, s=3); f.text(x + 34, 82, "stops here: *p*_0", 7.5, "m"); f.arrow(x + 8, 75, x + 8, 60, .5, s=3); f.text(x + 67, 19, "Pitot tube", 7.5, "m", bold=True)
f.save("24A-05"); print("Venturi velocity head ratio", round(r2, 2))

f = Fig()
turn = 120 * pi / 180; cx, cy, r = 92, 38, 26
f.rect(14, 5, 22, 18, "g", .9); f.poly([(36, 5), (46, 9), (46, 15), (36, 23)], .9, 0, "g", True)
tail = [(cx + r * sin(t), cy - r * cos(t)) for t in span(0, turn, 40)]
ex, ey = tail[-1]; ux, uy = cos(turn), sin(turn)
f.poly([(46, 12)] + tail + [(ex + 34 * ux, ey + 34 * uy)], 7) ; f.b.append('<path d="M46 12L' + "L".join(f"{x:.2f} {y:.2f}" for x, y in tail) + f'L{ex + 34.4 * ux:.2f} {ey + 34.4 * uy:.2f}" fill="none" stroke="#ddd" stroke-width="5.4"/>')
f.poly([(cx + (r + 5) * sin(t), cy - (r + 5) * cos(t)) for t in span(-.25, turn + .1, 40)], 2.6)
f.arrow(54, 12, 78, 12, 1.2); f.text(62, 26, "*c*_1", 8.5); f.arrow(ex + 8 * ux, ey + 8 * uy, ex + 30 * ux, ey + 30 * uy, 1.2); f.text(ex + 32 * ux - 10, ey + 24 * uy, "*c*_2", 8.5, "e"); f.text(126, 24, "vane", 7.5, "s", ital=True)
paper_x, Y, L = 176, 26, 46
f.arrow(paper_x + 10, Y, paper_x + 10 + L, Y, 1.3); f.text(paper_x + 30, Y - 5, "*c*_1", 8.5); f.arrow(paper_x + 10, Y, paper_x + 10 + L * ux, Y + L * uy, 1.3); f.text(paper_x - 9, Y + 24, "*c*_2", 8.5, "e"); f.arrow(paper_x + 10 + L, Y, paper_x + 10 + L * ux, Y + L * uy, 1.6, 1); f.text(paper_x + 32, Y + 32, "*c*_2 − *c*_1:", 8, "s"); f.text(paper_x + 32, Y + 42, "force on fluid", 7.5, "s", ital=True)
f.save("24A-06")

f = Fig(WIDE)
s, vh, lv1, lv2, yp = .04, 4.0, 74.0, 31.0, 66.0
e0 = lv1 + .5 * vh; e1 = e0 + s * 110; loss_v = 6.0; e3 = lv2 - vh; e2 = e3 - s * (440 - 172) - loss_v; xv = 330
f.rect(20, lv1, 66, 28, "g", 0); f.poly([(20, 62), (20, 102), (86, 102), (86, 62)], 1.4); f.line(20, lv1, 86, lv1, .9); f.rect(440, lv2, 66, 45, "g", 0); f.poly([(440, 18), (440, 76), (506, 76), (506, 18)], 1.4); f.line(440, lv2, 506, lv2, .9)
f.poly([(86, 95), (112, 95), (112, yp), (148, yp)], 4.4); f.poly([(170, yp), (440, yp)], 4.4)
f.b.append(f'<path d="M85 95H112V{yp}H148M170 {yp}H441" fill="none" stroke="#ddd" stroke-width="2.8"/>')
f.poly([(xv - 7, yp - 5), (xv + 7, yp + 5), (xv + 7, yp - 5), (xv - 7, yp + 5)], .9, 0, "w", True); f.text(xv, yp + 15, "valve", 7.5)
f.poly([(86, lv1), (86, e0), (159, e1), (159, e2), (xv - 6, e2 + s * (xv - 6 - 170)), (xv + 6, e2 + s * (xv - 6 - 170) + loss_v), (440, e3)], 1.5)
f.circle(159, yp, 11, "w", 1.2); f.poly([(154, yp - 6), (154, yp + 6), (168, yp)], .9, 0, "gg", True); f.text(131, yp - 6, "pump", 7.5)
f.poly([(86, e0 + vh), (156, e1 + vh)], .9, 1); f.poly([(162, e2 + vh), (170, e2 + vh), (xv - 6, e2 + vh + s * (xv - 6 - 170)), (xv + 6, e2 + vh + s * (xv - 6 - 170) + loss_v), (440, lv2)], .9, 1)
f.line(170, e2, 436, e2, .5, 2); f.arrow(425, e2, 425, e3 - .6, .8, both=True, s=3); f.text(420, 17, "*h*_L", 8.5, "e"); f.line(159, e1, 196, e1, .5, 2); f.arrow(186, e2 + .6, 186, e1, .8, both=True, s=4); f.text(191, 58, "*h*_p", 9, "s")
f.text(206, 42, "energy line *H* (solid), pressure line one velocity head below (dashed)", 7.5, "s"); f.text(53, 92, "*H*_1", 8.5); f.text(473, 56, "*H*_2", 8.5); f.arrow(222, 98, 133, 88, .6, s=3); f.text(226, 101, "pressure line below the pipe: suction", 7.5, "s", ital=True)
print("energy line at pump outlet y =", round(e2, 1)); f.save("24A-07")

# ---- 24B
f = Fig()
f.rect(14, 74, 100, 8, "h1", .8); f.line(14, 74, 114, 74, 1.4); f.rect(14, 14, 100, 8, "gg", .9); f.arrow(114, 18, 136, 18, 1.4); f.text(130, 12, "*U*", 8.5)
f.rect(14.5, 22, 99, 52, "l", 0); f.line(34, 74, 84, 22, .8, 1)
for y in (32, 42, 52, 62):
    f.arrow(34, y, 34 + 50 * (74 - y) / 52, y, 1)
f.line(34, 22, 34, 74, .6); f.text(64, 91, "fixed plate", 7.5); f.text(92, 58, "*c*(*y*)", 8.5, "s"); f.arrow(24, 74, 24, 44, .7, s=4); f.text(20, 56, "*y*", 8.5, "e")
a = f.axes(168, 9, 84, 62, (0, 1), (0, 1), "", "", (), (), False); f.text(210, 82, "velocity gradient", 7.5); f.text(161, 40, "shear stress τ", 7.5, rot=-90)
a.curve(lambda x: .75 * x, w=1.5); a.curve(lambda x: .85 * x ** .45, dash=1); a.curve(lambda x: .95 * x ** 2.2, dash=2); a.curve(lambda x: .32 + .45 * x, w=.8)
a.text(.52, .30, "Newton", bg=True);
a.text(.04, .92, "paint, blood (dashed)"); a.text(.03, .42, "grease", size=6.8, bg=True); a.text(.98, .06, "starch in water", "e", 6.8)
f.save("24B-01")

f = Fig()
for y, lam in ((22, 1), (64, 0)):
    f.rect(14, y - 11, 116, 22, "l", 0); f.line(14, y - 11, 130, y - 11, 1.3); f.line(14, y + 11, 130, y + 11, 1.3); f.path(f"M4 {y - 1.5}L22 {y}", 1.6)
    if lam:
        f.line(22, y, 126, y, 1.5)
    else:
        for k in range(7):
            w = [rng.uniform(-1, 1) for _ in range(8)]
            f.poly([(x, y + (min(1, (x - 34) / 40) if x > 34 else 0) * 8 * sum(w[j] * sin((x - 34) / (4.0 + 1.8 * j) + j * w[j] * 3) for j in range(8)) / 2.8) for x in span(22, 126, 90) if 1], .5)
f.text(72, 8, "Re < 2300: dye stays a thread", 7.5); f.text(72, 49, "Re > 4000: eddies mix it", 7.5) ; f.text(72, 87, "dye in a glass pipe", 7.5, ital=True)
def yy_24b_02(r: float):
    return 40 - 28 * r
yy = yy_24b_02
f.line(158, 12, 250, 12, 1.3); f.line(158, 68, 250, 68, 1.3); f.line(166, 12, 166, 68, .6); f.line(158, 40, 250, 40, .4, 3)
mean = 34; f.poly([(166 + mean * 2 * (1 - r * r), yy(r)) for r in span(-1, 1, 60)], 1.4); f.poly([(166 + mean * 1.2245 * (1 - abs(r)) ** (1 / 7), yy(r)) for r in span(-1, 1, 400)], 1.2, 1); f.line(166 + mean, 12, 166 + mean, 68, .6, 2)
f.text(236, 25, "laminar", 7.5, "m"); f.text(238, 56, "dashed:\nturbulent", 7.2); f.text(200, 78, "mean velocity", 7.5)
f.save("24B-02")


def colebrook(re: float, k: float):
    x = 6.0
    for _ in range(40):
        x = -2 * log10(k / 3.7 + 2.51 * x / re)
    return 1 / x ** 2


assert abs(colebrook(1e5, 1e-3) - .0222) < .0001 and abs(colebrook(1e5, 0) - .0180) < .0001
f = Fig(WIDE)
a = f.axes(40, 4, 420, 82, (600, 1e8), (.0058, .1), "Reynolds number Re", "", [(10.0 ** e, f"10^{e}") for e in range(3, 9)], ((.01, "0.01"), (.02, "0.02"), (.03, "0.03"), (.05, "0.05"), (.1, "0.1")), logx=True, logy=True)
f.text(12, 45, "friction factor *f*_D", 7.5, rot=-90); f.rect(a.X(2300), a.y, a.X(4000) - a.X(2300), a.h, "g", 0)
a.curve(lambda r: 64 / r, 640, 2300, 1.6); a.text(660, .0165, "laminar:\n64/Re"); a.text(3050, .0068, "transition", "m", 7.2, ital=True)
for k, s in ((.05, "0.05"), (.02, "0.02"), (.005, "0.005"), (.001, "0.001"), (1e-4, "0.0001"), (1e-5, "0.00001"), (0, "smooth")):
    a.curve(lambda r, *, k = k: colebrook(r, k), 4000, 1e8, 1.6 if k == 0 else 1.1); y = a.Y(colebrook(1e8, k)); f.text(464, y + 2.4, s, 7.2, "s")
f.text(533, 45, "relative roughness *k*_s/*D*", 7.5, rot=-90)
a.data([(200 / (k * sqrt(colebrook(1e12, k))), colebrook(1e12, k)) for k in [10 ** e for e in span(-5, log10(.05), 60)] if 200 / (k * sqrt(colebrook(1e12, k))) < 1e8], .9, 1); a.text(1.3e6, .083, "right of the dashed line: fully rough, *f*_D constant", "s", 7.2, ital=True)
f.save("24B-03")

f = Fig()
f.rect(14, 16, 116, 52, "l", 0); f.line(14, 16, 130, 16, 1.5); f.line(14, 68, 130, 68, 1.5); f.line(8, 42, 136, 42, .4, 3); f.line(40, 16, 40, 68, .6)
for r in (-.75, -.5, -.25, 0, .25, .5, .75):
    f.arrow(40, 42 + 26 * r, 40 + 64 * (1 - r * r), 42 + 26 * r, .9, s=4)
f.poly([(40 + 64 * (1 - r * r), 42 + 26 * r) for r in span(-1, 1, 50)], 1.4); f.arrow(24, 16, 24, 68, .7, both=True, s=4); f.text(20, 37, "*D*", 8.5, "e"); f.text(84, 81, "peak = twice the mean velocity", 7.5)
a = f.axes(178, 9, 74, 63, (.5, 2), (0, 16), "diameter D/D_0", "flow Q/Q_0", (.5, 1, 1.5, 2), (0, 4, 8, 12, 16))
a.curve(lambda d: d ** 4); a.dots([(1, 1), (2 ** .25, 2), (2, 16)], 2); a.text(1.9, 14.6, "×16", "e"); a.text(1.14, 3.2, "×2", "e")
f.save("24B-04")

f = Fig()
f.line(10, 14, 142, 14, 1.4); f.line(10, 74, 142, 74, 1.4); f.rect(58, 14, 6, 18, "k", 0); f.rect(58, 56, 6, 18, "k", 0)
for q in (-1, -.6, -.2, .2, .6, 1):
    pts = [(12, 44 + 27 * q), (30, 44 + 26 * q), (46, 44 + 19 * q), (61, 44 + 11.5 * q), (76, 44 + 9.4 * q), (100, 44 + 9.2 * q), (134, 44 + 9.8 * q)]
    f.path(f"M{pts[0][0]} {pts[0][1]:.2f}C30 {44 + 27 * q:.2f} 44 {44 + 21 * q:.2f} 61 {44 + 11.5 * q:.2f}C70 {44 + 9 * q:.2f} 86 {44 + 9.2 * q:.2f} 134 {44 + 9.8 * q:.2f}", .8)
for q in (-1, 1):
    f.arc(88, 44 + 20 * q, 6, 20 if q < 0 else 340, 320 if q < 0 else 40, .7, arrow=True)
f.text(28, 88, "*p*_1", 8.5); f.text(118, 88, "*p*_2", 8.5); f.text(61, 10, "*A*", 8.5); f.arrow(108, 34.6, 108, 53.4, .6, both=True, s=3); f.text(113, 47, "0.6 *A*", 8, "s", bg=True)
a = f.axes(184, 9, 68, 63, (0, 200), (0, 25), "Δp [bar]", "Q [L/min]", (0, 100, 200), (0, 10, 20))
def q_24b_05(dp: float, d: float):
    return .6 * pi / 4 * (d / 1000) ** 2 * sqrt(2 * dp * 1e5 / 870) * 6e4
orifice_flow = q_24b_05
a.curve(lambda x: orifice_flow(x, 2)); a.curve(lambda x: orifice_flow(x, 1), dash=1); a.text(95, 20.6, "⌀ 2 mm", "e"); a.text(130, 7.4, "⌀ 1 mm", "m"); print("orifice 2 mm at 100 bar:", round(orifice_flow(100, 2), 1), "L/min")
f.save("24B-05")

f = Fig()
a = f.graph((0, 2.5), (0, 50), "distance x from the leading edge [m]", "height [mm]", (0, .5, 1, 1.5, 2, 2.5), (0, 20, 40))
nu, U = 1.5e-5, 5
def dl(x: float):
    return 5000 * sqrt(nu * x / U)
def dt(x: float):
    return 370 * x ** .8 * (nu / U) ** .2
x0 = 1.5 - (dl(1.5) / (370 * (nu / U) ** .2)) ** 1.25
a.curve(dl, 0, 1.5); a.curve(lambda x: dt(x - x0), 1.5, 2.5); f.line(a.X(0), a.Y(0), a.X(2.5), a.Y(0), 2)
velocity_profiles: tuple[tuple[float, Callable[[float], float], float], ...] = (
    (.8, lambda e: 2 * e - 2 * e ** 3 + e ** 4, dl(.8)),
    (2.05, lambda e: e ** (1 / 7), dt(2.05 - x0)),
)
for x, g, d in velocity_profiles:
    paper_x = a.X(x); top = d + 9; f.line(paper_x, a.Y(0), paper_x, a.Y(top), .5); f.poly([(paper_x + 22 * (g(min(1, y / d)) if y > 0 else 0), a.Y(y)) for y in span(0, top, 60)], 1)
    for y in span(d * .25, top - 1, 3):
        f.arrow(paper_x, a.Y(y), paper_x + 22 * g(min(1, y / d)), a.Y(y), .7, s=3)
a.arrow(.05, 26, .3, 26, w=1.1); a.arrow(.05, 38, .3, 38, w=1.1); a.text(.36, 30, "*U*", size=9); a.vline(1.5, 2, .5); a.text(.65, 40, "laminar", "m"); a.text(1.95, 44, "turbulent", "m"); a.text(1.47, 32, "Re_x = 5·10^5", "e")
f.save("24B-06"); assert abs(dl(1.5) - 10.6) < .1

f = Fig()
x, y, w = 92, 22, 46
f.rect(x, y, w, w, "g", 1); f.poly([(x, y), (x + 12, y - 11), (x + w + 12, y - 11), (x + w, y)], .8, 0, "l", True); f.poly([(x + w, y), (x + w + 12, y - 11), (x + w + 12, y + w - 11), (x + w, y + w)], .8, 0, "l", True)
f.arrow(x - 40, y + 26, x, y + 26, 1.8, s=6); f.text(x - 22, y + 20, "*p*", 9); f.arrow(x + w + 34, y + 26, x + w + 7, y + 26, 1.1); f.text(x + w + 38, y + 25, "*p* − Δ*p*", 8.5, "s")
f.arrow(x + 6, y - 15, x + 44, y - 15, 1); f.text(x - 2, y - 12, "shear μ∇^2*c*", 8, "e"); f.arrow(x + 40, y + w + 6, x + 4, y + w + 6, 1); f.arrow(x + 23, y + 26, x + 23, y + 45, 1.4); f.text(x + 27, y + 41, "ρ*g*", 8.5, "s"); f.dot(x + 23, y + 26, 1.6)
f.text(131, 90, "mass × acceleration = pressure + friction + weight", 8, bold=True)
f.save("24B-07")
