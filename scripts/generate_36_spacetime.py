"""Draw special- and general-relativity figures (36A, 36B, 36C); every curve and position follows the card formula."""

from __future__ import annotations

from math import acos, acosh, asin, cos, cosh, degrees, exp, hypot, pi, sin, sqrt, tanh

from figkit import TALL, WIDE, Fig, Point, span

c, G, g0 = 299792458.0, 6.67430e-11, 9.80665
def gamma(b: float):
    return 1 / sqrt(1 - b * b)
assert abs(gamma(.6) - 1.25) < 1e-12 and abs(gamma(.8) - 5 / 3) < 1e-12

# ---- 36A-01 Light cone and two frames.
f = Fig(TALL)
f.text(128, 10, "Cause and effect: the light cone", 9, bold=True)
ox, oy, H = 128, 136, 92
f.poly([(14, 156), (62, 116), (244, 116), (196, 156)], .6, 0, "l", True)
f.poly([(ox, oy), (ox - H, oy + H), (ox + H, oy + H)], 0, 0, "w", True); f.poly([(ox, oy), (ox - H, oy - H), (ox + H, oy - H)], 0, 0, "w", True)
f.poly([(ox, oy), (ox - H, oy + H)] + [(ox + H * cos(t), oy + H + 17 * sin(t)) for t in span(pi, 0, 40)], 0, 0, "#e4e4e4", True)
f.poly([(ox, oy), (ox - H, oy - H)] + [(ox + H * cos(t), oy - H + 17 * sin(t)) for t in span(pi, 0, 40)], 0, 0, "#e4e4e4", True)
f.ellipse(ox, oy - H, H, 17, "w", .9)
for s1 in (-1, 1):
    for s2 in (-1, 1):
        f.line(ox, oy, ox + s1 * H, oy + s2 * H, 1.1)
f.poly([(ox + H * cos(t), oy + H + 17 * sin(t)) for t in span(0, pi, 40)], 1); f.poly([(ox + H * cos(t), oy + H - 17 * sin(t)) for t in span(0, pi, 40)], .6, 1)
f.arrow(ox, oy, ox, 18, .8); f.text(ox - 9, 24, "*ct*", 9); f.arrow(ox, oy, 250, oy, .8); f.text(254, oy + 3, "*x*", 9); f.arrow(ox, oy, 80, 176, .6, 1); f.text(75, 183, "*y*", 9)
wl = [(ox + 15 * sin((y - oy) / 38) - (y - oy) * .16 * (1 if y > oy else .3), y) for y in span(oy + 96, oy - 86, 60)]
f.flow(wl, 1.9); f.dot(ox, oy, 3.4)
f.text(ox + 4, 74, "future:\nwe can reach it", 7.6, "s"); f.text(ox - 33, 197, "past: it can\nhave reached us", 7.6); f.text(206, 128, "elsewhere", 7.6); f.text(57, 144, "no contact", 7.6, ital=True)
f.text(212, 72, "light ray, 45°", 7.5, "s"); f.line(210, 70, 188, 74, .5); f.text(190, 18, "world line of a person:", 7.5, "s"); f.text(190, 27, "steeper than 45°", 7.5, "s"); f.line(188, 18, 121, 52, .5); f.text(152, 152, "here and now", 7.5, "s", bold=True); f.line(150, 149, 131, 139, .5)
f.text(128, 266, "Everyone agrees on this cone, because *c* is the same for all.\nNothing that carries information leaves it.", 7.8); f.line(270, 4, 270, 292, .5)
f.text(408, 10, "Time and length depend on the observer", 9, bold=True)
be, ga = .5, gamma(.5); x0, y0, s = 306, 236, 74
def p_36a_01(x: float, t: float, *, x0: float = x0, y0: float = y0, s: float = s):
    return (x0 + s * x, y0 - s * t)
