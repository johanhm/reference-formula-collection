"""Draw figures for vibration and acoustics (20A, 20B) and for waves and optics (21A, 21B)."""

from __future__ import annotations

from math import (
    asin,
    atan2,
    cos,
    cosh,
    degrees,
    exp,
    hypot,
    log10,
    pi,
    radians,
    sin,
    sinh,
    sqrt,
    tan,
)

from figkit import WIDE, Fig, Point, span


def ground(f: Fig, x: float, y: float, X: float, h: float =5):
    """Fixed surface: line with hatching below."""
    f.rect(x, y, X - x, h, "h1", 0)
    f.line(x, y, X, y, 1.1)


def wall(f: Fig, x: float, y: float, Y: float, side: float =-1, w: float =5):
    """Clamped wall: vertical line at x, hatched on the given side."""
    f.rect(x if side > 0 else x - w, y, w, Y - y, "h1", 0)
    f.line(x, y, x, Y, 1.2)


def spring(f: Fig, x: float, y: float, X: float, Y: float, turns: int =6, amp: float =4.5, lead: float =5, w: float =.9):
    """Coil spring with straight ends, so that it never overlaps its supports."""
    L = hypot(X - x, Y - y); u, v = (X - x) / L, (Y - y) / L
    f.line(x, y, x + u * lead * 1.6, y + v * lead * 1.6, w); f.line(X - u * lead, Y - v * lead, X, Y, w)
    return f.coil(x + u * lead * 1.6, y + v * lead * 1.6, X - u * lead, Y - v * lead, turns, amp, w)


def damper(f: Fig, x: float, y: float, X: float, Y: float, w: float =9):
    """Viscous damper drawn along a vertical line x = X."""
    m = (y + Y) / 2
    f.line(x, y, x, m - 1, .9); f.line(x - w / 2 + 1.5, m - 1, x + w / 2 - 1.5, m - 1, 1.2)
    f.poly([(x - w / 2, m - 6), (x - w / 2, m + 5), (x + w / 2, m + 5), (x + w / 2, m - 6)], .9); f.line(x, m + 5, x, Y, .9)


# ---- 20A Vibration
f = Fig()
cx, cy, r, w0 = 38, 42, 28, 40
f.circle(cx, cy, r, None, .8); f.line(cx, cy - r - 5, cx, cy + r + 5, .5, 3); px, py = cx - r * sin(radians(w0)), cy - r * cos(radians(w0)); f.arrow(cx, cy, px, py, 1.4); f.arc(cx, cy, 14, 90, 90 + w0, .7, arrow=True); f.text(cx + 4, cy - 12, "ω*t*", 7.5, "s"); f.text(cx, 89, "rotating pointer", 7.5)
a = f.axes(96, 14, 158, 56, (0, 360), (-1, 1), "ω*t* [°]", "", (0, 90, 180, 270, 360), ((-1, "−1"), (0, "0"), (1, "1")))
a.curve(lambda q: cos(radians(q)), w=1.6); a.curve(lambda q: -sin(radians(q)), dash=1, w=1.1); a.curve(lambda q: -cos(radians(q)), dash=2, w=1.1); f.line(px, py, a.X(w0), py, .5, 1); f.dot(a.X(w0), py, 2); assert abs(a.Y(cos(radians(w0))) - py) < .01
f.text(a.X(0) + 12, 9, "*x*/*A*", 7.5); f.text(a.X(180), 9, "*a*/(ω^2*A*)", 7.5); f.text(a.X(270) + 2, 9, "*v*/(ω*A*)", 7.5); f.save("20A-01")

f = Fig()
for i, (nm, fm) in enumerate((("mass and spring", "√(*k*/*m*)"), ("pendulum", "√(*g*/*l*)"), ("torsion", "√(*k*_t/*J*)"), ("coil and capacitor", "1/√(*L* *C*)"))):
    x = 33 + 65.5 * i; f.text(x, 90, nm, 7.2); f.text(x, 78, "ω_n = " + fm, 7.8)
    if i < 3:
        f.rect(x - 18, 3, 36, 4, "h1", 0); f.line(x - 18, 7, x + 18, 7, 1.1)
    if i == 0:
        spring(f, x, 7, x, 38, 5, 5, 4); f.rect(x - 11, 38, 22, 17, "g", 1); f.text(x, 49, "*m*", 8.5); f.text(x + 10, 26, "*k*", 8.5, "s"); f.arrow(x + 17, 40, x + 17, 58, .8, both=True, s=3.5)
    elif i == 1:
        f.line(x, 7, x, 58, .5, 3); f.line(x, 7, x + 17, 50, 1); f.circle(x + 17, 50, 5.5, "gg", 1); f.text(x + 14, 28, "*l*", 8.5, "s"); f.arc(x, 7, 47, 252, 288, .6, 1)
    elif i == 2:
        f.line(x, 7, x, 44, 2); f.ellipse(x, 52, 20, 6, "g", 1); f.poly([(x - 20, 46), (x - 20, 52), (x + 20, 52), (x + 20, 46)], 0, 0, "g", True); f.line(x - 20, 46, x - 20, 52, 1); f.line(x + 20, 46, x + 20, 52, 1); f.ellipse(x, 46, 20, 6, "l", 1); f.line(x, 30, x, 46, 2); f.text(x + 6, 26, "*k*_t", 8.5, "s"); f.arc(x, 41, 13, 200, 340, .9, arrow=True); f.text(x + 23, 58, "*J*", 8.5, "s")
    else:
        f.line(x - 16, 16, x + 16, 16, .9); f.line(x - 16, 56, x + 16, 56, .9); f.line(x - 16, 16, x - 16, 24, .9); f.line(x - 16, 48, x - 16, 56, .9); f.coil(x - 16, 24, x - 16, 48, 5, 4, .9); f.line(x + 16, 16, x + 16, 34, .9); f.line(x + 16, 38, x + 16, 56, .9); f.line(x + 8, 34, x + 24, 34, 1.3); f.line(x + 8, 38, x + 24, 38, 1.3); f.text(x - 8, 39, "*L*", 8.5, "s"); f.text(x + 7, 47, "*C*", 8.5, "s")
assert abs(sqrt(9810) / (2 * pi) - 15.76) < .01; f.save("20A-02")


