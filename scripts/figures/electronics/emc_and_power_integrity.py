"""EMC and power integrity: return paths, coupling, decoupling, filters and measurement."""

from collections.abc import Callable
from functools import partial
from math import log10, pi, sqrt

from drawing import Axes, Figure, LineStyle, evenly_spaced, picture
from drawing.circuits import Circuit, parallel
from drawing.waveforms import Waveform


def decibels(ratio: complex) -> float:
    return 20 * log10(abs(ratio))


@picture()
def differential_and_common_mode_currents(figure: Figure) -> None:
    """Differential current returns on the other wire, common-mode current returns via ground."""
    circuit = Circuit(figure)
    figure.labeled_box((6, 16), "source", size=(30, 38), text_size=7)
    figure.labeled_box((116, 16), "load", size=(30, 38), text_size=7)
    circuit.wire((36, 24), (116, 24), thickness=1.2)
    circuit.wire((36, 46), (116, 46), thickness=1.2)
    figure.line((4, 78), (150, 78), thickness=2.2)
    figure.arrow((48, 19), (64, 19), thickness=1, head_size=4)
    figure.arrow((64, 51), (48, 51), thickness=1, head_size=4)
    figure.text((56, 14), "*i*_d")
    figure.text((56, 61), "*i*_d")
    figure.arrow((82, 19), (98, 19), thickness=1, style="dashed", head_size=4)
    figure.arrow((82, 51), (98, 51), thickness=1, style="dashed", head_size=4)
    figure.text((92, 14), "*i*_{cm}/2")
    figure.text((92, 61), "*i*_{cm}/2")
    circuit.part("capacitor", (131, 54), (131, 78), "*C*_p", label_gap=9)
    circuit.wire((21, 54), (21, 78))
    figure.arrow((98, 72.5), (58, 72.5), thickness=1, style="dashed", head_size=4)
    figure.text((78, 88), "ground, chassis: returns *i*_{cm}", size=7, italic=True)
    levels = [(0, 2.5), (1, 2.5), (1.15, 3.5), (2.6, 3.5), (2.75, 2.5), (4, 2.5)]

    def time_x(time: float):
        return 184 + 15 * time

    def volt_y(volts: float):
        return 78 - 18 * (volts - 0.5)

    figure.polyline([(time_x(time), volt_y(volts)) for time, volts in levels], thickness=1.2)
    figure.polyline([(time_x(time), volt_y(5 - volts)) for time, volts in levels], thickness=1.2)
    figure.line(
        (time_x(0), volt_y(2.5)),
        (time_x(4), volt_y(2.5)),
        thickness=0.7,
        style="dotted",
    )
    figure.arrow(
        (time_x(1.55), volt_y(1.5)),
        (time_x(1.55), volt_y(3.5)),
        thickness=0.7,
        both_ends=True,
        head_size=4,
    )
    figure.text((time_x(1.68), volt_y(2.72)), "2 V", size=7, anchor="start")
    figure.text((time_x(3.0), volt_y(3.4)), "CAN_H", size=7, anchor="start")
    figure.text((time_x(3.0), volt_y(1.45)), "CAN_L", size=7, anchor="start")
    figure.text((time_x(0) - 3, volt_y(2.5) + 2.5), "2.5 V", size=7, anchor="end")
    figure.text((218, 88), "mean stays constant", size=7, italic=True)