map_point = p_36a_01
f.arrow(*map_point(0, 0), *map_point(2.95, 0), 1.1); f.text(map_point(2.95, 0)[0] + 7, y0 + 3, "*x*", 9); f.arrow(*map_point(0, 0), *map_point(0, 2.9), 1.1); f.text(x0 - 9, map_point(0, 2.9)[1] + 6, "*ct*", 9)
f.arrow(*map_point(0, 0), *map_point(2.75, 2.75 * be), 1.1); f.text(map_point(2.75, 1.375)[0] + 7, map_point(2.75, 1.375)[1] - 1, "*x*′", 9); f.arrow(*map_point(0, 0), *map_point(2.8 * be, 2.8), 1.1); f.text(map_point(1.4, 2.8)[0] + 9, map_point(1.4, 2.8)[1] + 3, "*ct*′", 9)
f.line(*map_point(0, 0), *map_point(2.55, 2.55), .8, 1); f.text(map_point(2.6, 2.6)[0] - 4, map_point(2.6, 2.6)[1] - 3, "light", 7.5)
f.poly([map_point(x, sqrt(1 + x * x)) for x in span(0, 1.05, 40)], .6, 2); f.poly([map_point(sqrt(1 + t * t), t) for t in span(0, 1.05, 40)], .6, 2)
for q in ((1, 0), (0, 1), (ga, ga * be), (ga * be, ga)):
    f.circle(*map_point(*q), 2, "w", .9)
f.text(map_point(0, 1)[0] - 4, map_point(0, 1)[1] + 2.5, "1", 7.5, "e"); f.text(map_point(1, 0)[0], y0 + 10, "1", 7.5); f.text(map_point(ga, ga * be)[0] + 5, map_point(ga, ga * be)[1] + 8.5, "1′", 7.5); f.text(map_point(ga * be, ga)[0] - 8, map_point(ga * be, ga)[1] - 2, "1′", 7.5)
A, B = (1.3, 1.95), (2.5, 1.95)
def tp(e: Point):
    return ga * (e[1] - be * e[0])
assert tp(A) > tp(B)
f.line(*map_point(0, 1.95), *map_point(2.8, 1.95), .6, 2)
for e, lab in ((A, "A"), (B, "B")):
    q = (be * ga * tp(e), ga * tp(e)); f.line(*map_point(*e), *map_point(*q), .8, 3); f.dot(*map_point(*e), 3); f.dot(*map_point(*q), 1.8); f.text(map_point(*e)[0] + 6, map_point(*e)[1] - 5, lab, 9, bold=True)
f.text(map_point(0, 1.95)[0] + 3, map_point(0, 1.95)[1] - 3, "same *t*", 7.5, "s");
f.text(408, 254, "Frame *S*′ moves at 0.5 *c* and has its own axes and its own units (circles).", 7.8); f.text(408, 266, "A and B happen at the same time in *S*, but in *S*′ event B comes first:", 7.8); f.text(408, 278, "lines of equal *t*′ (dash-dot) run parallel to the *x*′ axis.", 7.8); f.text(408, 290, "Dotted curves: points with the same interval *s*^2 = ±1.", 7.8)
f.save("36A-01")

# ---- 36A-02 Lorentz factor.
f = Fig()
a = f.graph((0, 1), (0, 8), "speed *v*/*c*", "Lorentz factor *γ*", (0, .2, .4, .6, .8, 1), (1, 3, 5, 7))
a.curve(gamma, 0, .9921, count=500); a.vline(1, 1, .7); a.hline(1, 1, .5)
for b, s in ((.6, "1.25"), (.8, "1.67"), (.9, "2.29"), (.99, "7.09")):
    assert f"{gamma(b):.2f}" == s; a.dots([(b, gamma(b))], 2); a.text(b - .02, gamma(b) + .55, s, "e", 7.5)
a.text(.02, 1.5, "daily life: no effect", "s", 7.5, ital=True); a.text(.04, 6.5, "no mass can reach *c*:", "s", 7.5); a.text(.04, 5.3, "*γ* and the energy grow without limit", "s", 7.5); f.save("36A-02")

# ---- 36A-03 Light clock at 0.6 c.
f = Fig(); b, h = .6, 50; w = b * gamma(b) * h
def mirrors(x: float, y: float):
    f.rect(x - 12, y - 3, 24, 3, "k", 0); f.rect(x - 12, y + h, 24, 3, "k", 0)
