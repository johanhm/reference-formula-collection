"""Direct current circuits: basic laws, equivalent sources, power transfer and switching."""

from collections.abc import Callable
from math import cos, exp, pi, sin, sqrt

from drawing import Axes, Figure, LineStyle, picture
from drawing.circuit_parts import PartName
from drawing.circuits import Circuit, parallel


@picture()
def ohms_law(figure: Figure) -> None:
    """A piece of wire as a resistor, and straight current–voltage lines for 2 Ω and 5 Ω."""
    figure.path("M22 24H104A7 15 0 0 1 104 54H22A7 15 0 0 1 22 24Z", fill="light-gray")
    figure.ellipse((104, 39), radii=(7, 15), fill="gray")
    figure.text((104, 42), "*A*", size=8)
    figure.line((4, 39), (15, 39), thickness=1.1)
    figure.line((111, 39), (136, 39), thickness=1.1)
    Circuit(figure).current((111, 39), (134, 39), "*I*", label_offset=(0, -5))
    figure.text((60, 42), "*ρ*", size=8.5)
    figure.arrow((22, 66), (104, 66), thickness=0.7, both_ends=True)
    figure.text((63, 63), "*l*", size=8)
    figure.line((6, 42), (6, 82), thickness=0.5)
    figure.line((132, 42), (132, 82), thickness=0.5)
    figure.arrow((6, 78), (132, 78), thickness=0.7)
    figure.text((68, 87), "voltage *V*")

    axes = Axes(
        figure,
        corner=(178, 10),
        size=(74, 56),
        x_range=(0, 12),
        y_range=(0, 6),
        x_label="voltage [V]",
        y_label="current [A]",
        x_ticks=(0, 6, 12),
        y_ticks=(0, 3, 6),
    )
    axes.curve(lambda voltage: voltage / 2)
    axes.curve(lambda voltage: voltage / 5, style="dashed")
    axes.text((7.4, 4.9), "2 Ω", size=7.5, anchor="end")
    axes.text((8.4, 0.75), "5 Ω", size=7.5, anchor="start")


@picture()
def kirchhoffs_laws(figure: Figure) -> None:
    """A circuit with one node and one loop marked, and all currents and voltages written in."""
    assert abs(12 / (2 + parallel(6, 3)) - 3) < 1e-12
    circuit = Circuit(figure)
    source_x, node_x, right_x, top, bottom = 40, 138, 200, 22, 78
    node = (node_x, top)
    circuit.part("voltage-source", (source_x, top), (source_x, bottom), "12 V", label_side="left")
    circuit.part("resistor", (source_x, top), node, "2 Ω")
    circuit.part("resistor", node, (node_x, bottom), "6 Ω", label_side="left")
    circuit.wire(node, (right_x, top))
    circuit.part("resistor", (right_x, top), (right_x, bottom), "3 Ω", label_side="left")
    circuit.wire((source_x, bottom), (right_x, bottom))
    circuit.connect(node, (node_x, bottom))
    circuit.current((108, top), (130, top), "3 A")
    for x, label in ((node_x, "1 A"), (right_x, "2 A")):
        circuit.current((x, 26), (x, 38), label, label_offset=(5, 3), label_anchor="start")
    figure.circle(node, 9, thickness=0.7, style="dotted")
    figure.text((144, 11), "node: 3 A = 1 A + 2 A", anchor="start", italic=True)
    circuit.voltage((78, 34), (104, 34))
    figure.text((91, 43), "6 V")
    figure.arc((82, 57), 9, from_angle=220, to_angle=-60, thickness=0.8, arrow=True)
    figure.text((89, 90.5), "loop: 12 V = 6 V + 6 V", italic=True)
    circuit.voltage((224, 40), (224, 68), "6 V")


@picture()
def series_parallel_and_divider(figure: Figure) -> None:
    """Two resistors in series, two in parallel, and a voltage divider with a load."""
    circuit = Circuit(figure)
    circuit.part("resistor", (8, 18), (44, 18), "*R*_1")
    circuit.part("resistor", (44, 18), (80, 18), "*R*_2")
    figure.text((44, 34), "series: same current", size=7, italic=True)

    circuit.wire((8, 66), (22, 66))
    circuit.wire((22, 54), (22, 78))
    circuit.part("resistor", (22, 54), (66, 54), "*R*_1")
    circuit.part("resistor", (22, 78), (66, 78), "*R*_2")
    circuit.wire((66, 54), (66, 78))
    circuit.wire((66, 66), (80, 66))
    circuit.connect((22, 66), (66, 66))
    figure.text((44, 91), "parallel: same voltage", size=7, italic=True)

    circuit.part("voltage-source", (122, 12), (122, 80), "12 V", label_side="left")
    circuit.wire((122, 12), (162, 12))
    circuit.part("resistor", (162, 12), (162, 46), "30 kΩ", label_side="left")
    circuit.part("resistor", (162, 46), (162, 80), "10 kΩ", label_side="left")
    circuit.wire((122, 80), (200, 80))
    circuit.wire((162, 46), (200, 46))
    circuit.part("resistor", (200, 46), (200, 80), "100 kΩ")
    circuit.connect((162, 46), (162, 80))
    figure.text((176, 24), "without load: 3.00 V", anchor="start")
    figure.text((176, 35), "with load: 2.79 V", anchor="start")
    figure.text((222, 91), "load", size=7, italic=True)
    with_load = parallel(10, 100)
    assert abs(12 * with_load / (30 + with_load) - 2.79) < 0.002


