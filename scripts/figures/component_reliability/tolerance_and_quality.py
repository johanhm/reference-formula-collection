"""Tolerance and process quality: stacks, capability, sampling, control charts and gauges."""

import random
from math import comb, erf, exp, pi, sin, sqrt

from drawing import WIDE, Axes, Figure, Fill, LineStyle, evenly_spaced, picture
from drawing.tables import ruled_table

# Example regulator: output = reference voltage * (1 + R1 / R2), resistors in kΩ
REFERENCE_VOLTAGE, R1, R2 = 0.8, 52.3, 10.0
NOMINAL_OUTPUT = REFERENCE_VOLTAGE * (1 + R1 / R2)
RESISTOR_SENSITIVITY = R1 / (R1 + R2)
# Share of the output tolerance in percent that comes from each part
TOLERANCE_SHARES = (
    ("reference", 1.5),
    ("*R*_1", RESISTOR_SENSITIVITY),
    ("*R*_2", RESISTOR_SENSITIVITY),
)
WORST_CASE = sum(share for _, share in TOLERANCE_SHARES)
ROOT_SUM_SQUARE = sqrt(sum(share * share for _, share in TOLERANCE_SHARES))


def normal_cumulative(z: float) -> float:
    """Share of a standard normal distribution below z."""
    return 0.5 * (1 + erf(z / sqrt(2)))


def simulate_regulators(count: int = 40000) -> list[float]:
    """Output voltages of regulators with randomly scattered reference and resistors."""
    rng = random.Random(1)
    return [
        REFERENCE_VOLTAGE
        * (1 + rng.gauss(0, 0.005))
        * (1 + R1 * (1 + rng.gauss(0, 0.01 / 3)) / (R2 * (1 + rng.gauss(0, 0.01 / 3))))
        for _ in range(count)
    ]


@picture()
def worst_case_and_rss_stack(figure: Figure) -> None:
    """Adding all tolerances gives a much wider band than the root sum square of the same parts."""
    assert abs(WORST_CASE - 3.18) < 0.01 and abs(ROOT_SUM_SQUARE - 1.92) < 0.01

    def paper_x(percent: float) -> float:
        return 92 + 46 * percent

    figure.text((88, 21), "worst case: add", size=7.3, anchor="end")
    figure.text((88, 56), "root sum square", size=7.3, anchor="end")
    start = 0
    fills: tuple[Fill, ...] = ("gray", "white", "dark-gray")
    for (part, share), fill in zip(TOLERANCE_SHARES, fills, strict=True):
        figure.rectangle((paper_x(start), 12), size=(46 * share, 14), fill=fill)
        figure.text((paper_x(start + share / 2), 21.5), part, size=7)
        start += share
    low = NOMINAL_OUTPUT * (1 - WORST_CASE / 100)
    high = NOMINAL_OUTPUT * (1 + WORST_CASE / 100)
    figure.text(
        (paper_x(WORST_CASE) - 2, 36),
        f"±{WORST_CASE:.1f}% = {low:.2f} to {high:.2f} V",
        size=7.3,
        anchor="end",
    )
    figure.rectangle((paper_x(0), 47), size=(46 * ROOT_SUM_SQUARE, 14), fill="hatched")
    figure.text(
        (paper_x(ROOT_SUM_SQUARE) + 5, 56.5),
        f"±{ROOT_SUM_SQUARE:.1f}%",
        size=7.3,
        anchor="start",
    )
    figure.line((paper_x(0), 8), (paper_x(0), 74))
    figure.line((paper_x(0), 74), (paper_x(3.4), 74), thickness=0.8)
    for percent in (0, 1, 2, 3):
        figure.line((paper_x(percent), 74), (paper_x(percent), 76), thickness=0.6)
        figure.text((paper_x(percent), 83), f"{percent}%", size=7)
    figure.text((paper_x(1.7), 91), "deviation of the output voltage", size=7.3)


