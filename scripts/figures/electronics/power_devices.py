"""Power devices and protection: Zener, TVS, Schottky, IGBT, SiC, GaN, gate charge and SOA."""

from functools import partial
from math import exp, log

from drawing import Anchor, Axes, Figure, LineStyle, evenly_spaced, picture
from drawing.circuits import Circuit
from drawing.waveforms import Waveform

BOLTZMANN, ELEMENTARY_CHARGE = 1.380649e-23, 1.602176634e-19
THERMAL_VOLTAGE = BOLTZMANN * 300 / ELEMENTARY_CHARGE  # at 300 K


@picture()
def zener_reference_load_range(figure: Figure) -> None:
    """A series resistor and Zener diode hold 5.1 V while the Zener current varies widely."""
    circuit = Circuit(figure)
    zener_voltage, resistance = 5.1, 390
    highest_current = (16 - zener_voltage) / resistance
    lowest_current = (9 - zener_voltage) / resistance
    assert (
        abs(lowest_current - 0.010) < 1e-6
        and abs(highest_current - 0.02795) < 1e-4
        and (abs(highest_current * zener_voltage - 0.1425) < 0.001)
        and (abs(highest_current * highest_current * resistance - 0.305) < 0.001)
    )
    circuit.terminal((14, 22), "9–16 V", label_side="above")
    circuit.part("resistor", (16, 22), (62, 22), "390 Ω")
    circuit.wire((62, 22), (116, 22))
    circuit.part("zener-diode", (62, 72), (62, 22), "5.1 V", label_gap=9)
    circuit.part("resistor", (104, 22), (104, 72), "load\n5 mA")
    circuit.ground((62, 72))
    circuit.ground((104, 72))
    circuit.terminal((118, 22), "*V*_Z", label_side="above")
    circuit.connect((62, 22), (104, 22))
    circuit.current((62, 27), (62, 37), "*I*_Z", label_offset=(-5, 3), label_anchor="end")
    axes = Axes(
        figure,
        corner=(182, 9),
        size=(70, 63),
        x_range=(0, 6),
        y_range=(0, 30),
        x_label="reverse voltage [V]",
        y_label="*I*_Z [mA]",
        x_ticks=[0, 2, 4, 6],
        y_ticks=[0, 10, 20, 30],
    )

    def zener_current(voltage: float):
        return 1e3 * max(0, (voltage - 5.0) / 10) + 0.02 * exp(1.15 * voltage) * 0.3

    axes.curve(zener_current, steps=300)
    axes.text((4.7, 23), "used range:\n5 to 28 mA", size=7, anchor="end")
    axes.horizontal_line(5, style="dotted", from_x=3.3, to_x=5.4)
    axes.horizontal_line(28, style="dotted", from_x=3.3, to_x=5.6)


@picture()
def tvs_clamping_curve(figure: Figure) -> None:
    """The suppressor stays off at battery voltage and clamps a pulse at 38.9 V."""
    circuit = Circuit(figure)
    circuit.terminal((10, 22), "*V*_{bat}", label_side="above")
    circuit.part("fuse", (12, 22), (44, 22))
    circuit.wire((44, 22), (82, 22))
    circuit.part("suppressor-diode", (56, 22), (56, 70))
    circuit.ground((56, 70))
    figure.labeled_box((82, 14), "ECU", size=(32, 30))
    circuit.wire((98, 44), (98, 70))
    circuit.ground((98, 70))
    circuit.connect((56, 22))
    assert abs(600 / 38.9 - 15.4) < 0.03
    axes = Axes(
        figure,
        corner=(156, 9),
        size=(96, 63),
        x_range=(0, 45),
        y_range=(0, 18),
        x_label="voltage [V]",
        y_label="current [A]",
        x_ticks=[0, 10, 20, 30, 40],
        y_ticks=[0, 5, 10, 15],
    )
    axes.polyline([(0, 0), (26.7, 0), (28, 0.2), (38.9, 15.4), (40.3, 17.4)])
    axes.vertical_line(24, style="dashed")
    axes.dots([(38.9, 15.4)])
    axes.text((23, 8), "stand-off\n*V*_{RWM} = 24", size=7, anchor="end")
    axes.text((37.4, 15.8), "*V*_C = 38.9", size=7, anchor="end")
    axes.text((33.5, 1.2), "*V*_{BR} ≈ 28", size=7, anchor="start")


