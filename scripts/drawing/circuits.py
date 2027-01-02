"""Circuit diagrams: wires, parts, transistors and amplifiers on a figure."""

from collections.abc import Callable
from math import cos, radians, sin
from typing import Literal, NamedTuple, overload

from drawing.canvas import LINE_SPACING, Figure
from drawing.circuit_parts import PART_SYMBOLS, PartName, PartPen
from drawing.geometry import Point, direction
from drawing.styles import Anchor, LineStyle

type Side = Literal["left", "right", "above", "below"]


class FieldEffectTransistorPins(NamedTuple):
    drain: Point
    gate: Point
    source: Point


class BipolarTransistorPins(NamedTuple):
    collector: Point
    base: Point
    emitter: Point


class AmplifierPins(NamedTuple):
    inverting: Point
    noninverting: Point
    output: Point


@overload
def parallel(*impedances: float) -> float: ...


@overload
def parallel(*impedances: complex) -> complex: ...


def parallel(*impedances: complex) -> complex:
    """Resistance or impedance of parts in parallel."""
    return 1 / sum(1 / impedance for impedance in impedances)


class Circuit:
    """A circuit diagram on a figure. All positions are paper positions."""

    def __init__(self, figure: Figure) -> None:
        self.figure = figure

    # Wires and what sits on them

    def wire(self, *points: Point, thickness: float = 0.9, style: LineStyle = "solid") -> None:
        self.figure.polyline(points, thickness=thickness, style=style)

    def connect(self, *points: Point) -> None:
        """Dots where wires are connected."""
        for point in points:
            self.figure.dot(point, radius=1.6)

    def terminal(
        self, point: Point, label: str = "", *, label_side: Side = "left", label_size: float = 7.5
    ) -> None:
        """Small open circle at the end of a wire."""
        x, y = point
        self.figure.circle(point, 1.7, fill="white", thickness=0.8)
        positions: dict[Side, tuple[Point, Anchor]] = {
            "left": ((x - 4, y + 2.5), "end"),
            "right": ((x + 4, y + 2.5), "start"),
            "above": ((x, y - 4.5), "middle"),
            "below": ((x, y + 9.5), "middle"),
        }
        if label:
            position, anchor = positions[label_side]
            self.figure.text(position, label, size=label_size, anchor=anchor)

    def ground(self, point: Point) -> None:
        """Earth symbol below a point."""
        x, y = point
        for half_width, depth in ((5.5, 0), (3.6, 2.2), (1.6, 4.4)):
            self.figure.line((x - half_width, y + depth), (x + half_width, y + depth))

    def current(
        self,
        start: Point,
        end: Point,
        label: str = "",
        *,
        label_offset: Point = (0, -4),
        label_anchor: Anchor = "middle",
        label_size: float = 7.5,
    ) -> None:
        """Arrowhead in the middle of a piece of wire; the offset counts from there."""
        u, v = direction(start, end)
        x, y = (start[0] + end[0]) / 2, (start[1] + end[1]) / 2
        self.figure.arrowhead((x - u, y - v), (x + 2.2 * u, y + 2.2 * v))
        if label:
            position = (x + label_offset[0], y + label_offset[1])
            self.figure.text(position, label, size=label_size, anchor=label_anchor)

    def voltage(
        self,
        start: Point,
        end: Point,
        label: str = "",
        *,
        label_offset: Point = (4, 2.5),
        label_anchor: Anchor = "start",
        label_size: float = 7.5,
    ) -> None:
        """Thin arrow from plus to minus; the offset counts from its middle."""
        self.figure.arrow(start, end, thickness=0.6, head_size=4)
        if label:
            x = (start[0] + end[0]) / 2 + label_offset[0]
            y = (start[1] + end[1]) / 2 + label_offset[1]
            self.figure.text((x, y), label, size=label_size, anchor=label_anchor)

    def part(
        self,
        name: PartName,
        start: Point,
        end: Point,
        label: str = "",
        *,
        label_side: Side | None = None,
        label_gap: float | None = None,
        label_offset: Point = (0, 0),
        label_anchor: Anchor | None = None,
        label_size: float = 7.5,
    ) -> None:
        """Part with two terminals between two points, leads included.

        The label stands above a horizontal part and to the right of a vertical one, unless
        label_side says otherwise. label_gap is its distance from the middle of the part.
        """
        symbol = PART_SYMBOLS[name]
        pen = PartPen(self.figure, start, end)
        pen.lines((-pen.length / 2, 0), (-symbol.half_length, 0))
        pen.lines((symbol.half_length, 0), (pen.length / 2, 0))
        symbol.draw(pen)
        if not label:
            return

        x, y = pen.center[0] + label_offset[0], pen.center[1] + label_offset[1]
        extra_lines = label.count("\n")
        is_horizontal = abs(pen.along[0]) > abs(pen.along[1])
        sides = ("above", "below") if is_horizontal else ("right", "left")
        side = label_side or sides[0]
        if side not in sides:
            raise ValueError(f"the label {label!r} can only stand {' or '.join(sides)}")
        if is_horizontal:
            gap = symbol.half_height + 3 if label_gap is None else label_gap
            if side == "above":
                y += -gap - extra_lines * label_size * LINE_SPACING
            else:
                y += gap + label_size * 0.68
            anchor = label_anchor or "middle"
        else:
            gap = symbol.half_height + 3.5 if label_gap is None else label_gap
            x += gap if side == "right" else -gap
            y = y + label_size * 0.32 - extra_lines * label_size * LINE_SPACING / 2
            anchor = label_anchor or ("start" if side == "right" else "end")
        self.figure.text((x, y), label, size=label_size, anchor=anchor)

    # Transistors and amplifiers

    def _transistor_frame(
        self,
        center: Point,
        rotation: float,
        *,
        flip_left_right: bool,
        flip_top_bottom: bool,
        scale: float,
    ) -> Callable[[Point], Point]:
        """Function from the coordinates of an upright transistor to paper positions."""
        cosine, sine = round(cos(radians(rotation))), round(sin(radians(rotation)))

        def to_paper(point: Point) -> Point:
            x = (point[0] - 9) * scale * (-1 if flip_left_right else 1)
            y = point[1] * scale * (-1 if flip_top_bottom else 1)
            return center[0] + x * cosine - y * sine, center[1] + x * sine + y * cosine

        return to_paper

    def field_effect_transistor(
        self,
        center: Point,
        *,
        channel: Literal["n", "p"] = "n",
        body_diode: bool = False,
        rotation: float = 0,
        flip_left_right: bool = False,
        flip_top_bottom: bool = False,
        scale: float = 0.8,
    ) -> FieldEffectTransistorPins:
        """Enhancement MOSFET; the center lies between drain and source.

        Without rotation (clockwise, in steps of 90 degrees) the gate is left and the drain on top.
        """
        to_paper = self._transistor_frame(
            center,
            rotation,
            flip_left_right=flip_left_right,
            flip_top_bottom=flip_top_bottom,
            scale=scale,
        )

        def lines(*points: Point, thickness: float = 0.9) -> None:
            self.figure.polyline([to_paper(point) for point in points], thickness=thickness)

        drain, gate, source = (9, -15), (-18, 8), (9, 15)
        lines(gate, (-8, 8), (-8, -8))
        for top in (-9.5, -2.5, 4.5):
            lines((-4, top), (-4, top + 5), thickness=1.6)
        lines((-4, -7), (9, -7), drain)
        lines((-4, 7), (9, 7), source)
        lines((9, 7), (9, 0), (4, 0))
        arrow_start, arrow_end = ((9, 0), (-3.6, 0)) if channel == "n" else ((-3, 0), (8.6, 0))
        self.figure.arrow(to_paper(arrow_start), to_paper(arrow_end), head_size=3.6)
        if body_diode:
            lines((9, -11), (18, -11), (18, 11), (9, 11))
            up = -1 if channel == "n" else 1
            corners = ((14, -3.5 * up), (22, -3.5 * up), (18, 3.5 * up))
            self.figure.polygon([to_paper(corner) for corner in corners], fill="white")
            lines((14, 3.5 * up), (22, 3.5 * up), thickness=1.1)
        return FieldEffectTransistorPins(to_paper(drain), to_paper(gate), to_paper(source))

    def bipolar_transistor(
        self,
        center: Point,
        *,
        polarity: Literal["npn", "pnp"] = "npn",
        rotation: float = 0,
        flip_left_right: bool = False,
        flip_top_bottom: bool = False,
        scale: float = 0.8,
    ) -> BipolarTransistorPins:
        """Bipolar transistor; the center lies between collector and emitter.

        Without rotation (clockwise, in steps of 90 degrees) the base is left and the collector
        on top.
        """
        to_paper = self._transistor_frame(
            center,
            rotation,
            flip_left_right=flip_left_right,
            flip_top_bottom=flip_top_bottom,
            scale=scale,
        )

        def lines(*points: Point, thickness: float = 0.9) -> None:
            self.figure.polyline([to_paper(point) for point in points], thickness=thickness)

        collector, base, emitter = (9, -15), (-18, 0), (9, 15)
        lines(base, (-5, 0))
        lines((-5, -9), (-5, 9), thickness=1.8)
        lines((-5, -4), (9, -11), collector)
        lines((-5, 4), (9, 11), emitter)
        head = ((-5, 4), (7.5, 10.2)) if polarity == "npn" else ((9, 11), (-3.4, 4.8))
        self.figure.arrowhead(to_paper(head[0]), to_paper(head[1]), size=4.4)
        return BipolarTransistorPins(to_paper(collector), to_paper(base), to_paper(emitter))

    def amplifier(
        self, center: Point, label: str = "", *, inverting_on_top: bool = True, scale: float = 1
    ) -> AmplifierPins:
        """Operational amplifier that points to the right."""
        x, y = center
        left = x - 10 * scale
        output = (x + 14 * scale, y)
        self.figure.polygon([(left, y - 13 * scale), (left, y + 13 * scale), output], fill="white")
        top, bottom = (left, y - 6 * scale), (left, y + 6 * scale)
        top_sign, bottom_sign = ("−", "+") if inverting_on_top else ("+", "−")
        self.figure.text((x - 6 * scale, top[1] + 2.7), top_sign, size=8)
        self.figure.text((x - 6 * scale, bottom[1] + 2.7), bottom_sign, size=8)
        if label:
            self.figure.text((x + 1 * scale, y + 2.4), label, size=7)
        inverting, noninverting = (top, bottom) if inverting_on_top else (bottom, top)
        return AmplifierPins(inverting, noninverting, output)

    def driver(self, center: Point, *, size: float = 6, inverting: bool = False) -> Point:
        """Digital driver or inverter that points to the right. Returns its output."""
        x, y = center
        tip = x + size * 1.1
        self.figure.polygon([(x - size, y - size), (x - size, y + size), (tip, y)], fill="white")
        if not inverting:
            return tip, y
        self.figure.circle((tip + 1.8, y), 1.8, fill="white")
        return tip + 3.6, y