@picture()
def monte_carlo_output_voltage(figure: Figure) -> None:
    """The simulated outputs stay well inside the worst case and match the root sum square."""
    outputs = simulate_regulators()
    spread = sqrt(sum((v - NOMINAL_OUTPUT) ** 2 for v in outputs) / len(outputs))
    assert abs(3 * (spread / NOMINAL_OUTPUT * 100) - ROOT_SUM_SQUARE) < 0.05
    axes = Axes(
        figure,
        x_range=(4.80, 5.16),
        y_range=(0, 19),
        x_label="output voltage [V]",
        y_label="share [%]",
        x_ticks={4.8: "4.80", 4.9: "4.90", 5.0: "5.00", 5.1: "5.10"},
        y_ticks=(0, 5, 10, 15),
    )
    bin_width = 0.01
    histogram: dict[int, int] = {}
    for v in outputs:
        histogram[int(v / bin_width)] = histogram.get(int(v / bin_width), 0) + 1
    axes.bars(
        [
            ((k + 0.5) * bin_width, 100 * count / len(outputs))
            for k, count in sorted(histogram.items())
            if 4.8 < k * bin_width < 5.155
        ],
        bar_width=bin_width * 0.92,
        thickness=0.5,
    )
    limits: tuple[tuple[float, LineStyle], ...] = (
        (WORST_CASE, "solid"),
        (ROOT_SUM_SQUARE, "dashed"),
    )
    for percent, style in limits:
        for side in (-1, 1):
            limit = NOMINAL_OUTPUT * (1 + side * percent / 100)
            axes.vertical_line(limit, style=style, thickness=0.9, to_y=14.6)
    axes.arrow(
        (NOMINAL_OUTPUT * (1 - ROOT_SUM_SQUARE / 100), 13),
        (NOMINAL_OUTPUT * (1 + ROOT_SUM_SQUARE / 100), 13),
        thickness=0.6,
        both_ends=True,
        head_size=4,
    )
    axes.text((NOMINAL_OUTPUT, 14.2), "99.7% (±3σ)")
    axes.text((NOMINAL_OUTPUT * (1 + WORST_CASE / 100), 16), "worst case")
    axes.text((NOMINAL_OUTPUT * (1 - WORST_CASE / 100), 16), "worst case")


def capability_table_rows() -> list[list[str]]:
    """Share of parts beyond the nearer limit for common values of Cpk."""
    rows = [["*C*_{pk}", "distance", "beyond this limit", "meaning"]]
    for capability, sigmas, meaning in (
        ("0.67", 2, "sort every part"),
        ("1.00", 3, "just capable"),
        ("1.33", 4, "usual minimum in series"),
        ("1.67", 5, "usual target at launch"),
        ("2.00", 6, "six sigma"),
    ):
        ppm = (1 - normal_cumulative(sigmas)) * 1e6
        share = f"{ppm:,.0f} ppm".replace(",", " ") if ppm > 10 else f"{ppm:.2g} ppm"
        rows.append([capability, f"{sigmas}σ", share, meaning])
    return rows


@picture(size=WIDE)
def centered_and_shifted_capability(figure: Figure) -> None:
    """A shifted mean keeps Cp but lowers Cpk, and a table turns Cpk into a share of bad parts."""

    def bell(x: float, mean: float, sigma: float) -> float:
        return exp(-(((x - mean) / sigma) ** 2) / 2)

    processes = (
        (0, 1, "centered", "*C*_p = 1.67,  *C*_{pk} = 1.67"),
        (2, 1, "same spread, shifted", "*C*_p = 1.67,  *C*_{pk} = 1.00"),
    )
    for i, (mean, sigma, title, indices) in enumerate(processes):
        axes = Axes(
            figure,
            corner=(14 + 158 * i, 26),
            size=(142, 66),
            x_range=(-7, 7),
            y_range=(0, 1.1),
            x_ticks={-5: "LSL", 0: "target", 5: "USL"},
            y_ticks=(),
            grid=False,
        )
        axes.fill_area([(x, bell(x, mean, sigma)) for x in evenly_spaced(-7, 7, 160)])
        axes.curve(lambda x, *, mean=mean, sigma=sigma: bell(x, mean, sigma))
        axes.vertical_line(-5, thickness=1.1)
        axes.vertical_line(5, thickness=1.1)
        axes.vertical_line(mean, style="dotted", thickness=0.6)
        figure.text((85 + 158 * i, 9), title, size=8, bold=True)
        figure.text((85 + 158 * i, 20), indices, size=8)
        y = axes.paper_y(0.3)
        figure.arrow(
            (axes.paper_x(mean), y),
            (axes.paper_x(5), y),
            thickness=0.7,
            both_ends=True,
            head_size=4,
        )
        figure.text(
            ((axes.paper_x(mean) + axes.paper_x(5)) / 2, y - 3),
            "5σ" if mean == 0 else "3σ",
            white_background=True,
        )
    ruled_table(
        figure,
        (326, 14),
        ((30, "middle"), (38, "middle"), (64, "end"), (81, "start")),
        capability_table_rows(),
        row_height=13.2,
    )


