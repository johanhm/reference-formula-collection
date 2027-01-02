"""System identification: fitting models to measured data and checking them."""

from cmath import exp as cexp
from math import exp, log10, pi, sqrt

import numpy as np
from numpy.typing import NDArray

from drawing import Axes, Figure, Point, evenly_spaced, picture


@picture()
def state_space_block_diagram(figure: Figure) -> None:
    """The state is integrated and fed back through A, and D bypasses it."""
    y = 40
    figure.arrow((4, y), (22, y))
    figure.text((9, y - 5), "*u*", size=8)
    figure.labeled_box((22, y - 9), "*B*", size=(22, 18), fill="gray", text_size=8)
    figure.arrow((44, y), (65, y))
    figure.summing_junction((70, y))
    figure.arrow((75, y), (104, y))
    figure.text((89, y - 5), "*ẋ*", size=8)
    figure.labeled_box((104, y - 11), "∫ d*t*", size=(26, 22), text_size=8)
    figure.arrow((130, y), (176, y))
    figure.text((143, y - 5), "*x*", size=8)
    figure.labeled_box((176, y - 9), "*C*", size=(22, 18), fill="gray", text_size=8)
    figure.arrow((198, y), (219, y))
    figure.summing_junction((224, y))
    figure.arrow((229, y), (256, y))
    figure.text((249, y - 5), "*y*", size=8)
    figure.dot((154, y), radius=1.7)
    figure.arrow_along([(154, y), (154, 74), (129, 74)])
    figure.labeled_box((105, 65), "*A*", size=(24, 18), fill="gray", text_size=8)
    figure.arrow_along([(105, 74), (70, 74), (70, y + 5)])
    figure.dot((14, y), radius=1.7)
    figure.arrow_along([(14, y), (14, 13), (105, 13)])
    figure.labeled_box((105, 4), "*D*", size=(24, 18), fill="gray", text_size=8)
    figure.arrow_along([(129, 13), (224, 13), (224, y - 5)])
    figure.text((212, 76), "state *x*: the memory\nof the system", size=7.3, italic=True)


@picture()
def least_squares_line_and_projection(figure: Figure) -> None:
    """The best line makes the squared errors smallest, which puts the error at a right angle to the model."""
    inputs = np.array([0.5, 1.2, 1.8, 2.9, 3.6, 4.4, 5.3, 6.1, 7.0, 7.6])
    outputs = (
        0.8 + 0.55 * inputs + np.array([0.5, -0.45, 0.55, -0.5, 0.1, 0.62, -0.55, 0.15, 0.45, -0.4])
    )
    regressors = np.column_stack([np.ones_like(inputs), inputs])
    estimate = np.linalg.lstsq(regressors, outputs, rcond=None)[0]
    residuals = outputs - regressors @ estimate
    assert np.allclose(regressors.T @ residuals, 0)
    axes = Axes(
        figure,
        corner=(34, 9),
        size=(110, 63),
        x_range=(0, 8),
        y_range=(0, 6),
        x_label="input u",
        y_label="output y",
        x_ticks=(0, 2, 4, 6, 8),
        y_ticks=(0, 2, 4, 6),
    )
    axes.curve(lambda value_u: estimate[0] + estimate[1] * value_u, thickness=1.4)
    for value_u, value_y in zip(inputs, outputs):
        axes.line(
            (value_u, value_y),
            (value_u, estimate[0] + estimate[1] * value_u),
            thickness=0.8,
            style="dashed",
        )
        figure.circle((axes.paper_x(value_u), axes.paper_y(value_y)), 2, fill="black", thickness=0)
    figure.polygon([(160, 78), (238, 78), (256, 56), (178, 56)], fill="gray", thickness=0.8)
    figure.arrow((178, 70), (236, 64), thickness=1.3)
    figure.arrow((178, 70), (236, 16), thickness=1.3)
    figure.arrow((236, 64), (236, 19), style="dashed", head_size=4)
    figure.polyline([(230.5, 64.6), (230.5, 59), (236, 58.4)], thickness=0.6)
    figure.text((200, 38), "y", size=8.5, bold=True)
    figure.text((212, 75), "Φ*θ*", size=8)
    figure.text((240, 41), "error", size=7.3, anchor="start")
    figure.text((205, 90), "shortest error is at a right angle", size=7, italic=True)