@picture()
def loop_area_and_induced_voltage(figure: Figure) -> None:
    """A small loop has little flux and inductance, so fast current steps induce less voltage."""
    for left, width, label in ((10, 60, "large loop"), (92, 60, "return below the trace")):
        height = 44 if left < 50 else 7
        figure.rectangle((left, 24), size=(width, height), fill="light-gray", thickness=1.2)
        figure.arrowhead((left + width / 2, 24), (left + width / 2 + 5, 24))
        figure.arrowhead((left + width / 2 + 5, 24 + height), (left + width / 2, 24 + height))
        figure.labeled_box((left - 5, 24 + height / 2 - 6), "", size=(10, 12))
        figure.text((left + width / 2, 80 if height > 20 else 48), label, size=7, italic=True)
    for flux_x in (26, 40, 54):
        figure.circle((flux_x, 46), 3, thickness=0.6)
        figure.line((flux_x - 2, 44), (flux_x + 2, 48), thickness=0.6)
        figure.line((flux_x - 2, 48), (flux_x + 2, 44), thickness=0.6)
    figure.text((40, 62), "flux: large *L*, *M*", size=7)
    figure.text((122, 58), "flux almost cancels", size=7)
    axes = Axes(
        figure,
        corner=(192, 9),
        size=(60, 63),
        x_range=(0, 2),
        y_range=(0, 20),
        x_label="d*I*/d*t* [A/ns]",
        y_label="voltage [V]",
        x_ticks=[0, 1, 2],
        y_ticks=[0, 10, 20],
    )
    axes.curve(lambda slope: 10 * slope)
    axes.curve(lambda slope: slope, style="dashed")
    axes.dots([(1, 10)])
    axes.text((0.95, 13), "10 nH", size=7.5, anchor="end")
    axes.text((1.95, 3.4), "1 nH", size=7.5, anchor="end")


@picture()
def switch_node_capacitive_coupling(figure: Figure) -> None:
    """Each voltage edge of the switch node pushes a current pulse through stray capacitance."""
    circuit = Circuit(figure)
    circuit.field_effect_transistor((40, 26))
    circuit.field_effect_transistor((40, 60))
    circuit.wire((40, 38), (40, 48))
    circuit.wire((40, 14), (40, 8))
    circuit.wire((40, 72), (40, 80))
    circuit.ground((40, 80))
    circuit.wire((40, 43), (92, 43))
    circuit.connect((40, 43))
    figure.text((68, 38), "switch node", size=7)
    circuit.part("capacitor", (76, 43), (76, 70), "*C*_p")
    figure.line((56, 70), (100, 70), thickness=2.4)
    figure.text((106, 72.5), "heat sink", size=7, anchor="start")
    circuit.connect((76, 43))
    circuit.wire((76, 70), (76, 84))
    figure.arrow((76, 84), (58, 84), thickness=0.8, head_size=4)
    figure.text((82, 89), "back through ground", size=7, anchor="start", italic=True)
    edges = [(0, 0), (1, 0), (1.3, 1), (3, 1), (3.3, 0), (5, 0)]
    voltage_wave = Waveform(
        figure, corner=(172, 10), size=(78, 24), x_range=(0, 5), y_range=(0, 1.1), label="*v*"
    )
    voltage_wave.polyline(edges)
    current_wave = Waveform(
        figure,
        corner=(172, 44),
        size=(78, 34),
        x_range=(0, 5),
        y_range=(-1.1, 1.1),
        label="*i*_{cm}",
    )
    current_wave.polyline(
        [(0, 0), (1, 0), (1, 1), (1.3, 1), (1.3, 0), (3, 0), (3, -1), (3.3, -1), (3.3, 0), (5, 0)]
    )
    figure.text(
        (current_wave.paper_x(1.55), current_wave.paper_y(0.65)),
        "50 V/ns × 20 pF = 1 A",
        size=7,
        anchor="start",
    )
    figure.text((214, 89), "a pulse at every edge", size=7, italic=True)
    assert abs(50e9 * 20e-12 - 1) < 1e-12