def free(z: float, t: float):
    """Displacement after release from rest at 1; time in units of 1/omega_n."""
    if z < 1:
        wd = sqrt(1 - z * z); return exp(-z * t) * (cos(wd * t) + z / wd * sin(wd * t))
    if z == 1:
        return exp(-t) * (1 + t)
    q = sqrt(z * z - 1); return exp(-z * t) * (cosh(q * t) + z / q * sinh(q * t))


f = Fig()
a = f.graph((0, 14), (-1, 1.05), "time ω_n *t* [rad]", "*x*/*x*_0", (0, 2, 4, 6, 8, 10, 12, 14), ((-1, "−1"), (-.5, "−0.5"), (0, "0"), (.5, "0.5"), (1, "1")))
a.hline(0, 0, .5); a.curve(lambda t: free(.1, t), w=1.1, dash=2); a.curve(lambda t: free(.4, t), dash=3, w=1.1); a.curve(lambda t: free(1, t), w=1.7); a.curve(lambda t: free(2.5, t), dash=1)
a.text(6.9, .62, "ζ = 0.1", "s", 7.5); a.text(3.2, -.56, "0.4", "m", 7.5); a.text(3.6, .56, "ζ = 2.5", "s", 7.5); a.text(9.4, -.85, "bold: ζ = 1, critical", "s", 7.5); f.save("20A-03")

f = Fig()
z = .05; a = f.graph((0, 32), (-1.35, 1.2), "time ω_n *t* [rad]", "*x*/*A*", (0, 10, 20, 30), ((-1, "−1"), (0, "0"), (1, "1"))); wd = sqrt(1 - z * z); a.hline(0, 0, .5)
a.curve(lambda t: exp(-z * t) * cos(wd * t), w=1.4, count=500); a.curve(lambda t: exp(-z * t), dash=1, w=.8); a.curve(lambda t: -exp(-z * t), dash=1, w=.8); period = 2 * pi / wd; assert abs(1 - exp(-z * period) - .27) < .001
for i in (1, 2):
    a.dots([(i * period, exp(-z * i * period))], 2.1); a.text(i * period, exp(-z * i * period) + .2, f"*x*_{i}", "m", 8.5)
a.f.arrow(a.X(period), a.Y(-1.2), a.X(2 * period), a.Y(-1.2), .7, both=True, s=3.5); a.vline(period, 2, .5, -1.3, .7); a.vline(2 * period, 2, .5, -1.3, .5); a.text(1.5 * period, -1.07, "2π/ω_d", "m", 7.5); a.text(17.5, .72, "envelope e^{−ζωt}", "s", 7.5); f.save("20A-04")

f = Fig(WIDE)
ground(f, 28, 84, 96, 5); spring(f, 48, 84, 48, 50, 5, 5, 4); damper(f, 76, 50, 76, 84); f.rect(34, 30, 56, 20, "g", 1.1); f.text(62, 43, "*m*", 9); f.arrow(62, 8, 62, 29, 1.5); f.text(67, 16, "*F*_0 cos ω*t*", 8, "s"); f.text(38, 70, "*k*", 9, "e"); f.text(84, 72, "*c*", 9, "s"); f.arrow(18, 30, 18, 50, .8, both=True, s=3.5); f.text(13, 43, "*x*", 9, "e")
def G(r: float, z: float):
    return 1 / sqrt((1 - r * r) ** 2 + (2 * z * r) ** 2)
def ph(r: float, z: float):
    return degrees(atan2(2 * z * r, 1 - r * r))
a = f.axes(160, 8, 164, 76, (0, 2.5), (0, 5.5), "frequency ratio *r* = ω/ω_n", "amplitude *X* *k*/*F*_0", (0, .5, 1, 1.5, 2, 2.5), (0, 1, 2, 3, 4, 5)); b = f.axes(372, 8, 156, 76, (0, 2.5), (0, 180), "frequency ratio *r* = ω/ω_n", "phase lag θ [°]", (0, .5, 1, 1.5, 2, 2.5), (0, 45, 90, 135, 180))
for z, d, w in ((.05, 0, .9), (.1, 0, 1.6), (.25, 1, 1.2), (.5, 3, 1.1), (1, 2, 1.1)):
    a.curve(lambda r, *, z = z: G(r, z), dash=d, w=w, count=500); b.curve(lambda r, *, z = z: ph(r, z) if r != 1 else 90, dash=d, w=w, count=500)
assert abs(G(1, .1) - 5) < 1e-9
a.vline(1, 2, .5); b.vline(1, 2, .5); b.hline(90, 2, .5)
a.text(2.45, 4.7, "from top to bottom:", "e", 7.5); a.text(2.45, 4, "ζ = 0.05, 0.1, 0.25, 0.5, 1", "e", 7.5)
a.text(2.45, 1.7, "mass decides", "e", 7.3, ital=True); a.text(.04, 3, "stiffness decides", "s", 7.3, ital=True)
b.text(.8, 156, "ζ = 0.05", "e", 7.5); b.arrow(.83, 158, 1.05, 143, w=.6, s=3.5); b.text(1.75, 97, "ζ = 1", "s", 7.5); f.save("20A-05")

f = Fig()
def Tx(r: float, z: float):
    return sqrt((1 + (2 * z * r) ** 2) / ((1 - r * r) ** 2 + (2 * z * r) ** 2))
assert abs(Tx(sqrt(2), .1) - 1) < 1e-9 and abs(Tx(sqrt(2), .5) - 1) < 1e-9
a = f.axes(34, 9, 150, 62, (.2, 6), (.03, 12), "frequency ratio *r*", "transmitted *X*/*Y*", ((.2, "0.2"), (.5, "0.5"), (1, "1"), (2, "2"), (5, "5")), ((.1, "0.1"), (1, "1"), (10, "10")), logx=True, logy=True)
for z, d in ((.05, 0), (.2, 1), (.5, 2)):
    a.curve(lambda r, *, z = z: Tx(r, z), dash=d, count=500)
a.hline(1, 0, .6); a.dots([(sqrt(2), 1)], 2.2); a.text(1.7, 1.35, "√2", "s", 8); a.text(1.25, 6.5, "ζ = 0.05", "s", 7.5); a.text(2.4, .072, "0.05", "e", 7.5); a.text(3.1, .5, "0.5", "s", 7.5); a.text(.23, 2.6, "harm", "s", 7.5, ital=True); a.text(1, .06, "isolation", "e", 7.5, ital=True); a.arrow(1.03, .07, 1.75, .16, w=.6, s=3.5)
f.rect(204, 18, 46, 18, "g", 1); f.text(227, 30, "*m*", 9); spring(f, 216, 60, 216, 36, 4, 4.5, 3); damper(f, 239, 36, 239, 60); f.rect(198, 60, 58, 6, "gg", 1); f.arrow(191, 57, 191, 69, .8, both=True, s=3.5); f.text(191, 78, "*Y*", 8.5); f.arrow(197, 20, 197, 34, .8, both=True, s=3.5); f.text(197, 14, "*X*", 8.5); f.text(227, 78, "moving base", 7.5); f.save("20A-06")

