"""Error bars and the normal distribution, for pictures of measurements."""

from math import exp, pi, sqrt

from drawing.canvas import Figure
from drawing.styles import Fill


def normal_density(x: float, mean: float = 0, deviation: float = 1) -> float:
    """Height of the bell curve at x."""
    return exp(-(((x - mean) / deviation) ** 2) / 2) / (deviation * sqrt(2 * pi))


def error_bar(
    figure: Figure,
    x: float,
    *,
    from_y: float,
    to_y: float,
    radius: float = 1.8,
    fill: Fill = "black",
    cap: float = 2.5,
    thickness: float = 0.9,
) -> None:
    """Vertical error bar with its value as a dot in the middle, at paper positions."""
    figure.line((x, from_y), (x, to_y), thickness=thickness)
    for y in (from_y, to_y):
        figure.line((x - cap, y), (x + cap, y), thickness=thickness)
    outline = 0 if fill == "black" else 0.8
    figure.circle((x, (from_y + to_y) / 2), radius, fill=fill, thickness=outline)
