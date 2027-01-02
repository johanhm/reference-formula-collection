"""Power systems: three phases, per-unit values, lines, power flow, faults and protection."""

from cmath import rect
from functools import partial
from math import cos, exp, pi, radians, sin, sqrt

from drawing import Axes, Figure, LineStyle, Point, evenly_spaced, picture

PHASE_STYLES: tuple[LineStyle, ...] = ("solid", "dashed", "dotted")


@picture()
def three_phase_power(figure: Figure) -> None:
    """The power of each phase pulses, but the sum of all three (thick line) is constant."""
    load_angle = radians(36.87)  # power factor 0.8

    def phase_power(milliseconds: float, number: int) -> float:
        angle = 2 * pi * milliseconds / 20 - 2 * pi * number / 3
        return 2 / 3 / cos(load_angle) * cos(angle) * cos(angle - load_angle)

    axes = Axes(
        figure,
        x_range=(0, 20),
        y_range=(-0.25, 1.25),
        x_label="time [ms], 50 Hz",
        y_label="power / total P",
        x_ticks=(0, 5, 10, 15, 20),
        y_ticks=(0, 0.5, 1),
    )
    for number, style in enumerate(PHASE_STYLES):
        axes.curve(partial(phase_power, number=number), thickness=0.9, style=style)
    for time in evenly_spaced(0, 20, 50):
        assert abs(sum(phase_power(time, number) for number in range(3)) - 1) < 1e-9
    axes.horizontal_line(1, thickness=1.7)
    axes.horizontal_line(0, thickness=0.5)
    axes.text((0.2, 1.07), "sum of the three phases: constant", anchor="start")


@picture()
def per_unit_system(figure: Figure) -> None:
    """Generator, transformer, line and load, with their impedances in ohms and per unit."""
    figure.circle((16, 26), 10, fill="white")
    figure.text((16, 28.6), "~", size=10)
    figure.line((26, 26), (66, 26), thickness=1.2)
    figure.line((46, 14), (46, 38), thickness=2)
    figure.circle((75, 26), 9)
    figure.circle((87, 26), 9)
    figure.line((96, 26), (124, 26), thickness=1.2)
    figure.line((110, 14), (110, 38), thickness=2)
    figure.zigzag((124, 26), (164, 26))
    figure.line((164, 26), (214, 26), thickness=1.2)
    figure.line((190, 14), (190, 38), thickness=2)
    figure.arrow((214, 26), (232, 26), thickness=1.2)
    figure.text((236, 28.5), "load", size=7.3, anchor="start")
    figure.text((38, 10), "110 kV", size=7.3)
    figure.text((112, 10), "20 kV", size=7.3)
    figure.text((144, 14), "line", size=7.3)
    figure.text((81, 49), "10 MVA", size=7)

    table = (
        ("", "transformer", "line", "sum"),
        ("in ohms at 20 kV", "4.0", "6.0", "10.0"),
        ("per unit", "0.10", "0.15", "0.25"),
    )
    for row_number, (row_name, *values) in enumerate(table):
        y = 63 + 11.5 * row_number
        is_bold = row_number != 1
        figure.text((4, y), row_name, size=7.3, anchor="start", bold=is_bold)
        for x, value in zip((104, 166, 222), values, strict=True):
            figure.text((x, y), value, size=7.3, bold=is_bold)
    figure.line((4, 66), (258, 66), thickness=0.8)

    base_impedance = 20e3**2 / 10e6
    base_current = 10e6 / sqrt(3) / 20e3
    assert base_impedance == 40
    assert abs(base_current / 0.25 - 1155) < 1  # fault current at the load


