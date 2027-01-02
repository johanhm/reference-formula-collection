"""Feedback loops: block diagrams, step responses, poles, stability margins and PID."""

from cmath import exp as cexp
from collections.abc import Callable
from math import cos, exp, log10, pi, sin, sqrt

import numpy as np

from drawing import Axes, Figure, Point, picture

LOOP_GAIN = 1.5  # of the example loop L = gain / (s (1 + s) (1 + s/8))


def open_loop(frequency: float) -> complex:
    return LOOP_GAIN / (1j * frequency * (1 + 1j * frequency) * (1 + 1j * frequency / 8))


FREQUENCIES = np.logspace(-2, 3, 200001)
RESPONSE = LOOP_GAIN / (1j * FREQUENCIES * (1 + 1j * FREQUENCIES) * (1 + 1j * FREQUENCIES / 8))
MAGNITUDE = np.abs(RESPONSE)
PHASE = np.degrees(np.unwrap(np.angle(RESPONSE)))
PHASE_CROSSOVER = FREQUENCIES[np.argmin(abs(PHASE + 180))]
GAIN_MARGIN = 1 / float(np.interp(float(PHASE_CROSSOVER), FREQUENCIES, MAGNITUDE))


@picture()
def feedback_loop_and_sensitivity(figure: Figure) -> None:
    """Controller and plant in a loop, with the places where disturbance and sensor noise enter."""
    y = 34
    figure.text((4, y - 4), "*r*", size=8, anchor="start")
    figure.arrow((4, y), (25, y))
    figure.summing_junction((30, y), {"left": "+", "bottom": "-"})
    figure.arrow((35, y), (62, y))
    figure.text((48, y - 5), "*e*", size=8)
    figure.labeled_box((62, y - 11), "controller *C*", size=(44, 22), fill="gray", text_size=7)
    figure.arrow((106, y), (129, y))
    figure.text((116, y - 5), "*u*", size=8)
    figure.summing_junction((134, y))
    figure.arrow((139, y), (160, y))
    figure.labeled_box((160, y - 11), "plant *G*", size=(38, 22), fill="gray", text_size=7)
    figure.arrow((198, y), (256, y))
    figure.text((250, y - 5), "*y*", size=8)
    figure.arrow((134, 10), (134, y - 5))
    figure.text((139, 14), "disturbance *d*", size=7.3, anchor="start")
    figure.dot((218, y), radius=1.7)
    figure.arrow((218, y), (218, 63))
    figure.summing_junction((218, 68))
    figure.arrow((250, 68), (223, 68))
    figure.text((251, 80), "sensor noise *n*", size=7.3, anchor="end")
    figure.arrow_along([(213, 68), (30, 68), (30, y + 5)])
    figure.text((118, 64), "measured value", size=7.3, italic=True)


@picture()
def block_diagram_rules(figure: Figure) -> None:
    """Blocks in series multiply, parallel blocks add, and a feedback loop divides."""
    figure.text((43, 10), "series", size=7.6, bold=True)
    figure.arrow((2, 26), (12, 26))
    figure.labeled_box((12, 17), "*G*_1", size=(24, 18), fill="gray")
    figure.arrow((36, 26), (48, 26))
    figure.labeled_box((48, 17), "*G*_2", size=(24, 18), fill="gray")
    figure.arrow((72, 26), (84, 26))
    figure.text((43, 84), "*G*_1 *G*_2", size=8.5)
    figure.text((131, 10), "parallel", size=7.6, bold=True)
    figure.arrow((98, 34), (118, 34))
    figure.dot((106, 34), radius=1.6)
    figure.labeled_box((118, 25), "*G*_1", size=(24, 18), fill="gray")
    figure.arrow_along([(106, 34), (106, 60), (118, 60)])
    figure.labeled_box((118, 51), "*G*_2", size=(24, 18), fill="gray")
    figure.arrow((142, 34), (152, 34))
    figure.summing_junction((157, 34))
    figure.arrow_along([(142, 60), (157, 60), (157, 39)])
    figure.arrow((162, 34), (170, 34))
    figure.text((131, 84), "*G*_1 + *G*_2", size=8.5)
    figure.text((221, 10), "feedback", size=7.6, bold=True)
    figure.arrow((182, 34), (190, 34))
    figure.summing_junction((195, 34), {"bottom": "-"})
    figure.arrow((200, 34), (209, 34))
    figure.labeled_box((209, 25), "*G*", size=(24, 18), fill="gray")
    figure.arrow((233, 34), (258, 34))
    figure.dot((246, 34), radius=1.6)
    figure.arrow_along([(246, 34), (246, 60), (233, 60)])
    figure.labeled_box((209, 51), "*H*", size=(24, 18), fill="gray")
    figure.arrow_along([(209, 60), (195, 60), (195, 39)])
    figure.text((221, 84), "*G* / (1 + *G H*)", size=8.5)
    figure.line((90, 14), (90, 86), thickness=0.4, style="dotted")
    figure.line((176, 14), (176, 86), thickness=0.4, style="dotted")


