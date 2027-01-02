"""The measurement chain: converter, noise, response time, linearity, calibration and drift."""

from math import exp, log, log10, pi, sin

import numpy as np

from drawing import WIDE, Anchor, Axes, Figure, Fill, Gray, evenly_spaced, picture
from drawing.uncertainty import error_bar


@picture(size=WIDE)
def measurement_chain(figure: Figure) -> None:
    """From force to number in six blocks, each with its own sources of error."""
    stages: list[tuple[str, str, str, float, float, Fill]] = [
        ("force", "0–1000 N", "", 8, 62, "light-gray"),
        (
            "strain-gauge bridge",
            "2 mV/V, 5 V supply",
            "temperature, creep,\nnonlinearity",
            88,
            92,
            "white",
        ),
        ("amplifier", "gain 250", "offset, noise,\ngain error", 198, 66, "white"),
        ("low-pass filter", "1 kHz", "without it:\nalias frequencies", 282, 70, "white"),
        ("converter", "12 bit, 0–2.5 V, 10 kHz", "rounding: one step\nis 0.24 N", 370, 88, "white"),
        ("software", "*F* = (*y* − *a*)/*b*", "wrong or old\ncalibration", 476, 58, "gray"),
    ]
    for number, (name, rating, faults, left, width, fill) in enumerate(stages):
        figure.labeled_box(
            (left, 26),
            name + "\n" + rating,
            size=(width, 32),
            fill=fill,
            text_size=7.2,
            corner_radius=3 if number == 0 else 0,
        )
        if number:
            previous_left, previous_width = stages[number - 1][3], stages[number - 1][4]
            figure.arrow((previous_left + previous_width, 42), (left, 42))
        figure.text((left + width / 2, 80), faults, size=7.2, italic=True)
        if faults:
            figure.arrow(
                (left + width / 2, 70), (left + width / 2, 59), thickness=0.6, head_size=3.6
            )
    # the signal between the stages
    for left, signal in ((189, "10 mV"), (273, "2.5 V"), (361, "2.5 V"), (467, "4096\nsteps")):
        figure.text((left, 19 if "\n" not in signal else 11), signal, size=7.2)
        figure.line((left, 21), (left, 40), thickness=0.4, style="dotted")
    figure.text((38, 80), "what can\ngo wrong:", size=7.2, bold=True)
    assert abs(1000 / 4096 - 0.244) < 5e-4 and abs(2e-3 * 5 * 250 - 2.5) < 1e-12


@picture()
def converter_quantization_steps(figure: Figure) -> None:
    """A converter turns a ramp into steps, with an error of at most half a step."""
    code_axes = Axes(
        figure,
        corner=(30, 6),
        size=(90, 40),
        x_range=(0, 1),
        y_range=(0, 8),
        y_label="code",
        x_ticks=(),
        y_ticks={0: "0", 4: "4", 7: "7"},
    )
    step = 1 / 8

    def output_code(x: float):
        return min(7, int(x / step + 0.5))

    inputs = evenly_spaced(0, 0.999, 800)
    figure.polyline(
        [(code_axes.paper_x(x), code_axes.paper_y(output_code(x))) for x in inputs], thickness=1.2
    )
    code_axes.line((0, 0), (0.99, 7.92), thickness=0.6, style="dashed")
    error_axes = Axes(
        figure,
        corner=(30, 56),
        size=(90, 20),
        x_range=(0, 1),
        y_range=(-1, 1),
        y_label="error",
        x_ticks={0: "0", 1: "FSR"},
        y_ticks={-0.5: "−q/2", 0.5: "+q/2"},
        text_size=6.8,
    )
    figure.polyline(
        [
            (error_axes.paper_x(x), error_axes.paper_y(output_code(x) - x / step))
            for x in inputs
            if x / step < 7.5
        ],
        thickness=1,
    )
    figure.text((75, 90), "input", size=7.3)
    figure.text((146, 14), "step for 5 V range:", anchor="start", bold=True)
    for row, (bits, step_size, ratio) in enumerate(
        ((8, "19.5 mV", 50), (12, "1.22 mV", 74), (16, "76 µV", 98), (24, "0.3 µV", 146))
    ):
        y = 40 + 13 * row
        figure.text((162, y), str(bits))
        figure.text((196, y), step_size)
        figure.text((238, y), f"{ratio} dB")
        assert round(6.02 * bits + 1.76) == ratio
    for x, heading in ((162, "bits"), (196, "step *q*"), (238, "ideal SNR")):
        figure.text((x, 26), heading)
    figure.line((146, 30), (256, 30), thickness=0.6)
    assert [round(5 / 2**bits * 1e3, 3) for bits in (8, 12, 16)] == [19.531, 1.221, 0.076]


