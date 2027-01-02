"""Analog limits: noise, bandwidth, slew rate, offset, rejection and stability."""

import random
from cmath import phase
from collections.abc import Sequence
from functools import partial
from math import degrees, log10, pi, radians, sin, sqrt, tan

from drawing import Axes, Figure, LineStyle, Point, evenly_spaced, picture
from drawing.circuits import Circuit
from drawing.differential_equations import runge_kutta

BOLTZMANN = 1.380649e-23


def decibels(ratio: complex) -> float:
    return 20 * log10(abs(ratio))


def noise_density(resistance: float, temperature: float = 300) -> float:
    """Thermal noise voltage of a resistor in V/√Hz."""
    return sqrt(4 * BOLTZMANN * temperature * resistance)


@picture()
def resistor_thermal_noise(figure: Figure) -> None:
    """A noisy resistor as an ideal one with a noise source, and noise growing with resistance."""
    circuit = Circuit(figure)
    noise = random.Random(4)
    assert abs(noise_density(1e3) * 1e9 - 4.07) < 0.01
    circuit.part("resistor", (30, 14), (30, 62), "real *R*", label_side="left", label_gap=6)
    figure.text((50, 41), "=", size=12)
    circuit.part("noise-source", (76, 14), (76, 38), "*e*_n")
    circuit.part("resistor", (76, 38), (76, 62), "ideal *R*")
    circuit.terminal((30, 13))
    circuit.terminal((30, 63))
    circuit.terminal((76, 13))
    circuit.terminal((76, 63))
    figure.polyline(
        [
            (12 + 0.8 * sample, 82 + 2.6 * max(-2.4, min(2.4, noise.gauss(0, 1))))
            for sample in range(130)
        ],
        thickness=0.6,
    )
    axes = Axes(
        figure,
        corner=(166, 9),
        size=(86, 63),
        x_range=(10, 1e6),
        y_range=(0.1, 1000),
        x_label="resistance [Ω]",
        y_label="*e*_n [nV/√Hz]",
        x_ticks={100: "100", 1e4: "10 k", 1e6: "1 M"},
        y_ticks={0.1: "0.1", 1: "1", 10: "10", 100: "100"},
        x_logarithmic=True,
        y_logarithmic=True,
    )
    axes.curve(lambda resistance: noise_density(resistance) * 1e9)
    axes.dots([(1e3, 4.07)])
    axes.text((1.6e3, 1.7), "1 kΩ: 4.1", size=7.5, anchor="start")


@picture()
def amplifier_noise_versus_source_resistance(figure: Figure) -> None:
    """Voltage noise, current noise and thermal noise each dominate at a different resistance."""
    circuit = Circuit(figure)
    opamp = circuit.amplifier((100, 40), inverting_on_top=False)
    input_y = opamp.noninverting[1]
    circuit.part("voltage-source", (12, input_y + 8), (12, input_y + 42))
    circuit.wire((12, input_y + 8), (12, input_y))
    circuit.part("resistor", (12, input_y), (42, input_y), "*R*_S")
    circuit.part("noise-source", (42, input_y), (78, input_y), "*e*_n")
    circuit.wire((78, input_y), opamp.noninverting)
    circuit.part("current-source", (78, input_y), (78, input_y + 42))
    figure.text((67, input_y + 24), "*i*_n", anchor="end")
    circuit.connect((78, input_y))
    circuit.wire((12, input_y + 42), (78, input_y + 42))
    circuit.wire(
        opamp.inverting, (86, opamp.inverting[1]), (86, 58), (122, 58), (122, 40), (114, 40)
    )
    circuit.wire((122, 40), (128, 40))
    circuit.connect((122, 40))
    circuit.ground((46, input_y + 42))
    axes = Axes(
        figure,
        corner=(166, 9),
        size=(86, 63),
        x_range=(10, 1e6),
        y_range=(0.5, 1000),
        x_label="source resistance [Ω]",
        y_label="[nV/√Hz]",
        x_ticks={100: "100", 1e4: "10 k", 1e6: "1 M"},
        y_ticks={1: "1", 10: "10", 100: "100"},
        x_logarithmic=True,
        y_logarithmic=True,
    )
    axes.curve(
        lambda resistance: sqrt(
            4 + (1e-3 * resistance) ** 2 + (noise_density(resistance) * 1e9) ** 2
        ),
        thickness=1.5,
    )
    axes.curve(lambda resistance: 2, thickness=0.8, style="dashed")
    axes.curve(lambda resistance: 1e-3 * resistance, thickness=0.8, style="dotted")
    axes.curve(lambda resistance: noise_density(resistance) * 1e9, thickness=0.8, style="dash-dot")
    axes.text((13, 450), "dashed: *e*_n", size=7, anchor="start")
    axes.text((13, 175), "dotted: *i*_n*R*_S", size=7, anchor="start")
    axes.text((13, 68), "dash-dot: thermal", size=7, anchor="start")


