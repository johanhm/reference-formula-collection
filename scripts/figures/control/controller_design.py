"""Controller design: loop structures, tuning, limits, compensation and delay."""

from math import sqrt

import numpy as np

from drawing import WIDE, Axes, Figure, LineStyle, Point, picture


@picture(size=WIDE)
def cascade_loops_with_feedforward(figure: Figure) -> None:
    """A fast current loop inside a slow speed loop, with feedforward around both."""
    y = 46
    figure.text((16, y + 3), "*r*", size=9)
    figure.arrow((22, y), (43, y))
    figure.summing_junction((48, y), {"left": "+", "bottom": "−"})
    figure.arrow((53, y), (74, y))
    figure.labeled_box((74, y - 13), "outer PI\n(slow, speed)", size=(62, 26))
    figure.arrow((136, y), (161, y))
    figure.text((147, y - 5), "*i*_{ref}")
    figure.summing_junction((166, y), {"left": "+", "bottom": "−"})
    figure.arrow((171, y), (190, y))
    figure.labeled_box((190, y - 13), "inner PI\n(fast, current)", size=(62, 26))
    figure.arrow((252, y), (273, y))
    figure.summing_junction((278, y), {"left": "+", "top": "+"})
    figure.arrow((283, y), (304, y))
    figure.labeled_box((304, y - 13), "actuator,\nwinding", size=(62, 26), fill="gray")
    figure.arrow((366, y), (402, y))
    figure.summing_junction((407, y), {"left": "+", "top": "−"})
    figure.arrow((412, y), (430, y))
    figure.labeled_box((430, y - 13), "inertia", size=(58, 26), fill="gray")
    figure.arrow((488, y), (530, y))
    figure.text((516, y - 5), "speed")
    figure.arrow_along([(384, y), (384, 80), (166, 80), (166, y + 5)])
    figure.dot((384, y))
    figure.text((275, 76), "measured current", italic=True)
    figure.arrow_along([(506, y), (506, 100), (48, 100), (48, y + 5)])
    figure.dot((506, y))
    figure.text((275, 96), "measured speed", italic=True)
    figure.arrow_along([(30, y), (30, 12), (278, 12), (278, y - 5)])
    figure.dot((30, y))
    figure.labeled_box((120, 3), "feedforward: inverse model", size=(90, 18))
    figure.arrow((407, 14), (407, y - 5))
    figure.text((407, 10), "load disturbance")


def simulate_pid(
    kp: float,
    ki: float,
    kd: float,
    output_limit: float = 1e9,
    anti_windup: bool = False,
    duration: float = 30,
) -> list[tuple[float, float]]:
    """Times and outputs after a set-point step, for the plant 1/((s+1)(0.4s+1)(0.2s+1))."""
    set_point, step = 1.0, 0.005
    state = np.zeros(3)
    integral = 0
    previous_error = set_point
    samples = list[tuple[float, float]]()
    for number in range(int(duration / step)):
        error = set_point - state[2]
        derivative = (error - previous_error) / step if number else 0
        previous_error = error
        wanted = kp * error + ki * integral + kd * derivative
        applied = max(-output_limit, min(output_limit, wanted))
        # anti-windup: stop integrating while the limit holds the drive back
        if not (anti_windup and applied != wanted and ((wanted > 0) == (error > 0))):
            integral += error * step
        change = [
            (applied - state[0]) / 1,
            (state[0] - state[1]) / 0.4,
            (state[1] - state[2]) / 0.2,
        ]
        state = state + step * np.array(change)
        samples.append((number * step, state[2]))
    return samples


@picture()
def pid_tuning_step_responses(figure: Figure) -> None:
    """P leaves an error, PI removes it but is slower, and PID is fast and exact."""
    axes = Axes(
        figure,
        x_range=(0, 12),
        y_range=(0, 1.6),
        x_label="time [s]",
        y_label="output",
        y_ticks=(0, 0.5, 1, 1.5),
    )
    styles: tuple[LineStyle, ...] = ("dotted", "dashed", "solid")
    for index, gains in enumerate(((1.0, 0, 0), (2.2, 1.7, 0), (3.6, 3.0, 1.15))):
        axes.polyline(simulate_pid(*gains, duration=12)[::10], style=styles[index])
    axes.horizontal_line(1, style="dashed", thickness=0.4)
    axes.text((6, 0.22), "P only: error remains (dotted)", anchor="start")
    axes.text((4.6, 1.33), "PI: exact but slower (dashed)", anchor="start")
    axes.text((11.8, 0.75), "PID (solid)", anchor="end")


