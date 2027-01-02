"""Real capacitors: impedance, ripple, DC bias, aging, lifetime and discharge."""

from functools import partial
from math import exp, log, log10, pi, sqrt

from drawing import Axes, Figure, LineStyle, evenly_spaced, picture
from drawing.circuits import Circuit


@picture()
def capacitor_equivalent_circuit(figure: Figure) -> None:
    """A ceramic capacitor cut open, and its circuit with series and leakage parts."""
    circuit = Circuit(figure)
    figure.rectangle((10, 24), size=(86, 40), fill="light-gray")
    figure.rectangle((4, 24), size=(8, 40), fill="dark-gray")
    figure.rectangle((94, 24), size=(8, 40), fill="dark-gray")
    for plate in range(6):
        row_y = 30 + 5.6 * plate
        figure.line(
            (12 if plate % 2 else 22, row_y), (84 if plate % 2 else 94, row_y), thickness=1.6
        )
    figure.text((53, 17), "ceramic capacitor, cut open")
    figure.text((53, 77), "many plates in parallel", size=7, italic=True)
    row_y = 34
    circuit.terminal((124, row_y))
    circuit.part("resistor", (126, row_y), (162, row_y), "ESR")
    circuit.part("inductor", (162, row_y), (204, row_y), "ESL")
    circuit.wire((204, row_y), (212, row_y))
    circuit.part("capacitor", (212, row_y), (242, row_y), "*C*")
    circuit.wire((212, row_y), (212, 60))
    circuit.part("resistor", (212, 60), (242, 60), "*R*_{leak}", label_side="below")
    circuit.wire((242, 60), (242, row_y))
    circuit.wire((242, row_y), (252, row_y))
    circuit.terminal((254, row_y))
    circuit.connect((212, row_y), (242, row_y))
    figure.text((166, 60), "ESR 5–50 mΩ\nESL 0.5–2 nH")


@picture()
def capacitor_impedance_self_resonance(figure: Figure) -> None:
    """Impedance falls to the series resistance at resonance and then rises with inductance."""

    def impedance(frequency: float, capacitance: float, resistance: float, inductance: float):
        return resistance + 1j * (
            2 * pi * frequency * inductance - 1 / (2 * pi * frequency * capacitance)
        )

    assert abs(1 / (2 * pi * sqrt(1e-9 * 1e-6)) - 5.03e6) < 1e4
    axes = Axes(
        figure,
        x_range=(1e4, 1e9),
        y_range=(0.001, 100),
        x_label="frequency [Hz]",
        y_label="|*Z*| [Ω]",
        x_ticks={1e4: "10 k", 1e5: "100 k", 1e6: "1 M", 1e7: "10 M", 1e8: "100 M", 1e9: "1 G"},
        y_ticks={0.001: "0.001", 0.01: "0.01", 0.1: "0.1", 1: "1", 10: "10", 100: "100"},
        x_logarithmic=True,
        y_logarithmic=True,
    )

    def impedance_size(capacitance: float, resistance: float, frequency: float) -> float:
        return abs(impedance(frequency, capacitance, resistance, 1e-9))

    parts: tuple[tuple[float, float, LineStyle], ...] = (
        (10e-6, 0.005, "dashed"),
        (1e-6, 0.03, "solid"),
        (1e-7, 0.02, "dotted"),
    )
    for capacitance, resistance, style in parts:
        axes.curve(partial(impedance_size, capacitance, resistance), style=style, steps=400)
    axes.dots([(5.03e6, 0.03)])
    axes.text((1.25e4, 0.06), "10 µF", size=7.5, anchor="start")
    axes.text((6e4, 5), "1 µF", size=7.5, anchor="start")
    axes.text((3.4e5, 9), "100 nF", size=7.5, anchor="start")
    axes.text((8e6, 0.005), "1 µF: self-resonance at 5 MHz", size=7.5, anchor="start")
    axes.text((1.3e8, 6), "all: 1 nH", size=7.5, anchor="end")


