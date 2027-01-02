"""Vehicle power circuits: reverse polarity, inductive loads, H-bridge, gate drive and ground."""

import itertools
from math import exp, log, pi, sqrt

from drawing import WIDE, Axes, Figure, LineStyle, Point, picture
from drawing.circuits import Circuit
from drawing.differential_equations import runge_kutta
from drawing.waveforms import Waveform


@picture(size=WIDE)
def reverse_polarity_protection_circuits(figure: Figure) -> None:
    """A series diode, a P-channel FET and a controlled N-channel FET block a swapped battery."""
    circuit = Circuit(figure)
    y = 34

    def battery_and_load(left: float, name: str, loss: str) -> None:
        circuit.terminal((left + 8, y), "battery", label_side="above", label_size=7)
        figure.labeled_box((left + 128, y - 12), "ECU", size=(30, 40))
        circuit.wire((left + 143, y + 28), (left + 143, 78))
        circuit.ground((left + 143, 78))
        figure.text((left + 74, 98), name, bold=True)
        figure.text((left + 74, 108), loss)

    battery_and_load(4, "Schottky diode", "10 A × 0.5 V = 5 W")
    circuit.wire((14, y), (60, y))
    circuit.part("schottky-diode", (60, y), (90, y))
    circuit.wire((90, y), (132, y))
    battery_and_load(186, "P-channel MOSFET, high side", "(10 A)² × 5 mΩ = 0.5 W")
    transistor = circuit.field_effect_transistor(
        (250, y), channel="p", rotation=-90, body_diode=True
    )
    circuit.wire((196, y), (transistor.drain[0], y))
    circuit.wire((transistor.source[0], y), (314, y))
    gate_x, gate_y = transistor.gate
    circuit.wire((gate_x, gate_y), (gate_x, 60))
    circuit.part("resistor", (gate_x, 60), (gate_x, 82))
    figure.text((gate_x - 8, 73), "100 kΩ", size=7, anchor="end")
    circuit.ground((gate_x, 82))
    circuit.part("zener-diode", (gate_x, 58), (296, 58), "12 V", label_side="below", label_gap=8)
    circuit.wire((296, 58), (296, y))
    circuit.connect((gate_x, 58), (296, y))
    figure.text((transistor.drain[0] - 3, y - 4), "D", size=7)
    figure.text((transistor.source[0] + 4, y - 4), "S", size=7)
    battery_and_load(368, "ideal-diode controller", "N-channel: small and low loss")
    transistor = circuit.field_effect_transistor(
        (432, y), rotation=90, flip_left_right=True, body_diode=True
    )
    source_x, drain_x = transistor.source[0], transistor.drain[0]
    assert source_x < drain_x
    circuit.wire((378, y), (source_x, y))
    circuit.wire((drain_x, y), (496, y))
    gate_x, gate_y = transistor.gate
    figure.labeled_box((gate_x - 14, 62), "controller", size=(40, 18), text_size=7)
    circuit.wire((gate_x, gate_y), (gate_x, 62))
    circuit.wire((source_x - 6, y), (source_x - 6, 71), (gate_x - 14, 71))
    circuit.wire((drain_x + 14, y), (drain_x + 14, 71), (gate_x + 26, 71))
    circuit.connect((source_x - 6, y), (drain_x + 14, y))
    figure.text((source_x - 1, y - 4), "S", size=7, anchor="end")
    figure.text((drain_x + 2, y - 4), "D", size=7, anchor="start")


