"""The figure: lines, shapes and text at paper positions."""

from collections.abc import Generator, Iterable, Mapping, Sequence
from contextlib import contextmanager
from math import cos, hypot, pi, sin
from typing import Literal

from drawing.geometry import Point, direction, evenly_spaced, svg_number
from drawing.images import grayscale_png
from drawing.labels import label_to_svg, printed_length
from drawing.styles import (
    CARD,
    DASH_ATTRIBUTES,
    PATTERN_DEFINITIONS,
    Anchor,
    Fill,
    LineStyle,
    Size,
    svg_color,
)

LINE_SPACING = 1.16
CENTERED_BASELINE = 0.32  # of the letter size: puts the middle of the letters on a given height


def paint(fill: Fill, thickness: float, style: LineStyle) -> str:
    """SVG attributes for the inside and the outline of a shape; thickness 0 means no outline."""
    stroke = "black" if thickness else "none"
    return (
        f'fill="{svg_color(fill)}" stroke="{stroke}" stroke-width="{thickness}"'
        f"{DASH_ATTRIBUTES[style]}"
    )


def rotation_attribute(angle: float, center: Point) -> str:
    if not angle:
        return ""
    return f' transform="rotate({angle} {svg_number(center[0])} {svg_number(center[1])})"'


def joined(points: Iterable[Point]) -> str:
    """Path data for straight pieces from point to point."""
    return "M" + "L".join(f"{svg_number(x)} {svg_number(y)}" for x, y in points)


def bent_points(start: Point, control: Point, end: Point) -> list[Point]:
    """Smooth curve from start to end that is pulled towards the control point."""
    return [
        (
            (1 - t) ** 2 * start[0] + 2 * t * (1 - t) * control[0] + t * t * end[0],
            (1 - t) ** 2 * start[1] + 2 * t * (1 - t) * control[1] + t * t * end[1],
        )
        for t in evenly_spaced(0, 1, 24)
    ]


