"""Semiconductor devices: doping, pn junction, diode, transistors and the heat path."""

from collections.abc import Callable
from functools import partial
from math import exp, log, sqrt

from drawing import Axes, Figure, evenly_spaced, picture
from drawing.circuits import Circuit

BOLTZMANN, ELEMENTARY_CHARGE = 1.380649e-23, 1.602176634e-19
THERMAL_VOLTAGE = BOLTZMANN * 300 / ELEMENTARY_CHARGE  # at 300 K


@picture()
def doping_and_resistivity(figure: Figure) -> None:
    """Silicon lattices with one donor or acceptor atom, and resistivity falling with doping."""
    for lattice_left, dopant, donates_electron in ((14, "P", True), (88, "B", False)):
        for column in range(3):
            figure.line(
                (lattice_left - 9, 16 + 20 * column),
                (lattice_left + 49, 16 + 20 * column),
                thickness=0.6,
            )
            figure.line(
                (lattice_left + 20 * column, 7), (lattice_left + 20 * column, 65), thickness=0.6
            )
        for column in range(3):
            for row in range(3):
                is_dopant = column == row == 1
                figure.labeled_circle(
                    (lattice_left + 20 * column, 16 + 20 * row),
                    dopant if is_dopant else "Si",
                    radius=6,
                    fill="gray" if is_dopant else "white",
                    text_size=7,
                )
        if donates_electron:
            figure.dot((lattice_left + 30, 26))
            figure.arrow(
                (lattice_left + 32, 26), (lattice_left + 48, 26), thickness=0.7, head_size=4
            )
        else:
            figure.circle((lattice_left + 30, 36), 2.2, fill="white")
            figure.curved_arrow(
                (lattice_left + 30, 39),
                (lattice_left + 38, 46),
                bent_towards=(lattice_left + 30, 46),
                thickness=0.7,
                head_size=4,
            )
    figure.text((34, 76), "n-type: donor P\ngives a free electron", size=7)
    figure.text((108, 76), "p-type: acceptor B\nleaves a hole", size=7)

    # Arora model of the mobility: doping in cm⁻³, mobility in m²/(V·s)
    def electron_mobility(doping: float):
        return (88 + 1252 / (1 + 0.698e-17 * doping)) * 1e-4

    def hole_mobility(doping: float):
        return (54.3 + 407 / (1 + 0.374e-17 * doping)) * 1e-4

    def resistivity(doping: float, mobility: Callable[[float], float]):
        return 1 / (ELEMENTARY_CHARGE * doping * 1e6 * mobility(doping))

    axes = Axes(
        figure,
        corner=(184, 8),
        size=(68, 62),
        x_range=(1e20, 1e25),
        y_range=(1e-5, 10),
        x_label="doping [m⁻³]",
        x_ticks={1e20: "10^{20}", 1e22: "10^{22}", 1e24: "10^{24}"},
        y_ticks={1e-5: "10^{−5}", 1e-3: "10^{−3}", 0.1: "0.1", 10: "10"},
        x_logarithmic=True,
        y_logarithmic=True,
    )
    axes.curve(lambda doping: resistivity(doping * 1e-6, electron_mobility))
    axes.curve(lambda doping: resistivity(doping * 1e-6, hole_mobility), style="dashed")
    axes.text((4e22, 1.2), "*ρ* [Ω·m]", size=7.5, anchor="start")
    axes.text((1.2e23, 0.05), "p", size=7.5, anchor="start")
    axes.text((1.5e21, 1.5e-3), "n", size=7.5, anchor="start")
    assert abs(resistivity(1e15, electron_mobility) - 0.047) < 0.001


