"""State-space control: feedback, observer, optimal, predictive, nonlinear and robust control."""

from math import cos, exp, pi, sin

import numpy as np
from scipy import linalg, signal

from drawing import Axes, Figure, LineStyle, Point, evenly_spaced, picture

# double integrator: a mass without friction, driven by a force
STATE_MATRIX = np.array([[0, 1], [0, 0]])
INPUT_MATRIX = np.array([[0], [1]])


@picture()
def state_feedback_pole_placement(figure: Figure) -> None:
    """Every state is fed back through the gain K, and N scales the set point."""
    figure.text((8, 33), "*r*", size=9)
    figure.arrow((13, 30), (22, 30))
    figure.labeled_box((22, 19), "*N*", size=(24, 22), text_size=9)
    figure.arrow((46, 30), (61, 30))
    figure.summing_junction((66, 30), {"left": "+", "bottom": "−"})
    figure.arrow((71, 30), (104, 30))
    figure.text((86, 25), "*u*", size=8.5)
    figure.labeled_box((104, 16), "ẋ = *A*x + *B*u", size=(78, 28), fill="gray", text_size=8.5)
    figure.arrow((182, 30), (214, 30))
    figure.labeled_box((214, 19), "*C*", size=(22, 22), text_size=9)
    figure.arrow((236, 30), (256, 30))
    figure.text((249, 25), "*y*", size=8.5)
    figure.arrow_along([(198, 30), (198, 72), (150, 72)])
    figure.dot((198, 30))
    figure.labeled_box((118, 61), "*K*", size=(32, 22), text_size=9)
    figure.arrow_along([(118, 72), (66, 72), (66, 35)])
    figure.text((202, 60), "all states x", anchor="start", italic=True)


@picture()
def state_observer_estimate(figure: Figure) -> None:
    """An observer starts with a wrong estimate and soon follows the true state."""
    axes = Axes(
        figure,
        x_range=(0, 5),
        y_range=(-1.2, 1.4),
        x_label="time [s]",
        y_label="position",
        y_ticks=(-1, 0, 1),
    )
    state, estimate, true_path, estimated_path = (
        np.array([1.0, 0.0]),
        np.array([-1.0, 0.0]),
        list[Point](),
        list[Point](),
    )
    observer_gain = signal.place_poles(
        STATE_MATRIX.T, np.array([[1.0], [0.0]]), [-4, -5]
    ).gain_matrix.T
    for number in range(1000):
        measured = state[0]
        drive = np.array([-1.5 * state[0] - 1.6 * state[1]])
        state, estimate = (
            state + 0.005 * (STATE_MATRIX @ state + INPUT_MATRIX @ drive),
            estimate
            + 0.005
            * (
                STATE_MATRIX @ estimate
                + INPUT_MATRIX @ drive
                + observer_gain @ [measured - estimate[0]]
            ),
        )
        true_path.append((number * 0.005, state[0]))
        estimated_path.append((number * 0.005, estimate[0]))
    axes.polyline(true_path)
    axes.polyline(estimated_path, style="dashed")
    axes.text((1.5, 0.72), "true state", anchor="start")
    axes.text((0.5, -0.85), "estimate starts wrong, then follows (dashed)", anchor="start")


