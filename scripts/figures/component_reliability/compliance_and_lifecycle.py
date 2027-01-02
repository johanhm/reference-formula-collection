"""Material rules and part lifecycle: banned substances, sourcing, changes and last-time buys."""

from math import exp, sqrt

from drawing import Axes, Figure, Fill, evenly_spaced, picture
from drawing.tables import ruled_table


@picture()
def rohs_homogeneous_materials(figure: Figure) -> None:
    """A soldered capacitor in cross-section: each single material has to meet the limit."""
    figure.rectangle((28, 22), size=(88, 30), fill="light-gray")
    figure.rectangle((14, 18), size=(14, 38), fill="dark-gray")
    figure.rectangle((116, 18), size=(14, 38), fill="dark-gray")
    for k in range(4):  # the electrodes, joined in turn to the left and the right end
        figure.line(
            (28 if k % 2 == 0 else 38, 28 + 6 * k),
            (106 if k % 2 == 0 else 116, 28 + 6 * k),
            thickness=1.2,
        )
    figure.polygon([(6, 66), (14, 40), (14, 58), (30, 58), (30, 66)], fill="hatched")
    figure.polygon([(138, 66), (130, 40), (130, 58), (114, 58), (114, 66)], fill="hatched")
    figure.rectangle((2, 66), size=(140, 6), fill="white")
    # label position, end of its pointer line and name; "ceramic" is written below at another place
    for x, y, target_x, target_y, name in (
        (60, 11, 60, 25, "ceramic"),
        (21, 9, 21, 18, "tin and nickel layers"),
        (72, 82, 24, 62, "solder"),
    ):
        figure.text(
            (x if name != "tin and nickel layers" else 4, y - 1 if y < 20 else y + 2),
            name if name != "ceramic" else "",
            size=7,
            anchor="start" if y < 20 else "middle",
        )
        figure.line((x, y + (1 if y < 20 else -5)), (target_x, target_y), thickness=0.4)
    figure.text((92, 9), "ceramic", size=7)
    figure.line((92, 11), (92, 25), thickness=0.4)
    ruled_table(
        figure,
        (160, 2),
        ((52, "start"), (46, "end")),
        [
            ["substance", "limit"],
            ["Pb, Hg, Cr(VI)", "0.1%"],
            ["PBB, PBDE", "0.1%"],
            ["4 phthalates", "0.1%"],
            ["cadmium", "0.01%"],
        ],
        row_height=12.5,
    )
    figure.text((160, 74), "tested in each layer, never", size=7, anchor="start", italic=True)
    figure.text((160, 82), "averaged over the part", size=7, anchor="start", italic=True)


@picture()
def reach_article_mass_basis(figure: Figure) -> None:
    """The same 10 mg is far below the limit of a whole unit but above it for one small article."""
    figure.labeled_box((4, 14), "", size=(68, 52), fill="light-gray")
    figure.text((38, 26), "control unit", size=7.3)
    figure.text((38, 35), "500 g", size=7.3)
    figure.labeled_box((20, 44), "", size=(36, 16), fill="dark-gray")
    figure.line((56, 44), (100, 18), thickness=0.5, style="dashed")
    figure.line((56, 60), (100, 66), thickness=0.5, style="dashed")
    figure.labeled_box((100, 18), "", size=(62, 48), fill="dark-gray")
    figure.text((131, 30), "connector", size=7.3)
    figure.text((131, 39), "5 g", size=7.3)
    figure.circle((131, 53), 8, fill="white")
    figure.line((139, 48), (176, 26), thickness=0.5, style="dashed")
    figure.line((139, 58), (176, 58), thickness=0.5, style="dashed")
    figure.labeled_box(
        (176, 26), "seal ring with\n10 mg of the substance", size=(80, 32), text_size=7
    )
    figure.text((38, 82), "10 mg / 500 g = 0.002%", size=7.2)
    figure.text((38, 90.5), "wrong basis", size=7.2, italic=True)
    figure.text((150, 82), "10 mg / 5 g = 0.2% > 0.1%", size=7.2, bold=True)
    figure.text((150, 90.5), "inform the customer, notify the SCIP database", size=7.2, italic=True)


@picture()
def material_data_chain(figure: Figure) -> None:
    """Material data is passed up the supply chain, and each maker adds its own parts."""
    chain: tuple[tuple[str, str, Fill], ...] = (
        ("material\nmaker", "alloy, plastic", "white"),
        ("component\nmaker", "all materials", "light-gray"),
        ("control unit\nmaker", "adds its parts", "gray"),
        ("vehicle\nmaker", "adds all units", "dark-gray"),
    )
    for k, (maker, contribution, fill) in enumerate(chain):
        x = 4 + 66 * k
        figure.labeled_box((x, 20), maker, size=(54, 26), fill=fill, text_size=7.2)
        figure.text((x + 27, 56), contribution, size=7, italic=True)
        if k < 3:
            figure.arrow((x + 54, 33), (x + 66, 33))
    figure.text((131, 12), "material data sheets travel up the chain in the IMDS", bold=True)
    figure.line((4, 66), (256, 66), thickness=0.5)
    figure.text(
        (131, 76), "Pb, Hg, Cr(VI) ≤ 0.1%,  Cd ≤ 0.01% per material, dated exemptions", size=7.2
    )
    figure.text(
        (131, 87), "vehicle: 95% reused and recovered, 85% reused and recycled by mass", size=7.2
    )