@picture()
def capacitor_loss_angle_and_heat(figure: Figure) -> None:
    """The series resistance tilts the impedance by the loss angle and heats with ripple current."""
    origin_x, origin_y = 48, 14
    figure.arrow((origin_x, origin_y), (origin_x + 60, origin_y), thickness=1)
    figure.text((origin_x + 58, origin_y - 5), "*I*", size=8)
    figure.arrow((origin_x, origin_y), (origin_x, origin_y + 68), thickness=1.2)
    figure.text((origin_x - 5, origin_y + 60), "1/(*ωC*)", anchor="end")
    figure.arrow((origin_x, origin_y + 68), (origin_x + 20, origin_y + 68), thickness=1.2)
    figure.text((origin_x + 24, origin_y + 71), "ESR", anchor="start")
    figure.arrow(
        (origin_x, origin_y), (origin_x + 20, origin_y + 68), thickness=1.2, style="dashed"
    )
    figure.text((origin_x + 20, origin_y + 40), "*Z*", size=8, anchor="start")
    figure.arc((origin_x, origin_y), 34, from_angle=-90, to_angle=-73.6, thickness=0.7)
    figure.text((origin_x + 5, origin_y + 46), "*δ*", size=8)
    axes = Axes(
        figure,
        corner=(166, 9),
        size=(86, 63),
        x_range=(0, 4),
        y_range=(0, 0.5),
        x_label="ripple current [A rms]",
        y_label="heat [W]",
        x_ticks=[0, 1, 2, 3, 4],
        y_ticks=[0, 0.25, 0.5],
    )
    assert abs(4 * 0.03 - 0.12) < 1e-12

    def heat(milliohms: float, current: float) -> float:
        return current * current * milliohms / 1e3

    resistors: tuple[tuple[float, LineStyle], ...] = (
        (10, "dashed"),
        (30, "solid"),
        (100, "dotted"),
    )
    for milliohms, style in resistors:
        axes.curve(partial(heat, milliohms), style=style)
    axes.dots([(2, 0.12)])
    axes.text((1.55, 0.30), "100 mΩ", size=7, anchor="end")
    axes.text((3.45, 0.43), "30 mΩ", size=7, anchor="end")
    axes.text((3.9, 0.05), "10 mΩ", size=7, anchor="end")


@picture()
def ceramic_capacitance_under_dc_bias(figure: Figure) -> None:
    """Class 2 ceramics lose much of their capacitance under DC voltage, class 1 does not."""
    axes = Axes(
        figure,
        x_range=(0, 1),
        y_range=(0, 1.2),
        x_label="DC voltage/rated voltage",
        y_label="*C*/*C*(0)",
        x_ticks=[0, 0.25, 0.5, 0.75, 1],
        y_ticks=[0, 0.5, 1],
    )

    def remaining(half_value_voltage: float, voltage: float) -> float:
        return 1 / (1 + (voltage / half_value_voltage) ** 1.8)

    ceramics: tuple[tuple[float, LineStyle], ...] = ((1.15, "solid"), (0.42, "dashed"))
    for half_value_voltage, style in ceramics:
        axes.curve(partial(remaining, half_value_voltage), style=style)
    axes.curve(lambda voltage: 1, style="dotted")
    axes.text((0.99, 1.06), "C0G (class 1)", size=7.5, anchor="end")
    axes.text((0.7, 0.76), "X7R, large case", size=7.5, anchor="start")
    axes.text((0.55, 0.42), "X5R, small case, high *C*", size=7.5, anchor="start")


@picture()
def capacitor_temperature_class_and_aging(figure: Figure) -> None:
    """Temperature classes allow very different changes, and class 2 parts also age."""
    axes = Axes(
        figure,
        corner=(34, 9),
        size=(104, 63),
        x_range=(-75, 150),
        y_range=(-90, 30),
        x_label="temperature [°C]",
        y_label="Δ*C* [%]",
        x_ticks=[-55, 25, 85, 125],
        y_ticks=[-80, -40, 0],
    )
    figure.rectangle(
        (axes.paper_x(-30), axes.paper_y(22)),
        size=(axes.paper_x(85) - axes.paper_x(-30), axes.paper_y(-82) - axes.paper_y(22)),
        fill="light-gray",
        thickness=0.8,
        style="dotted",
    )
    figure.rectangle(
        (axes.paper_x(-55), axes.paper_y(15)),
        size=(axes.paper_x(125) - axes.paper_x(-55), axes.paper_y(-15) - axes.paper_y(15)),
        fill="gray",
    )
    axes.line((-55, 0), (125, 0), thickness=1.6)
    axes.text((35, -11), "X7R: ±15%", size=7)
    axes.text((28, -55), "Y5V", size=7.5)
    aging_axes = Axes(
        figure,
        corner=(180, 9),
        size=(72, 63),
        x_range=(1, 1e5),
        y_range=(0.84, 1.02),
        x_label="hours since heating",
        y_label="*C*/*C*_{ref}",
        x_ticks={1: "1", 100: "100", 1e4: "10^4"},
        y_ticks=[0.85, 0.9, 0.95, 1],
        x_logarithmic=True,
    )
    aging_axes.curve(lambda hours: 1 - 0.025 * log10(hours))
    aging_axes.text((8, 0.885), "−2.5% per\ndecade", size=7, anchor="start")
    assert abs(1 - 0.025 * 4 - 0.9) < 1e-12