@picture()
def weighted_and_ridge_fits(figure: Figure) -> None:
    """With two almost equal inputs, a ridge penalty pulls the wild estimates together."""
    rng = np.random.default_rng(11)
    first_input = rng.normal(0, 1, 25)
    second_input = first_input + rng.normal(0, 0.12, 25)
    inputs = np.column_stack([first_input, second_input])
    outputs = inputs @ np.array([1.0, 0.5]) + rng.normal(0, 0.35, 25)

    def ridge_estimate(penalty: float):
        return np.linalg.solve(inputs.T @ inputs + penalty * np.eye(2), inputs.T @ outputs)

    axes = Axes(
        figure,
        x_range=(0.001, 1000),
        y_range=(-1.5, 3),
        x_label="λ, relative scale",
        y_label="parameters θ",
        x_ticks={0.001: "0.001", 0.1: "0.1", 10: "10", 1000: "1000"},
        y_ticks=(-1, 0, 1, 2, 3),
        x_logarithmic=True,
    )
    axes.horizontal_line(0, thickness=0.5)
    penalties = np.logspace(-3, 3, 200)
    axes.polyline([(penalty, ridge_estimate(penalty)[0]) for penalty in penalties])
    axes.polyline([(penalty, ridge_estimate(penalty)[1]) for penalty in penalties], style="dashed")
    axes.horizontal_line(1, style="dotted", thickness=0.6)
    axes.horizontal_line(0.5, style="dotted", thickness=0.6)


@picture()
def arx_model_block_diagram(figure: Figure) -> None:
    """An ARX model as blocks, and one row of the table built from old outputs and inputs."""
    figure.arrow((4, 27), (26, 27))
    figure.text((9, 22), "*u*_k", size=8)
    figure.labeled_box((26, 17), "delay *d*", size=(34, 20), text_size=7.3)
    figure.arrow((60, 27), (82, 27))
    figure.labeled_box((82, 17), "*B*(*z*)", size=(28, 20), fill="gray")
    figure.arrow((110, 27), (137, 27))
    figure.summing_junction((142, 27))
    figure.arrow((147, 27), (172, 27))
    figure.labeled_box((172, 14), "1 / *A*(*z*)", size=(42, 26), fill="gray")
    figure.arrow((214, 27), (256, 27))
    figure.text((247, 22), "*y*_k", size=8)
    figure.arrow((142, 6), (142, 22))
    figure.text((148, 11), "noise *e*_k", anchor="start")
    figure.text((4, 60), "one row of the table:", anchor="start", bold=True)
    figure.text((4, 76), "*y*_7", size=8, anchor="start")
    figure.text((20, 76), "=", size=8)
    for column, label in enumerate(("−*y*_6", "−*y*_5", "*u*_4", "*u*_3")):
        figure.rectangle(
            (30 + 32 * column, 66),
            size=(32, 15),
            fill="gray" if column < 2 else "white",
            thickness=0.8,
        )
        figure.text((46 + 32 * column, 76), label, size=8)
    figure.text((162, 76), "·  [*a*_1  *a*_2  *b*_0  *b*_1]", size=8, anchor="start")
    figure.text((62, 91), "old outputs", size=7, italic=True)
    figure.text((126, 91), "old inputs, *d* = 3", size=7, italic=True)


@picture()
def first_order_fit_to_step_samples(figure: Figure) -> None:
    """A first-order model fitted to noisy samples follows the measured steps."""
    rng = np.random.default_rng(3)
    sampling_time, time_constant, static_gain = 0.5, 2.0, 1.5
    pole = exp(-sampling_time / time_constant)
    input_weight = static_gain * (1 - pole)
    count = 41
    input_signal = np.array([0] * 4 + [1] * 14 + [0.3] * 11 + [0.8] * 12)
    true_output = [0.0]
    for k in range(count - 1):
        true_output.append(pole * true_output[-1] + input_weight * input_signal[k])
    measured = np.array(true_output) + rng.normal(0, 0.035, count)
    regressors = np.column_stack([measured[:-1], input_signal[:-1]])
    fitted_pole, fitted_weight = np.linalg.lstsq(regressors, measured[1:], rcond=None)[0]
    fitted_time_constant, fitted_gain = (
        -sampling_time / np.log(fitted_pole),
        fitted_weight / (1 - fitted_pole),
    )
    axes = Axes(
        figure,
        x_range=(0, 20),
        y_range=(0, 1.75),
        x_label="time [s]",
        y_label="u, y",
        x_ticks=(0, 5, 10, 15, 20),
        y_ticks=(0, 0.5, 1, 1.5),
    )
    axes.polyline(
        [
            (time, input_signal[min(count - 1, int(time / sampling_time + 1e-9))])
            for time in evenly_spaced(0, 20, 800)
        ],
        thickness=0.8,
        style="dashed",
    )
    model_output = [0.0]
    for k in range(count - 1):
        model_output.append(fitted_pole * model_output[-1] + fitted_weight * input_signal[k])
    axes.polyline([(k * sampling_time, v) for k, v in enumerate(model_output)], thickness=1.2)
    axes.dots([(k * sampling_time, max(0, v)) for k, v in enumerate(measured)], radius=1.6)
    axes.text(
        (9.4, 1.5),
        f"fit: τ = {fitted_time_constant:.1f} s, *K* = {fitted_gain:.2f}",
        anchor="start",
    )
    axes.text((14.7, 0.12), "input *u* (dashed)", size=7, anchor="start")


