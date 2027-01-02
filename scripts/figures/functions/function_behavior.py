"""How functions behave: shifts, inverses, symmetry, log axes, limits, slopes and areas."""

from collections.abc import Callable
from functools import partial
from math import cos, cosh, exp, log, pi, sin, sinh, sqrt

from drawing import Axes, Figure, LineStyle, evenly_spaced, picture

type Function = Callable[[float], float]


@picture()
def sinusoidal_function(figure: Figure) -> None:
    """The wave 1.5 sin(2x − 1) + 1 with its amplitude, period, phase shift and offset marked."""
    amplitude, angular_frequency, phase, offset = 1.5, 2, -1.0, 1
    period = 2 * pi / angular_frequency
    axes = Axes(
        figure,
        x_range=(0, 2 * pi),
        y_range=(-1, 3.2),
        x_label="*x*",
        y_label="*y*",
        x_ticks={0: "0", pi / 2: "π/2", pi: "π", 3 * pi / 2: "3π/2", 2 * pi: "2π"},
        y_ticks=range(-1, 4),
        zero_lines=True,
    )
    axes.curve(lambda x: amplitude * sin(angular_frequency * x + phase) + offset)
    axes.curve(sin, style="dotted", thickness=0.8)
    axes.horizontal_line(offset, style="dashed", thickness=0.6)

    phase_shift = -phase / angular_frequency
    first_peak = phase_shift + period / 4
    top = offset + amplitude
    axes.arrow(
        (first_peak, offset), (first_peak, top), thickness=0.8, both_ends=True, head_size=3.5
    )
    axes.text((first_peak + 0.1, offset + 0.55), "*A*", anchor="start", size=8.5)
    period_start, period_end = (first_peak, 2.75), (first_peak + period, 2.75)
    axes.arrow(period_start, period_end, thickness=0.8, both_ends=True, head_size=3.5)
    axes.text((first_peak + period / 2, 2.85), "period 2π/*ω*", size=7.5)
    axes.arrow((0, offset), (phase_shift, offset), thickness=1.1, head_size=3.5)
    axes.text((0.05, 1.35), "−*φ*/*ω*", anchor="start", size=7.5)
    axes.arrow((5.35, 0), (5.35, offset), thickness=0.8, both_ends=True, head_size=3)
    axes.text((5.45, 0.35), "*c*", anchor="start", size=8.5)
    axes.text((pi / 2, 0.35), "sin *x*", size=7.5)


@picture()
def shifting_scaling_mirroring(figure: Figure) -> None:
    """Five changes of one tent-shaped function. Dashed: the original, solid: the result."""

    def tent(x: float) -> float:
        if x <= 0 or x >= 3:
            return 0
        return 2 * x if x < 1 else 3 - x

    changes: list[tuple[str, str, Function]] = [
        ("*f*(*x* − 2)", "2 to the right", lambda x: tent(x - 2)),
        ("*f*(*x*) + 1", "1 up", lambda x: tent(x) + 1),
        ("1.6 *f*(*x*)", "higher", lambda x: 1.6 * tent(x)),
        ("*f*(2*x*)", "half as wide", lambda x: tent(2 * x)),
        ("*f*(−*x*)", "mirrored", lambda x: tent(-x)),
    ]
    for index, (formula, effect, changed) in enumerate(changes):
        is_mirrored = effect == "mirrored"
        axes = Axes(
            figure,
            corner=(6 + 51.5 * index, 8),
            size=(44, 52),
            x_range=(-3.4, 3.4) if is_mirrored else (-0.4, 5.4),
            y_range=(-0.2, 3.6),
            x_ticks=(),
            y_ticks=(),
        )
        axes.horizontal_line(0, thickness=0.5)
        if is_mirrored:
            axes.vertical_line(0, thickness=0.5)
        axes.curve(tent, style="dashed", thickness=0.8, steps=400)
        axes.curve(changed, thickness=1.4, steps=400)
        figure.text((axes.center_x, 72), formula, size=8)
        figure.text((axes.center_x, 85), effect, size=7.2, italic=True)


