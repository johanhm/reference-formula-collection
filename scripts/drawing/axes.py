"""Axes: a graph on a figure, drawn at data values."""

from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from math import ceil, floor, log, log10

from drawing.canvas import Figure
from drawing.geometry import Point, evenly_spaced, svg_number
from drawing.labels import with_minus_sign
from drawing.styles import Anchor, Fill, LineStyle, Size

type Range = tuple[float, float]
type Ticks = Sequence[float] | dict[float, str]

GRID_COLOR = "#d4d4d4"
SMALLEST_LOG_VALUE = 1e-300


def round_ticks(low: float, high: float) -> list[float]:
    """About four ticks at round values."""
    wanted_step = (high - low) / 4
    power = 10 ** floor(log10(wanted_step))
    round_steps = [factor * power for factor in (1, 2, 2.5, 5, 10)]
    step = min(round_steps, key=lambda candidate: abs(log(candidate / wanted_step)))
    first, last = ceil(low / step - 1e-9), floor(high / step + 1e-9)
    return [number * step for number in range(first, last + 1)]


def power_of_ten_ticks(low: float, high: float) -> dict[float, str]:
    first, last = ceil(log10(low) - 1e-9), floor(log10(high) + 1e-9)
    return {
        10.0**exponent: with_minus_sign(f"10^{{{exponent}}}") for exponent in range(first, last + 1)
    }


def label_ticks(
    ticks: Ticks | None, value_range: Range, *, logarithmic: bool
) -> Mapping[float, str]:
    if ticks is None:
        ticks = power_of_ten_ticks(*value_range) if logarithmic else round_ticks(*value_range)
    if isinstance(ticks, dict):
        return ticks
    return {value: with_minus_sign(f"{value:g}") for value in ticks}


