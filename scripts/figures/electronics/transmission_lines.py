"""Transmission lines: line model, delay, reflections, termination and skin effect."""

from math import atan, cos, degrees, exp, log10, pi, sin, sqrt, tan

from drawing import Axes, Figure, evenly_spaced, picture
from drawing.circuits import Circuit
from drawing.waveforms import Waveform


@picture()
def line_model_short_piece(figure: Figure) -> None:
    """A short piece of line as series and parallel parts, and a wave that decays along it."""
    circuit = Circuit(figure)
    top, bottom = 26, 76
    circuit.terminal((10, top))
    circuit.part("resistor", (12, top), (46, top), "*R*′Δ*x*")
    circuit.part("inductor", (46, top), (86, top), "*L*′Δ*x*")
    circuit.wire((86, top), (156, top))
    circuit.part("resistor", (104, top), (104, bottom), "*G*′Δ*x*", label_side="left")
    circuit.part("capacitor", (136, top), (136, bottom), "*C*′Δ*x*")
    circuit.wire((12, bottom), (156, bottom))
    circuit.terminal((10, bottom))
    circuit.connect((104, top), (104, bottom), (136, top), (136, bottom))
    figure.line((156, top), (176, top), style="dashed")
    figure.line((156, bottom), (176, bottom), style="dashed")
    figure.arrow((12, 88), (156, 88), thickness=0.6, both_ends=True, head_size=4)
    figure.text((60, 85), "short piece Δ*x* of the line", size=7)
    wave = Waveform(
        figure, corner=(190, 26), size=(58, 44), x_range=(0, 4 * pi), y_range=(-1.05, 1.05)
    )
    wave.polyline(
        [
            (phase_angle, exp(-0.18 * phase_angle) * cos(phase_angle))
            for phase_angle in evenly_spaced(0, 4 * pi, 150)
        ]
    )
    figure.polyline(
        [
            (wave.paper_x(phase_angle), wave.paper_y(exp(-0.18 * phase_angle)))
            for phase_angle in evenly_spaced(0, 4 * pi, 40)
        ],
        thickness=0.7,
        style="dashed",
    )
    figure.text((226, 20), "e^{−αx}")
    figure.text((219, 85), "wave on the line", size=7, italic=True)


@picture()
def transmission_line_cross_sections(figure: Figure) -> None:
    """Microstrip, stripline, coaxial cable and twisted pair with impedance and delay."""
    figure.rectangle((8, 42), size=(52, 12), fill="light-gray")
    figure.rectangle((26, 38.5), size=(16, 3.5), fill="black", thickness=0)
    figure.rectangle((8, 54), size=(52, 3), fill="black", thickness=0)
    figure.text((34, 26), "microstrip", bold=True)
    figure.text((34, 70), "50 Ω: *w* ≈ 2*h*")
    figure.text((34, 80), "6.1 ns/m")
    figure.rectangle((74, 38), size=(52, 19), fill="light-gray")
    figure.rectangle((74, 36), size=(52, 3), fill="black", thickness=0)
    figure.rectangle((74, 56), size=(52, 3), fill="black", thickness=0)
    figure.rectangle((94, 46), size=(12, 3), fill="black", thickness=0)
    figure.text((100, 26), "stripline", bold=True)
    figure.text((100, 70), "50 Ω")
    figure.text((100, 80), "6.9 ns/m")
    figure.circle((164, 47), 13.5, fill="light-gray", thickness=2.2)
    figure.circle((164, 47), 3.4, fill="black", thickness=0)
    figure.text((164, 26), "coaxial", bold=True)
    figure.text((164, 70), "50 or 75 Ω")
    figure.text((164, 80), "≈ 5 ns/m")
    for x in (222, 236):
        figure.circle((x, 47), 7, fill="light-gray")
        figure.circle((x, 47), 3, fill="black", thickness=0)
    figure.text((229, 26), "twisted pair", bold=True)
    figure.text((229, 70), "100 to 120 Ω")
    figure.text((229, 80), "≈ 5 ns/m")
    assert abs(sqrt(3.35) / 0.299792458 - 6.1) < 0.02 and abs(sqrt(4.3) / 0.299792458 - 6.9) < 0.02


