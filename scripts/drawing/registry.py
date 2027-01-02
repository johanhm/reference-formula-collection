"""The list of pictures: which function draws which file."""

import importlib
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from drawing.canvas import Figure
from drawing.styles import CARD, Size

SCRIPTS = Path(__file__).resolve().parents[1]
PICTURE_FOLDER = SCRIPTS.parent / "assets/figures"

type DrawingFunction = Callable[[Figure], None]


@dataclass(frozen=True)
class Picture:
    """A picture and the function that draws it; the name is the one used in the Typst card."""

    name: str  # "functions/linear-function"
    sheet: str  # "figures.functions.elementary_functions"
    description: str
    size: Size
    draw: DrawingFunction

    @property
    def file(self) -> Path:
        return PICTURE_FOLDER / f"{self.name}.svg"

    def save(self) -> None:
        figure = Figure(self.size)
        self.draw(figure)
        self.file.parent.mkdir(parents=True, exist_ok=True)
        self.file.write_text(figure.to_svg(), encoding="utf-8", newline="\n")


PICTURES: dict[str, Picture] = {}


def picture(size: Size = CARD) -> Callable[[DrawingFunction], DrawingFunction]:
    """Register a function that draws one picture.

    ``linear_function`` in ``figures/functions/elementary_functions.py`` draws
    ``assets/figures/functions/linear-function.svg``.
    """

    def register(draw: DrawingFunction) -> DrawingFunction:
        sheet = draw.__module__
        folders = sheet.split(".")[1:-1]
        name = "/".join([*folders, draw.__name__]).replace("_", "-")
        if name in PICTURES:
            raise ValueError(f"two functions draw {name}: in {PICTURES[name].sheet} and in {sheet}")
        description = " ".join((draw.__doc__ or "").split())
        if not description:
            raise ValueError(f"{sheet}.{draw.__name__} needs a docstring: what does it show?")
        PICTURES[name] = Picture(name, sheet, description, size, draw)
        return draw

    return register


def load_pictures() -> dict[str, Picture]:
    """Import every sheet in figures/ and return all pictures by name."""
    for file in sorted((SCRIPTS / "figures").rglob("*.py")):
        importlib.import_module(".".join(file.relative_to(SCRIPTS).with_suffix("").parts))
    return PICTURES