mirrors(28, 18); f.arrow(26, 68, 26, 18, .9, s=4); f.arrow(30, 18, 30, 68, .9, s=4); f.text(28, 84, "clock at rest", 7.5); f.text(14, 46, "*c*Δ*τ*/2", 8, rot=-90)
paper_x = (84, 84 + w, 84 + 2 * w)
for x in paper_x: mirrors(x, 18)
f.arrow(paper_x[0], 68, paper_x[1], 18, 1.3, s=5); f.arrow(paper_x[1], 18, paper_x[2], 68, 1.3, s=5); f.line(paper_x[1], 18, paper_x[1], 68, .6, 1)
f.text(paper_x[0] + 11, 40, "*c*Δ*t*/2", 8, rot=-53); f.arrow(paper_x[0] + 1, 77, paper_x[1] - 1, 77, .6, both=True, s=3); f.text((paper_x[0] + paper_x[1]) / 2, 87, "*v*Δ*t*/2", 8); f.text(paper_x[1] + 4, 62, "*c*Δ*τ*/2", 7.5, "s")
assert abs(hypot(w, h) - gamma(b) * h) < 1e-9
f.text(184, 26, "the moving clock\nneeds the longer path,\nlight has the same speed:", 7.5, "s"); f.text(184, 62, "it ticks slower", 7.5, "s", bold=True); f.text(184, 80, "here 0.6 *c*: *γ* = 1.25", 7.5, "s", ital=True); f.save("36A-03")

# ---- 36A-04 Length contraction to scale.
f = Fig()
def rocket(x: float, y: float, L: float, r: float =6.5):
    q = L / 118
    f.poly([(x, y - r), (x + 92 * q, y - r)] + [(x + (92 + 26 * sin(t)) * q, y - r * cos(t)) for t in span(0, pi, 24)] + [(x, y + r)], .9, 0, "g", True); f.poly([(x, y - r), (x, y - r - 4), (x + 20 * q, y - r)], .8, 0, "gg", True); f.poly([(x, y + r), (x, y + r + 4), (x + 20 * q, y + r)], .8, 0, "gg", True)
    for k in range(4): f.ellipse(x + (34 + 15 * k) * q, y, 3 * q, 3, "w", .7)
for i, b in enumerate((0, .6, .8, .95)):
    y = 14 + 21.5 * i; l = 118 / gamma(b); rocket(16, y, l)
    if i: f.arrow(16 + l + 5, y, 16 + l + 5 + 26 * b, y, .9, s=4)
    f.text(172, y + 2.6, f"{b} *c*" if b else "at rest", 7.5, "s"); f.text(206, y + 2.6, f"*L* = {1 / gamma(b):.2f} *L*_0" if b else "*L*_0", 7.5, "s")
f.line(16, 6, 16, 90, .4, 2); f.line(134, 6, 134, 90, .4, 2); f.save("36A-04")

# ---- 36A-05 Twin paradox at 0.8 c.
f = Fig(); sx = 13.5; sy = 8.1; X0, Y0 = 34, 87
def p_36a_05(x: float, t: float):
    return (X0 + sx * x, Y0 - sy * t)
map_point = p_36a_05; b = .8
f.arrow(*map_point(0, 0), X0, 2, .7); f.arrow(*map_point(0, 0), *map_point(6.1, 0), .7); f.text(map_point(6.1, 0)[0] + 3, Y0 + 2.6, "distance [light-years]", 7.5, "s"); f.text(X0 - 25, 46, "time [years]", 7.5, rot=-90)
for t in (0, 5, 10): f.text(X0 - 5, map_point(0, t)[1] + 2.5, t, 7, "e")
f.text(map_point(4, 0)[0], Y0 - 3.5, "4", 7); f.line(map_point(4, 0)[0], Y0, map_point(4, 0)[0], Y0 - 2, .6)
f.line(*map_point(0, 0), *map_point(0, 10), 2); f.poly([map_point(0, 0), map_point(4, 5), map_point(0, 10)], 1.4)
tau = 10 / gamma(b); assert abs(tau - 6) < 1e-9
f.poly([map_point(0, 5 - 4 * b), map_point(4, 5)], .6, 2); f.poly([map_point(0, 5 + 4 * b), map_point(4, 5)], .6, 2)
for t in range(11): f.dot(*map_point(0, t), 2)
for k in range(7):
    t = k * gamma(b); f.circle(*map_point(b * t if t <= 5 else b * (10 - t), t), 2.2, "w", .9)
f.text(98, 14, "home (black dots): 10 years", 7.5, "s"); f.text(98, 26, "traveler (circles): 6 years", 7.5, "s", bold=True); f.text(98, 46, "turning point: the traveler", 7.5, "s"); f.text(98, 56, "changes to another frame, and", 7.5, "s"); f.text(98, 66, "“now” at home jumps (dotted)", 7.5, "s"); f.save("36A-05")

