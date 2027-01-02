"""Small graphs without numbers, for signals over time."""

from collections.abc import Iterable

from drawing.canvas import Figure
from drawing.geometry import Point
from drawing.styles import LineStyle, Size

type Range = tuple[float, float]


class Waveform:
    """Thin axes with a name on the left; the curves are scaled to the ranges and never cut off.

    The time axis lies at the value zero, or at the lower edge when zero is below the range.
    """

    def __init__(
        self,
        figure: Figure,
        *,
        corner: Point,
        size: Size,
        x_range: Range,
        y_range: Range,
        label: str = "",
        axis_overhang: float = 6,
    ) -> None:
        self.figure = figure
        self.left, self.top = corner
        self.width, self.height = size
        self.x_range, self.y_range = x_range, y_range

        bottom = self.top + self.height
        figure.line((self.left, self.top - 2), (self.left, bottom), thickness=0.6)
        axis_y = self.paper_y(0) if y_range[0] <= 0 else bottom
        axis_end = (self.left + self.width + axis_overhang, axis_y)
        figure.arrow((self.left, axis_y), axis_end, thickness=0.6, head_size=4)
        if label:
            position = (self.left - 4, self.top + self.height / 2 + 2.5)
            figure.text(position, label, anchor="end")

    def paper_x(self, x: float) -> float:
        low, high = self.x_range
        return self.left + self.width * (x - low) / (high - low)

    def paper_y(self, y: float) -> float:
        low, high = self.y_range
        return self.top + self.height * (1 - (y - low) / (high - low))

    def paper_point(self, x: float, y: float) -> Point:
        return self.paper_x(x), self.paper_y(y)

    def polyline(
        self, points: Iterable[Point], *, thickness: float = 1.2, style: LineStyle = "solid"
    ) -> None:
        on_paper = [self.paper_point(x, y) for x, y in points]
        self.figure.polyline(on_paper, thickness=thickness, style=style)

    def line(
        self, start: Point, end: Point, *, thickness: float = 0.9, style: LineStyle = "solid"
    ) -> None:
        self.polyline([start, end], thickness=thickness, style=style)
