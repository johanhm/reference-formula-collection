"""Draw the fractal sheet 06B: every image is computed from the rule printed on its card."""

from __future__ import annotations

import base64
import struct
import zlib
from math import log, pi, sqrt

import numpy as np
from figkit import TALL, Fig
from numpy.typing import NDArray


def png(a: NDArray[np.float64]):
    """Grayscale PNG as a data URI; a holds values 0 (black) to 255 (white)."""
    h, w = a.shape
    raw = b"".join(b"\0" + row.tobytes() for row in a.astype(np.uint8))
    def chunk(t: bytes, d: bytes):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    data = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 0, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")
    return "data:image/png;base64," + base64.b64encode(data).decode()


def image(f: Fig, a: NDArray[np.float64], x: float, y: float, w: float, h: float, frame: bool =True):
    f.raw(f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none" href="{png(a)}"/>')
    if frame: f.rect(x, y, w, h, None, .7)


def escape_map(cx: float, cy: float, half: float, w: int, h: int, limit: int, julia: complex | None =None) -> NDArray[np.float64]:
    """Smooth escape time of z → z² + c; members of the set are black, the outside shows gray bands."""
    x = np.linspace(cx - half * w / h, cx + half * w / h, w)
    y = np.linspace(cy + half, cy - half, h)
    p: NDArray[np.complex128] = (x[None, :] + 1j * y[:, None]).ravel()
    n = np.full(p.size, np.inf)
    where = np.arange(p.size)
    if julia is None:  # the heart and the large disc are known members: no need to iterate them
        q = (p.real - .25) ** 2 + p.imag ** 2
        where = where[(q * (q + p.real - .25) > .25 * p.imag ** 2) & ((p.real + 1) ** 2 + p.imag ** 2 > .0625)]
    z = np.zeros(where.size, dtype=np.complex128) if julia is None else p[where].copy()
    c = p[where] if julia is None else julia
    for k in range(limit):
        z = z * z + c
        size = z.real ** 2 + z.imag ** 2
        out = size > 256
        if out.any():
            n[where[out]] = k + 1 - np.log2(np.log(size[out]) / log(256))
            z, where = z[~out], where[~out]
            if isinstance(c, np.ndarray):
                c = c[~out]
    return n.reshape(h, w)


def shade(n: NDArray[np.float64], scale: float) -> NDArray[np.float64]:
    inside = ~np.isfinite(n)
    v = np.where(inside, 0, n)
    lo = v[~inside].min()
    t = np.clip((v - lo) / scale, 0, 1) ** .6
    a = 255 - 190 * t
    a[inside] = 0
    return a


def average(a: NDArray[np.float64], k: int =2) -> NDArray[np.float64]:
    h, w = a.shape
    return a.reshape(h // k, k, w // k, k).mean(axis=(1, 3))


# 06B-01 Mandelbrot set and four zooms (each window is marked in the picture before it)
views = [(-.65, 0, 1.25, 60, 22), (-.7463, .1102, .05, 260, 90), (-.7463, .1102, .005, 600, 260), (-1.7635, 0, .025, 400, 45)]
f = Fig(TALL)
S = 128
for i, (cx, cy, half, limit, scale) in enumerate(views):
    x = 5 + i * 134
    image(f, average(shade(escape_map(cx, cy, half, 2 * 330, 2 * 330, limit), scale)), x, 14, S, S)
def place(i: int, cx: float, cy: float):
    return (5 + i * 134 + S / 2 + (cx - views[i][0]) / views[i][2] * S / 2, 14 + S / 2 - (cy - views[i][1]) / views[i][2] * S / 2)
for i, j in ((0, 1), (1, 2), (0, 3)):
    x, y = place(i, *views[j][:2]); s = max(views[j][2] / views[i][2] * S, 7)
    f.raw(f'<rect x="{x - s/2:.1f}" y="{y - s/2:.1f}" width="{s:.1f}" height="{s:.1f}" fill="none" stroke="white" stroke-width="2.4"/>'); f.rect(x - s / 2, y - s / 2, s, s, None, 1)
    f.text(x + s / 2 + 4, y - s / 2 - 1, "bcd"[j - 1], 8, bold=True, bg=True)
for i, t in enumerate(("a  whole set", "b  25 times larger", "c  250 times larger", "d  50 times larger: a small copy")): f.text(5 + i * 134 + S / 2, 10, t, 7.5, bold=i == 0)
for i, t in enumerate(("black: *z* stays bounded\ngray: speed of escape", "“seahorse valley” between\nthe heart and the disc", "spirals of spirals,\nnever exactly the same", "on the far left antenna:\nthe whole set appears again")): f.text(5 + i * 134 + S / 2, 152, t, 7.2)
f.line(0, 176, 539, 176, .4, 2)
f.text(5, 188, "Julia sets: the same rule, but *c* is fixed and the picture shows every starting point *z*_0", 7.8, "s", bold=False)
for i, (c, t) in enumerate(((-1 + 0j, "*c* = −1: connected, period 2"), (-.123 + .745j, "*c* = −0.123 + 0.745i: period 3"), (-.8 + .156j, "*c* = −0.8 + 0.156i: spirals"), (-.70176 - .3842j, "*c* = −0.702 − 0.384i: outside, dust"))):
    image(f, average(shade(escape_map(0, 0, 1.12, 2 * 330, 2 * 232, 160, julia=c), 30)), 5 + i * 134, 194, S, 90)
    f.text(5 + i * 134 + S / 2, 294, t, 7.2)
f.save("06B-01")


# 06B-02 Koch curve
def koch(p: complex, q: complex, depth: int) -> list[complex]:
    if depth == 0: return [p]
    d = (q - p) / 3
    a, b = p + d, p + 2 * d
    return [s for u, v in ((p, a), (a, a + d * np.exp(-1j * pi / 3)), (a + d * np.exp(-1j * pi / 3), b), (b, q)) for s in koch(u, v, depth - 1)]


def flake(depth: int, cx: float, cy: float, r: float):
    v = [cx + 1j * cy + r * np.exp(1j * (-pi / 2 + k * 2 * pi / 3)) for k in range(3)]
    return [(z.real, z.imag) for k in range(3) for z in koch(v[k], v[(k + 1) % 3], depth)]


f = Fig()
for i, d in enumerate((0, 1, 2, 4)):
    r = 26
    f.poly(flake(d, 33 + i * 65, 42, r), .8, 0, "g", True); f.text(33 + i * 65, 84, f"step {d}", 7.2)
f.save("06B-02")
assert abs(log(4) / log(3) - 1.2619) < 1e-4


# 06B-03 Sierpinski triangle, with one corner enlarged
def sierpinski(f: Fig, x: float, y: float, s: float, depth: int) -> Fig | None:
    h = s * sqrt(3) / 2
    if depth == 0: return f.poly([(x, y), (x + s, y), (x + s / 2, y - h)], 0, 0, "k", True)
    for dx, dy in ((0, 0), (s / 2, 0), (s / 4, h / 2)): sierpinski(f, x + dx, y - dy, s / 2, depth - 1)


f = Fig()
sierpinski(f, 12, 88, 92, 5)
f.rect(10.5, 47, 48.5, 43, None, .8, 1); f.arrow(62, 58, 148, 40); f.text(112, 30, "twice as large:", 7.2); f.text(112, 39, "same picture", 7.2, ital=True)
sierpinski(f, 152, 88, 92, 5); f.rect(149, 5, 98, 86, None, .8, 1)
f.save("06B-03")
assert abs(log(3) / log(2) - 1.585) < 1e-3

# 06B-04 Barnsley fern
rng = np.random.default_rng(3)
maps = np.array([(0, 0, 0, .16, 0, 0), (.85, .04, -.04, .85, 0, 1.6), (.2, -.26, .23, .22, 0, 1.6), (-.15, .28, .26, .24, 0, .44)])
xy = np.zeros((2, 8000))
grid_a, grid_b = np.zeros((560, 300)), np.zeros((400, 560))
for k in range(140):
    pick = rng.choice(4, xy.shape[1], p=[.01, .85, .07, .07])
    m = maps[pick].T
    xy = np.array([m[0] * xy[0] + m[1] * xy[1] + m[4], m[2] * xy[0] + m[3] * xy[1] + m[5]])
    if k > 20:
        i, j = ((10.1 - xy[1]) / 10.2 * 559).astype(int), ((xy[0] + 2.5) / 5.4 * 299).astype(int)
        ok = (i >= 0) & (i < 560) & (j >= 0) & (j < 300); grid_a[i[ok], j[ok]] = 1
        i, j = ((4.65 - xy[1]) / 2.5 * 399).astype(int), ((xy[0] + .35) / 3.2 * 559).astype(int)
        ok = (i >= 0) & (i < 400) & (j >= 0) & (j < 560); grid_b[i[ok], j[ok]] = 1
f = Fig()
image(f, 255 * (1 - grid_a), 18, 2, 48, 90, False)
bx, by = 18 + (-.35 + 2.5) / 5.4 * 48, 2 + (10.1 - 4.65) / 10.2 * 90
f.rect(bx, by, 3.2 / 5.4 * 48, 2.5 / 10.2 * 90, None, .9)
f.arrow(bx + 30, by + 10, 98, 46)
image(f, 255 * (1 - grid_b), 102, 6, 116, 82)
f.text(224, 40, "one leaf:", 7.2, "s", bold=True); f.text(224, 50, "again a", 7.2, "s"); f.text(224, 59, "fern", 7.2, "s")
f.save("06B-04")


# 06B-05 Logistic map: bifurcation diagram with zoom
def bifurcation(r0: float, r1: float, x0: float, x1: float, w: int, h: int, runs: int =600):
    r = np.linspace(r0, r1, w); x = np.full(w, .5); g = np.zeros((h, w))
    for k in range(runs + 700):
        x = r * x * (1 - x)
        if k >= 700:
            i = ((x1 - x) / (x1 - x0) * (h - 1)).round().astype(int); ok = (i >= 0) & (i < h)
            g[i[ok], np.arange(w)[ok]] += 1
    return 255 * (1 - np.clip(g / 6, 0, 1) ** .5)


f = Fig()
image(f, bifurcation(2.8, 4, 0, 1, 900, 480), 26, 6, 112, 70); image(f, bifurcation(3.44, 3.6, .33, .56, 700, 480), 164, 6, 94, 70)
for r, t in ((3, "3"), (3.5, "3.5"), (4, "4")): f.text(26 + (r - 2.8) / 1.2 * 112, 84, t, 7)
f.text(76, 91, "*r*", 7.5); f.text(22, 10, "1", 7, "e"); f.text(22, 77, "0", 7, "e"); f.text(14, 44, "*x*", 8)
def X(r: float):
    return 26 + (r - 2.8) / 1.2 * 112
f.rect(X(3.44), 6 + .44 * 70, X(3.6) - X(3.44), .23 * 70, None, .9); f.line(X(3.6), 6 + .44 * 70, 164, 6, .5, 1); f.line(X(3.6), 6 + .67 * 70, 164, 76, .5, 1)
f.text(211, 86, "zoom: the same tree again", 7.2, ital=True)
f.save("06B-05")