@picture()
def first_order_step_response(figure: Figure) -> None:
    """After each time constant the remaining error shrinks to 37%."""
    axes = Axes(
        figure,
        x_range=(0, 5),
        y_range=(0, 1.12),
        x_label="time t / τ",
        y_label="y / K",
        x_ticks={0: "0", 1: "1", 2: "2", 3: "3", 4: "4", 5: "5"},
        y_ticks=(0, 0.5, 1),
    )
    axes.curve(lambda time: 1 - exp(-time))
    axes.line((0, 0), (1, 1), thickness=0.7, style="dashed")
    axes.horizontal_line(1, style="dashed", thickness=0.6)
    for time, label in ((1, "63%"), (2, "86%"), (3, "95%"), (4, "98%")):
        value = 1 - exp(-time)
        axes.vertical_line(time, style="dotted", thickness=0.5)
        axes.dots([(time, value)], radius=2.2)
        axes.text((time + 0.06, value - 0.14), label, anchor="start")
    axes.text(
        (1.12, 0.2),
        "the first tangent meets the final value at *t* = τ",
        size=7,
        anchor="start",
        white_background=True,
    )


@picture()
def second_order_step_responses(figure: Figure) -> None:
    """Little damping overshoots and rings, much damping creeps to the final value."""

    def step_response(damping: float) -> Callable[[float], float]:
        if damping < 1:
            damped_ratio = sqrt(1 - damping * damping)
            return lambda time: (
                1
                - exp(-damping * time)
                * (cos(damped_ratio * time) + damping / damped_ratio * sin(damped_ratio * time))
            )
        return lambda time: 1 - exp(-time) * (1 + time)

    damping = 0.3
    underdamped = step_response(damping)
    overshoot = exp(-pi * damping / sqrt(1 - damping * damping))
    peak_time = pi / sqrt(1 - damping * damping)
    assert abs(underdamped(peak_time) - 1 - overshoot) < 1e-9
    axes = Axes(
        figure,
        x_range=(0, 18),
        y_range=(0, 1.55),
        x_label="time ω_n t",
        y_label="y / final value",
        x_ticks=(0, 5, 10, 15),
        y_ticks=(0, 0.5, 1),
    )
    figure.rectangle(
        (axes.paper_x(0), axes.paper_y(1.05)),
        size=(axes.width, axes.paper_y(0.95) - axes.paper_y(1.05)),
        fill="gray",
        thickness=0,
    )
    axes.curve(underdamped, steps=400)
    axes.curve(step_response(1), style="dashed")
    axes.curve(step_response(0.7), style="dotted")
    axes.dots([(peak_time, underdamped(peak_time))], radius=2.2)
    figure.arrow(
        (axes.paper_x(peak_time), axes.paper_y(1)),
        (axes.paper_x(peak_time), axes.paper_y(underdamped(peak_time)) + 2.5),
        thickness=0.8,
        both_ends=True,
        head_size=3.6,
    )
    axes.text((peak_time + 0.35, 1.42), "overshoot 37%", anchor="start")
    axes.text((6.7, 0.45), "damping ζ = 0.3 (solid), 0.7 (dotted),\n1 (dashed)", anchor="start")
    axes.text((17.9, 1.12), "±5% band", size=7, anchor="end")


