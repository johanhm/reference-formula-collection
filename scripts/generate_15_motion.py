"""Draw figures for kinematics and dynamics (15A, 15B) and for energy, momentum and impact (17A, 17B)."""

from __future__ import annotations

from math import atan2, cos, degrees, exp, hypot, log, pi, radians, sin, sqrt, tan, tanh

from figkit import WIDE, Fig, Fill, Point, span

g = 9.81


def ground(f: Fig, x: float, y: float, X: float, h: float =5):
    """Fixed surface: line with hatching below."""
    f.rect(x, y, X - x, h, "h1", 0)
    f.line(x, y, X, y, 1.1)


def vec(f: Fig, x: float, y: float, L: float, ang: float, w: float =1.2, dash: int =0, s: float =5):
    """Arrow of length L at ang degrees; returns its tip."""
    X, Y = x + L * cos(radians(ang)), y - L * sin(radians(ang))
    f.arrow(x, y, X, Y, w, dash, s=s)
    return X, Y


def spring(f: Fig, x: float, y: float, X: float, Y: float, turns: int =6, amp: float =4.5, lead: float =5, w: float =.9):
    """Coil spring with straight ends, so that it never overlaps its supports."""
    L = hypot(X - x, Y - y); u, v = (X - x) / L, (Y - y) / L
    f.line(x, y, x + u * lead * 1.6, y + v * lead * 1.6, w); f.line(X - u * lead, Y - v * lead, X, Y, w)
    return f.coil(x + u * lead * 1.6, y + v * lead * 1.6, X - u * lead, Y - v * lead, turns, amp, w)


def block(f: Fig, cx: float, cy: float, w: float, h: float, ang: float =0, fill: Fill ="g"):
    """Rectangle turned by ang degrees about its center."""
    c, s = cos(radians(ang)), sin(radians(ang))
    f.poly([(cx + u * c + v * s, cy - u * s + v * c) for u, v in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))], 1, 0, fill, True)


# ---- 15A Kinematics
f = Fig()
def acc(t: float):
    return 2 if t < 1 else 0 if t < 3 else -2
def vel(t: float):
    return 2 * t if t < 1 else 2 if t < 3 else 8 - 2 * t
def pos(t: float):
    return t * t if t < 1 else 2 * t - 1 if t < 3 else 6 - (4 - t) ** 2
assert pos(4) == 6
for y, fn, yr, tk, lab, note in ((5, pos, (0, 6), (0, 3, 6), "*x* [m]", "position: the slope is *v*"), (33, vel, (0, 2.4), (0, 1, 2), "*v* [m/s]", "velocity: the slope is *a*,\nthe area is the distance"), (61, acc, (-2.6, 2.6), (-2, 0, 2), "*a* [m/s²]", "acceleration: each jump\nis a jerk")):
    a = f.axes(44, y, 118, 20, (0, 4.2), yr, "", "", (0, 1, 2, 3, 4) if y > 60 else (), tk, size=6.5)
    if y == 33:
        a.fill([(t, vel(t)) for t in span(0, 4, 80)])
    a.curve(fn, 0, 4, count=800)
    f.text(10, y + 12, lab, 7.5, "s")
    f.text(170, y + (12 if y == 5 else 8), note, 7.5, "s")
f.text(168, 90, "time [s]", 7.3, "s")
f.save("15A-01")

f = Fig()
a = f.axes(34, 9, 118, 62, (0, 4.4), (0, 14), "time [s]", "speed [m/s]", (0, 1, 2, 3, 4), (0, 5, 10))
f.poly([(a.X(0), a.Y(0)), (a.X(0), a.Y(5)), (a.X(4), a.Y(5)), (a.X(4), a.Y(0))], 0, 0, "l", True)
f.poly([(a.X(0), a.Y(5)), (a.X(4), a.Y(13)), (a.X(4), a.Y(5))], 0, 0, "gg", True)
a.curve(lambda t: 5 + 2 * t, 0, 4); a.hline(5, 1, .6, 0, 4); a.vline(4, 0, .6, 0, 13)
a.text(2, 2, "*v*_0 *t* = 20 m", "m", 7.5); a.text(2.75, 6.2, "½ *a* *t*^2 = 16 m", "m", 7.5); a.text(1.7, 10.5, "slope *a*", "e", 7.5)
a = f.axes(194, 9, 60, 62, (0, 4.4), (0, 40), "time [s]", "distance [m]", (0, 2, 4), (0, 20, 40)); a.curve(lambda t: 5 * t + t * t, 0, 4); a.dots([(4, 36)], 2)
f.save("15A-02")

f = Fig()
a = f.graph((0, 45), (0, 18), "distance [m]", "height [m]", (0, 10, 20, 30, 40), (0, 5, 10, 15))
for q, d in ((30, 1), (45, 0), (60, 3)):
    r_value = 400 * sin(radians(2 * q)) / g
    a.curve(lambda x, *, q = q: x * tan(radians(q)) - g * x * x / (2 * 400 * cos(radians(q)) ** 2), 0, r_value, 1.25, d)
    if q == 45:
        assert abs(r_value - 40.8) < .05
x, y, vx, vy, dt, pts = 0, 0, 20 / sqrt(2), 20 / sqrt(2), .002, list[Point]()
while y >= 0:
    pts.append((x, y)); s = hypot(vx, vy); k = g / 30 ** 2
    vx -= k * s * vx * dt; vy -= (g + k * s * vy) * dt; x += vx * dt; y += vy * dt
a.data(pts, 1.25, 2)
a.text(17.6, 16.2, "60°", "m", 7.5); a.text(22.5, 11, "45°", "m", 7.5); a.text(17.6, 2.4, "30°", "m", 7.5); a.text(35.2, 11.6, "45° with drag: dotted", "m", 7.5); a.arrow(33, 11, 24, 7.4, w=.6, s=3.5)
f.save("15A-03")

f = Fig()
def p_15a_04(x: float):
    return 18 + (x - 95) ** 2 / 90
