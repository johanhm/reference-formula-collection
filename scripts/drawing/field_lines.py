"""Field lines: follow a vector field step by step and mark its direction."""

from collections.abc import Callable, Iterable, Sequence
from math import hypot

from drawing.canvas import Figure
from drawing.geometry import Point

type Field = Callable[[float, float], Point]


def trace_field_line(
    field: Field,
    start: Point,
    *,
    inside: tuple[float, float, float, float],
    step: float = 1,
    max_steps: int = 900,
    backwards: bool = False,
    across: bool = False,
    stop_circles: Iterable[tuple[Point, float]] = (),
) -> list[Point]:
    """Points of the field line through start.

    It ends where it leaves the area inside (left, top, right, bottom), reaches a stop circle
    (center, radius) or comes back to its start. With across it follows the normal of the field
    instead, which gives a line of equal potential.
    """
    sign = -1 if backwards else 1
    left, top, right, bottom = inside
    circles = list(stop_circles)

    def unit_vector(x: float, y: float) -> Point:
        along_x, along_y = field(x, y)
        length = hypot(along_x, along_y) or 1
        if across:
            return -sign * along_y / length, sign * along_x / length
        return sign * along_x / length, sign * along_y / length

    x, y = start
    points = [start]
    for number in range(max_steps):
        u, v = unit_vector(x, y)
        u, v = unit_vector(x + step / 2 * u, y + step / 2 * v)
        x, y = x + step * u, y + step * v
        if not (left <= x <= right and top <= y <= bottom):
            break
        points.append((x, y))
        if any(hypot(x - center[0], y - center[1]) < radius for center, radius in circles):
            break
        if number > 8 and hypot(x - start[0], y - start[1]) < step:
            points.append(start)
            break
    return points


def mark_direction(
    figure: Figure, line: Sequence[Point], *, part: float = 0.5, size: float = 5
) -> None:
    """Arrowhead on a traced line; part is how far along it, from 0 to 1."""
    index = max(1, min(len(line) - 2, int(part * len(line))))
    figure.arrowhead(line[index - 1], line[index + 1], size=size)
