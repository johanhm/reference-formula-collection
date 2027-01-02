"""Sourcing and problem solving: second source, audit, total cost, failure analysis and 8D."""

from drawing import WIDE, Axes, Figure, Fill, picture
from drawing.tables import ruled_table


def draw_verdict_circle(figure: Figure, y: float, verdict: str) -> None:
    """White circle for "ok", half black for "check" and black for "risk"."""
    center = (276, y)
    if verdict == "ok":
        figure.circle(center, 3.4, fill="white")
    elif verdict == "check":
        figure.circle(center, 3.4, fill="white")
        right_half = f"M276 {y - 3.4}A3.4 3.4 0 0 1 276 {y + 3.4}Z"
        figure.path(right_half, thickness=0, fill="black")
    else:
        assert verdict == "risk"
        figure.circle(center, 3.4, fill="black")


@picture(size=WIDE)
def second_source_comparison(figure: Figure) -> None:
    """A line-by-line comparison of two MOSFETs, where circles show how serious each difference is."""
    # parameter, part in use, candidate, verdict, why it matters
    rows = [
        ["100 V MOSFET (example)", "part in use", "candidate", "verdict", "why it matters"],
        ["package and pinout", "same", "same", "ok", "mechanical fit is only the first check"],
        ["*R*_{DS(on)} max, 10 V, 25 °C", "4.2 mΩ", "4.0 mΩ", "ok", "conduction loss"],
        ["gate charge *Q*_g", "56 nC", "78 nC", "check", "40% more driver loss, slower switching"],
        [
            "recovery charge *Q*_{rr}",
            "90 nC",
            "160 nC",
            "check",
            "more switching loss and interference: measure",
        ],
        [
            "threshold *V*_{GS(th)} min, 25 °C",
            "2.0 V",
            "1.2 V",
            "risk",
            "false turn-on when hot and by dv/dt",
        ],
        [
            "safe area at 48 V, 10 ms",
            "4 A",
            "2 A",
            "risk",
            "fails in soft start or precharge circuits",
        ],
        [
            "moisture level, AEC-Q101",
            "1, yes",
            "3, yes",
            "check",
            "factory handling; ask for the test report",
        ],
        [
            "factories (chip, assembly)",
            "2, 2",
            "1, 1",
            "check",
            "a second source must not share the same factory",
        ],
    ]
    ruled_table(
        figure,
        (0, 0),
        (
            (132, "start"),
            (68, "middle"),
            (68, "middle"),
            (17, "start"),  # empty column for the circle
            (55, "start"),
            (199, "start"),
        ),
        [[*row[:3], "", *row[3:]] for row in rows],
        row_height=12.2,
        text_size=7.2,
        bold_first_column=True,
    )
    for i, row in enumerate(rows[1:], 1):
        draw_verdict_circle(figure, 12.2 * i + 6.1, row[3])