f = Fig()
for y, s1, s2, lab in ((22, 1, 1, "ω_1 = √(*k*/*m*): together"), (62, 1, -1, "ω_2 = √(3*k*/*m*): opposite")):
    wall(f, 10, y - 9, y + 9); wall(f, 132, y - 9, y + 9, 1)
    x1, x2 = 40, 88; spring(f, 10, y, x1, y, 4, 3.4, 4, .8); spring(f, x1 + 14, y, x2, y, 4, 3.4, 4, .8); spring(f, x2 + 14, y, 132, y, 4, 3.4, 4, .8)
    for x, s in ((x1, s1), (x2, s2)):
        f.rect(x, y - 7, 14, 14, "g", 1); f.arrow(x + 7 - 8 * s, y - 12, x + 7 + 9 * s, y - 12, 1.3, s=4)
    f.text(71, y + 21, lab, 7.5)
bl = (1.8751041, 4.6940911, 7.8547574)
def sg(q: float):
    return (cosh(q) + cos(q)) / (sinh(q) + sin(q))
for i, q in enumerate(bl):
    y = 16 + 27 * i
    def sh(t: float, *, q: float = q):
        return cosh(q * t) - cos(q * t) - sg(q) * (sinh(q * t) - sin(q * t))
    m = abs(sh(1)); wall(f, 160, y - 8, y + 8); f.line(160, y, 226, y, .5, 1); f.poly([(160 + 66 * t, y - 8 * sh(t) / m) for t in span(0, 1, 80)], 1.5); f.poly([(160 + 66 * t, y + 8 * sh(t) / m) for t in span(0, 1, 80)], .6, 2); f.text(232, y + 3, ("*f*_1", f"{(q / bl[0]) ** 2:.1f} *f*_1", f"{(q / bl[0]) ** 2:.1f} *f*_1")[i], 7.8, "s")
assert abs((bl[1] / bl[0]) ** 2 - 6.27) < .01; f.text(192, 91, "cantilever", 7.5); f.save("20A-07")

# ---- 20B Acoustics
f = Fig()
med = (("carbon dioxide", sqrt(1.289 * 188.9 * 293.15)), ("air", sqrt(1.4 * 287.05 * 293.15)), ("helium", sqrt(1.667 * 2077.1 * 293.15)), ("water", sqrt(2.19e9 / 998.2)), ("concrete", sqrt(30e9 / 2400)), ("aluminum rod", sqrt(70e9 / 2700)), ("steel rod", sqrt(210e9 / 7850)))
assert abs(med[1][1] - 343.2) < .1 and abs(med[3][1] - 1481) < 2
for i, (s, c) in enumerate(med):
    y = 6 + 11 * i; w = 150 * c / 5500; f.text(66, y + 7, s, 7.5, "e"); f.rect(70, y, w, 8.2, "gg" if i < 3 else "g" if i == 3 else "h1", .8); f.text(74 + w, y + 7, f"{round(c, -1):.0f} m/s" if c > 400 else f"{c:.0f} m/s", 7.5, "s")
f.line(70, 3, 70, 83, .9); f.save("20B-01")

f = Fig()
sx, sy = 14, 44; f.dot(sx, sy, 3); l = 44
def sq(d: float, u: float, v: float):
    return (sx + d * l * .98 + u * d * 5, sy + v * d * 8 - u * d * 5)
for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
    f.line(sx, sy, *sq(3, u, v), .5)
for d in (1, 2, 3):
    f.poly([sq(d, u, v) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], 1, 0, ("gg", "g", "l")[d - 1], True)
    for i in range(1, d):
        q = -1 + 2 * i / d; f.line(*sq(d, q, -1), *sq(d, q, 1), .5); f.line(*sq(d, -1, q), *sq(d, 1, q), .5)
f.text(sx + l, 69, "*r*", 8); f.text(sx + 2 * l - 4, 83, "2*r*", 8); f.text(sx + 3 * l - 4, 92, "3*r*", 8)
f.text(sx, 57, "*W*", 9); a = f.axes(196, 9, 58, 62, (1, 10), (-22, 0), "distance *r*/*r*_1", "level [dB]", ((1, "1"), (2, "2"), (5, "5"), (10, "10")), (-20, -12, -6, 0), logx=True); a.curve(lambda r: -20 * log10(r)); a.dots([(2, -6.02), (4, -12.04)], 2); f.save("20B-02")

f = Fig(WIDE)
a = f.axes(40, 8, 262, 78, (20, 20000), (-10, 140), "frequency [Hz]", "sound pressure level [dB]", ((20, "20"), (50, "50"), (100, "100"), (200, "200"), (500, "500"), (1000, "1k"), (2000, "2k"), (5000, "5k"), (10000, "10k"), (20000, "20k")), (0, 20, 40, 60, 80, 100, 120, 140), logx=True)
def th(q: float):
    return 3.64 * (q / 1000) ** -.8 - 6.5 * exp(-.6 * (q / 1000 - 3.3) ** 2) + 1e-3 * (q / 1000) ** 4
assert abs(th(1000) - 3.4) < .1 and th(3300) < -4
def pain(q: float):
    return 128 - 8 * exp(-.5 * ((log10(q) - log10(3500)) / .35) ** 2)
up = [(q, pain(q)) for q in (20 * 1000 ** t for t in span(0, 1, 80))]; lo = [(q, min(th(q), pain(q))) for q in (20 * 1000 ** t for t in span(1, 0, 200))]
f.poly([(a.X(p), a.Y(q)) for p, q in up + lo], 0, 0, "l", True); a.data(up, 1.1, 1); a.data([(q, v) for q, v in reversed(lo) if v < pain(q) - .5], 1.6)
def blob(x0: float, x1: float, y0: float, y1: float):
    return f.poly([(a.X(sqrt(x0 * x1) * (x1 / x0) ** (.5 * (abs(cos(t)) ** .7) * (1 if cos(t) >= 0 else -1))), a.Y((y0 + y1) / 2 + (y1 - y0) / 2 * abs(sin(t)) ** .7 * (1 if sin(t) >= 0 else -1))) for t in span(0, 2 * pi, 80)], .8, 0, "g" if x0 < 90 else "gg", True)
