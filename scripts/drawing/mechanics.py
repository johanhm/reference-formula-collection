"""Floors, walls and springs for drawings of mechanical systems."""

from typing import Literal

from drawing.canvas import Figure
from drawing.geometry import Point, direction


def hatched_floor(figure: Figure, start: Point, *, to_x: float, depth: float = 5) -> None:
    """Fixed surface: a horizontal line with hatching below it."""
    x, y = start
    figure.rectangle(start, size=(to_x - x, depth), fill="hatched", thickness=0)
    figure.line(start, (to_x, y), thickness=1.1)


def hatched_wall(
    figure: Figure,
    start: Point,
    *,
    to_y: float,
    hatched_side: Literal["left", "right"] = "left",
    depth: float = 6,
) -> None:
    """Fixed wall: a vertical line with hatching on one side."""
    x, y = start
    left = x if hatched_side == "right" else x - depth
    figure.rectangle((left, y), size=(depth, to_y - y), fill="hatched", thickness=0)
    figure.line(start, (x, to_y), thickness=1.2)


def spring(
    figure: Figure,
    start: Point,
    end: Point,
    *,
    turns: int = 6,
    amplitude: float = 4.5,
    straight_end: float = 5,
    thickness: float = 0.9,
) -> None:
    """Coil spring with straight ends, so that it never overlaps its supports."""
    u, v = direction(start, end)
    coil_start = (start[0] + u * straight_end * 1.6, start[1] + v * straight_end * 1.6)
    coil_end = (end[0] - u * straight_end, end[1] - v * straight_end)
    figure.line(start, coil_start, thickness=thickness)
    figure.line(coil_end, end, thickness=thickness)
    figure.coil(coil_start, coil_end, turns=turns, amplitude=amplitude, thickness=thickness)
