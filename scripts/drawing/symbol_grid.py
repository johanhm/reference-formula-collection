"""Grid of drawing symbols with their names."""

from collections.abc import Callable, Sequence

from drawing.canvas import Figure

type Symbol = tuple[str, Callable[[Figure], object]]


def symbol_grid(
    figure: Figure,
    symbols: Sequence[Symbol],
    *,
    columns: int,
    cell_height: float,
    symbol_height: float = 0.42,
    text_size: float = 7.2,
) -> None:
    """Draw (name, function) pairs row by row; a name may have two lines.

    Every function draws around (0, 0), which is the middle of its cell in width and lies
    symbol_height of the cell below its top.
    """
    rows = -(-len(symbols) // columns)
    if figure.height != rows * cell_height:
        raise ValueError(f"{rows} rows need a picture that is {rows * cell_height} high")
    cell_width = figure.width / columns
    for index, (name, draw) in enumerate(symbols):
        row, column = divmod(index, columns)
        x = cell_width * (column + 0.5)
        y = cell_height * row + cell_height * symbol_height
        with figure.transformed(f"translate({x:.2f} {y:.2f})"):
            draw(figure)
            above_edge = 11.5 if "\n" in name else 7
            baseline = cell_height * (1 - symbol_height) - above_edge
            figure.text((0, baseline), name, size=text_size)