p = p_15a_04
f.poly([(x, p(x)) for x in span(22, 170, 80)], 1.4)
x0 = 112; m = (x0 - 95) / 45; q = hypot(1, m); rho = 45 * q ** 3; tx, ty, nx, ny = 1 / q, m / q, -m / q, 1 / q
cx, cy = x0 + rho * nx, p(x0) + rho * ny
f.arc(cx, cy, rho, -12, 192, .7, 1); f.line(x0, p(x0), cx, cy, .6, 1); f.dot(cx, cy, 1.8); f.text(cx - 5, cy + 2, "C", 8, "e")
f.arrow(x0, p(x0), x0 + 62 * tx, p(x0) + 62 * ty, .8); f.text(x0 + 66 * tx, p(x0) + 66 * ty + 1, "*v*", 9, "s")
f.arrow(x0, p(x0), x0 + 28 * tx, p(x0) + 28 * ty, 1.8); f.text(x0 + 20, p(x0) - 1, "*a*_t", 9, "s")
f.arrow(x0, p(x0), x0 + 30 * nx, p(x0) + 30 * ny, 1.8); f.text(x0 - 13, p(x0) + 22, "*a*_n", 9, "e")
ax, ay = x0 + 28 * tx + 30 * nx, p(x0) + 28 * ty + 30 * ny
f.arrow(x0, p(x0), ax, ay, 1.1); f.line(x0 + 28 * tx, p(x0) + 28 * ty, ax, ay, .5, 2); f.line(x0 + 30 * nx, p(x0) + 30 * ny, ax, ay, .5, 2); f.text(ax + 3, ay + 5, "*a*", 9, "s")
f.dot(x0, p(x0), 2.4); f.text(cx + 1, cy - 11, "ρ", 9, "e")
f.text(186, 20, "car, 72 km/h,\nbend with ρ = 100 m:", 7.5, "s"); f.text(186, 42, "*a*_n = 20²/100", 7.5, "s"); f.text(186, 53, "= 4 m/s² = 0.41 g", 7.5, "s", bold=True); f.text(186, 70, "near the limit of\nwet tires", 7.5, "s", ital=True)
f.save("15A-04")

f = Fig()
O = (28, 84); th, r = 24, 104; px, py = O[0] + r * cos(radians(th)), O[1] - r * sin(radians(th))
f.arrow(*O, 208, 84, .6); f.text(212, 87, "reference axis", 7.5, "s"); f.line(*O, px, py, 1); f.dot(*O, 2); f.text(22, 82, "O", 8, "e")
path = [(O[0] + (r + 92 * u) * cos(radians(th + 32 * u)), O[1] - (r + 92 * u) * sin(radians(th + 32 * u))) for u in span(-.52, .3, 50)]
f.poly(path, .8, 1); f.arc(*O, 34, 0, th, .7, arrow=True); f.text(O[0] + 41, O[1] - 7, "θ", 9, "s"); f.text(O[0] + 54, O[1] - 31, "*r*", 9, "e")
A, B = 46, 24
x1, y1 = vec(f, px, py, A, th, 1.3); x2, y2 = vec(f, px, py, B, th + 90, 1.3); xs, ys = x1 + x2 - px, y1 + y2 - py
f.line(x1, y1, xs, ys, .5, 2); f.line(x2, y2, xs, ys, .5, 2); f.arrow(px, py, xs, ys, 1.9); f.dot(px, py, 2.6)
f.text(x1 + 4, y1 + 5, "*ṙ* radial", 8, "s"); f.text(x2 - 4, y2 + 5, "*r*ω transverse", 8, "e"); f.text(xs + 4, ys + 5, "*v*", 9, "s")
f.text(path[14][0] + 6, path[14][1] + 5, "path", 7.5, "s", ital=True)
f.save("15A-05")

f = Fig()
f.rect(12, 6, 160, 7, "h1", 0); f.rect(12, 80, 160, 7, "h1", 0); f.line(12, 13, 172, 13, 1.1); f.line(12, 80, 172, 80, 1.1)
for x, y in ((22, 24), (22, 70), (140, 68)):
    f.arrow(x, y, x + 24, y, .5, s=3)
bx, by, k = 70, 74, 12.6
f.poly([(bx - 5, by + 4), (bx - 5, by - 4), (bx, by - 11), (bx + 5, by - 4), (bx + 5, by + 4)], .9, 0, "gg", True)
f.arrow(bx, by - 2, bx, by - 2 - 4 * k, 1.3); f.arrow(bx, by - 2 - 4 * k, bx + 3 * k, by - 2 - 4 * k, 1.3); f.arrow(bx, by - 2, bx + 3 * k, by - 2 - 4 * k, 1.9)
f.text(bx - 5, 48, "boat, relative\nto the water", 7.5, "e"); f.text(bx + 3 * k + 5, 24, "water", 7.5, "s"); f.text(bx + 26, 52, "boat, seen\nfrom the bank", 7.5, "s")
assert abs(degrees(atan2(3, 4)) - 36.87) < .01
f.text(184, 26, "*v*_{water} = 3 m/s", 7.5, "s"); f.text(184, 38, "*v*_{rel} = 4 m/s", 7.5, "s"); f.text(184, 54, "*v*_{boat} = √(3² + 4²)", 7.5, "s"); f.text(184, 65, "= 5 m/s", 7.5, "s", bold=True)
f.save("15A-06")