@picture()
def voltage_drop(figure: Figure) -> None:
    """A line with R and X, and the phasors: V_s is V_r plus R·I plus jX·I."""
    figure.zigzag((20, 20), (52, 20), teeth=5, amplitude=3)
    figure.coil((62, 20), (96, 20), amplitude=3.6)
    for start_x, end_x in ((6, 20), (52, 62), (96, 116)):
        figure.line((start_x, 20), (end_x, 20))
    for y in (20, 52):
        for x in (6, 116):
            figure.dot((x, y), radius=1.6)
    figure.line((6, 52), (116, 52))
    figure.text((36, 12), "*R*", size=8)
    figure.text((79, 12), "*X*", size=8)
    figure.text((8, 39), "*V*_s", size=8, anchor="start")
    figure.text((114, 39), "*V*_r", size=8, anchor="end")
    figure.arrow((50, 30), (72, 30), thickness=0.8)
    figure.text((61, 40), "*I*", size=8)

    size, angle, resistance, reactance = 0.32, radians(30), 0.35, 0.9
    received = 1 + 0j
    current = rect(size, -angle)
    after_resistance = received + current * resistance
    sent = received + current * (resistance + 1j * reactance)
    origin = (134, 60)

    def on_paper(value: complex) -> Point:
        return origin[0] + 88 * value.real, origin[1] - 88 * value.imag

    figure.arrow(origin, on_paper(received), thickness=1.4)
    figure.arrow(origin, on_paper(current * 1.6), thickness=1.1)
    figure.arrow(on_paper(received), on_paper(after_resistance), thickness=1, head_size=4)
    figure.arrow(on_paper(after_resistance), on_paper(sent), thickness=1)
    figure.arrow(origin, on_paper(sent), thickness=1.4)
    for value, (shift_x, shift_y), label in (
        (received * 0.55, (0, 9), "*V*_r"),
        (sent * 0.55, (-2, -5), "*V*_s"),
    ):
        x, y = on_paper(value)
        figure.text((x + shift_x, y + shift_y), label, size=8)
    x, y = on_paper(current * 1.6)
    figure.text((x + 3, y + 7), "*I*", size=8, anchor="start")
    x, y = on_paper(after_resistance)
    figure.text((x + 5, y + 4), "*R I*", size=7.6, anchor="start")
    x, y = on_paper(sent)
    figure.text((x + 2, y - 6), "*jX I*", size=7.6)
    figure.arc(origin, 26, from_angle=0, to_angle=-30, thickness=0.6)
    figure.text((origin[0] + 34, origin[1] + 9.5), "θ")
    estimate = size * (resistance * cos(angle) + reactance * sin(angle))
    figure.text((60, 72), f"example: *V*_s is {abs(sent) - 1:.0%} higher", size=7.2)
    figure.text((60, 81), f"estimate {estimate:.0%}", size=7.2)


@picture()
def power_angle(figure: Figure) -> None:
    """Power over the angle δ: the same power is stable at 30° and unstable at 150°."""
    axes = Axes(
        figure,
        x_range=(0, 180),
        y_range=(0, 1.12),
        x_label="power angle δ [°]",
        y_label="P / P_{max}",
        x_ticks=range(0, 181, 30),
        y_ticks=(0, 0.5, 1),
    )
    left, right = axes.paper_x(90), axes.paper_x(180)
    unstable_half = (right - left, axes.height)
    figure.rectangle((left, axes.top), size=unstable_half, fill="light-gray", thickness=0)
    axes.curve(lambda angle: sin(radians(angle)))
    axes.dots([(30, 0.5), (150, 0.5)], radius=2.2)
    axes.horizontal_line(0.5, to_x=150, thickness=0.6, style="dashed")
    axes.text((35, 0.37), "normal: δ about 30°", anchor="start")
    axes.text((135, 0.92), "unstable:", bold=True)
    axes.text((118, 0.3), "more angle,\nless power")
    axes.text((88, 1.03), "limit at 90°", anchor="end")


@picture()
def power_flow(figure: Figure) -> None:
    """Three connected nodes with what is known at each, and their admittance matrix."""
    figure.labeled_circle((26, 24), "1", radius=9, fill="gray", text_size=8, bold=True)
    figure.labeled_circle((120, 24), "2", radius=9, text_size=8, bold=True)
    figure.labeled_circle((73, 72), "3", radius=9, text_size=8, bold=True)
    figure.line((35, 24), (111, 24))
    figure.line((31, 32), (66, 65))
    figure.line((115, 32), (80, 65))
    figure.text((73, 20), "*y*_{12}")
    figure.text((42, 55), "*y*_{13}", anchor="end")
    figure.text((104, 55), "*y*_{23}", anchor="start")
    figure.text((4, 10), "slack: *V*, δ", size=7.2, anchor="start")
    figure.text((144, 10), "generator: *P*, *V*", size=7.2, anchor="end")
    figure.text((73, 91), "load: *P*, *Q*", size=7.2)

    matrix = (
        ("*y*_{12}+*y*_{13}", "−*y*_{12}", "−*y*_{13}"),
        ("−*y*_{12}", "*y*_{12}+*y*_{23}", "−*y*_{23}"),
        ("−*y*_{13}", "−*y*_{23}", "*y*_{13}+*y*_{23}"),
    )
    for row_number, row in enumerate(matrix):
        for column, entry in enumerate(row):
            figure.text((179 + 33 * column, 34 + 17 * row_number), entry, size=6.8)
    for x, inwards in ((162, 3), (260, -3)):
        bracket = [(x + inwards, 23), (x, 23), (x, 74), (x + inwards, 74)]
        figure.polyline(bracket, thickness=1)
    figure.text((212, 14), "*Y* =", size=8)
    figure.text((212, 87), "0 where no line exists", size=7.2, italic=True)