@picture()
def pole_positions_and_responses(figure: Figure) -> None:
    """Stable poles lie left of the imaginary axis in s and inside the unit circle in z."""
    figure.polyline([(20, 8), (76, 8), (76, 80), (20, 80)], fill="gray", thickness=0)
    figure.arrow((12, 44), (122, 44), thickness=0.7)
    figure.arrow((76, 84), (76, 5), thickness=0.7)
    figure.text((118, 54), "Re *s*", size=7.3)
    figure.text((81, 11), "Im *s*", size=7.3, anchor="start")

    def pole_mark(x: float, y: float):
        figure.line((x - 2.8, y - 2.8), (x + 2.8, y + 2.8), thickness=1.3)
        figure.line((x - 2.8, y + 2.8), (x + 2.8, y - 2.8), thickness=1.3)

    for x, y in ((36, 44), (58, 26), (58, 62)):
        pole_mark(x, y)
    figure.line((76, 44), (58, 26), thickness=0.6, style="dashed")
    figure.text((49, 74), "stable", size=7.6, bold=True)
    figure.text((100, 74), "unstable", size=7.6, bold=True)
    figure.text((36, 37), "fast", size=7)
    figure.text((54, 20), "oscillating", size=7)
    figure.arrow((136, 44), (256, 44), thickness=0.7)
    figure.arrow((196, 86), (196, 3), thickness=0.7)
    figure.circle((196, 44), 33, fill="gray", thickness=1)
    figure.line((163, 44), (229, 44), thickness=0.7)
    figure.line((196, 11), (196, 77), thickness=0.7)
    figure.text((246, 54), "Re *z*", size=7.3)
    figure.text((201, 8), "Im *z*", size=7.3, anchor="start")
    figure.text((231, 40), "1", size=7.3, anchor="start")
    figure.text((180, 60), "stable", size=7.6, bold=True)
    figure.text((244, 74), "unstable", size=7.6, bold=True)
    sampling_time = 0.02
    for x, y in ((36, 44), (58, 26), (58, 62)):
        z_pole = cexp(complex(x - 76, 44 - y) * sampling_time)
        pole_mark(196 + 33 * z_pole.real, 44 - 33 * z_pole.imag)


@picture()
def gain_and_phase_margins(figure: Figure) -> None:
    """The Bode plot of a loop with enough gain margin but too little phase margin."""
    gain_crossover = FREQUENCIES[np.argmin(abs(MAGNITUDE - 1))]
    phase_margin = 180 + float(np.interp(float(gain_crossover), FREQUENCIES, PHASE))
    gain_axes = Axes(
        figure,
        corner=(38, 5),
        size=(214, 32),
        x_range=(0.1, 30),
        y_range=(-50, 45),
        y_label="gain [dB]",
        x_ticks={0.1: "", 1: "", 10: ""},
        y_ticks=(-40, 0, 40),
        x_logarithmic=True,
    )
    gain_axes.curve(lambda frequency: 20 * log10(abs(open_loop(frequency))))
    gain_axes.horizontal_line(0, thickness=0.6)
    phase_axes = Axes(
        figure,
        corner=(38, 44),
        size=(214, 32),
        x_range=(0.1, 30),
        y_range=(-270, -80),
        y_label="phase [°]",
        x_ticks={0.1: "0.1", 1: "1", 10: "10"},
        y_ticks={-270: "−270", -180: "−180", -90: "−90"},
        x_logarithmic=True,
    )
    phase_axes.polyline(
        [
            (frequency, np.interp(float(frequency), FREQUENCIES, PHASE))
            for frequency in np.logspace(-1, log10(30), 160)
        ]
    )
    phase_axes.horizontal_line(-180, thickness=0.6)
    for frequency in (gain_crossover, PHASE_CROSSOVER):
        figure.line(
            (gain_axes.paper_x(frequency), 5),
            (gain_axes.paper_x(frequency), 76),
            thickness=0.5,
            style="dotted",
        )
    gain_axes.arrow(
        (PHASE_CROSSOVER, 0),
        (PHASE_CROSSOVER, -20 * log10(GAIN_MARGIN)),
        thickness=1.2,
        both_ends=True,
        head_size=3.4,
    )
    phase_axes.arrow(
        (gain_crossover, -180),
        (gain_crossover, -180 + phase_margin),
        thickness=1.2,
        both_ends=True,
        head_size=3.4,
    )
    figure.text(
        (gain_axes.paper_x(PHASE_CROSSOVER) + 4, gain_axes.paper_y(10)),
        f"gain margin {20 * log10(GAIN_MARGIN):.1f} dB",
        size=7,
        anchor="start",
    )
    figure.text(
        (phase_axes.paper_x(gain_crossover) - 4, phase_axes.paper_y(-218)),
        f"phase margin {phase_margin:.0f}°",
        size=7,
        anchor="end",
    )
    figure.text((145, 91), "angular frequency [rad/s]")


