"""Old circuit symbols, only for generate_30_electronics.py. New figures use drawing/circuits.py."""

from __future__ import annotations

from collections.abc import Callable, Iterable, Sequence
from math import cos, hypot, pi, radians, sin
from typing import NamedTuple, overload

from figkit import Fig, Fill, Point, span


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