@picture()
def one_pole_noise_bandwidth(figure: Figure) -> None:
    """The area under the filter curve equals a rectangle 1.57 times the corner frequency wide."""
    axes = Axes(
        figure,
        x_range=(0, 6),
        y_range=(0, 1.1),
        x_label="frequency *f*/*f*_c",
        y_label="|*H*/*H*(0)|²",
        y_ticks=[0, 0.5, 1],
    )
    noise_bandwidth = pi / 2
    axes.fill_area(
        [(frequency, 1 / (1 + frequency * frequency)) for frequency in evenly_spaced(0, 6, 100)]
    )
    figure.rectangle(
        (axes.paper_x(0), axes.paper_y(1)),
        size=(axes.paper_x(noise_bandwidth) - axes.paper_x(0), axes.paper_y(0) - axes.paper_y(1)),
        thickness=1,
        style="dashed",
    )
    axes.curve(lambda frequency: 1 / (1 + frequency * frequency))
    axes.vertical_line(1, style="dotted", thickness=0.6, from_y=0, to_y=0.5)
    axes.text(
        (1.72, 0.87), "rectangle with the same area: *B*_n = 1.57 *f*_c", size=7.5, anchor="start"
    )
    axes.text((2.4, 0.4), "one-pole low-pass", size=7.5, anchor="start")
    area = sum(1 / (1 + ((step + 0.5) * 0.01) ** 2) * 0.01 for step in range(200000))
    assert abs(area - noise_bandwidth) < 1e-3


@picture()
def gain_bandwidth_trade_off(figure: Figure) -> None:
    """More closed-loop gain leaves less bandwidth under the open-loop curve."""
    axes = Axes(
        figure,
        x_range=(1, 1e7),
        y_range=(-10, 120),
        x_label="frequency [Hz]",
        y_label="gain [dB]",
        y_ticks=[0, 40, 80, 120],
        x_logarithmic=True,
    )
    open_loop_gain = 1e5
    pole = 1e6 / open_loop_gain
    axes.curve(lambda frequency: decibels(open_loop_gain / sqrt(1 + (frequency / pole) ** 2)))
    axes.curve(lambda frequency: decibels(10 / sqrt(1 + (frequency / 1e5) ** 2)), style="dashed")
    axes.dots([(1e5, 20), (1e6, 0)])
    axes.horizontal_line(0, thickness=0.5)
    axes.text((400, 77), "open loop *A*_{OL}, −20 dB per decade", size=7.5, anchor="start")
    axes.text((3, 27), "closed loop, *G*_N = 10", size=7.5, anchor="start")
    axes.text((1.5e5, 24), "100 kHz", size=7.5, anchor="start")
    axes.text((9e6, 10.5), "GBW 1 MHz", size=7.5, anchor="end")