@picture()
def reflections_on_open_line(figure: Figure) -> None:
    """The wave bounces between driver and open end, and the end voltage rings toward 3.3 V."""
    step_voltage, source_reflection, load_reflection = 3.3, (50 / 3 - 50) / (50 / 3 + 50), 1
    first_wave = step_voltage * 50 / (50 + 50 / 3)
    assert abs(source_reflection + 0.5) < 1e-12 and abs(first_wave - 2.475) < 1e-9
    source_x, end_x, first_y, step_y = 28, 108, 14, 15
    figure.line((source_x, first_y - 4), (source_x, 90))
    figure.line((end_x, first_y - 4), (end_x, 90))
    figure.text((source_x, 8), "source")
    figure.text((end_x, 8), "open end")
    wave = first_wave
    for bounce in range(5):
        from_x, to_x = (source_x, end_x) if bounce % 2 == 0 else (end_x, source_x)
        figure.arrow(
            (from_x, first_y + step_y * bounce),
            (to_x, first_y + step_y * (bounce + 1)),
            head_size=4.5,
        )
        angle = degrees(atan(step_y / (end_x - source_x))) * (1 if bounce % 2 == 0 else -1)
        figure.text(
            ((from_x + to_x) / 2, first_y + step_y * (bounce + 0.5) - 2.5),
            f"{wave + 1e-09 * (wave > 0) - 1e-09 * (wave < 0):+.2f} V".replace("-", "−"),
            size=7,
            rotation=round(angle, 1),
        )
        wave *= load_reflection if bounce % 2 == 0 else source_reflection
    figure.text((source_x - 5, first_y + 2 * step_y + 2.5), "2*t*_d", size=7, anchor="end")
    figure.text((source_x - 5, first_y + 4 * step_y + 2.5), "4*t*_d", size=7, anchor="end")
    figure.text((end_x + 5, first_y + step_y + 2.5), "*t*_d", size=7, anchor="start")
    figure.text((end_x + 5, first_y + 3 * step_y + 2.5), "3*t*_d", size=7, anchor="start")
    axes = Axes(
        figure,
        corner=(172, 9),
        size=(80, 63),
        x_range=(0, 12),
        y_range=(0, 5),
        x_label="time/*t*_d",
        y_label="open end [V]",
        x_ticks=[0, 4, 8, 12],
        y_ticks=[0, 3.3, 5],
    )
    end_voltage, voltage, wave = [(0, 0)], 0, first_wave
    for bounce in range(6):
        time = 1 + 2 * bounce
        end_voltage += [(time, voltage)]
        voltage += 2 * wave
        end_voltage += [(time, voltage)]
        wave *= source_reflection
    axes.polyline(end_voltage + [(12, voltage)])
    axes.horizontal_line(3.3, style="dashed")
    assert abs(end_voltage[2][1] - 4.95) < 1e-9


@picture()
def line_input_impedance(figure: Figure) -> None:
    """The input impedance changes with line length and repeats every half wavelength."""
    circuit = Circuit(figure)
    axes = Axes(
        figure,
        corner=(146, 9),
        size=(106, 63),
        x_range=(0, 0.5),
        y_range=(0, 4),
        x_label="line length *l*/*λ*",
        y_label="|*Z*_{in}|/*Z*_0",
        x_ticks=[0, 0.125, 0.25, 0.375, 0.5],
        y_ticks=[0, 1, 2, 3, 4],
    )

    def input_impedance(load: float, length: float):
        return (load + 1j * tan(2 * pi * length)) / (1 + 1j * load * tan(2 * pi * length))

    axes.curve(lambda length: abs(input_impedance(2, length)) if abs(length - 0.25) > 1e-6 else 0.5)
    axes.curve(lambda length: min(9, abs(tan(2 * pi * length))), style="dashed", steps=400)
    axes.text((0.01, 3.5), "short circuit\n(dashed)", size=7, anchor="start")
    axes.text((0.25, 0.75), "*Z*_L = 2*Z*_0", size=7)
    circuit.terminal((8, 34))
    circuit.terminal((8, 58))
    figure.line((10, 34), (84, 34), thickness=2.4)
    figure.line((10, 58), (84, 58), thickness=2.4)
    circuit.wire((84, 34), (98, 34))
    circuit.wire((84, 58), (98, 58))
    circuit.part("box", (98, 34), (98, 58))
    figure.text((104, 49), "*Z*_L", size=8, anchor="start")
    figure.arrow((12, 68), (84, 68), thickness=0.7, both_ends=True, head_size=4)
    figure.text((48, 78), "length *l*")
    figure.text((48, 48.5), "*Z*_0, *β*", size=8)
    figure.text((12, 24), "*Z*_{in} →", size=8, anchor="start")