@picture()
def schottky_and_pn_diode_recovery(figure: Figure) -> None:
    """The Schottky diode drops less voltage and has no reverse recovery current at turn-off."""

    def forward_voltage(current: float, saturation: float, ideality: float, resistance: float):
        return ideality * THERMAL_VOLTAGE * log(current / saturation + 1) + current * resistance

    axes = Axes(
        figure,
        corner=(34, 9),
        size=(88, 63),
        x_range=(0, 1.2),
        y_range=(0, 10),
        x_label="forward voltage [V]",
        y_label="current [A]",
        x_ticks=[0, 0.4, 0.8, 1.2],
        y_ticks=[0, 5, 10],
    )
    diodes: tuple[tuple[float, float, float, LineStyle], ...] = (
        (2e-5, 1.05, 0.012, "solid"),
        (3e-10, 1.6, 0.012, "dashed"),
    )
    for saturation, ideality, resistance, style in diodes:
        axes.polyline(
            [
                (forward_voltage(current, saturation, ideality, resistance), current)
                for current in evenly_spaced(0, 10, 200)
            ],
            style=style,
        )
    axes.text((0.47, 6.6), "Schottky", size=7.5, anchor="start")
    axes.text((0.9, 3), "pn", size=7.5, anchor="end")
    recovery = Waveform(
        figure, corner=(160, 12), size=(90, 58), x_range=(0, 10), y_range=(-0.9, 1.2)
    )
    recovery.polyline([(0, 1), (3, 1), (5.4, -0.75), (6.2, -0.1), (7, 0), (10, 0)], style="dashed")
    figure.polygon(
        [
            (recovery.paper_x(4.37), recovery.paper_y(0)),
            (recovery.paper_x(5.4), recovery.paper_y(-0.75)),
            (recovery.paper_x(6.2), recovery.paper_y(-0.1)),
            (recovery.paper_x(7), recovery.paper_y(0)),
        ],
        fill="gray",
        thickness=0,
    )
    figure.polyline(
        [
            (recovery.paper_x(time), recovery.paper_y(value))
            for time, value in ((0, 1), (3, 1), (5.4, -0.75), (6.2, -0.1), (7, 0), (10, 0))
        ],
        thickness=1.2,
        style="dashed",
    )
    figure.polyline(
        [
            (recovery.paper_x(time), recovery.paper_y(value))
            for time, value in ((0, 1.0), (3, 1.0), (4.37, 0), (4.6, -0.12), (4.8, 0), (10, 0))
        ],
        thickness=1.2,
    )
    figure.arrow(
        (recovery.paper_x(0), recovery.paper_y(0)),
        (recovery.paper_x(10) + 6, recovery.paper_y(0)),
        thickness=0.6,
        head_size=4,
    )
    figure.text((recovery.paper_x(6.3), recovery.paper_y(-0.62)), "*Q*_{rr}", anchor="start")
    figure.text((recovery.paper_x(5.0), recovery.paper_y(0.55)), "turn-off current", anchor="start")
    figure.text((157, 16), "*i*", anchor="end")
    figure.text((206, 86), "recovery only in the pn diode", size=7, italic=True)