@picture()
def linear_quadratic_input_weights(figure: Figure) -> None:
    """Cheap control effort gives a fast response, expensive effort a gentle one."""
    position_axes = Axes(
        figure,
        corner=(34, 9),
        size=(92, 63),
        x_range=(0, 6),
        y_range=(-0.2, 1.05),
        x_label="time [s]",
        y_label="position",
        x_ticks=(0, 2, 4, 6),
        y_ticks=(0, 0.5, 1),
    )
    effort_axes = Axes(
        figure,
        corner=(166, 9),
        size=(86, 63),
        x_range=(0, 6),
        y_range=(-3.4, 0.6),
        x_label="time [s]",
        y_label="effort u",
        x_ticks=(0, 2, 4, 6),
        y_ticks=(-3, -2, -1, 0),
    )
    styles: tuple[LineStyle, ...] = ("solid", "dashed", "dotted")
    for index, input_weight in enumerate((0.1, 1, 10)):
        gain = (
            INPUT_MATRIX.T
            @ linalg.solve_continuous_are(
                STATE_MATRIX, INPUT_MATRIX, np.diag([1, 0]), np.array([[input_weight]])
            )
            / input_weight
        )
        state = np.array([1.0, 0.0])
        positions, efforts = list[Point](), list[Point]()
        for number in range(1200):
            drive = -(gain @ state)
            positions.append((number * 0.005, state[0]))
            efforts.append((number * 0.005, drive[0]))
            state = state + 0.005 * (STATE_MATRIX @ state + INPUT_MATRIX @ drive)
        position_axes.polyline(positions, style=styles[index])
        effort_axes.polyline(efforts, style=styles[index])
    effort_axes.text((1.6, -1.5), "R = 0.1 solid\nR = 1 dashed\nR = 10 dotted", anchor="start")


@picture()
def model_predictive_horizon(figure: Figure) -> None:
    """At each step the controller plans inputs over a horizon under a limit and uses only the first."""
    axes = Axes(
        figure,
        x_range=(-5, 10),
        y_range=(0, 1.25),
        x_label="time steps",
        y_label="output",
        x_ticks={-5: "past", 0: "now", 10: "horizon"},
        y_ticks=(),
    )
    figure.rectangle(
        (axes.paper_x(0), axes.top),
        size=(axes.paper_x(10) - axes.paper_x(0), axes.height),
        fill="light-gray",
        thickness=0,
    )
    axes.horizontal_line(1.0, style="dashed")
    axes.text((-4.8, 0.88), "target", anchor="start")
    axes.horizontal_line(1.14, thickness=0.6)
    figure.rectangle(
        (axes.paper_x(-5), axes.paper_y(1.25)),
        size=(axes.width, axes.paper_y(1.14) - axes.paper_y(1.25)),
        fill="hatched",
        thickness=0,
    )
    axes.polyline(
        [(step, 0.12 + 0.27 * ((step + 5) / 5) ** 1.5) for step in evenly_spaced(-5, 0, 20)],
        thickness=1.3,
    )
    axes.dots([(step, 1 - 0.61 * exp(-step * 0.42)) for step in range(11)], radius=1.8)
    planned = (0.75, 0.75, 0.52, 0.4, 0.34, 0.3, 0.3, 0.3, 0.3, 0.3)
    figure.polyline(
        [
            p
            for step, value in enumerate(planned)
            for p in (
                (axes.paper_x(step), axes.paper_y(value * 0.6)),
                (axes.paper_x(step + 1), axes.paper_y(value * 0.6)),
            )
        ],
        thickness=1,
    )
    axes.text((9.8, 0.3), "planned inputs: use only the first", anchor="end")
    axes.text((3.2, 0.66), "predicted outputs", anchor="start")
    axes.text((9.8, 1.165), "limit", anchor="end", bold=True, white_background=True)


@picture()
def lyapunov_energy_level_sets(figure: Figure) -> None:
    """Every path of a damped oscillator crosses the energy levels inwards and ends at the origin."""
    axes = Axes(
        figure,
        corner=(34, 6),
        size=(100, 66),
        x_range=(-2, 2),
        y_range=(-2, 2),
        x_label="x_1",
        y_label="x_2",
        x_ticks=(-1, 0, 1),
        y_ticks=(-1, 0, 1),
    )
    for level in (0.5, 1, 1.5):
        figure.polyline(
            [
                (axes.paper_x(level * cos(angle)), axes.paper_y(level * 1.15 * sin(angle)))
                for angle in evenly_spaced(0, 2 * pi, 80)
            ],
            thickness=0.5,
            style="dashed",
        )
    state = np.array([1.55, 0.9])
    path = list[Point]()
    for _ in range(1600):
        path.append((state[0], state[1]))
        state = state + 0.01 * np.array([state[1], -1.3 * state[0] - 0.55 * state[1]])
    axes.polyline(path, thickness=1.2)
    axes.dots([(0, 0)], radius=2)
    figure.text((148, 24), "dashed: levels of constant *V*", anchor="start")
    figure.text(
        (148, 40), "every path crosses them inwards,\nso it must end at the origin", anchor="start"
    )
    figure.text((148, 70), "like energy lost to friction", anchor="start", italic=True)