@picture()
def recursive_least_squares_convergence(figure: Figure) -> None:
    """Forgetting old samples lets the estimate follow a parameter that jumps."""

    def estimate_gain(forgetting: float):
        rng = np.random.default_rng(5)
        covariance, estimate, history = 100.0, 0.0, list[Point]()
        for k in range(200):
            regressor = rng.normal()
            true_gain = 1 if k < 90 else 1.8
            output = true_gain * regressor + rng.normal(0, 0.35)
            correction = covariance * regressor / (forgetting + regressor * covariance * regressor)
            estimate += correction * (output - regressor * estimate)
            covariance = (covariance - correction * regressor * covariance) / forgetting
            history.append((k, max(0, min(2.4, estimate))))
        return history

    axes = Axes(
        figure,
        x_range=(0, 200),
        y_range=(0, 2.4),
        x_label="sample k",
        y_label="estimate θ",
        x_ticks=(0, 50, 100, 150, 200),
        y_ticks=(0, 1, 2),
    )
    axes.polyline([(0, 1), (90, 1), (90, 1.8), (200, 1.8)], thickness=0.6)
    axes.polyline(estimate_gain(1.0), thickness=1.2, style="dashed")
    axes.polyline(estimate_gain(0.92), thickness=1.2)
    axes.text((104, 0.45), "λ = 0.92 (solid): follows, noisier", anchor="start")
    axes.text((104, 0.15), "λ = 1 (dashed): never forgets", anchor="start")
    axes.text((4, 2.05), "true value (thin) jumps at *k* = 90", anchor="start")