@picture()
def slew_rate_limited_sine(figure: Figure) -> None:
    """A fast sine is turned into a triangle because the output cannot change fast enough."""
    frequency, slew_rate_limit, peak = 40e3, 0.5e6, 5
    assert (
        abs(slew_rate_limit / (2 * pi * peak) - 15.9e3) < 50
        and abs(2 * pi * frequency * peak - 1.2566e6) < 100
    )
    axes = Axes(
        figure,
        x_range=(0, 60),
        y_range=(-5.5, 5.5),
        x_label="time [µs]",
        y_label="output [V]",
        x_ticks=[0, 20, 40, 60],
        y_ticks=[-5, 0, 5],
    )
    step = 2e-8
    output, limited = 0, list[Point]()
    for sample in range(int(100e-6 / step)):
        time = sample * step
        target = peak * sin(2 * pi * frequency * time)
        output += max(-slew_rate_limit * step, min(slew_rate_limit * step, target - output))
        if time >= 40e-6 and sample % 10 == 0:
            limited.append(((time - 40e-6) * 1e6, output))
    axes.curve(
        lambda time: peak * sin(2 * pi * frequency * (time * 1e-6 + 40e-6)),
        from_x=0,
        to_x=60,
        style="dashed",
    )
    axes.polyline(limited)
    axes.horizontal_line(0, thickness=0.5)


@picture()
def offset_and_bias_error_circuit(figure: Figure) -> None:
    """Offset voltage and bias current leave an error at the output although the inputs are zero."""
    circuit = Circuit(figure)
    opamp = circuit.amplifier((126, 44), scale=1.2)
    input_y = opamp.inverting[1]
    circuit.part("resistor", (26, input_y), (88, input_y), "*R*_i = 1 kΩ")
    circuit.wire((88, input_y), opamp.inverting)
    circuit.wire((26, input_y), (26, input_y + 6))
    circuit.ground((26, input_y + 6))
    circuit.wire((88, input_y), (88, 13))
    circuit.part("resistor", (88, 13), (160, 13), "*R*_f = 100 kΩ", label_side="below", label_gap=6)
    circuit.wire((160, 13), (160, 44))
    circuit.wire(opamp.output, (172, 44))
    circuit.terminal((174, 44))
    circuit.connect((88, input_y), (160, 44))
    plus_y = opamp.noninverting[1]
    circuit.wire(opamp.noninverting, (104, plus_y))
    circuit.part(
        "voltage-source",
        (104, plus_y),
        (72, plus_y),
        "*V*_{os} = 1 mV",
        label_side="below",
        label_gap=12,
    )
    circuit.wire((72, plus_y), (62, plus_y), (62, plus_y + 14))
    circuit.ground((62, plus_y + 14))
    circuit.current((94, input_y), (110, input_y), "*I*_B", label_offset=(0, -5))
    figure.text((180, 33), "output error:", anchor="start")
    figure.text((180, 47), "101 × 1 mV = 101 mV", anchor="start")
    figure.text((180, 59), "100 nA × 100 kΩ = 10 mV", anchor="start")
    assert abs(101 * 1e-3 - 0.101) < 1e-12 and abs(1e-7 * 1e5 - 0.01) < 1e-12


@picture()
def common_mode_rejection_versus_tolerance(figure: Figure) -> None:
    """Tighter resistors give a difference amplifier much better common-mode rejection."""
    circuit = Circuit(figure)
    opamp = circuit.amplifier((92, 42))
    minus_y, plus_y = opamp.inverting[1], opamp.noninverting[1]
    circuit.part("resistor", (14, minus_y), (52, minus_y), "*R*_1")
    circuit.wire((52, minus_y), opamp.inverting)
    circuit.part(
        "resistor", (14, plus_y + 14), (52, plus_y + 14), "*R*_1", label_side="below", label_gap=5
    )
    circuit.wire((52, plus_y + 14), (66, plus_y + 14), (66, plus_y), opamp.noninverting)
    circuit.wire((52, minus_y), (52, 12))
    circuit.part("resistor", (52, 12), (120, 12), "*R*_2", label_side="below", label_gap=5)
    circuit.wire((120, 12), (120, 42))
    circuit.wire(opamp.output, (128, 42))
    circuit.terminal((130, 42))
    circuit.part("resistor", (66, plus_y + 14), (66, 90 - 4), "*R*_2")
    circuit.ground((66, 86))
    circuit.connect((52, minus_y), (120, 42), (66, plus_y + 14))
    circuit.terminal((12, minus_y))
    circuit.terminal((12, plus_y + 14))
    figure.text((30, 52), "*v*_d, *v*_{cm}")

    def rejection(tolerance: float):
        return decibels(2 / (4 * tolerance))

    assert abs(rejection(0.01) - 34) < 0.05 and abs(rejection(0.001) - 54) < 0.05
    axes = Axes(
        figure,
        corner=(180, 9),
        size=(72, 63),
        x_range=(0.0001, 0.01),
        y_range=(0, 100),
        x_label="resistor tolerance",
        y_label="CMRR [dB]",
        x_ticks={0.0001: "0.01%", 0.001: "0.1%", 0.01: "1%"},
        y_ticks=[0, 40, 80],
        x_logarithmic=True,
    )
    axes.curve(rejection)
    axes.dots([(0.01, 34), (0.001, 54)])
    axes.text((0.0095, 20), "34 dB", size=7.5, anchor="end")