@picture()
def can_bus_end_termination(figure: Figure) -> None:
    """A CAN bus with 120 ohm at both ends and three control units on short stubs."""
    circuit = Circuit(figure)
    high_y, low_y, left, right = 48, 66, 34, 228
    figure.line((left, high_y), (right, high_y), thickness=1.6)
    figure.line((left, low_y), (right, low_y), thickness=1.6)
    for x, side in ((left, -1), (right, 1)):
        figure.rectangle((x - 3.2, high_y + 2), size=(6.4, low_y - high_y - 4), fill="white")
        figure.line((x, high_y), (x, high_y + 2))
        figure.line((x, low_y - 2), (x, low_y))
        figure.text((x + 7 * side, 60), "120 Ω", anchor="start" if side > 0 else "end")
    for x, unit in ((74, "ECU 1"), (131, "ECU 2"), (188, "ECU 3")):
        figure.labeled_box((x - 21, 8), unit, size=(42, 20))
        circuit.wire((x - 6, 28), (x - 6, high_y))
        circuit.wire((x + 6, 28), (x + 6, low_y))
        circuit.connect((x - 6, high_y), (x + 6, low_y))
    figure.text((102, 44), "CAN_H", size=7)
    figure.text((102, 75), "CAN_L", size=7)
    figure.text((131, 88), "keep the stubs to the nodes short", size=7, italic=True)


@picture()
def series_termination_waveforms(figure: Figure) -> None:
    """The line input steps in two halves, while the receiver sees one clean full step."""
    circuit = Circuit(figure)
    circuit.driver((20, 30), size=8)
    circuit.wire((6, 30), (12, 30))
    circuit.wire((28.8, 30), (32, 30))
    circuit.part("resistor", (32, 30), (60, 30), "*R*_S")
    figure.line((60, 30), (104, 30), thickness=2.6)
    figure.text((82, 23), "*Z*_0", size=8)
    circuit.wire((104, 30), (110, 30))
    circuit.driver((118, 30), size=8)
    figure.line((56, 30), (56, 46), thickness=0.5, style="dotted")
    figure.text((56, 54), "A", size=8)
    figure.line((108, 30), (108, 46), thickness=0.5, style="dotted")
    figure.text((108, 54), "B", size=8)
    figure.text((62, 70), "wave: half the voltage out,", size=7, italic=True)
    figure.text((62, 79), "doubled at the open end", size=7, italic=True)
    figure.dot((56, 30), radius=1.6)
    figure.dot((108, 30), radius=1.6)

    def edge(time: float, start: float):
        return max(0, min(1, (time - start) / 0.25))

    times = evenly_spaced(0, 5, 300)
    input_wave = Waveform(
        figure, corner=(160, 8), size=(86, 30), x_range=(0, 5), y_range=(0, 1.1), label="A"
    )
    input_wave.polyline([(time, 0.5 * edge(time, 0.5) + 0.5 * edge(time, 2.5)) for time in times])
    figure.arrow(
        (input_wave.paper_x(0.5), 46),
        (input_wave.paper_x(2.5), 46),
        thickness=0.6,
        both_ends=True,
        head_size=4,
    )
    figure.text((input_wave.paper_x(2.7), 49), "2*t*_d", anchor="start")
    figure.text((input_wave.paper_x(1.5), 19), "half", size=7)
    receiver_wave = Waveform(
        figure, corner=(160, 54), size=(86, 30), x_range=(0, 5), y_range=(0, 1.1), label="B"
    )
    receiver_wave.polyline([(time, edge(time, 1.5)) for time in times])


