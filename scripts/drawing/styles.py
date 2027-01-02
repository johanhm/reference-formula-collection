"""The words for sizes, line styles, fills and text anchors, and the SVG behind them."""

from typing import Literal

type Size = tuple[float, float]
type LineStyle = Literal["solid", "dashed", "dotted", "dash-dot"]
type Anchor = Literal["start", "middle", "end"]
type Fill = Literal[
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

FILL_COLORS: dict[Fill, str] = {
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

PATTERN_DEFINITIONS = (
    '<defs><pattern id="h1" width="4" height="4" patternUnits="userSpaceOnUse"'
    ' patternTransform="rotate(45)"><path d="M0 0V4" stroke="black" stroke-width=".7"/></pattern>'
    '<pattern id="h2" width="4" height="4" patternUnits="userSpaceOnUse"'
    ' patternTransform="rotate(-45)"><path d="M0 0V4" stroke="black" stroke-width=".7"/></pattern>'
    '<pattern id="dots" width="4" height="4" patternUnits="userSpaceOnUse">'
    '<circle cx="2" cy="2" r=".65" fill="black"/></pattern></defs>'
)