# ==== 36B-01 Velocity addition.
f = Fig()
a = f.graph((0, 1), (.5, 1.65), "speed *u*′ inside the ship [*c*]", "*u* seen outside [*c*]", (0, .25, .5, .75, 1), (.6, 1, 1.5))
a.f.rect(a.X(0), a.y, a.w, a.Y(1) - a.y, "l", 0); a.hline(1, 0, .7); a.curve(lambda u: (u + .6) / (1 + .6 * u)); a.curve(lambda u: u + .6, dash=1)
u = (.5 + .6) / 1.3; assert abs(u - .846) < 1e-3; a.dots([(.5, u)], 2.2); a.text(.52, u - .12, "0.5 *c* and 0.6 *c* give 0.85 *c*", "s", 7.5); a.text(.42, 1.2, "*u*′ + *v* (dashed): wrong here", "e", 7.5); a.text(.03, 1.45, "forbidden: faster than light", "s", 7.5, ital=True); f.save("36B-01")

# ---- 36B-02 Rapidity.
f = Fig()
a = f.graph((0, 3), (0, 1.1), "rapidity *y*", "speed *v*/*c*", (0, .5, 1, 1.5, 2, 2.5, 3), (0, .5, 1))
a.hline(1, 1, .6); a.curve(tanh); a.curve(lambda y: y, 0, 1.1, w=.7, dash=2)
for k in range(1, 6):
    y = .5 * k; f.line(a.X(y - .5), a.Y(tanh(y - .5)), a.X(y), a.Y(tanh(y - .5)), .6); f.arrow(a.X(y), a.Y(tanh(y - .5)), a.X(y), a.Y(tanh(y)) , .9, s=3.2)
a.dots([(.5 * k, tanh(.5 * k)) for k in range(6)], 2); a.text(1.25, .36, "equal pushes: each adds 0.5 to *y*,", "s", 7.5); a.text(1.25, .22, "but less and less to the speed", "s", 7.5); a.text(.71, .8, "Newton", "e", 7.5); f.save("36B-02")

# ---- 36B-03 Rocket with constant 1 g, turning around half way.
yr = 365.25 * 86400; T1 = c / g0 / yr; assert abs(T1 - .9687) < 1e-4
def dist(t: float):
    return 2 * T1 * (cosh(t / (2 * T1)) - 1)
def ship(x: float):
    return 2 * T1 * acosh(1 + x / (2 * T1))
f = Fig()
a = f.graph((0, 32), (.1, 1e8), "time on board [years]", "distance [light-years]", (0, 10, 20, 30), [(1, "1"), (1e2, "10^2"), (1e4, "10^4"), (1e6, "10^6"), (1e8, "10^8")], logy=True)
a.curve(dist, .8, 32); a.curve(lambda t: t, .8, 32, dash=1, w=.9)
for x, s, dx, dy in ( (26.7e3, "center of the Milky Way: 20", -.8, 1.4), (2.5e6, "Andromeda galaxy: 29", -.8, 1.4)):
    a.dots([(ship(x), x)], 2.2); a.text(ship(x) + dx, x * dy, s, "s" if dx > 0 else "e", 7.5)
a.dots([(ship(4.37), 4.37)], 2.2); a.text(.5, 900, "nearest star: 3.6", "s", 7.5); f.line(a.X(3), a.Y(500), a.X(3.5), a.Y(9), .5)
assert [round(ship(x), 1) for x in (4.37, 26.7e3, 2.5e6)] == [3.6, 19.8, 28.6]
a.text(31.5, .45, "light in the same number of years (dashed)", "e", 7.5); f.save("36B-03")

# ---- 36B-04 Energy and momentum.
f = Fig()
a = f.axes(34, 9, 106, 63, (0, 3), (0, 3.4), "momentum *pc* / *mc*^2", "energy / *mc*^2", (0, 1, 2, 3), (0, 1, 2, 3))
a.curve(lambda p: sqrt(1 + p * p)); a.curve(lambda p: p, dash=1); a.curve(lambda p: 1 + p * p / 2, 0, 2.19, dash=2); a.dots([(0, 1)], 2.2); a.text(.12, 2.75, "Newton\n(dotted)", "s", 7.2); a.text(1.55, .75, "photon:\nno mass", "s", 7.2); a.text(.12, .55, "rest", "s", 7.2)
x, y, l, W = 164, 74, 72, 52
f.poly([(x, y), (x + l, y), (x + l, y - W)], 1.2, 0, "l", True); f.poly([(x + l - 6, y), (x + l - 6, y - 6), (x + l, y - 6)], .6); f.text(x + l / 2, y + 11, "*pc*", 9); f.text(x + l + 4, y - W / 2 + 3, "*mc*^2", 9, "s"); f.text(x + l / 2 - 7, y - W / 2 - 7, "*E*", 9.5); f.text(200, 10, "right triangle", 7.5, ital=True); f.save("36B-04")