@picture()
def sliding_mode_phase_plane(figure: Figure) -> None:
    """The state is first driven to a line and then slides along it to zero."""
    axes = Axes(
        figure,
        x_range=(-2, 2),
        y_range=(-2, 2),
        x_label="error e",
        y_label="rate of error",
        x_ticks=(-1, 0, 1),
        y_ticks=(-1, 0, 1),
    )
    axes.curve(lambda error: -1.2 * error, style="dashed")
    state = np.array([-1.7, 0.4])
    path = list[Point]()
    for _ in range(5000):
        path.append((state[0], state[1]))
        surface = state[1] + 1.2 * state[0]
        state = state + 0.002 * np.array(
            [state[1], -1.2 * state[1] - 3.2 * (1 if surface > 0 else -1 if surface < 0 else 0)]
        )
    axes.polyline(path[::3], thickness=1)
    axes.dots([path[0], (0, 0)], radius=2)
    axes.text((0.75, -0.45), "surface *s* = 0", anchor="start")
    axes.text((-1.05, 1.6), "1 reach the surface", anchor="start")
    axes.text((-0.4, 1.0), "2 slide to zero", anchor="start")


@picture()
def small_gain_uncertainty_loop(figure: Figure) -> None:
    """The uncertainty is drawn as a separate block around the known closed loop."""
    figure.labeled_box((90, 8), "uncertainty Δ,  ‖Δ‖ ≤ 1", size=(82, 22), fill="gray")
    figure.labeled_box((90, 46), "closed loop *M*(s)", size=(82, 24), text_size=8)
    figure.arrow_along([(172, 19), (206, 19), (206, 52), (172, 52)])
    figure.arrow_along([(90, 52), (56, 52), (56, 19), (90, 19)])
    figure.arrow((236, 64), (172, 64))
    figure.text((240, 60), "*w*", size=9)
    figure.arrow((90, 64), (26, 64))
    figure.text((20, 60), "*z*", size=9)
    figure.text(
        (131, 86), "disturbance *w* in, error *z* out: keep the worst-case gain small", italic=True
    )


@picture()
def gain_schedule_over_tank_level(figure: Figure) -> None:
    """A slow outer path changes the gains of the ordinary control loop."""
    figure.text((8, 63), "*r*", size=9)
    figure.arrow((14, 60), (62, 60))
    figure.labeled_box((62, 48), "controller", size=(52, 24), text_size=8)
    figure.arrow((114, 60), (146, 60))
    figure.text((130, 55), "*u*", size=8.5)
    figure.labeled_box((146, 48), "plant", size=(46, 24), fill="gray", text_size=8)
    figure.arrow((192, 60), (252, 60))
    figure.text((246, 54), "*y*", size=9)
    figure.labeled_box((62, 8), "adjustment", size=(52, 22), text_size=8)
    figure.arrow_along([(88, 30), (88, 48)])
    figure.text((93, 42), "gains", anchor="start")
    figure.arrow_along([(222, 60), (222, 19), (114, 19)])
    figure.dot((222, 60))
    figure.text((168, 14), "operating point or model error", italic=True)
    figure.arrow_along([(222, 60), (222, 88), (76, 88), (76, 72)])