@picture()
def capability_within_and_overall(figure: Figure) -> None:
    """Drift between subgroups makes the overall index Ppk worse than the short-term index Cpk."""
    rng = random.Random(8)
    axes = Axes(
        figure,
        x_range=(0, 26),
        y_range=(-9, 9),
        x_label="time (subgroups)",
        y_label="value",
        x_ticks=(0, 5, 10, 15, 20, 25),
        y_ticks={-5: "LSL", 0: "0", 5: "USL"},
    )
    all_values, variances = list[float](), list[float]()
    for k in range(1, 26):
        drifting_mean = 1.5 * sin(2 * pi * k / 18)
        values = [drifting_mean + rng.gauss(0, 1) * 0.9 for _ in range(5)]
        all_values += values
        average = sum(values) / 5
        variances.append(sum((v - average) ** 2 for v in values) / 4)
        axes.line((k, min(values)), (k, max(values)), thickness=1.6)
        axes.dots([(k, average)], radius=1.8, fill="white")
    mean = sum(all_values) / len(all_values)
    sigma_within = sqrt(sum(variances) / 25)
    sigma_overall = sqrt(sum((v - mean) ** 2 for v in all_values) / (len(all_values) - 1))
    cpk = (5 - abs(mean)) / 3 / sigma_within
    ppk = (5 - abs(mean)) / 3 / sigma_overall
    axes.horizontal_line(5, thickness=1)
    axes.horizontal_line(-5, thickness=1)
    axes.text(
        (0.8, 6.6),
        f"inside one subgroup: σ = {sigma_within:.2f},  *C*_{{pk}} = {cpk:.2f}",
        anchor="start",
    )
    axes.text(
        (0.8, -7.8),
        f"over the whole time: s = {sigma_overall:.2f},  *P*_{{pk}} = {ppk:.2f}",
        anchor="start",
    )


@picture()
def acceptance_sampling_curves(figure: Figure) -> None:
    """The chance to accept a lot falls as it holds more defects, faster if no bad part is allowed."""

    def accept_chance(defect_share: float, sample: int, allowed: int) -> float:
        return sum(
            comb(sample, k) * defect_share**k * (1 - defect_share) ** (sample - k)
            for k in range(allowed + 1)
        )

    axes = Axes(
        figure,
        x_range=(0, 0.12),
        y_range=(0, 1),
        x_label="share of defects in the lot",
        y_label="accept lot",
        x_ticks={0: "0", 0.02: "2%", 0.04: "4%", 0.06: "6%", 0.08: "8%", 0.10: "10%", 0.12: "12%"},
        y_ticks={0: "0", 0.5: "50%", 1: "100%"},
    )
    axes.curve(lambda p: accept_chance(p, 50, 0))
    axes.curve(lambda p: accept_chance(p, 50, 1), style="dashed")
    # defect share that is still accepted in 5% of the cases
    upper_share = 1 - 0.05 ** (1 / 50)
    axes.dots([(upper_share, 0.05)], radius=2.2)
    axes.line((upper_share, 0), (upper_share, 0.05), thickness=0.7, style="dotted")
    axes.text((0.036, 0.56), "1 bad part allowed (dashed)", anchor="start")
    axes.text((0.0035, 0.1), "none allowed", anchor="start")
    axes.text((0.066, 0.40), "5% chance to miss\na lot with 5.8% defects", anchor="start")
    figure.arrow(
        (axes.paper_x(0.075), axes.paper_y(0.2)),
        (axes.paper_x(upper_share) + 3, axes.paper_y(0.055)),
        thickness=0.6,
        head_size=4,
    )
    assert abs(upper_share - 0.058) < 0.001