# ---- 36B-05 Speed against kinetic energy for an electron.
me = .51099895
f = Fig()
a = f.graph((0, 2), (0, 1.6), "kinetic energy of an electron [MeV]", "speed *v*/*c*", (0, .5, 1, 1.5, 2), (0, .5, 1, 1.5))
def sp(K: float):
    return sqrt(1 - 1 / (1 + K / me) ** 2)
a.hline(1, 0, .6); a.curve(sp, count=500); a.curve(lambda K: sqrt(2 * K / me), 0, .653, dash=1, count=400); a.dots([(.3, sp(.3)), (1, sp(1))], 2.2); assert abs(sp(.3) - .776) < 1e-3 and abs(sp(1) - .941) < 1e-3
a.text(.7, 1.42, "½*mv*^2 (dashed) passes *c*", "s", 7.5); a.text(.34, .54, "electron microscope, 300 kV: 0.78 *c*", "s", 7.5); a.text(1.02, .74, "1 MV: 0.94 *c*", "s", 7.5); a.text(1.98, .2, "more energy, hardly more speed", "e", 7.5, ital=True); f.save("36B-05")

# ---- 36B-06 Colliding beams against a fixed target.
mp, Eb = .93827209e-3, 6.8
Mc, Mf = 2 * Eb, sqrt(2 * mp ** 2 + 2 * Eb * mp); assert abs(Mf - .113) < 5e-4
f = Fig()
for y, t in ((24, "two beams"), (66, "fixed target")):
    f.text(14, y - 12, t, 7.8, "s", bold=True)
    f.node(26, y, 5.5, "p", "g", 7); f.arrow(33, y, 62, y, 1.4)
    f.node(116, y, 5.5, "p", "g", 7)
    if y < 40: f.arrow(109, y, 80, y, 1.4)
    f.text(47, y + 13, "6.8 TeV", 7.5); f.text(105, y + 13, "6.8 TeV" if y < 40 else "at rest", 7.5)
    for k in range(12): f.line(71 + 3 * cos(k * pi / 6), y + 3 * sin(k * pi / 6), 71 + 7 * cos(k * pi / 6), y + 7 * sin(k * pi / 6), .7) if y < 40 else None
f.line(138, 6, 138, 88, .5)
f.text(146, 16, "energy for new particles:", 7.5, "s"); f.rect(146, 21, 104, 8, "gg", .8); f.text(146, 40, "all of it: 13.6 TeV", 7.8, "s"); f.rect(146, 58, 104 * Mf / Mc, 8, "k", 0); f.text(152, 65, "0.11 TeV: the rest stays", 7.5, "s"); f.text(152, 74, "as motion of the debris", 7.5, "s"); f.save("36B-06")

# ---- 36B-07 Doppler effect, wave fronts of a source moving at 0.5 c.
f = Fig(); b, sx, R = .5, 118, 8.6
for k in range(1, 6):
    f.circle(sx - b * R * k, 46, R * k, None, .8)
f.dot(sx, 46, 3); f.arrow(sx, 46, sx + 24, 46, 1.4); f.text(sx + 30, 49, "*v*", 9)
f.wave(6, 46, 44, 46, 2, 4, .9); f.wave(180, 46, 218, 46, 7, 4, .9)
f.text(25, 32, "red-shifted", 7.5); f.text(25, 64, "0.58 *f*", 7.8); f.text(212, 32, "blue-shifted", 7.5); f.text(212, 64, "1.73 *f*", 7.8); assert abs(sqrt(.5 / 1.5) - .577) < 1e-3
f.text(6, 88, "source moves away", 7.5, "s", ital=True); f.text(256, 88, "source approaches", 7.5, "e", ital=True); f.save("36B-07")

# ---- 36B-08 Aberration.
f = Fig(); b = .9; half = degrees(acos(b)); assert abs(half - 25.8) < .1
for cx, bb in ((52, 0), (152, b)):
    for k in range(24):
        t = 2 * pi * (k + .5) / 24; ct = (cos(t) + bb) / (1 + bb * cos(t)); st = sin(t) / (gamma(bb) * (1 + bb * cos(t))); f.arrow(cx + 5 * ct, 44 - 5 * st, cx + 38 * ct, 44 - 38 * st, .7, s=3.2)
    f.dot(cx, 44, 3.4)
