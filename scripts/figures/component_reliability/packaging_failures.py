"""Packaging and failure mechanisms: moisture, solder fatigue, whiskers, migration, insulation."""

import random
from math import cos, log10, pi, sin

from drawing import WIDE, Axes, Figure, picture
from drawing.tables import ruled_table


@picture(size=WIDE)
def assembly_standards_table(figure: Figure) -> None:
    """A table of the assembly documents with their full titles and what to use them for."""
    rows = [
        ["document", "full title", "use it for"],
        [
            "IPC/JEDEC J-STD-020",
            "Moisture/Reflow Sensitivity Classification for Non-hermetic Surface Mount Devices (SMDs)",
            "moisture level and highest solder heat",
        ],
        [
            "IPC/JEDEC J-STD-033",
            "Handling, Packing, Shipping and Use of Moisture, Reflow, and Process Sensitive Devices",
            "dry bags, floor life, baking",
        ],
        [
            "IPC J-STD-001",
            "Requirements for Soldered Electrical and Electronic Assemblies",
            "how to solder: materials and process",
        ],
        [
            "IPC-A-610",
            "Acceptability of Electronic Assemblies",
            "what a good joint looks like, class 1–3",
        ],
        [
            "JEDEC JESD201",
            "Environmental Acceptance Requirements for Tin Whisker Susceptibility of Tin and Tin Alloy Surface Finishes",
            "whisker tests of tin platings",
        ],
        [
            "IEC 60664-1",
            "Insulation coordination for equipment within low-voltage supply systems — Part 1: Principles, requirements and tests",
            "creepage and clearance",
        ],
        [
            "IEC 61340-5-1",
            "Electrostatics — Part 5-1: Protection of electronic devices from electrostatic phenomena — General requirements",
            "static-safe handling in the factory",
        ],
        [
            "IEC 60068-1",
            "Environmental testing — Part 1: General and guidance",
            "climatic and mechanical tests",
        ],
    ]
    ruled_table(
        figure,
        (0, 0),
        ((78, "start"), (337, "start"), (124, "start")),
        rows,
        row_height=12.2,
        text_size=6.8,
        bold_first_column=True,
    )


@picture()
def moisture_floor_life(figure: Figure) -> None:
    """The higher the moisture level, the shorter a part may stay outside its dry bag."""

    def paper_x(hours: float) -> float:
        return 44 + 56 * (log10(hours) - 1)

    levels = (
        ("1", 16000, "unlimited"),  # drawn longer than a year
        ("2", 8760, "1 year"),
        ("2a", 672, "4 weeks"),
        ("3", 168, "168 hours"),
        ("4", 72, "72 hours"),
        ("5", 48, "48 hours"),
        ("5a", 24, "24 hours"),
    )
    for k, (level, hours, text) in enumerate(levels):
        y = 11 + 9.6 * k
        figure.text((38, y + 6.6), level, anchor="end", bold=True)
        figure.rectangle(
            (44, y),
            size=(paper_x(hours) - 44, 7.6),
            fill="gray" if hours > 200 else "hatched",
            thickness=0.8,
        )
        figure.text((paper_x(hours) + 4, y + 6.4), text, size=7.2, anchor="start")
    figure.text((38, 7), "level", size=7.2, anchor="end", italic=True)
    figure.text(
        (48, 7),
        "time allowed outside the dry bag at 30 °C, 60% humidity (log scale)",
        size=7.2,
        anchor="start",
        italic=True,
    )
    figure.text((38, 84.5), "6", anchor="end", bold=True)
    figure.text(
        (48, 84.5),
        "always bake first, then solder within the time on the label",
        size=7.2,
        anchor="start",
    )


def draw_popcorned_package(figure: Figure) -> None:
    """Cross-section of a package that steam has bulged and cracked open under the chip."""
    figure.rectangle((186, 24), size=(66, 26), fill="white")
    figure.polyline(
        [(186, 50), (190, 57), (200, 60), (238, 60), (248, 57), (252, 50)], fill="white"
    )
    figure.rectangle((203, 33), size=(32, 7), fill="gray", thickness=0.7)
    figure.rectangle((198, 40), size=(42, 4), fill="dark-gray", thickness=0.7)
    figure.polygon(
        [(200, 46.5), (212, 50.5), (226, 50.5), (238, 46.5), (226, 45.5), (212, 45.5)],
        fill="black",
        thickness=0.7,
    )
    figure.polyline([(238, 46.5), (243, 44), (247, 47), (252, 45)], thickness=1)
    figure.text((219, 14), "steam pushes the", size=7)
    figure.text((219, 21), "package apart", size=7)
    figure.text((219, 70), "gap under the chip,", size=7)
    figure.text((219, 77.5), "crack to the outside", size=7)


