"""Draw the DC and AC circuit figures (29A, 29B) and provide the shared circuit symbols.

``Ckt`` extends the drawing kit with IEC style symbols (IEC 60617) so that every schematic of
chapters 28 to 30 looks the same. Other generators import it; only running this file writes figures.
"""

from __future__ import annotations

from cmath import phase
from collections.abc import Callable, Iterable, Sequence
from math import atan2, cos, degrees, exp, hypot, log10, pi, radians, sin, sqrt, tan
from typing import NamedTuple, overload

from figkit import WIDE, Fig, Fill, Point, span


class Pins(NamedTuple):
    d: Point
    g: Point
    s: Point


class Amp(NamedTuple):
    m: Point
    p: Point
    o: Point


class Ckt(Fig):
    """Figure with circuit symbols. Two-terminal parts are drawn between two points, leads included."""

    def wire(self, *p: float, w: float =.9, dash: int =0):
        return self.poly(list(zip(p[::2], p[1::2])), w, dash)

    def j(self, *p: float):
        """Connection dots."""
        for x, y in zip(p[::2], p[1::2]):
            self.dot(x, y, 1.6)
        return self

    def term(self, x: float, y: float, s: str ="", side: str ="l", size: float =7.5):
        """Open terminal with a label on the left, right, top or bottom."""
        self.circle(x, y, 1.7, "w", .8)
        dx, dy, a = {"l": (-4, 2.5, "e"), "r": (4, 2.5, "s"), "t": (0, -4.5, "m"), "b": (0, 9.5, "m")}[side]
        return self.text(x + dx, y + dy, s, size, a) if s else self

    def gnd(self, x: float, y: float):
        for w, k in ((5.5, 0), (3.6, 2.2), (1.6, 4.4)):
            self.line(x - w, y + k, x + w, y + k, .9)
        return self

    def cur(self, x: float, y: float, X: float, Y: float, s: str ="", dx: float =0, dy: float =-4, a: str ="m", size: float =7.5):
        """Current arrow on a wire: arrowhead in the middle of the given piece."""
        L = hypot(X - x, Y - y)
        u, v = (X - x) / L, (Y - y) / L
        mx, my = (x + X) / 2, (y + Y) / 2
        self.head(mx - u, my - v, mx + 2.2 * u, my + 2.2 * v, 5)
        return self.text(mx + dx, my + dy, s, size, a) if s else self

    def two(self, kind: str, x: float, y: float, X: float, Y: float, s: str ="", side: float =1, off: float | None =None, size: float =7.5, a: str | None =None, dx: float =0, dy: float =0):
        """Two-terminal part of the given kind between two points; side=1 puts the label above or to the right."""
        L = hypot(X - x, Y - y)
        u, v = (X - x) / L, (Y - y) / L
        cx, cy = (x + X) / 2, (y + Y) / 2
        def p_29a_01(p: float, q: float):
            return (cx + p * u - q * v, cy + p * v + q * u)
        P = p_29a_01
        def ln_29a_01(*p: float, w: float = .9):
            return self.poly([P(*q) for q in zip(p[::2], p[1::2])], w)
        ln = ln_29a_01
        def pg(*p: float, fill: Fill = "w"):
            return self.poly([P(*q) for q in zip(p[::2], p[1::2])], .9, 0, fill, True)
        def ar(p: float, q: float, r: float, t: float, k: int = 4):
            return self.arrow(*P(p, q), *P(r, t), s=k)
        half, wide = {"R": (9, 3.2), "NTC": (9, 7), "Rvar": (9, 7), "C": (1.7, 7), "Cp": (1.7, 7), "L": (14.4, 4), "Lc": (14.4, 7), "D": (5, 5), "S": (5, 6), "Z": (5, 6), "TVS": (10, 6), "LED": (5, 9),
                      "V": (8, 8), "VAC": (8, 8), "I": (8, 8), "SW": (8, 6), "F": (9, 3.2), "BAT": (1.7, 7), "FB": (8, 7), "M": (8.5, 8.5), "PD": (5, 9), "A": (7, 7), "VM": (7, 7), "BOX": (11, 5), "Vn": (8, 8)}[kind]
        horiz = abs(u) > abs(v)
        flip = 1 if (u > .1 or v > .1) else -1       # keeps humps and switch blades on the label side
        ln(-L / 2, 0, -half, 0)
        ln(half, 0, L / 2, 0)
        if kind in ("R", "NTC", "Rvar", "BOX"):
            pg(-half, -(4 if kind == "BOX" else 3.2), half, -(4 if kind == "BOX" else 3.2), half, 4 if kind == "BOX" else 3.2, -half, 4 if kind == "BOX" else 3.2)
            if kind == "NTC":
                ln(-11, 7 * flip, -7, 7 * flip, 7, -7 * flip)
            if kind == "Rvar":
                ar(-8, 7 * flip, 8, -8 * flip)
        elif kind == "F":
            ln(-half, 0, half, 0); pg(-half, -3.2, half, -3.2, half, 3.2, -half, 3.2, fill=None)
        elif kind in ("C", "Cp"):
            ln(-1.7, -6.5, -1.7, 6.5, w=1.4); ln(1.7, -6.5, 1.7, 6.5, w=1.4)
            if kind == "Cp":
                px, py = P(-6, 5.5 * flip); self.text(px, py + 2.6, "+", 7)
        elif kind in ("L", "Lc"):
            r = 3.6
            self.poly([P((2 * i - 3) * r - r * cos(t), -flip * r * sin(t) * 1.15) for i in range(4) for t in span(0, pi, 10)], .9)
            if kind == "Lc":
                ln(-14, -6.5 * flip, 14, -6.5 * flip)
        elif kind in ("D", "S", "Z", "LED", "PD"):
            pg(-5, -5, -5, 5, 5, 0); ln(-5, 0, 5, 0)
            ln(*{"S": (2.5, -2.8, 2.5, -5, 5, -5, 5, 5, 7.5, 5, 7.5, 2.8), "Z": (2, -5, 5, -5, 5, 5)}.get(kind, (5, -5, 5, 5)), w=1.1)
            for k in ((-3, 1) if kind in ("LED", "PD") else ()):
                q = ((k, -6 * flip), (k + 5, -12 * flip))
                ar(*(q[0] + q[1] if kind == "LED" else q[1] + q[0]), 3)
        elif kind == "TVS":
            ln(-10, 0, 10, 0); pg(-10, -5, -10, 5, 0, 0); pg(10, -5, 10, 5, 0, 0); ln(-2.5, -6.5, 0, -5, 0, 5, 2.5, 6.5, w=1.1)
        elif kind in ("V", "VAC", "I", "M", "A", "VM", "Vn"):
            self.circle(cx, cy, half, "w")
            if kind == "V":
                ln(-8, 0, 8, 0)
            elif kind == "I":
                ln(0, -8, 0, 8)
            elif kind == "VAC":
                self.poly([(cx + t, cy - 3.2 * sin(t * pi / 4.8)) for t in span(-4.8, 4.8, 20)], .9)
            else:
                self.text(cx, cy + 2.6, {"M": "M", "A": "A", "VM": "V", "Vn": "∼"}[kind], 7.5)
        elif kind == "SW":
            ln(-8, 0, 7, -7 * flip); self.dot(*P(-8, 0), 1.2); self.dot(*P(8, 0), 1.2)
        elif kind == "BAT":
            ln(-1.7, -7, -1.7, 7); ln(1.7, -3.6, 1.7, 3.6, w=2); px, py = P(-6, 5.5 * flip); self.text(px, py + 2.6, "+", 7)
        elif kind == "FB":
            ln(-8, 0, 8, 0); pg(-8, 4.5, 3, -6.5, 8, -4.5, -3, 6.5, fill="g")
        if s:
            rows = s.count("\n")
            off = wide + (3 if horiz else 3.5) if off is None else off
            if horiz:
                self.text(cx + dx, cy + dy + (-off - rows * size * 1.16 if side > 0 else off + size * .68), s, size, a or "m")
            else:
                self.text(cx + dx + side * off, cy + dy + size * .32 - rows * size * .58, s, size, a or ("s" if side > 0 else "e"))
        return self

    def _frame(self, x: float, y: float, rot: float, fx: bool, fy: bool, sc: float, ox: float) -> Callable[[float, float], Point]:
        c, s = round(cos(radians(rot))), round(sin(radians(rot)))

        def P(p: float, q: float):
            p, q = (p - ox) * sc * (-1 if fx else 1), q * sc * (-1 if fy else 1)
            return x + p * c - q * s, y + p * s + q * c
        return P

    def mos(self, x: float, y: float, kind: str ="n", rot: float =0, fx: bool =False, fy: bool =False, sc: float =.8, diode: bool =False):
        """Enhancement MOSFET; (x, y) is the middle of the drain–source line. Unturned: gate left, drain on top. Returns pin positions."""
        P = self._frame(x, y, rot, fx, fy, sc, 9)
        def ln_29a_01_2(*p: float, w: float = .9):
            return self.poly([P(*q) for q in zip(p[::2], p[1::2])], w)
        ln = ln_29a_01_2
        ln(-18, 8, -8, 8, -8, -8)
        for q in (-9.5, -2.5, 4.5):
            ln(-4, q, -4, q + 5, w=1.6)
        ln(-4, -7, 9, -7, 9, -15); ln(-4, 7, 9, 7, 9, 15); ln(9, 7, 9, 0, 4, 0)
        self.arrow(*P(*((9, 0) if kind == "n" else (-3, 0))), *P(*((-3.6, 0) if kind == "n" else (8.6, 0))), .9, s=3.6)
        if diode:
            ln(9, -11, 18, -11, 18, 11, 9, 11)
            up = -1 if kind == "n" else 1
            self.poly([P(14, -3.5 * up), P(22, -3.5 * up), P(18, 3.5 * up)], .9, 0, "w", True); ln(14, 3.5 * up, 22, 3.5 * up, w=1.1)
        return Pins(P(9, -15), P(-18, 8), P(9, 15))

    def bjt(self, x: float, y: float, kind: str ="n", rot: float =0, fx: bool =False, fy: bool =False, sc: float =.8):
        """Bipolar transistor; (x, y) is the middle of the collector–emitter line. Returns collector, base, emitter as d, g, s."""
        P = self._frame(x, y, rot, fx, fy, sc, 9)
        def ln_29a_01_3(*p: float, w: float = .9):
            return self.poly([P(*q) for q in zip(p[::2], p[1::2])], w)
        ln = ln_29a_01_3
        ln(-18, 0, -5, 0); ln(-5, -9, -5, 9, w=1.8); ln(-5, -4, 9, -11, 9, -15); ln(-5, 4, 9, 11, 9, 15)
        self.head(*(P(-5, 4) + P(7.5, 10.2) if kind == "n" else P(9, 11) + P(-3.4, 4.8)), 4.4)
        return Pins(P(9, -15), P(-18, 0), P(9, 15))

    def amp(self, x: float, y: float, sc: float =1, top: str ="−", s: str =""):
        """Operational amplifier with its center at (x, y). Returns the inverting, noninverting and output pin."""
        self.poly([(x - 10 * sc, y - 13 * sc), (x - 10 * sc, y + 13 * sc), (x + 14 * sc, y)], .9, 0, "w", True)
        a, b = (x - 10 * sc, y - 6 * sc), (x - 10 * sc, y + 6 * sc)
        self.text(x - 6 * sc, a[1] + 2.7, top, 8)
        self.text(x - 6 * sc, b[1] + 2.7, "+" if top == "−" else "−", 8)
        if s:
            self.text(x + 1 * sc, y + 2.4, s, 7)
        return Amp(*((a, b) if top == "−" else (b, a)), (x + 14 * sc, y))

    def buf(self, x: float, y: float, s: float =6, inv: bool =False):
        """Digital driver or inverter pointing right; returns the output x position."""
        self.poly([(x - s, y - s), (x - s, y + s), (x + s * 1.1, y)], .9, 0, "w", True)
        if inv:
            self.circle(x + s * 1.1 + 1.8, y, 1.8, "w")
        return x + s * 1.1 + (3.6 if inv else 0)

    def pm(self, x: float, y: float, X: float, Y: float, s: str ="", dx: float =4, dy: float =2.5, a: str ="s", size: float =7.5):
        """Voltage between two points: thin arrow from + to − with its label."""
        self.arrow(x, y, X, Y, .6, s=4)
        return self.text((x + X) / 2 + dx, (y + Y) / 2 + dy, s, size, a) if s else self

    def trace(self, x: float, y: float, w: float, h: float, pts: Iterable[Point], xr: Point, yr: Point, s: str ="", dash: int =0, lw: float =1.2, frame: bool =True, tip: float =6, zero: float | None =None) -> tuple[Callable[[float], float], Callable[[float], float]]:
        """Small waveform panel without numbers: thin axes, name on the left, curve scaled to the ranges."""
        def x_29a_01(t: float):
            return x + w * (t - xr[0]) / (xr[1] - xr[0])
        X = x_29a_01
        def y_29a_01(q: float):
            return y + h * (1 - (q - yr[0]) / (yr[1] - yr[0]))
        Y = y_29a_01
        if frame:
            self.line(x, y - 2, x, y + h, .6)
            self.arrow(x, Y(zero or 0) if yr[0] <= (zero or 0) else y + h, x + w + tip, Y(zero or 0) if yr[0] <= (zero or 0) else y + h, .6, s=4)
            if s:
                self.text(x - 4, y + h / 2 + 2.5, s, 7.5, "e")
        self.poly([(X(a), Y(b)) for a, b in pts], lw, dash)
        return X, Y