@picture()
def igbt_versus_mosfet_losses(figure: Figure) -> None:
    """The IGBT drops less voltage at high current but keeps conducting a tail at turn-off."""
    axes = Axes(
        figure,
        corner=(34, 9),
        size=(104, 63),
        x_range=(0, 50),
        y_range=(0, 3),
        x_label="current [A]",
        y_label="voltage drop [V]",
        x_ticks=[0, 25, 50],
        y_ticks=[0, 1, 2, 3],
    )
    axes.curve(
        lambda current: 1.0 + 0.02 * current if current > 0.3 else 1.0 * (current / 0.3) ** 0.2
    )
    axes.curve(lambda current: 0.06 * current, style="dashed")
    axes.dots([(25, 1.5)])
    axes.text((33, 1.15), "IGBT", size=7.5, anchor="start")
    axes.text((36, 2.55), "MOSFET 60 mΩ", size=7.5, anchor="end")
    assert abs(1 + 0.02 * 25 - 0.06 * 25) < 1e-12
    turn_off = Waveform(figure, corner=(178, 12), size=(70, 54), x_range=(0, 10), y_range=(0, 1.15))
    turn_off.polyline([(0, 0), (2.6, 0), (3.6, 1), (10, 1)], style="dotted")
    tail = [(0, 0.85), (3.5, 0.85), (4.1, 0.28)] + [
        (4.1 + time, 0.28 * exp(-time / 1.6)) for time in evenly_spaced(0, 5.9, 40)
    ]
    figure.polygon(
        [(turn_off.paper_x(4.1), turn_off.paper_y(0))]
        + [(turn_off.paper_x(time), turn_off.paper_y(value)) for time, value in tail[2:]]
        + [(turn_off.paper_x(10), turn_off.paper_y(0))],
        fill="gray",
        thickness=0,
    )
    figure.polyline(
        [(turn_off.paper_x(time), turn_off.paper_y(value)) for time, value in tail], thickness=1.2
    )
    figure.text((turn_off.paper_x(7), turn_off.paper_y(0.42)), "tail current")
    figure.text((turn_off.paper_x(1.2), turn_off.paper_y(0.93)), "*i*_C")
    figure.text((turn_off.paper_x(6), turn_off.paper_y(1) - 4), "*v*_{CE}")
    figure.text((213, 80), "turn-off", italic=True)


@picture()
def drift_layer_resistance_limit(figure: Figure) -> None:
    """SiC and GaN block the same voltage with far less on-resistance than silicon."""

    def least_resistance(
        blocking_voltage: float, permittivity: float, mobility: float, critical_field: float
    ):
        return (
            4
            * blocking_voltage
            * blocking_voltage
            / (permittivity * 8.854e-14 * mobility * (critical_field * 1e6) ** 3)
            * 1e3
        )

    axes = Axes(
        figure,
        corner=(40, 9),
        size=(110, 63),
        x_range=(100, 1e4),
        y_range=(1e-3, 1e5),
        x_label="blocking voltage [V]",
        x_ticks={100: "100", 1e3: "1 k", 1e4: "10 k"},
        y_ticks={1e-3: "10^{−3}", 0.1: "0.1", 10: "10", 1e3: "10^3", 1e5: "10^5"},
        x_logarithmic=True,
        y_logarithmic=True,
    )
    figure.text((14, 40.5), "*R*_{on}*A* [mΩ·cm²]", rotation=-90)
    materials: tuple[tuple[tuple[float, float, float], LineStyle], ...] = (
        ((11.7, 1350, 0.3), "solid"),
        ((9.7, 950, 2.8), "dashed"),
        ((9.0, 1200, 3.3), "dotted"),
    )
    for (permittivity, mobility, critical_field), style in materials:
        axes.curve(
            partial(
                least_resistance,
                permittivity=permittivity,
                mobility=mobility,
                critical_field=critical_field,
            ),
            style=style,
        )
    axes.text((500, 900), "Si", size=7.5, anchor="end")
    axes.text((1000, 0.012), "SiC, GaN", size=7.5, anchor="start")
    assert (
        90 < least_resistance(1000, 11.7, 1350, 0.3) < 120
        and 400
        < least_resistance(1000, 11.7, 1350, 0.3) / least_resistance(1000, 9.7, 950, 2.8)
        < 520
    )
    anchors: tuple[Anchor, ...] = ("start", "middle", "middle", "middle")
    for line, row in enumerate(
        (
            ("", "Si", "4H-SiC", "GaN"),
            ("gap [eV]", "1.1", "3.3", "3.4"),
            ("*E*_c [MV/cm]", "0.3", "2.8", "3.3"),
            ("*λ* [W/(m·K)]", "150", "370", "≈ 200"),
        )
    ):
        for x, cell, anchor in zip((160, 212, 231, 253), row, anchors):
            figure.text((x, 22 + 15 * line), cell, size=6.6, anchor=anchor)
    figure.line((160, 26.5), (260, 26.5), thickness=0.6)


