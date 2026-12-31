"""Grid of labeled drawing symbols. Every symbol is drawn around the origin of its own cell."""
from collections.abc import Callable, Sequence

from figkit import Fig, Fill

figure: Fig


def ln(*p: float, w: float = .9, d: int = 0) -> None:
    figure.poly(zip(p[::2], p[1::2]), w, d)


def pg(*p: float, fill: Fill = None, w: float = .9) -> None:
    figure.poly(zip(p[::2], p[1::2]), w, 0, fill, True)


def ci(x: float, y: float, r: float, fill: Fill = None, w: float = .9, d: int = 0) -> None:
    figure.circle(x, y, r, fill, w, d)


def rc(x: float, y: float, w: float, h: float, fill: Fill = None, lw: float = .9, d: int = 0, r: float = 0) -> None:
    figure.rect(x, y, w, h, fill, lw, d, r)


def ar(x: float, y: float, X: float, Y: float, s: float = 4, w: float = .9, d: int = 0, both: bool = False) -> None:
    figure.arrow(x, y, X, Y, w, d, both, s)


def tx(x: float, y: float, s: object, size: float = 7, a: str = "m", *, bold: bool = False, ital: bool = False, rot: float = 0, bg: bool = False) -> None:
    figure.text(x, y, s, size, a, bold, ital, rot, bg)


def ac(x: float, y: float, r: float, a: float, b: float, w: float = .9, d: int = 0, arrow: bool = False) -> None:
    figure.arc(x, y, r, a, b, w, d, arrow)


def pt(d: str, w: float = .9, dash: int = 0, fill: Fill = None) -> None:
    figure.path(d, w, dash, fill)


def dt(x: float, y: float, r: float = 1.7) -> None:
    figure.dot(x, y, r)


def chart(name: str, cols: int, cell_h: float, items: Sequence[tuple[str, Callable[[], object]]], width: float = 539, sym: float = .42, size: float = 7.2) -> int:
    """Write one panel; items are (label, callable). A label may hold two lines."""
    global figure
    rows = -(-len(items) // cols)
    figure = Fig((width, rows * cell_h))
    cw = width / cols
    for i, (label, draw) in enumerate(items):
        x, y = cw * (i % cols + .5), cell_h * (i // cols) + cell_h * sym
        figure.raw(f'<g transform="translate({x:.2f} {y:.2f})">')
        draw()
        two = "\n" in label
        figure.text(0, cell_h * (1 - sym) - (11.5 if two else 7), label, size)
        figure.raw("</g>")
    figure.save(name)
    return len(items)