@picture()
def inductive_load_switch_off(figure: Figure) -> None:
    """A freewheeling diode lets the coil current die slowly, a 40 V clamp much faster."""
    circuit = Circuit(figure)
    inductance, resistance, battery = 0.1, 60, 12
    initial_current = battery / resistance
    tau = inductance / resistance
    clamp_time = tau * log(1 + initial_current * resistance / (40 - battery))
    diode_time = tau * log(1 + initial_current * resistance / 0.7)
    assert (
        abs(clamp_time - 0.594e-3) < 1e-6
        and abs(diode_time - 4.83e-3) < 1e-5
        and (abs(0.5 * inductance * initial_current**2 - 2e-3) < 1e-12)
    )
    for x, with_clamp in ((26, False), (90, True)):
        circuit.terminal((x, 8))
        circuit.wire((x, 10), (x, 14))
        circuit.part(
            "inductor-with-core",
            (x, 14),
            (x, 48),
            "relay" if not with_clamp else "",
            label_side="left",
            label_gap=8,
        )
        circuit.field_effect_transistor((x, 64))
        circuit.wire((x, 48), (x, 52))
        circuit.wire((x, 76), (x, 80))
        circuit.ground((x, 80))
        if not with_clamp:
            circuit.wire((x, 12), (x + 22, 12), (x + 22, 20))
            circuit.part("diode", (x + 22, 48), (x + 22, 20))
            circuit.wire((x + 22, 48), (x + 22, 50), (x, 50))
            circuit.connect((x, 12), (x, 50))
        else:
            circuit.wire((x, 50), (x + 20, 50), (x + 20, 52))
            circuit.part("zener-diode", (x + 20, 78), (x + 20, 52), "40 V", label_gap=8)
            circuit.wire((x + 20, 78), (x, 78))
            circuit.connect((x, 50), (x, 78))
    figure.text((33, 7), "12 V", size=7, anchor="start")
    figure.text((97, 7), "12 V", size=7, anchor="start")
    axes = Axes(
        figure,
        corner=(172, 9),
        size=(80, 63),
        x_range=(-1, 6),
        y_range=(0, 0.25),
        x_label="time [ms]",
        y_label="coil current [A]",
        x_ticks=[0, 2, 4, 6],
        y_ticks=[0, 0.1, 0.2],
    )

    def coil_current(time: float, reverse_voltage: float):
        return (
            initial_current
            if time < 0
            else max(
                0,
                (initial_current + reverse_voltage / resistance) * exp(-time * 1e-3 / tau)
                - reverse_voltage / resistance,
            )
        )

    axes.curve(lambda time: coil_current(time, 0.7), style="dashed", steps=400)
    axes.curve(lambda time: coil_current(time, 28), steps=400)
    axes.text((1.9, 0.1), "diode: slow", size=7.5, anchor="start")
    axes.text((0.7, 0.2), "40 V clamp:\n0.6 ms", size=7, anchor="start")


@picture()
def h_bridge_motor_states(figure: Figure) -> None:
    """Four switches around the motor, and which pairs drive, brake or short the supply."""
    circuit = Circuit(figure)
    left, right = 40, 112
    circuit.wire((left, 10), (right, 10))
    circuit.wire((left, 82), (right, 82))
    circuit.terminal((76, 8))
    circuit.wire((76, 10), (76, 10))
    circuit.ground((76, 82))
    figure.text((82, 7), "*V*_{bat}", size=7, anchor="start")
    for x, mirrored, upper_name, lower_name in (
        (left, False, "S1", "S2"),
        (right, True, "S3", "S4"),
    ):
        circuit.field_effect_transistor((x, 26), flip_left_right=mirrored)
        circuit.field_effect_transistor((x, 66), flip_left_right=mirrored)
        circuit.wire((x, 10), (x, 14))
        circuit.wire((x, 38), (x, 54))
        circuit.wire((x, 78), (x, 82))
        circuit.connect((x, 46))
        side = -1 if not mirrored else 1
        figure.text((x + 14 * side, 18), upper_name, anchor="end" if not mirrored else "start")
        figure.text((x + 14 * side, 58), lower_name, anchor="end" if not mirrored else "start")
    circuit.part("motor", (left, 46), (right, 46))
    for line, row in enumerate(
        (
            ("on", "motor"),
            ("S1, S4", "forward"),
            ("S3, S2", "reverse"),
            ("S2, S4", "brake"),
            ("none", "coast"),
            ("S1, S2", "short circuit!"),
        )
    ):
        for x, cell in zip((162, 218), row):
            figure.text((x, 14 + 12.4 * line), cell, bold=line in (0, 5))
    figure.line((144, 17), (252, 17), thickness=0.6)
    figure.text((198, 90), "dead time prevents the last line", size=7, italic=True)


