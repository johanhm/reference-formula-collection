"""Measurement uncertainty: accuracy, Type A and B evaluation, combination and coverage."""

from math import exp, sqrt

import numpy as np
from scipy import stats

from drawing import WIDE, Anchor, Axes, Figure, Fill, Gray, Point, evenly_spaced, picture
from drawing.uncertainty import normal_density


@picture()
def accuracy_and_precision_targets(figure: Figure) -> None:
    """Shots can be close together yet away from the center, or centered yet widely spread."""
    rng = np.random.default_rng(41)
    pattern = rng.normal(0, 1, (9, 2))
    pattern = (pattern - pattern.mean(0)) / pattern.std(0)
    for target, (bias_x, bias_y, spread, label) in enumerate(
        (
            (0, 0, 3.0, "true\nand precise"),
            (11, -10, 3.0, "precise,\nbut biased"),
            (0, 0, 10.5, "true,\nbut scattered"),
            (9, 9, 9.0, "biased\nand scattered"),
        )
    ):
        center_x, center_y = 34 + 65 * target, 36
        rings: tuple[tuple[float, Fill], ...] = ((29, "white"), (20, "light-gray"), (11, "gray"))
        for radius, fill in rings:
            figure.circle((center_x, center_y), radius, fill=fill, thickness=0.7)
        figure.line((center_x - 4, center_y), (center_x + 4, center_y), thickness=0.6)
        figure.line((center_x, center_y - 4), (center_x, center_y + 4), thickness=0.6)
        shots = np.clip(np.roll(pattern, target, 0) * spread, -20, 20)
        for x, y in shots:
            figure.dot((center_x + bias_x + x, center_y + bias_y + y), radius=1.7)
        figure.text((center_x, 78), label)


@picture()
def repeated_readings_and_mean(figure: Figure) -> None:
    """The mean settles while single readings keep their scatter."""
    rng = np.random.default_rng(41)
    axes = Axes(
        figure,
        x_range=(0, 80),
        y_range=(9.9, 10.17),
        x_label="number of readings n",
        y_label="voltage [V]",
        y_ticks={9.9: "9.90", 10: "10.00", 10.1: "10.10"},
    )
    scatter = 0.04
    readings = rng.normal(0, scatter, 80)
    readings = 10 + (readings - readings.mean()) / readings.std(ddof=1) * scatter
    band = [(n, 2 * scatter / sqrt(n)) for n in evenly_spaced(4, 80, 90)]
    figure.polygon(
        [(axes.paper_x(n), axes.paper_y(10 + half_width)) for n, half_width in band]
        + [(axes.paper_x(n), axes.paper_y(10 - half_width)) for n, half_width in reversed(band)],
        fill=Gray("#dcdcdc"),
        thickness=0,
    )
    axes.dots(
        [(number + 1, value) for number, value in enumerate(readings)], radius=1.1, fill="white"
    )
    running_mean = np.cumsum(readings) / np.arange(1, 81)
    axes.polyline([(number + 1, running_mean[number]) for number in range(80)], thickness=1.3)
    axes.text(
        (79, 10.145),
        "circles: single readings with *s* = 0.04 V",
        anchor="end",
        white_background=True,
    )
    axes.text(
        (79, 10.113), "line: running mean, gray: ± 2*s*/√*n*", anchor="end", white_background=True
    )


def rectangular_shape(t: float) -> float:
    return 0.62 if abs(t) <= 1 else 0


def triangular_shape(t: float) -> float:
    return 1.24 * max(0, 1 - abs(t))


def certificate_shape(t: float) -> float:
    return 1.24 * 0.798 * exp(-((t / 0.5) ** 2) / 2)