@picture()
def thevenin_and_norton(figure: Figure) -> None:
    """A network, its voltage source with series resistor, and its current source with resistor."""
    circuit = Circuit(figure)
    figure.rectangle((6, 24), size=(58, 44), fill="light-gray")
    figure.text((35, 43), "sources and\nresistors")
    circuit.wire((64, 32), (78, 32))
    circuit.wire((64, 60), (78, 60))
    circuit.terminal((78, 32))
    circuit.terminal((78, 60))
    figure.text((94, 50), "=", size=13)

    circuit.part("voltage-source", (124, 28), (124, 64), "*V*_{th}", label_side="left")
    circuit.part("resistor", (124, 28), (162, 28), "*R*_{th}")
    circuit.wire((124, 64), (162, 64))
    circuit.terminal((164, 28))
    circuit.terminal((164, 64))
    figure.text((140, 80), "Thévenin", bold=True)
    figure.text((178, 50), "=", size=13)

    circuit.part("current-source", (212, 28), (212, 64), "*I*_N", label_side="left")
    circuit.part("resistor", (236, 28), (236, 64))
    figure.text((242, 48.5), "*R*_{th}", anchor="start")
    circuit.wire((212, 28), (254, 28))
    circuit.wire((212, 64), (254, 64))
    circuit.terminal((256, 28))
    circuit.terminal((256, 64))
    circuit.connect((236, 28), (236, 64))
    figure.arrowhead((212, 36), (212, 30.5))
    figure.text((234, 80), "Norton", bold=True)
    figure.text((35, 80), "linear network", bold=True)


def draw_two_source_circuit(
    figure: Figure,
    x: float,
    total_current: str,
    *,
    voltage_source_on: bool = True,
    current_source_on: bool = True,
    resistor_labels: tuple[str, str] = ("", ""),
) -> None:
    """Circuit with two sources; one that is off becomes a thick wire or two open terminals."""
    circuit = Circuit(figure)
    top, bottom = 24, 70
    middle_x, right_x = x + 30, x + 52
    if voltage_source_on:
        circuit.part("voltage-source", (x, top), (x, bottom))
    else:
        circuit.wire((x, top), (x, bottom), thickness=1.6)
    circuit.part("resistor", (x, top), (middle_x, top), resistor_labels[0])
    circuit.part(
        "resistor",
        (middle_x, top),
        (middle_x, bottom),
        resistor_labels[1],
        label_side="left",
        label_gap=5,
    )
    circuit.wire((middle_x, top), (right_x, top))
    circuit.wire((x, bottom), (right_x, bottom))
    circuit.connect((middle_x, top), (middle_x, bottom))
    if current_source_on:
        circuit.part("current-source", (right_x, top), (right_x, bottom))
        figure.arrow((x + 41, 52), (x + 41, 42), thickness=0.8, head_size=4)
    else:
        circuit.wire((right_x, top), (right_x, 38))
        circuit.wire((right_x, 56), (right_x, bottom))
        figure.circle((right_x, 39), 1.4, fill="white")
        figure.circle((right_x, 55), 1.4, fill="white")
    figure.arrowhead((middle_x, 60), (middle_x, 67))
    figure.text((x + 26, 67), total_current, anchor="end", bold=True)


@picture()
def superposition(figure: Figure) -> None:
    """A circuit with two sources equals the sum of two circuits with one source each."""
    assert 12 / 6 + 3 * 4 / 6 == 4
    draw_two_source_circuit(figure, 22, "4 A", resistor_labels=("4 Ω", "2 Ω"))
    draw_two_source_circuit(figure, 110, "2 A", current_source_on=False)
    draw_two_source_circuit(figure, 198, "2 A", voltage_source_on=False)
    figure.text((18, 36), "12 V", anchor="end")
    figure.text((76, 15), "3 A")
    figure.text((94, 50), "=", size=12)
    figure.text((181, 50), "+", size=12)
    figure.text((48, 86), "both sources", italic=True)
    figure.text((136, 86), "current source open", italic=True)
    figure.text((224, 86), "voltage source shorted", italic=True)


