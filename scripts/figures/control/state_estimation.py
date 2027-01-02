"""State estimation: Kalman filters, complementary filter, particle filter and LQG."""

from collections.abc import Iterable
from math import exp, sqrt

import numpy as np

from drawing import TALL, Axes, Figure, Gray, Point, evenly_spaced, picture
from drawing.uncertainty import normal_density


@picture(size=TALL)
def kalman_filter_predict_update(figure: Figure) -> None:
    """The predict and update cycle, two beliefs merging into a sharper one, and a tracked position."""
    rng = np.random.default_rng(2)
    figure.text((132, 10), "The cycle", size=9, bold=True)
    figure.labeled_box((18, 20), "", size=(228, 66), fill="light-gray", corner_radius=5)
    figure.text((132, 32), "1  Predict: move the belief with the model", size=8.5, bold=True)
    figure.text((132, 49), "x̂^{−} = *F* x̂ + *B* u", size=9.5)
    figure.text((132, 65), "*P*^{−} = *F P F*^T + *Q*", size=9.5)
    figure.text((132, 80), "uncertainty grows by the process noise *Q*", italic=True)
    figure.labeled_box((18, 122), "", size=(228, 98), corner_radius=5)
    figure.text((132, 134), "2  Update: correct it with the measurement z", size=8.5, bold=True)
    figure.text((132, 151), "*K* = *P*^{−}*H*^T (*H P*^{−}*H*^T + *R*)^{−1}", size=9.5)
    figure.text((132, 168), "x̂ = x̂^{−} + *K* (z − *H* x̂^{−})", size=9.5)
    figure.text((132, 184), "*P* = (*I* − *K H*) *P*^{−}", size=9.5)
    figure.text(
        (132, 198),
        "*K* near 0: trust the model.  *K* near *H*^{−1}: trust the sensor.",
        italic=True,
    )
    figure.text((132, 212), "uncertainty shrinks", italic=True)
    figure.arrow((96, 86), (96, 122), thickness=1.4)
    figure.arrow((168, 122), (168, 86), thickness=1.4)
    figure.text((90, 107), "prediction", anchor="end")
    figure.text((174, 107), "next step", anchor="start")
    figure.text((132, 238), "Example values for one dimension", size=8.5, bold=True)
    figure.text((132, 252), "prediction 20.0 ± 2.0, sensor 23.0 ± 1.0 (standard deviations)")
    figure.text((132, 265), "*K* = 4 / (4 + 1) = 0.8")
    figure.text(
        (132, 278), "result 20 + 0.8 · 3 = 22.4 ± 0.89: better than either source", bold=True
    )
    figure.line((262, 6), (262, 292), thickness=0.5)
    figure.text((404, 10), "Two beliefs become one sharper belief", size=9, bold=True)

    belief_axes = Axes(
        figure,
        corner=(296, 20),
        size=(226, 92),
        x_range=(13, 28),
        y_range=(0, 0.5),
        x_label="measured quantity",
        y_label="belief",
        x_ticks=(15, 20, 25),
        y_ticks=(),
    )
    belief_axes.fill_area(
        [(state, normal_density(state, 22.4, sqrt(0.8))) for state in evenly_spaced(18, 27, 80)]
    )
    belief_axes.curve(lambda state: normal_density(state, 20, 2), style="dashed")
    belief_axes.curve(lambda state: normal_density(state, 23, 1), style="dotted")
    belief_axes.curve(lambda state: normal_density(state, 22.4, sqrt(0.8)))
    belief_axes.text((16.8, 0.15), "prediction", size=7.5, anchor="end")
    belief_axes.text((24.6, 0.24), "measurement", size=7.5, anchor="start")
    belief_axes.text((21.0, 0.42), "combined", size=7.5, anchor="end")
    figure.text((404, 152), "Tracking a car: position from a noisy sensor", size=9, bold=True)
    track_axes = Axes(
        figure,
        corner=(296, 162),
        size=(226, 104),
        x_range=(0, 40),
        y_range=(-6, 90),
        x_label="time step",
        y_label="position [m]",
        x_ticks=(0, 10, 20, 30, 40),
        y_ticks=(0, 40, 80),
    )
    dt = 1.0
    transition = np.array([[1, dt], [0, 1]])
    measurement = np.array([[1.0, 0]])
    process_noise = 0.06 * np.array([[dt**4 / 4, dt**3 / 2], [dt**3 / 2, dt**2]])
    sensor_variance = 36.0
    state = np.array([0.0, 2.0])
    estimate, covariance = np.array([0.0, 0.0]), np.diag([100.0, 25.0])
    truth, measurements, estimates, half_widths = (
        list[Point](),
        list[Point](),
        list[Point](),
        list[float](),
    )
    for step in range(41):
        if step:  # the car moves, and the filter predicts where to
            state = transition @ state + np.array([0.5, 1]) * rng.normal(0, 0.24)
            estimate = transition @ estimate
            covariance = transition @ covariance @ transition.T + process_noise
        reading = state[0] + rng.normal(0, 6)
        innovation_variance = (measurement @ covariance @ measurement.T)[0, 0] + sensor_variance
        gain = (covariance @ measurement.T)[:, 0] / innovation_variance
        estimate = estimate + gain * (reading - estimate[0])
        covariance = (np.eye(2) - np.outer(gain, measurement[0])) @ covariance
        truth.append((step, state[0]))
        measurements.append((step, reading))
        estimates.append((step, estimate[0]))
        half_widths.append(1.96 * sqrt(covariance[0, 0]))
    figure.polygon(
        [
            (track_axes.paper_x(step), track_axes.paper_y(min(value + half_width, 90)))
            for (step, value), half_width in zip(estimates, half_widths)
        ]
        + [
            (track_axes.paper_x(step), track_axes.paper_y(max(value - half_width, -6)))
            for (step, value), half_width in reversed(list(zip(estimates, half_widths)))
        ],
        fill=Gray("#e2e2e2"),
        thickness=0,
    )
    track_axes.polyline(truth, thickness=0.8, style="dashed")
    track_axes.dots([p for p in measurements if -6 < p[1] < 90], radius=1.5, fill="white")
    track_axes.polyline(estimates, thickness=1.3)
    track_axes.text((1, 80), "circles: measurements", size=7.5, anchor="start")
    track_axes.text((1, 71), "solid: estimate, dashed: truth", size=7.5, anchor="start")
    track_axes.text((39, 4), "gray: 95% range", size=7.5, anchor="end")

    def typical_error(points: Iterable[Point]):
        # the first five steps, where the filter still settles, are left out
        return sqrt(np.mean([(p[1] - q[1]) ** 2 for p, q in zip(points, truth)][5:]))

    figure.text(
        (404, 295),
        f"typical error: sensor {typical_error(measurements):.1f} m, filter {typical_error(estimates):.1f} m; the speed is estimated as well",
    )


