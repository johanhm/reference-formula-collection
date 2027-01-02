"""Designed experiments and line fits with their uncertainty."""

from collections.abc import Callable
from math import cos, pi, sin, sqrt

import numpy as np
from numpy.typing import NDArray
from scipy import stats

from drawing import WIDE, Axes, Figure, Fill, Gray, LineStyle, Point, evenly_spaced, picture
from drawing.uncertainty import error_bar

type Run = tuple[int, int, int]  # levels of A, B and C, each -1 or +1

# the eight runs of a two-level experiment with three factors
RUNS: tuple[Run, ...] = tuple((a, b, c) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1))


def run_yield(a: int, b: int, c: int) -> float:
    return 70 + 6 * a + 3 * b + 1 * c + 4 * a * b


def mean_yield(keep: Callable[[Run], bool]):
    return float(np.mean([run_yield(*run) for run in RUNS if keep(run)]))


def low_and_high_yield(contrast: Callable[[Run], int]):
    """Mean yield of the runs where the contrast is negative, and where it is positive."""
    return mean_yield(lambda run: contrast(run) < 0), mean_yield(lambda run: contrast(run) > 0)


def effect(contrast: Callable[[Run], int]):
    low, high = low_and_high_yield(contrast)
    return high - low


def mean_yield_at(a: int, b: int):
    return mean_yield(lambda run: run[0] == a and run[1] == b)


@picture(size=WIDE)
def two_level_factorial_cube(figure: Figure) -> None:
    """Eight yields on the corners of a cube, the main effects and the interaction of A and B."""
    effects = (
        effect(lambda run: run[0]),
        effect(lambda run: run[1]),
        effect(lambda run: run[2]),
        effect(lambda run: run[0] * run[1]),
    )
    assert effects == (12, 6, 2, 8)
    origin_x, origin_y, side, depth_x, depth_y = 66, 92, 62, 34, 24

    def corner(a: int, b: int, c: int) -> Point:
        return (
            origin_x + (a + 1) / 2 * side + (c + 1) / 2 * depth_x,
            origin_y - (b + 1) / 2 * side * 0.84 - (c + 1) / 2 * depth_y,
        )

    for run in RUNS:
        for factor in range(3):
            if run[factor] < 0:
                raised = list(run)
                raised[factor] = 1
                hidden = run[0] < 0 and run[1] < 0 and run[2] > 0 or tuple(raised) == (-1, -1, 1)
                figure.line(
                    corner(*run),
                    corner(*raised),
                    thickness=0.8,
                    style="dashed" if hidden else "solid",
                )
    for a, b, c in RUNS:
        figure.labeled_circle(
            corner(a, b, c),
            f"{run_yield(a, b, c):.0f}",
            radius=8.5,
            fill="white" if c < 0 else "light-gray",
            text_size=7.3,
            thickness=0.8,
        )
    figure.text((origin_x + side / 2, origin_y + 12), "A temperature")
    figure.text((origin_x - 13, origin_y - 26), "B pressure", rotation=-90)
    figure.text((origin_x + side + 28, origin_y - 6), "C time", anchor="start")
    figure.text((4, 12), "yield [%] of\n2^3 = 8 runs", anchor="start", bold=True)
    main_axes = Axes(
        figure,
        corner=(220, 20),
        size=(122, 62),
        x_range=(0, 6),
        y_range=(60, 80),
        y_label="mean yield [%]",
        x_ticks=(),
        y_ticks=(60, 70, 80),
    )
    factors: tuple[tuple[str, Callable[[Run], int]], ...] = (
        ("A", lambda run: run[0]),
        ("B", lambda run: run[1]),
        ("C", lambda run: run[2]),
    )
    for number, (name, level) in enumerate(factors):
        low, high = low_and_high_yield(level)
        x = 0.4 + 2 * number
        main_axes.polyline([(x, low), (x + 1.2, high)], thickness=1.3)
        main_axes.dots([(x, low), (x + 1.2, high)], radius=2)
        figure.text((main_axes.paper_x(x), 91), "−")
        figure.text((main_axes.paper_x(x + 1.2), 91), "+")
        figure.text((main_axes.paper_x(x + 0.6), 102), f"{name}: {high - low:+.0f}")
    figure.text((281, 10), "main effects", bold=True)
    interaction_axes = Axes(
        figure,
        corner=(400, 20),
        size=(104, 62),
        x_range=(-1.3, 1.3),
        y_range=(60, 86),
        y_label="mean yield [%]",
        x_ticks={-1: "A low", 1: "A high"},
        y_ticks=(60, 70, 80),
    )
    lines: tuple[tuple[int, LineStyle], ...] = ((-1, "dashed"), (1, "solid"))
    for b, style in lines:
        points = [(a, mean_yield_at(a, b)) for a in (-1, 1)]
        interaction_axes.polyline(points, thickness=1.3, style=style)
        interaction_axes.dots(points, radius=2, fill="black" if b > 0 else "white")
    interaction_axes.text((-0.2, 78), "B high", size=7.5, anchor="end")
    interaction_axes.text((0.15, 64), "B low", size=7.5, anchor="start")
    figure.text((452, 10), "interaction A × B: lines not parallel", bold=True)
    figure.text((452, 102), "A gives +20 at high B, only +4 at low B")
    assert mean_yield_at(1, 1) - mean_yield_at(-1, 1) == 20
    assert mean_yield_at(1, -1) - mean_yield_at(-1, -1) == 4


