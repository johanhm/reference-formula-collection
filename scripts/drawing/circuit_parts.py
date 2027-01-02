"""The two-terminal circuit symbols (IEC 60617), each drawn along its own axis."""

from collections.abc import Callable, Mapping
from math import cos, hypot, pi, sin
from typing import Literal, NamedTuple

from drawing.canvas import Figure
from drawing.geometry import Point, direction, evenly_spaced
from drawing.styles import Fill

type PartName = Literal[
    "resistor",
    "adjustable-resistor",
    "thermistor",
    "capacitor",
    "polarized-capacitor",
    "inductor",
    "inductor-with-core",
    "ferrite-bead",
    "fuse",
    "switch",
    "diode",
    "schottky-diode",
    "zener-diode",
    "suppressor-diode",
    "light-emitting-diode",
    "photodiode",
    "battery",
    "voltage-source",
    "alternating-voltage-source",
    "noise-source",
    "current-source",
    "motor",
    "ammeter",
    "voltmeter",
    "box",
]


class PartPen:
    """Draws in the coordinates of one part: (0, 0) is its middle and x runs from start to end."""

    def __init__(self, figure: Figure, start: Point, end: Point) -> None:
        self.figure = figure
        self.start, self.end = start, end
        self.length = hypot(end[0] - start[0], end[1] - start[1])
        self.center = (start[0] + end[0]) / 2, (start[1] + end[1]) / 2
        self.along = direction(start, end)
        # Coils, switch blades and arrows point up or to the right, whatever the part's direction.
        self.side = 1 if max(self.along) > 0.1 else -1

    def to_paper(self, x: float, y: float) -> Point:
        (center_x, center_y), (u, v) = self.center, self.along
        return center_x + x * u - y * v, center_y + x * v + y * u

    def lines(self, *points: Point, thickness: float = 0.9) -> None:
        self.figure.polyline([self.to_paper(*point) for point in points], thickness=thickness)

    def shape(self, *corners: Point, fill: Fill = "white") -> None:
        self.figure.polygon([self.to_paper(*corner) for corner in corners], fill=fill)

    def arrow(self, start: Point, end: Point, *, head_size: float = 4) -> None:
        self.figure.arrow(self.to_paper(*start), self.to_paper(*end), head_size=head_size)

    def upright_text(self, position: Point, label: str, *, size: float = 7) -> None:
        x, y = self.to_paper(*position)
        self.figure.text((x, y + 2.6), label, size=size)


type DrawSymbol = Callable[[PartPen], None]


def draw_rectangle(pen: PartPen, half_length: float, half_height: float) -> None:
    pen.shape(
        (-half_length, -half_height),
        (half_length, -half_height),
        (half_length, half_height),
        (-half_length, half_height),
    )


def draw_resistor(pen: PartPen) -> None:
    draw_rectangle(pen, 9, 3.2)


def draw_box(pen: PartPen) -> None:
    draw_rectangle(pen, 11, 4)


def draw_adjustable_resistor(pen: PartPen) -> None:
    draw_resistor(pen)
    pen.arrow((-8, 7 * pen.side), (8, -8 * pen.side))


def draw_thermistor(pen: PartPen) -> None:
    draw_resistor(pen)
    pen.lines((-11, 7 * pen.side), (-7, 7 * pen.side), (7, -7 * pen.side))


def draw_fuse(pen: PartPen) -> None:
    pen.lines((-9, 0), (9, 0))
    pen.shape((-9, -3.2), (9, -3.2), (9, 3.2), (-9, 3.2), fill="none")


def draw_capacitor(pen: PartPen) -> None:
    pen.lines((-1.7, -6.5), (-1.7, 6.5), thickness=1.4)
    pen.lines((1.7, -6.5), (1.7, 6.5), thickness=1.4)


def draw_plus_sign(pen: PartPen) -> None:
    pen.upright_text((-6, 5.5 * pen.side), "+")


def draw_polarized_capacitor(pen: PartPen) -> None:
    draw_capacitor(pen)
    draw_plus_sign(pen)


def draw_battery(pen: PartPen) -> None:
    pen.lines((-1.7, -7), (-1.7, 7))
    pen.lines((1.7, -3.6), (1.7, 3.6), thickness=2)
    draw_plus_sign(pen)


def draw_inductor(pen: PartPen) -> None:
    radius = 3.6
    pen.lines(
        *(
            ((2 * hump - 3) * radius - radius * cos(t), -pen.side * radius * sin(t) * 1.15)
            for hump in range(4)
            for t in evenly_spaced(0, pi, 10)
        )
    )


def draw_inductor_with_core(pen: PartPen) -> None:
    draw_inductor(pen)
    pen.lines((-14, -6.5 * pen.side), (14, -6.5 * pen.side))


def draw_ferrite_bead(pen: PartPen) -> None:
    pen.lines((-8, 0), (8, 0))
    pen.shape((-8, 4.5), (3, -6.5), (8, -4.5), (-3, 6.5), fill="gray")


