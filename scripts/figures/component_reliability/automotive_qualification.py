"""Automotive qualification: standards, temperature grades, tests, planning and risk analysis."""

from drawing import WIDE, Figure, Fill, picture
from drawing.tables import ruled_table


@picture(size=WIDE)
def qualification_standards_table(figure: Figure) -> None:
    """A table that names, for each kind of part, its qualification document and full title."""
    stress_test = "Failure Mechanism Based Stress Test Qualification for"
    automotive = "in Automotive Applications"
    rows = [
        ["document", "full title", "covers"],
        [
            "AEC-Q100",
            f"{stress_test} Integrated Circuits {automotive}",
            "microcontrollers, drivers, memory",
        ],
        [
            "AEC-Q101",
            f"{stress_test} Discrete Semiconductors {automotive}",
            "MOSFETs, IGBTs, diodes, transistors",
        ],
        [
            "AEC-Q102",
            f"{stress_test} Discrete Optoelectronic Semiconductors {automotive}",
            "LEDs, laser diodes, photodiodes",
        ],
        [
            "AEC-Q104",
            f"{stress_test} Multichip Modules (MCM) {automotive}",
            "several chips in one package",
        ],
        [
            "AEC-Q200",
            "Stress Test Qualification for Passive Components",
            "resistors, capacitors, inductors, crystals",
        ],
        [
            "ECPE AQG 324",
            "Qualification of Power Modules for Use in Power Electronics Converter Units in Motor Vehicles",
            "inverter and charger power modules",
        ],
        [
            "ISO 26262-1",
            "Road vehicles — Functional safety — Part 1: Vocabulary",
            "safety levels, see 46B",
        ],
        [
            "IATF 16949",
            "Quality management system requirements for automotive production and relevant service parts organizations",
            "the quality system of every supplier",
        ],
    ]
    ruled_table(
        figure,
        (0, 0),
        ((56, "start"), (356, "start"), (127, "start")),
        rows,
        row_height=12.2,
        text_size=6.8,
        bold_first_column=True,
    )


@picture()
def temperature_grade_ranges(figure: Figure) -> None:
    """Bars of the four grades: all start at -40 °C and differ in the highest ambient temperature."""

    def paper_x(celsius: float) -> float:
        return 62 + (celsius + 40) * 0.62

    grades = (
        ("grade 0", 150, "next to engine, brakes"),
        ("grade 1", 125, "engine compartment"),
        ("grade 2", 105, "hot cabin places"),
        ("grade 3", 85, "passenger cabin"),
    )
    for k, (grade, highest, place) in enumerate(grades):
        y = 4 + 17.5 * k
        figure.text((56, y + 9), grade, anchor="end", bold=True)
        figure.rectangle((paper_x(-40), y), size=(paper_x(highest) - paper_x(-40), 13), fill="gray")
        figure.text(((paper_x(-40) + paper_x(highest)) / 2, y + 9), place, size=7.2)
        figure.text((paper_x(highest) + 4, y + 9), f"{highest} °C", anchor="start")
    figure.line((paper_x(-40), 0), (paper_x(-40), 75), thickness=0.8)
    figure.line((paper_x(-40), 75), (paper_x(165), 75), thickness=0.8)
    for celsius in (-40, 0, 25, 85, 125, 150):
        figure.line((paper_x(celsius), 75), (paper_x(celsius), 77), thickness=0.6)
        figure.text((paper_x(celsius), 84), f"{celsius}".replace("-", "−"), size=7)
    figure.text((paper_x(55), 91.5), "ambient temperature [°C]", size=7.3)


@picture()
def key_stress_test_table(figure: Figure) -> None:
    """A table of the main stress tests with their conditions and numbers of lots and parts."""
    ruled_table(
        figure,
        (0, 0),
        ((92, "start"), (106, "start"), (64, "start")),
        [
            ["test (grade 1)", "conditions", "lots × parts"],
            ["operating life", "125 °C, 1000 h, biased", "3 × 77"],
            ["temperature cycling", "−55 to 150 °C, 1000 ×", "3 × 77"],
            ["moisture with bias", "85 °C, 85%, 1000 h", "3 × 77"],
            ["hot storage", "150 °C, 1000 h", "1 × 45"],
            ["ESD: body, device", "2 kV, 500 V", "3 per level"],
            ["latch-up", "±100 mA, overvoltage", "1 × 6"],
        ],
        row_height=13.3,
    )
    # the card's claim: 231 parts without failure show fewer than 1% bad at 90% confidence
    assert abs(1 - 0.1 ** (1 / 231) - 0.00992) < 1e-4


