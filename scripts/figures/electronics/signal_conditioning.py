"""Sensor signals: bridge amplifier, filters, transimpedance stage, NTC, shunt and ADC."""

from functools import partial
from math import exp, log, log10, pi, sqrt

from drawing import WIDE, Axes, Figure, LineStyle, picture
from drawing.circuits import Circuit
from drawing.waveforms import Waveform


def decibels(ratio: complex) -> float:
    return 20 * log10(abs(ratio))


@picture(size=WIDE)
def sensor_bridge_signal_chain(figure: Figure) -> None:
    """The small bridge voltage is amplified, filtered against aliasing and converted."""
    circuit = Circuit(figure)
    circuit.terminal((60, 8), "*V*_{ex} = 5 V", label_side="right")
    top, left, right, bottom = (60, 14), (30, 52), (90, 52), (60, 90)
    circuit.wire((60, 10), top)
    circuit.part("resistor", top, left)
    circuit.part("resistor", top, right)
    circuit.part("resistor", left, bottom)
    circuit.part("resistor", right, bottom)
    circuit.connect(top, left, right, bottom)
    circuit.ground(bottom)
    figure.text((36, 27), "*R*−Δ*R*", size=7, anchor="end")
    figure.text((83, 27), "*R*+Δ*R*", size=7, anchor="start")
    figure.text((37, 81), "*R*+Δ*R*", size=7, anchor="end")
    figure.text((83, 81), "*R*−Δ*R*", size=7, anchor="start")
    figure.text((60, 54.5), "sensor", size=7, italic=True)
    upper_input = circuit.amplifier((180, 24), inverting_on_top=False)
    lower_input = circuit.amplifier((180, 88))
    circuit.wire(right, (126, 52), (126, upper_input.noninverting[1]), upper_input.noninverting)
    circuit.wire(
        left,
        (14, 52),
        (14, 106),
        (126, 106),
        (126, lower_input.noninverting[1]),
        lower_input.noninverting,
    )
    circuit.wire(upper_input.inverting, (158, upper_input.inverting[1]), (158, 42))
    circuit.wire(lower_input.inverting, (158, lower_input.inverting[1]), (158, 70))
    circuit.part("resistor", (158, 42), (158, 70), "*R*_G", label_side="left")
    circuit.part("resistor", (158, 42), (206, 42), "*R*_1", label_side="below", label_gap=5)
    circuit.part("resistor", (158, 70), (206, 70), "*R*_1", label_gap=5)
    circuit.wire((206, 42), (206, 24))
    circuit.wire((206, 70), (206, 88))
    circuit.wire(upper_input.output, (206, 24))
    circuit.wire(lower_input.output, (206, 88))
    circuit.connect((158, 42), (158, 70), (206, 24), (206, 88))
    circuit.part("resistor", (206, 24), (252, 24), "*R*_2")
    circuit.part("resistor", (206, 88), (252, 88), "*R*_2", label_side="below", label_gap=5)
    difference = circuit.amplifier((280, 56))
    circuit.wire((252, 24), (252, difference.inverting[1]), difference.inverting)
    circuit.wire((252, 88), (252, difference.noninverting[1]), difference.noninverting)
    circuit.part("resistor", (252, 24), (316, 24), "*R*_2")
    circuit.wire((316, 24), (316, 56))
    circuit.wire(difference.output, (324, 56))
    circuit.part("resistor", (252, 88), (316, 88), "*R*_2", label_side="below", label_gap=5)
    circuit.terminal((318, 88), "*V*_{ref}", label_side="right")
    circuit.connect((252, 24), (252, 88), (316, 56))
    figure.rectangle((140, 6), size=(180, 98), thickness=0.7, style="dotted")
    circuit.part("resistor", (324, 56), (374, 56), "1 kΩ")
    circuit.part("capacitor", (374, 56), (374, 88), "10 nF")
    circuit.ground((374, 88))
    circuit.connect((374, 56))
    circuit.wire((374, 56), (412, 56))
    figure.labeled_box((412, 42), "ADC", size=(40, 28), fill="gray", text_size=8)
    figure.line((452, 56), (480, 56), thickness=2)
    figure.text((486, 58.5), "digital", anchor="start")
    figure.line((462, 60), (468, 52), thickness=0.8)
    figure.text((348, 32), "filter against\naliasing", size=7, italic=True)
    figure.text(
        (330, 14), "dotted: instrumentation amplifier in one IC", anchor="start", italic=True
    )
    gain_resistance = 20e3 / 199
    assert (
        abs(1 + 20e3 / gain_resistance - 200) < 1e-9
        and abs(200 * 0.010 - 2) < 1e-12
        and (abs(gain_resistance - 100.5) < 0.01)
    )
    corner_frequency = 1 / (2 * pi * 1e3 * 1e-8)
    assert abs(corner_frequency - 15.9e3) < 50


