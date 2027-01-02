"""Label markup: ``*italic*``, ``x_1`` or ``x_{max}`` below, ``x^2`` or ``x^{10}`` above.

A backslash prints the next character as it is, for example ``\\*``.
"""

import re
from html import escape
from typing import NamedTuple

from drawing.geometry import svg_number

MARKUP = re.compile(
    r"(?P<text>(?:\\.|[^\\*_^])+)"
    r"|(?P<star>\*)"
    r"|(?P<script>[_^])(?:\{(?P<group>[^}]*)\}|(?P<single>[^{]))"
)
SCRIPT_SIZE = 0.72
SCRIPT_SHIFTS = {"": 0.0, "_": 0.2, "^": -0.36}


class Run(NamedTuple):
    """Characters that share one style; script is "_" below, "^" above or "" on the baseline."""

    text: str
    italic: bool
    script: str


def split_runs(label: str) -> list[Run]:
    runs: list[Run] = []
    italic = False
    position = 0
    while position < len(label):
        token = MARKUP.match(label, position)
        if token is None:
            raise ValueError(f"cannot read the markup of label {label!r} from {label[position:]!r}")
        if token["star"]:
            italic = not italic
        elif token["script"]:
            runs.append(Run(token["group"] or token["single"] or "", italic, token["script"]))
        else:
            runs.append(Run(re.sub(r"\\(.)", r"\1", token["text"]), italic, ""))
        position = token.end()
    return runs


def label_to_svg(label: str, size: float) -> str:
    """Turn the markup of one line into SVG text."""
    pieces: list[str] = []
    shift = 0.0
    for run in split_runs(label):
        new_shift = size * SCRIPT_SHIFTS[run.script]
        attributes = ""
        if run.script or shift:
            attributes += f' dy="{svg_number(new_shift - shift)}"'
        if run.script:
            attributes += f' font-size="{svg_number(size * SCRIPT_SIZE)}"'
        if run.italic:
            attributes += ' font-style="italic"'
        text = escape(run.text)
        pieces.append(f"<tspan{attributes}>{text}</tspan>" if attributes else text)
        shift = new_shift
    return "".join(pieces)


def printed_length(label: str) -> int:
    """Number of characters that are left when the markup signs are taken out."""
    return len(re.sub(r"[_^{}*]", "", label))


def with_minus_sign(text: object) -> str:
    """Print every hyphen as a real minus sign, for example for the number -2."""
    return str(text).replace("-", "−")