@picture()
def proof_levels_to_vehicle(figure: Figure) -> None:
    """A pyramid from chip to vehicle: qualification of the part covers only the two lowest levels."""
    levels: tuple[tuple[str, str, Fill], ...] = (
        ("vehicle", "real roads, all systems", "white"),
        ("control unit", "load, climate, EMC tests", "white"),
        ("circuit board", "solder joints, margins", "white"),
        ("part number", "stress tests, 3 lots", "gray"),
        ("chip and package family", "may be shared (similarity)", "dark-gray"),
    )
    for k, (level, proof, fill) in enumerate(levels):
        y = 2 + 18 * k
        width = 60 + 21 * k
        figure.polygon(
            [
                (82 - width / 2 + 8, y),
                (82 + width / 2 - 8, y),
                (82 + width / 2 + 2, y + 16),
                (82 - width / 2 - 2, y + 16),
            ],
            fill=fill,
        )
        figure.text((82, y + 10.5), level, size=7.3)
        figure.text((166, y + 10.5), proof, size=7.3, anchor="start")


@picture()
def launch_phases_and_gates(figure: Figure) -> None:
    """Five overlapping planning phases as bars, with the gates that close them as diamonds."""
    figure.line((206, 54), (206, 69), thickness=0.5, style="dotted")
    # (name, left edge, width)
    phases: tuple[tuple[str, float, float, Fill], ...] = (
        ("1 plan and define", 4, 66, "white"),
        ("2 product design", 38, 82, "light-gray"),
        ("3 process design", 78, 84, "light-gray"),
        ("4 validate product, process", 110, 96, "gray"),
        ("5 launch, feedback, improvement", 152, 106, "white"),
    )
    for k, (phase, x, width, fill) in enumerate(phases):
        y = 5 + 13 * k
        figure.rectangle((x, y), size=(width, 10.5), fill=fill, thickness=0.8)
        figure.text((x + width / 2, y + 7.6), phase, size=6.8)
    # (x, y where its dotted line starts, name in two lines)
    for x, line_top, gate in (
        (38, 31, "concept\napproved"),
        (110, 57, "design\nfrozen"),
        (206, 69, "PPAP and\nstart of production"),
    ):
        figure.line((x, line_top), (x, 69), thickness=0.5, style="dotted")
        figure.polygon([(x, 69), (x + 3.5, 73), (x, 77), (x - 3.5, 73)], fill="black", thickness=0)
        figure.text((x, 84.5), gate.split("\n")[0], size=6.8)
        figure.text((x, 91.5), gate.split("\n")[1], size=6.8)


@picture()
def fmea_chain_and_priority(figure: Figure) -> None:
    """Cause, failure mode and effect, and two risks with the same RPN but different priority."""
    chain = (
        ("cause", "board bends\nat assembly"),
        ("failure mode", "ceramic capacitor\ncracks: short circuit"),
        ("effect", "supply fails,\ndanger of fire"),
    )
    for k, (heading, example) in enumerate(chain):
        x = 2 + 90 * k
        figure.labeled_box((x, 12), example, size=(78, 24), text_size=7.2)
        figure.text((x + 39, 9), heading, bold=True)
        if k < 2:
            figure.arrow((x + 78, 24), (x + 90, 24))
    figure.text((41, 46), "prevent: layout, soft\nterminations", size=6.9, italic=True)
    figure.text((131, 46), "detect: electrical test\nafter depaneling", size=6.9, italic=True)
    figure.text((221, 46), "limit: two in series,\nfuse", size=6.9, italic=True)
    ruled_table(
        figure,
        (6, 60),
        (
            (88, "start"),
            (18, "middle"),
            (18, "middle"),
            (18, "middle"),
            (36, "middle"),
            (72, "start"),
        ),
        [
            ["example", "S", "O", "D", "RPN", "priority"],
            ["short circuit, rare", "10", "2", "5", "100", "act first"],
            ["scratch, frequent", "2", "10", "5", "100", "low"],
        ],
        row_height=10.5,
    )


@picture()
def validation_plan_table(figure: Figure) -> None:
    """A test plan with results, where a failed line leads to analysis, decision and retest."""
    ruled_table(
        figure,
        (0, 2),
        ((62, "start"), (74, "start"), (28, "middle"), (64, "start"), (34, "middle")),
        [
            ["requirement", "test method", "parts", "limit", "result"],
            ["supply 9 to 16 V", "−40, 23, 85 °C", "6", "output ±2%", "pass"],
            ["life 15 years", "1000 h at 125 °C", "77", "no failure", "pass"],
            ["emissions", "conducted, 1 m", "1", "class 5 limit", "+3 dB"],
            ["shock, vibration", "8 h per axis", "3", "no break > 1 µs", "open"],
        ],
        row_height=14,
    )
    figure.arrow_along([(255, 53), (260, 53), (260, 80), (200, 80)], thickness=0.8)
    figure.text(
        (196, 82.5), "deviation: analyze, decide, retest", size=7.3, anchor="end", italic=True
    )