f = Fig()
cx, cy, r_value = 70, 53, 33; q = 40; px, py = cx + r_value * cos(radians(q)), cy - r_value * sin(radians(q))
f.circle(cx, cy, r_value, "g", 1.1); f.circle(cx, cy, 3.5, "w"); f.line(cx, cy, cx + r_value, cy, .5, 1); f.line(cx, cy, px, py, .9)
f.arc(cx, cy, 21, 0, q, .7, arrow=True); f.text(cx + 24, cy - 5, "θ", 8.5, "s"); f.arc(cx, cy, 25, 130, 230, 1.1, arrow=True); f.text(cx - 14, cy + 3, "ω, α", 8.5)
vx, vy = vec(f, px, py, 33, q + 90, .9); f.text(vx - 3, vy + 5, "*v*", 9, "e"); tx_, ty_ = vec(f, px, py, 17, q + 90, 1.9); f.text(tx_ + 5, ty_ + 3, "*a*_t", 8.5, "s")
hx, hy = vec(f, px, py, 20, q + 180, 1.9); f.text(px - 11, py + 3, "*a*_n", 8.5, "e"); f.dot(px, py, 2.4); f.text(px + 5, py + 6, "P", 8, "s")
w = 2 * pi * 3000 / 60; assert abs(w - 314.16) < .01 and abs(w * w * .1 / g - 1006) < 1
f.text(140, 18, "rotor at 3000 rev/min, *r* = 100 mm", 7.5, "s", bold=True)
f.text(140, 33, "ω = 2π · 3000/60 = 314 rad/s", 7.5, "s"); f.text(140, 46, "*v* = 0.1 · 314 = 31.4 m/s", 7.5, "s"); f.text(140, 59, "*a*_n = 0.1 · 314² = 9870 m/s²", 7.5, "s"); f.text(140, 75, "about 1000 times gravity", 7.5, "s", ital=True)
f.save("15A-07")

f = Fig()
for cx, s in ((62, "seen from outside: straight"), (190, "seen from the turning disk: curved")):
    f.circle(cx, 42, 33, "l", 1.1); f.dot(cx, 42, 1.8); f.text(cx, 88, s, 7.5)
f.arrow(62, 42, 62, 9, 1.6); f.arc(62, 42, 22, 200, 290, .9, arrow=True); f.text(43, 34, "ω", 9)
pts = [(190 + 33 * u * sin(pi / 2 * u), 42 - 33 * u * cos(pi / 2 * u)) for u in span(0, 1, 60)]
f.line(190, 42, 190, 9, .5, 1); f.flow(pts, 1.6)
i = 34; paper_x, Y = pts[i]; dx, dy = pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]; l_value = hypot(dx, dy); f.dot(paper_x, Y, 2)
f.arrow(paper_x, Y, paper_x - 17 * dy / l_value, Y + 17 * dx / l_value, 1.1, s=4); f.text(185, 65, "Coriolis", 7.5, ital=True)
f.save("15A-08")

# ---- 15B Dynamics
f = Fig()
ground(f, 12, 66, 158); f.rect(62, 36, 46, 30, "g", 1.1)
f.arrow(108, 47, 146, 47, 1.6); f.text(150, 50, "*F* = 60 N", 8, "s"); f.arrow(62, 64, 37, 64, 1.6); f.text(34, 59, "*F*_f = 29.4 N", 8, "m")
f.arrow(85, 50, 85, 87, 1.4); f.text(90, 85, "*W* = *m* *g*", 8, "s", bg=True); f.arrow(85, 35, 85, 6, 1.4); f.text(90, 13, "*N*", 8.5, "s"); f.dot(85, 50, 1.8); f.text(72, 46, "*m*", 9)
f.arrow(120, 26, 146, 26, .9); f.text(133, 21, "*a*", 9)
assert abs((60 - .3 * 10 * g) / 10 - 3.06) < .01
f.text(186, 22, "vertical:", 7.5, "s"); f.text(186, 33, "*N* = *m* *g* = 98.1 N", 7.5, "s"); f.text(186, 66, "horizontal:", 7.5, "s"); f.text(186, 77, "*a* = (60 − 29.4)/10", 7.5, "s"); f.text(186, 88, "= 3.1 m/s²", 7.5, "s", bold=True)
f.save("15B-01")

f = Fig()
th = 25; bx, by = 34, 88; l_value = 154; f.poly([(bx, by), (bx + l_value, by), (bx + l_value, by - l_value * tan(radians(th)))], 1.1, 0, "l", True)
f.arc(bx, by, 32, 0, th, .7); f.text(bx + 37, by - 4, "θ", 9, "s")
u = .52; sx, sy = bx + l_value * u, by - l_value * u * tan(radians(th)); n_ = (-sin(radians(th)), -cos(radians(th))); cx, cy = sx + 12 * n_[0], sy + 12 * n_[1]
block(f, cx, cy, 36, 24, th, "gg")
x1, y1 = vec(f, cx + 12 * n_[0], cy + 12 * n_[1], 22, 90 + th, 1.5); f.text(x1 - 4, y1 + 5, "*N*", 8.5, "e")
x1, y1 = vec(f, cx + 18 * cos(radians(th)), cy - 18 * sin(radians(th)) + 8, 26, th, 1.5); f.text(x1 + 1, y1 - 4, "*F*_f", 8.5, "s")
G = 44; x1, y1 = vec(f, cx, cy, G, 270, 1.6); f.text(x1 - 5, y1 + 1, "*m* *g*", 8.5, "e")
x2, y2 = vec(f, cx, cy, G * sin(radians(th)), 180 + th, 1.1, s=4); x3, y3 = vec(f, cx, cy, G * cos(radians(th)), 270 + th, .9, 1, s=4)
f.line(x1, y1, x3, y3, .5, 2); f.dot(cx, cy, 1.8); f.text(x3 + 4, y3 - 2, "*m* *g* cos θ", 7.5, "s"); f.text(x2 - 16, y2 + 1, "*m* *g* sin θ", 7.5, "e")
f.save("15B-02")

GM = 3.986004e14
def orb(r: float):
    return (sqrt(GM / r) / 1e3, 2 * pi * sqrt(r ** 3 / GM))
f = Fig()
cx, cy, k = 47, 47, 43 / 42164
f.circle(cx, cy, 6371 * k, "gg", .8)
for r, d in ((6771, 0), (26560, 1), (42164, 0)):
    f.circle(cx, cy, r * k, None, .8, d)