@picture()
def control_chart_with_drift(figure: Figure) -> None:
    """A slowly drifting mean crosses the control limit long before the specification limit."""
    rng = random.Random(21)
    control_limit = 3 / sqrt(5) * 2
    axes = Axes(
        figure,
        x_range=(0, 26),
        y_range=(-9, 9),
        x_label="subgroup of 5 parts",
        y_label="mean",
        x_ticks=(0, 5, 10, 15, 20, 25),
        y_ticks={-3 / sqrt(5) * 2: "LCL", 0: "x̄", control_limit: "UCL", 8: "USL", -8: "LSL"},
        grid=False,
    )
    means = [
        (k, rng.gauss(0, 2 / sqrt(5)) + (0 if k < 17 else 0.42 * (k - 16))) for k in range(1, 26)
    ]
    # before the drift starts, no point may leave the control limits by chance
    means = [(k, max(-2.2, min(2.2, v)) if k < 17 else v) for k, v in means]
    limit_lines: tuple[tuple[float, LineStyle, float], ...] = (
        (8, "solid", 1.1),
        (-8, "solid", 1.1),
        (control_limit, "dashed", 0.8),
        (-control_limit, "dashed", 0.8),
        (0, "solid", 0.5),
    )
    for y, style, thickness in limit_lines:
        axes.horizontal_line(y, style=style, thickness=thickness)
    axes.polyline(means, thickness=0.8)
    axes.dots([p for p in means if abs(p[1]) <= control_limit])
    outside = [p for p in means if abs(p[1]) > control_limit]
    axes.dots(outside, radius=2.6, fill="white")
    axes.vertical_line(16.5, style="dotted", thickness=0.6, from_y=-2.4, to_y=2.4)
    axes.text((1, 5.4), "design sets the specification limits", size=7, anchor="start")
    axes.text((1, -5.6), "the process sets its own control limits", size=7, anchor="start")
    axes.text((16.8, -5.6), "drift starts at 17", size=7, anchor="start")


@picture()
def guard_band_acceptance(figure: Figure) -> None:
    """Guard bands inside the limits stop a noisy gauge from accepting parts that are out."""
    axes = Axes(
        figure,
        x_range=(-1.4, 1.4),
        y_range=(0, 1.12),
        x_label="true value",
        y_label="chance to accept",
        x_ticks={-1: "LSL", 0: "nominal", 1: "USL"},
        y_ticks={0: "0", 0.5: "50%", 1: "100%"},
    )
    gauge_sigma, guard_band = 0.1, 0.2

    def accept_chance(true_value: float, limit: float) -> float:
        """Chance that the reading lies between -limit and +limit."""
        above = (limit - true_value) / gauge_sigma
        below = (-limit - true_value) / gauge_sigma
        return normal_cumulative(above) - normal_cumulative(below)

    for side in (-1, 1):
        figure.rectangle(
            (min(axes.paper_x(side), axes.paper_x(side * (1 - guard_band))), axes.top),
            size=(axes.paper_x(guard_band) - axes.paper_x(0), axes.height),
            fill="light-gray",
            thickness=0,
        )
        axes.vertical_line(side, thickness=1)
    axes.curve(lambda x: accept_chance(x, 1), style="dashed")
    axes.curve(lambda x: accept_chance(x, 1 - guard_band))
    axes.text((0, 0.62), "with guard band *g* (gray): solid")
    axes.text((0, 0.42), "without: dashed")
    axes.text((0, 0.2), "measurement spread σ = 5% of the tolerance", size=6.8)
