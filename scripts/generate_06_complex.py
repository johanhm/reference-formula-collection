"""Draw the complex number figures (06A)."""

from __future__ import annotations

from cmath import exp as cexp
from cmath import phase
from math import cos, cosh, degrees, pi, radians, sin, sinh

from figkit import Fig, span


def plane(f: Fig, ox: float, oy: float, left: float, right: float, down: float, up: float, re: str ="Re", im: str ="Im"):
    """Real and imaginary axes through (ox, oy)."""
    f.arrow(ox - left, oy, ox + right, oy, .7, s=4); f.arrow(ox, oy + down, ox, oy - up, .7, s=4); f.text(ox + right - 2, oy + 9, re, 7.5); f.text(ox - 9, oy - up + 6, im, 7.5)


f = Fig()
ox, oy, k = 24, 74, 26; plane(f, ox, oy, 14, 92, 14, 66); z = 2.6 + 1.8j; paper_x, paper_y = ox + k * z.real, oy - k * z.imag; f.line(paper_x, paper_y, paper_x, oy, .8, 1); f.line(paper_x, paper_y, ox, paper_y, .8, 1); f.arrow(ox, oy, paper_x, paper_y, 1.5); f.dot(paper_x, paper_y, 2.4); f.arc(ox, oy, 24, 0, degrees(phase(z)), .8, arrow=True)
f.text(ox + 32, oy - 7, "*θ*", 9); f.text((ox + paper_x) / 2 - 5, (oy + paper_y) / 2 - 6, "*r* = |*z*|", 8, rot=-degrees(phase(z))); f.text(paper_x, oy + 10, "*x*", 9); f.text(ox - 8, paper_y + 3, "*y*", 9); f.text(paper_x + 5, paper_y - 1, "*z*", 9, "s")
ox, oy, k = 194, 46, 17; plane(f, ox, oy, 42, 60, 38, 40)
for z, s, dx, dy in ((2 + 1j, "2 + i", 14, 0), (-1.5 + 1j, "", 0, 0), (1j, "i", 7, -2), (-1 + 0j, "−1", -2, 10), (1 - 1.5j, "1 − 1.5i", 20, 4)):
    paper_x, paper_y = ox + k * z.real, oy - k * z.imag; f.dot(paper_x, paper_y, 2.3); f.text(paper_x + dx, paper_y + 3 + dy, s, 7.8)
f.text(ox - 24, oy - 22, "−1.5 + i", 7.8); f.save("06A-01")

f = Fig()
ox, oy, k = 26, 74, 20; plane(f, ox, oy, 12, 82, 10, 64); a, b = 2.3 + .7j, .8 + 1.9j
def P(z: complex):
    return (ox + k * z.real, oy - k * z.imag)
f.line(*P(a), *P(a + b), .8, 1); f.line(*P(b), *P(a + b), .8, 1); f.arrow(ox, oy, *P(a), 1.3); f.arrow(ox, oy, *P(b), 1.3); f.arrow(ox, oy, *P(a + b), 1.8); f.text(P(a)[0] + 6, P(a)[1] + 5, "*z*_1", 8.5); f.text(P(b)[0] - 7, P(b)[1] + 1, "*z*_2", 8.5); f.text(P(a + b)[0] + 3, P(a + b)[1] + 1, "*z*_1 + *z*_2", 8.5, "s"); f.text(80, 91, "adding: tip to tail", 7.4, ital=True)
ox, oy, k = 186, 74, 21; plane(f, ox, oy, 36, 62, 10, 64); a, b = 1.5 * cexp(1j * radians(30)), 1.6 * cexp(1j * radians(75)); c = a * b; assert abs(abs(c) - 1.5 * 1.6) < 1e-12
for z, s, w, dx, dy in ((a, "*z*_1", 1.3, 7, 2), (b, "*z*_2", 1.3, 9, 5), (c, "*z*_1*z*_2", 1.8, -13, 2)):
    f.arrow(ox, oy, *P(z), w); f.text(P(z)[0] + dx, P(z)[1] + dy, s, 8.5)
f.arc(ox, oy, 15, 0, 30, .8); f.arc(ox, oy, 25, 75, 105, .8); f.text(ox + 22, oy - 3, "*θ*_1", 7.5); f.text(ox - 1, oy - 29, "*θ*_1", 7.5, bg=True); f.text(204, 91, "multiplying: turn and stretch", 7.4, ital=True); f.save("06A-02")