@picture()
def nyquist_curves_around_minus_one(figure: Figure) -> None:
    """With low gain the curve leaves the point −1 outside, with too much gain it encloses it."""

    def nyquist_plot(left: float, gain: float, title: str):
        center_x, center_y, radius = left + 84, 44, 26
        figure.arrow((left + 4, center_y), (left + 116, center_y), thickness=0.6)
        figure.arrow((center_x, 82), (center_x, 4), thickness=0.6)
        figure.circle((center_x, center_y), radius, thickness=0.6)
        curve = [
            (
                center_x + radius * gain / LOOP_GAIN * open_loop(frequency).real,
                center_y - radius * gain / LOOP_GAIN * open_loop(frequency).imag,
            )
            for frequency in np.logspace(-1.2, 2, 700)
        ]
        curve = [p for p in curve if left + 3 < p[0] < left + 118 and 3 < p[1] < 80]
        figure.arrow_along(curve, thickness=1.4)
        figure.dot((center_x - radius, center_y), radius=2.6)
        figure.text((left + 60, 91), title, bold=True)
        return (center_x - radius, center_y)

    left_x, left_y = nyquist_plot(4, 4, "stable: −1 stays outside")
    figure.text((left_x - 4, left_y - 5), "−1", anchor="end")
    right_x, right_y = nyquist_plot(138, 18, "gain too high: −1 enclosed")
    figure.text((right_x + 3, right_y + 10), "−1", anchor="start")
    figure.line((131, 8), (131, 84), thickness=0.4, style="dotted")
    assert abs(GAIN_MARGIN * LOOP_GAIN - 9) < 0.01


@picture()
def p_pi_pid_step_responses(figure: Figure) -> None:
    """P control stays off target, PI reaches it but swings, and PID reaches it well damped."""

    def simulate(kp: float, ki: float, kd: float, duration: float = 14, step: float = 0.002):
        # plant 1/(s^2 + 1.2 s + 1), filtered derivative, load step of 0.5 after 8 s
        output = output_rate = integral = 0
        samples = list[Point]()
        filter_time = 0.03
        filtered = 0
        for k in range(int(duration / step)):
            time = k * step
            error = (1 if time >= 0.5 else 0) - output
            derivative = (-output - filtered) / filter_time
            filtered += step * derivative
            integral += ki * error * step
            drive = kp * error + integral + kd * derivative - (0.5 if time > 8 else 0)
            output += step * output_rate
            output_rate += step * (drive - output - 1.2 * output_rate)
            if k % 25 == 0:
                samples.append((time, output))
        return samples

    axes = Axes(
        figure,
        x_range=(0, 14),
        y_range=(0, 1.5),
        x_label="time [s]",
        y_label="output y",
        x_ticks=(0, 5, 10),
        y_ticks=(0, 0.5, 1),
    )
    axes.polyline([(0, 0), (0.5, 0), (0.5, 1), (14, 1)], thickness=0.6)
    proportional, proportional_integral, full_pid = (
        simulate(3, 0, 0),
        simulate(3, 1.6, 0),
        simulate(3, 2.2, 1.8),
    )
    axes.polyline(proportional, thickness=0.9, style="dotted")
    axes.polyline(proportional_integral, thickness=0.9, style="dashed")
    axes.polyline(full_pid, thickness=1.5)
    axes.arrow((8, 1.42), (8, 1.1), thickness=0.7, head_size=4)
    axes.text((8.15, 1.32), "disturbance", anchor="start")
    axes.text((13.9, 0.39), "P (dotted): stays off target", size=7, anchor="end")
    axes.text((13.9, 0.22), "PI (dashed): exact, but swings", size=7, anchor="end")
    axes.text((13.9, 0.05), "PID (solid): exact and damped", size=7, anchor="end")