blob(45, 14000, 28, 100); blob(140, 7000, 42, 72); a.text(980, 53, "speech", "m", 7.8); a.text(480, 84, "music", "m", 7.8); a.text(60, 112, "threshold of pain", "s", 7.5); a.text(24, 0, "threshold of hearing", "s", 7.5)
X, y0, k = 372, 84, .56
def Yl(v: float):
    return y0 - k * v
f.rect(X, Yl(140) + .8, 9, k * 140, "w", .9)
for i in range(7):
    f.rect(X, Yl(20 * (i + 1)), 9, 20 * k, ("w", "l", "l", "g", "gg", "#999", "k")[i], .7); 
for v, p in ((0, "20 µPa"), (20, "200 µPa"), (40, "2 mPa"), (60, "20 mPa"), (80, "0.2 Pa"), (100, "2 Pa"), (120, "20 Pa"), (140, "200 Pa")):
    f.text(X - 4, Yl(v) + 2.5, f"{v}", 7.5, "e"); f.text(X - 21, Yl(v) + 2.5, p, 7, "e"); assert abs(20e-6 * 10 ** (v / 20) - {0: 20e-6, 20: 2e-4, 40: 2e-3, 60: .02, 80: .2, 100: 2, 120: 20, 140: 200}[v]) < 1e-9
for v, s in ((0, "hearing threshold at 1 kHz"), (22, "rustling leaves, quiet studio"), (40, "quiet library"), (60, "conversation at 1 m"), (73, "vacuum cleaner"), (86, "from 85 dB(A) all day: hearing protection"), (100, "night club, circular saw"), (118, "thunder nearby, rock concert"), (136, "jet engine at 30 m: pain, instant harm")):
    f.line(X + 9, Yl(v), X + 13, Yl(v), .6); f.text(X + 16, Yl(v) + 2.5, s, 7.3, "s")
f.text(X + 5, 99, "level [dB] and RMS pressure in air", 7.3); f.save("20B-03")

f = Fig()
a = f.graph((0, 15), (0, 3.4), "difference between two levels [dB]", "add to higher [dB]", (0, 3, 6, 9, 12, 15), (0, 1, 2, 3))
def ad(d: float):
    return 10 * log10(1 + 10 ** (-d / 10))
assert abs(ad(6) - .97) < .01 and abs(10 * log10(10 ** 8 + 10 ** 7.4) - 80.97) < .01
a.curve(ad); a.dots([(0, ad(0)), (6, ad(6)), (10, ad(10))], 2.1); a.text(.5, 3.02, "equal: +3 dB", "s", 7.5); a.text(6.3, 1.15, "6 dB apart: +1 dB", "s", 7.5); a.text(9.9, .62, "10 dB: +0.4 dB", "s", 7.5); f.save("20B-04")

f = Fig()
sx, sy = 80, 44; f.line(8, sy, 114, sy, .4, 3)
for i in range(1, 6):
    r = 8 * i; f.circle(sx - .6 * r, sy, r, None, .8)
f.dot(sx, sy, 2.6); f.arrow(sx, sy, sx + 26, sy, 1.4); f.text(60, 91, "slower than sound", 7.5); f.text(90, 13, "high tone", 7.3, "s"); f.text(3, 9, "low tone", 7.3, "s")
sx = 236; assert abs(degrees(asin(.5)) - 30) < 1e-9
for i in range(1, 6):
    r = 7.4 * i; f.circle(sx - 2 * r, sy, r, None, .8)
for s in (-1, 1):
    f.line(sx, sy, sx - 66, sy + s * 66 * tan(radians(30)), 1.5)
f.dot(sx, sy, 2.6); f.arrow(sx, sy, sx + 20, sy, 1.4); f.text(204, 91, "faster than sound: Mach cone", 7.5); f.arc(sx, sy, 24, 180, 210, .7); f.line(sx - 60, sy, sx, sy, .4, 3); f.text(sx - 20, sy + 21, "μ = 30°", 7.5, "s"); f.save("20B-05")

f = Fig()
for c, (x, closed) in enumerate(((14, 0), (146, 1))):
    l = 82; f.text(x + l / 2, 9, "both ends open" if not closed else "left end closed", 7.5, bold=True)
    for n_ in (1, 2, 3):
        y = 25 + 23 * (n_ - 1); f.line(x, y - 9, x + l, y - 9, 1.2); f.line(x, y + 9, x + l, y + 9, 1.2)
        if closed:
            f.rect(x - 4, y - 9.6, 4, 19.2, "k", 0)
        def evaluate_20b_06(t: float, *, n_: float = n_):
            return sin(n_ * pi * t)
        def evaluate_20b_06_2(t: float, *, n_: float = n_):
            return cos((2 * n_ - 1) * pi * t / 2)
        p = evaluate_20b_06 if not closed else evaluate_20b_06_2
        up_ = [(x + l * t, y - 7 * p(t)) for t in span(0, 1, 80)]; dn = [(x + l * t, y + 7 * p(t)) for t in span(1, 0, 80)]; f.poly(up_ + dn, 0, 0, "g", True); f.poly(up_, 1); f.poly(dn, 1, 1)
        q = n_ if not closed else 2 * n_ - 1; f.text(x + l + 5, y + 2.5, "*f*_1" if q == 1 else f"{q} *f*_1", 8, "s")
    f.text(x + l / 2, 91, "*f*_1 = *c*/(2*L*)" if not closed else "*f*_1 = *c*/(4*L*)", 7.8)
f.save("20B-06")

f = Fig()
a = f.graph((0, 1.2), (0, 95), "time after the sound stops [s]", "level [dB]", (0, .2, .4, .6, .8, 1, 1.2), (0, 30, 60, 90)); 
for a__value, d in ((40, 0), (100, 1)):
    period = .161 * 200 / a__value; a.data([(0, 90), (period, 30)], 1.4, d); a.dots([(period, 30)], 2.1); assert abs(period - {40: .805, 100: .322}[a__value]) < 1e-9