def draw_switch(pen: PartPen) -> None:
    pen.lines((-8, 0), (7, -7 * pen.side))
    pen.figure.dot(pen.to_paper(-8, 0), radius=1.2)
    pen.figure.dot(pen.to_paper(8, 0), radius=1.2)


def draw_diode_with(pen: PartPen, *cathode: Point) -> None:
    pen.shape((-5, -5), (-5, 5), (5, 0))
    pen.lines((-5, 0), (5, 0))
    pen.lines(*cathode, thickness=1.1)


def draw_diode(pen: PartPen) -> None:
    draw_diode_with(pen, (5, -5), (5, 5))


def draw_schottky_diode(pen: PartPen) -> None:
    draw_diode_with(pen, (2.5, -2.8), (2.5, -5), (5, -5), (5, 5), (7.5, 5), (7.5, 2.8))


def draw_zener_diode(pen: PartPen) -> None:
    draw_diode_with(pen, (2, -5), (5, -5), (5, 5))


def draw_light_emitting_diode(pen: PartPen) -> None:
    draw_diode(pen)
    for x in (-3, 1):
        pen.arrow((x, -6 * pen.side), (x + 5, -12 * pen.side), head_size=3)


def draw_photodiode(pen: PartPen) -> None:
    draw_diode(pen)
    for x in (-3, 1):
        pen.arrow((x + 5, -12 * pen.side), (x, -6 * pen.side), head_size=3)


def draw_suppressor_diode(pen: PartPen) -> None:
    pen.lines((-10, 0), (10, 0))
    pen.shape((-10, -5), (-10, 5), (0, 0))
    pen.shape((10, -5), (10, 5), (0, 0))
    pen.lines((-2.5, -6.5), (0, -5), (0, 5), (2.5, 6.5), thickness=1.1)


def draw_voltage_source(pen: PartPen) -> None:
    pen.figure.circle(pen.center, 8, fill="white")
    pen.lines((-8, 0), (8, 0))


def draw_current_source(pen: PartPen) -> None:
    pen.figure.circle(pen.center, 8, fill="white")
    pen.lines((0, -8), (0, 8))


def draw_alternating_voltage_source(pen: PartPen) -> None:
    (x, y), figure = pen.center, pen.figure
    figure.circle(pen.center, 8, fill="white")
    figure.polyline([(x + t, y - 3.2 * sin(t * pi / 4.8)) for t in evenly_spaced(-4.8, 4.8, 20)])


def lettered_circle(letter: str, radius: float) -> DrawSymbol:
    def draw(pen: PartPen) -> None:
        pen.figure.circle(pen.center, radius, fill="white")
        pen.figure.text((pen.center[0], pen.center[1] + 2.6), letter)

    return draw


class PartSymbol(NamedTuple):
    draw: DrawSymbol
    half_length: float  # where the leads begin
    half_height: float  # where a label can begin


PART_SYMBOLS: Mapping[PartName, PartSymbol] = {
    "resistor": PartSymbol(draw_resistor, 9, 3.2),
    "adjustable-resistor": PartSymbol(draw_adjustable_resistor, 9, 7),
    "thermistor": PartSymbol(draw_thermistor, 9, 7),
    "capacitor": PartSymbol(draw_capacitor, 1.7, 7),
    "polarized-capacitor": PartSymbol(draw_polarized_capacitor, 1.7, 7),
    "inductor": PartSymbol(draw_inductor, 14.4, 4),
    "inductor-with-core": PartSymbol(draw_inductor_with_core, 14.4, 7),
    "ferrite-bead": PartSymbol(draw_ferrite_bead, 8, 7),
    "fuse": PartSymbol(draw_fuse, 9, 3.2),
    "switch": PartSymbol(draw_switch, 8, 6),
    "diode": PartSymbol(draw_diode, 5, 5),
    "schottky-diode": PartSymbol(draw_schottky_diode, 5, 6),
    "zener-diode": PartSymbol(draw_zener_diode, 5, 6),
    "suppressor-diode": PartSymbol(draw_suppressor_diode, 10, 6),
    "light-emitting-diode": PartSymbol(draw_light_emitting_diode, 5, 9),
    "photodiode": PartSymbol(draw_photodiode, 5, 9),
    "battery": PartSymbol(draw_battery, 1.7, 7),
    "voltage-source": PartSymbol(draw_voltage_source, 8, 8),
    "alternating-voltage-source": PartSymbol(draw_alternating_voltage_source, 8, 8),
    "noise-source": PartSymbol(lettered_circle("∼", 8), 8, 8),
    "current-source": PartSymbol(draw_current_source, 8, 8),
    "motor": PartSymbol(lettered_circle("M", 8.5), 8.5, 8.5),
    "ammeter": PartSymbol(lettered_circle("A", 7), 7, 7),
    "voltmeter": PartSymbol(lettered_circle("V", 7), 7, 7),
    "box": PartSymbol(draw_box, 11, 5),
}