@picture()
def pn_junction_depletion_zone(figure: Figure) -> None:
    """The depletion zone reaches mainly into the weakly doped side, and its capacitance falls."""
    junction_x, p_side_width, n_side_width = 78, 12, 34
    figure.rectangle((8, 6), size=(70, 22), fill="light-gray")
    figure.rectangle((78, 6), size=(82, 22), fill="white")
    figure.rectangle(
        (junction_x - p_side_width, 6), size=(p_side_width, 22), fill="gray", thickness=0.6
    )
    figure.rectangle((junction_x, 6), size=(n_side_width, 22), fill="gray", thickness=0.6)
    for y in (12, 19, 26):
        figure.text((junction_x - 6, y + 0.6), "−", size=8)
        for dx in (6, 17, 28):
            figure.text((junction_x + dx, y + 0.6), "+", size=7)
    figure.text((34, 20), "p", size=9)
    figure.text((138, 20), "n", size=9)
    figure.text((junction_x + 12, 37), "", size=7)  # empty, kept so the file stays the same
    figure.arrow(
        (junction_x - p_side_width, 33.5),
        (junction_x + n_side_width, 33.5),
        thickness=0.6,
        both_ends=True,
        head_size=3.6,
    )
    figure.text((junction_x + n_side_width + 4, 36), "*w*", size=8, anchor="start")
    figure.line((8, 42), (160, 42), thickness=0.5)
    figure.polyline(
        [
            (8, 42),
            (junction_x - p_side_width, 42),
            (junction_x, 60),
            (junction_x + n_side_width, 42),
            (160, 42),
        ],
        thickness=1.2,
    )
    figure.text((12, 54), "field *E*", anchor="start")
    potential = (
        [(8, 86), (junction_x - p_side_width, 86)]
        + [
            (junction_x - p_side_width + t, 86 - 5 * (t / p_side_width) ** 2)
            for t in evenly_spaced(0, p_side_width, 10)
        ]
        + [
            (junction_x + t, 81 - 14.3 * (1 - (1 - t / n_side_width) ** 2))
            for t in evenly_spaced(0, n_side_width, 20)
        ]
        + [(160, 66.7)]
    )
    figure.polyline(potential, thickness=1.2)
    figure.text((12, 80), "potential", anchor="start")
    figure.arrow((150, 86), (150, 67.5), thickness=0.6, both_ends=True, head_size=3.6)
    figure.line((112, 86), (160, 86), thickness=0.5, style="dotted")
    figure.text((146, 79), "*V*_{bi}", anchor="end")
    built_in_voltage = 0.02585 * log(1e18 * 1e16 / 1e20)
    zone_width_um = (
        sqrt(2 * 11.7 * 8.854e-14 / 1.602e-19 * (1e-18 + 1e-16) * built_in_voltage) * 1e4
    )
    assert abs(built_in_voltage - 0.833) < 0.002 and abs(zone_width_um - 0.33) < 0.005
    axes = Axes(
        figure,
        corner=(196, 10),
        size=(56, 58),
        x_range=(0, 20),
        y_range=(0, 1),
        x_label="reverse voltage [V]",
        x_ticks=[0, 10, 20],
        y_ticks=[0, 0.5, 1],
    )
    axes.curve(lambda reverse_voltage: 1 / sqrt(1 + reverse_voltage / 0.83))
    axes.text((6, 0.66), "capacitance\n*C*/*C*(0)", size=7, anchor="start")