@picture()
def complementary_filter_tilt_angle(figure: Figure) -> None:
    """The gyroscope passes through a high-pass and the accelerometer through a low-pass filter."""
    figure.text((6, 25), "gyro rate", anchor="start")
    figure.arrow((44, 22), (62, 22))
    figure.labeled_box((62, 11), "∫ dt", size=(34, 22), text_size=8)
    figure.arrow((96, 22), (116, 22))
    figure.labeled_box((116, 11), "high-pass", size=(58, 22), text_size=8)
    figure.arrow_along([(174, 22), (206, 22), (206, 42)])
    figure.text((6, 73), "accelerometer", anchor="start")
    figure.arrow((58, 70), (116, 70))
    figure.labeled_box((116, 59), "low-pass", size=(58, 22), text_size=8)
    figure.arrow_along([(174, 70), (206, 70), (206, 52)])
    figure.summing_junction((206, 47))
    figure.arrow((211, 47), (250, 47))
    figure.text((232, 42), "angle", size=8)
    figure.text((145, 45), "both with the same τ", italic=True)
    figure.text((80, 45), "drifts slowly", size=7, italic=True)
    figure.text((80, 91), "noisy, but right on average", size=7, italic=True)


@picture()
def linearised_and_sigma_point_uncertainty(figure: Figure) -> None:
    """An extended Kalman filter uses the tangent at the estimate, an unscented one sends points through the curve."""
    axes = Axes(
        figure,
        x_range=(-2, 3),
        y_range=(-1, 4.4),
        x_label="state x",
        y_label="measurement h(x)",
        y_ticks=(0, 2, 4),
    )

    def measurement(x: float):
        return 0.45 * x * x + 0.4 * x

    axes.curve(measurement)
    axes.curve(
        lambda x: measurement(1.2) + (0.9 * 1.2 + 0.4) * (x - 1.2),
        from_x=-0.2,
        to_x=2.9,
        style="dashed",
    )
    axes.dots([(1.2, measurement(1.2))], radius=2.2)
    for x in (0.3, 1.2, 2.1):
        axes.dots([(x, -0.7)], radius=2, fill="white")
        figure.arrow(
            (axes.paper_x(x), axes.paper_y(-0.55)),
            (axes.paper_x(x), axes.paper_y(measurement(x)) + 3),
            thickness=0.5,
            style="dotted",
            head_size=3,
        )
    axes.text((-1.9, 3.3), "EKF: straight line at the\nestimate (dashed)", anchor="start")
    axes.text((-0.2, -0.8), "UKF: send chosen points", anchor="end")