@picture()
def opamp_integrator_waveforms(figure: Figure) -> None:
    """The capacitor in the feedback path turns a square wave into a triangle."""
    circuit = Circuit(figure)
    opamp = circuit.amplifier((82, 46))
    input_y = opamp.inverting[1]
    circuit.part("resistor", (14, input_y), (54, input_y), "*R*")
    circuit.wire((54, input_y), opamp.inverting)
    circuit.terminal((12, input_y), "*v*_i", label_side="below")
    circuit.wire((54, input_y), (54, 16))
    circuit.part("capacitor", (54, 16), (110, 16), "*C*")
    circuit.wire((110, 16), (110, 46))
    circuit.wire(opamp.output, (116, 46))
    circuit.terminal((118, 46), "*v*_o", label_side="below")
    circuit.wire(opamp.noninverting, (64, opamp.noninverting[1]), (64, 64))
    circuit.ground((64, 64))
    circuit.connect((54, input_y), (110, 46))
    figure.text((66, 88), "swap *R* and *C*: differentiator", size=7, italic=True)
    square = [(0, 1), (1, 1), (1, -1), (2, -1), (2, 1), (3, 1), (3, -1), (4, -1)]
    input_wave = Waveform(
        figure,
        corner=(162, 10),
        size=(86, 26),
        x_range=(0, 4),
        y_range=(-1.15, 1.15),
        label="*v*_i",
    )
    input_wave.polyline(square)
    output_wave = Waveform(
        figure,
        corner=(162, 48),
        size=(86, 26),
        x_range=(0, 4),
        y_range=(-0.75, 0.75),
        label="*v*_o",
    )
    output_wave.polyline([(0, 0.5), (1, -0.5), (2, 0.5), (3, -0.5), (4, 0.5)])
    figure.text((205, 88), "square wave in, triangle out", size=7, italic=True)


@picture()
def sallen_key_low_pass_filter(figure: Figure) -> None:
    """A second-order filter: flat pass band for Q = 0.71, a hump for Q = 2."""
    circuit = Circuit(figure)
    resistance, C1, C2 = 1e4, 2.2e-9, 1.1e-9
    corner_frequency = 1 / (2 * pi * resistance * sqrt(C1 * C2))
    assert abs(corner_frequency - 10.23e3) < 20 and abs(0.5 * sqrt(C1 / C2) - 0.7071) < 1e-4
    opamp = circuit.amplifier((114, 46), inverting_on_top=False)
    input_y = opamp.noninverting[1]
    circuit.terminal((8, input_y))
    circuit.part("resistor", (10, input_y), (46, input_y), "*R*")
    circuit.part("resistor", (46, input_y), (84, input_y), "*R*")
    circuit.wire((84, input_y), opamp.noninverting)
    circuit.part("capacitor", (84, input_y), (84, 74), "*C*_2", label_side="left")
    circuit.ground((84, 74))
    circuit.wire((46, input_y), (46, 14))
    circuit.part("capacitor", (46, 14), (136, 14), "*C*_1", label_side="below")
    circuit.wire((136, 14), (136, 46))
    circuit.wire(opamp.output, (142, 46))
    circuit.terminal((144, 46))
    circuit.wire(opamp.inverting, (98, opamp.inverting[1]), (98, 66), (136, 66), (136, 46))
    circuit.connect((46, input_y), (84, input_y), (136, 46))
    figure.text((8, input_y + 11), "*v*_i")
    axes = Axes(
        figure,
        corner=(188, 9),
        size=(64, 63),
        x_range=(0.1, 10),
        y_range=(-40, 10),
        x_label="*f*/*f*_0",
        y_label="gain [dB]",
        x_ticks={0.1: "0.1", 1: "1", 10: "10"},
        y_ticks=[-40, -20, 0],
        x_logarithmic=True,
    )

    def gain(quality: float, relative_frequency: float) -> float:
        return decibels(
            1 / (1 - relative_frequency * relative_frequency + 1j * relative_frequency / quality)
        )

    qualities: tuple[tuple[float, LineStyle], ...] = ((0.707, "solid"), (2, "dashed"))
    for quality, style in qualities:
        axes.curve(partial(gain, quality), style=style)
    axes.text((0.12, -13), "*Q* = 0.71", size=7.5, anchor="start")
    axes.text((1.6, 3.5), "*Q* = 2", size=7, anchor="start")


