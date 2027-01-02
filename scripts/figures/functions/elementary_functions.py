"""Elementary functions: lines, polynomials, powers, exponentials and logarithms."""

from functools import partial
from math import e, log, pi, sin, sqrt

from drawing import Axes, Figure, LineStyle, picture


@picture()
def linear_function(figure: Figure) -> None:
    """Four lines y = mx + 1: the slope m sets the steepness, and all cross the y axis at b = 1."""
    axes = Axes(
        figure,
        x_range=(-3, 4),
        y_range=(-2, 4),
        x_label="*x*",
        y_label="*y*",
        x_ticks=range(-3, 5),
        y_ticks=(-2, 0, 2, 4),
        zero_lines=True,
    )

    def line(x: float, slope: float) -> float:
        return slope * x + 1

    slopes: dict[float, LineStyle] = {1: "solid", 2: "dashed", 0: "dashed", -1: "dotted"}
    for slope, style in slopes.items():
        thickness = 1.4 if slope == 1 else 1.1
        axes.curve(partial(line, slope=slope), style=style, thickness=thickness)
    axes.dots([(0, 1)], radius=2.2)
    axes.text((-0.12, 2.55), "*b* = 1", anchor="end", size=7.5)
    axes.text((1.02, 3.4), "*m* = 2", anchor="end")
    axes.text((2.85, 3.2), "*m* = 1", anchor="start")
    axes.text((3.15, 1.2), "*m* = 0", anchor="start")
    axes.text((2.15, -0.75), "*m* = −1", anchor="start")

    # Slope triangle: one step to the right, m steps up.
    axes.line((1, 2), (2, 2), thickness=0.8)
    axes.line((2, 2), (2, 3), thickness=0.8)
    axes.text((1.5, 1.5), "1")
    axes.text((2.08, 2.35), "*m*", anchor="start")


@picture()
def quadratic_function(figure: Figure) -> None:
    """Left: a sets the width and direction of a parabola. Right: two, one or no real roots."""
    left_panel = Axes(
        figure,
        corner=(20, 12),
        size=(104, 62),
        x_range=(-3, 3),
        y_range=(-3, 5),
        x_ticks=(-2, 0, 2),
        y_ticks=(-2, 0, 2, 4),
        zero_lines=True,
    )

    def centered_parabola(x: float, factor: float) -> float:
        return factor * x * x

    factors: dict[float, LineStyle] = {1: "solid", 3: "dashed", 0.3: "dashed", -0.5: "dotted"}
    for factor, style in factors.items():
        left_panel.curve(partial(centered_parabola, factor=factor), style=style)
    left_panel.text((-2.5, 4.1), "1", anchor="end", size=7.5)
    left_panel.text((-1.45, 4.1), "3", anchor="end", size=7.5)
    left_panel.text((2.3, 2.7), "0.3", size=7.5)
    left_panel.text((2.2, -1.9), "−0.5", anchor="start", size=7.5)
    left_panel.title("different *a*, with *b* = *c* = 0")

    right_panel = Axes(
        figure,
        corner=(150, 12),
        size=(104, 62),
        x_range=(-1, 7),
        y_range=(-4, 5),
        x_ticks=(0, 2, 4, 6),
        y_ticks=(-2, 0, 2, 4),
        zero_lines=True,
    )
    vertex_x = 3

    def shifted_parabola(x: float, vertex_y: float) -> float:
        return (x - vertex_x) ** 2 + vertex_y

    vertex_heights: dict[float, LineStyle] = {-2: "solid", 0: "dashed", 1.6: "dotted"}
    for vertex_y, style in vertex_heights.items():
        right_panel.curve(partial(shifted_parabola, vertex_y=vertex_y), style=style)
    root_distance = sqrt(2)
    right_panel.dots([(vertex_x - root_distance, 0), (vertex_x + root_distance, 0)], radius=2)
    right_panel.dots([(vertex_x, 0)], radius=2, fill="white")
    right_panel.dots([(vertex_x, -2)], radius=2, fill="dark-gray")
    right_panel.text((vertex_x, -3.6), "vertex")
    right_panel.text((5.0, -1.6), "2 roots", anchor="start")
    right_panel.title("*D* > 0, *D* = 0, *D* < 0")


