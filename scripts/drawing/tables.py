"""Small text tables inside a figure."""

from collections.abc import Collection, Iterable, Sequence

from drawing.canvas import Figure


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