sx = cx + 42164 * k; f.dot(sx, cy, 2.4); f.arrow(sx, cy, sx, cy - 34, 1.3); f.text(sx + 4, cy - 28, "*v*", 9, "s"); f.arrow(sx, cy, sx - 28, cy, 1.3); f.text(sx - 7, cy - 4, "*F*", 8.5, "e")
for x, s, an in ((108, "circular orbit, height", "s"), (212, "speed", "e"), (260, "period", "e")):
    f.text(x, 14, s, 7.3, an, bold=True)
f.line(107, 18, 261, 18, .6)
for i, (s, r) in enumerate((("at the ground, no air", 6371e3), ("space station, 400 km", 6771e3), ("navigation, 20 200 km", 26560e3), ("geostationary, 35 786 km", 42164e3))):
    v, period = orb(r); y = 30 + 13 * i
    per = f"{period / 60:.0f} min" if period < 7200 else f"{period // 3600:.0f} h {round(period % 3600 / 60)} min" if period < 9e4 else f"{period / 86400:.1f} d"
    f.text(108, y, s, 7.3, "s"); f.text(214, y, f"{v:.1f} km/s", 7.3, "e"); f.text(260, y, per, 7.3, "e")
assert abs(orb(6771e3)[0] - 7.67) < .01 and abs(orb(42164e3)[1] - 86164) < 10
f.text(108, 86, "far away = slow; the period depends only on *r*", 7.3, "s", ital=True)
f.save("15B-03")

f = Fig()
vt = sqrt(2 * 80 * g / (1.2 * .45)); assert abs(vt - 53.9) < .05
a = f.graph((0, 20), (0, 70), "time [s]", "speed [m/s]", (0, 5, 10, 15, 20), (0, 20, 40, 60))
a.curve(lambda t: vt * tanh(g * t / vt)); a.curve(lambda t: g * t, 0, 7.1, dash=1); a.hline(vt, 2, .8)
a.text(5.2, 62.5, "without air", "e", 7.5); a.text(14.4, 62.5, "terminal speed 54 m/s = 194 km/h", "m", 7.5)
x, y = a.X(13.2), a.Y(27); f.circle(x, y, 6, "gg"); f.arrow(x, y - 6, x, y - 20, 1.3, s=4); f.arrow(x, y + 6, x, y + 20, 1.3, s=4); f.text(x + 5, y - 13, "drag", 7.5, "s"); f.text(x + 5, y + 17, "weight", 7.5, "s"); f.text(x + 11, y + 2.5, "equal at the end", 7.5, "s", ital=True)
f.save("15B-04")

f = Fig(WIDE)
W = 539 / 8
cells = (("thin ring, hoop", "*m* *R*^2"), ("disk, cylinder", "½ *m* *R*^2"), ("thick tube", "½ *m* (*R*^2 + *r*^2)"), ("solid sphere", "⅖ *m* *R*^2"), ("hollow sphere", "⅔ *m* *R*^2"), ("rod, middle", "¹⁄₁₂ *m* *L*^2"), ("rod, end", "⅓ *m* *L*^2"), ("plate", "¹⁄₁₂ *m* (*a*^2 + *b*^2)"))
for i, (nm, fm) in enumerate(cells):
    x = W * (i + .5); y = 49; f.text(x, 10, nm, 7.3, bold=True); f.text(x, 104, fm, 9)
    if i:
        f.line(W * i, 4, W * i, 107, .35)
    if i < 3:
        f.circle(x, y, 27, "g", 1.1)
        if i != 1:
            f.circle(x, y, 23 if i == 0 else 14, "w", 1)
        f.dot(x, y, 2); vec(f, x, y, 27, 40, .7, s=4); f.text(x + 11, y - 13 if i == 2 else y - 12, "*R*", 8.5, "e")
        if i == 2:
            vec(f, x, y, 14, -40, .7, s=4); f.text(x + 1, y + 10, "*r*", 8.5, "e")
    elif i < 5:
        f.circle(x, y, 27, "g" if i == 3 else "w", 1.1); f.ellipse(x, y, 27, 7, None, .5, 1)
        if i == 4:
            f.circle(x, y, 24.5, None, .7)
        f.line(x, 15, x, 84, .6, 3); f.arrow(x, y, x + 27, y, .7, s=4); f.text(x + 12, y - 10, "*R*", 8.5)
    elif i < 7:
        f.rect(x - 27, y - 3, 54, 6, "gg", 1); ax = x if i == 5 else x - 27; f.line(ax, 20, ax, 78, .6, 3); f.arc(ax, 26, 5, -160, 100, .8, arrow=True); f.arrow(x - 27, 64, x + 27, 64, .6, both=True, s=3.5); f.text(x + (9 if i == 5 else 0), 73, "*L*", 8.5)
    else:
        f.rect(x - 26, y - 17, 52, 34, "g", 1.1); f.dot(x, y, 2); f.arrow(x - 26, 73, x + 26, 73, .6, both=True, s=3.5); f.text(x, 82, "*a*", 8.5); f.text(x - 21, y + 3, "*b*", 8.5); f.arrow(x - 16, y - 17, x - 16, y + 17, .6, both=True, s=3.5)
f.save("15B-05")

f = Fig()
r_value, cx, cy = 30, 96, 48; ground(f, 10, cy + r_value, 222)
f.poly([(cx - r_value * pi / 1 + r_value * (t - sin(t)), cy + r_value - r_value * (1 - cos(t))) for t in span(.55, 2 * pi - .28, 90)], .7, 2)
f.circle(cx, cy, r_value, "l", 1.2)
c = (cx, cy + r_value)
f.line(cx, cy + r_value, cx, cy - r_value, .5, 1)
for x, y in ((cx, cy), (cx, cy - r_value), (cx + r_value * sin(radians(60)), cy - r_value * cos(radians(60)))):
    dx, dy = x - c[0], c[1] - y; f.arrow(x, y, x + dy * .95, y + dx * .95, 1.5); f.dot(x, y, 2)
