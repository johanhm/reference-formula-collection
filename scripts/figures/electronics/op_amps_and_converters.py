"""Op amp stages, bridge rectifier and linear regulator."""

from math import pi, sin

from drawing import Axes, Figure, Point, picture
from drawing.circuits import Circuit


@picture()
def opamp_open_loop_saturation(figure: Figure) -> None:
    """Without feedback a tiny input difference drives the output to its limit."""
    circuit = Circuit(figure)
    opamp = circuit.amplifier((70, 42), scale=1.5)
    circuit.wire(opamp.inverting, (30, opamp.inverting[1]))
    circuit.wire(opamp.noninverting, (30, opamp.noninverting[1]))
    circuit.wire(opamp.output, (116, 42))
    circuit.terminal((28, opamp.inverting[1]), "*v*_−")
    circuit.terminal((28, opamp.noninverting[1]), "*v*_+")
    circuit.terminal((118, 42), "*v*_o", label_side="below")
    circuit.wire((64, 28), (64, 12))
    circuit.wire((64, 56), (64, 72))
    circuit.terminal((64, 11), "+12 V", label_side="right")
    circuit.terminal((64, 73), "−12 V", label_side="right")
    figure.text((41, opamp.inverting[1] - 4), "*i* ≈ 0", size=7)
    axes = Axes(
        figure,
        corner=(172, 9),
        size=(80, 63),
        x_range=(-0.5, 0.5),
        y_range=(-15, 15),
        x_label="*v*_+ − *v*_− [mV]",
        y_label="*v*_o [V]",
        x_ticks=[-0.5, 0, 0.5],
        y_ticks=[-12, 0, 12],
    )
    axes.polyline([(-0.5, -11), (-0.11, -11), (0.11, 11), (0.5, 11)])
    axes.horizontal_line(0, thickness=0.5)
    axes.vertical_line(0, thickness=0.5)
    axes.text((0.47, -5.5), "linear only\nin ±0.1 mV", size=7, anchor="end")


@picture()
def inverting_and_noninverting_amplifiers(figure: Figure) -> None:
    """The signal enters at the minus input on the left and at the plus input on the right."""
    circuit = Circuit(figure)
    opamp = circuit.amplifier((80, 48))
    input_y = opamp.inverting[1]
    circuit.part("resistor", (14, input_y), (58, input_y), "*R*_i")
    circuit.wire((58, input_y), opamp.inverting)
    circuit.terminal((12, input_y), "*v*_i", label_side="below")
    circuit.part("resistor", (58, 16), (106, 16), "*R*_f")
    circuit.wire((58, input_y), (58, 16))
    circuit.wire((106, 16), (106, 48))
    circuit.wire(opamp.output, (112, 48))
    circuit.terminal((114, 48), "*v*_o", label_side="below")
    circuit.connect((58, input_y), (106, 48))
    circuit.wire(opamp.noninverting, (64, opamp.noninverting[1]), (64, 64))
    circuit.ground((64, 64))
    figure.text((70, 87), "inverting: −*R*_f/*R*_i")
    opamp = circuit.amplifier((200, 36), inverting_on_top=False)
    circuit.wire(opamp.noninverting, (168, opamp.noninverting[1]))
    circuit.terminal((166, opamp.noninverting[1]), "*v*_i")
    circuit.wire(opamp.output, (244, 36))
    circuit.terminal((246, 36), "*v*_o", label_side="below")
    circuit.wire(opamp.inverting, (180, opamp.inverting[1]), (180, 60))
    circuit.part("resistor", (180, 60), (232, 60), "*R*_f", label_side="below", label_gap=5)
    circuit.wire((232, 60), (232, 36))
    circuit.part("resistor", (180, 60), (180, 84), "*R*_g", label_side="left")
    circuit.ground((180, 84))
    circuit.connect((180, 60), (232, 36))
    figure.text((224, 87), "1 + *R*_f/*R*_g")


