"""Algebra: identities, fractions, inequalities, decibels and equations."""

from functools import partial
from math import comb, sqrt

from drawing import Axes, Figure, Fill, evenly_spaced, picture, with_minus_sign


@picture()
def identities_as_areas(figure: Figure) -> None:
    """Left: (a + b)² as four areas. Right: a² − b² cut and laid out as (a + b) times (a − b)."""
    a, b = 44, 22
    left, top = 22, 14
    figure.rectangle((left, top), size=(a, a), fill="gray")
    figure.rectangle((left + a, top), size=(b, a), fill="hatched")
    figure.rectangle((left, top + a), size=(a, b), fill="hatched")
    figure.rectangle((left + a, top + a), size=(b, b), fill="dark-gray")
    middle_a, middle_b = a / 2, a + b / 2
    figure.text((left + middle_a, top + middle_a + 3), "*a*^2", size=9)
    figure.text((left + middle_b, top + middle_a + 3), "*ab*", size=8, white_background=True)
    figure.text((left + middle_a, top + middle_b + 3), "*ab*", size=8, white_background=True)
    figure.text((left + middle_b, top + middle_b + 3), "*b*^2", size=8)
    figure.text((left + middle_a, top - 3), "*a*", size=8.5)
    figure.text((left + middle_b, top - 3), "*b*", size=8.5)
    figure.text((left + (a + b) / 2, 91), "(*a* + *b*)^2", size=8.5)

    a, b = 60, 22
    left, top = 112, 14
    right, bottom = left + a, top + a
    cut_x, cut_y = right - b, bottom - b
    square_without_corner = [
        (left, top),
        (right, top),
        (right, cut_y),
        (cut_x, cut_y),
        (cut_x, bottom),
        (left, bottom),
    ]
    figure.polygon(square_without_corner, fill="gray")
    figure.rectangle((cut_x, cut_y), size=(b, b), fill="white", thickness=0.7, style="dashed")
    figure.line((left, cut_y), (cut_x, cut_y), thickness=0.7, style="dashed")
    figure.text((right - b / 2, bottom - b / 2 + 3), "*b*^2", size=8)
    figure.text((left + a / 2, top - 3), "*a*", size=8.5)
    figure.text((left - 6, top + a / 2 + 3), "*a*", size=8.5)
    figure.text((left + 20, bottom - 8), "2", size=8)
    figure.text((left + 30, top + 22), "1", size=8)
    figure.arrow((178, 38), (190, 38), thickness=1)

    # The same two pieces, drawn smaller and side by side.
    scale = 0.62
    left, top = 194, 24
    small_a, small_b, height = a * scale, b * scale, (a - b) * scale
    figure.rectangle((left, top), size=(small_a, height), fill="gray")
    figure.rectangle((left + small_a, top), size=(small_b, height), fill="gray")
    figure.text((left + small_a / 2, 39), "1", size=8)
    figure.text((left + small_a + small_b / 2, 39), "2", size=8)
    center_x = left + (small_a + small_b) / 2
    figure.text((center_x, top - 4), "*a* + *b*", size=8.2)
    figure.text((center_x, top + height + 10), "height *a* − *b*")
    figure.text((174, 91), "*a*^2 − *b*^2 = (*a* + *b*)(*a* − *b*)", size=8.5)


@picture()
def pascal_triangle(figure: Figure) -> None:
    """Pascal's triangle up to n = 6; the circles mark 4 + 6 = 10, a number and the two above it."""
    circles: dict[tuple[int, int], Fill] = {(4, 1): "gray", (4, 2): "gray", (5, 2): "dark-gray"}
    for n in range(7):
        baseline = 11 + 12.4 * n
        for k in range(n + 1):
            x = 88 + 19 * (k - n / 2)
            if (n, k) in circles:
                figure.circle((x, baseline - 2.6), 6.2, fill=circles[n, k], thickness=0.7)
            figure.text((x, baseline), str(comb(n, k)), size=8)
        figure.text((1, baseline), f"*n* = {n}", size=7.2, anchor="start")
    sum_rule = "each number is the sum\nof the two above it:\n4 + 6 = 10"
    figure.text((172, 22), sum_rule, anchor="start")
    fourth_power = "(*x* + *y*)^4 = *x*^4 + 4*x*^3*y*\n+ 6*x*^2*y*^2 + 4*xy*^3 + *y*^4"
    figure.text((172, 58), f"row 4 gives\n{fourth_power}", anchor="start")