a.data([(.805, 30), (1.2, 90 - 60 * 1.2 / .805)], .7, 2); a.hline(90, 2, .6); a.hline(30, 2, .6); a.arrow(1.12, 90, 1.12, 30, w=.7, both=True, s=3.5); a.text(1.1, 60, "60 dB", "e", 7.5); a.text(.5, 60, "hard room: 0.8 s", "s", 7.5); a.text(.02, 14, "damped room: 0.3 s", "s", 7.5); f.save("20B-07")

# ---- 21A Waves
f = Fig()
a = f.axes(24, 12, 226, 58, (0, 2.25), (-1.25, 1.25), "position *x*/λ", "", (0, .5, 1, 1.5, 2), ()); a.hline(0, 0, .5); a.curve(lambda x: cos(2 * pi * x), w=1.5); a.curve(lambda x: cos(2 * pi * (x - .125)), dash=1, w=1.1)
f.arrow(a.X(1), 10, a.X(2), 10, .6, both=True, s=3.5); f.text(a.X(1.5), 7, "λ", 9); a.arrow(.5, 0, .5, -1, w=.7, both=True, s=3.5); a.text(.52, -.45, "*A*", "s", 8.5); f.arrow(a.X(1.36), a.Y(.45), a.X(1.36) + 26, a.Y(.45), 1.3); f.text(a.X(1.36) + 30, a.Y(.45) + 3, "*v*", 9, "s"); f.text(16, 44, "*y*", 9); f.save("21A-01")

f = Fig()
a = f.axes(30, 9, 84, 62, (0, 1), (0, 1.15), "wave number *k*", "ω", (), ()); a.curve(lambda k: sqrt(k), w=1.5); k0 = .45; w_ = sqrt(k0); a.data([(0, 0), (1, w_ / k0)], .9, 1); vg = .5 / w_; a.data([(.1, w_ - vg * .35), (.95, w_ + vg * .5)], .9, 2); a.dots([(k0, w_)], 2.2); assert abs(vg / (w_ / k0) - .5) < 1e-9
a.text(.58, 1.02, "slope *v*_p", "e", 7.5); a.text(.6, .62, "slope *v*_g", "s", 7.5)
def pk(t: float):
    return exp(-((t - .5) / .2) ** 2)
f.line(140, 44, 256, 44, .4); f.poly([(140 + 116 * t, 44 - 24 * pk(t) * cos(2 * pi * 9 * (t - .5))) for t in span(0, 1, 400)], 1.1); f.poly([(140 + 116 * t, 44 - 24 * pk(t)) for t in span(0, 1, 60)], .8, 1); f.poly([(140 + 116 * t, 44 + 24 * pk(t)) for t in span(0, 1, 60)], .8, 1)
f.arrow(202, 11, 220, 11, 1.4); f.text(198, 14, "envelope *v*_g", 7.5, "e"); f.arrow(202, 80, 238, 80, 1.4); f.text(198, 83, "crests *v*_p", 7.5, "e"); f.save("21A-02")