@picture()
def bridge_rectifier_ripple(figure: Figure) -> None:
    """The capacitor refills in short pulses and the voltage sags between the peaks."""
    circuit = Circuit(figure)
    circuit.part("alternating-voltage-source", (12, 26), (12, 62))
    top, bottom, left_x, right_x = 10, 78, 40, 64
    for x in (left_x, right_x):
        circuit.part("diode", (x, 44), (x, top))
        circuit.part("diode", (x, bottom), (x, 44))
    circuit.wire((12, 26), (12, 20), (28, 20), (28, 38), (left_x, 38))
    circuit.wire((12, 62), (12, 68), (28, 68), (28, 50), (36, 50))
    circuit.wire((left_x + 4, 50), (right_x, 50))
    figure.arc((left_x, 50), 4, from_angle=180, to_angle=0)
    circuit.connect((left_x, 38), (right_x, 50))
    circuit.wire((left_x, top), (116, top))
    circuit.wire((left_x, bottom), (116, bottom))
    circuit.connect((right_x, top), (right_x, bottom))
    circuit.part("polarized-capacitor", (90, top), (90, bottom), "*C*")
    circuit.part("resistor", (116, top), (116, bottom))
    circuit.connect((90, top), (90, bottom))
    figure.text((122, 47), "load", size=7, anchor="start")
    axes = Axes(
        figure,
        corner=(172, 9),
        size=(80, 63),
        x_range=(0, 20),
        y_range=(0, 13),
        x_label="time [ms]",
        y_label="voltage [V]",
        x_ticks=[0, 10, 20],
        y_ticks=[0, 5, 10],
    )
    peak_voltage, capacitance, load_current = 12, 2200e-6, 0.8
    smoothed, voltage = list[Point](), 10.6  # simulated from 20 ms before the plot starts
    for sample in range(-2000, 2001):
        time = sample * 1e-5
        rectified = max(0, abs(peak_voltage * sin(2 * pi * 50 * time)) - 1.4)
        voltage = max(rectified, voltage - load_current / capacitance * 1e-5)
        if sample >= 0 and sample % 8 == 0:
            smoothed.append((time * 1e3, voltage))
    axes.curve(
        lambda time: max(0, abs(peak_voltage * sin(2 * pi * 0.05 * time)) - 1.4),
        thickness=0.8,
        style="dashed",
    )
    axes.polyline(smoothed, thickness=1.4)
    assert abs(1 / (2 * 50 * 4700e-6) - 2.13) < 0.01


@picture()
def linear_regulator_loss(figure: Figure) -> None:
    """A transistor drops the extra voltage, so the heat grows with the input voltage."""
    circuit = Circuit(figure)
    # turned so that the source is on the left and the gate below
    pass_transistor = circuit.field_effect_transistor(
        (60, 18), channel="p", rotation=90, flip_left_right=True
    )
    circuit.terminal((10, 18), "*V*_{in}", label_side="above")
    circuit.wire((12, 18), (pass_transistor.source[0], 18))
    circuit.wire((pass_transistor.drain[0], 18), (124, 18))
    circuit.terminal((126, 18), "*V*_{out}", label_side="above")
    gate_x, gate_y = pass_transistor.gate
    figure.polygon([(70, 40), (70, 66), (50, 53)], fill="white")
    figure.text((65.5, 50.5), "+", size=8)
    figure.text((65.5, 60.5), "−", size=8)
    circuit.wire((gate_x, gate_y), (gate_x, 53), (50, 53))
    circuit.part("resistor", (104, 18), (104, 48), "*R*_1")
    circuit.part("resistor", (104, 48), (104, 78), "*R*_2")
    circuit.wire((70, 48), (104, 48))
    circuit.ground((104, 78))
    circuit.connect((104, 18), (104, 48))
    circuit.wire((70, 58), (82, 58))
    figure.text((85, 61), "*V*_{ref}", anchor="start")
    circuit.part("polarized-capacitor", (24, 18), (24, 62))
    circuit.ground((24, 62))
    circuit.connect((24, 18))
    axes = Axes(
        figure,
        corner=(172, 9),
        size=(80, 63),
        x_range=(5, 24),
        y_range=(0, 4),
        x_label="input voltage [V]",
        y_label="loss [W]",
        x_ticks=[5, 12, 24],
        y_ticks=[0, 2, 4],
    )
    axes.curve(lambda input_voltage: (input_voltage - 5) * 0.2)
    axes.dots([(13.5, 1.7)])
    axes.text((13.2, 2.3), "13.5 V:\n1.7 W", size=7.5, anchor="end")
