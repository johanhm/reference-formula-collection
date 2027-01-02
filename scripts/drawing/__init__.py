"""Drawing kit for the black-and-white figures of the book (standard library only).

One unit is one printed point, and y grows downwards on paper. Three things do the work:

- ``@picture()`` marks a function that draws one picture and names the file after it.
- ``Figure`` draws lines, shapes and text at paper positions.
- ``Axes`` adds a graph to a figure and draws at data values.

Lines are solid, text is centered and shapes are empty unless the call says otherwise.
"""

from drawing.axes import Axes
from drawing.canvas import Figure
from drawing.geometry import Point, evenly_spaced
from drawing.labels import with_minus_sign
from drawing.registry import picture
from drawing.styles import CARD, TALL, WIDE, Anchor, Fill, LineStyle, Size

__all__ = [
    "CARD",
    "TALL",
    "WIDE",
    "Anchor",
    "Axes",
    "Figure",
    "Fill",
    "LineStyle",
    "Point",
    "Size",
    "evenly_spaced",
    "picture",
    "with_minus_sign",
]
