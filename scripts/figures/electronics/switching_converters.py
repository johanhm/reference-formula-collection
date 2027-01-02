"""Buck and boost converters and the losses of a switch."""

import itertools

from drawing import WIDE, Figure, Point, evenly_spaced, picture
from drawing.circuits import Circuit
from drawing.waveforms import Waveform


@picture(size=WIDE)
def buck_converter_waveforms(figure: Figure) -> None:
    """The switch node is chopped, the coil current ramps and the output ripple stays small."""
    circuit = Circuit(figure)
    input_voltage, output_voltage, output_current = 12, 5, 2
    inductance, output_capacitance, switching_frequency = 10e-6, 22e-6, 4e5
    duty_cycle = output_voltage / input_voltage
    current_ripple = (
        (input_voltage - output_voltage) * duty_cycle / (inductance * switching_frequency)
    )
    assert (
        abs(current_ripple - 0.729) < 0.001
        and abs(current_ripple / (8 * switching_frequency * output_capacitance) - 0.0104) < 0.0001
    )
    top, bottom, input_capacitor_x, switch_x, output_x = 14, 88, 40, 92, 176
    circuit.terminal((12, top), "*V*_i", label_side="below")
    circuit.wire((14, top), (switch_x, top), (switch_x, 24))
    high_side = circuit.field_effect_transistor((switch_x, 34))
    low_side = circuit.field_effect_transistor((switch_x, 68), body_diode=True)
    circuit.wire((switch_x, 46), (switch_x, 56))
    circuit.wire(low_side.source, (switch_x, bottom))
    circuit.part(
        "capacitor",
        (input_capacitor_x, top),
        (input_capacitor_x, bottom),
        "*C*_{in}",
        label_side="left",
    )
    circuit.wire((12, bottom), (232, bottom))
    circuit.wire(high_side.drain, (switch_x, top))
    middle_y = 51
    circuit.part("inductor-with-core", (switch_x, middle_y), (output_x, middle_y), "*L*")
    circuit.wire((output_x, middle_y), (230, middle_y))
    circuit.terminal((232, middle_y), "*V*_o", label_side="above")
    circuit.part("capacitor", (output_x, middle_y), (output_x, bottom), "*C*_o", label_side="left")
    circuit.part("resistor", (212, middle_y), (212, bottom), "load")
    circuit.connect(
        (switch_x, middle_y),
        (output_x, middle_y),
        (212, middle_y),
        (input_capacitor_x, top),
        (input_capacitor_x, bottom),
        (switch_x, bottom),
        (output_x, bottom),
        (212, bottom),
    )
    circuit.current(
        (switch_x + 14, middle_y), (switch_x + 30, middle_y), "*i*_L", label_offset=(0, 11)
    )
    figure.text((switch_x + 11, 40), "S1", anchor="start")
    figure.text((switch_x + 22, 84), "S2", anchor="start")
    figure.path(
        f"M{input_capacitor_x + 8} {top + 7}H62V{bottom - 7}H{input_capacitor_x + 8}Z",
        thickness=0.8,
        style="dashed",
    )
    figure.arrowhead((input_capacitor_x + 14, top + 7), (input_capacitor_x + 21, top + 7), size=4.5)
    figure.text((55, 49), "hot", size=7, italic=True)
    figure.text((55, 57), "loop", size=7, italic=True)
    circuit.ground((140, bottom))
    times = [sample / 400 * 2.4 for sample in range(401)]
    left, width = 306, 176

    def switch_on(time: float):
        return 1 if time % 1 < duty_cycle else 0

    def coil_current(time: float):
        return (
            output_current
            - current_ripple / 2
            + current_ripple
            * (
                time % 1 / duty_cycle
                if time % 1 < duty_cycle
                else (1 - time % 1) / (1 - duty_cycle)
            )
        )

    edges = sorted(
        times
        + [
            # a point just before and after every switching, for steep edges
            period + switching + shift
            for period in (0, 1, 2)
            for switching in (0, duty_cycle)
            for shift in (-1e-6, 1e-6)
            if 0 <= period + switching + shift <= 2.4
        ]
    )
    switch_wave = Waveform(
        figure, corner=(left, 6), size=(width, 18), x_range=(0, 2.4), y_range=(0, 13)
    )
    switch_wave.polyline([(time, input_voltage * switch_on(time)) for time in edges])
    figure.text((left - 5, 15), "switch", anchor="end")
    figure.text((left - 5, 23), "node", anchor="end")
    figure.line(
        (left, switch_wave.paper_y(output_voltage)),
        (switch_wave.paper_x(2.4), switch_wave.paper_y(output_voltage)),
        thickness=0.7,
        style="dashed",
    )
    figure.text(
        (switch_wave.paper_x(2.4) + 12, switch_wave.paper_y(output_voltage) + 2),
        "*V*_o = *DV*_i",
        anchor="start",
    )
    figure.text((switch_wave.paper_x(duty_cycle / 2), 14.5), "*DT*_s", size=7)
    current_wave = Waveform(
        figure, corner=(left, 36), size=(width, 30), x_range=(0, 2.4), y_range=(0, 2.6)
    )
    current_wave.polyline([(time, coil_current(time)) for time in edges])
    figure.text((left - 5, 54), "*i*_L", size=8, anchor="end")
    figure.line(
        (left, current_wave.paper_y(output_current)),
        (current_wave.paper_x(2.4), current_wave.paper_y(output_current)),
        thickness=0.7,
        style="dashed",
    )
    figure.text(
        (current_wave.paper_x(2.4) + 12, current_wave.paper_y(output_current) + 3),
        "*I*_o",
        anchor="start",
    )
    for period in (0, 1, 2):
        figure.polygon(
            [
                (current_wave.paper_x(period), current_wave.paper_y(0)),
                (current_wave.paper_x(period), current_wave.paper_y(coil_current(period))),
                (
                    current_wave.paper_x(min(period + duty_cycle, 2.4)),
                    current_wave.paper_y(coil_current(min(period + duty_cycle - 1e-9, 2.4))),
                ),
                (current_wave.paper_x(min(period + duty_cycle, 2.4)), current_wave.paper_y(0)),
            ],
            fill="gray",
            thickness=0.5,
        )
    figure.polyline(
        [(current_wave.paper_x(time), current_wave.paper_y(coil_current(time))) for time in edges],
        thickness=1.3,
    )
    figure.text((current_wave.paper_x(duty_cycle / 2), current_wave.paper_y(0.8)), "S1", size=7)
    figure.text((current_wave.paper_x(0.71), current_wave.paper_y(0.8)), "S2", size=7)
    charge, ripple, last = 0, list[Point](), edges[0]
    for time in edges:
        charge += (coil_current(time) - output_current) * (time - last)
        last = time
        ripple.append((time, charge))
    middle = (max(value for _, value in ripple) + min(value for _, value in ripple)) / 2
    ripple_wave = Waveform(
        figure, corner=(left, 78), size=(width, 22), x_range=(0, 2.4), y_range=(-0.1, 0.1)
    )
    ripple_wave.polyline([(time, value - middle) for time, value in ripple])
    figure.text((left - 5, 89), "ripple", anchor="end")
    figure.text((ripple_wave.paper_x(2.4) + 12, 92), "Δ*V*_o", anchor="start")
    figure.text((ripple_wave.paper_x(1), 109), "*T*_s")
    figure.line(
        (ripple_wave.paper_x(1), 6), (ripple_wave.paper_x(1), 101), thickness=0.5, style="dotted"
    )
    figure.line(
        (ripple_wave.paper_x(duty_cycle), 6),
        (ripple_wave.paper_x(duty_cycle), 101),
        thickness=0.5,
        style="dotted",
    )