@picture()
def polynomial(figure: Figure) -> None:
    """A cubic with opposite ends and a quartic with equal ends. Black: roots, white: turns."""

    def cubic(x: float) -> float:
        return x**3 - 3 * x

    def quartic(x: float) -> float:
        return 0.5 * x**4 - 2 * x * x + 0.5

    left_panel = Axes(
        figure,
        corner=(20, 12),
        size=(104, 66),
        x_range=(-2.8, 2.8),
        y_range=(-5, 5),
        x_ticks=range(-2, 3),
        y_ticks=(-4, 0, 4),
        zero_lines=True,
    )
    left_panel.curve(cubic)
    left_panel.title("odd degree (3)", bold=True)
    left_panel.dots([(-sqrt(3), 0), (0, 0), (sqrt(3), 0)], radius=2)
    left_panel.dots([(-1, 2), (1, -2)], radius=2, fill="white")
    left_panel.text((-1.3, 2.8), "turning point")
    left_panel.text((0.35, 0.5), "root", anchor="start")

    right_panel = Axes(
        figure,
        corner=(150, 12),
        size=(104, 66),
        x_range=(-2.8, 2.8),
        y_range=(-2.6, 5),
        x_ticks=range(-2, 3),
        y_ticks=(-2, 0, 2, 4),
        zero_lines=True,
    )
    right_panel.curve(quartic)
    right_panel.title("even degree (4)", bold=True)
    outer_root, inner_root = sqrt(2 + sqrt(3)), sqrt(2 - sqrt(3))
    roots = [outer_root, -outer_root, inner_root, -inner_root]
    assert all(abs(quartic(root)) < 1e-9 for root in roots)
    right_panel.dots([(root, 0) for root in roots], radius=2)
    right_panel.dots([(0, 0.5), (-sqrt(2), -1.5), (sqrt(2), -1.5)], radius=2, fill="white")
    right_panel.text((0, 2.7), "3 turning points,\n4 real roots", white_background=True)


@picture()
def powers_and_roots(figure: Figure) -> None:
    """Five powers of x. They meet at (1, 1); higher powers are smaller before it, larger after."""
    axes = Axes(
        figure,
        x_range=(0, 2),
        y_range=(0, 3),
        x_label="*x*",
        y_label="*y*",
        x_ticks=(0, 0.5, 1, 1.5, 2),
        y_ticks=(0, 1, 2, 3),
    )

    def power(x: float, exponent: float) -> float:
        return x**exponent

    exponents: dict[float, LineStyle] = {
        3: "solid",
        2: "solid",
        1: "dashed",
        0.5: "solid",
        -1: "dotted",
    }
    for exponent, style in exponents.items():
        from_x = 0.0001 if exponent > 0 else 0.3
        axes.curve(partial(power, exponent=exponent), from_x=from_x, style=style)
    axes.dots([(1, 1)], radius=2.4)
    axes.text((1.36, 2.75), "*x*^3", anchor="end", size=8)
    axes.text((1.72, 2.65), "*x*^2", anchor="start", size=8)
    axes.text((1.9, 1.62), "*x*", anchor="end", size=8)
    axes.text((1.95, 0.93), "√*x* = *x*^{1/2}", anchor="end", size=8)
    axes.text((1.95, 0.1), "1/*x* = *x*^{−1}", anchor="end", size=8)
    axes.text((0.66, 2.3), "all pass through (1, 1)", anchor="start", size=7.2)


@picture()
def reciprocal_function(figure: Figure) -> None:
    """Hyperbolas y = k/x for three values of k. They approach both axes but never touch them."""
    axes = Axes(
        figure,
        x_range=(-5, 5),
        y_range=(-5, 5),
        x_label="*x*",
        y_label="*y*",
        x_ticks=(-4, -2, 0, 2, 4),
        y_ticks=(-4, -2, 0, 2, 4),
        zero_lines=True,
    )

    def hyperbola(x: float, k: float) -> float:
        return k / x

    constants: dict[float, LineStyle] = {1: "solid", 6: "dashed", -1: "dotted"}
    for k, style in constants.items():
        axes.curve(partial(hyperbola, k=k), to_x=-0.05, style=style)
        axes.curve(partial(hyperbola, k=k), from_x=0.05, style=style)
    axes.text((0.95, 1.3), "*k* = 1", anchor="start")
    axes.text((2.3, 3.0), "*k* = 6", anchor="start")
    axes.text((0.7, -2.6), "*k* = −1", anchor="start")
    asymptotes = "vertical asymptote *x* = 0,\nhorizontal asymptote *y* = 0"
    axes.text((-4.9, 3.6), asymptotes, anchor="start")