@picture()
def inverse_function(figure: Figure) -> None:
    """Two functions and their inverses, mirrored in the dotted line y = x."""

    def draw_pair(
        axes: Axes, function: Function, inverse: Function, *, inverse_from: float
    ) -> None:
        axes.curve(lambda x: x, style="dotted", thickness=0.7)
        axes.curve(function, thickness=1.4)
        axes.curve(inverse, from_x=inverse_from, thickness=1.4, style="dashed")

    def draw_mirrored_points(axes: Axes, x: float, y: float) -> None:
        axes.line((x, y), (y, x), thickness=0.6, style="dashed")
        axes.dots([(x, y), (y, x)], radius=2)

    left_panel = Axes(
        figure,
        corner=(24, 6),
        size=(100, 72),
        x_range=(0, 3),
        y_range=(0, 3),
        x_ticks=range(4),
        y_ticks=range(4),
    )
    draw_pair(left_panel, lambda x: x * x, sqrt, inverse_from=0.0001)
    left_panel.text((1.45, 2.65), "*x*^2", anchor="end", size=8.5)
    left_panel.text((2.4, 1.15), "√*x*", anchor="start", size=8.5)
    draw_mirrored_points(left_panel, 1.5, 1.5**2)

    right_panel = Axes(
        figure,
        corner=(152, 6),
        size=(100, 72),
        x_range=(-2, 3),
        y_range=(-2, 3),
        x_ticks=range(-2, 4),
        y_ticks=range(-2, 4),
        zero_lines=True,
    )
    draw_pair(right_panel, exp, log, inverse_from=0.05)
    right_panel.text((0.75, 2.65), "*e*^x", anchor="end", size=8.5)
    right_panel.text((1.9, 0.15), "ln *x*", anchor="start", size=8.5)
    draw_mirrored_points(right_panel, 0.8, exp(0.8))


@picture()
def even_and_odd_functions(figure: Figure) -> None:
    """Cosine is mirrored in the y axis, sine turned about 0, and e^x is split into both parts."""
    examples: list[tuple[str, str, Function]] = [
        ("even: cos *x*", "mirror line", cos),
        ("odd: sin *x*", "half-turn about 0", sin),
    ]
    for index, (name, symmetry, function) in enumerate(examples):
        axes = Axes(
            figure,
            corner=(6 + 80 * index, 14),
            size=(72, 52),
            x_range=(-4, 4),
            y_range=(-1.3, 1.3),
            x_ticks=(),
            y_ticks=(),
        )
        axes.vertical_line(0, thickness=0.5)
        axes.horizontal_line(0, thickness=0.5)
        axes.curve(function)
        axes.dots([(1, function(1)), (-1, function(-1))], radius=2)
        axes.line((-1, function(-1)), (1, function(1)), thickness=0.7, style="dashed")
        axes.title(name, size=7.8, bold=True)
        figure.text((axes.center_x, 78), symmetry, size=7.2, italic=True)

    split = Axes(
        figure,
        corner=(170, 14),
        size=(84, 52),
        x_range=(-2, 2),
        y_range=(-3.7, 4),
        x_ticks=(),
        y_ticks=(),
    )
    split.vertical_line(0, thickness=0.5)
    split.horizontal_line(0, thickness=0.5)
    split.curve(exp, thickness=1.4)
    split.curve(cosh, style="dashed")
    split.curve(sinh, style="dotted")
    split.title("*e*^x = cosh *x* + sinh *x*", size=7.8, bold=True)
    split.text((-1.0, 2.3), "even", anchor="start", size=7.2)
    split.text((-0.85, -2.6), "odd", anchor="start", size=7.2)
    figure.text((split.center_x, 78), "any function = even + odd part", size=7.2, italic=True)


@picture()
def straight_lines_on_log_axes(figure: Figure) -> None:
    """Power laws are straight on two log axes, exponentials when only the y axis is logarithmic."""
    powers_of_ten = {1: "1", 100: "10^2", 1e4: "10^4"}

    double_log = Axes(
        figure,
        corner=(28, 14),
        size=(94, 56),
        x_range=(1, 100),
        y_range=(1, 1e4),
        x_label="*x* (log)",
        x_ticks=(1, 10, 100),
        y_ticks=powers_of_ten,
        x_logarithmic=True,
        y_logarithmic=True,
    )
    double_log.title("power law: slope = exponent", bold=True)

    def power(x: float, exponent: float) -> float:
        return x**exponent

    exponents: dict[float, LineStyle] = {2: "solid", 1: "dashed", 0.5: "dotted"}
    for exponent, style in exponents.items():
        double_log.curve(partial(power, exponent=exponent), style=style)
    double_log.text((14, 900), "*x*^2", anchor="end", size=8)
    double_log.text((28, 11), "*x*", anchor="start", size=8)
    double_log.text((30, 2.2), "√*x*", anchor="start", size=8)

    single_log = Axes(
        figure,
        corner=(158, 14),
        size=(94, 56),
        x_range=(0, 10),
        y_range=(1, 1e4),
        x_label="*x* (linear)",
        x_ticks=(0, 5, 10),
        y_ticks=powers_of_ten,
        y_logarithmic=True,
    )
    single_log.title("exponential: slope = rate", bold=True)
    single_log.curve(lambda x: exp(0.9 * x))
    single_log.curve(lambda x: exp(0.4 * x), style="dashed")
    single_log.curve(lambda x: 1 + 2 * x * x, style="dotted", thickness=0.8)
    single_log.text((6.6, 1400), "*e*^{0.9x}", anchor="end", size=8)
    single_log.text((7.2, 3), "*e*^{0.4x}", anchor="start", size=8)
    single_log.text((7.6, 250), "1 + 2*x*^2", anchor="start", size=7)