@picture()
def boost_converter_waveforms(figure: Figure) -> None:
    """The coil charges while the switch conducts and then discharges through the diode."""
    circuit = Circuit(figure)
    top, bottom = 20, 80
    circuit.part("voltage-source", (14, top), (14, bottom), "*V*_i")
    circuit.part("inductor-with-core", (14, top), (62, top), "*L*")
    switch = circuit.field_effect_transistor((62, 56))
    circuit.wire((62, top), switch.drain)
    circuit.wire(switch.source, (62, bottom))
    circuit.part("diode", (62, top), (98, top))
    circuit.part("capacitor", (98, top), (98, bottom), "*C*", label_side="left")
    circuit.part("resistor", (118, top), (118, bottom))
    circuit.wire((98, top), (126, top))
    circuit.terminal((128, top), "*V*_o", label_side="above")
    circuit.wire((14, bottom), (118, bottom))
    circuit.connect((62, top), (98, top), (62, bottom), (98, bottom), (118, top))
    figure.text((66, 44), "S", anchor="start")
    duty_cycle = 0.6
    left, width = 172, 76
    edges = sorted(
        [sample / 200 * 2.3 for sample in range(201)]
        + [
            # a point just before and after every switching, for steep edges
            period + switching + shift
            for period in (0, 1, 2)
            for switching in (0, duty_cycle)
            for shift in (-1e-6, 1e-6)
            if 0 <= period + switching + shift <= 2.3
        ]
    )

    def coil_current(time: float):
        return (
            2
            - 0.4
            + 0.8
            * (
                time % 1 / duty_cycle
                if time % 1 < duty_cycle
                else (1 - time % 1) / (1 - duty_cycle)
            )
        )

    switch_wave = Waveform(
        figure, corner=(left, 7), size=(width, 18), x_range=(0, 2.3), y_range=(0, 1.1)
    )
    switch_wave.polyline([(time, 0 if time % 1 < duty_cycle else 1) for time in edges])
    figure.text((left - 4, 15), "switch", size=7, anchor="end")
    figure.text((left - 4, 23), "voltage", size=7, anchor="end")
    figure.text((switch_wave.paper_x(0.3), switch_wave.paper_y(0.35)), "*DT*", size=7)
    current_wave = Waveform(
        figure,
        corner=(left, 34),
        size=(width, 21),
        x_range=(0, 2.3),
        y_range=(0, 2.6),
        label="*i*_L",
    )
    current_wave.polyline([(time, coil_current(time)) for time in edges])
    diode_wave = Waveform(
        figure,
        corner=(left, 64),
        size=(width, 21),
        x_range=(0, 2.3),
        y_range=(0, 2.6),
        label="*i*_D",
    )
    diode_wave.polyline(
        [(time, 0 if time % 1 < duty_cycle else coil_current(time)) for time in edges]
    )