@picture()
def rational_hole_and_pole(figure: Figure) -> None:
    """Left: a canceled factor leaves a hole. Right: a zero of the denominator gives a pole."""
    left_panel = Axes(
        figure,
        corner=(20, 12),
        size=(104, 66),
        x_range=(-2, 4),
        y_range=(-2, 5),
        x_ticks=(-2, 0, 1, 2, 4),
        y_ticks=(0, 2, 4),
        zero_lines=True,
    )
    left_panel.curve(lambda x: x + 1)
    left_panel.dots([(1, 2)], radius=2.8, fill="white")
    left_panel.text((1.25, 1.55), "hole at *x* = 1", anchor="start", size=7.5)
    left_panel.title("(*x*^2 − 1)/(*x* − 1)", size=7.8)

    def fraction(x: float) -> float:
        return (x * x - x - 1) / (x - 2)

    def asymptote(x: float) -> float:
        return x + 1

    right_panel = Axes(
        figure,
        corner=(150, 12),
        size=(104, 66),
        x_range=(-2, 6),
        y_range=(-4, 9),
        x_ticks=(-2, 0, 2, 4, 6),
        y_ticks=(0, 4, 8),
        zero_lines=True,
    )
    right_panel.curve(fraction, to_x=1.95)
    right_panel.curve(fraction, from_x=2.05)
    right_panel.curve(asymptote, style="dashed", thickness=0.7)
    right_panel.vertical_line(2, style="dashed")
    right_panel.text((2.3, -2.6), "pole at *x* = 2", anchor="start", size=7.5)
    right_panel.text((5.9, 3.2), "asymptote\n*x* + 1", anchor="end", size=7.5)
    right_panel.title("(*x*^2 − *x* − 1)/(*x* − 2)", size=7.8)
    assert abs(fraction(5) - (asymptote(5) + 1 / (5 - 2))) < 1e-12


@picture()
def partial_fractions(figure: Figure) -> None:
    """Two simple falling curves, 2/(x + 1) and 1/(x + 2), add up to the thicker one."""
    axes = Axes(
        figure,
        size=(150, 63),
        x_range=(0, 2),
        y_range=(0, 2.7),
        x_label="*x*",
        y_label="value",
        x_ticks=(0, 0.5, 1, 1.5, 2),
        y_ticks=(0, 1, 2),
    )

    def whole(x: float) -> float:
        return (3 * x + 5) / ((x + 1) * (x + 2))

    def first_part(x: float) -> float:
        return 2 / (x + 1)

    def second_part(x: float) -> float:
        return 1 / (x + 2)

    axes.curve(whole, thickness=1.5)
    axes.curve(first_part, style="dashed")
    axes.curve(second_part, style="dotted")
    assert all(abs(whole(x) - first_part(x) - second_part(x)) < 1e-12 for x in (0, 0.7, 3))
    label_x = 2.04
    axes.text((label_x, whole(2) + 0.02), "sum of both", anchor="start", size=7.8, bold=True)
    axes.text((label_x, first_part(2) - 0.16), "2/(*x* + 1)", anchor="start", size=7.8)
    axes.text((label_x, 0.15), "1/(*x* + 2)", anchor="start", size=7.8)