f = Fig()
for i in range(4):
    x, y = 12 + 130 * (i % 2), 22 + 43 * (i // 2); l = 84; q = i + 1; f.line(x, y - 11, x, y + 11, 1.6); f.line(x + l, y - 11, x + l, y + 11, 1.6)
    f.poly([(x + l * t, y - 11 * sin(q * pi * t)) for t in span(0, 1, 80)], 1.3); f.poly([(x + l * t, y + 11 * sin(q * pi * t)) for t in span(0, 1, 80)], .9, 1); f.poly([(x + l * t, y - 5.5 * sin(q * pi * t)) for t in span(0, 1, 80)], .5); f.poly([(x + l * t, y + 5.5 * sin(q * pi * t)) for t in span(0, 1, 80)], .5)
    for j in range(q + 1):
        f.dot(x + l * j / q, y, 1.9)
    f.text(x + l + 5, y + 3, "*f*_1" if q == 1 else f"{q} *f*_1", 8, "s"); f.text(x + l / 2, y + 20, ("λ = 2*L*", "λ = *L*", "λ = ⅔ *L*", "λ = ½ *L*")[i], 7.5)
f.save("21A-03")

f = Fig()
for i, (fr, y) in enumerate(((20, 12), (22, 27))):
    f.text(30, y + 2.5, f"{fr} Hz", 7.5, "e"); f.poly([(36 + 216 * t, y - 5 * cos(2 * pi * fr * t)) for t in span(0, 1, 900)], .7)
a = f.axes(36, 38, 216, 34, (0, 1), (-2.1, 2.1), "time [s]", "", (0, .25, .5, .75, 1), ()); a.curve(lambda t: cos(2 * pi * 20 * t) + cos(2 * pi * 22 * t), w=.9, count=1500)
for s in (-1, 1):
    a.curve(lambda t, *, s = s: s * 2 * abs(cos(2 * pi * t)), w=.9, dash=1)
f.text(30, 57.5, "sum", 7.5, "e"); f.save("21A-04")

f = Fig()
for (x, r_value, s1, s2) in ((10, .5, "soft", "hard"), (138, -.5, "hard", "soft")):
    period = 1 + r_value; w_value = 114; xm = x + w_value / 2; f.text(x + w_value / 4, 9, s1, 7.5, bold=True); f.text(x + 3 * w_value / 4, 9, s2, 7.5, bold=True); f.rect(x if s1 == "hard" else xm, 13, w_value / 2, 68, "l", 0); f.line(xm, 4, xm, 82, .9)
    def pl(u: float, c: float, w_: float):
        return exp(-((u - c) / w_) ** 2)
    v1, v2 = (1, 2) if s2 == "hard" else (1, .5)
    y = 42; f.line(x, y, x + w_value, y, .5); f.poly([(x + w_value * t, y - 15 * pl(w_value * t, 26, 7)) for t in span(0, .5, 60)], 1.4); f.arrow(x + 36, 30, x + 50, 30, 1.1, s=4); f.text(x + 2, 24, "before", 7.3, "s")
    y = 68; f.text(x + 2, 60, "after", 7.3, "s"); f.line(x, y, x + w_value, y, .5); f.poly([(x + w_value * t, y - 15 * r_value * pl(w_value * t, 32, 7)) for t in span(0, .5, 60)] + [(x + w_value * t, y - 15 * period * pl(w_value * t, 57 + (57 - 32) * (1.25 if v2 > 1 else .8), 7 * (1.35 if v2 > 1 else .75))) for t in span(.5, 1, 60)], 1.4)
    f.text(x + 28, 90, f"*R* = {r_value:+g}".replace("-", "−"), 7.8); f.text(x + 88, 90, f"*T* = {period:g}", 7.8)
assert abs((3 - 1) / 4 - .5) < 1e-9; f.save("21A-05")

f = Fig()
x0, y0, l, a__value = 26, 42, 190, 30; f.arrow(x0 - 8, y0, x0 + l + 18, y0, .8); f.text(x0 + l + 22, y0 + 3, "*c*", 9, "s")
def E_(t: float):
    return sin(2 * pi * 1.5 * t)
Bx, By = -13, 11
f.poly([(x0, y0)] + [(x0 + l * t + Bx * E_(t), y0 + By * E_(t)) for t in span(0, 1, 120)] + [(x0 + l, y0)], .9, 0, "g", True); f.poly([(x0 + l * t, y0 - a__value * E_(t)) for t in span(0, 1, 120)], 1.5)
for i in range(1, 24):
    t = i / 24; s = E_(t)
    if abs(s) > .2:
        f.arrow(x0 + l * t, y0, x0 + l * t, y0 - a__value * s, .7, s=3); f.line(x0 + l * t, y0, x0 + l * t + Bx * s, y0 + By * s, .5)
f.line(x0 - 8, y0, x0 + l, y0, .8); f.text(x0 + l / 6 + 13, 14, "electric field *E*", 7.8, "s"); f.text(12, 68, "magnetic field *B*", 7.8, "s"); f.line(x0, y0 + 0, x0, y0, .1); xa, xb = x0 + l / 6, x0 + l * 5 / 6; f.arrow(xa, 88, xb, 88, .6, both=True, s=3.5); f.text((xa + xb) / 2, 85.5, "λ", 9)
Er = sqrt(1361 / (299792458 * 8.8541878e-12)); assert abs(Er - 716) < .5 and abs(Er / 299792458 * 1e6 - 2.39) < .01; f.save("21A-06")

f = Fig(WIDE)
def lx(lam: float):
    return 20 + 500 * (3 - log10(lam)) / 15
for lo_, hi_, s, fl in ((1e3, 1, "radio", "w"), (1, 1e-3, "microwave", "l"), (1e-3, 7.5e-7, "infrared", "g"), (7.5e-7, 3.8e-7, "", "k"), (3.8e-7, 1e-8, "ultraviolet", "g"), (1e-8, 1e-11, "X-ray", "l"), (1e-11, 1e-12, "gamma", "w")):
    f.rect(lx(lo_), 34, lx(hi_) - lx(lo_), 13, fl, .8); f.text((lx(lo_) + lx(hi_)) / 2, 43.5, s, 7.8, bold=True)
for e_, s in ((3, "1 km"), (0, "1 m"), (-3, "1 mm"), (-6, "1 µm"), (-9, "1 nm"), (-12, "1 pm")):
    x = lx(10.0 ** e_); f.line(x, 47, x, 50, .7); f.text(x, 57.5, s, 7.3)
for q, s in ((3e5, "300 kHz"), (3e8, "300 MHz"), (3e11, "300 GHz"), (3e14, "300 THz"), (3e17, "3 × 10^{17} Hz"), (3e20, "3 × 10^{20} Hz")):
    x = lx(3e8 / q); f.line(x, 31, x, 34, .7); f.text(x + {3e14: 11, 3e20: -24}.get(q, 0), 28.5, s, 7.3)
use = ((3, "FM radio 3 m", 0), (.1224, "Wi-Fi, microwave oven 12 cm", 1), (3.9e-3, "car radar 3.9 mm", 0), (9.5e-6, "heat of the body 10 µm", 1), (1.55e-6, "optical fiber 1.55 µm", 0), (1.35e-8, "chip lithography 13.5 nm", 1), (5e-11, "medical X-ray 0.05 nm", 0), (1.1e-12, "cobalt-60", 1)) 
for lam, s, up_ in use:
    x = lx(lam); f.line(x, 34, x, 20 if up_ == 0 else 11, .45, 2); f.text({1.55e-6: 328, 1.1e-12: 516}.get(lam, x), 18 if up_ == 0 else 9, s, 7.3)
X0, X1 = 150, 470
def vx(nm: float):
    return X0 + (X1 - X0) * (780 - nm) / 400
f.line(lx(7.5e-7), 47, X0, 75, .5); f.line(lx(3.8e-7), 47, X1, 75, .5); f.rect(X0, 75, X1 - X0, 17, "w", .9)
for a_, b_, s, fl in ((780, 625, "red", "#c8c8c8"), (625, 590, "orange", "#d9d9d9"), (590, 565, "yellow", "#ececec"), (565, 500, "green", "#ffffff"), (500, 485, "", "#ececec"), (485, 450, "blue", "#d9d9d9"), (450, 380, "violet", "#c8c8c8")):
    f.rect(vx(a_), 75, vx(b_) - vx(a_), 17, fl, .6); f.text((vx(a_) + vx(b_)) / 2, 86, s, 7 if len(s) < 6 else 6.5)
for nm in (780, 700, 600, 555, 500, 400):
    f.line(vx(nm), 92, vx(nm), 95, .6); f.text(vx(nm), 103, f"{nm}", 7.3)
f.text(X0 - 8, 86, "visible light", 7.8, "e", bold=True); f.text(X0 - 8, 103, "wavelength [nm]", 7.3, "e"); f.text(X1 + 8, 81, "eye most sensitive", 7.3, "s"); f.text(X1 + 8, 90, "at 555 nm by day", 7.3, "s"); f.save("21A-07")

# ---- 21B Optics
f = Fig()
o_value = (118, 48); f.rect(16, 48, 232, 40, "g", 0); f.line(16, 48, 248, 48, 1.2); f.line(o_value[0], 4, o_value[0], 90, .5, 3); tc = degrees(asin(1 / 1.5)); assert abs(tc - 41.81) < .01
for q, d, w in ((22, 0, 1.1), (tc, 1, 1.1), (58, 0, 1.8)):
    q_ = radians(q); l = 40 / cos(q_) if q < 50 else 66; f.line(o_value[0] - l * sin(q_), o_value[1] + l * cos(q_), *o_value, w, d); m = .55; xm, ym = o_value[0] - m * l * sin(q_), o_value[1] + m * l * cos(q_); f.head(xm - 6 * sin(q_), ym + 6 * cos(q_), xm, ym, 4.5)
    if q < 41:
        t = asin(1.5 * sin(q_)); f.arrow(*o_value, o_value[0] + 46 * sin(t), o_value[1] - 46 * cos(t), w); f.arc(*o_value, 24, 90 - degrees(t), 90, .6); f.text(o_value[0] + 9, 19, "θ_2", 8, "s"); f.arc(*o_value, 28, 270 - q, 270, .6); f.text(o_value[0] - 9, 85, "θ_1", 8, "m")
    elif q < 45:
        f.arrow(*o_value, o_value[0] + 92, o_value[1] - 2.5, w, d); f.text(202, 40, "critical angle", 7.5)
    else:
        f.arrow(*o_value, o_value[0] + 66 * sin(q_), o_value[1] + 66 * cos(q_), w); f.text(o_value[0] + 62, 75, "totally reflected", 7.5, "s")
f.text(24, 16, "air, *n*_2 = 1", 7.5, "s"); f.text(20, 60, "glass, *n*_1 = 1.5", 7.5, "s"); f.save("21B-01")

f = Fig()
xl, y, f_, s = 112, 46, 30, 75; si = 1 / (1 / f_ - 1 / s); h = 24; hi = h * si / s; assert abs(si - 50) < 1e-9
k = 1.25; f_, s, si = f_ * k, s * k, si * k; f.line(8, y, 256, y, .5, 3); r_value = 58; f.raw(f'<path d="M{xl} {y - 36}Q{xl + 11} {y} {xl} {y + 36}Q{xl - 11} {y} {xl} {y - 36}Z" fill="#ddd" stroke="black" stroke-width="1"/>')
f.arrow(xl - s, y, xl - s, y - h, 2.2); f.arrow(xl + si, y, xl + si, y + hi, 2.2)
E = (xl + si, y + hi)
f.poly([(xl - s, y - h), (xl, y - h), (E[0] + .35 * si, y - h + (hi + h) * 1.35)], .9); f.poly([(xl - s, y - h), (E[0] + .35 * si, y + hi * 1.35)], .9, 1); f.poly([(xl - s, y - h), (xl, y + hi), (E[0] + .35 * si, y + hi)], .9, 3)
for x, t in ((xl - f_, "F"), (xl + f_, "F'")):
    f.dot(x, y, 2); f.text(x + (5 if t == "F'" else 0), y + (-5 if t == "F'" else 11), t, 8, bold=True)
f.arrow(xl - s, 88, xl, 88, .6, both=True, s=3.5); f.arrow(xl, 88, xl + si, 88, .6, both=True, s=3.5); f.text(xl - s / 2, 85, "*s*", 8.5); f.text(xl + si / 2, 85, "*s*'", 8.5); f.line(xl, 82, xl, 91, .5); f.line(xl - s, 50, xl - s, 91, .4, 2); f.line(E[0], 68, E[0], 91, .4, 2); f.text(xl - s - 1, y - h - 5, "object", 7.5); f.text(E[0] + 6, y + 9, "image", 7.5, "s"); f.save("21B-03")

f = Fig()
k = 1.6; V, y = 214, 46; f_, s, r_value = 30 * k, 75 * k, 60 * k; si = 50 * k; h = 22; hi = h * 2 / 3; f.line(60, y, 236, y, .5, 3)
arc_ = [(V - r_value + r_value * cos(t), y - r_value * sin(t)) for t in span(radians(-23.5), radians(23.5), 40)]; f.poly(arc_ + [(x + 6, q) for x, q in arc_[::-1]], 0, 0, "h1", True); f.poly(arc_, 1.6)
f.arrow(V - s, y, V - s, y - h, 2.2); f.arrow(V - si, y, V - si, y + hi, 2.2); O_ = (V - s, y - h); i_ = (V - si, y + hi)
def ex(P: Point, Q: Point, t: float):
    return (P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1]))