@picture()
def phase_margin_and_step_response(figure: Figure) -> None:
    """The loop with less phase margin at crossover rings much longer after a step."""

    # Loop gain k/(s(1 + s/p)), scaled so that its size is 1 at ω = 1
    def loop_gain(gain: float, pole: float, frequency: float) -> complex:
        return gain / (1j * frequency * (1 + 1j * frequency / pole))

    def loop_phase(gain: float, pole: float, frequency: float) -> float:
        angle = degrees(phase(loop_gain(gain, pole, frequency)))
        return angle if angle < 0 else angle - 360

    def loop_decibels(gain: float, pole: float, frequency: float) -> float:
        return decibels(loop_gain(gain, pole, frequency))

    def loop_values(margin: float):
        tangent = tan(radians(90 - margin))
        gain = sqrt(1 + tangent * tangent)
        return (gain, 1 / tangent)

    axes = Axes(
        figure,
        corner=(34, 7),
        size=(88, 28),
        x_range=(0.1, 10),
        y_range=(-30, 30),
        y_label="[dB]",
        x_ticks={0.1: "", 1: "", 10: ""},
        y_ticks=[-20, 0, 20],
        x_logarithmic=True,
    )
    phase_axes = Axes(
        figure,
        corner=(34, 43),
        size=(88, 28),
        x_range=(0.1, 10),
        y_range=(-180, -90),
        x_label="frequency *ω*/*ω*_c",
        y_label="phase",
        x_ticks={0.1: "0.1", 1: "1", 10: "10"},
        y_ticks=[-180, -90],
        x_logarithmic=True,
    )
    margins: tuple[tuple[float, LineStyle], ...] = ((60, "solid"), (25, "dashed"))
    for margin, style in margins:
        gain, pole = loop_values(margin)
        transfer = partial(loop_gain, gain, pole)
        assert (
            abs(abs(transfer(1)) - 1) < 1e-9
            and abs(180 + degrees(phase(transfer(1))) - margin) < 1e-9
        )
        axes.curve(partial(loop_decibels, gain, pole), style=style)
        phase_axes.curve(partial(loop_phase, gain, pole), style=style)
    axes.horizontal_line(0, thickness=0.5)
    axes.vertical_line(1, style="dotted")
    phase_axes.vertical_line(1, style="dotted")
    phase_axes.dots([(1, -120), (1, -155)])
    phase_axes.text((1.25, -112), "PM 60°", size=7, anchor="start")
    step_axes = Axes(
        figure,
        corner=(162, 9),
        size=(90, 63),
        x_range=(0, 15),
        y_range=(0, 1.8),
        x_label="time *ω*_c*t*",
        y_label="step response",
        x_ticks=[0, 5, 10, 15],
        y_ticks=[0, 0.5, 1, 1.5],
    )

    def closed_loop(gain: float, pole: float, _time: float, state: Sequence[float]) -> list[float]:
        return [state[1], pole * (gain * (1 - state[0]) - state[1])]

    for margin, style in margins:
        gain, pole = loop_values(margin)
        response = runge_kutta(
            partial(closed_loop, gain, pole),
            [0, 0],
            end_time=15,
            steps=600,
        )
        step_axes.polyline([(time, state[0]) for time, state in response], style=style)
    step_axes.horizontal_line(1, thickness=0.5)
    step_axes.text((5.2, 1.5), "25° (dashed)", size=7.5, anchor="start")
    step_axes.text((6.2, 0.52), "60° (solid)", size=7.5, anchor="start")