@picture()
def inequality_intervals(figure: Figure) -> None:
    """Left: |x − a| < r is the band around a. Right: a product is negative between its roots."""
    line_y = 34

    def on_line(value: float) -> float:
        return 14 + 16 * value

    a, r = 3, 2
    low, center, high = on_line(a - r), on_line(a), on_line(a + r)
    figure.line((on_line(0), line_y), (on_line(6.3), line_y), thickness=0.6)
    figure.line((low, line_y), (high, line_y), thickness=3)
    figure.dot((center, line_y), radius=2.6)
    for x, name in ((low, "*a* − *r*"), (center, "*a*"), (high, "*a* + *r*")):
        figure.text((x, 50), name, size=8)
    for x in (low, high):
        figure.circle((x, line_y), 3, fill="white", thickness=1)
    figure.arrow((low, 22), (center, 22), thickness=0.7, both_ends=True, head_size=3)
    figure.arrow((center, 22), (high, 22), thickness=0.7, both_ends=True, head_size=3)
    figure.text((on_line(a - r / 2), 18), "*r*", size=8.5)
    figure.text((on_line(a + r / 2), 18), "*r*", size=8.5)
    figure.text((center, 70), "all points closer to *a* than *r*", size=7.2, italic=True)
    figure.text((center, 82), "|*x* − *a*| < *r*", size=8.5)

    def product(x: float) -> float:
        return (x + 2) * (x - 3)

    roots = (-2, 3)
    axes = Axes(
        figure,
        corner=(150, 8),
        size=(102, 50),
        x_range=(-4, 5),
        y_range=(-8, 9),
        x_ticks=(),
        y_ticks=(),
    )
    axes.fill_area([(x, product(x)) for x in evenly_spaced(*roots, 80)], fill="dark-gray")
    axes.curve(product)
    axes.horizontal_line(0, thickness=0.6)
    axes.dots([(root, 0) for root in roots], radius=2.6, fill="white")
    for x, sign in ((-3.2, "+"), (0.5, "−"), (4.1, "+")):
        figure.text((axes.paper_x(x), 69), sign, size=11)
    for root in roots:
        root_x, zero_y = axes.paper_point(root, 0)
        figure.line((root_x, zero_y + 3), (root_x, 72), thickness=0.6, style="dashed")
        figure.text((root_x, 81), with_minus_sign(root), size=7.8)
    note = "(*x* + 2)(*x* − 3) < 0 between the roots"
    figure.text((axes.center_x, 91), note, size=7.2, italic=True)


@picture()
def decibel_scale(figure: Figure) -> None:
    """A scale from −20 to 40 dB: every 10 dB is ten times the power, every 20 dB the voltage."""
    line_y = 46

    def on_scale(decibels: float) -> float:
        return 30 + 3.35 * (decibels + 20)

    def power_ratio(decibels: float) -> float:
        return 10 ** (decibels / 10)

    def voltage_ratio(decibels: float) -> float:
        return 10 ** (decibels / 20)

    figure.line((on_scale(-20), line_y), (on_scale(40), line_y), thickness=1.2)
    middle = figure.width / 2
    figure.text((middle, 9), "power ratio *P*_2/*P*_1 = 10^{dB/10}", size=7.8, bold=True)
    figure.text((middle, 89), "voltage ratio *V*_2/*V*_1 = 10^{dB/20}", size=7.8, bold=True)
    for decibels in range(-20, 41, 10):
        x = on_scale(decibels)
        power_label = f"{power_ratio(decibels):g}".replace("10000", "10^4")
        figure.text((x, 34), power_label, size=7.8)
        figure.text((x, 64), f"{voltage_ratio(decibels):.3g}", size=7.8)
        level = with_minus_sign(f"{decibels} dB")
        figure.labeled_box((x - 11, 41.5), level, size=(22, 9), text_size=7, thickness=0)

    # Doubling takes 3 dB of power or 6 dB of voltage.
    for decibels, line_end, label_y in ((3, 26, 23), (6, 72, 79)):
        x = on_scale(decibels)
        figure.line((x, line_y), (x, line_end), thickness=0.8, style="dotted")
        figure.dot((x, line_y), radius=1.9)
        figure.text((x, label_y), f"{decibels} dB: ×2", size=7.4)
    assert abs(power_ratio(3) - 2) < 0.005
    assert abs(power_ratio(3) - voltage_ratio(6)) < 1e-12