f.arrow(196, 44, 224, 44, 1.6); f.text(228, 47, "0.9 *c*", 8, "s"); f.text(52, 91, "at rest: all directions", 7.5); f.text(178, 91, "moving: half of the light within 26°", 7.5); f.save("36B-08")

# ==== 36C-01 Equivalence principle.
f = Fig()
def person(x: float, y: float):
    f.circle(x, y - 17, 3, "w", .9); f.line(x, y - 14, x, y - 6, 1); f.line(x, y - 6, x - 3.5, y, 1); f.line(x, y - 6, x + 3.5, y, 1); f.line(x - 5, y - 9, x, y - 12, 1); f.line(x, y - 12, x + 6, y - 13, 1)
for i, s in enumerate(("engine on, *a* = *g*", "standing on Earth", "engine off or falling")):
    x = 14 + 86 * i; f.rect(x, 12, 52, 52, "w", 1.2, r=4); fl = 62
    if i < 2:
        person(x + 16, fl); f.arrow(x + 34, 28, x + 34, 54, .8, s=4); f.dot(x + 34, 26, 2.6)
    else:
        person(x + 18, fl - 13); f.dot(x + 36, 34, 2.6)
    if i == 0:
        f.poly([(x + 18, 64), (x + 34, 64), (x + 38, 70), (x + 14, 70)], .9, 0, "gg", True)
        for k in range(4): f.line(x + 17 + 6 * k, 71, x + 16 + 6.7 * k, 78, .8)
        f.arrow(x + 60, 58, x + 60, 26, 1.3)
    if i == 1:
        f.line(x - 8, 66, x + 60, 66, 1.2); f.rect(x - 8, 66.4, 68, 7, "h1", 0)
    f.text(x + 26, 91, s, 7.5)
f.save("36C-01")

# ---- 36C-02 Clock rate near a mass.
f = Fig()
a = f.graph((1, 10), (0, 1.05), "distance from the center *r*/*r*_s", "clock rate d*τ*/d*t*", (1, 1.5, 3, 5, 7, 10), (0, .5, 1))
def rate(r: float):
    return sqrt(max(0, 1 - 1 / r))
a.f.rect(a.X(1), a.y, 3, a.h, "k", 0); a.hline(1, 1, .5); a.f.poly([(a.X(1 + 9 * t * t), a.Y(rate(1 + 9 * t * t))) for t in span(0, 1, 160)], 1.3)
rn = 12e3 / (2 * G * 1.4 * 1.98841e30 / c ** 2); assert abs(rate(rn) - .81) < .003
a.dots([(1.5, rate(1.5)), (rn, rate(rn))], 2.2); a.text(1.7, .5, "light can circle here (1.5 *r*_s): 0.58", "s", 7.5); a.text(3.1, .69, "surface of a neutron star: 0.81", "s", 7.5); a.text(1.35, .07, "horizon: time stands still for a distant observer", "s", 7.5); f.save("36C-02")

# ---- 36C-03 Light climbing out of a gravity well.
f = Fig()
f.circle(4, 40, 30, "gg", .9); f.text(16, 43, "star", 7.8)
ph, pts, r = 0.0, list[Point](), 1.12
def x_36c_03(r: float):
    return 34 + 122 * (r - 1.12) / 3.4
paper_x = x_36c_03
while paper_x(r) < 156:
    pts.append((paper_x(r), 40 - 9 * sin(ph))); ph += .02 * 11.5 / sqrt(1 - 1 / r) ; r += .02
f.poly(pts, 1); f.arrow(158, 40, 166, 40, 1)
f.text(96, 20, "wave gets longer, frequency falls", 7.5, ital=True); f.arrow(40, 62, 160, 62, .7); f.text(100, 72, "climbing up costs energy", 7.5)
f.line(174, 6, 174, 88, .5); f.text(182, 14, "redshift *z* far away", 7.5, "s", bold=True)
def zz(M: float, R: float):
    return 1 / sqrt(1 - 2 * G * M / (c * c * R)) - 1