@picture()
def hole_jump_and_pole(figure: Figure) -> None:
    """Three ways to be discontinuous at x = a. The filled dot is the value at a itself."""
    a = 2

    def draw_panel(left: float, name: str, meaning: str) -> Axes:
        axes = Axes(
            figure,
            corner=(left, 14),
            size=(74, 52),
            x_range=(0, 4),
            y_range=(0, 4),
            x_ticks=(),
            y_ticks=(),
        )
        axes.title(name, size=7.8, bold=True)
        figure.text((axes.center_x, 87), meaning, size=7.2, italic=True)
        figure.text((axes.paper_x(a), 76), "*a*", size=8)
        axes.vertical_line(a, style="dotted", thickness=0.6)
        return axes

    hole = draw_panel(8, "hole", "limit exists")
    hole.curve(lambda x: 0.5 * x + 1.2)
    hole.dots([(a, 2.2)], radius=2.5, fill="white")
    hole.dots([(a, 0.8)], radius=2.3)
    hole.horizontal_line(2.2, to_x=1.9, style="dashed", thickness=0.5)
    hole.text((0.1, 2.45), "*L*", anchor="start", size=8)
    hole.text((2.2, 0.7), "*f*(*a*)", anchor="start", size=8)

    jump = draw_panel(94, "jump", "left and right limit differ")
    jump.curve(lambda x: 0.4 * x + 0.5, to_x=a)
    jump.curve(lambda x: 0.3 * x + 2.2, from_x=a)
    jump.dots([(a, 1.3)], radius=2.5, fill="white")
    jump.dots([(a, 2.8)], radius=2.3)

    pole = draw_panel(180, "pole", "no finite limit")
    pole.curve(lambda x: 0.35 / abs(x - a) + 0.3, to_x=1.95)
    pole.curve(lambda x: 0.35 / abs(x - a) + 0.3, from_x=2.05)


@picture()
def derivative_as_tangent_slope(figure: Figure) -> None:
    """Left: secants turn into the tangent as h shrinks. Right: f' is zero at each peak or valley."""

    def parabola(x: float) -> float:
        return 0.5 * x * x

    def line_through_contact(x: float, slope: float) -> float:
        return parabola(1) + slope * (x - 1)

    left_panel = Axes(
        figure,
        corner=(20, 8),
        size=(118, 66),
        x_range=(0, 3.2),
        y_range=(0, 5),
        x_ticks=(),
        y_ticks=(),
    )
    left_panel.curve(parabola, thickness=1.4)
    steps: dict[float, LineStyle] = {1.9: "dotted", 1.1: "dashed"}
    for h, style in steps.items():
        secant_slope = (parabola(1 + h) - parabola(1)) / h
        secant = [(x, line_through_contact(x, secant_slope)) for x in (0.3, 3.2)]
        left_panel.polyline(secant, thickness=0.8, style=style)
        left_panel.dots([(1 + h, parabola(1 + h))], radius=1.8, fill="white")
    tangent = [(x, line_through_contact(x, slope=1)) for x in (0.35, 3.2)]
    left_panel.polyline(tangent, thickness=1.1)
    left_panel.dots([(1, parabola(1))], radius=2.4)
    left_panel.text((2.75, 1.65), "tangent", anchor="start", size=7.2)
    left_panel.text((1.55, 3.2), "secants\nfor *h* → 0", anchor="end", size=7.2)

    # The step h is measured below the axes.
    contact_x, secant_x = left_panel.paper_x(1), left_panel.paper_x(2.1)
    figure.arrow((contact_x, 80), (secant_x, 80), thickness=0.7, both_ends=True, head_size=3)
    figure.line((contact_x, 74), (contact_x, 83), thickness=0.5)
    secant_y = left_panel.paper_y(parabola(2.1))
    figure.line((secant_x, secant_y), (secant_x, 83), thickness=0.5, style="dotted")
    figure.text((left_panel.paper_x(1.55), 89), "*h*", size=8)
    left_panel.text((0.93, 0.85), "*x*", anchor="end", size=8)

    def cubic(x: float) -> float:
        return x**3 - 1.8 * x

    def cubic_slope(x: float) -> float:
        return 3 * x * x - 1.8

    function_panel = Axes(
        figure,
        corner=(164, 8),
        size=(88, 28),
        x_range=(-2, 2),
        y_range=(-3, 3),
        x_ticks=(),
        y_ticks=(),
    )
    function_panel.curve(cubic)
    function_panel.horizontal_line(0, thickness=0.5)
    function_panel.text((-1.95, 1.7), "*f*", anchor="start", size=8.5)

    slope_panel = Axes(
        figure,
        corner=(164, 46),
        size=(88, 28),
        x_range=(-2, 2),
        y_range=(-2.5, 4),
        x_ticks=(),
        y_ticks=(),
    )
    slope_panel.curve(cubic_slope)
    slope_panel.horizontal_line(0, thickness=0.5)
    slope_panel.text((-0.55, 2.1), "*f* ′", size=8.5)

    for turning_x in (-sqrt(0.6), sqrt(0.6)):
        assert abs(cubic_slope(turning_x)) < 1e-12
        on_function = function_panel.paper_point(turning_x, cubic(turning_x))
        on_slope = slope_panel.paper_point(turning_x, 0)
        figure.line(on_function, on_slope, thickness=0.6, style="dashed")
        function_panel.dots([(turning_x, cubic(turning_x))], radius=1.8)
        slope_panel.dots([(turning_x, 0)], radius=1.8)
    note = "*f* ′ = 0 at each peak or valley"
    figure.text((slope_panel.center_x, 87), note, size=7.2, italic=True)


