"""Power devices: ratings and derating, safe operating area, switching and heat."""

import itertools
from collections.abc import Sequence
from math import exp, pi, sin, sqrt

from drawing import WIDE, Axes, Figure, Point, picture


@picture()
def switch_off_voltage_overshoot(figure: Figure) -> None:
    """At turn-off the switch voltage rings above the supply and must stay below 80% of rating."""
    axes = Axes(
        figure,
        x_range=(0, 200),
        y_range=(0, 700),
        x_label="time [ns]",
        y_label="V_{DS} [V]",
        x_ticks=(0, 50, 100, 150, 200),
        y_ticks=(0, 200, 400, 650),
    )

    def drain_voltage(ns: float) -> float:
        if ns < 30:
            return 0
        if ns < 50:
            return 400 * (ns - 30) / 20
        if ns > 57:  # after the first peak the ringing dies out
            decay = exp(-(ns - 57) / 40)
            return 400 + 60 * decay * sin(2 * pi * (ns - 50) / 28) / sin(2 * pi * 7 / 28)
        return 400 + 60 * sin(2 * pi * (ns - 50) / 28)

    axes.curve(drain_voltage, steps=400)
    axes.horizontal_line(650, thickness=1.1)
    axes.horizontal_line(520, style="dashed", thickness=0.8)
    axes.horizontal_line(400, style="dotted", thickness=0.5)
    axes.text((4, 590), "rating 650 V", anchor="start")
    axes.text((4, 465), "80%: 520 V", anchor="start")
    axes.arrow((150, 500), (63, 466), thickness=0.6)
    axes.text((152, 462), "overshoot 60 V", anchor="start", white_background=True)
    axes.text((110, 200), "supply 400 V, 20 nH, 3 A/ns", anchor="start")


@picture()
def derating_limits(figure: Figure) -> None:
    """Each kind of part may use only a certain share of its rating, here as bars from 50 to 85%."""
    limits = (
        ("tantalum capacitor (MnO_2), voltage", 50),
        ("ceramic capacitor class II, voltage", 60),
        ("chip resistor, power", 60),
        ("diode, reverse voltage", 75),
        ("MOSFET, V_{DS} and V_{GS}", 80),
        ("aluminum electrolytic, voltage", 85),
    )
    for k, (part, percent) in enumerate(limits):
        y = 4 + 13 * k
        figure.text((130, y + 8), part, size=7.3, anchor="end")
        figure.rectangle((136, y), size=(100, 10), fill="white", thickness=0.5)
        # the bar is 100 units long, so one unit is one percent
        figure.rectangle((136, y), size=(percent, 10), fill="gray", thickness=0.8)
        figure.text((136 + percent - 3, y + 7.6), f"{percent}%", size=7, anchor="end")
    figure.text((136, 90), "0", size=7)
    figure.text((258, 90), "100% of the rating", size=7, anchor="end")


@picture()
def safe_operating_area(figure: Figure) -> None:
    """Five limits bound the allowed voltage and current, and short pulses allow more than DC."""
    axes = Axes(
        figure,
        x_range=(0.1, 200),
        y_range=(0.3, 1000),
        x_label="V_{DS} [V]",
        y_label="I_D [A]",
        x_ticks={0.1: "0.1", 1: "1", 10: "10", 100: "100"},
        y_ticks={1: "1", 10: "10", 100: "100", 1000: "1000"},
        x_logarithmic=True,
        y_logarithmic=True,
    )
    on_resistance, max_current, max_voltage = 0.010, 400, 100
    temperature_rise, thermal_resistance = 125, 0.5
    # thermal impedance of each pulse length as a share of the steady value
    impedance_shares = {"DC": 1.0, "10 ms": 0.55, "1 ms": 0.18, "0.1 ms": 0.055}
    for label, share in impedance_shares.items():
        power = temperature_rise / (thermal_resistance * share)
        corner_voltage = max(power / max_current, sqrt(power * on_resistance))
        corner_current = min(max_current, power / corner_voltage)
        corner = (corner_voltage, corner_current)
        if label != "DC":
            points = [corner, (max_voltage, power / max_voltage)]
        else:  # hot spots bend the DC line down above 20 V
            end_current = power / 20 * (20 / max_voltage) ** 2
            points = [corner, (20, power / 20), (max_voltage, end_current)]
        figure.polyline(
            [(axes.paper_x(volts), axes.paper_y(amperes)) for volts, amperes in points],
            thickness=1.4 if label == "DC" else 0.9,
            style="solid" if label == "DC" else "dashed",
        )
        axes.text((max_voltage * 1.08, points[-1][1] * 0.86), label, size=6.8, anchor="start")
    shortest_pulse_power = 125 / thermal_resistance / 0.055
    figure.polyline(
        [
            (axes.paper_x(0.1), axes.paper_y(10)),
            (axes.paper_x(max_current * on_resistance), axes.paper_y(max_current)),
            (axes.paper_x(shortest_pulse_power / max_current), axes.paper_y(max_current)),
        ],
        thickness=1.4,
    )
    axes.line((max_voltage, 0.3), (max_voltage, shortest_pulse_power / max_voltage), thickness=1.4)
    axes.text((0.13, 90), "1 on-resistance", size=7, anchor="start")
    axes.text((3.8, 540), "2 current", size=7, anchor="end")
    axes.text((1.7, 1.9), "4 hot spots bend\nthe DC line down", size=7, anchor="start")
    axes.text((24, 160), "3 heating", size=7, anchor="start", white_background=True)
    axes.text((80, 0.36), "5 voltage", size=7, anchor="end")


