"""CMOS logic: power, logic levels and delay."""

from functools import partial
from math import exp, log

from drawing import Axes, Figure, LineStyle, evenly_spaced, picture
from drawing.circuits import Circuit


@picture()
def cmos_power_versus_clock(figure: Figure) -> None:
    """The load is charged and discharged each cycle; power rises with clock and voltage squared."""
    circuit = Circuit(figure)
    upper = circuit.field_effect_transistor((60, 26), channel="p", flip_top_bottom=True)
    lower = circuit.field_effect_transistor((60, 62))
    circuit.terminal((60, 6), "*V*_{DD}", label_side="right")
    circuit.wire((60, 8), upper.source)
    circuit.wire(upper.drain, lower.drain)
    circuit.wire(lower.source, (60, 80))
    circuit.ground((60, 80))
    circuit.wire(upper.gate, (32, upper.gate[1]), (32, lower.gate[1]), lower.gate)
    circuit.wire((18, 44), (32, 44))
    circuit.terminal((16, 44), "in", label_side="below")
    circuit.connect((32, 44), (60, 44))
    circuit.wire((60, 44), (92, 44))
    circuit.part("capacitor", (92, 44), (92, 80), "*C*_L")
    circuit.ground((92, 80))
    figure.curved_arrow(
        (70, 18), (86, 40), bent_towards=(84, 22), thickness=0.7, style="dashed", head_size=4
    )
    figure.text((82, 20), "charge", size=7, anchor="start", italic=True)
    figure.curved_arrow(
        (86, 50), (70, 72), bent_towards=(84, 62), thickness=0.7, style="dashed", head_size=4
    )

    def dynamic_power(supply: float, clock_mhz: float):
        return 0.15 * 20e-12 * supply * supply * clock_mhz * 1e6 * 1e3

    assert abs(dynamic_power(5, 100) - 7.5) < 1e-9 and abs(dynamic_power(3.3, 100) - 3.27) < 0.01
    axes = Axes(
        figure,
        corner=(166, 9),
        size=(86, 63),
        x_range=(0, 200),
        y_range=(0, 15),
        x_label="clock frequency [MHz]",
        y_label="power [mW]",
        x_ticks=[0, 100, 200],
        y_ticks=[0, 5, 10, 15],
    )
    supplies: tuple[tuple[float, LineStyle, float, float], ...] = (
        (5, "solid", 116, 11.2),
        (3.3, "dashed", 178, 7.6),
        (1.8, "dotted", 178, 2.7),
    )
    for supply, style, x, y in supplies:
        axes.curve(partial(dynamic_power, supply), style=style)
        axes.text((x, y), f"{supply} V", size=7.5, anchor="end")