@picture()
def integral_as_signed_area(figure: Figure) -> None:
    """The gray area minus the hatched area on the left is the rise of F from a to b on the right."""
    a, b = 0.4, 4.6

    def wave(x: float) -> float:
        return 1.6 * sin(1.25 * x) + 0.35

    def antiderivative(x: float) -> float:
        return -1.6 / 1.25 * (cos(1.25 * x) - 1) + 0.35 * x

    left_panel = Axes(
        figure,
        corner=(20, 8),
        size=(118, 66),
        x_range=(0, 5),
        y_range=(-1.6, 2.3),
        x_ticks=(),
        y_ticks=(),
    )
    samples = evenly_spaced(a, b, 200)
    left_panel.fill_area([(x, max(wave(x), 0)) for x in samples], fill="gray")
    left_panel.fill_area([(x, min(wave(x), 0)) for x in samples], fill="hatched")
    left_panel.curve(wave, thickness=1.3)
    left_panel.horizontal_line(0, thickness=0.6)
    left_panel.text((1.4, 0.7), "+", size=12)
    left_panel.text((3.75, -0.72), "−", size=12, white_background=True)
    for limit, name in ((a, "*a*"), (b, "*b*")):
        figure.text((left_panel.paper_x(limit), 84), name, size=8)
    for limit in (a, b):
        limit_x, zero_y = left_panel.paper_point(limit, 0)
        figure.line((limit_x, zero_y), (limit_x, 76), thickness=0.5, style="dotted")
    left_panel.text((2.6, 1.75), "*f*(*x*)", anchor="start", size=8.5)

    right_panel = Axes(
        figure,
        corner=(164, 8),
        size=(88, 66),
        x_range=(0, 5),
        y_range=(0, 4),
        x_ticks=(),
        y_ticks=(),
    )
    right_panel.curve(antiderivative)
    start_value, end_value = antiderivative(a), antiderivative(b)
    right_panel.dots([(a, start_value), (b, end_value)], radius=2.2)
    right_panel.horizontal_line(start_value, from_x=a, style="dashed", thickness=0.5)
    right_panel.horizontal_line(end_value, from_x=b, style="dashed", thickness=0.5)
    right_panel.arrow((4.85, start_value), (4.85, end_value), both_ends=True, head_size=3.5)
    right_panel.text((4.7, 1.35), "integral =\n*F*(*b*) − *F*(*a*)", anchor="end", size=7.2)
    right_panel.text((1.3, 2.7), "*F*(*x*)", anchor="end", size=8.5)
    for limit, name in ((a, "*a*"), (b, "*b*")):
        figure.text((right_panel.paper_x(limit), 84), name, size=8)

    strips = 4000
    strip_width = (b - a) / strips
    area = sum(wave(a + (strip + 0.5) * strip_width) for strip in range(strips)) * strip_width
    assert abs(area - (end_value - start_value)) < 1e-5
