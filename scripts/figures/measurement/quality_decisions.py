"""Traceability, reporting, gauge studies, acceptance decisions and process control."""

from math import sqrt

import numpy as np
from scipy import stats

from drawing import Axes, Figure, LineStyle, Point, evenly_spaced, picture
from drawing.uncertainty import normal_density


@picture()
def traceability_chain(figure: Figure) -> None:
    """Each step down from the SI unit to the multimeter in use adds uncertainty."""
    steps = (
        ("SI unit", "defined"),
        ("national institute", "10^{−8}"),
        ("calibration laboratory", "10^{−6}"),
        ("reference instrument", "10^{−5}"),
        ("multimeter in use", "10^{−3}"),
    )
    for number, (level, uncertainty) in enumerate(steps):
        y, width = 6 + 16.6 * number, 74 + 20 * number
        figure.labeled_box(
            (96 - width / 2, y),
            level,
            size=(width, 12),
            fill=("dark-gray", "gray", "light-gray", "white", "white")[number],
            text_size=7.2,
        )
        if number:
            figure.arrow((96, y - 4.6), (96, y), thickness=0.8, head_size=3.6)
        figure.text((212, y + 8.6), uncertainty)
    figure.line((182, 20.5), (242, 20.5), thickness=0.5)


@picture()
def rounding_to_the_uncertainty(figure: Figure) -> None:
    """The uncertainty is rounded to two digits, the result to the same place, and exact halves go to even."""
    result = 14.4037

    def paper_x(value: float):
        return 24 + (value - 14.24) / 0.32 * 214

    figure.line((paper_x(14.24), 40), (paper_x(14.56), 40))
    for hundredth in range(25, 56):
        value = 14 + hundredth / 100
        labelled = hundredth % 5 == 0
        figure.line(
            (paper_x(value), 40), (paper_x(value), 40 + (5 if labelled else 3)), thickness=0.7
        )
        if labelled:
            figure.text((paper_x(value), 53.5), f"{value:.2f}", size=7)
    figure.rectangle(
        (paper_x(14.29), 32), size=(paper_x(14.51) - paper_x(14.29), 8), fill="gray", thickness=0.8
    )
    figure.dot((paper_x(result), 36), radius=2.2)
    figure.arrow(
        (paper_x(14.29), 25), (paper_x(14.40), 25), thickness=0.7, both_ends=True, head_size=4
    )
    figure.text((paper_x(14.345), 21), "0.1059 → 0.11", size=7.3)
    figure.arrow(
        (paper_x(result) + 28, 21), (paper_x(result) + 3, 33.5), thickness=0.7, head_size=4
    )
    figure.text((paper_x(result) + 31, 21), "14.4037 → 14.40", size=7.3, anchor="start")
    figure.text(
        (131, 9), "round the uncertainty first, then the result to the same place", bold=True
    )

    def half_x(value: float):
        return 60 + 46 * value

    figure.line((half_x(-0.15), 84), (half_x(4.15), 84))
    figure.text((8, 80), "exact\nhalf:", anchor="start", bold=True)
    for value in range(5):
        figure.line((half_x(value), 82), (half_x(value), 86))
        figure.text((half_x(value) + 6, 91), str(value), size=7, bold=value % 2 == 0)
    for value, rounded in ((0.5, 0), (1.5, 2), (2.5, 2), (3.5, 4)):
        figure.dot((half_x(value), 84), radius=1.4)
        figure.curved_arrow(
            (half_x(value), 82),
            (half_x(rounded), 81),
            bent_towards=((half_x(value) + half_x(rounded)) / 2, 72),
            thickness=0.8,
            head_size=4,
        )
    figure.text(
        (half_x(2), 69), "to the even digit, so that long sums stay unbiased", size=7.2, italic=True
    )