@picture()
def part_approval_steps(figure: Figure) -> None:
    """Six steps from the need to the approved list, and a failed sample goes back to step 2."""
    steps = (
        "needs: electrical,\nclimate, life, cost",
        "candidates from\napproved makers",
        "worst case from\nthe datasheet",
        "lifecycle and\nmaterial data",
        "samples: test\nin the circuit",
        "approved list,\nwith alternative",
    )
    for k, step in enumerate(steps):
        column = k % 3 if k < 3 else 2 - k % 3  # the second row runs from right to left
        x, y = 4 + 89 * column, 10 + 46 * (k // 3)
        figure.labeled_box(
            (x, y), step, size=(76, 26), fill="gray" if k == 5 else "white", text_size=7.2
        )
        figure.text((x + 2, y - 2.5), str(k + 1), anchor="start", bold=True)
    figure.arrow((80, 23), (93, 23))
    figure.arrow((169, 23), (182, 23))
    figure.arrow((220, 36), (220, 56))
    figure.arrow((182, 69), (169, 69))
    figure.arrow((93, 69), (80, 69))
    figure.text((134, 45.5), "fails: go back to step 2", size=7.2, italic=True)


@picture()
def process_audit_scores(figure: Figure) -> None:
    """A high average can still hide one process element that falls below 80% and needs action."""
    elements = (
        ("P2  project management", 92),
        ("P3  planning of product and process", 88),
        ("P4  realization of the plan", 90),
        ("P5  management of own suppliers", 78),
        ("P6  production process", 86),
        ("P7  customer care", 95),
    )

    def paper_x(percent: float) -> float:
        return 138 + (percent - 50) * 2.2

    # background bands of the ratings B and A
    figure.rectangle(
        (paper_x(80), 2), size=(paper_x(90) - paper_x(80), 73), fill="light-gray", thickness=0
    )
    figure.rectangle(
        (paper_x(90), 2), size=(paper_x(100) - paper_x(90), 73), fill="gray", thickness=0
    )
    for k, (element, score) in enumerate(elements):
        y = 5 + 11.6 * k
        figure.text((133, y + 6.6), element, size=7.2, anchor="end")
        figure.rectangle(
            (paper_x(50), y),
            size=(paper_x(score) - paper_x(50), 8),
            fill="hatched" if score < 80 else "white",
            thickness=0.8,
        )
        # long bars have their number inside
        figure.text(
            (paper_x(score) + 3 if score < 88 else paper_x(score) - 3, y + 6.4),
            f"{score}%",
            size=7,
            anchor="start" if score < 88 else "end",
        )
    figure.line((paper_x(50), 75), (paper_x(100), 75), thickness=0.8)
    for percent in (50, 60, 70, 80, 90, 100):
        figure.line((paper_x(percent), 75), (paper_x(percent), 77), thickness=0.6)
        figure.text((paper_x(percent) - (3 if percent == 100 else 0), 84), f"{percent}%", size=7)
    for percent, rating in ((65, "C"), (85, "B"), (95, "A")):
        figure.text((paper_x(percent), 91.5), rating, bold=True)


@picture()
def total_cost_per_supplier(figure: Figure) -> None:
    """Stacked costs of two suppliers: the lower piece price ends with the higher total."""
    axes = Axes(
        figure,
        corner=(40, 9),
        size=(120, 66),
        x_range=(0, 3),
        y_range=(0, 2.6),
        y_label="€ per piece",
        x_ticks={0.75: "supplier 1", 2.25: "supplier 2"},
        y_ticks=(0, 0.5, 1, 1.5, 2, 2.5),
        grid=False,
    )
    # cost of each supplier in the order of the legend
    costs = ((1.60, 0.22, 0.45, 0.15), (1.75, 0.08, 0.05, 0.05))
    names = ("piece price", "transport, stock", "quality cost", "risk, one source")
    fills: tuple[Fill, ...] = ("white", "light-gray", "hatched", "dark-gray")
    for x, parts in zip((0.75, 2.25), costs, strict=True):
        total = 0
        for cost, fill in zip(parts, fills, strict=True):
            figure.rectangle(
                (axes.paper_x(x) - 22, axes.paper_y(total + cost)),
                size=(44, axes.paper_y(total) - axes.paper_y(total + cost)),
                fill=fill,
                thickness=0.8,
            )
            total += cost
        axes.text((x, total + 0.06), f"{total:.2f} €", bold=True)
    for k in range(4):
        figure.rectangle((176, 58 - 14 * k), size=(9, 9), fill=fills[k], thickness=0.7)
        figure.text((190, 65.5 - 14 * k), names[k], size=7.2, anchor="start")
    assert abs(sum(costs[0]) - 2.42) < 1e-9 and abs(sum(costs[1]) - 1.93) < 1e-9


@picture()
def failure_analysis_steps(figure: Figure) -> None:
    """Eight steps in order: all that destroys nothing comes first, opening the part comes last."""
    steps: tuple[tuple[str, float, float, float, Fill], ...] = (
        # text, x, y, box width, fill
        ("1 record symptom,\nlot, history", 2, 12, 58, "white"),
        ("2 outside view,\nelectrical test", 68, 12, 58, "white"),
        ("3 X-ray", 134, 12, 58, "white"),
        ("4 ultrasound\nmicroscope", 200, 12, 58, "white"),
        ("5 open the\npackage", 200, 56, 58, "gray"),
        ("6 locate the\nhot spot", 134, 56, 58, "gray"),
        ("7 cross-section,\nelectron microscope", 60, 56, 70, "gray"),
        ("8 cause", 2, 56, 46, "dark-gray"),
    )
    for step, x, y, width, fill in steps:
        figure.labeled_box((x, y), step, size=(width, 24), fill=fill, text_size=7)
    for x in (60, 126, 192):
        figure.arrow((x, 24), (x + 8, 24), thickness=0.8, head_size=4)
    figure.arrow((229, 36), (229, 56), thickness=0.8)
    figure.arrow((200, 68), (192, 68), thickness=0.8, head_size=4)
    figure.arrow((134, 68), (130, 68), thickness=0.8, head_size=3.5)
    figure.arrow((60, 68), (48, 68), thickness=0.8, head_size=4)
    figure.text(
        (4, 8), "nothing is destroyed, can be repeated", size=7.3, anchor="start", italic=True
    )
    figure.text((258, 90), "destructive: only one chance", size=7.3, anchor="end", italic=True)
    figure.line((2, 46), (214, 46), thickness=0.5, style="dashed")


@picture()
def eight_disciplines_flow(figure: Figure) -> None:
    """The eight steps of a complaint report, with containment before analysis."""
    disciplines: tuple[tuple[str, str, Fill], ...] = (
        ("D1 team", "", "white"),
        ("D2 problem", "facts, numbers", "white"),
        ("D3 contain", "sort, stop, 24 h", "dark-gray"),
        ("D4 root cause", "5 whys, test", "gray"),
        ("D5 choose fix", "prove it works", "white"),
        ("D6 fix", "in series", "white"),
        ("D7 prevent", "update the FMEA", "gray"),
        ("D8 close", "thank the team", "white"),
    )
    for k, (name, note, fill) in enumerate(disciplines):
        column, row = k % 4, k // 4
        x, y = 3 + 65 * column, 10 + 34 * row
        figure.rectangle((x, y), size=(57, 24), fill=fill)
        figure.text((x + 28.5, y + (10.5 if note else 14.5)), name, size=7.4, bold=True)
        figure.text((x + 28.5, y + 19), note, size=6.8)
        if column < 3:
            figure.arrow((x + 57, y + 12), (x + 65, y + 12), thickness=0.8, head_size=4)
    figure.arrow_along(
        [(226.5, 34), (226.5, 39), (31.5, 39), (31.5, 44)], thickness=0.8, head_size=4
    )
    figure.text(
        (131, 81), "why did it happen, and why was it not found earlier?", size=7.4, italic=True
    )
    figure.text((131, 91), "both answers need a proven fix", size=7.4, italic=True)


@picture()
def traceability_and_open_market(figure: Figure) -> None:
    """The safe chain from chip maker to vehicle, and the checks for parts from a broker."""
    chain = (
        "chip maker",
        "approved\ndistributor",
        "your stock",
        "circuit board\nserial number",
        "vehicle",
    )
    for k, station in enumerate(chain):
        x = 2 + 53 * k
        figure.labeled_box(
            (x, 10), station, size=(44, 24), fill="gray" if k in (0, 1) else "white", text_size=7
        )
        if k < 4:
            figure.arrow((x + 44, 22), (x + 53, 22), thickness=0.8, head_size=4)
    figure.labeled_box((30, 50), "broker, open market", size=(62, 18), text_size=7, style="dashed")
    figure.arrow_along([(92, 59), (130, 59), (130, 34)], thickness=0.8, style="dashed", head_size=4)
    figure.arrow_along([(24, 34), (24, 59), (30, 59)], thickness=0.8, style="dashed", head_size=4)
    figure.text((140, 48), "check before use:", size=7.3, anchor="start", bold=True)
    for k, check in enumerate(
        (
            "marking, date code, lead surface",
            "X-ray against a known good part",
            "open one part, electrical test",
        )
    ):
        figure.dot((143, 55.5 + 9.5 * k), radius=1.1)
        figure.text((148, 58 + 9.5 * k), check, size=7.2, anchor="start")
    figure.text(
        (4, 90),
        "label: maker, part number, lot, date code 2618 = week 18 of 2026",
        size=7.3,
        anchor="start",
        italic=True,
    )