@picture()
def photodiode_transimpedance_amplifier(figure: Figure) -> None:
    """A small feedback capacitor removes the peak of the photodiode amplifier."""
    circuit = Circuit(figure)
    feedback_resistance, input_capacitance, gain_bandwidth = 1e5, 50e-12, 1e7
    feedback_capacitance = sqrt(input_capacitance / (2 * pi * feedback_resistance * gain_bandwidth))
    assert abs(feedback_capacitance - 2.82e-12) < 0.01e-12
    opamp = circuit.amplifier((86, 48))
    input_y = opamp.inverting[1]
    circuit.wire(opamp.inverting, (26, input_y))
    circuit.part("photodiode", (26, 78), (26, input_y))
    circuit.ground((26, 78))
    circuit.wire(opamp.noninverting, (68, opamp.noninverting[1]), (68, 66))
    circuit.ground((68, 66))
    circuit.wire((56, input_y), (56, 14))
    circuit.part("resistor", (56, 28), (114, 28))
    figure.text((103, 25), "*R*_f")
    circuit.part("capacitor", (56, 14), (114, 14))
    figure.text((76, 11), "*C*_f")
    circuit.wire((114, 14), (114, 48))
    circuit.wire(opamp.output, (122, 48))
    circuit.terminal((124, 48), "*v*_o", label_side="below")
    circuit.connect((56, input_y), (56, 28), (114, 28), (114, 48))
    circuit.current((28, input_y), (54, input_y), "*I*")

    def relative_gain(frequency: float, capacitance: float):
        s = 2j * pi * frequency
        feedback = 1 / (1 / feedback_resistance + s * capacitance)
        fed_back_share = 1 / (1 + feedback * s * input_capacitance)
        loop_gain = gain_bandwidth / (1j * frequency) * fed_back_share
        return abs(feedback / feedback_resistance * loop_gain / (1 + loop_gain))

    axes = Axes(
        figure,
        corner=(170, 9),
        size=(82, 63),
        x_range=(1e4, 1e7),
        y_range=(-20, 25),
        x_label="frequency [Hz]",
        y_label="*Z*/*R*_f [dB]",
        x_ticks={1e4: "10 k", 1e5: "100 k", 1e6: "1 M", 1e7: "10 M"},
        y_ticks=[-20, 0, 20],
        x_logarithmic=True,
    )
    axes.curve(
        lambda frequency: decibels(relative_gain(frequency, 0.05e-12)), style="dashed", steps=300
    )
    axes.curve(
        lambda frequency: decibels(relative_gain(frequency, feedback_capacitance)), steps=300
    )
    axes.text((1.3e4, 14), "without *C*_f:\npeak, ringing", size=7, anchor="start")
    axes.text((1.3e4, -10), "with 2.8 pF", size=7.5, anchor="start")


@picture()
def ntc_temperature_divider(figure: Figure) -> None:
    """The divider voltage falls as the thermistor warms, and the ends reveal faults."""
    circuit = Circuit(figure)

    def thermistor_resistance(celsius: float, B: float = 3435):
        return 1e4 * exp(B * (1 / (celsius + 273.15) - 1 / 298.15))

    assert abs(thermistor_resistance(25) - 1e4) < 1e-6
    circuit.terminal((34, 8), "5 V", label_side="right")
    circuit.part("resistor", (34, 10), (34, 42), "10 kΩ")
    circuit.part("thermistor", (34, 42), (34, 76), "10 kΩ at 25 °C", label_gap=8)
    circuit.ground((34, 76))
    circuit.part("resistor", (34, 42), (104, 42))
    circuit.part("capacitor", (104, 42), (104, 66))
    circuit.ground((104, 66))
    circuit.wire((104, 42), (120, 42))
    circuit.terminal((122, 42), "ADC", label_side="above")
    circuit.connect((34, 42), (104, 42))
    axes = Axes(
        figure,
        corner=(166, 9),
        size=(86, 63),
        x_range=(-40, 150),
        y_range=(0, 5),
        x_label="temperature [°C]",
        y_label="output [V]",
        x_ticks=[-40, 25, 85, 150],
        y_ticks=[0, 2.5, 5],
    )
    axes.curve(
        lambda celsius: 5 * thermistor_resistance(celsius) / (thermistor_resistance(celsius) + 1e4)
    )
    axes.dots([(25, 2.5)])
    axes.horizontal_line(4.85, style="dotted")
    axes.text((148, 4.1), "above: wire broken", size=7, anchor="end")