@picture()
def gauge_repeatability_and_reproducibility(figure: Figure) -> None:
    """Three operators measure five parts, and their spread uses much of the variation between parts."""
    rng = np.random.default_rng(43)
    parts = np.array([9.94, 10.03, 9.98, 10.08, 10.01])
    operator_offsets = np.array([0, 0.012, -0.016])
    readings = (
        parts[None, :, None] + operator_offsets[:, None, None] + rng.normal(0, 0.009, (3, 5, 3))
    )
    # two-way analysis of variance without interaction
    part_mean_square = 9 * readings.mean((0, 2)).var(ddof=1)
    operator_mean_square = 15 * readings.mean((1, 2)).var(ddof=1)
    repeat_variance = (
        (
            readings
            - readings.mean((0, 2), keepdims=True)
            - readings.mean((1, 2), keepdims=True)
            + readings.mean()
        )
        ** 2
    ).sum() / (45 - 5 - 3 + 1)
    operator_variance, part_variance = (
        max(0, (operator_mean_square - repeat_variance) / 15),
        (part_mean_square - repeat_variance) / 9,
    )
    gauge_share = sqrt(repeat_variance + operator_variance) / sqrt(
        repeat_variance + operator_variance + part_variance
    )
    axes = Axes(
        figure,
        x_range=(0.5, 5.5),
        y_range=(9.9, 10.13),
        x_label="part",
        y_label="diameter [mm]",
        x_ticks=(1, 2, 3, 4, 5),
        y_ticks={9.9: "9.90", 10: "10.00", 10.1: "10.10"},
    )
    styles: tuple[LineStyle, ...] = ("solid", "dashed", "dotted")
    for operator in range(3):
        positions = [part + 1 + (operator - 1) * 0.2 for part in range(5)]
        axes.polyline(
            [(x, readings[operator, part].mean()) for part, x in enumerate(positions)],
            thickness=0.8,
            style=styles[operator],
        )
        axes.dots(
            [(x, value) for part, x in enumerate(positions) for value in readings[operator, part]],
            radius=1.6,
            fill=("black", "white", "dark-gray")[operator],
        )
    figure.text(
        (axes.paper_x(0.6), 15),
        "operator 1 black, 2 white, 3 gray; three readings each",
        size=7.2,
        anchor="start",
    )
    figure.text(
        (axes.paper_x(5.45), 69),
        f"%GRR = {100 * gauge_share:.0f}%",
        anchor="end",
        bold=True,
        white_background=True,
    )


@picture()
def bland_altman_method_comparison(figure: Figure) -> None:
    """The differences scatter around a constant offset, without a trend over the size."""
    rng = np.random.default_rng(41)
    averages = rng.uniform(20, 80, 26)
    differences = 1.6 + rng.normal(0, 1.5, 26)
    differences = 1.6 + (differences - differences.mean()) / differences.std(ddof=1) * 1.5
    axes = Axes(
        figure,
        x_range=(15, 85),
        y_range=(-3, 7),
        x_label="average of both methods [mm]",
        y_label="difference d [mm]",
        x_ticks=(20, 40, 60, 80),
        y_ticks=(-2, 0, 2, 4, 6),
    )
    lower, upper = 1.6 - 1.96 * 1.5, 1.6 + 1.96 * 1.5
    figure.rectangle(
        (axes.left, axes.paper_y(upper)),
        size=(axes.width, axes.paper_y(lower) - axes.paper_y(upper)),
        fill="light-gray",
        thickness=0,
    )
    axes.horizontal_line(0, thickness=0.5)
    axes.horizontal_line(1.6, thickness=1.2)
    axes.horizontal_line(lower, style="dashed", thickness=0.9)
    axes.horizontal_line(upper, style="dashed", thickness=0.9)
    axes.dots(list(zip(averages, differences)), radius=1.8)
    axes.text((16, upper + 0.5), f"upper limit {upper:.1f}", anchor="start")
    axes.text((84, 5.9), "mean difference 1.6 (thick line)", anchor="end")
    axes.text((84, lower - 1.25), f"lower limit {lower:.1f}".replace("-", "−"), anchor="end")