@picture()
def reflow_profile_and_popcorning(figure: Figure) -> None:
    """The temperature over time in the solder oven, and what trapped water does to a package."""
    axes = Axes(
        figure,
        corner=(34, 9),
        size=(138, 63),
        x_range=(0, 360),
        y_range=(0, 270),
        x_label="time [s]",
        y_label="temperature [°C]",
        x_ticks=(0, 100, 200, 300),
        y_ticks=(25, 150, 217, 260),
    )
    profile = [
        (0, 25),
        (70, 150),
        (160, 200),
        (190, 217),
        (232, 248),
        (244, 250),
        (256, 246),
        (285, 217),
        (340, 80),
        (352, 60),
    ]
    axes.polyline(profile, thickness=1.3)
    axes.horizontal_line(217, style="dashed", thickness=0.6)
    axes.horizontal_line(260, thickness=0.6)
    axes.arrow((190, 180), (285, 180), thickness=0.6, both_ends=True, head_size=3.6)
    axes.text((238, 150), "liquid:", size=6.8)
    axes.text((238, 125), "60–150 s", size=6.8)
    axes.text((100, 70), "preheat", size=6.8, anchor="start")
    draw_popcorned_package(figure)


@picture()
def solder_joint_shear(figure: Figure) -> None:
    """When hot, the board grows more than the ceramic part and shears both solder joints."""
    for left, shift, title in ((10, 0, "cold: no strain"), (140, 7, "hot: board grows more")):
        figure.rectangle((left + 12, 20), size=(88, 16), fill="gray")
        figure.text((left + 56, 31), "ceramic part, 6 ppm/K", size=7)
        figure.rectangle(
            (left - 4 + (0 if not shift else -4), 52),
            size=(120 + (0 if not shift else 8) - 0, 14),
            fill="white",
        )
        figure.text((left + 56, 62), "board, 16 ppm/K", size=7)
        for side, x in ((-1, left + 12), (1, left + 86)):
            bottom_x = x + side * shift
            joint = [(x, 36), (x + 14, 36), (bottom_x + 16, 52), (bottom_x - 2, 52)]
            figure.polygon(joint, fill="hatched")
        figure.text((left + 56, 11), title, bold=True)
    figure.arrow((196, 45), (234, 45), thickness=0.7, head_size=4)
    figure.text((212, 43), "*L*")
    figure.line((196, 38), (196, 50), thickness=0.5, style="dotted")
    figure.text((64, 47), "*h* = 0.1 mm", size=7.2)
    figure.text((131, 82), "*L* = 3.2 mm, Δα = 10 ppm/K, ΔT = 100 K:  γ = 3.2%", size=7.3)
    assert abs(3.2e-3 * 10e-6 * 100 / 0.1e-3 - 0.032) < 1e-9


@picture()
def tin_whisker_short(figure: Figure) -> None:
    """A thin tin crystal grows from one plated lead across the gap and shorts it to the next."""
    for x in (16, 76):
        figure.rectangle((x, 18), size=(30, 54), fill="light-gray")
        figure.rectangle((x - 2.5, 15.5), size=(35, 59))
        figure.text((x + 15, 48), "lead", size=7.2)
    figure.polyline([(48.5, 34), (55, 33.4), (60, 31), (66, 32), (73.5, 30)], thickness=1.3)
    figure.polyline([(48.5, 58), (54, 57), (57, 52), (56, 46)], thickness=1.1)
    figure.polyline([(73.5, 62), (68, 63), (65, 60)], thickness=1.1)
    figure.text((61, 24), "short", size=7.2, bold=True)
    figure.arrow((48.5, 84), (73.5, 84), thickness=0.6, both_ends=True, head_size=3.6)
    figure.text((61, 91), "gap", size=7.2)
    figure.text((12, 10), "tin plating, 5–10 µm", size=7.2, anchor="start")
    # resistance of a whisker, from the resistivity of tin
    resistance = 1.1e-7 * 0.5e-3 / (pi / 4 * 3e-6**2)
    assert 7 < resistance < 8.5
    figure.text((126, 22), "3 µm thick, 0.5 mm long:", size=7.3, anchor="start")
    figure.text(
        (126, 31), f"*R* = {resistance:.0f} Ω, melts at some 10 mA", size=7.3, anchor="start"
    )
    figure.text((126, 48), "helps:", size=7.3, anchor="start", bold=True)
    for k, remedy in enumerate(
        (
            "nickel layer under matte tin",
            "annealing 1 h at 150 °C after plating",
            "alloy with 3% lead, where allowed",
            "conformal coating, larger gaps",
        )
    ):
        figure.dot((129, 55.5 + 9.5 * k), radius=1.1)
        figure.text((134, 58 + 9.5 * k), remedy, size=7.2, anchor="start")