class Axes:
    """A graph with an x axis below and a y axis on the left.

    Without corner and size it fills the figure. Its methods take data values, not paper positions.
    Ticks are chosen automatically; give a list of values, a dictionary from value to label,
    or () for none. With y_axis=False only the line at the bottom is drawn.
    """

    def __init__(
        self,
        figure: Figure,
        *,
        x_range: Range,
        y_range: Range,
        corner: Point = (34, 9),
        size: Size | None = None,
        x_label: str = "",
        y_label: str = "",
        x_ticks: Ticks | None = None,
        y_ticks: Ticks | None = None,
        x_logarithmic: bool = False,
        y_logarithmic: bool = False,
        grid: bool = True,
        y_axis: bool = True,
        zero_lines: bool = False,
        text_size: float = 7,
    ) -> None:
        self.figure = figure
        self.x_range, self.y_range = x_range, y_range
        self.left, self.top = corner
        self.width, self.height = size or (figure.width - 44, figure.height - 32)
        self.x_logarithmic, self.y_logarithmic = x_logarithmic, y_logarithmic
        self.text_size = text_size

        self._draw_x_ticks(label_ticks(x_ticks, x_range, logarithmic=x_logarithmic), grid=grid)
        self._draw_y_ticks(label_ticks(y_ticks, y_range, logarithmic=y_logarithmic), grid=grid)
        left, right = svg_number(self.left), svg_number(self.left + self.width)
        top, bottom = svg_number(self.top), svg_number(self.bottom)
        if y_axis:
            figure.path(f"M{left} {top}V{bottom}H{right}", thickness=0.8)
        else:
            figure.line(
                (self.left, self.bottom), (self.left + self.width, self.bottom), thickness=0.8
            )
        if x_label:
            baseline = self.bottom + 2.1 * text_size + 3.4
            figure.text((self.center_x, baseline), x_label, size=text_size + 0.3)
        if y_label:
            position = (self.left - 26, self.top + self.height / 2)
            figure.text(position, y_label, size=text_size + 0.3, rotation=-90)
        if zero_lines:
            self._draw_zero_lines()

    def _draw_x_ticks(self, labels: Mapping[float, str], *, grid: bool) -> None:
        for value, label in labels.items():
            x = self.paper_x(value)
            if grid:
                top, bottom = svg_number(self.top), svg_number(self.bottom)
                self._draw_grid_line(f"M{svg_number(x)} {top}V{bottom}")
            self.figure.line((x, self.bottom), (x, self.bottom + 2), thickness=0.6)
            baseline = self.bottom + self.text_size + 2.2
            self.figure.text((x, baseline), label, size=self.text_size)

    def _draw_y_ticks(self, labels: Mapping[float, str], *, grid: bool) -> None:
        for value, label in labels.items():
            y = self.paper_y(value)
            if grid:
                left, right = svg_number(self.left), svg_number(self.left + self.width)
                self._draw_grid_line(f"M{left} {svg_number(y)}H{right}")
            self.figure.line((self.left - 2, y), (self.left, y), thickness=0.6)
            position = (self.left - 3.5, y + self.text_size * 0.33)
            self.figure.text(position, label, size=self.text_size, anchor="end")

    def _draw_grid_line(self, path_data: str) -> None:
        self.figure.add_svg(f'<path d="{path_data}" stroke="{GRID_COLOR}" stroke-width=".5"/>')

    def _draw_zero_lines(self) -> None:
        """Thin lines at x = 0 and y = 0, where these lie inside the axes."""
        if self.x_range[0] < 0 < self.x_range[1]:
            self.vertical_line(0, thickness=0.6)
        if self.y_range[0] < 0 < self.y_range[1]:
            self.horizontal_line(0, thickness=0.6)

    # Paper positions, for drawing on the figure next to the data

    @property
    def bottom(self) -> float:
        return self.top + self.height

    @property
    def center_x(self) -> float:
        return self.left + self.width / 2

    def paper_x(self, x: float) -> float:
        low, high = self.x_range
        if self.x_logarithmic:
            part = (log10(x) - log10(low)) / (log10(high) - log10(low))
        else:
            part = (x - low) / (high - low)
        return self.left + self.width * part

    def paper_y(self, y: float) -> float:
        low, high = self.y_range
        if self.y_logarithmic:
            exponent = log10(max(y, SMALLEST_LOG_VALUE))
            part = (exponent - log10(low)) / (log10(high) - log10(low))
        else:
            part = (y - low) / (high - low)
        return self.top + self.height * (1 - part)

    def paper_point(self, x: float, y: float) -> Point:
        return self.paper_x(x), self.paper_y(y)

    # Curves and lines

    def curve(
        self,
        function: Callable[[float], float | None],
        *,
        from_x: float | None = None,
        to_x: float | None = None,
        thickness: float = 1.25,
        style: LineStyle = "solid",
        steps: int = 200,
    ) -> None:
        """Graph of a function, over the whole x range or a part of it."""
        start = self.x_range[0] if from_x is None else from_x
        end = self.x_range[1] if to_x is None else to_x
        if self.x_logarithmic:
            samples = [10**t for t in evenly_spaced(log10(start), log10(end), steps)]
        else:
            samples = evenly_spaced(start, end, steps)
        self.polyline([(x, function(x)) for x in samples], thickness=thickness, style=style)

    def polyline(
        self,
        points: Iterable[tuple[float, float | None]],
        *,
        thickness: float = 1.25,
        style: LineStyle = "solid",
    ) -> None:
        """Line through the points, cut off above and below the axes. A y of None leaves a gap."""
        for piece in self._visible_pieces(points):
            on_paper = [self.paper_point(x, y) for x, y in piece]
            self.figure.polyline(on_paper, thickness=thickness, style=style)

    def _visible_pieces(
        self, points: Iterable[tuple[float, float | None]]
    ) -> Iterator[list[Point]]:
        low, high = min(self.y_range), max(self.y_range)
        piece: list[Point] = []
        previous: Point | None = None
        for x, y in points:
            inside = y is not None and low - 1e-12 <= y <= high + 1e-12
            if previous is not None and y is not None and not self.y_logarithmic:
                previous_x, previous_y = previous
                was_inside = low - 1e-12 <= previous_y <= high + 1e-12
                if inside != was_inside:
                    edge = high if max(y, previous_y) > high else low
                    part = (edge - previous_y) / (y - previous_y)
                    piece.append((previous_x + part * (x - previous_x), edge))
            if inside and y is not None:
                piece.append((x, y))
            else:
                if len(piece) > 1:
                    yield piece
                piece = []
            previous = None if y is None else (x, y)
        if len(piece) > 1:
            yield piece

    def line(
        self, start: Point, end: Point, *, thickness: float = 0.9, style: LineStyle = "solid"
    ) -> None:
        """Straight line between two data points; it may leave the axes."""
        self.figure.line(
            self.paper_point(*start), self.paper_point(*end), thickness=thickness, style=style
        )

    def vertical_line(
        self,
        x: float,
        *,
        from_y: float | None = None,
        to_y: float | None = None,
        thickness: float = 0.7,
        style: LineStyle = "solid",
    ) -> None:
        start = self.y_range[0] if from_y is None else from_y
        end = self.y_range[1] if to_y is None else to_y
        self.line((x, start), (x, end), thickness=thickness, style=style)

    def horizontal_line(
        self,
        y: float,
        *,
        from_x: float | None = None,
        to_x: float | None = None,
        thickness: float = 0.7,
        style: LineStyle = "solid",
    ) -> None:
        start = self.x_range[0] if from_x is None else from_x
        end = self.x_range[1] if to_x is None else to_x
        self.line((start, y), (end, y), thickness=thickness, style=style)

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
        self.figure.arrow(
            self.paper_point(*start),
            self.paper_point(*end),
            thickness=thickness,
            style=style,
            both_ends=both_ends,
            head_size=head_size,
        )

    # Points and areas

    def dots(self, points: Iterable[Point], *, radius: float = 1.7, fill: Fill = "black") -> None:
        """Round marks. Marks that are not black get a thin outline."""
        thickness = 0 if fill == "black" else 0.8
        for x, y in points:
            self.figure.circle(self.paper_point(x, y), radius, fill=fill, thickness=thickness)

    def fill_area(
        self, points: Iterable[Point], *, baseline: float = 0, fill: Fill = "gray"
    ) -> None:
        """Area between the points and a horizontal line at the height baseline."""
        edge = [self.paper_point(x, y) for x, y in points]
        floor_y = self.paper_y(baseline)
        corners = [(edge[0][0], floor_y), *edge, (edge[-1][0], floor_y)]
        self.figure.polygon(corners, fill=fill, thickness=0)

    def bars(
        self,
        points: Iterable[Point],
        *,
        bar_width: float = 0.8,
        fill: Fill = "gray",
        thickness: float = 0.8,
    ) -> None:
        """One bar for each (x, height); bar_width is in units of x."""
        for x, height in points:
            left, right = self.paper_x(x - bar_width / 2), self.paper_x(x + bar_width / 2)
            top, bottom = sorted((self.paper_y(height), self.paper_y(max(self.y_range[0], 0))))
            self.figure.rectangle(
                (left, top), size=(right - left, bottom - top), fill=fill, thickness=thickness
            )

    # Text

    def text(
        self,
        position: Point,
        label: str,
        *,
        size: float | None = None,
        anchor: Anchor = "middle",
        bold: bool = False,
        italic: bool = False,
        rotation: float = 0,
        white_background: bool = False,
    ) -> None:
        """Text at a data point, as large as the tick labels unless a size is given."""
        self.figure.text(
            self.paper_point(*position),
            label,
            size=size or self.text_size,
            anchor=anchor,
            bold=bold,
            italic=italic,
            rotation=rotation,
            white_background=white_background,
        )

    def title(self, label: str, *, size: float = 7.5, bold: bool = False) -> None:
        """Text centered above the axes."""
        self.figure.text((self.center_x, self.top - 5), label, size=size, bold=bold)