@picture()
def supply_network_target_impedance(figure: Figure) -> None:
    """Regulator and capacitors in parallel must stay below the target, but one peak does not."""

    def capacitor_impedance(
        frequency: float, capacitance: float, resistance: float, inductance: float
    ):
        return resistance + 1j * (
            2 * pi * frequency * inductance - 1 / (2 * pi * frequency * capacitance)
        )

    def regulator(frequency: float):
        return 0.002 + 2j * pi * frequency * 20e-9

    def bulk_capacitor(frequency: float):
        return capacitor_impedance(frequency, 100e-6, 0.015, 4e-9)

    def ceramic_10_uf(frequency: float):
        return capacitor_impedance(frequency, 10e-6, 0.005, 1.5e-9)

    def ceramics_100_nf(frequency: float):
        return capacitor_impedance(frequency, 100e-9, 0.02, 0.5e-9) / 6

    axes = Axes(
        figure,
        x_range=(1e3, 1e8),
        y_range=(0.001, 1),
        x_label="frequency [Hz]",
        y_label="|*Z*| [Ω]",
        x_ticks={1e3: "1 k", 1e4: "10 k", 1e5: "100 k", 1e6: "1 M", 1e7: "10 M", 1e8: "100 M"},
        y_ticks={0.001: "1 m", 0.01: "10 m", 0.1: "100 m", 1: "1"},
        x_logarithmic=True,
        y_logarithmic=True,
    )

    def size_of(impedance: Callable[[float], complex], frequency: float) -> float:
        return abs(impedance(frequency))

    branches: tuple[tuple[Callable[[float], complex], LineStyle], ...] = (
        (regulator, "dotted"),
        (bulk_capacitor, "dashed"),
        (ceramic_10_uf, "dashed"),
        (ceramics_100_nf, "dashed"),
    )
    for impedance, style in branches:
        axes.curve(partial(size_of, impedance), thickness=0.7, style=style, steps=300)

    def network(frequency: float):
        return abs(
            parallel(
                regulator(frequency),
                bulk_capacitor(frequency),
                ceramic_10_uf(frequency),
                ceramics_100_nf(frequency),
            )
        )

    axes.curve(network, thickness=1.6, steps=500)
    axes.horizontal_line(0.05, style="dash-dot")
    peak = max(network(10**exponent) for exponent in evenly_spaced(6, 7.6, 600))
    assert 0.03 < peak < 0.4
    axes.text((1.2e3, 0.06), "target 50 mΩ", size=7.5, anchor="start")
    axes.text((1.3e3, 0.0037), "regulator", size=7, anchor="start")
    axes.text((1.55e4, 0.16), "100 µF", size=7, anchor="start")
    axes.text((1.0e5, 0.22), "10 µF", size=7, anchor="start")
    axes.text((2.7e7, 0.0022), "6 × 100 nF", size=7, anchor="start")


@picture()
def decoupling_capacitor_loop(figure: Figure) -> None:
    """A small current loop at the chip limits the voltage kick, then the capacitor drains."""
    figure.rectangle((6, 52), size=(126, 4), fill="light-gray", thickness=0.7)
    figure.rectangle((6, 66), size=(126, 3), fill="dark-gray", thickness=0.7)
    figure.rectangle((6, 76), size=(126, 3), fill="dark-gray", thickness=0.7)
    figure.rectangle((6, 56), size=(126, 26), thickness=0.7)
    figure.text((136, 69), "GND", size=7, anchor="start")
    figure.text((136, 80), "VDD", size=7, anchor="start")
    figure.rectangle((78, 26), size=(46, 22), fill="gray")
    figure.text((101, 34), "IC", size=8)
    figure.rectangle((84, 48), size=(6, 4), fill="black", thickness=0)
    figure.rectangle((112, 48), size=(6, 4), fill="black", thickness=0)
    figure.rectangle((38, 36), size=(28, 12), fill="white")
    figure.rectangle((38, 36), size=(6, 12), fill="dark-gray")
    figure.rectangle((60, 36), size=(6, 12), fill="dark-gray")
    figure.text((52, 31), "*C*", size=8)
    figure.line((60, 50.5), (90, 50.5), thickness=2.2)
    figure.line((28, 50.5), (44, 50.5), thickness=2.2)
    figure.line((30, 52), (30, 66), thickness=2)
    figure.line((70, 52), (70, 76), thickness=2)
    figure.line((115, 52), (115, 66), thickness=2)
    figure.polyline(
        [
            (50, 42),
            (74, 42),
            (87, 44),
            (87, 40),
            (114, 40),
            (114, 62),
            (31, 62),
            (31, 42),
            (44, 42),
        ],
        thickness=0.8,
        style="dashed",
    )
    figure.text((66, 91), "dashed: keep this loop small", size=7, italic=True)
    figure.arrowhead((98, 40), (104, 40), size=4.5)
    inductance, capacitance, current_step, rise_time = 1e-9, 1e-6, 1, 10e-9
    assert (
        abs(inductance * current_step / rise_time - 0.1) < 1e-12
        and abs(100e-9 * current_step / capacitance - 0.1) < 1e-12
    )
    drop = [(0, 0), (20, 0), (20, 0.1), (30, 0.11), (30, 0.01)] + [
        (30 + time, 0.01 + time * 1e-9 / capacitance * 1.0) for time in (0, 90)
    ]
    supply_wave = Waveform(
        figure,
        corner=(186, 14),
        size=(62, 60),
        x_range=(0, 125),
        y_range=(-0.13, 0.012),
        label="*V*_{DD}",
    )
    supply_wave.polyline([(time, -volts) for time, volts in drop], thickness=1.3)
    figure.text(
        (supply_wave.paper_x(33), supply_wave.paper_y(-0.095)), "*L*: 0.1 V", size=7, anchor="start"
    )
    figure.text((supply_wave.paper_x(75), supply_wave.paper_y(-0.122)), "*C*: slow ramp", size=7)
    figure.text((215, 88), "1 A step in 10 ns", size=7, italic=True)