@picture()
def gate_drive_loop_and_bootstrap(figure: Figure) -> None:
    """A gate resistor damps the ringing of the gate loop, and a capacitor feeds the driver."""
    circuit = Circuit(figure)
    figure.rectangle((8, 22), size=(34, 48), fill="light-gray")
    figure.text((25, 42), "driver")
    figure.text((25, 51), "IC")
    transistor = circuit.field_effect_transistor((104, 34))
    circuit.wire(transistor.drain, (104, 10))
    circuit.terminal((104, 8), "*V*_{bat}", label_side="right")
    gate_y = transistor.gate[1]
    circuit.wire((42, gate_y), (48, gate_y))
    circuit.part("resistor", (48, gate_y), (transistor.gate[0], gate_y), "*R*_g")
    circuit.wire(transistor.source, (104, 62))
    circuit.wire((42, 62), (128, 62))
    circuit.terminal((130, 62))
    figure.text((126, 74), "switch node", size=7)
    circuit.connect((104, 62))
    figure.text((74, 55), "gate loop: *L*", size=7, italic=True)
    circuit.part("capacitor", (25, 82), (74, 82))
    circuit.wire((25, 70), (25, 82))
    circuit.wire((74, 82), (88, 82), (88, 62))
    circuit.connect((88, 62))
    figure.text((55, 77), "*C*_{boot}", anchor="start")
    loop_inductance, gate_capacitance = 10e-9, 2e-9
    critical_resistance = 2 * sqrt(loop_inductance / gate_capacitance)
    assert abs(critical_resistance - 4.47) < 0.01 and abs(50e-9 / 0.2 - 250e-9) < 1e-15

    def step_response(resistance: float):
        return runge_kutta(
            lambda time, state: [
                state[1] / gate_capacitance,
                (12 - state[0] - resistance * state[1]) / loop_inductance,
            ],
            [0, 0],
            end_time=100e-9,
            steps=800,
        )

    axes = Axes(
        figure,
        corner=(180, 9),
        size=(72, 63),
        x_range=(0, 100),
        y_range=(0, 22),
        x_label="time [ns]",
        y_label="gate voltage [V]",
        x_ticks=[0, 50, 100],
        y_ticks=[0, 12, 20],
    )
    gate_resistors: tuple[tuple[float, LineStyle], ...] = ((1.0, "dashed"), (4.47, "solid"))
    for resistance, style in gate_resistors:
        axes.polyline(
            [(time * 1e9, state[0]) for time, state in step_response(resistance)], style=style
        )
    axes.text((38, 17.6), "1 Ω", size=7.5, anchor="start")
    axes.text((98, 5), "4.5 Ω: clean", size=7.5, anchor="end")


@picture()
def switch_node_ringing_snubber(figure: Figure) -> None:
    """The switch node rings after an edge, and an RC snubber damps it."""
    circuit = Circuit(figure)
    inductance, capacitance, snubber_resistance, snubber_capacitance = (
        5e-9,
        0.5e-9,
        sqrt(5e-9 / 0.5e-9),
        1.5e-9,
    )
    ring_frequency = 1 / (2 * pi * sqrt(inductance * capacitance))
    assert (
        abs(ring_frequency - 100.7e6) < 1e5
        and abs(snubber_resistance - 3.16) < 0.01
        and (abs(snubber_capacitance * 144 * 4e5 - 0.0864) < 1e-6)
    )
    circuit.terminal((10, 24), "*V*_{bat}", label_side="above")
    circuit.part("switch", (12, 24), (36, 24), "S1", label_gap=10)
    circuit.part("inductor", (36, 24), (76, 24), "*L*_p")
    circuit.wire((76, 24), (120, 24))
    circuit.part("capacitor", (82, 24), (82, 74), "*C*_p", label_side="left")
    circuit.ground((82, 74))
    circuit.part("resistor", (114, 24), (114, 48), "*R*_{sn}")
    circuit.part("capacitor", (114, 48), (114, 74), "*C*_{sn}")
    circuit.ground((114, 74))
    circuit.connect((82, 24), (114, 24))
    circuit.wire((120, 24), (128, 24))
    circuit.terminal((130, 24))
    figure.text((131, 14), "node", size=7)
    undamped = runge_kutta(
        lambda time, state: [
            state[1] / capacitance,
            (12 - state[0] - 0.35 * state[1]) / inductance,
        ],
        [0, 0],
        end_time=60e-9,
        steps=1500,
    )
    damped = runge_kutta(
        lambda time, state: [
            (state[1] - (state[0] - state[2]) / snubber_resistance) / capacitance,
            (12 - state[0] - 0.35 * state[1]) / inductance,
            (state[0] - state[2]) / snubber_resistance / snubber_capacitance,
        ],
        [0, 0, 0],
        end_time=60e-9,
        steps=1500,
    )
    axes = Axes(
        figure,
        corner=(180, 9),
        size=(72, 63),
        x_range=(0, 60),
        y_range=(0, 25),
        x_label="time [ns]",
        y_label="node voltage [V]",
        x_ticks=[0, 20, 40, 60],
        y_ticks=[0, 12, 24],
    )
    axes.polyline(
        [(time * 1e9, state[0]) for time, state in undamped], thickness=0.8, style="dashed"
    )
    axes.polyline([(time * 1e9, state[0]) for time, state in damped], thickness=1.4)
    axes.text((58, 21.5), "dashed: no snubber", size=7, anchor="end")
    assert max(state[0] for _, state in damped) < 18 < max(state[0] for _, state in undamped)