@picture()
def particle_filter_resampling(figure: Figure) -> None:
    """Particles are moved, weighted and resampled, and two possible positions remain."""
    rng = np.random.default_rng(2)
    particles = rng.normal(0, 1, 70)
    for stage, top in (("move", 16), ("weigh", 44), ("resample", 72)):
        figure.text((8, top + 8), stage, size=8, anchor="start", bold=True)
        figure.line((56, top + 10), (252, top + 10), thickness=0.5)

    def paper_x(value: float):
        return 152 + 30 * value

    def likelihood(value: float):
        return exp(-(((value - 1.1) / 0.35) ** 2) / 2) + 0.75 * exp(
            -(((value + 1.2) / 0.3) ** 2) / 2
        )

    weights = np.array([likelihood(value) for value in particles]) + 1e-6
    for value, weight in zip(particles, weights):
        figure.dot((paper_x(value), 21), radius=1.3)
        figure.circle((paper_x(value), 50), 0.5 + 3 * weight, fill="gray", thickness=0.5)
    for value in rng.choice(particles, 70, p=weights / weights.sum()):
        figure.dot((paper_x(value + rng.normal(0, 0.07)), 77 + rng.uniform(-3, 3)), radius=1.3)
    figure.polyline(
        [(paper_x(value), 40 - 8 * likelihood(value)) for value in evenly_spaced(-3, 3, 100)],
        thickness=0.7,
        style="dashed",
    )


@picture()
def lqg_estimator_and_gain(figure: Figure) -> None:
    """A Kalman filter estimates the state and the gain K acts on the estimate."""
    figure.labeled_box((150, 10), "plant", size=(60, 24), fill="gray", text_size=8)
    figure.labeled_box((150, 58), "Kalman filter", size=(60, 24))
    figure.labeled_box((50, 58), "gain −*K*", size=(56, 24), text_size=8)
    figure.arrow_along([(210, 22), (238, 22), (238, 70), (210, 70)])
    figure.text((228, 17), "*y*", size=8.5)
    figure.arrow((150, 70), (106, 70))
    figure.text((128, 65), "x̂", size=9)
    figure.arrow_along([(50, 70), (26, 70), (26, 22), (150, 22)])
    figure.text((86, 17), "*u*", size=8.5)
    figure.arrow_along([(130, 22), (130, 48), (166, 48), (166, 58)], thickness=0.7, style="dashed")
    figure.dot((130, 22))
    figure.arrow((180, 1), (180, 10), thickness=0.7)
    figure.text((186, 7), "noise", size=7, anchor="start")