f.dot(*c, 2.6); f.text(cx + 34, cy + 4, "*v*_G", 8.5, "s"); f.text(cx + 62, cy - r_value + 3, "2*v*_G", 8.5, "s"); f.text(cx - 4, cy + 14, "*R*", 9, "e"); f.arc(cx, cy, 14, 190, 110, .8, arrow=True); f.text(cx - 18, cy - 6, "ω", 8.5, "e")
f.text(cx + 6, cy + r_value - 4, "0", 8.5, "s"); f.arrow(cx + 90, 68, cx + 7, cy + r_value - 1, .5, s=3); f.text(cx + 93, 70, "contact point", 7.5, "s"); f.text(182, 16, "dotted: path of\na point on the rim", 7.5, "s", ital=True)
f.save("15B-06")

f = Fig()
px, py = 74, 44; ux, uy = 62, 13
f.poly([(px - 13, 88), (px + 13, 88), (px + 1.5, py), (px - 1.5, py)], 1, 0, "g", True); ground(f, px - 26, 88, px + 26, 4)
f.ellipse(px, py - 20, 34, 8, None, .7, 1); f.arc(px, py - 20, 0, 0, 0); f.line(px, py, px, 6, .6, 3)
pr = [(px + 34 * cos(t), py - 20 + 8 * sin(t)) for t in span(radians(150), radians(55), 20)]; f.flow(pr, 1.2, s=4.5); f.text(px + 7, 11, "Ω precession", 8, "s")
f.line(px, py, px + ux, py + uy, 2.2); gx, gy = px + ux * .82, py + uy * .82
f.ellipse(gx, gy, 9, 25, "g", 1.2, rot=8); f.ellipse(gx, gy, 6, 19, "w", .8, rot=8); f.line(gx, gy, px + ux, py + uy, 2.2); f.dot(gx, gy, 2.6); f.dot(px, py, 2.6)
f.arrow(px + ux, py + uy, px + ux + 42, py + uy + 9, 1.8); f.text(px + ux + 46, py + uy + 13, "*H* = *I* ω", 8.5, "s")
f.arrow(gx, gy, gx, 92, 1.5); f.text(gx + 4, 90, "*m* *g*", 8.5, "s"); f.text(px + 21, py + 14, "*l*", 9)
f.arc(gx + 4, gy - 12, 13, -40, 60, 1, arrow=True); f.text(gx + 21, gy - 18, "spin ω", 8, "s")
f.text(178, 14, "gravity tries to tip\nthe axle, but it only\nturns *H* sideways", 7.5, "s")
f.save("15B-07")

# ---- 17A Work and energy
f = Fig()
ground(f, 10, 70, 128); f.rect(18, 50, 34, 16, "g", 1); f.arc(20, 62, 5, 140, 260, 1.1); f.line(14, 67, 58, 67, 1.6); f.dot(52, 54, 1.8)
x, y = vec(f, 52, 54, 48, 30, 1.6); f.text(x + 1, y - 4, "*F*", 9); f.line(52, 54, 98, 54, .6, 1); f.arc(52, 54, 22, 0, 30, .7); f.text(79, 51, "θ", 9, "s"); f.arrow(18, 81, 118, 81, .7, both=True, s=3.5); f.text(68, 90, "displacement *s*", 7.5)
def fx(x: float):
    return 6 + 4 * sin(pi * x / 4)
a = f.axes(172, 9, 82, 60, (0, 4.4), (0, 12), "position *x* [m]", "force [N]", (0, 1, 2, 3, 4), (0, 5, 10)); a.fill([(x, fx(x)) for x in span(0, 4, 60)]); a.curve(fx, 0, 4); a.vline(4, 0, .6, 0, 6)
W_ = sum(fx(x) * .001 for x in span(0, 4, 4000)[:-1]); assert abs(W_ - 34.2) < .05
a.text(2, 3.8, "area = *W*", "m", 7.5); a.text(2, 1.4, "34 J", "m", 7.5); f.save("17A-01")

f = Fig()
def d_17a_02(v: float, mu: float):
    return (v / 3.6) ** 2 / (2 * mu * g)
braking_distance = d_17a_02; assert abs(braking_distance(50, .8) - 12.3) < .05 and abs(braking_distance(100, .8) - 49.2) < .05
a = f.graph((0, 130), (0, 160), "speed [km/h]", "braking distance [m]", (0, 25, 50, 75, 100, 125), (0, 50, 100, 150)); a.curve(lambda v: braking_distance(v, .8)); a.curve(lambda v: braking_distance(v, .4), dash=1)
a.dots([(50, braking_distance(50, .8)), (100, braking_distance(100, .8))], 2.2); a.text(56, 2.5, "50 km/h: 12 m", "s", 7.5); a.text(111, 29, "100 km/h: 49 m", "m", 7.5); a.text(92, 100, "wet", "e", 7.5); a.text(122, 52, "dry", "s", 7.5); f.save("17A-02")


def U(x: float):
    lo, hi, a_, b_ = (1.6, .3, 0, 1.5) if x < 1.5 else (.3, 1.5, 1.5, 3) if x < 3 else (1.5, .8, 3, 4.5) if x < 4.5 else (.8, .8, 4.5, 6)
    return lo + (hi - lo) * (1 - cos(pi * (x - a_) / (b_ - a_))) / 2


f = Fig()
a = f.axes(26, 8, 224, 70, (0, 6), (0, 1.95), "", "", (), ()); a.curve(U, .12, 6, 1.4); f.text(138, 89, "position *x*", 7.5); f.text(17, 43, "*U*(*x*)", 7.5, rot=-90)
for x, s, sd in ((1.5, "stable", 0), (3, "unstable", 0), (5.3, "neutral", 0)):
    f.circle(a.X(x), a.Y(U(x)) - 6.2, 5.5, "g", 1); f.text(a.X(x), a.Y(U(x)) - 16, s, 7.5)