@picture()
def silver_dendrite_migration(figure: Figure) -> None:
    """In a water film, metal leaves the anode and grows back from the cathode as a tree."""
    figure.rectangle((6, 62), size=(250, 14), fill="white")
    figure.text((131, 72), "circuit board with flux residue", size=7.2)
    figure.rectangle((20, 50), size=(46, 12), fill="dark-gray")
    figure.rectangle((196, 50), size=(46, 12), fill="dark-gray")
    figure.text((43, 58.5), "anode +", bold=True)
    figure.text((219, 58.5), "cathode −", bold=True)
    water_film = [(66, 62), (66, 46), (90, 40), (131, 38), (172, 40), (196, 46), (196, 62)]
    figure.polyline(water_film, fill="light-gray", thickness=0.7, style="dashed")
    figure.text((110, 34), "thin water film", size=7.2)
    rng = random.Random(3)

    def grow_branch(x: float, y: float, angle: float, length: float, depth: float) -> None:
        """Random tree that grows to the left and forks in two at every step."""
        if depth == 0 or x < 100:
            return
        end_x, end_y = x - length * cos(angle), y - length * sin(angle) * 0.55
        end_y = max(43, min(61, end_y))  # stay inside the water film
        figure.line((x, y), (end_x, end_y), thickness=0.4 + 0.25 * depth)
        straight_angle = angle * 0.4 + rng.uniform(-0.35, 0.35)
        grow_branch(end_x, end_y, straight_angle, length * 0.82, depth - 1)
        side_angle = angle + rng.choice((-0.8, 0.8))
        grow_branch(end_x, end_y, side_angle, length * 0.62, depth - 1)

    for start_y, angle in ((52, 0.1), (58, 0.3), (60, -0.1)):
        grow_branch(196, start_y, angle, 21, 5)
    figure.arrow((72, 53), (104, 53), thickness=0.8)
    figure.text((88, 50), "Ag^+, Cu^{2+}", size=7)
    figure.text((152, 19), "metal tree grows back to the anode", size=7.2)
    figure.arrow((152, 21), (138, 46), thickness=0.6, head_size=4)
    figure.text((131, 88), "needs all three: voltage + water + ions", bold=True)


@picture()
def clearance_and_creepage(figure: Figure) -> None:
    """Clearance runs straight through air, creepage along the surface, which a slot lengthens."""
    figure.polygon(
        [(4, 52), (76, 52), (76, 72), (90, 72), (90, 52), (162, 52), (162, 82), (4, 82)],
        fill="light-gray",
    )
    figure.labeled_box((22, 34), "400 V", size=(30, 18), fill="gray", text_size=7.2)
    figure.labeled_box((114, 34), "0 V", size=(30, 18), fill="gray", text_size=7.2)
    figure.arrow((52, 40), (114, 40), both_ends=True)
    figure.text((83, 36), "clearance (air)", size=7.3)
    figure.polyline(
        [(52, 49.5), (73.5, 49.5), (73.5, 74.5), (92.5, 74.5), (92.5, 49.5), (114, 49.5)],
        thickness=1.1,
        style="dashed",
    )
    figure.text((107, 62), "creepage", size=7.3, anchor="start")
    figure.text((107, 70), "(surface)", size=7.3, anchor="start")
    figure.text((83, 91), "a slot ≥ 1 mm makes the surface path longer", size=7.2, italic=True)
    ruled_table(
        figure,
        (172, 14),
        ((46, "start"), (44, "middle")),
        [
            ["insulation", "mm per kV"],
            ["CTI ≥ 600", "5"],
            ["CTI 400–599", "7.1"],
            ["CTI 175–399", "10"],
        ],
        row_height=12.5,
    )
    figure.text((217, 74), "standard board: 10", size=7, italic=True)