@picture()
def shunt_sensing_positions(figure: Figure) -> None:
    """Separate sense wires on the shunt, and the shunt placed below or above the load."""
    circuit = Circuit(figure)
    figure.rectangle((26, 24), size=(60, 16), fill="gray")
    figure.rectangle((4, 20), size=(22, 24), fill="dark-gray")
    figure.rectangle((86, 20), size=(22, 24), fill="dark-gray")
    figure.text((56, 35), "*R*_s", size=8)
    figure.arrowhead((8, 32), (18, 32), size=6)
    figure.arrowhead((94, 32), (104, 32), size=6)
    figure.text((13, 15), "*I*", size=8)
    circuit.wire((24, 44), (24, 58), (50, 58))
    circuit.wire((88, 44), (88, 58), (62, 58))
    figure.dot((24, 41), radius=1.8)
    figure.dot((88, 41), radius=1.8)
    figure.polygon([(43, 58), (69, 58), (56, 80)], fill="white")
    figure.text((50, 65), "+", size=8)
    figure.text((62, 65), "−", size=8)
    circuit.wire((56, 80), (56, 88))
    figure.text((62, 89), "*G* · *I* · *R*_s", anchor="start")
    low_side_x, high_side_x = 154, 216
    for x, high_side in ((low_side_x, False), (high_side_x, True)):
        circuit.terminal((x, 12))
        circuit.wire((x, 14), (x, 18))
        if high_side:
            circuit.part("resistor", (x, 18), (x, 44), "*R*_s")
            figure.labeled_box((x - 9, 44), "load", size=(18, 16), text_size=7)
            circuit.wire((x, 60), (x, 74))
            circuit.ground((x, 74))
        else:
            figure.labeled_box((x - 9, 18), "load", size=(18, 16), text_size=7)
            circuit.part("resistor", (x, 34), (x, 66), "*R*_s")
            circuit.wire((x, 66), (x, 74))
            circuit.ground((x, 74))
    figure.text((low_side_x + 4, 90.5), "low side")
    figure.text((high_side_x + 4, 90.5), "high side")
    assert abs(100 * 1e-4 - 0.01) < 1e-12 and abs(100**2 * 1e-4 - 1) < 1e-12


@picture()
def adc_sampling_and_quantization(figure: Figure) -> None:
    """The sampling switch and capacitor, and the staircase of a 3-bit converter."""
    circuit = Circuit(figure)
    circuit.terminal((10, 28), "*v*_i", label_side="above")
    circuit.part("resistor", (12, 28), (48, 28), "*R*")
    circuit.part("capacitor", (48, 28), (48, 62), "*C*", label_side="left")
    circuit.ground((48, 62))
    circuit.part("switch", (48, 28), (78, 28))
    circuit.wire((78, 28), (90, 28))
    circuit.part("capacitor", (90, 28), (90, 62), "*C*_{S}")
    circuit.ground((90, 62))
    circuit.connect((48, 28))
    figure.rectangle((56, 12), size=(62, 64), thickness=0.7, style="dotted")
    figure.text((87, 87), "input of the ADC", size=7, italic=True)
    axes = Axes(
        figure,
        corner=(156, 9),
        size=(96, 63),
        x_range=(0, 8),
        y_range=(0, 8),
        x_label="input/Δ",
        y_label="digital code",
        x_ticks=[0, 2, 4, 6, 8],
        y_ticks=[0, 2, 4, 6, 8],
    )
    staircase = [(0, 0)]
    for code in range(1, 8):
        staircase += [(code - 0.5, code - 1), (code - 0.5, code)]
    axes.polyline(staircase + [(8, 7)])
    axes.polyline([(0, 0), (8, 8)], thickness=0.7, style="dashed")
    axes.text((3.2, 1.4), "error ≤ ±Δ/2", size=7.5, anchor="start")
    assert abs(6.02 * 12 + 1.76 - 74) < 0.01 and abs(13 * log(2) - 9.01) < 0.01