def rk(deriv: Callable[[float, Sequence[float]], Sequence[float]], x: Sequence[float], T: float, n: int =600) -> list[tuple[float, tuple[float, ...]]]:
    """Fourth-order Runge–Kutta integration; returns a list of (time, state)."""
    out: list[tuple[float, tuple[float, ...]]] = [(0, tuple(x))]
    h, t = T / n, 0
    for _ in range(n):
        k1 = deriv(t, x)
        k2 = deriv(t + h / 2, [a + h / 2 * b for a, b in zip(x, k1)])
        k3 = deriv(t + h / 2, [a + h / 2 * b for a, b in zip(x, k2)])
        k4 = deriv(t + h, [a + h * b for a, b in zip(x, k3)])
        x = [a + h / 6 * (p + 2 * q + 2 * r + s) for a, p, q, r, s in zip(x, k1, k2, k3, k4)]
        t += h
        out.append((t, tuple(x)))
    return out


@overload
def par(*z: float) -> float: ...


@overload
def par(*z: complex) -> complex: ...


def par(*z: complex) -> complex:
    return 1 / sum(1 / v for v in z)


def figures():
    # ---- 29A DC circuits and transients
    f = Ckt()
    f.path("M22 24H104A7 15 0 0 1 104 54H22A7 15 0 0 1 22 24Z", .9, 0, "l"); f.ellipse(104, 39, 7, 15, "g"); f.text(104, 42, "*A*", 8)
    f.line(4, 39, 15, 39, 1.1); f.line(111, 39, 136, 39, 1.1); f.cur(111, 39, 134, 39, "*I*", dy=-5); f.text(60, 42, "*ρ*", 8.5)
    f.arrow(22, 66, 104, 66, .7, both=True); f.text(63, 63, "*l*", 8); f.line(6, 42, 6, 82, .5); f.line(132, 42, 132, 82, .5); f.arrow(6, 78, 132, 78, .7); f.text(68, 87, "voltage *V*", 7.5)
    a = f.axes(178, 10, 74, 56, (0, 12), (0, 6), "voltage [V]", "current [A]", [0, 6, 12], [0, 3, 6]); a.curve(lambda v: v / 2); a.curve(lambda v: v / 5, dash=1); a.text(7.4, 4.9, "2 Ω", "e", 7.5); a.text(8.4, .75, "5 Ω", "s", 7.5)
    f.save("29A-01")
    assert abs(1.72e-8 / 1e-6 - .0172) < 1e-9

    f = Ckt()                             # 12 V, 2 Ω in series with 6 Ω parallel 3 Ω
    x1, x2, x3, yt, yb = 40, 138, 200, 22, 78
    f.two("V", x1, yt, x1, yb, "12 V", -1); f.two("R", x1, yt, x2, yt, "2 Ω"); f.two("R", x2, yt, x2, yb, "6 Ω", -1); f.wire(x2, yt, x3, yt); f.two("R", x3, yt, x3, yb, "3 Ω", -1); f.wire(x1, yb, x3, yb); f.j(x2, yt, x2, yb)
    f.cur(108, yt, 130, yt, "3 A"); f.cur(x2, 26, x2, 38, "1 A", dx=5, dy=3, a="s"); f.cur(x3, 26, x3, 38, "2 A", dx=5, dy=3, a="s")
    f.circle(x2, yt, 9, None, .7, 2); f.text(x2 + 6, 11, "node: 3 A = 1 A + 2 A", 7.5, "s", ital=True)
    f.pm(78, 34, 104, 34); f.text(91, 43, "6 V", 7.5); f.arc(82, 57, 9, 220, -60, .8, arrow=True); f.text(89, 90.5, "loop: 12 V = 6 V + 6 V", 7.5, ital=True); f.pm(x3 + 24, 40, x3 + 24, 68, "6 V")
    f.save("29A-02")
    assert abs(12 / (2 + par(6, 3)) - 3) < 1e-12

    f = Ckt()
    f.two("R", 8, 18, 44, 18, "*R*_1"); f.two("R", 44, 18, 80, 18, "*R*_2"); f.text(44, 34, "series: same current", 7, ital=True)
    f.wire(8, 66, 22, 66); f.wire(22, 54, 22, 78); f.two("R", 22, 54, 66, 54, "*R*_1"); f.two("R", 22, 78, 66, 78, "*R*_2"); f.wire(66, 54, 66, 78); f.wire(66, 66, 80, 66); f.j(22, 66, 66, 66); f.text(44, 91, "parallel: same voltage", 7, ital=True)
    f.two("V", 122, 12, 122, 80, "12 V", -1); f.wire(122, 12, 162, 12); f.two("R", 162, 12, 162, 46, "30 kΩ", -1); f.two("R", 162, 46, 162, 80, "10 kΩ", -1); f.wire(122, 80, 200, 80); f.wire(162, 46, 200, 46)
    f.two("R", 200, 46, 200, 80, "100 kΩ"); f.j(162, 46, 162, 80); f.text(176, 24, "without load: 3.00 V", 7.5, "s"); f.text(176, 35, "with load: 2.79 V", 7.5, "s"); f.text(222, 91, "load", 7, ital=True)
    f.save("29A-03")
    assert abs(12 * par(10, 100) / (30 + par(10, 100)) - 2.79) < .002

    f = Ckt()
    f.rect(6, 24, 58, 44, "l"); f.text(35, 43, "sources and\nresistors", 7.5); f.wire(64, 32, 78, 32); f.wire(64, 60, 78, 60); f.term(78, 32); f.term(78, 60); f.text(94, 50, "=", 13)
    f.two("V", 124, 28, 124, 64, "*V*_{th}", -1); f.two("R", 124, 28, 162, 28, "*R*_{th}"); f.wire(124, 64, 162, 64); f.term(164, 28); f.term(164, 64); f.text(140, 80, "Thévenin", 7.5, bold=True); f.text(178, 50, "=", 13)
    f.two("I", 212, 28, 212, 64, "*I*_N", -1); f.two("R", 236, 28, 236, 64, "", 1); f.text(242, 48.5, "*R*_{th}", 7.5, "s"); f.wire(212, 28, 254, 28); f.wire(212, 64, 254, 64); f.term(256, 28); f.term(256, 64); f.j(236, 28, 236, 64); f.head(212, 36, 212, 30.5, 5); f.text(234, 80, "Norton", 7.5, bold=True); f.text(35, 80, "linear network", 7.5, bold=True)
    f.save("29A-04")

    f = Ckt()
    for k, (x, v, i, lab) in enumerate(((22, 1, 1, "4 A"), (110, 1, 0, "2 A"), (198, 0, 1, "2 A"))):
        yt, yb = 24, 70
        if v:
            f.two("V", x, yt, x, yb)
        else:
            f.wire(x, yt, x, yb, w=1.6)
        f.two("R", x, yt, x + 30, yt, "4 Ω" if k == 0 else ""); f.two("R", x + 30, yt, x + 30, yb, "2 Ω" if k == 0 else "", -1, off=5)
        f.wire(x + 30, yt, x + 52, yt); f.wire(x, yb, x + 52, yb); f.j(x + 30, yt, x + 30, yb)
        if i:
            f.two("I", x + 52, yt, x + 52, yb); f.arrow(x + 41, 52, x + 41, 42, .8, s=4)
        else:
            f.wire(x + 52, yt, x + 52, 38); f.wire(x + 52, 56, x + 52, yb); f.circle(x + 52, 39, 1.4, "w"); f.circle(x + 52, 55, 1.4, "w")
        f.head(x + 30, 60, x + 30, 67, 5); f.text(x + 26, 67, lab, 7.5, "e", bold=True)
    f.text(18, 36, "12 V", 7.5, "e"); f.text(76, 15, "3 A", 7.5); f.text(94, 50, "=", 12); f.text(181, 50, "+", 12)
    f.text(48, 86, "both sources", 7.5, ital=True); f.text(136, 86, "current source open", 7.5, ital=True); f.text(224, 86, "voltage source shorted", 7.5, ital=True)
    f.save("29A-05")
    assert 12 / 6 + 3 * 4 / 6 == 4

    f = Ckt()
    a = f.axes(150, 9, 102, 63, (0, 5), (0, 1), "*R*_L/*R*_{th}", "relative value", [0, 1, 2, 3, 4, 5], [0, .5, 1]); a.curve(lambda r: 4 * r / (1 + r) ** 2); a.curve(lambda r: r / (1 + r), dash=1); a.vline(1, 2); a.text(4.9, .4, "power", "e", 7.5); a.text(4.9, .9, "efficiency", "e", 7.5)
    f.two("V", 22, 20, 22, 72, "*V*_{th}", 1); f.two("R", 22, 20, 84, 20, "*R*_{th}"); f.two("Rvar", 84, 20, 84, 72, "*R*_L"); f.wire(22, 72, 84, 72); f.cur(24, 20, 42, 20, "*I*"); f.text(54, 88, "matched: half the power is lost", 7, ital=True)
    f.save("29A-06")

    f = Ckt()
    for y, k, s1, s2 in ((10, "C", "*R*", "*C*"), (54, "L", "*R*", "*L*")):
        f.two("V", 20, y + 4, 20, y + 34); f.two("SW", 20, y + 4, 46, y + 4); f.two("R", 46, y + 4, 82, y + 4, s1, -1, off=5); f.two(k, 82, y + 4, 82, y + 34, s2, 1, off=9 if k == "C" else 7); f.wire(20, y + 34, 82, y + 34)
        f.text(52, y + 29, "*τ* = *RC*" if k == "C" else "*τ* = *L*/*R*", 8)
    a = f.axes(146, 9, 106, 63, (0, 5), (0, 1), "time *t*/*τ*", "relative value", [0, 1, 2, 3, 4, 5], [0, .5, 1]); a.curve(lambda t: 1 - exp(-t)); a.curve(lambda t: exp(-t), dash=1); a.vline(1, 2); a.dots([(1, 1 - exp(-1))]); a.text(1.2, .59, "63%", "s", 7.5); a.text(5, .82, "*v*_C or *i*_L", "e", 7.5); a.text(5, .12, "*i*_C or *v*_L", "e", 7.5)
    f.save("29A-07")

    f = Ckt()
    f.two("V", 16, 18, 16, 70); f.two("R", 16, 18, 48, 18, "*R*"); f.two("L", 48, 18, 88, 18, "*L*"); f.two("C", 88, 18, 88, 70, "*C*", -1); f.wire(16, 70, 88, 70); f.pm(100, 30, 100, 58, "*v*_C")

    def step(z: float):
        if z < 1:
            wd = sqrt(1 - z * z)
            def evaluate_29a_08(t: float):
                return 1 - exp(-z * t) * (cos(wd * t) + z / wd * sin(wd * t))
            return evaluate_29a_08
        if z == 1:
            def evaluate_29a_08_2(t: float):
                return 1 - exp(-t) * (1 + t)
            return evaluate_29a_08_2
        r = sqrt(z * z - 1); a1, a2 = -z + r, -z - r
        def evaluate_29a_08_3(t: float):
            return 1 + (a2 * exp(a1 * t) - a1 * exp(a2 * t)) / (a1 - a2)
        return evaluate_29a_08_3
    a = f.axes(148, 9, 104, 63, (0, 14), (0, 1.8), "time *ω*_0*t*", "*v*_C / step", [0, 5, 10], [0, 1])
    for z, d in ((.15, 0), (1, 1), (3, 2)):
        a.curve(step(z), dash=d)
    a.hline(1, 0, .5); a.text(4.9, 1.55, "*ζ* = 0.15", "s", 7.5); a.text(13.8, .62, "*ζ* = 3", "e", 7.5); a.text(5.2, .22, "*ζ* = 1 (dashed)", "s", 7.5)
    f.save("29A-08")
    assert abs(exp(-pi * .5 / sqrt(.75)) - .163) < .001

    # ---- 29B AC circuits and power
    f = Ckt()
    D = .25
    waveforms: tuple[tuple[str, Callable[[float], float], float, str], ...] = (
        ("sine", lambda t: sin(2 * pi * t), 1 / sqrt(2), "*V*_p/√2"),
        ("triangle", lambda t: 1 - 4 * abs((t + .25) % 1 - .5), 1 / sqrt(3), "*V*_p/√3"),
        ("square", lambda t: 1 if t % 1 < .5 else -1, 1, "*V*_p"),
        ("PWM, *D* = 25%", lambda t: 1 if t % 1 < D else 0, sqrt(D), "*V*_p√*D*"),
    )
    for k, (name, fn, rms, lab) in enumerate(waveforms):
        x = 10 + 64 * k
        num = sqrt(sum(fn((i + .5) / 4000) ** 2 for i in range(4000)) / 4000); assert abs(num - rms) < 1e-3
        ts = sorted(set([i / 200 for i in range(400)] + [e + d for e in (.25, .5, 1, 1.25, 1.5) for d in (-1e-6, 1e-6)]))
        paper_x, paper_y = f.trace(x, 18, 48, 50, [(t, fn(t)) for t in ts], (0, 2), (-1.05, 1.05), tip=5)
        if k == 2:
            f.line(x, paper_y(1) - 2.5, paper_x(2), paper_y(1) - 2.5, .8, 1); f.text(x + 26, paper_y(1) - 6, lab, 7)
        else:
            f.line(x, paper_y(rms), paper_x(2), paper_y(rms), .8, 1); f.text(x + 26, paper_y(1) - 4.7, lab, 7)
        f.text(x + 24, 80, name, 7.5)
    f.text(131, 91, "dashed: RMS value", 7, ital=True)
    f.save("29B-01")

    f = Ckt()
    a = f.axes(150, 9, 102, 63, (1e4, 1e8), (.1, 1000), "frequency [Hz]", "|*Z*| [Ω]", logx=True, logy=True)
    a.curve(lambda q: 10, w=1); a.curve(lambda q: 2 * pi * q * 1e-6); a.curve(lambda q: 1 / (2 * pi * q * 1e-7), dash=1); a.text(1.4e4, 14, "10 Ω", "s", 7.5); a.text(1.8e7, 22, "1 µH", "s", 7.5); a.text(2.6e5, 40, "100 nF", "s", 7.5)
    ox, oy = 44, 48
    f.arrow(ox - 10, oy, ox + 66, oy, .6, s=4); f.arrow(ox, oy + 40, ox, oy - 40, .6, s=4); f.arrow(ox, oy, ox + 40, oy, 1.4); f.arrow(ox, oy, ox, oy - 32, 1.4); f.arrow(ox, oy, ox, oy + 24, 1.4)
    f.text(ox + 40, oy + 11, "*R*", 8); f.text(ox - 5, oy - 24, "j*ωL*", 8, "e"); f.text(ox - 5, oy + 22, "1/(j*ωC*)", 8, "e"); f.arrow(ox, oy, ox + 40, oy - 32, 1.2, 1); f.line(ox, oy - 32, ox + 40, oy - 32, .5, 2); f.line(ox + 40, oy, ox + 40, oy - 32, .5, 2); f.text(ox + 45, oy - 32, "*Z* = *R* + j*ωL*", 7.5, "s"); f.text(ox + 66, oy - 4, "Re", 7); f.text(ox + 5, oy - 37, "Im", 7, "s"); f.arc(ox, oy, 15, 0, 38.7, .6); f.text(ox + 22, oy - 5, "*θ*", 7.5)
    f.save("29B-02")
    assert abs(1 / (2 * pi * 1e6 * 1e-7) - 1.59) < .01

    f = Ckt()
    ox, oy, r, th = 46, 44, 36, 45
    f.circle(ox, oy, r, None, .5); f.line(ox - 42, oy, 252, oy, .5); f.line(ox, 4, ox, 84, .5)
    v, i = radians(60), radians(60 - th)
    f.arrow(ox, oy, ox + r * cos(v), oy - r * sin(v), 1.5); f.arrow(ox, oy, ox + .62 * r * cos(i), oy - .62 * r * sin(i), 1.5); f.arc(ox, oy, 13, 60 - th, 60, .7); f.text(ox + 15, oy - 12, "*θ*", 7.5); f.text(ox + r * cos(v) + 5, oy - r * sin(v) - 3.5, "*V*", 8); f.text(ox + 26, oy - 7.5, "*I*", 8); f.arc(ox, oy, r + 5, 112, 150, .8, arrow=True); f.text(8, 10, "*ω*", 8)
    x0, w = 104, 146
    def x_29b_03(t: float):
        return x0 + w * t / (3.4 * pi)
    paper_x = x_29b_03
    f.arrow(x0, oy, 257, oy, .6, s=4); f.poly([(paper_x(t), oy - r * sin(v + t)) for t in span(0, 3.4 * pi, 200)], 1.3); f.poly([(paper_x(t), oy - .62 * r * sin(i + t)) for t in span(0, 3.4 * pi, 200)], 1.3, 1)
    f.line(ox + r * cos(v), oy - r * sin(v), x0, oy - r * sin(v), .5, 2); f.line(ox + .62 * r * cos(i), oy - .62 * r * sin(i), x0, oy - .62 * r * sin(i), .5, 2)
    p1, p2 = paper_x(pi / 2 - v + 2 * pi), paper_x(pi / 2 - i + 2 * pi)
    f.line(p1, oy - r, p1, 86, .5, 2); f.line(p2, oy - .62 * r, p2, 86, .5, 2); f.arrow(p1 - 11, 85, p1, 85, .6, s=4); f.arrow(p2 + 11, 85, p2, 85, .6, s=4); f.text(p2 + 14, 87.5, "*θ*/*ω*", 7.5, "s"); f.text(p1 + 8, 11, "*v*(*t*)", 7.5, "s"); f.text(p2 + 11, 28, "*i*(*t*)", 7.5, "s"); f.text(p1 - 14, 88, "current lags", 7, "e", ital=True)
    f.save("29B-03")

    f = Ckt()
    a = f.axes(150, 9, 102, 63, (.25, 4), (0, 1), "frequency *f*/*f*_0", "*I*/*I*_{max}", [(.25, "¼"), (.5, "½"), (1, "1"), (2, "2"), (4, "4")], [0, .5, 1], logx=True)
    for Q, d in ((2, 1), (10, 0)):
        a.curve(lambda u, *, Q = Q: 1 / sqrt(1 + (Q * (u - 1 / u)) ** 2), dash=d)
    a.text(1.75, .62, "*Q* = 2", "s", 7.5); a.text(1.16, .9, "*Q* = 10", "s", 7.5); lo, hi = (sqrt(1 + 16) - 1) / 4, (sqrt(1 + 16) + 1) / 4
    a.hline(1 / sqrt(2), 2, .7, lo, hi); f.text(a.X(.62), a.Y(.75), "Δ*f*", 7.5, "e")
    f.two("VAC", 16, 20, 16, 72); f.two("R", 16, 20, 46, 20, "*R*"); f.two("L", 46, 20, 84, 20, "*L*"); f.two("C", 84, 20, 84, 72, "*C*", 1); f.wire(16, 72, 84, 72); f.text(52, 42, "at *f*_0 the voltages of", 7, ital=True); f.text(52, 51, "*L* and *C* cancel", 7, ital=True)
    f.save("29B-04")

    f = Ckt()
    t1, t2 = acos_deg(.7), acos_deg(.95); qc = tan(radians(t1)) - tan(radians(t2))
    assert abs(10 * qc - 6.92) < .01 and abs(10e3 * qc / (2 * pi * 50 * 230 ** 2) - 416e-6) < 1e-6
    x0, y0, P = 12, 78, 62
    f.arrow(x0, y0, x0 + P, y0, 1.4); f.arrow(x0, y0, x0 + P, y0 - P * tan(radians(t1)), 1.2, 1); f.arrow(x0, y0, x0 + P, y0 - P * tan(radians(t2)), 1.4)
    f.line(x0 + P, y0, x0 + P, y0 - P * tan(radians(t2)), 1.2); f.arrow(x0 + P + 9, y0 - P * tan(radians(t1)), x0 + P + 9, y0 - P * tan(radians(t2)), 1.2)
    f.text(x0 + P + 13, y0 - 38, "*Q*_C", 8, "s"); f.text(x0 + P + 4, y0 - 7, "*Q*_2", 8, "s"); f.text(x0 + P / 2, y0 + 10, "*P*", 8.5); f.text(x0 + 24, y0 - 36, "*S*_1", 8); f.text(x0 + 47, y0 - 21, "*S*_2", 8); f.text(x0 + 32, y0 - 3, "*θ*_2", 7)
    th = radians(t1)
    paper_x, paper_y = f.trace(132, 12, 116, 62, [(t, cos(t)) for t in span(0, 4 * pi, 200)], (0, 4 * pi), (-1.2, 1.6), lw=.8)
    pw = [(t, 1.6 * cos(t) * cos(t - th)) for t in span(0, 4 * pi, 240)]
    f.poly([(paper_x(a), paper_y(b)) for a, b in pw], 1.4); f.poly([(paper_x(t), paper_y(.7 * cos(t - th))) for t in span(0, 4 * pi, 200)], .8, 1); f.line(paper_x(0), paper_y(.8 * .7), paper_x(4 * pi), paper_y(.8 * .7), .8, 2)
    f.text(paper_x(4 * pi) + 6, paper_y(.56) + 2.5, "*P*", 8, "s"); f.text(paper_x(1.2), 86, "*v* thin, *i* dashed, power *p* thick", 7, "s", ital=True)
    f.save("29B-05")

    f = Ckt()
    ox, oy, r = 52, 50, 31
    tip = [(ox + r * cos(radians(90 - 120 * k)), oy - r * sin(radians(90 - 120 * k))) for k in range(3)]
    for (x, y), s, dx, dy in zip(tip, ("L1", "L2", "L3"), (0, 9, -9), (-5, 7, 7)):
        f.arrow(ox, oy, x, y, 1.4); f.text(x + dx, y + dy, s, 7.5)
    f.poly(tip, .8, 1, None, True); f.text(ox + 2.5, oy - 4, "*V*_p", 7.5, "s"); f.text(ox + 26, oy - 12, "*V*_L = √3 *V*_p", 7.5, "s"); f.text(ox + 3, 91, "230 V to neutral, 400 V line to line", 7, ital=True)
    paper_x, paper_y = f.trace(150, 8, 98, 66, [(t, cos(t)) for t in span(0, 4 * pi, 200)], (0, 4 * pi), (-1.05, 1.05))
    for k in (1, 2):
        f.poly([(paper_x(t), paper_y(cos(t - 2 * pi * k / 3))) for t in span(0, 4 * pi, 200)], 1.2, k)
    f.text(200, 88, "phases 120° apart: sum is zero", 7, ital=True)
    f.save("29B-06")
    assert abs(sqrt(3) * 400 * 16 - 11085) < 1

    f = Ckt(WIDE)
    f.term(12, 16, ""); f.two("R", 14, 16, 58, 16, "*R*"); f.two("C", 58, 16, 58, 42, "*C*"); f.wire(58, 16, 80, 16); f.term(82, 16); f.j(58, 16); f.gnd(58, 42); f.text(98, 34, "1st order", 7.5, "s", bold=True)
    f.term(12, 66, ""); f.two("L", 14, 66, 58, 66, "*L*"); f.two("C", 58, 66, 58, 92, "*C*", -1); f.wire(58, 66, 80, 66); f.two("R", 80, 66, 80, 92, "*R*"); f.wire(80, 66, 94, 66); f.term(96, 66); f.j(58, 66, 80, 66); f.gnd(58, 92); f.gnd(80, 92); f.text(98, 84, "2nd order", 7.5, "s", bold=True)
    def H1(u: float):
        return 1 / (1 + 1j * u)
    def H2(u: float, z: float):
        return 1 / (1 - u * u + 2j * z * u)
    a = f.axes(178, 8, 150, 78, (.01, 100), (-60, 20), "frequency *f*/*f*_c", "gain [dB]", [(.01, "0.01"), (.1, "0.1"), (1, "1"), (10, "10"), (100, "100")], [-60, -40, -20, 0, 20], logx=True)
    b = f.axes(384, 8, 145, 78, (.01, 100), (-180, 0), "frequency *f*/*f*_c", "phase [°]", [(.01, "0.01"), (.1, "0.1"), (1, "1"), (10, "10"), (100, "100")], [-180, -135, -90, -45, 0], logx=True)
    a.curve(lambda u: 20 * log10(abs(H1(u))), w=1.4); b.curve(lambda u: degrees(phase(H1(u))), w=1.4)
    for z, d in ((.707, 1), (.15, 2)):
        a.curve(lambda u, *, z = z: 20 * log10(abs(H2(u, z))), dash=d); b.curve(lambda u, *, z = z: degrees(phase(H2(u, z))), dash=d)
    a.dots([(1, -3.01)]); b.dots([(1, -45), (1, -90)]); a.text(.012, -12, "−3 dB at *f*_c", "s", 7.5); a.text(.55, 12, "*ζ* = 0.15", "e", 7.5); a.text(6, -7, "−20 dB per decade", "s", 7.5); a.text(4.4, -38, "−40 dB\nper decade", "e", 7.5); b.text(14, -70, "1st order", "s", 7.5); b.text(.55, -120, "*ζ* = 0.7 dashed\n*ζ* = 0.15 dotted", "e", 7.5)
    f.save("29B-07")
    assert abs(20 * log10(abs(H1(1))) + 3.01) < .001


def acos_deg(x: float):
    return degrees(atan2(sqrt(1 - x * x), x))


if __name__ == "__main__":
    figures()