for x, l_value in ((.72, 24), (2.3, -24), (3.72, 24)):
    f.circle(a.X(x), a.Y(U(x)), 2.2); f.arrow(a.X(x), a.Y(U(x)), a.X(x) + l_value, a.Y(U(x)), 1.3); f.text(a.X(x) + l_value / 2, (a.Y(U(x)) - 4), "*F*", 8.5)
f.save("17A-03")

f = Fig()
def hh(x: float):
    return 20 if x < 40 else 5 + 7.5 * (1 + cos(pi * (x - 40) / 80)) if x < 120 else 5 + 3.5 * (1 - cos(pi * (x - 120) / 80)) if x < 200 else 12
def Yh(h: float):
    return 50 - 1.75 * h
f.poly([(8, 52)] + [(x, Yh(hh(x))) for x in span(8, 254, 200)] + [(254, 52)], 0, 0, "l", True); f.poly([(x, Yh(hh(x))) for x in span(8, 254, 200)], 1.3)
for i, (x, u, l) in enumerate(((26, 1, 0), (120, .25, .1), (224, .6, .2))):
    k = 1 - u - l; v = sqrt(2 * k * g * 20); y = Yh(hh(x))
    f.rect(x - 8, y - 9, 16, 6, "gg", .9); f.circle(x - 4.5, y - 2, 1.8, "w", .8); f.circle(x + 4.5, y - 2, 1.8, "w", .8)
    if i == 1:
        f.text(x, 50.5, f"*h* = 5 m, *v* = {v:.0f} m/s", 7.3)
    else:
        f.text(x + (14 if i == 0 else 30), y - (6 if i == 0 else 14), "*h* = 20 m, *v* = 0" if i == 0 else f"*h* = 12 m, *v* = {v:.0f} m/s", 7.3, "s" if i == 0 else "e")
    paper_x = (12, 98, 184)[i]; w = 66
    for part, fl, nm in ((u, "h1", "*U*"), (k, "gg", "*T*"), (l, "w", "loss")):
        if part > 0:
            f.rect(paper_x, 60, w * part, 12, fl, .8); f.text(paper_x + w * part / 2 + (3 if nm == "loss" else -3 if i == 2 else 0), 82, f"{nm} {round(100 * part)}%" if nm != "loss" else f"{round(100 * part)}%", 7); paper_x += w * part
assert abs(sqrt(2 * .65 * g * 20) - 15.97) < .01
f.save("17A-04")

f = Fig()
x, half, p, sc = 16, 24, 1000, .048
y0 = 12; f.text(24, 8, "input 1000 W", 7.5, "s")
stages = ((70, "motor", .9), (130, "gearbox", .95), (190, "pump", .7)); paper_x = 16; top = y0
for (Xs, nm, et), nx in zip(stages, (130, 190, 250)):
    h0, h1 = p * sc, p * et * sc; loss = h0 - h1
    f.rect(paper_x, top, Xs - paper_x, h0, "g", 0); f.line(paper_x, top, Xs, top, .8); f.line(paper_x, top + h0, Xs + (0), top + h0, .8)
    if paper_x == 16:
        f.line(paper_x, top, paper_x, top + h0, .8)
    r = 7; yb = 76
    pts = [(Xs, top + h1)] + [(Xs + (r + loss) * sin(t), top + h1 + (r + loss) * (1 - cos(t))) for t in span(0, pi / 2, 12)] + [(Xs + r + loss, yb)]
    inn = [(Xs + r, yb)] + [(Xs + r * sin(t), top + h0 + r * (1 - cos(t))) for t in span(pi / 2, 0, 12)]
    f.poly(pts + inn, 0, 0, "h1", True); f.poly(pts, .8); f.poly(inn, .8)
    m = Xs + r + loss / 2; f.poly([(Xs + r - 3, yb), (Xs + r + loss + 3, yb), (m, yb + 6)], .8, 0, "w", True)
    f.rect(Xs - 1, top, 1.5, h1, "k", 0); f.text((paper_x + Xs) / 2 + (4 if paper_x != 16 else -3), top + h1 / 2 + 3, nm, 7.5, bold=True)
    f.text(m, 91, f"{p * (1 - et):.0f} W", 7.3); p *= et; paper_x = Xs
f.rect(190, top, 52, p * sc, "g", 0); f.line(190, top, 242, top, .8); f.line(190 + 0, top + p * sc, 242, top + p * sc, .8); f.poly([(242, top - 5), (242, top + p * sc + 5), (256, top + p * sc / 2)], .9, 0, "g", True)
assert abs(p - 598.5) < .1; f.text(218, top + p * sc / 2 + 3, "598 W", 7.5, bold=True)
f.save("17A-05")

f = Fig()
a = f.axes(34, 9, 150, 62, (-1.15, 1.15), (0, 1.15), "displacement *x*/*A*", "energy / *E*", (-1, -.5, 0, .5, 1), (0, .5, 1)); a.fill([(x, x * x) for x in span(-1, 1, 60)], 0, "g"); a.curve(lambda x: x * x, -1, 1); a.curve(lambda x: 1 - x * x, -1, 1, dash=1); a.hline(1, 0, .8, -1, 1)
a.text(-.9, .42, "*U*", "m", 9); a.text(0, .82, "*T* = *E* − *U*", "m", 7.5); a.text(0, 1.05, "total *E*", "m", 7.5); a.dots([(.707, .5), (-.707, .5)], 2)
for i, (y, xx, s) in enumerate(((20, 0, "middle: fastest"), (54, 16, "end: at rest"))):
    f.rect(196, y - 8, 3, 18, "h1", .6); spring(f, 199, y, 218 + xx, y, 4, 3, 3, .8); f.rect(218 + xx, y - 7, 14, 14, "g", .9); f.text(226, y + 20, s, 7.5)
f.save("17A-06")