@picture()
def maximum_power_transfer(figure: Figure) -> None:
    """Load power peaks when both resistances are equal, but the efficiency is only 50% there."""
    axes = Axes(
        figure,
        corner=(150, 9),
        size=(102, 63),
        x_range=(0, 5),
        y_range=(0, 1),
        x_label="*R*_L/*R*_{th}",
        y_label="relative value",
        x_ticks=range(6),
        y_ticks=(0, 0.5, 1),
    )
    axes.curve(lambda ratio: 4 * ratio / (1 + ratio) ** 2)
    axes.curve(lambda ratio: ratio / (1 + ratio), style="dashed")
    axes.vertical_line(1, style="dotted")
    axes.text((4.9, 0.4), "power", size=7.5, anchor="end")
    axes.text((4.9, 0.9), "efficiency", size=7.5, anchor="end")

    circuit = Circuit(figure)
    circuit.part("voltage-source", (22, 20), (22, 72), "*V*_{th}")
    circuit.part("resistor", (22, 20), (84, 20), "*R*_{th}")
    circuit.part("adjustable-resistor", (84, 20), (84, 72), "*R*_L")
    circuit.wire((22, 72), (84, 72))
    circuit.current((24, 20), (42, 20), "*I*")
    figure.text((54, 88), "matched: half the power is lost", size=7, italic=True)


@picture()
def first_order_step_response(figure: Figure) -> None:
    """RC and RL circuit with a switch; 63% of the change is done after one time constant."""
    circuit = Circuit(figure)
    circuits: tuple[tuple[float, PartName, str, float, str], ...] = (
        (14, "capacitor", "*C*", 9, "*τ* = *RC*"),
        (58, "inductor", "*L*", 7, "*τ* = *L*/*R*"),
    )
    for top, name, label, label_gap, time_constant in circuits:
        bottom = top + 30
        circuit.part("voltage-source", (20, top), (20, bottom))
        circuit.part("switch", (20, top), (46, top))
        circuit.part("resistor", (46, top), (82, top), "*R*", label_side="below", label_gap=5)
        circuit.part(name, (82, top), (82, bottom), label, label_gap=label_gap)
        circuit.wire((20, bottom), (82, bottom))
        figure.text((52, top + 25), time_constant, size=8)

    axes = Axes(
        figure,
        corner=(146, 9),
        size=(106, 63),
        x_range=(0, 5),
        y_range=(0, 1),
        x_label="time *t*/*τ*",
        y_label="relative value",
        x_ticks=range(6),
        y_ticks=(0, 0.5, 1),
    )
    axes.curve(lambda time: 1 - exp(-time))
    axes.curve(lambda time: exp(-time), style="dashed")
    axes.vertical_line(1, style="dotted")
    axes.dots([(1, 1 - exp(-1))])
    axes.text((1.2, 0.59), "63%", size=7.5, anchor="start")
    axes.text((5, 0.82), "*v*_C or *i*_L", size=7.5, anchor="end")
    axes.text((5, 0.12), "*i*_C or *v*_L", size=7.5, anchor="end")


def second_order_step(damping: float) -> Callable[[float], float]:
    """Step response over the time ω₀t of a circuit with the given damping ratio ζ."""
    if damping < 1:
        frequency = sqrt(1 - damping * damping)

        def ringing(time: float) -> float:
            swing = cos(frequency * time) + damping / frequency * sin(frequency * time)
            return 1 - exp(-damping * time) * swing

        return ringing
    if damping == 1:
        return lambda time: 1 - exp(-time) * (1 + time)

    root = sqrt(damping * damping - 1)
    slow, fast = -damping + root, -damping - root

    def creeping(time: float) -> float:
        return 1 + (fast * exp(slow * time) - slow * exp(fast * time)) / (slow - fast)

    return creeping


@picture()
def rlc_step_response(figure: Figure) -> None:
    """Capacitor voltage of a series circuit after a step: ringing, just not ringing, creeping."""
    circuit = Circuit(figure)
    circuit.part("voltage-source", (16, 18), (16, 70))
    circuit.part("resistor", (16, 18), (48, 18), "*R*")
    circuit.part("inductor", (48, 18), (88, 18), "*L*")
    circuit.part("capacitor", (88, 18), (88, 70), "*C*", label_side="left")
    circuit.wire((16, 70), (88, 70))
    circuit.voltage((100, 30), (100, 58), "*v*_C")

    axes = Axes(
        figure,
        corner=(148, 9),
        size=(104, 63),
        x_range=(0, 14),
        y_range=(0, 1.8),
        x_label="time *ω*_0*t*",
        y_label="*v*_C / step",
        x_ticks=(0, 5, 10),
        y_ticks=(0, 1),
    )
    styles: dict[float, LineStyle] = {0.15: "solid", 1: "dashed", 3: "dotted"}
    for damping, style in styles.items():
        axes.curve(second_order_step(damping), style=style)
    axes.horizontal_line(1, thickness=0.5)
    axes.text((4.9, 1.55), "*ζ* = 0.15", size=7.5, anchor="start")
    axes.text((13.8, 0.62), "*ζ* = 3", size=7.5, anchor="end")
    axes.text((5.2, 0.22), "*ζ* = 1 (dashed)", size=7.5, anchor="start")

    half_period = pi / sqrt(0.75)  # first peak for ζ = 0.5
    assert abs(second_order_step(0.5)(half_period) - 1.163) < 0.001