@picture()
def randomized_blocks_against_drift(figure: Figure) -> None:
    """Each day holds all four treatments in random order, so day effects cancel."""

    treatment_fills: dict[str, Fill] = {"A": "white", "B": "gray", "C": "white", "D": "dark-gray"}
    for day, order in enumerate(("CADB", "BDAC", "DBCA")):
        y = 24 + 17 * day
        figure.text((38, y + 9.5), ("Monday", "Tuesday", "Wednesday")[day], anchor="end")
        figure.rectangle((44, y - 1), size=(136, 15), fill="light-gray", thickness=0.6)
        for place, treatment in enumerate(order):
            figure.labeled_box(
                (48 + 33 * place, y + 1),
                treatment,
                size=(29, 11),
                fill=treatment_fills[treatment],
                thickness=0.8,
            )
    figure.arrow((48, 17), (178, 17), thickness=0.7, head_size=4)
    figure.text((112, 12), "random order within the day")
    figure.text((188, 34), "A, B, C, D:", anchor="start", bold=True)
    figure.text((188, 44), "four treatments", anchor="start")
    figure.text((188, 58), "one row:", anchor="start", bold=True)
    figure.text((188, 68), "a block, here", anchor="start")
    figure.text((188, 77), "one day", anchor="start")
    figure.text((112, 87), "each treatment once per day: day effects cancel", italic=True)


@picture()
def anova_between_and_within_groups(figure: Figure) -> None:
    """The same group means differ clearly with small scatter and could be chance with large scatter."""
    rng = np.random.default_rng(41)
    group_means = (10, 11.2, 12.1)
    pattern = rng.normal(0, 1, (3, 8))
    pattern = (pattern - pattern.mean(1, keepdims=True)) / pattern.std(1, ddof=1, keepdims=True)
    for panel, scatter in enumerate((0.35, 1.6)):
        axes = Axes(
            figure,
            corner=(30 + 122 * panel, 16),
            size=(98, 54),
            x_range=(0.4, 3.6),
            y_range=(6.5, 15.5),
            y_label="response" if panel == 0 else "",
            x_ticks={1: "A", 2: "B", 3: "C"},
            y_ticks=(),
            grid=False,
        )
        values = np.array(group_means)[:, None] + scatter * pattern
        ratio = 8 * values.mean(1).var(ddof=1) / values.var(1, ddof=1).mean()
        probability = float(stats.f.sf(float(ratio), 2, 21))
        for group in range(3):
            axes.dots(
                [
                    (group + 1 + (place - 3.5) * 0.06, value)
                    for place, value in enumerate(values[group])
                ],
                radius=1.4,
                fill="white",
            )
            axes.horizontal_line(
                values[group].mean(), thickness=1.6, from_x=group + 0.68, to_x=group + 1.32
            )
        figure.text((79 + 122 * panel, 11), ("small scatter", "large scatter")[panel], bold=True)
        figure.text(
            (79 + 122 * panel, 89),
            f"*F* = {ratio:.0f}: clear difference"
            if panel == 0
            else f"*F* = {ratio:.1f}: could be chance ({100 * probability:.0f}%)",
        )