@picture()
def integrator_windup_and_anti_windup(figure: Figure) -> None:
    """With a limited actuator the integral winds up and overshoots unless it is stopped."""
    axes = Axes(
        figure,
        x_range=(0, 14),
        y_range=(0, 1.7),
        x_label="time [s]",
        y_label="output",
        y_ticks=(0, 0.5, 1, 1.5),
    )
    runs: tuple[tuple[bool, LineStyle], ...] = ((False, "dashed"), (True, "solid"))
    for anti_windup, style in runs:
        axes.polyline(
            simulate_pid(3, 2.6, 0, output_limit=1.25, anti_windup=anti_windup, duration=14)[::10],
            style=style,
        )
    axes.horizontal_line(1, style="dashed", thickness=0.4)
    axes.text((4.4, 1.5), "integral keeps growing at the limit (dashed)", size=7, anchor="start")
    axes.text((5.6, 0.7), "integral stopped (solid)", anchor="start")


@picture()
def lead_and_lag_compensators(figure: Figure) -> None:
    """A lead compensator adds phase, a lag compensator adds gain at low frequencies."""
    for column, (zero, pole, title) in enumerate(
        ((1 / 3, 3, "lead: adds phase"), (3, 1 / 3, "lag: adds low-frequency gain"))
    ):
        gain_axes = Axes(
            figure,
            corner=(32 + 124 * column, 14),
            size=(96, 26),
            x_range=(0.03, 30),
            y_range=(-15, 25) if column == 0 else (-5, 25),
            y_label="dB" if column == 0 else "",
            x_ticks=(),
            y_ticks=(0, 20),
            x_logarithmic=True,
        )

        def compensator(
            frequency: float, *, column: int = column, pole: float = pole, zero: float = zero
        ):
            return (
                (1j * frequency / zero + 1)
                / (1j * frequency / pole + 1)
                * (1 if column == 0 else 9)
            )

        gain_axes.curve(lambda frequency: 20 * np.log10(abs(compensator(frequency))))
        figure.text((80 + 124 * column, 9), title, bold=True)
        phase_axes = Axes(
            figure,
            corner=(32 + 124 * column, 48),
            size=(96, 26),
            x_range=(0.03, 30),
            y_range=(-60, 60),
            x_label="ω/ω_0",
            y_label="phase" if column == 0 else "",
            x_ticks={0.1: "0.1", 1: "1", 10: "10"},
            y_ticks=(-45, 0, 45),
            x_logarithmic=True,
        )
        phase_axes.curve(lambda frequency: np.degrees(np.angle(compensator(frequency))))


@picture()
def root_locus_with_rising_gain(figure: Figure) -> None:
    """The closed-loop poles leave the open-loop poles and cross into the unstable half at K = 48."""
    axes = Axes(
        figure, x_range=(-5, 1), y_range=(-3, 3), x_label="Re s", y_label="Im s", y_ticks=(-2, 0, 2)
    )
    figure.rectangle(
        (axes.paper_x(0), axes.top),
        size=(axes.paper_x(1) - axes.paper_x(0), axes.height),
        fill="light-gray",
        thickness=0,
    )
    gains = np.concatenate([np.linspace(0, 1, 60), np.linspace(1, 60, 500)])
    previous = np.array([-4, -2, 0], complex)
    branches: list[list[Point]] = [[], [], []]
    for gain in gains:
        roots = list(map(complex, np.roots([1, 6, 8, gain])))
        ordered = list[complex]()
        for pole in previous:
            nearest = min(range(len(roots)), key=lambda index: abs(roots[index] - pole))
            ordered.append(roots.pop(nearest))
        previous = np.array(ordered)
        for index in range(3):
            branches[index].append((ordered[index].real, ordered[index].imag))
    for branch in branches:
        axes.polyline([point for point in branch if -5 <= point[0] <= 1], thickness=1.2)
    for pole in (0, -2, -4):
        paper_x = axes.paper_x(pole)
        paper_y = axes.paper_y(0)
        figure.line((paper_x - 3, paper_y - 3), (paper_x + 3, paper_y + 3), thickness=1.2)
        figure.line((paper_x - 3, paper_y + 3), (paper_x + 3, paper_y - 3), thickness=1.2)
    axes.dots([(0, sqrt(8)), (0, -sqrt(8))], radius=2, fill="white")
    axes.text((-0.75, 2.35), "K = 48: limit", anchor="end")
    axes.text((0.5, -1.5), "unstable")
    axes.text((-4.8, 1.6), "× = open-loop poles (K = 0)", anchor="start")