@picture()
def limit_and_certificate_distributions(figure: Figure) -> None:
    """Rectangle, triangle and bell curve, each with its part inside one standard uncertainty."""
    cases = (
        (rectangular_shape, "only limits known", 1 / sqrt(3), "*a*/√3 = 0.58 *a*"),
        (triangular_shape, "middle more likely", 1 / sqrt(6), "*a*/√6 = 0.41 *a*"),
        (certificate_shape, "certificate, *k* = 2", 0.5, "*U*/2 = 0.50 *U*"),
    )
    for case, (shape, title, uncertainty, formula) in enumerate(cases):
        center_x, half_width, base_y, top = 45 + 86 * case, 32, 66, 38
        outline = [
            (center_x + half_width * t, base_y - top * shape(t))
            for t in evenly_spaced(-1.25, 1.25, 200)
        ]
        inside = [
            (center_x + half_width * t, base_y - top * shape(t))
            for t in evenly_spaced(-uncertainty, uncertainty, 60)
        ]
        figure.polygon(
            [(center_x - half_width * uncertainty, base_y)]
            + inside
            + [(center_x + half_width * uncertainty, base_y)],
            fill="gray",
            thickness=0,
        )
        if shape is rectangular_shape:  # exact corners instead of sampled ones
            outline = [
                (center_x - half_width * 1.25, base_y),
                (center_x - half_width, base_y),
                (center_x - half_width, base_y - top * 0.62),
                (center_x + half_width, base_y - top * 0.62),
                (center_x + half_width, base_y),
                (center_x + half_width * 1.25, base_y),
            ]
        figure.polyline(outline, thickness=1.2)
        figure.line((center_x - 41, base_y), (center_x + 41, base_y), thickness=0.5)
        for t, sign in ((-1, "−"), (1, "+")):
            x = center_x + half_width * t
            figure.line((x, base_y), (x, base_y + 3), thickness=0.7)
            figure.text((x, base_y + 11), sign + ("*a*" if case < 2 else "*U*"))
        figure.text((center_x, 10), title, bold=True)
        figure.text((center_x, base_y + 23), "*u* = " + formula)
    for x in (45, 131, 217):
        figure.text((x, 60), "± *u*", size=7.2)


@picture()
def uncertainties_adding_in_quadrature(figure: Figure) -> None:
    """Contributions of 3 and 4 give 5, 7 or 1, depending on their correlation."""
    unit = 11.5
    left, base_y = 22, 74
    figure.polygon(
        [(left, base_y), (left + 4 * unit, base_y), (left + 4 * unit, base_y - 3 * unit)],
        fill="light-gray",
        thickness=0,
    )
    figure.arrow((left, base_y), (left + 4 * unit, base_y), thickness=1.1)
    figure.arrow((left + 4 * unit, base_y), (left + 4 * unit, base_y - 3 * unit), thickness=1.1)
    figure.arrow((left, base_y), (left + 4 * unit, base_y - 3 * unit), thickness=1.6)
    figure.text((left + 2 * unit, base_y + 9), "4", size=8)
    figure.text((left + 4 * unit + 6, base_y - 1.5 * unit + 3), "3", size=8)
    figure.text((left + 2 * unit - 6, base_y - 1.5 * unit - 6), "*u*_c = 5", size=8, anchor="end")
    figure.path(f"M{left + 4 * unit - 5} {base_y}V{base_y - 5}H{left + 4 * unit}", thickness=0.6)
    figure.text((52, 12), "independent, ρ = 0", bold=True)
    left = 134
    figure.text((left, 12), "same direction, ρ = +1", anchor="start", bold=True)
    figure.arrow((left, 26), (left + 4 * unit, 26), thickness=1.1)
    figure.text((left + 2 * unit, 23), "4", size=8)
    figure.arrow((left + 4 * unit, 26), (left + 7 * unit, 26), thickness=1.1)
    figure.text((left + 5.5 * unit, 23), "3", size=8)
    figure.arrow((left, 34), (left + 7 * unit, 34), thickness=1.6)
    figure.text((left + 7.5 * unit, 37), "*u*_c = 7", size=8, anchor="start")
    figure.text((left, 54), "opposite, ρ = −1", anchor="start", bold=True)
    figure.arrow((left, 68), (left + 4 * unit, 68), thickness=1.1)
    figure.text((left + 2 * unit, 65), "4", size=8)
    figure.line((left + 4 * unit, 68), (left + 4 * unit, 76), thickness=0.5, style="dotted")
    figure.arrow((left + 4 * unit, 76), (left + unit, 76), thickness=1.1)
    figure.text((left + 4 * unit + 6, 79), "3", size=8)
    figure.line((left + unit, 76), (left + unit, 84), thickness=0.5, style="dotted")
    figure.arrow((left, 84), (left + unit, 84), thickness=1.6, head_size=4)
    figure.text((left + 7.5 * unit, 79), "*u*_c = 1", size=8, anchor="start")
    assert abs(sqrt(3**2 + 4**2) - 5) < 1e-12