f.line(*O_, V, y - h, .9); f.line(V, y - h, *ex((V, y - h), i_, 1.25), .9); f.line(*O_, V, y + hi, .9, 3); f.line(V, y + hi, i_[0] - 22, y + hi, .9, 3); f.line(*O_, V, y, .9, 1); f.line(V, y, *ex((V, y), i_, 1.25), .9, 1)
f.line(V, y - 39, V, y + 39, .4, 2)
f.dot(V - f_, y, 2); f.dot(V - r_value, y, 2); f.text(V - f_, y - 12, "F", 8, bold=True); f.text(V - r_value - 1, y - 5, "C", 8, bold=True); f.text(V - s, y - h - 5, "object", 7.5); f.text(V - si - 5, y + 10, "image", 7.5, "e"); f.text(6, 18, "solid: comes in\nparallel, leaves\nthrough F", 7.3, "s"); f.text(6, 70, "dash-dot: the\nreverse", 7.3, "s"); f.save("21B-04")

f = Fig(WIDE)
def sinc2(b: float):
    return 1 if abs(b) < 1e-9 else (sin(b) / b) ** 2
def pat(u: float, N: int):
    """Intensity against u = d sin(theta)/lambda for slit width d/4 and N slits."""
    env = sinc2(pi * u / 4); q = sin(pi * u); return env * (1 if N == 1 else (1 if abs(q) < 1e-9 else (sin(N * pi * u) / (N * q)) ** 2))
assert pat(4, 2) < 1e-12 and pat(1, 6) > .8
for i, (N, s) in enumerate(((1, "one slit"), (2, "two slits"), (6, "grating, here 6 slits"))):
    x = 30 + 178 * i; w_value = 150; a = f.axes(x, 14, w_value, 52, (-6.5, 6.5), (0, 1.05), "", "", (), ()); f.text(x + w_value / 2, 9, s, 8, bold=True)
    if N > 1:
        a.curve(lambda u: pat(u, 1), dash=1, w=.8, count=300)
    a.curve(lambda u, *, N = N: pat(u, N), w=1.2 if N < 3 else 1, count=1300)
    n_ = 325
    for j in range(n_):
        u = -6.5 + 13 * (j + .5) / n_; v = min(1, pat(u, N)) ** .55; f.rect(x + w_value * j / n_, 71, min(w_value / n_ + .6, w_value - w_value * j / n_), 12, "#%02x%02x%02x" % ((round(255 * v),) * 3), 0)
    f.rect(x, 71, w_value, 12, None, .6)
    if N == 1:
        for m, t in ((-4, "−λ/*a*"), (0, "0"), (4, "λ/*a*")):
            f.line(a.X(m), 83, a.X(m), 86, .6); f.text(a.X(m), 93, t, 7.3)
        f.text(x + w_value / 2, 105, "sin θ", 7.5)
    else:
        for m in range(-5, 6):
            f.line(a.X(m), 83, a.X(m), 86, .6); f.text(a.X(m), 93, f"{m}".replace("-", "−"), 7.3)
        f.text(x + w_value / 2, 105, "order *m* = *d* sin θ/λ", 7.5)
