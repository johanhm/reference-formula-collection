"""The words for sizes, line styles, fills and text anchors, and the SVG behind them."""

import re
from dataclasses import dataclass
from typing import Literal

type Size = tuple[float, float]
type LineStyle = Literal["solid", "dashed", "dotted", "dash-dot"]
type Anchor = Literal["start", "middle", "end"]
type FillWord = Literal[
    "none",
    "white",
    "light-gray",
    "gray",
    "dark-gray",
    "black",
    "hatched",
    "hatched-falling",
    "dots",
]


@dataclass(frozen=True)
class Gray:
    """A shade between the fill words, for example Gray("#c8c8c8")."""

    color: str

    def __post_init__(self) -> None:
        if not re.fullmatch(r"#(?:([0-9a-f])\1{2}|([0-9a-f]{2})\2{2})", self.color):
            raise ValueError(f"{self.color!r} is not a gray like #888 or #c8c8c8")


type Fill = FillWord | Gray

# Width and height of a picture: a half-width card, a full-width card, and one of two card rows.
CARD: Size = (262, 95)
WIDE: Size = (539, 111)
TALL: Size = (539, 298)

DASH_ATTRIBUTES: dict[LineStyle, str] = {
    "solid": "",
    "dashed": ' stroke-dasharray="5 2.6"',
    "dotted": ' stroke-dasharray="1.4 2"',
    "dash-dot": ' stroke-dasharray="7 2 1.4 2"',
}

FILL_COLORS: dict[FillWord, str] = {
    "none": "none",
    "white": "white",
    "light-gray": "#f0f0f0",
    "gray": "#ddd",
    "dark-gray": "#bbb",
    "black": "black",
    "hatched": "url(#h1)",
    "hatched-falling": "url(#h2)",
    "dots": "url(#dots)",
}


def gray_level(level: int) -> Gray:
    """Gray from its brightness, 0 (black) to 255 (white), for shades that are calculated."""
    return Gray(f"#{level:02x}{level:02x}{level:02x}")


def svg_color(fill: Fill) -> str:
    return fill.color if isinstance(fill, Gray) else FILL_COLORS[fill]


PATTERN_DEFINITIONS = (
    '<defs><pattern id="h1" width="4" height="4" patternUnits="userSpaceOnUse"'
    ' patternTransform="rotate(45)"><path d="M0 0V4" stroke="black" stroke-width=".7"/></pattern>'
    '<pattern id="h2" width="4" height="4" patternUnits="userSpaceOnUse"'
    ' patternTransform="rotate(-45)"><path d="M0 0V4" stroke="black" stroke-width=".7"/></pattern>'
    '<pattern id="dots" width="4" height="4" patternUnits="userSpaceOnUse">'
    '<circle cx="2" cy="2" r=".65" fill="black"/></pattern></defs>'
)