@picture()
def inverter_transfer_curve_and_noise_margins(figure: Figure) -> None:
    """The inverter switches sharply at mid supply, and the level bars show both noise margins."""
    supply, threshold = 3.3, 0.7

    def drain_current(gate: float, drain: float):
        overdrive = gate - threshold
        if overdrive <= 0:
            return 0
        if drain < overdrive:
            return overdrive * drain - drain * drain / 2
        return overdrive * overdrive / 2

    def output_voltage(input_voltage: float):
        low, high = 0, supply
        for _ in range(40):
            middle = (low + high) / 2
            low, high = (
                (low, middle)
                if drain_current(input_voltage, middle) * (1 + 0.02 * middle)
                > drain_current(supply - input_voltage, supply - middle)
                * (1 + 0.02 * (supply - middle))
                else (middle, high)
            )
        return low

    axes = Axes(
        figure,
        corner=(35, 9),
        size=(66, 63),
        x_range=(0, 3.3),
        y_range=(0, 3.3),
        x_label="input [V]",
        y_label="output [V]",
        x_ticks=[0, 1, 2, 3],
        y_ticks=[0, 1, 2, 3],
    )
    axes.polyline([(volts, output_voltage(volts)) for volts in evenly_spaced(0, 3.3, 400)])
    axes.polyline([(0, 0), (3.3, 3.3)], thickness=0.6, style="dotted")
    driver_x, receiver_x, bar_width, zero_y, volt_height = 134, 200, 40, 84, 22

    def level_y(volts: float) -> float:
        return zero_y - volt_height * volts

    figure.rectangle((driver_x, level_y(3.3)), size=(bar_width, volt_height * 0.9), fill="gray")
    figure.rectangle((driver_x, level_y(0.4)), size=(bar_width, volt_height * 0.4), fill="gray")
    figure.rectangle((receiver_x, level_y(3.3)), size=(bar_width, volt_height * 1.3), fill="gray")
    figure.rectangle((receiver_x, level_y(0.8)), size=(bar_width, volt_height * 0.8), fill="gray")
    figure.rectangle((driver_x, level_y(3.3)), size=(bar_width, volt_height * 3.3))
    figure.rectangle((receiver_x, level_y(3.3)), size=(bar_width, volt_height * 3.3))
    figure.text((driver_x + 20, 8), "driver output")
    figure.text((receiver_x + 20, 8), "receiver input")
    figure.text((driver_x + 20, level_y(2.85) + 2.5), "high")
    figure.text((receiver_x + 20, level_y(2.65) + 2.5), "high")
    figure.text((driver_x + 20, level_y(0.2) + 2.5), "low", size=7)
    figure.text((receiver_x + 20, level_y(0.4) + 2.5), "low")
    figure.text((receiver_x + 20, level_y(1.4) + 2.5), "undefined", size=7, italic=True)
    for driver_level, receiver_level, driver_label, receiver_label in (
        (2.4, 2.0, "*V*_{OH} 2.4", "*V*_{IH} 2.0"),
        (0.4, 0.8, "*V*_{OL} 0.4", "*V*_{IL} 0.8"),
    ):
        figure.line(
            (driver_x + bar_width, level_y(driver_level)),
            (receiver_x - 2, level_y(driver_level)),
            thickness=0.6,
            style="dashed",
        )
        figure.line(
            (driver_x + bar_width + 2, level_y(receiver_level)),
            (receiver_x, level_y(receiver_level)),
            thickness=0.6,
            style="dashed",
        )
        figure.text(
            (driver_x - 3, level_y(driver_level) + 2.5),
            driver_label.split()[0],
            size=7,
            anchor="end",
        )
        figure.text(
            (receiver_x + bar_width + 3, level_y(receiver_level) + 2.5),
            receiver_label.split()[0],
            size=7,
            anchor="start",
        )
        figure.arrow(
            (188, level_y(driver_level)),
            (188, level_y(receiver_level)),
            thickness=0.7,
            both_ends=True,
            head_size=3,
        )
    figure.text((187, level_y(2.75)), "*NM*_H", size=7)
    figure.text((187, level_y(0.95)), "*NM*_L", size=7)


@picture()
def capacitive_load_delay(figure: Figure) -> None:
    """Twice the load capacitance takes twice as long to reach half the supply voltage."""
    circuit = Circuit(figure)
    circuit.part("voltage-source", (16, 24), (16, 72), "*V*_{DD}")
    circuit.part("switch", (16, 24), (46, 24))
    circuit.part("resistor", (46, 24), (84, 24), "*R*_{on} = 100 Ω")
    circuit.part("capacitor", (84, 24), (84, 72), "*C*_L")
    circuit.wire((16, 72), (84, 72))
    figure.text((50, 87), "output stage as a resistor", size=7, italic=True)
    axes = Axes(
        figure,
        corner=(158, 9),
        size=(94, 63),
        x_range=(0, 12),
        y_range=(0, 1),
        x_label="time [ns]",
        y_label="output/*V*_{DD}",
        x_ticks=[0, 4, 8, 12],
        y_ticks=[0, 0.5, 1],
    )

    def charging(tau: float, time: float) -> float:
        return 1 - exp(-time / tau)

    loads: tuple[tuple[float, LineStyle], ...] = ((2, "solid"), (4, "dashed"))
    for tau, style in loads:
        axes.curve(partial(charging, tau), style=style)
        axes.dots([(tau * log(2), 0.5)])
    axes.horizontal_line(0.5, style="dotted")
    axes.text((11.8, 0.3), "20 pF: *t*_{pd} = 1.4 ns", size=7, anchor="end")
    axes.text((11.8, 0.12), "40 pF: *t*_{pd} = 2.8 ns", size=7, anchor="end")
    assert abs(2 * log(2) - 1.386) < 0.001 and abs(log(9) - 2.197) < 0.001