Ms = 1.98841e30; vals = (zz(5.9722e24, 6.371e6), zz(Ms, 6.957e8), zz(1.02 * Ms, 5.85e6), zz(1.4 * Ms, 12e3)); assert abs(vals[0] - 6.96e-10) < 1e-12 and abs(vals[1] - 2.12e-6) < 1e-8 and abs(vals[2] - 2.6e-4) < 1e-5 and abs(vals[3] - .235) < .002
for i, (s, v) in enumerate((("Earth", "7 × 10^{−10}"), ("Sun", "2 × 10^{−6}"), ("white dwarf", "3 × 10^{−4}"), ("neutron star", "0.2"), ("horizon", "∞"))):
    f.text(182, 28 + 13 * i, s, 7.5, "s"); f.text(230, 28 + 13 * i, v, 7.5, "s")
f.save("36C-03")

# ---- 36C-04 Satellite clocks.
GMe, Re = 3.986004e14, 6.371e6
def net(h: float):
    return (GMe / c ** 2) * (1 / Re - 1.5 / (Re + h * 1e6)) * 86400e6
assert abs(net(20.19) - 38.5) < .3 and abs(net(.4) + 24.7) < .3 and abs(net(Re / 2e6)) < 1e-9
f = Fig()
a = f.graph((0, 40), (-32, 58), "height above ground [1000 km]", "gain per day [µs]", (0, 10, 20, 30, 40), (-25, 0, 25, 50))
a.hline(0, 0, .7); a.curve(net, count=400); a.dots([(.4, net(.4)), (20.19, net(20.19)), (35.79, net(35.79))], 2.2); a.text(1.3, -24, "space station: −25, speed wins", "s", 7.5); a.text(20.3, 26.5, "GPS: +38", "s", 7.5); a.text(39.8, 34.5, "geostationary: +46", "e", 7.5); a.text(4.2, -8.5, "zero at 3200 km", "s", 7.5); f.line(a.X(4), a.Y(-5), a.X(3.3), a.Y(-1), .5); f.save("36C-04")

# ---- 36C-05 Light rays around a black hole (Schwarzschild, r_s = 1).
def ray(b: float, r0: float =40.0, rmax: float =40.0):
    """Points of a photon path with impact parameter b coming from the left, and the total bending angle."""
    u, phi, h = 1 / r0, 0.0, .004; du = sqrt(1 / b ** 2 - u * u + u ** 3); pts = [(r0, 0.0)]
    def f_(u: float):
        return -u + 1.5 * u * u
    while phi < 14:
        k1, l1 = du, f_(u); k2, l2 = du + h / 2 * l1, f_(u + h / 2 * k1); k3, l3 = du + h / 2 * l2, f_(u + h / 2 * k2); k4, l4 = du + h * l3, f_(u + h * k3)
        old = u; u += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); du += h / 6 * (l1 + 2 * l2 + 2 * l3 + l4); phi += h
        if u >= 1: pts.append((1.0, phi)); return pts, None
        if u <= 1 / rmax: phi -= h * (1 / rmax - u) / (old - u); break
        pts.append((1 / u, phi))
    return pts, phi
bc = 1.5 * sqrt(3); assert ray(bc * .999)[1] is None and ray(bc * 1.001)[1] is not None
def bend_(b: float) -> float:
    _, angle = ray(b, 4000.0, 4000.0)
    if angle is None:
        raise ValueError("the photon was captured")
    return angle - pi + 2 * b / 4000
assert abs(bend_(60) / (2 / 60) - 1) < .03
f = Fig(WIDE); S, cx, cy = 10.2, 150, 55
def draw(b: float, sign: float, w: float =.8, dash: int =0):
    pts, _tot = ray(b); out = list[Point]()
    a0 = pi - asin(b / 40)
    for r, p in pts:
        t = a0 - p; X, Y = cx + S * r * cos(t), cy - sign * S * r * sin(t)
        if 6 <= X <= 296 and 2 <= Y <= 109: out.append((X, Y))
        elif out: break
    f.poly(out[::3] + [out[-1]], w, dash); return out
for b in (.8, 1.6, 2.3):
    draw(b, 1); draw(b, -1)
for b in (3.2, 4.0, 4.8):
    draw(b, 1); draw(b, -1)
draw(2.5995, 1, 1.4); draw(2.5995, -1, 1.4)
f.circle(cx, cy, 1.5 * S, None, .8, 1); f.circle(cx, cy, 3 * S, None, .7, 2); f.circle(cx, cy, S, "k", 0)
for b in (.8, 1.6, 2.3, 3.2, 4.0, 4.8):
    for sg in (-1, 1): f.head(18, cy - sg * S * b, 26, cy - sg * S * b, 4)
