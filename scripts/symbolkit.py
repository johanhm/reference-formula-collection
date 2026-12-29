"""Grid of labeled drawing symbols. Every symbol is drawn around the origin of its own cell."""
from figkit import Fig

F = None


def ln(*p, w=.9, d=0): F.poly(list(zip(p[::2], p[1::2])), w, d)
def pg(*p, fill=None, w=.9): F.poly(list(zip(p[::2], p[1::2])), w, 0, fill, True)
def ci(x, y, r, fill=None, w=.9, d=0): F.circle(x, y, r, fill, w, d)
def rc(x, y, w, h, fill=None, lw=.9, d=0, r=0): F.rect(x, y, w, h, fill, lw, d, r)
def ar(x, y, X, Y, s=4, w=.9, d=0, both=False): F.arrow(x, y, X, Y, w, d, both, s)
def tx(x, y, s, size=7, a="m", **k): F.text(x, y, s, size, a, **k)
def ac(x, y, r, a, b, w=.9, d=0, arrow=False): F.arc(x, y, r, a, b, w, d, arrow)
def pt(d, w=.9, dash=0, fill=None): F.path(d, w, dash, fill)
def dt(x, y, r=1.7): F.dot(x, y, r)


def chart(name, cols, cell_h, items, width=539, sym=.42, size=7.2):
    """Write one panel; items are (label, callable). A label may hold two lines."""
    global F
    rows = -(-len(items) // cols)
    F = Fig((width, rows * cell_h))
    cw = width / cols
    for i, (label, draw) in enumerate(items):
        x, y = cw * (i % cols + .5), cell_h * (i // cols) + cell_h * sym
        F.raw(f'<g transform="translate({x:.2f} {y:.2f})">')
        draw()
        two = "\n" in label
        F.text(0, cell_h * (1 - sym) - (11.5 if two else 7), label, size)
        F.raw("</g>")
    F.save(name)
    return len(items)