@picture(size=WIDE)
def resistance_uncertainty_budget(figure: Figure) -> None:
    """A table of the four contributions to the uncertainty of a power, with their shares as bars."""
    voltage, resistance = 12.0, 10.0
    rows = [
        (
            "voltmeter, limits ± 0.03 V",
            "B, rectangle",
            "0.0173 V",
            0.03 / sqrt(3),
            2 * voltage / resistance,
            "2.40 W/V",
        ),
        (
            "scatter of 10 readings, *s* = 0.020 V",
            "A, mean",
            "0.0063 V",
            0.02 / sqrt(10),
            2 * voltage / resistance,
            "2.40 W/V",
        ),
        (
            "resistor certificate, *U* = 0.040 Ω, *k* = 2",
            "B, normal",
            "0.0200 Ω",
            0.04 / 2,
            -voltage * voltage / resistance**2,
            "−1.44 W/Ω",
        ),
        (
            "resistor warming, limits ± 0.005 Ω",
            "B, rectangle",
            "0.0029 Ω",
            0.005 / sqrt(3),
            -voltage * voltage / resistance**2,
            "−1.44 W/Ω",
        ),
    ]
    variance = sum(
        (uncertainty * sensitivity) ** 2 for _, _, _, uncertainty, sensitivity, _ in rows
    )
    combined = sqrt(variance)
    expanded = 2 * combined
    assert (
        abs(combined - 0.053) < 5e-4
        and abs(expanded - 0.106) < 5e-4
        and (abs(voltage * voltage / resistance - 14.4) < 1e-12)
    )
    columns = (6, 166, 222, 270, 322, 358)
    anchors: tuple[Anchor, ...] = ("start", "start", "start", "start", "middle", "start")
    for x, heading, anchor in zip(
        columns,
        (
            "source",
            "type, shape",
            "*u*_i",
            "*c*_i",
            "|*c*_i *u*_i| [W]",
            "share *w*_i of the variance",
        ),
        anchors,
    ):
        figure.text((x, 11), heading, anchor=anchor, bold=True)
    figure.line((4, 16), (535, 16), thickness=0.7)
    for number, (
        source,
        type_and_shape,
        uncertainty_text,
        uncertainty,
        sensitivity,
        sensitivity_text,
    ) in enumerate(rows):
        y = 29 + 15 * number
        share = (sensitivity * uncertainty) ** 2 / variance
        figure.text((columns[0], y), source, anchor="start")
        figure.text((columns[1], y), type_and_shape, anchor="start")
        figure.text((columns[2], y), uncertainty_text, anchor="start")
        figure.text((columns[3], y), sensitivity_text, anchor="start")
        figure.text((columns[4], y), f"{abs(sensitivity * uncertainty):.4f}")
        figure.rectangle(
            (columns[5], y - 7.5),
            size=(150 * share, 9),
            fill=("dark-gray", "light-gray", "gray", "white")[number],
            thickness=0.8,
        )
        figure.text(
            (columns[5] + 150 * share + 5, y),
            f"{100 * share:.0f}%" if share > 0.01 else f"{100 * share:.1f}%",
            anchor="start",
        )
    figure.line((4, 80), (535, 80), thickness=0.7)
    figure.text(
        (6, 94), "combined standard uncertainty (root of the sum of squares)", anchor="start"
    )
    figure.text((columns[4], 94), f"{combined:.4f}", bold=True)
    figure.text((358, 94), f"expanded: *U* = 2 *u*_c = {expanded:.2f} W", anchor="start")
    figure.text(
        (6, 107), "result:  *P* = (14.40 ± 0.11) W,  *k* = 2", size=8.5, anchor="start", bold=True
    )