def draw_avalanche_circuit(figure: Figure) -> None:
    """Inductor above a MOSFET that is switched off, drawn to the right of the graph."""
    figure.coil((212, 8), (212, 30), turns=4, amplitude=4)
    figure.line((212, 4), (212, 8))
    figure.text((221, 22), "*L* = 1 mH", size=7.2, anchor="start")
    figure.line((212, 30), (212, 44))
    # MOSFET: gate plate, three channel pieces, drain and source leads, substrate arrow
    figure.line((200, 44), (200, 60), thickness=1.4)
    figure.line((204, 44), (204, 48), thickness=1.4)
    figure.line((204, 50), (204, 54), thickness=1.4)
    figure.line((204, 56), (204, 60), thickness=1.4)
    figure.line((204, 46), (212, 46))
    figure.line((212, 44), (212, 46))
    figure.line((204, 58), (212, 58))
    figure.line((212, 52), (212, 70))
    figure.arrow((212, 52), (204, 52), thickness=0.8, head_size=3.6)
    figure.line((192, 58), (200, 58))
    figure.line((206, 70), (218, 70), thickness=1.2)
    figure.line((209, 72.5), (215, 72.5), thickness=1)
    figure.text((221, 54), "*E* = 73 mJ", size=7.2, anchor="start")
    figure.text((221, 64), "10 A off", size=7.2, anchor="start")


@picture()
def avalanche_at_inductive_turn_off(figure: Figure) -> None:
    """After turn-off the voltage stays at breakdown until the inductor current has fallen to zero."""
    inductance, current, breakdown, supply = 1e-3, 10, 45, 14
    avalanche_time = inductance * current / (breakdown - supply)
    energy = 0.5 * inductance * current**2 * breakdown / (breakdown - supply)
    assert abs(energy - 0.0726) < 1e-3 and abs(avalanche_time * 1e3 - 0.323) < 0.01
    axes = Axes(
        figure,
        corner=(34, 9),
        size=(150, 63),
        x_range=(0, 0.8),
        y_range=(0, 50),
        x_label="time [ms]",
        y_label="V, A",
        x_ticks=(0, 0.2, 0.4, 0.6, 0.8),
        y_ticks=(0, 10, 14, 45),
    )
    end = 0.2 + avalanche_time * 1e3  # switched off at 0.2 ms
    axes.polyline(
        [(0, 0), (0.2, 0), (0.2, breakdown), (end, breakdown), (end, supply), (0.8, supply)],
        thickness=1.3,
    )
    axes.fill_area([(0.2, current), (end, 0)])
    axes.polyline([(0, 6), (0.2, current), (end, 0), (0.8, 0)], thickness=1.3, style="dashed")
    axes.text((0.27, 36), "V_{DS} = V_{BR}", anchor="start")
    axes.text((0.6, 18), "V_{DD}", anchor="start")
    axes.text((0.56, 4.5), "current (dashed)", size=7, anchor="start")
    draw_avalanche_circuit(figure)


def interpolate(points: Sequence[Point], t: float) -> float:
    """Value at t of the straight pieces through the (t, value) points."""
    return next(
        (
            p[1] + (q[1] - p[1]) * (t - p[0]) / (q[0] - p[0])
            for p, q in itertools.pairwise(points)
            if p[0] <= t <= q[0]
        ),
        points[-1][1],
    )