class Figure:
    """A black-and-white drawing. Positions are (x, y) in printed points from the top left."""

    def __init__(self, size: Size = CARD) -> None:
        self.width, self.height = size
        self._elements: list[str] = []

    def to_svg(self) -> str:
        body = "".join(self._elements)
        uses_pattern = "url(#h" in body or "url(#dots" in body
        definitions = PATTERN_DEFINITIONS if uses_pattern else ""
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}"'
            f' viewBox="0 0 {self.width} {self.height}">{definitions}{body}</svg>\n'
        )

    def add_svg(self, element: str) -> None:
        """Add an SVG element that the kit has no method for."""
        self._elements.append(element)

    @contextmanager
    def transformed(self, transform: str) -> Generator[None]:
        """Move, turn or scale all that is drawn inside the with block.

        The text is an SVG transform, for example "translate(20 0) rotate(90)".
        """
        self.add_svg(f'<g transform="{transform}">')
        yield
        self.add_svg("</g>")

    # Lines

    def line(
        self, start: Point, end: Point, *, thickness: float = 0.9, style: LineStyle = "solid"
    ) -> None:
        self.polyline([start, end], thickness=thickness, style=style)

    def polyline(
        self,
        points: Iterable[Point],
        *,
        fill: Fill = "none",
        thickness: float = 0.9,
        style: LineStyle = "solid",
    ) -> None:
        """Straight pieces from point to point. A fill reaches from the last point to the first."""
        self.path(joined(points), fill=fill, thickness=thickness, style=style)

    def colored_line(self, start: Point, end: Point, *, color: Fill, thickness: float) -> None:
        """Straight line in gray, or in white to cover what is behind it."""
        self.add_svg(
            f'<path d="{joined([start, end])}" stroke="{svg_color(color)}"'
            f' stroke-width="{thickness}"/>'
        )

    def path(
        self,
        data: str,
        *,
        fill: Fill = "none",
        thickness: float = 0.9,
        style: LineStyle = "solid",
    ) -> None:
        """Outline written as SVG path data, for example "M0 0L10 5"."""
        self.add_svg(f'<path d="{data}" {paint(fill, thickness, style)}/>')

    def arc(
        self,
        center: Point,
        radius: float,
        *,
        from_angle: float,
        to_angle: float,
        thickness: float = 0.9,
        style: LineStyle = "solid",
        arrow: bool = False,
    ) -> None:
        """Part of a circle. Angles are in degrees, counterclockwise from the right."""
        points = [
            (center[0] + radius * cos(t * pi / 180), center[1] - radius * sin(t * pi / 180))
            for t in evenly_spaced(from_angle, to_angle, 40)
        ]
        if arrow:
            self.arrowhead(points[-4], points[-1])
            points = points[:-2]
        self.polyline(points, thickness=thickness, style=style)

    def curved_line(
        self,
        start: Point,
        end: Point,
        *,
        bent_towards: Point,
        thickness: float = 0.9,
        style: LineStyle = "solid",
    ) -> None:
        self.polyline(bent_points(start, bent_towards, end), thickness=thickness, style=style)

    def wavy_line(
        self,
        start: Point,
        end: Point,
        *,
        cycles: float = 5,
        amplitude: float = 2.6,
        thickness: float = 0.8,
        arrow: bool = False,
    ) -> None:
        """Sine wave along a straight line, for photons and other field quanta."""
        (x, y), (u, v) = start, direction(start, end)
        length = hypot(end[0] - x, end[1] - y) - (5 if arrow else 0)
        points: list[Point] = []
        for along in evenly_spaced(0, length, int(cycles * 14)):
            wave = sin(2 * pi * cycles * along / length)
            points.append(
                (x + u * along - v * amplitude * wave, y + v * along + u * amplitude * wave)
            )
        if arrow:
            self.arrowhead(start, end)
        self.polyline(points, thickness=thickness)

    def coil(
        self,
        start: Point,
        end: Point,
        *,
        turns: int = 6,
        amplitude: float = 3,
        thickness: float = 0.8,
    ) -> None:
        """Curly line, for springs and gluons."""
        (x, y), (u, v) = start, direction(start, end)
        length = hypot(end[0] - x, end[1] - y)
        points: list[Point] = []
        for t in evenly_spaced(0, 1, turns * 16):
            angle = 2 * pi * turns * t
            loop = amplitude * 0.9 * (cos(angle) - 1) * (1 if 0 < t < 1 else 0)
            along, across = length * t + loop, amplitude * sin(angle)
            points.append((x + u * along - v * across, y + v * along + u * across))
        self.polyline(points, thickness=thickness)

    def zigzag(
        self,
        start: Point,
        end: Point,
        *,
        teeth: int = 6,
        amplitude: float = 3.4,
        thickness: float = 0.9,
    ) -> None:
        """Line with teeth, for springs and resistors."""
        (x, y), (u, v) = start, direction(start, end)
        length = hypot(end[0] - x, end[1] - y)
        corners = [start]
        for i in range(2 * teeth):
            side = (-1) ** i
            corners.append(
                (
                    x + u * length * (i + 0.5) / (2 * teeth) - v * amplitude * side,
                    y + v * length * (i + 0.5) / (2 * teeth) + u * amplitude * side,
                )
            )
        self.polyline([*corners, end], thickness=thickness)

    # Arrows

    def arrowhead(self, start: Point, tip: Point, *, size: float = 5) -> None:
        """Only the head; it points from start to tip."""
        (x, y), (u, v) = tip, direction(start, tip)
        left = (x - size * u + size * 0.36 * v, y - size * v - size * 0.36 * u)
        right = (x - size * u - size * 0.36 * v, y - size * v + size * 0.36 * u)
        self.polygon([tip, left, right], fill="black", thickness=0)

    def arrow(
        self,
        start: Point,
        end: Point,
        *,
        thickness: float = 0.9,
        style: LineStyle = "solid",
        both_ends: bool = False,
        head_size: float = 5,
    ) -> None:
        """Straight arrow. With both_ends it is a dimension line."""
        u, v = direction(start, end)
        inset = (u * head_size * 0.8, v * head_size * 0.8)
        line_start = (start[0] + inset[0], start[1] + inset[1]) if both_ends else start
        line_end = (end[0] - inset[0], end[1] - inset[1])
        self.line(line_start, line_end, thickness=thickness, style=style)
        if both_ends:
            self.arrowhead(end, start, size=head_size)
        self.arrowhead(start, end, size=head_size)

    def arrow_along(
        self,
        points: Sequence[Point],
        *,
        thickness: float = 0.9,
        style: LineStyle = "solid",
        head_size: float = 5,
    ) -> None:
        """Straight pieces from point to point with an arrowhead at the last one."""
        (x, y), (u, v) = points[-1], direction(points[-2], points[-1])
        line_end = (x - u * head_size * 0.8, y - v * head_size * 0.8)
        self.polyline([*points[:-1], line_end], thickness=thickness, style=style)
        self.arrowhead(points[-2], points[-1], size=head_size)

    def curved_arrow(
        self,
        start: Point,
        end: Point,
        *,
        bent_towards: Point,
        thickness: float = 0.9,
        style: LineStyle = "solid",
        head_size: float = 5,
    ) -> None:
        points = bent_points(start, bent_towards, end)
        self.arrow_along(points, thickness=thickness, style=style, head_size=head_size)

    # Shapes

    def polygon(
        self,
        corners: Iterable[Point],
        *,
        fill: Fill = "none",
        thickness: float = 0.9,
        style: LineStyle = "solid",
    ) -> None:
        """Closed shape with straight sides."""
        self.path(joined(corners) + "Z", fill=fill, thickness=thickness, style=style)

    def rectangle(
        self,
        corner: Point,
        *,
        size: Size,
        fill: Fill = "none",
        thickness: float = 0.9,
        style: LineStyle = "solid",
        corner_radius: float = 0,
    ) -> None:
        """Rectangle from its top left corner; size is (width, height)."""
        (x, y), (width, height) = corner, size
        self.add_svg(
            f'<rect x="{svg_number(x)}" y="{svg_number(y)}"'
            f' width="{svg_number(width)}" height="{svg_number(height)}"'
            f' rx="{corner_radius}" {paint(fill, thickness, style)}/>'
        )

    def circle(
        self,
        center: Point,
        radius: float,
        *,
        fill: Fill = "none",
        thickness: float = 0.9,
        style: LineStyle = "solid",
    ) -> None:
        self.ellipse(center, radii=(radius, radius), fill=fill, thickness=thickness, style=style)

    def ellipse(
        self,
        center: Point,
        *,
        radii: tuple[float, float],
        fill: Fill = "none",
        thickness: float = 0.9,
        style: LineStyle = "solid",
        rotation: float = 0,
    ) -> None:
        """Ellipse; radii is (half the width, half the height)."""
        self.add_svg(
            f'<ellipse cx="{svg_number(center[0])}" cy="{svg_number(center[1])}"'
            f' rx="{svg_number(radii[0])}" ry="{svg_number(radii[1])}"'
            f" {paint(fill, thickness, style)}{rotation_attribute(rotation, center)}/>"
        )

    def dot(self, center: Point, *, radius: float = 2) -> None:
        """Black point."""
        self.circle(center, radius, fill="black", thickness=0)

    def cross(self, center: Point, *, size: float, thickness: float) -> None:
        """Diagonal cross; size is its width and height."""
        (x, y), half = center, size / 2
        self.line((x - half, y - half), (x + half, y + half), thickness=thickness)
        self.line((x - half, y + half), (x + half, y - half), thickness=thickness)

    def image(self, corner: Point, pixel_rows: Sequence[bytes], *, size: Size) -> None:
        """Gray image from its top left corner; every byte is a pixel, 0 is black, 255 is white."""
        (x, y), (width, height) = corner, size
        self.add_svg(
            f'<image x="{x}" y="{y}" width="{width}" height="{height}"'
            f' preserveAspectRatio="none" href="{grayscale_png(pixel_rows)}"/>'
        )

    # Text

    def text(
        self,
        position: Point,
        label: str,
        *,
        size: float = 7.5,
        anchor: Anchor = "middle",
        bold: bool = False,
        italic: bool = False,
        rotation: float = 0,
        white_background: bool = False,
    ) -> None:
        """Text with label markup. Position is on the baseline of the first line."""
        x, first_baseline = position
        styles = ' font-weight="bold"' if bold else ""
        styles += ' font-style="italic"' if italic else ""
        for row, row_label in enumerate(label.split("\n")):
            baseline = first_baseline + row * size * LINE_SPACING
            if white_background:
                width = printed_length(row_label) * size * 0.47
                left = {"start": x, "middle": x - width / 2, "end": x - width}[anchor]
                self.rectangle(
                    (left - 1, baseline - size * 0.8),
                    size=(width + 2, size * 1.05),
                    fill="white",
                    thickness=0,
                )
            self.add_svg(
                f'<text x="{svg_number(x)}" y="{svg_number(baseline)}"'
                f' font-family="Libertinus Serif" font-size="{size}" text-anchor="{anchor}"'
                f"{styles}{rotation_attribute(rotation, (x, baseline))}>"
                f"{label_to_svg(row_label, size)}</text>"
            )

    def labeled_box(
        self,
        corner: Point,
        label: str,
        *,
        size: Size,
        fill: Fill = "white",
        thickness: float = 0.9,
        style: LineStyle = "solid",
        corner_radius: float = 0,
        text_size: float = 7.5,
        bold: bool = False,
    ) -> None:
        """Rectangle with a label in its middle."""
        self.rectangle(
            corner,
            size=size,
            fill=fill,
            thickness=thickness,
            style=style,
            corner_radius=corner_radius,
        )
        center_x, center_y = corner[0] + size[0] / 2, corner[1] + size[1] / 2
        lift = label.count("\n") * text_size * LINE_SPACING / 2
        baseline = center_y + text_size * CENTERED_BASELINE - lift
        self.text((center_x, baseline), label, size=text_size, bold=bold)

    def labeled_circle(
        self,
        center: Point,
        label: str,
        *,
        radius: float,
        fill: Fill = "white",
        thickness: float = 0.9,
        style: LineStyle = "solid",
        text_size: float = 7.5,
        bold: bool = False,
    ) -> None:
        """Circle with a label of one line in its middle."""
        self.circle(center, radius, fill=fill, thickness=thickness, style=style)
        baseline = center[1] + text_size * CENTERED_BASELINE
        self.text((center[0], baseline), label, size=text_size, bold=bold)

    def summing_junction(
        self, center: Point, signs: Mapping[Literal["left", "top", "bottom"], str] | None = None
    ) -> None:
        """Circle with a cross, as in block diagrams; signs is for example {"left": "+"}."""
        x, y = center
        self.circle(center, 5, fill="white")
        self.cross(center, size=7, thickness=0.5)
        offsets = {"left": (-9, -3), "top": (6, -7), "bottom": (6, 12)}
        for side, sign in (signs or {}).items():
            self.text((x + offsets[side][0], y + offsets[side][1]), sign, size=8)