@picture()
def control_unit_switch_input(figure: Figure) -> None:
    """An RC filter turns a bouncing contact signal into one clean edge."""
    circuit = Circuit(figure)
    signal_y = 32
    circuit.terminal((56, 6), "12 V", label_side="right")
    circuit.part("resistor", (56, 8), (56, signal_y), "1.2 kΩ", label_gap=6)
    circuit.part("switch", (16, signal_y + 6), (16, 72))
    circuit.wire((16, signal_y + 6), (16, signal_y), (56, signal_y))
    circuit.ground((16, 72))
    figure.text((26, 60), "contact", size=7, anchor="start", italic=True)
    circuit.wire((56, signal_y), (66, signal_y))
    circuit.part("resistor", (66, signal_y), (98, signal_y), "10 kΩ", label_side="below")
    circuit.part("capacitor", (98, signal_y), (98, 72), "100 nF", label_side="left", label_gap=8)
    circuit.ground((98, 72))
    circuit.wire((98, signal_y), (122, signal_y))
    circuit.part("diode", (114, signal_y), (114, 10))
    circuit.terminal((114, 8), "5 V", label_side="right")
    circuit.driver((130, signal_y), size=7)
    circuit.wire((137.7, signal_y), (142, signal_y))
    circuit.connect((56, signal_y), (98, signal_y), (114, signal_y))
    figure.line((51, 14), (51, 84), thickness=0.7, style="dotted")
    figure.text((47, 90), "harness", size=7, anchor="end")
    figure.text((55, 90), "ECU", size=7, anchor="start")
    bounce = [
        (0, 1),
        (1, 1),
        (1, 0),
        (1.25, 0),
        (1.25, 1),
        (1.45, 1),
        (1.45, 0),
        (1.6, 0),
        (1.6, 1),
        (1.75, 1),
        (1.75, 0),
        (6, 0),
    ]

    def level(time: float):
        return next(
            (
                value
                for (start, value), (end, _) in reversed(list(itertools.pairwise(bounce)))
                if start <= time and start != end
            )
        )

    voltage, filtered = 1.0, list[Point]()
    for step in range(6000):
        time = step * 1e-3
        voltage += (level(time) - voltage) * 1e-3 / 1.0
        filtered.append((time, voltage))
    contact_wave = Waveform(
        figure, corner=(176, 10), size=(72, 26), x_range=(0, 6), y_range=(0, 1.15)
    )
    contact_wave.polyline(bounce)
    figure.text((172, 26), "contact", size=7, anchor="end")
    filtered_wave = Waveform(
        figure, corner=(176, 48), size=(72, 28), x_range=(0, 6), y_range=(0, 1.15)
    )
    filtered_wave.polyline(filtered)
    figure.text((172, 60), "after", size=7, anchor="end")
    figure.text((172, 68), "1 ms RC", size=7, anchor="end")
    figure.text((212, 90), "bounce is filtered out", size=7, italic=True)


@picture()
def shared_ground_versus_star_point(figure: Figure) -> None:
    """Load current in a shared ground wire shifts the sensor signal; a star point avoids it."""
    circuit = Circuit(figure)
    figure.labeled_box((6, 14), "sensor", size=(34, 18))
    figure.labeled_box((88, 14), "ECU", size=(34, 18))
    circuit.wire((40, 20), (88, 20))
    figure.text((64, 16), "signal", size=7)
    circuit.wire((23, 32), (23, 62))
    circuit.wire((105, 32), (105, 62))
    circuit.part("resistor", (23, 62), (105, 62), "5 mΩ wire", label_side="below", label_gap=6)
    circuit.wire((105, 62), (116, 62), (116, 74))
    circuit.ground((116, 74))
    circuit.wire((12, 62), (23, 62))
    figure.arrow((4, 62), (17, 62), thickness=1.6)
    figure.text((4, 52), "20 A", anchor="start")
    circuit.connect((23, 62), (105, 62), (116, 62))
    figure.text((64, 87), "wrong: shared ground, 0.1 V error", size=7, italic=True)
    assert abs(20 * 0.005 - 0.1) < 1e-12
    sensor_x = 140
    figure.labeled_box((sensor_x, 14), "sensor", size=(34, 18))
    receiver = circuit.amplifier((224, 23), inverting_on_top=False, scale=0.8)
    circuit.wire((sensor_x + 34, receiver.noninverting[1]), receiver.noninverting)
    circuit.wire((sensor_x + 34, receiver.inverting[1]), receiver.inverting)
    circuit.wire(receiver.output, (244, 23))
    figure.text((194, 14), "signal pair", size=7)
    circuit.wire((sensor_x + 17, 32), (sensor_x + 17, 46), (238, 46), (238, 74))
    circuit.ground((238, 74))
    figure.text((196, 43), "own ground wire", size=7)
    figure.arrow((146, 62), (170, 62), thickness=1.6)
    circuit.wire((168, 62), (238, 62), thickness=1.6)
    figure.text((158, 57), "20 A")
    circuit.connect((238, 62))
    figure.text((196, 87), "right: join grounds at one point", size=7, italic=True)