@picture()
def measured_frequency_response_and_coherence(figure: Figure) -> None:
    """The measured frequency response lies on the true one where the coherence is high."""
    rng = np.random.default_rng(3)
    record_length, records = 256, 60
    sample_rate = 100.0
    window = np.hanning(record_length)
    excitation = rng.normal(0, 1, record_length * records)
    pole = exp(-2 * pi * 5 / sample_rate)
    output = np.zeros(record_length * records)
    for k in range(1, record_length * records):
        output[k] = pole * output[k - 1] + (1 - pole) * excitation[k - 1]
    measured = output + rng.normal(0, 0.12, record_length * records)
    input_power = np.zeros(record_length // 2 + 1)
    output_power = np.zeros_like(input_power)
    cross_power = np.zeros(record_length // 2 + 1, dtype=complex)
    for record in range(records):
        input_spectrum = np.fft.rfft(
            window * excitation[record * record_length : (record + 1) * record_length]
        )
        output_spectrum = np.fft.rfft(
            window * measured[record * record_length : (record + 1) * record_length]
        )
        input_power = input_power + abs(input_spectrum) ** 2
        output_power = output_power + abs(output_spectrum) ** 2
        cross_power = cross_power + np.conj(input_spectrum) * output_spectrum
    frequencies = np.fft.rfftfreq(record_length, 1 / sample_rate)
    response = cross_power / input_power
    coherence = abs(cross_power) ** 2 / input_power / output_power

    def true_magnitude(frequency: float):
        return abs((1 - pole) / (cexp(2j * pi * frequency / sample_rate) - pole))

    gain_axes = Axes(
        figure,
        corner=(34, 9),
        size=(92, 63),
        x_range=(0.5, 50),
        y_range=(-30, 5),
        x_label="frequency [Hz]",
        y_label="|G| [dB]",
        x_ticks={1: "1", 10: "10", 50: "50"},
        y_ticks=(-20, 0),
        x_logarithmic=True,
    )
    gain_axes.curve(lambda frequency: 20 * log10(true_magnitude(frequency)), thickness=1.3)
    gain_axes.dots(
        [
            (frequency, 20 * log10(abs(value)))
            for frequency, value in list(zip(frequencies, response))[2:14:2]
            + list(zip(frequencies, response))[14:-1:7]
        ],
        radius=1.6,
    )
    gain_axes.text((0.6, -20), "true (line),\nmeasured (dots)", size=7, anchor="start")
    coherence_axes = Axes(
        figure,
        corner=(162, 9),
        size=(92, 63),
        x_range=(0.5, 50),
        y_range=(0, 1.08),
        x_label="frequency [Hz]",
        y_label="coherence",
        x_ticks={1: "1", 10: "10", 50: "50"},
        y_ticks=(0, 0.5, 1),
        x_logarithmic=True,
    )
    coherence_axes.polyline(list(zip(frequencies[2:], coherence[2:])), thickness=1.2)
    coherence_axes.text((0.6, 0.3), "low: noise\nor nonlinear", size=7, anchor="start")


@picture()
def validation_residuals_on_new_data(figure: Figure) -> None:
    """Too many parameters fit the noise, and good residuals show no correlation with themselves."""
    residual_rng = np.random.default_rng(3)
    data_rng = np.random.default_rng(8)
    training_x = np.sort(data_rng.uniform(0, 1, 14))
    new_x = np.sort(data_rng.uniform(0.03, 0.97, 200))

    def true_curve(x: NDArray[np.float64]) -> NDArray[np.float64]:
        return np.sin(2 * pi * x)

    training_y, new_y = (
        true_curve(training_x) + data_rng.normal(0, 0.2, 14),
        true_curve(new_x) + data_rng.normal(0, 0.2, 200),
    )
    training_error, new_error = list[Point](), list[Point]()
    for degree in range(1, 10):
        polynomial = np.polynomial.Chebyshev.fit(training_x, training_y, degree)
        training_error.append((degree, sqrt(np.mean((polynomial(training_x) - training_y) ** 2))))
        new_error.append((degree, min(1.2, sqrt(np.mean((polynomial(new_x) - new_y) ** 2)))))
    error_axes = Axes(
        figure,
        corner=(34, 9),
        size=(92, 63),
        x_range=(0.5, 9.5),
        y_range=(0, 1),
        x_label="polynomial degree",
        y_label="RMSE",
        x_ticks=(2, 4, 6, 8),
        y_ticks=(0, 0.5, 1),
    )
    error_axes.polyline(training_error, thickness=0.9, style="dashed")
    error_axes.polyline([p for p in new_error if p[1] <= 1], thickness=1.4)
    error_axes.dots([p for p in new_error if p[1] <= 1], radius=1.8)
    error_axes.text((1.2, 0.82), "new data (solid),\ntraining data", size=7, anchor="start")
    residuals = residual_rng.normal(0, 1, 200)
    autocorrelation = np.array(
        [np.dot(residuals[: 200 - shift], residuals[shift:]) for shift in range(16)],
        dtype=np.float64,
    )
    autocorrelation /= autocorrelation[0]
    correlation_axes = Axes(
        figure,
        corner=(162, 9),
        size=(92, 63),
        x_range=(-0.7, 15.7),
        y_range=(-0.4, 1.08),
        x_label="shift l",
        y_label="residual ACF",
        x_ticks=(0, 5, 10, 15),
        y_ticks=(0, 0.5, 1),
        grid=False,
    )
    figure.rectangle(
        (correlation_axes.paper_x(-0.7), correlation_axes.paper_y(0.139)),
        size=(
            correlation_axes.width,
            correlation_axes.paper_y(-0.139) - correlation_axes.paper_y(0.139),
        ),
        fill="gray",
        thickness=0,
    )
    correlation_axes.horizontal_line(0, thickness=0.5)
    for shift, value in enumerate(autocorrelation):
        correlation_axes.line((shift, 0), (shift, value), thickness=1.3)
    correlation_axes.text((3, 0.7), "inside the band:\nonly noise is left", size=7, anchor="start")