@picture()
def two_linear_equations(figure: Figure) -> None:
    """Two lines meet in one point, are parallel without a solution, or are the same line."""

    def line(x: float, slope: float, intercept: float) -> float:
        return slope * x + intercept

    def draw_panel(left: float, determinant: str, solutions: str) -> Axes:
        axes = Axes(
            figure,
            corner=(left, 14),
            size=(72, 54),
            x_range=(0, 4),
            y_range=(0, 4),
            x_ticks=(),
            y_ticks=(),
        )
        axes.title(determinant, size=8)
        figure.text((axes.center_x, 84), solutions, size=7.4, italic=True)
        return axes

    crossing = draw_panel(10, "*D* ≠ 0", "one solution")
    rising = partial(line, slope=0.8, intercept=0.6)
    falling = partial(line, slope=-0.7, intercept=3.4)
    crossing.curve(rising, thickness=1.2)
    crossing.curve(falling, thickness=1.2, style="dashed")
    solution_x = (3.4 - 0.6) / (0.8 + 0.7)
    solution_y = rising(solution_x)
    assert abs(solution_y - falling(solution_x)) < 1e-12
    crossing.dots([(solution_x, solution_y)], radius=2.5)
    crossing.text((solution_x, solution_y + 0.65), "(*x*, *y*)", size=7.8)

    parallel = draw_panel(96, "*D* = 0", "none: parallel")
    parallel.curve(partial(line, slope=0.6, intercept=0.5), thickness=1.2)
    parallel.curve(partial(line, slope=0.6, intercept=2.0), thickness=1.2, style="dashed")

    same = draw_panel(182, "*D* = 0", "infinitely many: same line")
    for _equation in range(2):
        same.curve(partial(line, slope=0.6, intercept=1.1), thickness=3)


@picture()
def completing_the_square(figure: Figure) -> None:
    """Left: x² + bx lacks the corner (b/2)². Right: both roots are equally far from −b/2."""
    x, half_b = 42, 14
    left, top = 18, 16
    right, bottom = left + x + half_b, top + x + half_b
    figure.rectangle((left, top), size=(x, x), fill="gray")
    figure.rectangle((left + x, top), size=(half_b, x), fill="hatched")
    figure.rectangle((left, top + x), size=(x, half_b), fill="hatched")
    figure.rectangle((left + x, top + x), size=(half_b, half_b), fill="white", style="dashed")
    figure.text((left + x / 2, top + x / 2 + 3), "*x*^2", size=9)
    figure.text((left + x / 2, top - 4), "*x*", size=8.5)
    figure.text((left + x + half_b / 2, top - 4), "*b*/2", size=8)
    figure.text((right + 5, top + x / 2 + 3), "area *b*/2 · *x*, twice", size=7.4, anchor="start")
    figure.arrow((right + 14, bottom - 4), (right - 4, bottom - 6), thickness=0.7, head_size=3.5)
    figure.text((right + 17, bottom - 1), "add (*b*/2)^2", size=7.4, anchor="start")

    def parabola(x: float) -> float:
        return x * x + 3 * x + 0.5

    middle = -3 / 2
    root_distance = sqrt(9 / 4 - 0.5)
    roots = (middle - root_distance, middle + root_distance)
    assert all(abs(parabola(root)) < 1e-12 for root in roots)
    axes = Axes(
        figure,
        corner=(170, 10),
        size=(84, 62),
        x_range=(-4.6, 1.6),
        y_range=(-3, 5),
        x_ticks=(),
        y_ticks=(),
    )
    axes.curve(parabola, thickness=1.3)
    axes.horizontal_line(0, thickness=0.6)
    axes.vertical_line(middle, style="dotted")
    axes.dots([(root, 0) for root in roots], radius=2.2)
    for root in reversed(roots):
        axes.arrow((middle, 1.0), (root, 1.0), thickness=0.7, both_ends=True, head_size=2.6)
    axes.text((middle, 2.4), "same distance", size=7.2, white_background=True)
    figure.text((axes.paper_x(middle), 82), "−*b*/2", size=8)
    figure.text((axes.paper_x(middle), 91), "middle of both roots", size=7.2, italic=True)