f.text(20, 40, "intensity", 7.5, rot=-90); f.save("21B-05")

f = Fig()
y = 40; f.line(6, y, 150, y, .5, 3)
for t in range(0, 180, 30):
    c, s = 11 * cos(radians(t)), 11 * sin(radians(t)); f.line(20 - c * .45, y - s, 20 + c * .45, y + s, .9)
for x, ang in ((54, 90), (112, 50)):
    f.ellipse(x, y, 10, 24, "l", 1.1)
    for o in (-.5, 0, .5):
        c, s = cos(radians(ang)), sin(radians(ang)); h = 24 * sqrt(1 - o * o) * .86; f.line(x + 10 / 24 * (-h * c - 24 * o * s), y + h * s - 24 * o * c, x + 10 / 24 * (h * c - 24 * o * s), y - h * s - 24 * o * c, .6)
f.arrow(82, y + 15, 82, y - 15, 1.3, both=True, s=4); f.arrow(143 - 4, y + 11 * sin(radians(50)), 143 + 4, y - 11 * sin(radians(50)), 1.3, both=True, s=4)
f.text(20, 74, "2*I*_0", 8); f.text(82, 74, "*I*_0", 8); f.text(143, 74, "*I*_0 cos^2 θ", 8); f.text(54, 88, "polarizer", 7.5); f.text(112, 88, "turned by θ", 7.5)
a = f.axes(192, 9, 62, 62, (0, 180), (0, 1.05), "θ [°]", "*I*/*I*_0", (0, 90, 180), (0, .5, 1)); a.curve(lambda q: cos(radians(q)) ** 2); a.dots([(90, 0)], 2); f.save("21B-06")

f = Fig()
def fres(q: float, n_: float =1.5):
    t = asin(sin(q) / n_); return ((cos(q) - n_ * cos(t)) / (cos(q) + n_ * cos(t))) ** 2, ((n_ * cos(q) - cos(t)) / (n_ * cos(q) + cos(t))) ** 2
B_ = degrees(atan2(1.5, 1)); assert abs(fres(0)[0] - .04) < 1e-9 and fres(radians(B_))[1] < 1e-20 and abs(B_ - 56.3) < .05
a = f.axes(34, 9, 130, 62, (0, 90), (0, 1), "angle of incidence [°]", "reflected share", (0, 30, 60, 90), (0, .5, 1)); a.curve(lambda q: fres(radians(q))[0]); a.curve(lambda q: fres(radians(q))[1], dash=1); a.dots([(B_, 0), (0, .04)], 2); a.text(70, .38, "⊥", "e", 8.5); a.text(3, .1, "4%", "s", 7.5); a.vline(B_, 2, .5, 0, .62); a.text(B_, .67, "θ_B", "m", 8.5); a.text(84, .1, "∥", "e", 8.5)
o_value = (216, 46); f.rect(180, 46, 76, 40, "g", 0); f.line(180, 46, 256, 46, 1.1); f.line(216, 6, 216, 88, .5, 3); q = radians(B_); f.arrow(216 - 40 * sin(q), 46 - 40 * cos(q), 216, 46, 1.2); f.arrow(216, 46, 216 + 40 * sin(q), 46 - 40 * cos(q), 1.2); t = asin(sin(q) / 1.5); f.arrow(216, 46, 216 + 40 * sin(t), 46 + 40 * cos(t), 1.2); f.arc(216, 46, 16, 90, 90 + B_, .6); f.text(205, 25, "θ_B", 8, "e")
for i in (1, 2, 3):
    f.dot(216 + 10 * i * sin(q), 46 - 10 * i * cos(q), 1.5)
f.arc(216, 46, 11, -90 + degrees(t), 90 - B_, .6); f.text(230, 58, "90°", 7.3, "s"); f.text(196, 80, "glass", 7.5); f.save("21B-02")


def airy(x: float):
    if abs(x) < 1e-6:
        return 1.0
    N = 200; J = sum(cos(t - x * sin(t)) for t in ((i + .5) * pi / N for i in range(N))) / N; return (2 * J / x) ** 2


f = Fig()
z1 = 3.8317; assert airy(z1) < 1e-8 and abs(z1 / pi - 1.22) < .001 and abs(1.22 * 550e-9 / 3e-3 * 10 * 1000 - 2.24) < .01
a = f.axes(34, 9, 140, 62, (-2.2, 3.4), (0, 1.12), "angle θ in units of λ/*D*", "intensity", (-2, -1, 0, 1, 2, 3), (0, .5, 1)); a.curve(lambda u: airy(pi * u), dash=1, w=1); a.curve(lambda u: airy(pi * (u - 1.22)), dash=1, w=1); a.curve(lambda u: airy(pi * u) + airy(pi * (u - 1.22)), w=1.6); a.vline(0, 2, .5); a.vline(1.22, 2, .5); a.text(.61, 1.03, "1.22", "m", 7.5); a.text(2.15, .72, "sum", "s", 7.5); a.arrow(2.1, .72, 1.72, .62, w=.5, s=3)
cx, cy, kk = 221, 41, 11; f.rect(cx - 36, cy - 30, 72, 60, "k", 0)
nq = 44
for i in range(-nq, nq):
    for j in range(-30, 30):
        u, v = (i + .5) / 12, (j + .5) / 12
        i_ = airy(pi * hypot(u + .61, v)) + airy(pi * hypot(u - .61, v)) if abs(u) < 3.2 and abs(v) < 2.6 else -1
        if i_ > .012:
            g_ = round(255 * min(1, i_) ** .5); f.b.append(f'<path d="M{cx + kk * u - .55:.2f} {cy + kk * v - .55:.2f}h1.1v1.1h-1.1z" fill="#{g_:02x}{g_:02x}{g_:02x}"/>')
f.text(221, 84, "two stars, barely split", 7.3); f.save("21B-07")