@picture()
def noise_reduction_by_averaging(figure: Figure) -> None:
    """One noisy record hides the sine, the average of 64 records shows it."""
    rng = np.random.default_rng(41)

    def signal(time: float):
        return sin(2 * pi * 2 * time)

    samples = 260
    noise = rng.normal(0, 0.8, (64, samples))
    times = np.linspace(0, 1, samples)
    for column, (records, label) in enumerate(((1, "one record"), (64, "average of 64 records"))):
        axes = Axes(
            figure,
            corner=(18 + 124 * column, 18),
            size=(110, 56),
            x_range=(0, 1),
            y_range=(-3, 3),
            x_ticks=(),
            y_ticks=(0,),
            grid=False,
        )
        figure.text((73 + 124 * column, 85), "time", size=7.3)
        mean_noise = noise[:records].mean(0)
        axes.polyline(
            [
                (time, max(-3, min(3, signal(time) + value)))
                for time, value in zip(times, mean_noise)
            ],
            thickness=0.7,
        )
        ratio = 10 * log10(0.5 / (0.8**2 / records))
        figure.text(
            (73 + 124 * column, 11), f"{label}: {ratio:.0f} dB".replace("-", "−"), bold=True
        )
        if column == 0:
            axes.curve(signal, thickness=0.9, style="dashed")
    assert abs(10 * log10(64) - 18.06) < 0.01


@picture()
def sensor_lag_and_response_time(figure: Figure) -> None:
    """A sensor approaches the new value ever more slowly and needs several time constants."""
    axes = Axes(
        figure,
        x_range=(0, 6),
        y_range=(0, 1.25),
        x_label="time / time constant τ",
        y_label="share of the step",
        y_ticks={0: "0", 0.5: "50%", 1: "100%"},
    )
    axes.curve(lambda time: 1 - exp(-time))
    axes.horizontal_line(1, style="dashed", thickness=0.5)
    marks: tuple[tuple[float, float, float, str, Anchor], ...] = (
        (1, 0.12, -0.13, "63% at 1 τ", "start"),
        (log(10), 0.12, -0.16, "90% at 2.3 τ", "start"),
        (3, 0, 0.13, "95% at 3 τ", "middle"),
        (5, 0, 0.085, "99.3% at 5 τ", "middle"),
    )
    for time, dx, dy, label, anchor in marks:
        y = 1 - exp(-time)
        axes.dots([(time, y)], radius=2)
        axes.vertical_line(time, style="dotted", thickness=0.5, from_y=0, to_y=y)
        axes.text((time + dx, y + dy), label, anchor=anchor, white_background=time < 3)


@picture()
def linearity_and_hysteresis(figure: Figure) -> None:
    """The reading leaves the straight line and differs between rising and falling load."""
    axes = Axes(
        figure,
        x_range=(0, 100),
        y_range=(0, 100),
        x_label="true value [% of span]",
        y_label="reading [%]",
        x_ticks=(0, 50, 100),
        y_ticks=(0, 50, 100),
        grid=False,
    )

    def rising(x: float):
        return x - 26 * sin(pi * x / 100) * 0.85

    def falling(x: float):
        return x - 4 * sin(pi * x / 100)

    axes.curve(rising)
    axes.curve(falling, style="dashed")
    axes.line((0, 0), (100, 100), thickness=0.5)
    axes.arrow((58, 58), (58, rising(58)), thickness=0.8, both_ends=True, head_size=4)
    axes.text((58, rising(58) - 14), "*e*_L", size=7.5)
    axes.arrow((40, falling(40)), (40, rising(40)), thickness=0.8, both_ends=True, head_size=4)
    axes.text((40, rising(40) - 14), "*e*_H", size=7.5)
    figure.arrowhead(
        (axes.paper_x(76), axes.paper_y(rising(76))),
        (axes.paper_x(80), axes.paper_y(rising(80))),
        size=5.5,
    )
    figure.arrowhead(
        (axes.paper_x(76), axes.paper_y(falling(76))),
        (axes.paper_x(72), axes.paper_y(falling(72))),
        size=5.5,
    )
    axes.text((75, 36), "load increasing", anchor="start")
    axes.text((3, 88), "load decreasing (dashed)", anchor="start")
    axes.text((3, 74), "thin: straight reference line", anchor="start")