f.text(300, 14, "black: horizon *r*_s", 7.5, "s"); f.text(300, 27, "dashed: photon sphere 1.5 *r*_s", 7.5, "s"); f.text(300, 40, "dotted: last stable orbit 3 *r*_s", 7.5, "s"); f.text(300, 58, "heavy ray: *b* = 2.6 *r*_s", 7.5, "s", bold=True); f.text(300, 69, "closer rays end in the hole,", 7.5, "s"); f.text(300, 78, "so we see a dark disk 2.6 times", 7.5, "s"); f.text(300, 87, "larger than the horizon", 7.5, "s")
a = f.axes(446, 13, 86, 70, (0, 10), (0, 180), "distance *b*/*r*_s", "bending angle [°]", (0, 2.6, 5, 10), (0, 90, 180))
f.rect(a.X(0), a.y, a.X(bc) - a.X(0), a.h, "l", 0); a.data([(b, degrees(bend_(b))) for b in [bc + .004 + 7.4 * (k / 46) ** 2 for k in range(47)]]); a.curve(lambda b: degrees(2 / b), bc, dash=1); a.text(1.3, 95, "caught", "m", 7.5); a.text(4.0, 120, "exact", "s", 7.5); a.text(9.8, 46, "2*r*_s/*b* (dashed)", "e", 7.5); f.save("36C-05")

# ---- 36C-06 Perihelion advance.
def arc(a_: float, e: float, T: float):
    return 6 * pi * G * 1.98841e30 / (c * c * a_ * (1 - e * e)) * 36525 / T * 180 / pi * 3600
rows = (("Mercury", arc(5.7909e10, .20563, 87.969)), ("Venus", arc(1.08209e11, .00677, 224.701)), ("Earth", arc(1.49598e11, .01671, 365.256))); assert abs(rows[0][1] - 42.98) < .05
f = Fig(); e, p, k = .6, 16.6, 1 - 26 / 360
path = [(62 + (p / (1 + e * cos(k * t))) * cos(t + .3), 42 - (p / (1 + e * cos(k * t))) * sin(t + .3)) for t in span(0, 8 * pi, 700)]
f.poly(path, .8); f.dot(62, 42, 3.4); f.text(62, 92, "advance strongly exaggerated", 7.5, ital=True)
f.text(196, 16, "advance per century", 7.8, bold=True)
for i, (s, v) in enumerate(rows):
    y = 26 + 17 * i; f.text(172, y + 7, s, 7.5, "e"); f.rect(176, y, 48 * v / rows[0][1], 9, "gg", .8); f.text(180 + 48 * v / rows[0][1], y + 7, f"{v:.1f}″", 7.5, "s")
f.text(140, 86, "1″ = 1/3600 of a degree", 7.5, "s", ital=True); f.save("36C-06")

# ---- 36C-07 Gravitational wave.
f = Fig()
for i in range(9):
    e = .32 * sin(pi / 2 * i); x = 25 + 26.5 * i
    f.circle(x, 17, 8.6, None, .5, 2)
    for q in range(12):
        t = pi / 6 * q; f.dot(x + 8.6 * (1 + e) * cos(t), 17 - 8.6 * (1 - e) * sin(t), 1.2)
Mc = 30 * 1.98841e30 * G / c ** 3; tm = .2
def fq(T: float):
    return (5 / (256 * T)) ** .375 * Mc ** -.625 / pi
h0 = 4 / 1.265e25 * (Mc * c) ** (5 / 3) * (pi * 150 / c) ** (2 / 3); assert 1e-21 < h0 < 4e-21
a = f.axes(34, 41, 218, 33, (-.2, .02), (-1.1, 1.1), "time before the merger [s]", "strain", ((-.2, "−0.2"), (-.15, "−0.15"), (-.1, "−0.1"), (-.05, "−0.05"), (0, "0")), (), grid=False)
wv = [(-T, (fq(T) / fq(.0022)) ** (2 / 3) * cos(-2 * (T / (5 * Mc)) ** .625)) for T in span(.2, .0022, 1400)]; end = wv[-1][1]
a.data(wv + [(-.0022 + t, end * exp(-t / .003) * cos(2 * pi * 250 * t)) for t in span(0, .018, 80)], .9)
f.save("36C-07")
print(f"strain {h0:.1e}")