@picture()
def diode_current_voltage_curves(figure: Figure) -> None:
    """The diode current rises exponentially: a steep bend linearly, a straight line on a log scale."""
    circuit = Circuit(figure)
    saturation_current = 1e-14

    def diode_current(voltage: float):
        return saturation_current * (exp(voltage / THERMAL_VOLTAGE) - 1)

    voltage_at_10_ma = THERMAL_VOLTAGE * log(1e-2 / saturation_current + 1)
    differential_resistance = THERMAL_VOLTAGE / 1e-2
    assert (
        abs(differential_resistance - 2.585) < 0.001
        and abs(THERMAL_VOLTAGE * log(10) - 0.0595) < 0.0002
    )
    axes = Axes(
        figure,
        corner=(34, 9),
        size=(88, 63),
        x_range=(0.5, 0.8),
        y_range=(0, 20),
        x_label="voltage [V]",
        y_label="current [mA]",
        x_ticks=[0.5, 0.6, 0.7, 0.8],
        y_ticks=[0, 10, 20],
    )
    axes.curve(lambda voltage: 1e3 * diode_current(voltage), steps=400)
    axes.polyline(
        [
            (voltage_at_10_ma + offset, 10 + 1e3 * offset / differential_resistance)
            for offset in (-0.0258, 0.0232)
        ],
        thickness=0.8,
        style="dashed",
    )
    axes.dots([(voltage_at_10_ma, 10)])
    axes.text((0.70, 9.4), "slope 1/*r*_d", size=7.5, anchor="end")
    circuit.part("diode", (40, 20), (84, 20))
    figure.text((48, 30), "*I* →")
    log_axes = Axes(
        figure,
        corner=(164, 9),
        size=(88, 63),
        x_range=(0.2, 0.8),
        y_range=(1e-9, 1e-1),
        x_label="voltage [V]",
        y_label="current [A]",
        x_ticks=[0.2, 0.4, 0.6, 0.8],
        y_ticks={1e-9: "1 n", 1e-6: "1 µ", 1e-3: "1 m"},
        y_logarithmic=True,
    )
    log_axes.curve(diode_current)
    voltage_at_1_ua = THERMAL_VOLTAGE * log(1e-6 / saturation_current)
    log_axes.line((voltage_at_1_ua, 1e-6), (voltage_at_1_ua + 0.0595, 1e-6), thickness=0.8)
    log_axes.line((voltage_at_1_ua + 0.0595, 1e-6), (voltage_at_1_ua + 0.0595, 1e-5), thickness=0.8)
    log_axes.text((0.55, 1.5e-7), "60 mV for\n10 × *I*", size=7.5, anchor="start")


@picture()
def bipolar_transistor_output_curves(figure: Figure) -> None:
    """The collector current follows the base current, and the load line gives the working point."""
    circuit = Circuit(figure)
    transistor = circuit.bipolar_transistor((62, 56))
    circuit.terminal((62, 8), "*V*_{CC}")
    circuit.part("resistor", (62, 10), (62, 44), "*R*_C")
    circuit.wire(transistor.emitter, (62, 80))
    circuit.ground((62, 80))
    circuit.part("resistor", (14, 56), transistor.base, "*R*_B")
    circuit.terminal((12, 56))
    circuit.current((62, 68), (62, 78), "*I*_C + *I*_B", label_offset=(6, 3), label_anchor="start")
    figure.text((38, 67), "*I*_B →", anchor="end")
    circuit.wire((62, 41), (84, 41))
    circuit.connect((62, 41))
    circuit.terminal((86, 41), "*V*_{CE}", label_side="right")
    axes = Axes(
        figure,
        corner=(152, 9),
        size=(100, 63),
        x_range=(0, 12),
        y_range=(0, 10),
        x_label="*V*_{CE} [V]",
        y_label="*I*_C [mA]",
        x_ticks=[0, 4, 8, 12],
        y_ticks=[0, 5, 10],
    )

    def collector_current(base_current_ua: float, voltage: float) -> float:
        return 0.2 * base_current_ua * (1 - exp(-voltage / 0.12)) * (1 + voltage / 80)

    for base_current_ua in (10, 20, 30, 40):
        axes.curve(partial(collector_current, base_current_ua), thickness=1)
        axes.text(
            (11.8, 0.2 * base_current_ua * 1.15 + 0.45),
            f"{base_current_ua} µA",
            size=6.5,
            anchor="end",
        )
    axes.polyline([(0, 8), (12, 0)], thickness=1, style="dashed")
    axes.dots([(12 * (1 - 4.3 / 8), 4.3)])
    axes.text((1.0, 8.6), "load line", size=7, anchor="start")