@picture()
def electrolytic_lifetime_versus_temperature(figure: Figure) -> None:
    """Every 10 K cooler doubles the life of an aluminum electrolytic capacitor."""
    circuit = Circuit(figure)

    def lifetime_hours(
        temperature: float, rated_hours: float = 2000, rated_temperature: float = 105
    ):
        return rated_hours * 2 ** ((rated_temperature - temperature) / 10)

    assert lifetime_hours(85) == 8000 and lifetime_hours(65) == 32000
    axes = Axes(
        figure,
        corner=(98, 9),
        size=(154, 63),
        x_range=(45, 105),
        y_range=(1e3, 3e5),
        x_label="hot-spot temperature [°C]",
        y_label="life [h]",
        x_ticks=[45, 65, 85, 105],
        y_ticks={1e3: "1000", 1e4: "10^4", 1e5: "10^5"},
        y_logarithmic=True,
    )
    axes.curve(lifetime_hours)
    axes.curve(lambda temperature: lifetime_hours(temperature, 5000), style="dashed")
    axes.dots([(105, 2000), (85, 8000), (65, 32000)])
    axes.text((84, 4300), "2000 h type", size=7.5, anchor="end")
    axes.text((72, 82000), "5000 h type (dashed)", size=7.5, anchor="start")
    axes.horizontal_line(8760 * 5, style="dotted", thickness=0.6)
    axes.text((46, 26000), "5 years", size=7, anchor="start")
    figure.rectangle((18, 24), size=(34, 46), fill="white")
    figure.ellipse((35, 24), radii=(17, 5), fill="light-gray")
    figure.line((28, 22), (42, 26), thickness=0.7)
    figure.line((28, 26), (42, 22), thickness=0.7)
    figure.rectangle((18, 26), size=(7, 44), fill="dark-gray", thickness=0)
    figure.text((38, 52), "Al", size=8)
    circuit.wire((28, 70), (28, 80))
    circuit.wire((42, 70), (42, 80))
    figure.text((35, 90), "vent on top", size=7, italic=True)


@picture()
def capacitor_discharge_to_touch_voltage(figure: Figure) -> None:
    """The voltage decays exponentially and needs 19 s to fall below 60 V."""
    circuit = Circuit(figure)
    circuit.part("capacitor", (34, 20), (34, 70), "*C*", label_side="left")
    circuit.part("resistor", (62, 20), (62, 70))
    circuit.wire((34, 20), (62, 20))
    circuit.part("switch", (62, 20), (100, 20))
    circuit.part("resistor", (100, 20), (100, 70), "*R*_{dis}")
    circuit.wire((34, 70), (100, 70))
    circuit.connect((62, 20), (62, 70))
    figure.text((69, 41), "*R*_{leak}", anchor="start")
    figure.text((66, 86), "active or passive discharge", size=7, italic=True)
    time_to_60_v = 10 * log(400 / 60)
    assert abs(time_to_60_v - 19) < 0.05
    axes = Axes(
        figure,
        corner=(166, 9),
        size=(86, 63),
        x_range=(0, 40),
        y_range=(0, 400),
        x_label="time [s]",
        y_label="voltage [V]",
        x_ticks=[0, 10, 20, 30, 40],
        y_ticks=[0, 200, 400],
    )
    axes.curve(lambda time: 400 * exp(-time / 10))
    axes.horizontal_line(60, style="dashed")
    axes.dots([(time_to_60_v, 60)])
    axes.text((20, 90), "60 V after 19 s", size=7.5, anchor="start")


@picture()
def series_capacitors_and_stored_energy(figure: Figure) -> None:
    """Balancing resistors share the voltage in a series pair, and energy grows with its square."""
    circuit = Circuit(figure)
    figure.text((12, 10), "800 V", anchor="start")
    circuit.wire((38, 14), (80, 14))
    circuit.connect((38, 14))
    for y in (14, 44):
        circuit.part("polarized-capacitor", (38, y), (38, y + 30))
        circuit.part("resistor", (80, y), (80, y + 30), "*R*")
    circuit.wire((38, 44), (80, 44))
    circuit.wire((38, 74), (80, 74))
    circuit.connect((38, 44), (80, 44), (38, 74), (80, 14), (80, 74))
    circuit.ground((38, 74))
    figure.text((27, 31), "*C*_1", anchor="end")
    figure.text((27, 61), "*C*_2", anchor="end")
    figure.text((100, 40), "balancing", size=7, anchor="start", italic=True)
    figure.text((100, 49), "resistors", size=7, anchor="start", italic=True)
    axes = Axes(
        figure,
        corner=(176, 9),
        size=(76, 63),
        x_range=(0, 100),
        y_range=(0, 5),
        x_label="voltage [V]",
        y_label="energy [J]",
        x_ticks=[0, 50, 100],
        y_ticks=[0, 1.25, 5],
    )
    axes.fill_area([(voltage, 0.5e-3 * voltage * voltage) for voltage in evenly_spaced(0, 50, 30)])
    axes.curve(lambda voltage: 0.5e-3 * voltage * voltage)
    axes.dots([(50, 1.25), (100, 5)])
    axes.text((10, 3.6), "1000 µF", size=7.5, anchor="start")
    assert abs(0.5e-3 * 2500 - 1.25) < 1e-12