@picture()
def gan_transistor_and_output_energy(figure: Figure) -> None:
    """A thin electron channel near the surface, and the energy stored in the output capacitance."""
    circuit = Circuit(figure)
    figure.rectangle((8, 38), size=(112, 10), fill="gray")
    figure.rectangle((8, 48), size=(112, 18), fill="light-gray")
    figure.rectangle((8, 66), size=(112, 16), fill="white")
    figure.text((64, 45.6), "AlGaN", size=7)
    figure.text((64, 61), "GaN")
    figure.text((64, 77), "silicon substrate")
    figure.line((8, 49.6), (120, 49.6), thickness=1.6, style="dashed")
    for x, width, contact in ((12, 16, "S"), (40, 14, "G"), (100, 16, "D")):
        figure.rectangle(
            (x, 28 if contact != "G" else 30),
            size=(width, 20 if contact != "G" else 8),
            fill="dark-gray",
        )
        circuit.wire((x + width / 2, 28 if contact != "G" else 30), (x + width / 2, 18))
        figure.text((x + width / 2, 14), contact, size=8)
    figure.text((64, 91), "dashed: channel of free electrons", size=7, italic=True)

    def output_capacitance_pf(voltage: float):
        return 450 / (1 + voltage / 25) ** 0.9 + 55

    def stored_energy_uj(drain_voltage: float):
        return (
            sum(
                voltage * output_capacitance_pf(voltage)
                for voltage in [(step + 0.5) * drain_voltage / 400 for step in range(400)]
            )
            * drain_voltage
            / 400
            * 1e-12
            * 1e6
        )

    axes = Axes(
        figure,
        corner=(166, 9),
        size=(86, 63),
        x_range=(0, 400),
        y_range=(0, 12),
        x_label="drain voltage [V]",
        y_label="energy [µJ]",
        x_ticks=[0, 200, 400],
        y_ticks=[0, 5, 10],
    )
    axes.curve(stored_energy_uj, steps=60)
    axes.text((210, 5.6), "*E*_{oss}", size=7.5, anchor="end")
    assert abs(5e-9 * 5 * 1e6 - 0.025) < 1e-12


