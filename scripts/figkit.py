"""Small drawing kit for the monochrome book figures (standard library only).

One SVG unit is one printed point. Standard cards use a 262 x 95 canvas and
full-width cards a 539 x 111 or 539 x 298 canvas, so a 7.5-unit label prints at
about 7.5 pt in the book's own typeface.

Label markup: ``_x`` or ``_{sub}``, ``^x`` or ``^{sup}``, and ``*italic*``.
"""
from __future__ import annotations
from html import escape
from math import atan2, ceil, cos, floor, hypot, log, log10, pi, sin
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
CARD, WIDE, TALL = (262, 95), (539, 111), (539, 298)
DASH = {0: "", 1: ' stroke-dasharray="5 2.6"', 2: ' stroke-dasharray="1.4 2"', 3: ' stroke-dasharray="7 2 1.4 2"'}
PATTERNS = ('<pattern id="h1" width="4" height="4" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V4" stroke="black" stroke-width=".7"/></pattern>'
            '<pattern id="h2" width="4" height="4" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)"><path d="M0 0V4" stroke="black" stroke-width=".7"/></pattern>'
            '<pattern id="dots" width="4" height="4" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r=".65" fill="black"/></pattern>')
FILL = {None: "none", 0: "none", "w": "white", "k": "black", "g": "#ddd", "gg": "#bbb", "l": "#f0f0f0", "h1": "url(#h1)", "h2": "url(#h2)", "dots": "url(#dots)"}