f = Fig()
ox, oy, k = 34, 46, 24; plane(f, ox, oy, 20, 86, 42, 42)
z = 2.3 + 1.25j; paper_x, paper_y = ox + k * z.real, oy - k * z.imag; Yc = 2 * oy - paper_y; r = abs(z) * k; A = degrees(phase(z))
f.arrow(ox, oy, paper_x, paper_y, 1.5); f.arrow(ox, oy, paper_x, Yc, 1.5, 1); f.line(paper_x, paper_y, paper_x, Yc, .7, 2); f.dot(paper_x, paper_y, 2.3); f.dot(paper_x, Yc, 2.3); f.arc(ox, oy, 20, 0, A, .8); f.arc(ox, oy, 20, -A, 0, .8); f.text(ox + 28, oy - 5, "*θ*", 8.5); f.text(ox + 29, oy + 11, "−*θ*", 8.5); f.text(paper_x + 5, paper_y + 2, "*z* = *x* + i*y*", 8.5, "s"); f.text(paper_x + 5, Yc + 3, "*z* = *x* − i*y*", 8.5, "s")
for y, o, s in ((24, "+", "= 2*x*"), (50, "·", "= *x*^2 + *y*^2")):
    f.box(172, y, 82, 20, "", "g", 8.5, .7); f.text(184, y + 13, "*z*", 8.5); f.text(191, y + 13, o, 8.5); f.text(198, y + 13, "*z*", 8.5); f.line(196, y + 7, 200.4, y + 7, .6); f.text(205, y + 13, s, 8.5, "s")
f.text(213, 84, "both are real numbers", 7.5, ital=True); f.line(paper_x + 5, Yc - 3.4, paper_x + 9.4, Yc - 3.4, .6); f.save("06A-03")

f = Fig()
cx, cy, r = 54, 46, 32; plane(f, cx, cy, 44, 50, 42, 43); f.circle(cx, cy, r); t = radians(40); paper_x, paper_y = cx + r * cos(t), cy - r * sin(t); f.line(paper_x, paper_y, paper_x, cy, 1.4); f.line(cx, cy, paper_x, cy, 1.4); f.arrow(cx, cy, paper_x, paper_y, 1.5); f.arc(cx, cy, 11, 0, 40, .8); f.text(paper_x + 4, paper_y - 3, "*e*^{iθ}", 9, "s"); f.text(cx + 14, cy + 9, "cos *θ*", 7.5); f.text(paper_x + 2, cy - 7, "sin *θ*", 7.5, "s", bg=True); f.text(cx + 15.5, cy - 4, "*θ*", 7.5)
for z, s, dx, dy in ((1j, "i", 6, -2), (-1 + 0j, "−1", -7, -3), (-1j, "−i", 8, 7)):
    f.dot(cx + r * z.real, cy - r * z.imag, 1.9); f.text(cx + r * z.real + dx, cy - r * z.imag + dy, s, 8)
cx, cy, r = 192, 46, 27; f.circle(cx, cy, r, None, .5, 2)
for q, s, dx, dy in ((20, "*z*", 8, 2), (110, "i*z*", -5, -4), (200, "i^2*z* = −*z*", -25, 5), (290, "i^3*z* = −i*z*", 27, 5)):
    paper_x, paper_y = cx + r * cos(radians(q)), cy - r * sin(radians(q)); f.arrow(cx, cy, paper_x, paper_y, 1.3); f.text(paper_x + dx, paper_y + dy, s, 8.2)
f.arc(cx, cy, 13, 26, 104, .8, arrow=True); f.text(cx + 8, cy - 18, "90°", 7.5); f.text(cx, 91, "each factor i: a quarter turn", 7.4, ital=True); f.save("06A-04")

f = Fig()
for cx, n, s in ((42, 4, "*z*^4 = 1"), (126, 5, "*z*^5 = 1")):
    cy, r = 44, 29; f.circle(cx, cy, r, None, .8, 1); V = [(cx + r * cos(2 * pi * i / n), cy - r * sin(2 * pi * i / n)) for i in range(n)]; f.poly(V, .7, 0, "l", True); f.line(cx - 36, cy, cx + 36, cy, .5); f.line(cx, cy - 36, cx, cy + 36, .5)
    for v in V:
        f.line(cx, cy, *v, 1.1); f.dot(*v, 2.4)
    f.text(cx, 91, s, 8.2)
for x, y, s in ((76, 41, "1"), (48, 12, "i"), (5, 40, "−1"), (50, 82, "−i"), (160, 41, "1"), (140, 38, "72°")):
    f.text(x, y, s, 7.8)
f.arc(126, 44, 8, 0, 72, .8)
cx, cy, k, g = 219, 45, 27.5, 1.045 * cexp(1j * radians(40)); f.line(cx - 40, cy, cx + 40, cy, .5); f.line(cx, cy - 40, cx, cy + 40, .5); f.poly([(cx + k * (g ** t).real * .98, cy - k * (g ** t).imag * .98) for t in span(0, 8.6, 200)], .6, 2)
for n in range(1, 9):
    z = g ** n; f.dot(cx + k * z.real, cy - k * z.imag, 2)
    if n < 4:
        f.arrow(cx, cy, cx + k * z.real, cy - k * z.imag, .9, s=3); f.text(cx + 1.22 * k * z.real, cy - 1.22 * k * z.imag + 3, "*z*" + ("" if n == 1 else f"^{n}"), 7.8)
f.text(cx, 91, "powers form a spiral", 7.4, ital=True); f.save("06A-05")