@picture()
def gate_charge_miller_plateau(figure: Figure) -> None:
    """The gate voltage stalls on a plateau while the drain voltage falls."""
    circuit = Circuit(figure)
    transistor = circuit.field_effect_transistor((92, 48))
    figure.labeled_box((6, transistor.gate[1] - 8), "driver", size=(24, 16), text_size=7)
    circuit.part(
        "resistor", (30, transistor.gate[1]), (66, transistor.gate[1]), "*R*_g", label_side="below"
    )
    circuit.wire((66, transistor.gate[1]), transistor.gate)
    circuit.wire(transistor.drain, (92, 12))
    circuit.wire(transistor.source, (92, 78))
    circuit.ground((92, 78))
    circuit.wire((66, transistor.gate[1]), (66, 26))
    circuit.part("capacitor", (66, 26), (92, 26), "*C*_{GD}")
    circuit.wire((66, transistor.gate[1]), (66, 70))
    circuit.part("capacitor", (66, 70), (92, 70), "*C*_{GS}", label_side="below")
    circuit.connect((66, transistor.gate[1]), (92, 26), (92, 70))
    figure.text((98, 14), "D")
    figure.arrow((38, 44), (56, 44), thickness=0.7, head_size=4)
    figure.text((47, 40), "*I*_g")
    left, width = 134, 114
    gate_voltage = [(0, 0), (2, 2), (3, 4), (5.5, 4), (9, 12), (10, 12)]
    gate_wave = Waveform(
        figure, corner=(left, 8), size=(width, 40), x_range=(0, 10), y_range=(0, 13)
    )
    gate_wave.polyline(gate_voltage)
    figure.text((left - 4, 30), "*v*_{GS}", anchor="end")
    figure.text((gate_wave.paper_x(4.25), gate_wave.paper_y(4) - 4), "plateau", size=7)
    figure.line(
        (gate_wave.paper_x(3), 8), (gate_wave.paper_x(3), 86), thickness=0.5, style="dotted"
    )
    figure.line(
        (gate_wave.paper_x(5.5), 8), (gate_wave.paper_x(5.5), 86), thickness=0.5, style="dotted"
    )
    figure.line(
        (gate_wave.paper_x(2), 28), (gate_wave.paper_x(2), 86), thickness=0.5, style="dotted"
    )
    drain_wave = Waveform(
        figure, corner=(left, 56), size=(width, 28), x_range=(0, 10), y_range=(0, 1.15)
    )
    drain_wave.polyline([(0, 1), (3, 1), (5.5, 0.05), (10, 0.03)])
    figure.polyline(
        [
            (drain_wave.paper_x(time), drain_wave.paper_y(value))
            for time, value in ((0, 0), (2, 0), (3, 0.75), (10, 0.75))
        ],
        thickness=1.2,
        style="dashed",
    )
    figure.text((left - 4, 66), "*v*_{DS}", anchor="end")
    figure.text((drain_wave.paper_x(8), drain_wave.paper_y(0.75) - 3), "*i*_D")
    figure.text((drain_wave.paper_x(4.25), 91.5), "*Q*_{GD}")
    assert (12 - 4) / 8 == 1 and 10e-9 / 1 == 10e-9


@picture()
def safe_operating_area_limits(figure: Figure) -> None:
    """On-resistance, peak current, power per pulse length and voltage fence in the safe area."""
    axes = Axes(
        figure,
        x_range=(0.1, 200),
        y_range=(0.1, 500),
        x_label="drain–source voltage [V]",
        y_label="current [A]",
        x_ticks=[0.1, 1, 10, 100],
        y_ticks=[0.1, 1, 10, 100],
        x_logarithmic=True,
        y_logarithmic=True,
    )
    on_resistance, peak_current, peak_voltage = 0.01, 200, 100

    def current_limit(power: float, voltage: float) -> float:
        return min(voltage / on_resistance, peak_current, power / voltage)

    pulses: tuple[tuple[float, LineStyle], ...] = (
        (200, "solid"),
        (750, "dashed"),
        (2500, "dotted"),
    )
    for power, style in pulses:
        current = partial(current_limit, power)
        axes.polyline(
            [
                (voltage, current(voltage))
                for voltage in [0.1 * 1000 ** (step / 300) for step in range(301)]
            ]
            + [(peak_voltage, 0.1)],
            thickness=1.3,
            style=style,
        )
    axes.text((0.55, 25), "limit by *R*_{DS(on)}", size=7.5, anchor="start")
    axes.text((2.2, 280), "peak current", size=7.5, anchor="start")
    axes.text((21, 4.2), "DC: 200 W", size=7.5, anchor="end")
    axes.text((108, 1.2), "max.\n*V*_{DS}", size=7, anchor="start")
    axes.text((44, 125), "100 µs", size=7.5, anchor="start")
    axes.text((20, 11.5), "1 ms", size=7, anchor="start")
    assert abs(150 / 0.75 - 200) < 1e-9 and abs(150 / 0.2 - 750) < 1e-9