def baseline_axes(
    figure: Figure,
    corner: Point,
    size: Point,
    x_range: Point,
    y_range: Point,
    labels: dict[float, str] | None = None,
) -> Axes:
    """Axes that show only a base line with tick labels, without grid and vertical axis."""
    # An Axes always draws both axis lines, so it draws them on a figure that is thrown away.
    axes = Axes(
        Figure(),
        corner=corner,
        size=size,
        x_range=x_range,
        y_range=y_range,
        x_ticks=(),
        y_ticks=(),
        grid=False,
    )
    axes.figure = figure
    for value, label in (labels or {}).items():
        x = axes.paper_x(value)
        figure.line((x, axes.bottom), (x, axes.bottom + 2), thickness=0.6)
        figure.text((x, axes.bottom + 7 + 2.2), label, size=7)
    figure.line((axes.left, axes.bottom), (axes.left + axes.width, axes.bottom), thickness=0.8)
    return axes


@picture()
def coverage_factor_under_bell_curve(figure: Figure) -> None:
    """The wider the interval of k standard uncertainties, the larger the share of values it covers."""
    labels: dict[float, str] = {
        -3: "*y* − 3*u*",
        -2: "−2*u*",
        -1: "−*u*",
        0: "*y*",
        1: "+*u*",
        2: "+2*u*",
        3: "*y* + 3*u*",
    }
    axes = baseline_axes(figure, (14, 6), (234, 44), (-3.6, 3.6), (0, 0.42), labels)
    areas: tuple[tuple[int, Fill], ...] = ((3, "light-gray"), (2, "gray"), (1, "dark-gray"))
    for factor, fill in areas:
        axes.fill_area(
            [(x, normal_density(x)) for x in evenly_spaced(-factor, factor, 80)], fill=fill
        )
    axes.curve(normal_density, thickness=1.2)
    for factor, y in ((1, 67), (2, 77), (3, 87)):
        percent = 100 * (2 * stats.norm.cdf(factor) - 1)
        figure.arrow(
            (axes.paper_x(-factor), y),
            (axes.paper_x(factor), y),
            thickness=0.7,
            both_ends=True,
            head_size=4,
        )
        figure.text(
            (axes.paper_x(0), y + 2.5),
            f"*k* = {factor}: {percent:.1f}%",
            size=7.2,
            white_background=True,
        )


@picture()
def student_factor_for_few_readings(figure: Figure) -> None:
    """With few readings the factor for 95% coverage is far above 2."""
    axes = Axes(
        figure,
        x_range=(1, 100),
        y_range=(0, 13),
        x_label="effective degrees of freedom ν",
        y_label="factor k (95%)",
        x_ticks={1: "1", 2: "2", 5: "5", 10: "10", 20: "20", 50: "50", 100: "100"},
        y_ticks=(0, 2, 5, 10),
        x_logarithmic=True,
    )

    def student_factor(freedom: float):
        return stats.t.ppf(0.975, freedom)

    axes.curve(student_factor)
    axes.horizontal_line(1.96, style="dashed")
    axes.dots([(freedom, student_factor(freedom)) for freedom in (1, 2, 4, 9)], radius=2)
    axes.text((1.13, 12.0), "2 readings: 12.7", anchor="start")
    axes.text((2.15, 5.3), "3 readings: 4.30", anchor="start")
    axes.text((4.35, 3.7), "5 readings: 2.78", anchor="start")
    axes.text((14, 3.2), "10 readings: 2.26", anchor="start")
    axes.text((95, 0.6), "many readings: 1.96 (dashed)", anchor="end")
    assert [round(student_factor(freedom), 2) for freedom in (1, 2, 4, 9)] == [
        12.71,
        4.30,
        2.78,
        2.26,
    ]