@picture()
def conflict_mineral_chain(figure: Figure) -> None:
    """The chain from mine to vehicle narrows at the smelter, and there the audit happens."""
    companies = (
        "mine",
        "trader",
        "smelter,\nrefiner",
        "component\nmaker",
        "control unit\nmaker",
        "vehicle\nmaker",
    )
    for k, company in enumerate(companies):
        x = 2 + 43.6 * k
        figure.labeled_box(
            (x, 14),
            company,
            size=(37, 24),
            fill="dark-gray" if k == 2 else "white",
            text_size=6.7,
            thickness=1.6 if k == 2 else 0.9,
        )
        if k < 5:
            figure.arrow((x + 37, 26), (x + 43.6, 26), thickness=0.8, head_size=4)
    figure.text((107.7, 9), "audited here", size=7.2, bold=True)
    figure.arrow_along([(241, 38), (241, 48), (108, 48), (108, 39)], thickness=0.7, style="dashed")
    figure.text((174, 45.3), "question goes down the chain", size=7, italic=True)
    ruled_table(
        figure,
        (6, 53),
        ((58, "start"), (66, "start"), (58, "start"), (66, "start")),
        [
            ["metal", "used for", "metal", "used for"],
            ["tin", "solder, plating", "tungsten", "chip contacts"],
            ["tantalum", "capacitors", "gold", "bond wire, contacts"],
        ],
        row_height=12.5,
    )


@picture()
def part_and_vehicle_lifecycle(figure: Figure) -> None:
    """A chip is sold for about ten years, while the vehicle needs it for much longer."""
    axes = Axes(
        figure,
        corner=(14, 8),
        size=(240, 44),
        x_range=(0, 25),
        y_range=(0, 1.15),
        x_ticks=(),
        y_ticks=(),
    )

    def part_sales(year: float) -> float:
        return exp(-(((year - 5.2) / 2.9) ** 2))

    axes.fill_area([(t, part_sales(t)) for t in evenly_spaced(0, 14, 120)])
    axes.curve(part_sales)
    for start, end, stage in (
        (0, 2.2, "launch"),
        (2.2, 8, "mature"),
        (8, 11, "decline"),
        (11, 25, "obsolete"),
    ):
        axes.text(((start + min(end, 16)) / 2, 1.13), stage, size=7, italic=True)
        if end < 25:
            axes.vertical_line(end, style="dotted", thickness=0.4)
    axes.text((5.3, 0.35), "part sales", size=7.3)
    axes.dots([(9.5, part_sales(9.5))], radius=2.2)
    axes.line((9.6, 0.18), (11.2, 0.42), thickness=0.5)
    axes.text((11.4, 0.42), "not recommended for new designs", size=7, anchor="start")
    axes.dots([(11, 0)], radius=2.2)
    axes.text((11.3, 0.09), "last order", size=7, anchor="start")
    # the vehicle's phases as a bar below the same time axis
    phases: tuple[tuple[float, float, str, Fill], ...] = (
        (0, 3, "develop", "white"),
        (3, 10, "vehicle production", "gray"),
        (10, 25, "spare parts and service, 15 years", "hatched"),
    )
    for start, end, phase, fill in phases:
        figure.rectangle(
            (axes.paper_x(start), 58),
            size=(axes.paper_x(end) - axes.paper_x(start), 13),
            fill=fill,
            thickness=0.8,
        )
        figure.text(
            ((axes.paper_x(start) + axes.paper_x(end)) / 2, 67),
            phase,
            size=7,
            white_background=fill == "hatched",
        )
    for year in (0, 5, 10, 15, 20, 25):
        figure.text((axes.paper_x(year) - (3 if year == 25 else 0), 80), str(year), size=7)
        figure.line((axes.paper_x(year), 71), (axes.paper_x(year), 73), thickness=0.5)
    figure.text((134, 89.5), "years since the part was introduced", size=7.3)