@picture()
def calibration_errors_and_correction(figure: Figure) -> None:
    """A line fitted to six reference points turns a new reading back into the true value."""
    axes = Axes(
        figure,
        x_range=(0, 10),
        y_range=(0, 12),
        x_label="reference value x",
        y_label="indication y",
        x_ticks=(0, 2, 4, 6, 8, 10),
        y_ticks=(0, 4, 8, 12),
    )
    offset, gain = 1.2, 0.95
    references = [0, 2, 4, 6, 8, 10]
    indications = [
        offset + gain * x + error
        for x, error in zip(references, (0.25, -0.35, 0.2, 0.3, -0.4, 0.1))
    ]
    fitted_gain, fitted_offset = np.polyfit(references, indications, 1)
    axes.curve(lambda x: fitted_offset + fitted_gain * x)
    axes.dots(list(zip(references, indications)), radius=2.2, fill="white")
    reading = 7.4
    corrected = (reading - fitted_offset) / fitted_gain
    axes.arrow((0, reading), (corrected, reading), style="dashed")
    axes.arrow((corrected, reading), (corrected, 0), style="dashed")
    axes.text((0.25, reading + 0.7), "1  new reading *y*", anchor="start")
    axes.text((corrected + 0.2, 1), "2  corrected value x̂", anchor="start")
    axes.text((0.25, 10.9), "circles: reference points, line: fit", anchor="start")


@picture()
def drift_and_calibration_interval(figure: Figure) -> None:
    """The drift and its uncertainty show when the permitted error will be reached."""
    axes = Axes(
        figure,
        x_range=(0, 24),
        y_range=(-1, 3.4),
        x_label="months since calibration",
        y_label="deviation [mV]",
        x_ticks=(0, 6, 12, 18, 24),
        y_ticks=(0, 1, 2, 3),
    )

    def drift(month: float):
        return 0.11 * month

    def drift_uncertainty(month: float):
        return 0.28 + 0.035 * month

    figure.polygon(
        [
            (axes.paper_x(month), axes.paper_y(drift(month) + drift_uncertainty(month)))
            for month in evenly_spaced(0, 24, 40)
        ]
        + [
            (axes.paper_x(month), axes.paper_y(drift(month) - drift_uncertainty(month)))
            for month in evenly_spaced(24, 0, 40)
        ],
        fill=Gray("#dedede"),
        thickness=0,
    )
    axes.curve(drift)
    axes.horizontal_line(2.0, style="dashed", thickness=0.9)
    for month, error in ((0, 0.05), (6, -0.12), (12, 0.1), (18, -0.08)):
        error_bar(
            figure,
            axes.paper_x(month),
            from_y=axes.paper_y(drift(month) + error + 0.28),
            to_y=axes.paper_y(drift(month) + error - 0.28),
            fill="white",
            cap=2,
        )
    latest_month = (2.0 - 0.28) / (0.11 + 0.035)
    axes.vertical_line(latest_month, style="dotted", thickness=0.8, from_y=-1, to_y=2)
    axes.text((0.4, 2.25), "permitted error (dashed)", anchor="start")
    axes.text((latest_month + 0.4, -0.7), "recalibrate before", anchor="start")
    axes.text((23.8, 3.05), "gray: drift ± its uncertainty", anchor="end")