@picture(size=WIDE)
def hard_switching_waveforms(figure: Figure) -> None:
    """While voltage and current overlap at turn-on and turn-off, the switch loses energy."""
    # each event: left edge, title, gate voltage, drain voltage, drain current and time marks
    events = (
        (
            60,
            "turn-on",
            [(0, 0), (40, 0.33), (62, 0.5), (72, 0.5), (112, 0.5), (150, 1), (200, 1)],
            [(0, 1), (40, 1), (62, 0.9), (72, 0.88), (112, 0.06), (200, 0.03)],
            [(0, 0), (40, 0), (62, 1), (72, 1.45), (80, 1), (200, 1)],
            (40, 62, 72, 112),
        ),
        (
            318,
            "turn-off",
            [(0, 1), (30, 0.52), (80, 0.5), (106, 0.3), (140, 0.06), (200, 0)],
            [
                (0, 0.03),
                (30, 0.06),
                (80, 1),
                (90, 1.25),
                (106, 1.02),
                (112, 0.97),
                (120, 1),
                (200, 1),
            ],
            [(0, 1), (30, 1), (80, 0.98), (106, 0), (200, 0)],
            (30, 80, 106),
        ),
    )
    for left, title, gate, voltage, current, marks in events:
        figure.text((left + 100, 8), title, size=8, bold=True)
        for mark in marks:
            figure.line((left + mark, 12), (left + mark, 104), thickness=0.35, style="dotted")
        for baseline in (36, 72, 106):
            figure.line((left, baseline), (left + 204, baseline), thickness=0.6)
        figure.polyline([(left + t, 36 - 20 * v) for t, v in gate], thickness=1.3)
        figure.polyline([(left + t, 72 - 20 * v) for t, v in voltage], thickness=1.3)
        figure.polyline(
            [(left + t, 72 - 20 * v) for t, v in current], thickness=1.2, style="dashed"
        )
        loss = [
            (left + t, 106 - 19 * interpolate(voltage, t) * interpolate(current, t))
            for t in range(201)
        ]
        figure.polygon([(left, 106), *loss, (left + 200, 106)], fill="gray")
    for label, y in (
        ("gate voltage", 28),
        ("V_{DS} solid", 58),
        ("I_D dashed", 67),
        ("loss V · I", 96),
    ):
        figure.text((54, y), label, size=7.2, anchor="end")
    figure.text((152, 23), "Miller plateau", size=7.2, white_background=True)
    figure.text((214, 47), "peak from Q_{rr}", size=7.2, anchor="start", white_background=True)
    figure.arrow((212, 45), (134, 43.5), thickness=0.6, head_size=4)
    figure.text((182, 91), "E_{on}", size=8, anchor="start")
    figure.text((436, 91), "E_{off}", size=8, anchor="start")
    figure.text((452, 46.5), "overshoot", size=7.2, anchor="start", white_background=True)
    figure.arrow((450, 45), (411, 47), thickness=0.6, head_size=4)
    figure.text((376, 21), "plateau", size=7.2, white_background=True)


@picture()
def transient_thermal_impedance(figure: Figure) -> None:
    """Short pulses heat the junction far less than steady power, shown for three duty cycles."""
    # Foster network: (thermal resistance in K/W, time constant in s)
    foster_terms = ((0.05, 5e-5), (0.15, 1e-3), (0.2, 1e-2), (0.1, 1e-1))

    def single_pulse(seconds: float) -> float:
        return sum(
            resistance * (1 - exp(-seconds / time_constant))
            for resistance, time_constant in foster_terms
        )

    axes = Axes(
        figure,
        x_range=(1e-5, 1),
        y_range=(0.005, 1),
        x_label="pulse length [s]",
        y_label="Z_{θJC} [K/W]",
        y_ticks={0.01: "0.01", 0.1: "0.1", 1: "1"},
        x_logarithmic=True,
        y_logarithmic=True,
    )
    axes.curve(single_pulse)
    # repeated pulses: duty * steady resistance + (1 - duty) * single pulse
    axes.curve(lambda t: 0.1 * 0.5 + 0.9 * single_pulse(t), style="dashed")
    axes.curve(lambda t: 0.5 * 0.5 + 0.5 * single_pulse(t), style="dotted")
    axes.dots([(1e-3, single_pulse(1e-3))], radius=2.2)
    axes.text((1.35e-5, 0.36), "D = 0.5 (dotted)", anchor="start")
    axes.text((1.35e-5, 0.13), "D = 0.1 (dashed)", anchor="start")
    axes.text((2.2e-4, 0.013), "single pulse", anchor="start")
    axes.text((1.4e-3, 0.075), f"1 ms: {single_pulse(0.001):.2f} K/W", anchor="start")
    axes.text((0.9, 0.62), "steady R_θ = 0.5", anchor="end")


@picture()
def power_derating_curve(figure: Figure) -> None:
    """Thermal resistances in series from junction to air, and the power that falls as air warms."""
    for node, y in (("junction", 12), ("case", 34), ("heat sink", 56), ("air", 78)):
        figure.dot((24, y))
        figure.text((31, y + 2.6), node, size=7.2, anchor="start")
    for y, label in ((12, "R_{θJC}  0.5"), (34, "R_{θCS}  0.3"), (56, "R_{θSA}  1.7")):
        figure.rectangle((20.5, y + 5), size=(7, 12), fill="white")
        figure.line((24, y), (24, y + 5))
        figure.line((24, y + 17), (24, y + 22))
        figure.text((66, y + 14), label, size=7.2, anchor="start")
    figure.arrow((5, 12), (20, 12), thickness=1)
    figure.text((10, 8), "*P*")
    figure.text((66, 88), "in K/W", size=7, anchor="start", italic=True)
    axes = Axes(
        figure,
        corner=(144, 9),
        size=(108, 63),
        x_range=(0, 175),
        y_range=(0, 80),
        x_label="air temperature [°C]",
        y_label="P_{max} [W]",
        x_ticks=(0, 50, 100, 150),
        y_ticks=(0, 25, 50, 75),
    )
    axes.polyline([(0, 50), (25, 50), (50, 40), (100, 20), (150, 0)], thickness=1.3)
    axes.dots([(85, 26)], radius=2.2)
    axes.text((90, 31), "26 W at 85 °C", size=7, anchor="start")
    axes.text((20, 58), "50 W", size=7, anchor="start")
    assert abs((150 - 85) / 2.5 - 26) < 1e-9