@picture()
def standing_wave_on_mismatched_line(figure: Figure) -> None:
    """A mismatched load makes the voltage amplitude swing along the line."""
    reflection = 1 / 3
    return_loss = -20 * log10(reflection)
    assert (
        abs(return_loss - 9.54) < 0.01
        and abs((1 + 0.1) / (1 - 0.1) - 1.22) < 0.003
        and (abs((1 + reflection) / (1 - reflection) - 2) < 1e-12)
    )
    axes = Axes(
        figure,
        corner=(34, 9),
        size=(128, 63),
        x_range=(0, 1.25),
        y_range=(0, 1.5),
        x_label="distance from the load/*λ*",
        y_label="|*V*|/|*V*^+|",
        x_ticks=[0, 0.25, 0.5, 0.75, 1, 1.25],
        y_ticks=[0, 0.5, 1, 1.5],
    )

    def envelope(distance: float, load_reflection: float):
        return abs(1 + load_reflection * (cos(4 * pi * distance) - 1j * sin(4 * pi * distance)))

    axes.curve(lambda distance: envelope(distance, reflection))
    axes.curve(lambda distance: 1, style="dashed")
    axes.text((0.75, 0.42), "mismatch *Γ* = 1/3, VSWR = 2", size=7)
    for line, row in enumerate(
        (
            ("|*Γ*|", "RL [dB]", "VSWR"),
            ("0.03", "30", "1.07"),
            ("0.10", "20", "1.22"),
            ("0.32", "10", "1.92"),
            ("0.50", "6", "3.0"),
            ("1", "0", "∞"),
        )
    ):
        for x, cell in zip((184, 212, 243), row):
            figure.text((x, 14 + 13 * line), cell)
    figure.line((172, 17.5), (258, 17.5), thickness=0.6)


@picture()
def skin_depth_in_copper(figure: Figure) -> None:
    """At high frequency only a thin outer ring carries current, and it gets thinner."""

    def skin_depth(frequency: float, conductivity: float = 58e6):
        return sqrt(2 / (2 * pi * frequency * 4e-7 * pi * conductivity))

    assert (
        abs(skin_depth(1e6) - 66.1e-6) < 2e-7
        and abs(skin_depth(50) - 9.35e-3) < 5e-5
        and (abs(skin_depth(1e5) - 0.209e-3) < 1e-6)
    )
    for x, core, label in ((30, 0, "DC"), (88, 11, "high *f*")):
        figure.circle((x, 36), 22, fill="dark-gray")
        figure.circle((x, 36), core, fill="white", thickness=0.6 if core else 0, style="dashed")
        figure.text((x, 72), label)
    figure.arrow((121, 36), (110.5, 36), thickness=0.6, head_size=3.6)
    figure.arrow((90, 36), (98.5, 36), thickness=0.6, head_size=3.6)
    figure.text((116, 30), "*δ*", size=8)
    figure.text((60, 86), "gray: area that carries the current", size=7, italic=True)
    axes = Axes(
        figure,
        corner=(166, 9),
        size=(86, 63),
        x_range=(50, 1e9),
        y_range=(1e-6, 1e-2),
        x_label="frequency [Hz]",
        x_ticks={100: "100", 1e4: "10 k", 1e6: "1 M", 1e8: "100 M"},
        y_ticks={1e-6: "1 µm", 1e-4: "0.1 mm", 1e-2: "10 mm"},
        x_logarithmic=True,
        y_logarithmic=True,
    )
    axes.curve(skin_depth)
    axes.text((2e5, 1.5e-3), "copper: *δ*", size=7.5, anchor="start")