@picture()
def response_surface_contours(figure: Figure) -> None:
    """Contour lines of a fitted second-order model, its design points and the calculated optimum."""
    axes = Axes(
        figure,
        corner=(30, 6),
        size=(116, 66),
        x_range=(-1.75, 1.75),
        y_range=(-1.75, 1.75),
        x_label="x_1 (coded)",
        y_label="x_2",
        x_ticks=(-1, 0, 1),
        y_ticks=(-1, 0, 1),
        grid=False,
    )
    constant, linear_1, linear_2, square_1, square_2, mixed = 80, 2.2, 1.6, -3, -4, 1.8

    def response(x: float, y: float):
        return (
            constant
            + linear_1 * x
            + linear_2 * y
            + square_1 * x * x
            + square_2 * y * y
            + mixed * x * y
        )

    hessian = np.array([[2 * square_1, mixed], [mixed, 2 * square_2]])
    optimum = np.linalg.solve(hessian, [-linear_1, -linear_2])
    eigenvalues, eigenvectors = np.linalg.eigh(-hessian / 2)
    for drop in (0.5, 2, 5, 9, 14):
        ellipse = [
            optimum
            + eigenvectors @ (np.sqrt(drop / eigenvalues) * np.array([cos(angle), sin(angle)]))
            for angle in evenly_spaced(0, 2 * pi, 120)
        ]
        visible = list[Point]()
        for x, y in ellipse + [ellipse[0]]:
            if abs(x) <= 1.75 and abs(y) <= 1.75:
                visible.append((axes.paper_x(x), axes.paper_y(y)))
            else:
                if len(visible) > 1:
                    figure.polyline(visible, thickness=0.6)
                visible = list[Point]()
        if len(visible) > 1:
            figure.polyline(visible, thickness=0.6)
    axial = sqrt(2)
    axes.dots([(x, y) for x in (-1, 1) for y in (-1, 1)], radius=2.3)
    axes.dots([(axial, 0), (-axial, 0), (0, axial), (0, -axial)], radius=2.3, fill="white")
    figure.circle((axes.paper_x(0), axes.paper_y(0)), 2.4, fill="dark-gray", thickness=0.8)
    figure.line(
        (axes.paper_x(optimum[0]) - 3, axes.paper_y(optimum[1]) - 3),
        (axes.paper_x(optimum[0]) + 3, axes.paper_y(optimum[1]) + 3),
        thickness=1.3,
    )
    figure.line(
        (axes.paper_x(optimum[0]) - 3, axes.paper_y(optimum[1]) + 3),
        (axes.paper_x(optimum[0]) + 3, axes.paper_y(optimum[1]) - 3),
        thickness=1.3,
    )
    legend: tuple[tuple[float, Fill, str], ...] = (
        (16, "black", "4 corner points"),
        (30, "white", "4 axial points, curvature"),
        (44, "dark-gray", "center, repeated 3–5 times"),
    )
    for y, fill, label in legend:
        figure.circle((160, y), 2.4, fill=fill, thickness=0.8)
        figure.text((167, y + 2.5), label, size=7.3, anchor="start")
    figure.line((157, 55), (163, 61), thickness=1.3)
    figure.line((157, 61), (163, 55), thickness=1.3)
    figure.text(
        (167, 60.5), f"calculated optimum: {response(*optimum):.1f}", size=7.3, anchor="start"
    )
    figure.text((157, 77), "thin lines: constant response", size=7.3, anchor="start", italic=True)


@picture()
def line_fit_confidence_and_prediction(figure: Figure) -> None:
    """A fitted line with the narrow band of the line and the wider band for new points."""
    rng = np.random.default_rng(41)
    axes = Axes(
        figure,
        x_range=(0, 12),
        y_range=(0, 16),
        x_label="x",
        y_label="y",
        x_ticks=(0, 2, 4, 6, 8, 10, 12),
        y_ticks=(0, 5, 10, 15),
    )
    xs = np.array([2, 3, 4, 4.5, 5.5, 6, 7, 8, 8.5, 9.0])
    ys = 2 + 1.0 * xs + rng.normal(0, 0.9, 10)
    slope, intercept = np.polyfit(xs, ys, 1)
    scatter = sqrt(((ys - intercept - slope * xs) ** 2).sum() / 8)
    x_spread = ((xs - xs.mean()) ** 2).sum()
    student_factor = stats.t.ppf(0.975, 8)

    def line_half_width(x: float):
        return student_factor * scatter * sqrt(1 / 10 + (x - xs.mean()) ** 2 / x_spread)

    def point_half_width(x: float):
        return student_factor * scatter * sqrt(1 + 1 / 10 + (x - xs.mean()) ** 2 / x_spread)

    def fit(x: float):
        return intercept + slope * x

    figure.polygon(
        [
            (axes.paper_x(x), axes.paper_y(min(16, fit(x) + line_half_width(x))))
            for x in evenly_spaced(0, 12, 60)
        ]
        + [
            (axes.paper_x(x), axes.paper_y(max(0, fit(x) - line_half_width(x))))
            for x in evenly_spaced(12, 0, 60)
        ],
        fill=Gray("#dadada"),
        thickness=0,
    )
    axes.curve(fit)
    axes.curve(lambda x: fit(x) + point_half_width(x), thickness=0.8, style="dashed")
    axes.curve(lambda x: fit(x) - point_half_width(x), thickness=0.8, style="dashed")
    axes.dots(list(zip(xs, ys)), radius=1.9)
    for x, y in zip(xs, ys):
        axes.line((x, y), (x, fit(x)), thickness=0.6)
    slope_uncertainty = scatter / sqrt(x_spread)
    axes.text((11.8, 1.1), "dashed: 95% of new single points", size=7.2, anchor="end")
    axes.text((11.8, 3.0), "gray: 95% band of the line", size=7.2, anchor="end")
    axes.text(
        (0.25, 13.9),
        f"slope {slope:.2f} ± {student_factor * slope_uncertainty:.2f} (95%)",
        size=7.5,
        anchor="start",
        bold=True,
    )