@picture()
def mosfet_cross_section_and_curves(figure: Figure) -> None:
    """The gate forms a channel, and the current saturates beyond the dashed line V_DS = V_ov."""
    circuit = Circuit(figure)
    figure.rectangle((8, 40), size=(110, 40), fill="light-gray")
    figure.text((63, 74), "p body")
    figure.path("M14 40H40V52Q40 56 36 56H18Q14 56 14 52Z", fill="hatched")
    figure.path("M86 40H112V52Q112 56 108 56H90Q86 56 86 52Z", fill="hatched")
    figure.rectangle((38, 35), size=(50, 5), fill="white")
    figure.rectangle((38, 24), size=(50, 11), fill="dark-gray")
    figure.text((63, 32), "gate")
    figure.line((40, 41.8), (86, 41.8), thickness=2.6)
    circuit.wire((63, 24), (63, 12))
    circuit.wire((27, 40), (27, 12))
    circuit.wire((99, 40), (99, 12))
    figure.text((27, 9), "S", size=8)
    figure.text((63, 9), "G", size=8)
    figure.text((99, 9), "D", size=8)
    figure.text((27, 66), "n⁺")
    figure.text((99, 66), "n⁺")
    figure.arrow((63, 60), (63, 44.5), thickness=0.6, head_size=4)
    figure.text((63, 66), "channel", size=7)
    axes = Axes(
        figure,
        corner=(156, 9),
        size=(96, 63),
        x_range=(0, 5),
        y_range=(0, 5),
        x_label="*V*_{DS} [V]",
        y_label="*I*_D/*k* [V²]",
        x_ticks=[0, 1, 2, 3, 4, 5],
        y_ticks=[0, 2, 4],
    )

    def drain_current(overdrive: float, voltage: float) -> float:
        if voltage < overdrive:
            return overdrive * voltage - voltage * voltage / 2
        return overdrive * overdrive / 2

    for overdrive in (1, 2, 3):
        axes.curve(partial(drain_current, overdrive))
        axes.text(
            (4.9, overdrive * overdrive / 2 + (0.25 if overdrive < 3 else -0.55)),
            f"*V*_{{ov}} = {overdrive} V",
            size=7,
            anchor="end",
        )
    axes.curve(
        lambda voltage: voltage * voltage / 2, from_x=0, to_x=3.16, thickness=0.8, style="dashed"
    )
    axes.text((0.1, 3.9), "ohmic", size=7, anchor="start", italic=True)
    axes.text((0.1, 3.35), "region", size=7, anchor="start", italic=True)


@picture()
def heat_path_to_ambient(figure: Figure) -> None:
    """Chip, case, heat sink and air, and the same heat path as a series of thermal resistances."""
    circuit = Circuit(figure)
    figure.rectangle((10, 60), size=(92, 8), fill="dark-gray")
    for fin_x in range(12, 100, 11):
        figure.rectangle((fin_x, 68), size=(4, 18), fill="dark-gray")
    figure.rectangle((26, 56), size=(60, 4), fill="hatched", thickness=0.6)
    figure.rectangle((26, 44), size=(60, 12), fill="white")
    figure.rectangle((44, 38), size=(24, 6), fill="black")
    figure.rectangle((36, 24), size=(40, 20), thickness=0.7, style="dashed")
    figure.text((56, 19), "chip: *T*_j")
    figure.text((90, 53), "case *T*_c", anchor="start")
    figure.text((108, 68), "sink *T*_s", anchor="start")
    figure.text((108, 84), "air *T*_a", anchor="start")
    assert 85 + 5 * (1.5 + 0.5 + 8) == 135
    circuit.part("current-source", (150, 24), (150, 72))
    figure.text((150, 88), "*P* = 5 W")
    circuit.wire((150, 24), (156, 24))
    figure.arrow((140, 53), (140, 43), thickness=0.8, head_size=4)
    nodes = [156, 188, 220, 252]
    for index, resistance in enumerate(("1.5", "0.5", "8")):
        circuit.part("resistor", (nodes[index], 24), (nodes[index + 1], 24))
        figure.text(((nodes[index] + nodes[index + 1]) / 2, 14), resistance)
    circuit.wire((252, 24), (252, 72), (150, 72))
    for node_x in nodes:
        figure.dot((node_x, 24), radius=1.6)
    figure.text((160, 38), "*T*_j = 135 °C", anchor="start")
    figure.text((248, 38), "*T*_a = 85 °C", anchor="end")
    figure.text((204, 52), "resistances in K/W", size=7, italic=True)