@picture()
def loop_gain_shape(figure: Figure) -> None:
    """A good loop gain is high at low frequencies, falls gently at the crossover and is low at high ones."""
    axes = Axes(
        figure,
        x_range=(0.02, 50),
        y_range=(-60, 60),
        x_label="frequency ω [rad/s]",
        y_label="|L| [dB]",
        x_ticks={0.1: "0.1", 1: "1", 10: "10"},
        y_ticks=(-40, 0, 40),
        x_logarithmic=True,
    )
    axes.curve(
        lambda frequency: (
            20
            * np.log10(
                abs(
                    20
                    * (1j * frequency + 0.3)
                    / (1j * frequency * (1j * frequency + 3) * (1j * frequency / 25 + 1))
                    * 0.6
                )
            )
        )
    )
    axes.horizontal_line(0, thickness=0.5)
    figure.polygon(
        [
            (axes.paper_x(0.02), axes.paper_y(24)),
            (axes.paper_x(0.25), axes.paper_y(24)),
            (axes.paper_x(0.25), axes.top + axes.height),
            (axes.paper_x(0.02), axes.top + axes.height),
        ],
        fill="hatched",
        thickness=0,
    )
    figure.polygon(
        [
            (axes.paper_x(22), axes.top),
            (axes.paper_x(50), axes.top),
            (axes.paper_x(50), axes.paper_y(-22)),
            (axes.paper_x(22), axes.paper_y(-22)),
        ],
        fill="hatched",
        thickness=0,
    )
    axes.text((0.45, 46), "stay above: follow, reject", anchor="start")
    axes.text((18, 28), "stay below: noise,\nmodel error", anchor="end")
    axes.text((1.6, -36), "slope near −20 dB/decade\nat the crossover")


@picture()
def smith_predictor_for_delay(figure: Figure) -> None:
    """A model of the plant without delay gives the controller its answer before the real output arrives."""
    figure.text((8, 33), "*r*", size=9)
    figure.arrow((13, 30), (27, 30))
    figure.summing_junction((32, 30), {"left": "+", "bottom": "−"})
    figure.arrow((37, 30), (52, 30))
    figure.labeled_box((52, 18), "C(s)", size=(36, 24), text_size=8)
    figure.arrow((88, 30), (128, 30))
    figure.labeled_box((128, 18), "G(s) e^{−sτ}", size=(62, 24), fill="gray", text_size=8)
    figure.arrow((190, 30), (246, 30))
    figure.text((250, 24), "*y*", size=9)
    figure.text((159, 12), "plant with delay", italic=True)
    figure.labeled_box((112, 56), "Ĝ(s)(1 − e^{−sτ})", size=(60, 22))
    figure.arrow_along([(104, 30), (104, 67), (112, 67)])
    figure.dot((104, 30))
    figure.arrow_along([(172, 67), (212, 67)])
    figure.summing_junction((217, 67), {"left": "+", "top": "+"})
    figure.arrow_along([(217, 30), (217, 62)])
    figure.dot((217, 30))
    figure.arrow_along([(217, 72), (217, 92), (32, 92), (32, 35)])
    figure.text((142, 88), "model predicts the output without delay", italic=True)
