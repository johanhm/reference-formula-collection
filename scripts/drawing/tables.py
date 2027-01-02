"""Small text tables inside a figure."""

from collections.abc import Collection, Iterable, Sequence

from drawing.canvas import Figure
from drawing.geometry import Point
from drawing.styles import Anchor


def text_table(
    figure: Figure,
    columns: Sequence[tuple[float, str]],
    rows: Iterable[Sequence[str]],
    *,
    first_baseline: float = 9,
    row_height: float = 13,
    right_edge: float | None = None,
    text_size: float = 7.2,
    bold_first_column: bool = True,
    italic_columns: Collection[int] = (),
) -> None:
    """Headings above rows of text with a thin line below each; columns are (left x, heading)."""
    for x, heading in columns:
        figure.text((x, first_baseline), heading, size=text_size, anchor="start", bold=True)
    left, right = columns[0][0] - 4, right_edge or figure.width - 2
    figure.line((left, first_baseline + 3.5), (right, first_baseline + 3.5), thickness=0.8)
    for number, row in enumerate(rows, start=1):
        baseline = first_baseline + number * row_height
        for index, ((x, _), text) in enumerate(zip(columns, row, strict=False)):
            figure.text(
                (x, baseline),
                text,
                size=text_size,
                anchor="start",
                bold=bold_first_column and index == 0,
                italic=index in italic_columns,
            )
        line_y = baseline + row_height * 0.3
        figure.line((left, line_y), (right, line_y), thickness=0.25)


def ruled_table(
    figure: Figure,
    corner: Point,
    columns: Sequence[tuple[float, Anchor]],
    rows: Iterable[Sequence[str]],
    *,
    row_height: float = 11.8,
    text_size: float = 7,
    bold_first_column: bool = False,
    row_lines: bool = True,
) -> None:
    """Table with equal rows and a strong line below the headings, which are the first row.

    Columns are (width, side the text is aligned to).
    """
    left, top = corner
    edges = [left]
    for width, _ in columns:
        edges.append(edges[-1] + width)
    for row_number, row in enumerate(rows):
        row_top = top + row_number * row_height
        for index, text in enumerate(row):
            width, anchor = columns[index]
            text_x = {
                "start": edges[index] + 3,
                "middle": edges[index] + width / 2,
                "end": edges[index + 1] - 3,
            }[anchor]
            figure.text(
                (text_x, row_top + row_height / 2 + text_size * 0.32),
                text,
                size=text_size,
                anchor=anchor,
                bold=row_number == 0 or (bold_first_column and index == 0),
            )
        line_y = row_top + row_height
        if row_number == 0 or row_lines:
            thickness = 0.9 if row_number == 0 else 0.3
            figure.line((left, line_y), (edges[-1], line_y), thickness=thickness)
