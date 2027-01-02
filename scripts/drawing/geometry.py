"""Points and plain number helpers."""

from math import cos, hypot, radians, sin

type Point = tuple[float, float]


def evenly_spaced(start: float, end: float, steps: int = 160) -> list[float]:
    """Values from start to end, both included; steps is the number of gaps between them."""
    return [start + (end - start) * i / steps for i in range(steps + 1)]


def direction(start: Point, end: Point) -> Point:
    """Vector of length 1 from start to end, or (0, 0) when both points are the same."""
    length = hypot(end[0] - start[0], end[1] - start[1]) or 1
    return (end[0] - start[0]) / length, (end[1] - start[1]) / length


def polar_point(center: Point, radius: float, angle: float) -> Point:
    """Point on a circle; the angle is in degrees, counterclockwise from the right."""
    return (
        center[0] + radius * cos(radians(angle)),
        center[1] - radius * sin(radians(angle)),
    )


def svg_number(value: float) -> str:
    """Write a coordinate with at most two decimals, so that every computer gives the same file."""
    text = f"{value:.2f}".rstrip("0").rstrip(".")
    return "0" if text == "-0" else text