@picture()
def guard_band_acceptance(figure: Figure) -> None:
    """A part is accepted only if it lies inside the tolerance by at least its uncertainty."""

    def paper_x(v: float):
        return 18 + 226 * v

    lower, upper, guard = 0.12, 0.88, 0.11
    figure.rectangle(
        (paper_x(lower), 20),
        size=(paper_x(lower + guard) - paper_x(lower), 60),
        fill="hatched",
        thickness=0,
    )
    figure.rectangle(
        (paper_x(upper - guard), 20),
        size=(paper_x(upper) - paper_x(upper - guard), 60),
        fill="hatched",
        thickness=0,
    )
    figure.line((paper_x(lower), 14), (paper_x(lower), 82), thickness=1.4)
    figure.line((paper_x(upper), 14), (paper_x(upper), 82), thickness=1.4)
    figure.line(
        (paper_x(lower + guard), 20), (paper_x(lower + guard), 80), thickness=0.7, style="dashed"
    )
    figure.line(
        (paper_x(upper - guard), 20), (paper_x(upper - guard), 80), thickness=0.7, style="dashed"
    )
    figure.text((paper_x(lower), 10), "*T*_L", size=8)
    figure.text((paper_x(upper), 10), "*T*_U", size=8)
    figure.arrow(
        (paper_x(lower + guard), 16),
        (paper_x(upper - guard), 16),
        thickness=0.8,
        both_ends=True,
        head_size=4,
    )
    figure.text((paper_x(0.5), 12.5), "acceptance zone")

    def measured_value(x: float, y: float, half_width: float, radius: float = 2):
        figure.line((paper_x(x - half_width), y), (paper_x(x + half_width), y), thickness=1)
        figure.line((paper_x(x - half_width), y - 3), (paper_x(x - half_width), y + 3), thickness=1)
        figure.line((paper_x(x + half_width), y - 3), (paper_x(x + half_width), y + 3), thickness=1)
        figure.dot((paper_x(x), y), radius=radius)

    measured_value(0.50, 34, guard)
    measured_value(0.82, 52, guard)
    figure.text((paper_x(0.37), 36.5), "accept", anchor="end")
    figure.text((paper_x(0.69), 54.5), "not accepted, may be good", anchor="end")
    figure.text((paper_x(0.5), 72.5), "hatched: guard bands of width *g* = *U*")
    figure.text((paper_x(lower) - 22, 40), "bad")
    figure.text((paper_x(upper) + 22, 40), "bad")
    figure.line((paper_x(0), 82), (paper_x(1), 82), thickness=0.7)
    figure.text((paper_x(0.5), 91), "measured value *y* ± *U*")


@picture()
def control_chart_with_process_shift(figure: Figure) -> None:
    """The samples stay inside the limits until the process shifts and one leaves them."""
    rng = np.random.default_rng(41)
    axes = Axes(
        figure,
        x_range=(0, 26),
        y_range=(-4.6, 4.9),
        x_label="sample number",
        y_label="sample mean",
        x_ticks=(0, 5, 10, 15, 20, 25),
        y_ticks={-3: "LCL", 0: "center", 3: "UCL"},
    )
    means = np.clip(rng.normal(0, 1, 25), -2.3, 2.3)
    means[16:] += 1.9  # the shift
    means[20] = 3.7
    figure.rectangle(
        (axes.left, axes.paper_y(3)),
        size=(axes.width, axes.paper_y(-3) - axes.paper_y(3)),
        fill="light-gray",
        thickness=0,
    )
    axes.horizontal_line(3, style="dashed", thickness=0.9)
    axes.horizontal_line(-3, style="dashed", thickness=0.9)
    axes.horizontal_line(0)
    axes.polyline([(number + 1, value) for number, value in enumerate(means)], thickness=0.8)
    axes.dots([(number + 1, value) for number, value in enumerate(means)])
    figure.circle((axes.paper_x(21), axes.paper_y(means[20])), 4.2)
    axes.text((20, 4.05), "stop and find the cause", anchor="end")
    axes.text((1, -4.25), "gray: natural variation, leave the process alone", anchor="start")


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
def process_capability_centred_or_shifted(figure: Figure) -> None:
    """The same spread fits the limits well when centered and poorly when shifted."""
    deviation = 1 / 5.0
    axes = baseline_axes(figure, (8, 34), (238, 40), (-1.35, 1.35), (0, 2.05))
    curves: tuple[tuple[float, LineStyle], ...] = ((0, "solid"), (0.4, "dashed"))
    for mean, style in curves:
        axes.curve(lambda x, *, mean=mean: normal_density(x, mean, deviation), style=style)
    axes.fill_area(
        [(x, normal_density(x, 0.4, deviation)) for x in evenly_spaced(1, 1.35, 30)], fill="black"
    )
    for limit, label in ((-1, "LSL"), (1, "USL")):
        figure.line((axes.paper_x(limit), 14), (axes.paper_x(limit), 74), thickness=1.4)
        figure.text((axes.paper_x(limit), 11), label, bold=True)

    def capability_index(mean: float):
        return min(1 - mean, mean + 1) / (3 * deviation)

    figure.text((127, 19), f"solid: centered, *C*_p = *C*_{{pk}} = {capability_index(0):.2f}")
    figure.text((127, 29), f"dashed: shifted by 2σ, *C*_{{pk}} = {capability_index(0.4):.2f}")
    figure.arrow((axes.paper_x(1.13), 59), (axes.paper_x(1.03), 72), thickness=0.7, head_size=4)
    figure.text(
        (axes.paper_x(1.03), 46),
        f"{1000000.0 * stats.norm.sf((1 - 0.4) / deviation):.0f} ppm\ntoo large",
        size=7.2,
        anchor="start",
    )
    figure.arrow(
        (axes.paper_x(-0.6), 83),
        (axes.paper_x(0.6), 83),
        thickness=0.7,
        both_ends=True,
        head_size=4,
    )
    figure.text((axes.paper_x(0), 85.5), "6σ", white_background=True)
    assert abs(capability_index(0) - 5 / 3) < 1e-9 and abs(capability_index(0.4) - 1) < 1e-9