@picture()
def hard_switching_loss(figure: Figure) -> None:
    """Voltage and current overlap in each edge, and the gray power pulses are the loss."""
    energy_loss = 0.5 * 12 * 10 * 40e-9 * 4e5
    assert abs(energy_loss - 0.96) < 0.001
    left, width = 34, 136
    corners = [  # time, voltage, current
        (0, 1, 0),
        (1, 1, 0),
        (1.35, 1, 1),
        (1.7, 0, 1),
        (3.3, 0, 1),
        (3.65, 1, 1),
        (4, 1, 0),
        (5, 1, 0),
    ]
    switch_wave = Waveform(
        figure, corner=(left, 8), size=(width, 34), x_range=(0, 5), y_range=(0, 1.15)
    )
    switch_wave.polyline([(time, voltage) for time, voltage, _ in corners])
    figure.polyline(
        [
            (switch_wave.paper_x(time), switch_wave.paper_y(current * 0.8))
            for time, _, current in corners
        ],
        thickness=1.2,
        style="dashed",
    )
    figure.text((switch_wave.paper_x(0.45), 9), "*v*_{DS}")
    figure.text((switch_wave.paper_x(2.5), 14.5), "*i*_D")

    def value_at(time: float, column: int):
        return next(
            (
                left_end[column]
                + (right_end[column] - left_end[column])
                * (time - left_end[0])
                / (right_end[0] - left_end[0])
                for left_end, right_end in itertools.pairwise(corners)
                if left_end[0] <= time <= right_end[0]
            )
        )

    power = [(time, value_at(time, 1) * value_at(time, 2)) for time in evenly_spaced(0, 5, 300)]
    power_wave = Waveform(
        figure, corner=(left, 52), size=(width, 30), x_range=(0, 5), y_range=(0, 1.15)
    )
    power_wave.polyline(power)
    figure.polyline(
        [(power_wave.paper_x(time), power_wave.paper_y(loss)) for time, loss in power],
        fill="gray",
        thickness=1.2,
    )
    figure.line(
        (power_wave.paper_x(1.7), power_wave.paper_y(0.07)),
        (power_wave.paper_x(3.3), power_wave.paper_y(0.07)),
        thickness=1.2,
    )
    figure.text((left - 4, 70), "loss", anchor="end")
    figure.text((power_wave.paper_x(1.35), 91), "turn-on", size=7)
    figure.text((power_wave.paper_x(3.65), 91), "turn-off", size=7)
    figure.text((power_wave.paper_x(2.5), 77), "*I*^2*R*_{on}", size=7)
    figure.text((186, 24), "12 V, 10 A, 400 kHz,", anchor="start")
    figure.text((186, 34), "20 ns + 20 ns:", anchor="start")
    figure.text((186, 46), "1 W switching loss", anchor="start", bold=True)
    figure.text((186, 66), "5 mΩ, half the time on:", anchor="start")
    figure.text((186, 78), "0.25 W conduction", anchor="start", bold=True)
    assert abs(100 * 0.5 * 0.005 - 0.25) < 1e-12