@picture()
def absolute_value(figure: Figure) -> None:
    """Left: the corner of |x| and a shifted copy. Right: a rectifier folds a sine wave upwards."""
    left_panel = Axes(
        figure,
        corner=(20, 12),
        size=(104, 62),
        x_range=(-3, 4),
        y_range=(-1, 4),
        x_ticks=(-2, 0, 1, 2, 4),
        y_ticks=(0, 2, 4),
        zero_lines=True,
    )
    left_panel.curve(abs, thickness=1.3)
    left_panel.curve(lambda x: abs(x - 1), style="dashed")
    left_panel.text((-1.9, 1.1), "|*x*|", anchor="end", size=8)
    left_panel.text((3.0, 1.35), "|*x* − 1|", anchor="start", size=8)
    left_panel.title("shift moves the corner")

    right_panel = Axes(
        figure,
        corner=(150, 12),
        size=(104, 62),
        x_range=(0, 2 * pi),
        y_range=(-1.2, 1.5),
        x_ticks={0: "0", pi: "π", 2 * pi: "2π"},
        y_ticks=(-1, 0, 1),
        zero_lines=True,
    )
    right_panel.curve(sin, style="dashed", thickness=0.9)
    right_panel.curve(lambda x: abs(sin(x)), thickness=1.4)
    right_panel.text((3 * pi / 2, 1.12), "|sin *x*|", size=7.8)
    right_panel.text((3.0, -0.45), "sin *x*", anchor="end", size=7.8)
    right_panel.title("a full-wave rectifier")


@picture()
def exponential_function(figure: Figure) -> None:
    """Powers a^x for four bases: growth for a > 1, decay for a < 1, and always 1 at x = 0."""
    axes = Axes(
        figure,
        x_range=(-2, 3),
        y_range=(0, 6),
        x_label="*x*",
        y_label="*y*",
        x_ticks=range(-2, 4),
        y_ticks=(0, 1, 2, 4, 6),
        zero_lines=True,
    )

    def exponential(x: float, base: float) -> float:
        return base**x

    bases: dict[float, LineStyle] = {e: "solid", 2: "dashed", 10: "dotted", 0.5: "solid"}
    for base, style in bases.items():
        thickness = 1.5 if base == e else 1.1
        axes.curve(partial(exponential, base=base), style=style, thickness=thickness)
    axes.dots([(0, 1)], radius=2.3)
    axes.text((0.62, 5.3), "10^x", anchor="end", size=8)
    axes.text((1.55, 5.3), "*e*^x", anchor="end", size=8)
    axes.text((2.35, 4.4), "2^x", anchor="start", size=8)
    axes.text((-1.95, 4.5), "(½)^x", anchor="start", size=8)
    axes.text((2.95, 0.55), "decay for 0 < *a* < 1", anchor="end", size=7.2)


@picture()
def logarithm(figure: Figure) -> None:
    """Logarithms to the bases 2, e and 10: each is 0 at x = 1 and reaches 1 at its own base."""
    axes = Axes(
        figure,
        x_range=(0, 10),
        y_range=(-2, 4),
        x_label="*x*",
        y_label="*y*",
        x_ticks=(0, 1, 2, 4, 6, 8, 10),
        y_ticks=range(-2, 5),
        zero_lines=True,
    )

    def logarithm_to(x: float, base: float) -> float:
        return log(x) / log(base)

    bases: dict[float, LineStyle] = {2: "dashed", e: "solid", 10: "dotted"}
    for base, style in bases.items():
        thickness = 1.5 if base == e else 1.1
        axes.curve(partial(logarithm_to, base=base), from_x=0.02, style=style, thickness=thickness)
    axes.dots([(1, 0), (2, 1), (10, 1), (e, 1)], radius=2)
    axes.horizontal_line(1, style="dotted", thickness=0.5)
    axes.text((6, 3.05), "log_2 *x*", anchor="end", size=8)
    axes.text((8.6, 1.3), "ln *x*", anchor="start", size=8)
    axes.text((6.0, 0.1), "log_{10} *x*", anchor="start", size=7.5)
    axes.text((3.2, -1.3), "falls to −∞ for *x* → 0", anchor="start", size=7.2)
    axes.vertical_line(e, from_y=0, to_y=1, style="dotted", thickness=0.6)
    axes.text((e, -0.75), "*e*", size=8)