@picture()
def damped_input_filter(figure: Figure) -> None:
    """The undamped LC filter peaks at resonance, and a series RC branch removes the peak."""
    circuit = Circuit(figure)
    inductance, capacitance = 4.7e-6, 10e-6
    resonance = 1 / (2 * pi * sqrt(inductance * capacitance))
    damping_resistance = sqrt(inductance / capacitance)
    damping_capacitance = 4 * capacitance
    assert abs(resonance - 23.2e3) < 100 and abs(damping_resistance - 0.686) < 0.001
    circuit.terminal((10, 22))
    circuit.part("inductor", (12, 22), (52, 22), "*L*")
    circuit.wire((52, 22), (122, 22))
    circuit.terminal((124, 22))
    circuit.part("capacitor", (52, 22), (52, 74), "*C*", label_side="left")
    circuit.part("resistor", (86, 22), (86, 48), "*R*_d")
    circuit.part("polarized-capacitor", (86, 48), (86, 74), "*C*_d")
    circuit.connect((52, 22), (86, 22))
    circuit.ground((52, 74))
    circuit.ground((86, 74))
    figure.text((12, 14), "supply", size=7)
    figure.text((122, 14), "converter", size=7)
    figure.text((69, 91), "*L* = 4.7 µH, *C* = 10 µF", size=7, italic=True)

    def shunt(frequency: float, damped: bool):
        return parallel(
            1 / (2j * pi * frequency * capacitance),
            20,
            *(
                [damping_resistance + 1 / (2j * pi * frequency * damping_capacitance)]
                if damped
                else []
            ),
        )

    def gain(frequency: float, damped: bool):
        return shunt(frequency, damped) / (
            shunt(frequency, damped) + 2j * pi * frequency * inductance + 0.01
        )

    axes = Axes(
        figure,
        corner=(166, 9),
        size=(86, 63),
        x_range=(1e3, 1e6),
        y_range=(-60, 40),
        x_label="frequency [Hz]",
        y_label="gain [dB]",
        x_ticks={1e3: "1 k", 1e4: "10 k", 1e5: "100 k", 1e6: "1 M"},
        y_ticks=[-40, 0, 40],
        x_logarithmic=True,
    )
    axes.curve(lambda frequency: decibels(gain(frequency, False)), style="dashed", steps=400)
    axes.curve(lambda frequency: decibels(gain(frequency, True)), steps=400)
    axes.text((3.6e4, 25), "undamped", size=7.5, anchor="start")
    axes.text((1.5e3, -22), "damped", size=7.5, anchor="start")