@picture()
def change_notice_timeline(figure: Figure) -> None:
    """After a change notice, the work from first check to release has to fit into 90 days."""

    def paper_x(day: float) -> float:
        return 12 + 2.15 * day

    figure.line((paper_x(0), 30), (paper_x(112), 30), thickness=1.1)
    for day, event, day_label in (
        (0, "notice arrives", "day 0"),
        (30, "confirm receipt", "30"),
        (90, "changed parts may ship", "90"),
    ):
        x = paper_x(day)
        figure.polygon(
            [(x, 25.5), (x + 4.5, 30), (x, 34.5), (x - 4.5, 30)], fill="black", thickness=0
        )
        # the texts of day 0 start left of its mark, so that they stay inside the picture
        text_x = paper_x(day) if day else paper_x(0) - 5
        figure.text((text_x, 20), day_label, anchor="middle" if day else "start", bold=True)
        figure.text((text_x, 11), event, size=7.2, anchor="middle" if day else "start")
    for start, end, y, task in (
        (0, 26, 42, "where used?"),
        (8, 48, 53, "rate the risk"),
        (30, 86, 64, "samples, retest, stock"),
        (70, 110, 75, "release or stop"),
    ):
        figure.rectangle(
            (paper_x(start), y),
            size=(paper_x(end) - paper_x(start), 9.5),
            fill="gray",
            thickness=0.7,
        )
        figure.text(((paper_x(start) + paper_x(end)) / 2, y + 7), task, size=7)
    figure.text(
        (131, 91.5),
        "high risk: new chip, factory, bond wire or mold compound",
        size=7.2,
        italic=True,
    )


@picture()
def last_time_buy_stock(figure: Figure) -> None:
    """One large last order is used up over ten years of falling demand, leaving a reserve."""
    demand = [9000, 7000, 5000, 3500, 2500, 2000, 1500, 1200, 1000, 800]
    total = sum(demand)
    assert total == 33500
    # demand with 3% scrap, plus a safety reserve, minus the 2000 pieces already in stock
    order = total * 1.03 + 1.65 * 0.2 * sqrt(sum(q * q for q in demand)) - 2000
    stock = [order + 2000]
    for q in demand:
        stock.append(stock[-1] - q * 1.03)
    axes = Axes(
        figure,
        x_range=(0, 10),
        y_range=(0, 42),
        x_label="years after the last delivery",
        y_label="stock [1000 pieces]",
        x_ticks=(0, 2, 4, 6, 8, 10),
        y_ticks=(0, 10, 20, 30, 40),
    )
    axes.fill_area([(year, s / 1000) for year, s in enumerate(stock)])
    axes.polyline([(year, s / 1000) for year, s in enumerate(stock)])
    axes.bars(
        [(year + 0.5, q / 1000) for year, q in enumerate(demand)],
        bar_width=0.55,
        fill="white",
        thickness=0.7,
    )
    axes.horizontal_line(stock[-1] / 1000, style="dashed", thickness=0.8, from_x=6.2)
    axes.text((1.3, 33), f"buy {order / 1000:.1f} thousand once", anchor="start")
    axes.text((9.8, 14.5), "reserve for uncertain demand", anchor="end")
    axes.arrow((8.2, 13.8), (8.2, stock[-1] / 1000), thickness=0.6, head_size=3.6)
    axes.text((4.9, 22), "bars: yearly demand", anchor="start")


@picture()
def obsolescence_risk_matrix(figure: Figure) -> None:
    """Parts placed by chance of loss and effect, where darker fields need action first."""
    left, top, cell_width, cell_height = 38, 6, 38, 22
    # one shade for each sum of the chance and effect steps
    fills: tuple[Fill, ...] = ("white", "white", "light-gray", "dark-gray", "dark-gray")
    for column in range(3):
        for row in range(3):
            figure.rectangle(
                (left + cell_width * column, top + cell_height * row),
                size=(cell_width, cell_height),
                fill=fills[column + (2 - row)],
                thickness=0.7,
            )
    for i, step in enumerate(("low", "medium", "high")):
        figure.text((left + cell_width * (i + 0.5), 80), step, size=7.2)
        figure.text((left - 4, top + cell_height * (2 - i) + 13.5), step, size=7.2, anchor="end")
    figure.text((left + cell_width * 1.5, 89.5), "chance of losing the part", size=7.3)
    figure.text((6, top + 33), "effect", size=7.3, rotation=-90)
    for column, row, letter in ((2, 0, "A"), (1, 0, "B"), (2, 2, "C"), (0, 1, "D")):
        center = (left + cell_width * (column + 0.5), top + cell_height * (row + 0.5))
        figure.labeled_circle(center, letter, radius=7, bold=True)
    # ** marks the lines that are printed in bold
    for k, line in enumerate(
        (
            "**A** power module, one source:",
            "second source now",
            "**B** microcontroller:",
            "yearly review, plan last buy",
            "**C** old logic chip, many makers:",
            "alternative on the list",
            "**D** chip resistor: watch only",
        )
    ):
        figure.text(
            (159, 12 + 9.6 * k),
            line.replace("**", ""),
            size=6.9,
            anchor="start",
            bold="**" in line,
        )