f = Fig()
f.line(80, 6, 80, 80, 1); bodies = (("block, no friction", 0), ("solid sphere", .4), ("solid disk", .5), ("hoop", 1))
for i, (nm, k) in enumerate(bodies):
    y, x = 16 + 18 * i, 80 + 150 / (1 + k); f.text(74, y + 2.5, nm, 7.5, "e"); f.line(80, y + 7.5, 250, y + 7.5, .5); f.line(80, y, x - 8, y, .7, 2)
    if i == 0:
        f.rect(x - 7, y - 5.5, 14, 13, "g", 1)
    else:
        f.circle(x, y, 7.2, ("", "gg", "g", "w")[i], 1.1 if i < 3 else 2.2); f.arc(x, y, 3.8, 160, -20, .7, arrow=True) if i < 3 else None
    f.text(x + 11, y + 2.5, f"{1 / (1 + k):.2f}", 7.5, "s", bold=True)
f.text(82, 89, "start", 7.5); f.arrow(150, 86.5, 190, 86.5, .8); f.text(195, 89, "down the slope", 7.5, "s"); f.save("17A-07")

f = Fig()
items = (("lift 100 g by 1 m", .981), ("AA battery", 9e3), ("phone battery, 15 Wh", 5.4e4), ("car at 100 km/h, 1.5 t", .5 * 1500 * (100 / 3.6) ** 2), ("1 kWh", 3.6e6), ("food for one day", 1e7), ("1 liter of diesel", 3.6e7), ("car battery, 60 kWh", 2.16e8), ("fission of 1 g uranium-235", 8.2e10))
assert abs(items[3][1] - 5.79e5) < 1e3 and 55 < items[6][1] / items[3][1] < 65
a = f.axes(104, 4, 150, 74, (.5, 5e11), (0, 9), "", "", [(10.0 ** k, f"10^{{{k}}}" if k else "1") for k in range(0, 12, 2)], (), logx=True)
for i, (s, v) in enumerate(items):
    y = 8.5 + 8 * i; f.line(104, y, a.X(v), y, .5, 2); f.dot(a.X(v), y, 2.2); f.text(100, y + 2.5, s, 7.2, "e")
f.text(100, 87.5, "energy [J]", 7.3, "e"); f.save("17A-08")

# ---- 17B Momentum and impact
f = Fig()
J = 75 * 50 / 3.6; assert abs(J - 1041.7) < .1
a = f.graph((0, 120), (0, 90), "time [ms]", "force [kN]", (0, 20, 40, 60, 80, 100, 120), (0, 25, 50, 75))
for period, fl, d in ((20, "gg", 0), (100, "h1", 1)):
    pk = pi * J / (2 * period); pts = [(t, pk * sin(pi * t / period)) for t in span(0, period, 80)]; a.fill(pts, 0, fl); a.data(pts, 1.25, d)
    if period == 20:
        assert abs(pk - 81.8) < .1; a.text(22, 72, "hard stop in 20 ms: peak 82 kN", "s", 7.5)
a.text(66, 22, "belt and airbag, 100 ms: peak 16 kN", "m", 7.5); f.save("17B-01")

f = Fig()
a = f.axes(18, 4, 236, 70, (0, 47), (0, 14), "", "", (), ()); ground(f, 14, 74, 256, 4)
vx, vy = 14, 14; tb = vy / g; xb, yb = vx * tb, vy * vy / (2 * g)
def G_(t: float):
    return (vx * t, vy * t - g * t * t / 2)
a.data([G_(t) for t in span(0, tb, 40)], 1.3); a.data([G_(t) for t in span(tb, 2 * tb, 40)], 1, 1)
du, dw = 10, 4
def F1(t: float):
    return (G_(t)[0] - du * (t - tb), G_(t)[1] + dw * (t - tb))
def F2(t: float):
    return (G_(t)[0] + du / 2 * (t - tb), G_(t)[1] - dw / 2 * (t - tb))
for fn, r in ((F1, 2.6), (F2, 4)):
    a.data([fn(t) for t in span(tb, 2.4 * tb, 80) if fn(t)[1] >= 0], .9, 2)
for q in (.45, .8):
    t = tb * (1 + q); p1, p2, c = F1(t), F2(t), G_(t); assert abs((p1[0] + 2 * p2[0]) / 3 - c[0]) < 1e-9 and abs((p1[1] + 2 * p2[1]) / 3 - c[1]) < 1e-9
    f.line(a.X(p1[0]), a.Y(p1[1]), a.X(p2[0]), a.Y(p2[1]), .5); f.circle(a.X(p1[0]), a.Y(p1[1]), 2.8, "g", .9); f.circle(a.X(p2[0]), a.Y(p2[1]), 4.2, "g", .9); f.dot(a.X(c[0]), a.Y(c[1]), 1.8)
sx, sy = a.X(xb), a.Y(yb)
f.poly([(sx + 9 * cos(t) * (1 if i % 2 else .5), sy + 9 * sin(t) * (1 if i % 2 else .5)) for i, t in enumerate(span(0, 2 * pi, 16)[:-1])], .8, 0, "w", True)
f.text(sx - 4, sy - 13, "explosion", 7.5); f.text(a.X(12.5), a.Y(1.2), "whole shell", 7.5); f.text(a.X(31), a.Y(11.6), "dashed: G keeps to\nthe old parabola", 7.5, "s")
f.save("17B-02")

f = Fig(WIDE)
m1, m2, u1 = 2, 1, 3
cases: list[tuple[str, float, float, float | None]] = [("before: *u*_1 = 3 m/s, *u*_2 = 0", 3, 0, None)]
for q, nm in ((1, "elastic, *e* = 1"), (.5, "partly elastic, *e* = 0.5"), (0, "perfectly inelastic, *e* = 0")):
    v1, v2 = (m1 * u1 - m2 * q * u1) / 3, (m1 * u1 + m1 * q * u1) / 3; period = .5 * (m1 * v1 ** 2 + m2 * v2 ** 2)
    assert abs(m1 * v1 + m2 * v2 - 6) < 1e-9 and abs(period - (9 - .5 * 2 / 3 * (1 - q * q) * 9)) < 1e-9; cases.append((nm, v1, v2, q))