def n(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s


def nice_ticks(lo, hi, count=4):
    raw = (hi - lo) / count
    base = 10 ** floor(log10(raw))
    step = min((k * base for k in (1, 2, 2.5, 5, 10)), key=lambda s: abs(log(s / raw)))
    return [k * step for k in range(ceil(lo / step - 1e-9), floor(hi / step + 1e-9) + 1)]


# Plain names used by the older generators and their typeset form.
SYMBOLS = {k: v for k, v in (row.split(":") for row in """vA:v_A vB:v_B vG:v_G vrel:v_{rel} rG:r_G er:e_r eθ:e_θ Ff:F_f Fx:F_x Fy:F_y σa:σ_a σh:σ_h σx:σ_x σy:σ_y σm:σ_m σeq:σ_{eq} Slim:S_{lim} Se:S_e Su:S_u
E_loss:E_{loss} E_rel:E_{rel} Vth:V_{th} Rth:R_{th} RL:R_L PL:P_L Pmax:P_{max} vC:v_C iC:i_C iL:i_L vL:v_L VT:V_T IS:I_S VDS:V_{DS} VGS:V_{GS} Vov:V_{ov} vi:v_i vo:v_o Vp:V_p Ts:T_s Vo:V_o Vi:V_i Psw:P_{sw}
Vin:V_{in} Vout:V_{out} VDD:V_{DD} Va:V_a Vb:V_b Vc:V_c Vs:V_s Ssc:S_{sc} rxx:r_{xx} Mp:M_p Kp:K_p Ki:K_i Kd:K_d Cc:C_c fc:f_c ΓD:Γ_D t90:t_{90} k95:k_{95} sR:s_R Qg:Q_g Qtotal:Q_{total} Vdrive:V_{drive}
Qrr:Q_{rr} Zθ:Z_θ Rθ:R_θ Eon:E_{on} Eoff:E_{off} tA:t_A tB:t_B Cpk:C_{pk} Ppk:P_{pk} Zin:Z_{in} RT:R_T RS:R_S tCQ:t_{CQ} Cp:C_p VZ:V_Z ηv:η_v Vd:V_d rc:r_c CD0:C_{D0} pKa:pK_a k1:k_1 k2:k_2 k3:k_3 k4:k_4
f_src:f_{src} f_rec:f_{rec} c_mean:c_{mean} c_max:c_{max} gm:g_m ṁ∗:ṁ^∗ ωnt:ω_nt""".split())}


def plain(s, size):
    """Typeset a plain label: subscripts, italic single-letter variables, real minus signs and leading zeros."""
    s = str(s).replace("*", "∗")
    s = re.sub(r"(?<![\w.])-(?=[\d.∞πa-zA-Z])", "−", s)
    s = re.sub(r"(?<![\d.])\.(?=\d)", "0.", s)
    s = re.sub(r"\bCL(?==)", "C_L", re.sub(r"\bID(?=/|$)(?<!part ID)", "I_D", s))
    s = re.sub(r"[A-Za-zα-ωΓṁ][A-Za-zα-ω0-9_∗]*", lambda m: SYMBOLS.get(m[0], m[0]), s)
    s = re.sub(r"([_^])\(([^)]*)\)", r"\1{\2}", s)
    s = re.sub(r"([_^])([^{])", r"\1{\2}", s)
    if len(re.findall(r"[A-Za-z]{3,}", s)) < 3:
        unit = r"(?<![\d ] )(?<!\d)(?<![A-Za-zα-ωµ°.{\\])"
        out, depth = [], 0
        for part in re.split(r"([(\[)\]])", s):
            depth += (part in "([" and part != "") - (part in ")]" and part != "")
            is_unit = part and depth > 0 and re.fullmatch(r"[^=]*", part) and s.split(part)[0].endswith((" (", " ["))
            out.append(part if is_unit else re.sub(unit + r"([A-Za-zα-ω])(?=_|[^A-Za-zα-ω0-9.}]|$)", r"*\1*", part))
        s = "".join(out)
    return markup(s, size)


def tick_label(v):
    return f"{v:.4g}".replace("-", "−")


def span(lo, hi, count=160):
    return [lo + (hi - lo) * i / count for i in range(count + 1)]


class Fig:
    def __init__(self, size=CARD):
        self.w, self.h = size
        self.b = []

    def raw(self, s):
        self.b.append(s)
        return self

    def path(self, d, w=.9, dash=0, fill=None):
        return self.raw(f'<path d="{d}" fill="{FILL.get(fill, fill)}" stroke="{"black" if w else "none"}" stroke-width="{w}"{DASH[dash]}/>')

    def line(self, x, y, X, Y, w=.9, dash=0):
        return self.path(f"M{n(x)} {n(y)}L{n(X)} {n(Y)}", w, dash)

    def poly(self, pts, w=.9, dash=0, fill=None, close=False):
        return self.path("M" + "L".join(f"{n(x)} {n(y)}" for x, y in pts) + ("Z" if close else ""), w, dash, fill)

    def rect(self, x, y, w, h, fill=None, lw=.9, dash=0, r=0):
        return self.raw(f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{r}" fill="{FILL.get(fill, fill)}" stroke="{"black" if lw else "none"}" stroke-width="{lw}"{DASH[dash]}/>')

    def circle(self, x, y, r, fill=None, lw=.9, dash=0):
        return self.ellipse(x, y, r, r, fill, lw, dash)

    def ellipse(self, x, y, rx, ry, fill=None, lw=.9, dash=0, rot=0):
        t = f' transform="rotate({rot} {n(x)} {n(y)})"' if rot else ""
        return self.raw(f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(rx)}" ry="{n(ry)}" fill="{FILL.get(fill, fill)}" stroke="{"black" if lw else "none"}" stroke-width="{lw}"{DASH[dash]}{t}/>')

    def dot(self, x, y, r=2):
        return self.circle(x, y, r, "k", 0)

    def arc(self, x, y, r, a, b, w=.9, dash=0, arrow=False):
        """Circular arc from angle a to b in degrees, counterclockwise-positive on paper."""
        pts = [(x + r * cos(t * pi / 180), y - r * sin(t * pi / 180)) for t in span(a, b, 40)]
        if arrow:
            self.head(*pts[-4], *pts[-1])
        return self.poly(pts[:-2] if arrow else pts, w, dash)

    def head(self, x, y, X, Y, s=5):
        L = hypot(X - x, Y - y) or 1
        u, v = (X - x) / L, (Y - y) / L
        return self.poly([(X, Y), (X - s * u + s * .36 * v, Y - s * v - s * .36 * u), (X - s * u - s * .36 * v, Y - s * v + s * .36 * u)], 0, 0, "k", True)

    def arrow(self, x, y, X, Y, w=.9, dash=0, both=False, s=5):
        L = hypot(X - x, Y - y) or 1
        u, v = (X - x) / L * s * .8, (Y - y) / L * s * .8
        self.line(x + (u if both else 0), y + (v if both else 0), X - u, Y - v, w, dash)
        if both:
            self.head(X, Y, x, y, s)
        return self.head(x, y, X, Y, s)

    def bend(self, x, y, cx, cy, X, Y, w=.9, dash=0, arrow=True, s=5):
        """Smooth curve from (x, y) to (X, Y) pulled towards the control point (cx, cy)."""
        pts = [((1 - t) ** 2 * x + 2 * t * (1 - t) * cx + t * t * X, (1 - t) ** 2 * y + 2 * t * (1 - t) * cy + t * t * Y) for t in span(0, 1, 24)]
        return self.flow(pts, w, dash, s) if arrow else self.poly(pts, w, dash)

    def flow(self, pts, w=.9, dash=0, s=5):
        """Polyline ending in an arrowhead."""
        (x, y), (X, Y) = pts[-2], pts[-1]
        L = hypot(X - x, Y - y) or 1
        self.poly(pts[:-1] + [(X - (X - x) / L * s * .8, Y - (Y - y) / L * s * .8)], w, dash)
        return self.head(x, y, X, Y, s)

    def wave(self, x, y, X, Y, cycles=5, amp=2.6, w=.8, arrow=False):
        """Wavy line, used for photons and other field quanta."""
        L = hypot(X - x, Y - y)
        u, v = (X - x) / L, (Y - y) / L
        E = L - (5 if arrow else 0)
        pts = [(x + u * t - v * amp * sin(2 * pi * cycles * t / E), y + v * t + u * amp * sin(2 * pi * cycles * t / E)) for t in span(0, E, int(cycles * 14))]
        if arrow:
            self.head(x, y, X, Y)
        return self.poly(pts, w)

    def coil(self, x, y, X, Y, turns=6, amp=3, w=.8):
        """Curly line, used for gluons and springs."""
        L = hypot(X - x, Y - y)
        u, v = (X - x) / L, (Y - y) / L
        pts = []
        for i in range(turns * 16 + 1):
            t = i / (turns * 16)
            a = 2 * pi * turns * t
            along, across = L * t + amp * .9 * (cos(a) - 1) * (1 if 0 < t < 1 else 0), amp * sin(a)
            pts.append((x + u * along - v * across, y + v * along + u * across))
        return self.poly(pts, w)

    def zigzag(self, x, y, X, Y, teeth=6, amp=3.4, w=.9):
        """Resistor symbol."""
        L = hypot(X - x, Y - y)
        u, v = (X - x) / L, (Y - y) / L
        pts = [(x, y)] + [(x + u * L * (i + .5) / (2 * teeth) - v * amp * (-1) ** i, y + v * L * (i + .5) / (2 * teeth) + u * amp * (-1) ** i) for i in range(2 * teeth)] + [(X, Y)]
        return self.poly(pts, w)

    def text(self, x, y, s, size=7.5, a="m", bold=False, ital=False, rot=0, bg=False):
        """Draw markup text; y is the baseline. Lines split at newlines."""
        anchor = {"m": "middle", "s": "start", "e": "end"}[a]
        for k, row in enumerate(str(s).split("\n")):
            Y = y + k * size * 1.16
            if bg:
                L = len(row.translate({ord(c): None for c in "_^{}*"})) * size * .47
                left = {"m": x - L / 2, "s": x, "e": x - L}[a]
                self.rect(left - 1, Y - size * .8, L + 2, size * 1.05, "w", 0)
            t = f' transform="rotate({rot} {n(x)} {n(Y)})"' if rot else ""
            style = (' font-weight="bold"' if bold else "") + (' font-style="italic"' if ital else "")
            self.b.append(f'<text x="{n(x)}" y="{n(Y)}" font-family="Libertinus Serif" font-size="{size}" text-anchor="{anchor}"{style}{t}>{markup(row, size)}</text>')
        return self

    def box(self, x, y, w, h, s="", fill="w", size=7.5, lw=.9, r=0, bold=False, dash=0):
        self.rect(x, y, w, h, fill, lw, dash, r)
        rows = str(s).count("\n")
        return self.text(x + w / 2, y + h / 2 + size * .32 - rows * size * .58, s, size, bold=bold)

    def node(self, x, y, r, s="", fill="w", size=7.5, lw=.9, bold=False, dash=0):
        self.circle(x, y, r, fill, lw, dash)
        return self.text(x, y + size * .32, s, size, bold=bold)

    def junction(self, x, y, signs=""):
        """Summing junction; signs maps sides (l, t, b) to + or −, for example 'l+b−'."""
        self.circle(x, y, 5, "w")
        self.line(x - 3.5, y - 3.5, x + 3.5, y + 3.5, .5)
        self.line(x - 3.5, y + 3.5, x + 3.5, y - 3.5, .5)
        for side, sg in zip(signs[::2], signs[1::2]):
            dx, dy = {"l": (-9, -3), "t": (6, -7), "b": (6, 12)}[side]
            self.text(x + dx, y + dy, sg, 8)
        return self

    def axes(self, x, y, w, h, xr, yr, xl="", yl="", xt=None, yt=None, grid=True, logx=False, logy=False, size=7):
        return Axes(self, x, y, w, h, xr, yr, xl, yl, xt, yt, grid, logx, logy, size)

    def graph(self, xr, yr, xl="", yl="", xt=None, yt=None, **k):
        """Axes that fill a standard card."""
        return self.axes(34, 9, self.w - 44, self.h - 32, xr, yr, xl, yl, xt, yt, **k)

    def save(self, name):
        body = "".join(self.b)
        defs = f"<defs>{PATTERNS}</defs>" if "url(#h" in body or "url(#dots" in body else ""
        out = ROOT / "assets/chapters" / name[:2] / f"{name}.svg"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">{defs}{body}</svg>\n', encoding="utf-8", newline="\n")


def markup(s, size):
    out, i, ital, buf, shift = [], 0, False, "", 0.0

    def flush():
        nonlocal buf
        if buf:
            dy = f' dy="{n(-flush.back)}"' if flush.back else ""
            st = ' font-style="italic"' if ital else ""
            out.append(f"<tspan{dy}{st}>{escape(buf)}</tspan>" if dy or st else escape(buf))
            flush.back = 0
            buf = ""
    flush.back = 0
    while i < len(s):
        c = s[i]
        if c == "\\" and i + 1 < len(s):  # a backslash makes the next character literal
            buf += s[i + 1]; i += 2
        elif c == "*":
            flush(); ital = not ital; i += 1
        elif c in "_^" and i + 1 < len(s):
            flush()
            if s[i + 1] == "{":
                j = s.index("}", i); part = s[i + 2:j]; i = j + 1
            else:
                part = s[i + 1]; i += 2
            to = size * (.2 if c == "_" else -.36)
            st = ' font-style="italic"' if ital else ""
            out.append(f'<tspan dy="{n(to - flush.back)}" font-size="{n(size * .72)}"{st}>{escape(part)}</tspan>')
            flush.back = to
        else:
            buf += c; i += 1
    flush()
    return "".join(out)


class Axes:
    def __init__(self, f, x, y, w, h, xr, yr, xl, yl, xt, yt, grid, logx, logy, size):
        self.f, self.x, self.y, self.w, self.h, self.logx, self.logy, self.size = f, x, y, w, h, logx, logy, size
        self.xr, self.yr = xr, yr

        def norm(t, lo, hi, is_log):
            if t is not None:
                return [(v if isinstance(v, tuple) else (v, f"{v:g}".replace("-", "−"))) for v in t]
            if is_log:
                return [(10.0 ** k, f"10^{{{k}}}".replace("-", "−")) for k in range(ceil(log10(lo) - 1e-9), floor(log10(hi) + 1e-9) + 1)]
            return [(v, f"{v:.6g}".replace("-", "−")) for v in nice_ticks(lo, hi)]
        for v, s in norm(xt, *xr, logx):
            if grid:
                f.raw(f'<path d="M{n(self.X(v))} {n(y)}V{n(y + h)}" stroke="#d4d4d4" stroke-width=".5"/>')
            f.line(self.X(v), y + h, self.X(v), y + h + 2, .6)
            f.text(self.X(v), y + h + size + 2.2, s, size)
        for v, s in norm(yt, *yr, logy):
            if grid:
                f.raw(f'<path d="M{n(x)} {n(self.Y(v))}H{n(x + w)}" stroke="#d4d4d4" stroke-width=".5"/>')
            f.line(x - 2, self.Y(v), x, self.Y(v), .6)
            f.text(x - 3.5, self.Y(v) + size * .33, s, size, "e")
        f.path(f"M{n(x)} {n(y)}V{n(y + h)}H{n(x + w)}", .8)
        if xl:
            f.text(x + w / 2, y + h + 2.1 * size + 3.4, xl, size + .3)
        if yl:
            f.text(x - 26, y + h / 2, yl, size + .3, rot=-90)

    def X(self, v):
        a, b = self.xr
        t = (log10(v) - log10(a)) / (log10(b) - log10(a)) if self.logx else (v - a) / (b - a)
        return self.x + self.w * t

    def Y(self, v):
        a, b = self.yr
        t = (log10(max(v, 1e-300)) - log10(a)) / (log10(b) - log10(a)) if self.logy else (v - a) / (b - a)
        return self.y + self.h * (1 - t)

    def curve(self, fn, lo=None, hi=None, w=1.25, dash=0, count=200):
        lo, hi = self.xr[0] if lo is None else lo, self.xr[1] if hi is None else hi
        xs = [10 ** t for t in span(log10(lo), log10(hi), count)] if self.logx else span(lo, hi, count)
        return self.data([(x, fn(x)) for x in xs], w, dash)

    def data(self, pts, w=1.25, dash=0):
        """Polyline clipped to the vertical range."""
        lo, hi = min(self.yr), max(self.yr)
        run, prev = [], None
        for p in pts:
            inside = p[1] is not None and lo - 1e-12 <= p[1] <= hi + 1e-12
            if prev is not None and p[1] is not None and prev[1] is not None and not self.logy:
                was = lo - 1e-12 <= prev[1] <= hi + 1e-12
                if inside != was:
                    lim = hi if max(p[1], prev[1]) > hi else lo
                    t = (lim - prev[1]) / (p[1] - prev[1])
                    run.append((prev[0] + t * (p[0] - prev[0]), lim))
            if inside:
                run.append(p)
            elif len(run) > 1:
                self.f.poly([(self.X(a), self.Y(b)) for a, b in run], w, dash); run = []
            else:
                run = run if inside else ([] if len(run) < 2 else run)
            prev = p
        if len(run) > 1:
            self.f.poly([(self.X(a), self.Y(b)) for a, b in run], w, dash)
        return self

    def fill(self, pts, base=0, fill="g"):
        q = [(self.X(a), self.Y(b)) for a, b in pts]
        self.f.poly([(q[0][0], self.Y(base))] + q + [(q[-1][0], self.Y(base))], 0, 0, fill, True)
        return self

    def bars(self, items, width=.8, fill="g", lw=.8):
        for x, y in items:
            a, b = self.X(x - width / 2), self.X(x + width / 2)
            top, bot = sorted((self.Y(y), self.Y(max(self.yr[0], 0))))
            self.f.rect(a, top, b - a, bot - top, fill, lw)
        return self

    def dots(self, pts, r=1.7, fill="k"):
        for a, b in pts:
            self.f.circle(self.X(a), self.Y(b), r, fill, 0 if fill == "k" else .8)
        return self

    def vline(self, x, dash=1, w=.7, y0=None, y1=None):
        self.f.line(self.X(x), self.Y(self.yr[0] if y0 is None else y0), self.X(x), self.Y(self.yr[1] if y1 is None else y1), w, dash)
        return self

    def hline(self, y, dash=1, w=.7, x0=None, x1=None):
        self.f.line(self.X(self.xr[0] if x0 is None else x0), self.Y(y), self.X(self.xr[1] if x1 is None else x1), self.Y(y), w, dash)
        return self

    def text(self, x, y, s, a="s", size=None, **k):
        self.f.text(self.X(x), self.Y(y), s, size or self.size, a, **k)
        return self

    def arrow(self, x, y, X, Y, **k):
        self.f.arrow(self.X(x), self.Y(y), self.X(X), self.Y(Y), **k)
        return self