@picture()
def symmetrical_components(figure: Figure) -> None:
    """Three unequal voltages are the sum of a positive, a negative and a zero system."""
    turn = rect(1, 2 * pi / 3)  # turns a phasor by 120 degrees
    zero, positive, negative = (
        rect(size, radians(angle)) for size, angle in ((0.24, 40), (0.8, -12), (0.36, 50))
    )
    positive_system = (positive, turn * turn * positive, turn * positive)
    negative_system = (negative, turn * negative, turn * turn * negative)
    a, b, c = (zero + p + n for p, n in zip(positive_system, negative_system, strict=True))
    assert abs((a + turn * b + turn * turn * c) / 3 - positive) < 1e-12
    assert abs((a + turn * turn * b + turn * c) / 3 - negative) < 1e-12

    draw_phasor_star(figure, 30, "unbalanced", (a, b, c))
    figure.text((73, 47), "=", size=11)
    draw_phasor_star(figure, 108, "positive", positive_system)
    figure.text((148, 47), "+", size=11)
    draw_phasor_star(figure, 178, "negative", negative_system)
    figure.text((208, 47), "+", size=11)
    figure.text((236, 88), "zero", bold=True)
    for start_x, style in zip((230, 236, 242), PHASE_STYLES, strict=True):
        tip = (start_x + 27 * zero.real, 44 - 27 * zero.imag)
        figure.arrow((start_x, 44), tip, thickness=1.2, style=style, head_size=4)


def draw_phasor_star(
    figure: Figure, x: float, name: str, voltages: tuple[complex, complex, complex]
) -> None:
    """Three phasors from one point, with the letters a, b and c at their tips."""
    figure.text((x, 88), name, bold=True)
    for letter, voltage, style in zip("abc", voltages, PHASE_STYLES, strict=True):
        tip = (x + 27 * voltage.real, 44 - 27 * voltage.imag)
        figure.arrow((x, 44), tip, thickness=1.2, style=style, head_size=4)
        u, v = voltage.real / abs(voltage), voltage.imag / abs(voltage)
        figure.text((tip[0] + 6.5 * u, tip[1] + 2.5 - 6.5 * v), letter, italic=True)


@picture()
def short_circuit_current(figure: Figure) -> None:
    """The fault current starts with a high peak, then its direct part fades away."""
    resistance_ratio = 0.1  # R/X of the path to the fault
    time_constant = 1 / (2 * pi * 50 * resistance_ratio) * 1000
    peak_factor = 1.02 + 0.98 * exp(-3 * resistance_ratio)

    def direct_part(milliseconds: float) -> float:
        return exp(-milliseconds / time_constant)

    def fault_current(milliseconds: float) -> float:
        return sin(2 * pi * milliseconds / 20 - pi / 2) + direct_part(milliseconds)

    axes = Axes(
        figure,
        x_range=(0, 120),
        y_range=(-1.2, 2.1),
        x_label="time [ms]",
        y_label="i / √2 I_k",
        x_ticks=range(0, 121, 20),
        y_ticks=(-1, 0, 1, 2),
    )
    axes.curve(fault_current, steps=600)
    axes.curve(direct_part, style="dashed")
    axes.horizontal_line(0, thickness=0.5)
    highest = max(fault_current(time) for time in evenly_spaced(0, 20, 400))
    axes.dots([(10, highest)], radius=2.2)
    axes.text((14, 1.82), f"peak κ = {peak_factor:.2f} for *R*/*X* = 0.1", anchor="start")
    direct_label = "direct part fades (dashed)"
    axes.text((66, 1.2), direct_label, anchor="start", white_background=True)


@picture()
def overcurrent_protection(figure: Figure) -> None:
    """Trip time over current of two relays; near the fault trips first, with 0.3 s between."""

    def trip_time(current: float, pickup: float, multiplier: float) -> float:
        """Seconds until a relay with the standard inverse curve trips."""
        return multiplier * 0.14 / ((current / pickup) ** 0.02 - 1)

    near_load = partial(trip_time, pickup=200, multiplier=0.1)
    near_source = partial(trip_time, pickup=500, multiplier=0.15)
    axes = Axes(
        figure,
        x_range=(100, 10000),
        y_range=(0.05, 100),
        x_label="current [A]",
        y_label="time [s]",
        x_ticks={100: "100", 1000: "1000", 10000: "10 000"},
        y_ticks={0.1: "0.1", 1: "1", 10: "10", 100: "100"},
        x_logarithmic=True,
        y_logarithmic=True,
    )
    axes.curve(near_load, from_x=215)
    axes.curve(near_source, from_x=540, style="dashed")
    fault = 3000
    first, second = near_load(fault), near_source(fault)
    axes.vertical_line(fault, thickness=0.6, style="dotted")
    axes.arrow((fault, first), (fault, second), thickness=0.8, both_ends=True, head_size=3.6)
    axes.text((2800, 0.36), f"{second - first:.2f} s", anchor="end")
    axes.text((250, 0.16), "near the load (solid)", anchor="start")
    axes.text((2800, 9), "near the source (dashed)", anchor="end")
    axes.text((3250, 45), "fault 3 kA", anchor="start")