@picture()
def residual_patterns(figure: Figure) -> None:
    """Residuals without pattern are fine, while a curve, a funnel or a step point to a fault in the model."""
    rng = np.random.default_rng(592)
    positions = np.linspace(0.04, 0.96, 26)
    noise = rng.normal(0, 1, 26)
    noise = np.clip(noise, -1.9, 1.9)
    for panel, (title, advice, residuals) in enumerate(
        (
            ("no pattern", "model is fine", 0.95 * noise),
            ("curve", "term missing", 2.2 * (4 * (positions - 0.5) ** 2) - 0.9 + 0.38 * noise),
            ("funnel", "use weights", noise * (0.2 + 1.3 * positions)),
            (
                "steps in time",
                "hidden change",
                np.where(positions < 0.5, -0.95, 0.95) + 0.4 * noise,
            ),
        )
    ):
        left = 8 + 63.5 * panel
        figure.rectangle((left, 14), size=(56, 54), fill="white", thickness=0.7)
        figure.line((left, 41), (left + 56, 41), thickness=0.6, style="dashed")
        for x, value in zip(positions, residuals):
            figure.dot((left + 56 * x, 41 - 12 * max(-2.1, min(2.1, value))), radius=1.4)
        figure.text((left + 28, 10), title, bold=True)
        figure.text((left + 28, 78), advice)
    figure.text(
        (131, 90), "horizontal: fitted value or time, vertical: residual", size=7.2, italic=True
    )


@picture()
def weighted_line_fit(figure: Figure) -> None:
    """Weighting by the uncertainty keeps the line on the precise points."""
    axes = Axes(
        figure,
        x_range=(0, 10),
        y_range=(0, 13),
        x_label="x",
        y_label="y",
        x_ticks=(0, 2, 4, 6, 8, 10),
        y_ticks=(0, 5, 10),
    )
    xs = np.array([1, 2, 3, 4, 6, 8, 9.0])
    uncertainties = np.array([0.35, 0.4, 0.5, 0.6, 1.4, 2.0, 2.4])
    ys = 1.5 + 0.9 * xs + np.array([0.2, -0.3, 0.2, 0.1, -1.4, -3.0, -3.8])

    def fit_line(weights: NDArray[np.float64]):
        design = np.column_stack([np.ones_like(xs), xs])
        weight_matrix = np.diag(weights)
        return np.linalg.solve(design.T @ weight_matrix @ design, design.T @ weight_matrix @ ys)

    weighted, unweighted = fit_line(1 / uncertainties**2), fit_line(np.ones(7))
    axes.curve(lambda x: weighted[0] + weighted[1] * x)
    axes.curve(lambda x: unweighted[0] + unweighted[1] * x, style="dashed")
    for x, y, uncertainty in zip(xs, ys, uncertainties):
        error_bar(
            figure,
            axes.paper_x(x),
            from_y=axes.paper_y(y + uncertainty),
            to_y=axes.paper_y(y - uncertainty),
        )
    axes.text((0.3, 11.2), "weighted fit (solid): follows the precise points", anchor="start")
    axes.text((9.8, 1.0), "equal weights (dashed): pulled down", anchor="end")