assert [round(c[1], 2) for c in cases] == [3, 1, 1.5, 2] and [round(c[2], 2) for c in cases] == [0, 4, 3, 2]
for i, (nm, v1, v2, q) in enumerate(cases):
    x = 8 + 134 * i; f.text(x + 60, 10, nm, 8, bold=True); ground(f, x, 66, x + 121, 4)
    gap = 0 if q == 0 else 22 if q is None else 26 * q + 2; bx = x + (10 if q is None else 18); f.rect(bx, 42, 30, 24, "gg", 1); f.text(bx + 15, 57, "2 kg", 7.5); cx = bx + 30 + gap + 11; f.circle(cx, 55, 11, "w", 1); f.text(cx, 57.5, "1 kg", 7.5)
    if q == 0:
        f.arrow(bx + 15, 30, bx + 15 + 2 * 9, 30, 1.5); f.text(bx + 38, 33, "2 m/s", 8, "s")
    else:
        f.arrow(bx + 15, 36, bx + 15 + v1 * 9, 36, 1.5); f.text(bx + 15, 30, f"{v1:g} m/s", 8, "s" if q is None else "m")
        if v2:
            f.arrow(cx, 38, cx + v2 * 9, 38, 1.5); f.text(cx + 6, 32, f"{v2:g} m/s", 8, "s")
    period = .5 * (m1 * v1 ** 2 + m2 * v2 ** 2); f.text(x + 2, 88, "*T*", 8.5, "s"); f.rect(x + 14, 81, 81, 9, None, .6, 2); f.rect(x + 14, 81, 9 * period, 9, "h1", .9); f.text(x + 99, 88.5, f"{period:g} J", 8, "s")
f.save("17B-03")

f = Fig()
a = f.graph((0, 3.2), (0, 1.12), "time [s]", "height [m]", (0, .5, 1, 1.5, 2, 2.5, 3), (0, .5, 1)); ee = .8; t0 = sqrt(2 / g); a.curve(lambda t: 1 - g * t * t / 2, 0, t0)
t = t0; env: list[Point] = [(0, 1)]
for n_ in range(1, 7):
    v = ee ** n_ * sqrt(2 * g); D = 2 * v / g; h = ee ** (2 * n_); 
    a.data([(t + s, v * s - g * s * s / 2) for s in span(0, D, 60) if t + s <= 3.2]); env.append((t + D / 2, h))
    if n_ < 4:
        a.text(t + D / 2, h + .04, f"{h:.2f} m", "m", 7.5)
    t += D
a.text(.06, 1.03, "1 m", "s", 7.5); a.text(1.75, .82, "each bounce returns *e*^2 = 64% of the height", "m", 7.5); f.save("17B-04")

f = Fig()
a = f.graph((.01, 100), (0, 105), "mass ratio *m*_2/*m*_1 (struck : striking)", "energy lost [%]", ((.01, "0.01"), (.1, "0.1"), (1, "1"), (10, "10"), (100, "100")), (0, 50, 100), logx=True)
for q, d in ((0, 0), (.5, 1), (.9, 2)):
    a.curve(lambda r, *, q = q: 100 * r / (1 + r) * (1 - q * q), dash=d)
a.text(28, 87, "*e* = 0", "s", 7.5); a.text(28, 63, "*e* = 0.5", "s", 7.5); a.text(28, 23, "*e* = 0.9", "s", 7.5); a.text(.013, 22, "nail: motion", "s", 7.5, bold=True); a.text(4.2, 93, "forging: deformation", "e", 7.5, bold=True); f.save("17B-05")

f = Fig()
I1, I2 = 1.5 + 4 * .8 ** 2, 1.5 + 4 * .2 ** 2; w1 = 60; w2 = w1 * I1 / I2; T1, T2 = (.5 * I * (w * 2 * pi / 60) ** 2 for I, w in ((I1, w1), (I2, w2))); assert abs(w2 - 146.7) < .1 and abs(T1 - 80.1) < .1 and abs(T2 - 195.9) < .2
for cx, r, sp in ((66, 36, 50), (196, 9 + 4, 122)):
    f.circle(cx, 41, 36, None, .5, 2); f.line(cx - r, 41, cx + r, 41, 3.2); f.ellipse(cx, 41, 7, 12, "g", 1); f.circle(cx, 41, 5, "w", .9)
    for s in (-1, 1):
        f.circle(cx + s * r, 41, 4.5, "k", 0)
    f.arc(cx, 41, 22 if r == 36 else 25, 100, 100 + sp, 1.4, arrow=True)
f.text(66, 89, f"*I* = {I1:.2f} kg·m^2, 60 rev/min, 80 J", 7.3); f.text(196, 89, f"*I* = {I2:.2f} kg·m^2, 147 rev/min, 196 J", 7.3); f.arrow(118, 41, 144, 41, 1.6); f.text(131, 33, "arms in", 7.5, ital=True); f.save("17B-06")

f = Fig()
a = f.graph((1, 30), (0, 14), "mass ratio *m*_0/*m*_1", "Δ*v* [km/s]", (1, 5, 10, 15, 20, 25, 30), (0, 5, 10)); r1, r2 = exp(9.4 / 3), exp(9.4 / 4.4); assert 22.5 < r1 < 23.5 and 8.4 < r2 < 8.6
a.curve(lambda r: 3 * log(r)); a.curve(lambda r: 4.4 * log(r), dash=1); a.hline(9.4, 2, .8); a.dots([(r1, 9.4), (r2, 9.4)], 2.2)
a.text(13.2, 12.4, "hydrogen", "e", 7.5); a.text(23, 7.2, "kerosene", "s", 7.5); a.text(8, 10.2, "8.5", "e", 7.5, bold=True); a.text(r1, 10.4, "23", "m", 7.5, bold=True); a.text(29.5, 2.2, "dotted: about 9.4 km/s to reach a low orbit", "e", 7.5)
f.save("17B-07")