@picture()
def common_mode_choke_flux(figure: Figure) -> None:
    """Common-mode currents add their flux in the core, load currents cancel it."""
    circuit = Circuit(figure)
    for center_x, label, is_common_mode in (
        (46, "common mode: flux adds", True),
        (132, "differential: flux cancels", False),
    ):
        figure.circle((center_x, 42), 24, fill="gray")
        figure.circle((center_x, 42), 13, fill="white")
        for turn in range(5):
            x = center_x - 13 + 6.5 * turn
            bend = 2.2 * (turn - 2) ** 2 * 0.6
            figure.line((x - 1.5, 15 + bend), (x + 1.5, 31.5 + bend * 0.5), thickness=1.3)
            figure.line((x - 1.5, 69 - bend), (x + 1.5, 52.5 - bend * 0.5), thickness=1.3)
        circuit.wire((center_x - 40, 10), (center_x - 15, 10), (center_x - 14.5, 20))
        circuit.wire((center_x + 14, 20), (center_x + 15, 10), (center_x + 38, 10))
        circuit.wire((center_x - 40, 74), (center_x - 15, 74), (center_x - 14.5, 64))
        circuit.wire((center_x + 14, 64), (center_x + 15, 74), (center_x + 38, 74))
        figure.arrowhead((center_x - 32, 10), (center_x - 25, 10))
        start_x, end_x = (
            (center_x - 32, center_x - 25) if is_common_mode else (center_x - 25, center_x - 32)
        )
        figure.arrowhead((start_x, 74), (end_x, 74), size=5)
        figure.text((center_x, 89), label, size=7, italic=True)
        if is_common_mode:
            figure.arc((center_x, 42), 9, from_angle=220, to_angle=-40, thickness=0.8, arrow=True)
        figure.text((center_x, 44.5), "*Φ*" if is_common_mode else "0")
    figure.text((182, 30), "*L* = 100 µH, *k* = 0.99:", anchor="start")
    figure.text((182, 44), "common 199 µH", anchor="start", bold=True)
    figure.text((182, 56), "differential 1 µH", anchor="start", bold=True)
    assert abs(100 * 1.99 - 199) < 1e-9


@picture()
def emc_voltage_scale_and_test_setup(figure: Figure) -> None:
    """The dBµV scale from 1 µV to 1 V, and the test setup that measures conducted emission."""
    circuit = Circuit(figure)
    left, width = 14, 234

    def level_x(level: float):
        return left + width * level / 120

    figure.line((left, 24), (left + width, 24), thickness=1)
    for level in range(0, 121, 10):
        figure.line(
            (level_x(level), 24),
            (level_x(level), 24 - (5 if level % 20 == 0 else 3)),
            thickness=0.8,
        )
        if level % 20 == 0:
            figure.text((level_x(level), 15), str(level))
            figure.text(
                (level_x(level), 34),
                ("1 µV", "10 µV", "100 µV", "1 mV", "10 mV", "100 mV", "1 V")[level // 20],
            )
    figure.text((level_x(120) + 8, 6.5), "dBµV", size=7, anchor="end")
    line_y = 54
    circuit.terminal((18, line_y), "+12 V", label_side="below")
    circuit.wire((20, line_y), (34, line_y))
    circuit.part("inductor", (34, line_y), (74, line_y), "5 µH", label_side="below", label_gap=6)
    circuit.wire((74, line_y), (176, line_y))
    figure.labeled_box((176, 46), "ECU\nunder test", size=(40, 34), text_size=7)
    circuit.part("capacitor", (92, line_y), (92, 72), "0.1 µF")
    circuit.wire((92, 72), (92, 76), (128, 76))
    figure.labeled_box((128, 68), "receiver", size=(34, 16), fill="gray", text_size=7)
    circuit.connect((92, line_y))
    figure.text((145, 92 - 1), "50 Ω input", size=7)
    figure.text((52, 82), "artificial network", size=7, italic=True)
    circuit.wire((196, 80), (196, 84))
    circuit.ground((196, 84))
    assert (
        abs(20 * log10(1 / 1e-6) - 120) < 1e-9 and abs(10 * log10(1e-6**2 / 50 / 1e-3) + 107) < 0.02
    )