f = Fig()
ox, oy, r = 68, 46, 27; f.arrow(ox - 60, oy, ox + 48, oy, .7, s=4); f.arrow(ox, oy + 40, ox, oy - 41, .7, s=4); f.line(ox - 60, oy, ox, oy, 2.4, 2); f.circle(ox, oy, 2.6, "w", 1); f.arc(ox, oy, r, 0, 172, 1, arrow=True); f.arc(ox, oy, r - 7, -172, 0, 1); f.text(ox - 26, oy - 30, "*θ* → π", 7.8); f.text(ox - 27, oy + 33, "*θ* → −π", 7.8); f.text(ox + 40, oy - 5, "Re", 7.5); f.text(ox + 9, 9, "Im", 7.5); f.text(ox - 44, oy + 11, "branch cut", 7.2, ital=True)
a = f.axes(166, 10, 88, 62, (-4, 10), (-8, 8), "", "", ((0, "ln *r*"),), ((-2 * pi, "−2π"), (0, "0"), (2 * pi, "2π")), grid=False)
f.rect(a.X(-4), a.Y(pi), 88, a.Y(-pi) - a.Y(pi), "g", .6, 1); a.vline(0, 0, .7); th = .8
for i in (-1, 0, 1):
    a.dots([(0, th + 2 * pi * i)], 2.6, "k" if i == 0 else "w")
a.text(.7, th - .55, "principal value", "s", 7.5); a.text(.7, th + 2 * pi - .9, "*θ* + 2π", "s", 7.5); a.text(.7, th - 2 * pi - .6, "*θ* − 2π", "s", 7.5); f.text(210, 91, "plane of log *z*", 7.4, ital=True); f.save("06A-06")

f = Fig()
cx, cy, r = 40, 42, 28; ph = radians(50); f.circle(cx, cy, r, "l", .8); f.line(cx - r - 4, cy, cx + r + 6, cy, .5); f.line(cx, cy - r - 4, cx, cy + r + 4, .5); f.arrow(cx, cy, cx + r * cos(ph), cy - r * sin(ph), 1.6); f.arc(cx, cy, 12, 0, 50, .8); f.text(cx + 16, cy - 5, "*φ*", 8); f.text(cx + 5, cy - 16, "*A*", 8.5); f.arc(cx, cy, r + 5, 55, 95, .9, arrow=True); f.text(cx + 14, cy - r - 8 + 4, "*ω*", 8.5); f.text(cx, 88, "pointer at *t* = 0", 7.4, ital=True)
a = f.axes(102, cy - r * 1.2, 150, 2.4 * r, (-.5, 2 * pi), (-1.2, 1.5), "", "", ((0, "0"), (pi, "½ *T*"), (2 * pi, "*T*")), ((-1, "−*A*"), (0, "0"), (1, "*A*")), grid=False); a.hline(0, 0, .6); a.vline(0, 0, .6); a.curve(cos, dash=1, w=1); a.curve(lambda t: cos(t + ph), w=1.5); a.dots([(0, cos(ph))], 2.3); a.vline(2 * pi - ph, 2, .8, 0, 1.25); a.vline(2 * pi, 2, .8, 0, 1.25); f.arrow(a.X(2 * pi - ph), a.Y(1.2), a.X(2 * pi), a.Y(1.2), .7, both=True, s=2.6); f.text(a.X(2 * pi - ph / 2), a.Y(1.2) - 3.5, "*φ*/*ω*", 7.8)
f.save("06A-07")

f = Fig()
cx, cy, r = 50, 46, 34; t = radians(52); f.circle(cx, cy, r, None, .6, 2); f.line(cx - 40, cy, cx + 50, cy, .6); f.line(cx, cy - 40, cx, cy + 40, .6); paper_x, paper_y = cx + r * cos(t), r * sin(t); f.arrow(cx, cy, paper_x, cy - paper_y, 1.3); f.arrow(cx, cy, paper_x, cy + paper_y, 1.3); f.line(paper_x, cy - paper_y, cx + 2 * r * cos(t), cy, .8, 1); f.line(paper_x, cy + paper_y, cx + 2 * r * cos(t), cy, .8, 1); f.dot(cx + 2 * r * cos(t), cy, 2.4); f.arc(cx, cy, 12, 0, 52, .8, arrow=True); f.arc(cx, cy, 12, -52, 0, .8); f.text(paper_x + 5, cy - paper_y, "*e*^{iθ}", 8.5, "s"); f.text(paper_x + 5, cy + paper_y + 6, "*e*^{−iθ}", 8.5, "s"); f.text(cx + 2 * r * cos(t) + 5, cy - 4, "2 cos *θ*", 8, "s")
a = f.axes(158, 10, 92, 62, (-2, 2), (-3.7, 3.8), "*x*", "", (-2, -1, 0, 1, 2), (-2, 0, 1, 3)); a.hline(0, 0, .6); a.vline(0, 0, .6); a.curve(cosh, w=1.4); a.curve(sinh, dash=1, w=1.3); a.text(-1.2, 2.5, "cosh *x*", "s", 7.8); a.text(-1.1, -2.6, "sinh *x*", "s", 7.8); assert abs(cosh(1.3) ** 2 - sinh(1.3) ** 2 - 1) < 1e-12; f.save("06A-08")