@picture()
def outlier_shifts_the_mean(figure: Figure) -> None:
    """One outlier widens the usual limits so far that it hides, while limits around the median find it."""
    readings = np.array([9.8, 9.9, 9.95, 10.0, 10.0, 10.05, 10.1, 10.15, 10.2, 13.0])
    median = np.median(readings)
    median_deviation = np.median(abs(readings - median))
    usual_score = (13 - readings.mean()) / readings.std(ddof=1)
    robust_score = (13 - median) / (1.4826 * median_deviation)
    assert usual_score < 9 / sqrt(10) < 3 < robust_score

    def paper_x(value: float):
        return 28 + (value - 8) * 40

    figure.line((paper_x(8), 74), (paper_x(13.5), 74), thickness=0.8)
    for value in range(8, 14):
        figure.line((paper_x(value), 74), (paper_x(value), 77), thickness=0.7)
        figure.text((paper_x(value), 85), str(value), size=7)
    for value, dot_y in zip(readings, (70, 70, 65, 70, 65, 60, 65, 70, 65, 70)):
        figure.circle(
            (paper_x(value), dot_y),
            2,
            fill="black" if value < 12 else "white",
            thickness=0 if value < 12 else 1,
        )
    for bar_y, middle, half_width in (
        (
            16,
            readings.mean(),
            3 * readings.std(ddof=1),
        ),
        (
            40,
            median,
            3.5 * 1.4826 * median_deviation,
        ),
    ):
        middle, half_width = float(middle), float(half_width)
        figure.rectangle(
            (paper_x(max(8, middle - half_width)), bar_y),
            size=(
                paper_x(min(13.45, middle + half_width)) - paper_x(max(8, middle - half_width)),
                7,
            ),
            fill="gray",
            thickness=0.8,
        )
        figure.line((paper_x(middle), bar_y - 1.5), (paper_x(middle), bar_y + 8.5), thickness=1.3)
    figure.text(
        (paper_x(8), 11),
        f"mean ± 3 standard deviations: the outlier hides itself (*z* = {usual_score:.1f})",
        size=7.3,
        anchor="start",
    )
    figure.text(
        (paper_x(8), 35),
        f"robust limits from the median: found (*z* = {robust_score:.0f})",
        size=7.3,
        anchor="start",
    )
    figure.text((paper_x(13), 64), "outlier", size=7.3)
