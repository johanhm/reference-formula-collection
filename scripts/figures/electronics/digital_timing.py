"""Digital timing: setup and hold, timing budget, metastability and hysteresis."""

import random
from math import cos, exp, pi

from drawing import WIDE, Axes, Figure, Fill, picture
from drawing.circuits import Circuit


@picture()
def flip_flop_setup_and_hold(figure: Figure) -> None:
    """Data must stay unchanged in the gray window around the clock edge; Q follows later."""
    circuit = Circuit(figure)
    figure.rectangle((12, 22), size=(38, 42), fill="white")
    figure.text((18, 36), "D", size=8, anchor="start")
    figure.text((44, 36), "Q", size=8, anchor="end")
    figure.polyline([(12, 50), (19, 54), (12, 58)])
    circuit.wire((2, 33), (12, 33))
    circuit.wire((2, 54), (12, 54))
    circuit.wire((50, 33), (60, 33))
    figure.text((31, 78), "D flip-flop")
    left, edge_x = 92, 166
    figure.rectangle((edge_x - 26, 34), size=(26, 22), fill="gray", thickness=0)
    figure.rectangle((edge_x, 34), size=(14, 22), fill="dark-gray", thickness=0)
    figure.text((left - 5, 21), "CLK", anchor="end")
    figure.text((left - 5, 47), "D", anchor="end")
    figure.text((left - 5, 73), "Q", anchor="end")
    circuit.wire(
        (left, 25),
        (edge_x - 3, 25),
        (edge_x + 3, 13),
        (edge_x + 40, 13),
        (edge_x + 46, 25),
        (252, 25),
        thickness=1.2,
    )
    # Data and Q as double lines that cross where the value changes
    for start, end, y in (
        (left, edge_x - 36, 44),
        (edge_x - 36, edge_x + 26, 44),
        (edge_x + 26, 252, 44),
    ):
        rise_end, fall_start = start + (4 if start > left else 0), end - (4 if end < 252 else 0)
        outline = (
            ([(start, y)] if start > left else [])
            + [(rise_end, y - 6), (fall_start, y - 6)]
            + ([(end, y)] if end < 252 else [])
        )
        figure.polyline(outline, thickness=1.1)
        figure.polyline([(x, 2 * y - height) for x, height in outline], thickness=1.1)
    figure.text((edge_x - 3, 47), "valid data")
    output_change_x = edge_x + 34
    for start, end, y in ((left, output_change_x, 70), (output_change_x, 252, 70)):
        rise_end, fall_start = start + (4 if start > left else 0), end - (4 if end < 252 else 0)
        outline = (
            ([(start, y)] if start > left else [])
            + [(rise_end, y - 6), (fall_start, y - 6)]
            + ([(end, y)] if end < 252 else [])
        )
        figure.polyline(outline, thickness=1.1)
        figure.polyline([(x, 2 * y - height) for x, height in outline], thickness=1.1)
    figure.text(((left + output_change_x) / 2, 73), "old")
    figure.text(((output_change_x + 252) / 2, 73), "new")
    figure.line((edge_x, 8), (edge_x, 37), thickness=0.6, style="dotted")
    figure.line((edge_x, 51), (edge_x, 90), thickness=0.6, style="dotted")
    figure.text((edge_x - 13, 33), "*t*_{setup}", size=7)
    figure.text((edge_x + 9, 33), "*t*_{hold}", size=7)
    figure.arrow((edge_x, 84), (output_change_x, 84), thickness=0.7, both_ends=True, head_size=4)
    figure.text((output_change_x + 4, 87), "*t*_{CQ}", anchor="start")


@picture(size=WIDE)
def register_to_register_timing_budget(figure: Figure) -> None:
    """The delays add up within one clock period, and the fast path must outlast the hold time."""
    circuit = Circuit(figure)

    def flip_flop(x: float, name: str) -> None:
        figure.rectangle((x, 18), size=(32, 40), fill="white")
        figure.text((x + 5, 32), "D", anchor="start")
        figure.text((x + 27, 32), "Q", anchor="end")
        figure.polyline([(x, 46), (x + 6, 50), (x, 54)])
        figure.text((x + 16, 13), name)

    flip_flop(26, "launch")
    flip_flop(184, "capture")
    circuit.wire((12, 29), (26, 29))
    circuit.wire((58, 29), (88, 29))
    figure.path(
        "M100 14Q84 14 88 27Q78 38 94 42Q102 52 120 46Q140 52 144 40Q158 32 144 22Q138 10 122 14Q110 6 100 14Z",
        fill="light-gray",
    )
    figure.text((118, 27), "logic and")
    figure.text((118, 36), "wiring")
    circuit.wire((149, 29), (184, 29))
    circuit.wire((216, 29), (230, 29))
    circuit.wire((12, 82), (176, 82), (176, 50), (184, 50))
    circuit.wire((20, 82), (20, 50), (26, 50))
    circuit.connect((20, 82))
    figure.labeled_box((84, 74), "clock skew", size=(54, 16))
    figure.text((14, 95), "CLK")
    figure.arrow((60, 38), (82, 38), thickness=0.6, head_size=4)
    figure.text((70, 49), "*t*_{CQ}")
    figure.text((118, 63), "*t*_{comb}")
    assert 1 + 5 + 1.5 + 0.5 == 8 and abs(1 - 0.4 - 0.6) < 1e-12
    time_zero_x, scale = 296, 21  # 21 points per nanosecond

    def time_x(time: float) -> float:
        return time_zero_x + scale * time

    figure.text((time_zero_x - 6, 16), "CLK", anchor="end")
    circuit.wire(
        (time_x(-0.2), 20),
        (time_x(-0.08), 20),
        (time_x(0.08), 8),
        (time_x(3.92), 8),
        (time_x(4.08), 20),
        (time_x(7.92), 20),
        (time_x(8.08), 8),
        (time_x(10.6), 8),
        thickness=1.2,
    )
    figure.line((time_x(0), 4), (time_x(0), 106), thickness=0.6, style="dotted")
    figure.line((time_x(8), 4), (time_x(8), 106), thickness=0.6, style="dotted")
    figure.text((time_x(4), 30), "*T*_{clk} = 8 ns")
    figure.arrow((time_x(0), 34), (time_x(8), 34), thickness=0.6, both_ends=True, head_size=4)
    figure.text((time_zero_x - 6, 52), "setup", anchor="end")
    segments: tuple[tuple[float, float, str, Fill], ...] = (
        (0, 1, "*t*_{CQ} 1", "white"),
        (1, 5, "*t*_{comb,max} 5", "light-gray"),
        (6, 1.5, "*t*_{setup} 1.5", "gray"),
        (7.5, 0.5, "", "dark-gray"),
    )
    for time, duration, label, shade in segments:
        figure.labeled_box(
            (time_x(time), 42),
            label,
            size=(scale * duration, 15),
            fill=shade,
            text_size=7,
            thickness=0.8,
        )
    figure.text((time_x(8) + 4, 52), "*t*_{unc} 0.5", size=7, anchor="start")
    figure.text((time_zero_x - 6, 80), "hold", anchor="end")
    figure.rectangle((time_x(0), 70), size=(scale * 1, 15), fill="dark-gray", thickness=0.8)
    figure.text((time_x(1) + 5, 80), "*t*_{hold} + *t*_{skew} = 1", anchor="start")
    figure.rectangle((time_x(0), 88), size=(scale * 0.4, 13), fill="white", thickness=0.8)
    figure.rectangle((time_x(0.4), 88), size=(scale * 0.8, 13), fill="light-gray", thickness=0.8)
    figure.text((time_x(1.2) + 5, 97), "*t*_{CQ,min} 0.4 + *t*_{comb,min} 0.8 > 1", anchor="start")


@picture()
def synchronizer_failure_time(figure: Figure) -> None:
    """Each extra nanosecond of settling time makes a synchronizer fail vastly less often."""
    circuit = Circuit(figure)
    for x in (40, 84):
        figure.rectangle((x, 26), size=(24, 34), fill="white")
        figure.polyline([(x, 48), (x + 5, 52), (x, 56)])
        figure.text((x + 5, 38), "D", size=7, anchor="start")
        figure.text((x + 20, 38), "Q", size=7, anchor="end")
    circuit.wire((18, 35), (40, 35))
    circuit.wire((64, 35), (84, 35))
    circuit.wire((108, 35), (122, 35))
    circuit.wire((18, 78), (78, 78), (78, 52), (84, 52))
    circuit.wire((34, 78), (34, 52), (40, 52))
    circuit.connect((34, 78))
    figure.text((16, 30), "async.", size=7, anchor="start")
    figure.text((24, 88), "CLK of receiver", anchor="start")
    figure.curved_arrow((74, 14), (74, 32), bent_towards=(74, 22), thickness=0.7, head_size=4)
    figure.text((74, 11), "may be metastable", size=7, italic=True)
    figure.text((118, 30), "safe", size=7, italic=True)

    def mean_years_between_failures(settle_ns: float):
        return exp(settle_ns * 1e-9 / 50e-12) / (100e-12 * 100e6 * 1e6) / 3.156e7

    assert (
        1.5e-3 < mean_years_between_failures(1) < 1.6e-3
        and 7e5 < mean_years_between_failures(2) < 8e5
    )
    axes = Axes(
        figure,
        corner=(176, 9),
        size=(76, 63),
        x_range=(0.5, 2.5),
        y_range=(1e-6, 1e10),
        x_label="resolution time [ns]",
        y_label="MTBF [years]",
        x_ticks=[0.5, 1, 1.5, 2, 2.5],
        y_ticks={1e-6: "10^{−6}", 1: "1", 1e6: "10^6"},
        y_logarithmic=True,
    )
    axes.curve(mean_years_between_failures)
    axes.dots([(1, mean_years_between_failures(1)), (2, mean_years_between_failures(2))])


@picture()
def schmitt_trigger_on_noisy_input(figure: Figure) -> None:
    """One threshold switches many times on a noisy edge, two thresholds switch only once."""
    noise = random.Random(11)
    samples = [noise.gauss(0, 1) for _ in range(400)]
    length = 200
    signal = [
        1.55 - 1.25 * cos(2 * pi * step / length) + 0.2 * (samples[step] + 0.6 * samples[step + 1])
        for step in range(length + 1)
    ]
    axes = Axes(
        figure,
        corner=(34, 6),
        size=(112, 46),
        x_range=(0, length),
        y_range=(0, 3.3),
        y_label="input [V]",
        x_ticks=[],
        y_ticks=[0, 1.2, 2, 3.3],
    )
    axes.polyline(list(enumerate(signal)), thickness=0.9)
    axes.horizontal_line(2.0, style="dashed")
    axes.horizontal_line(1.2, style="dashed")
    figure.text((149, axes.paper_y(2) + 2.5), "*V*_{T+}", anchor="start")
    figure.text((149, axes.paper_y(1.2) + 2.5), "*V*_{T−}", anchor="start")

    def switched(upper: float, lower: float):
        state, edges = 0, list[tuple[int, int]]()
        for step, volts in enumerate(signal):
            next_state = 1 if volts > upper else 0 if volts < lower else state
            if next_state != state:
                edges += [(step, state), (step, next_state)]
            state = next_state
        return [(0, 0)] + edges + [(length, state)]

    single, hysteresis = switched(1.6, 1.6), switched(2, 1.2)
    assert len(single) > len(hysteresis) == 6
    for y, output, label in ((58, single, "single threshold"), (76, hysteresis, "with hysteresis")):
        figure.polyline(
            [(34 + 112 * time / length, y + 10 - 10 * volts) for time, volts in output], thickness=1
        )
        figure.text((150, y + 8), label, size=7, anchor="start")
    transfer_axes = Axes(
        figure,
        corner=(206, 6),
        size=(46, 40),
        x_range=(0, 3.3),
        y_range=(-0.1, 1.15),
        x_ticks={1.2: "1.2", 2: "2.0"},
        y_ticks=[],
    )
    transfer_axes.polyline([(0, 0), (2, 0), (2, 1), (3.3, 1)], thickness=1.2)
    transfer_axes.polyline([(1.2, 0), (1.2, 1), (2, 1)], thickness=1.2)
    figure.arrowhead(
        (transfer_axes.paper_x(2), transfer_axes.paper_y(0.45)),
        (transfer_axes.paper_x(2), transfer_axes.paper_y(0.62)),
        size=4.5,
    )
    figure.arrowhead(
        (transfer_axes.paper_x(1.2), transfer_axes.paper_y(0.6)),
        (transfer_axes.paper_x(1.2), transfer_axes.paper_y(0.42)),
        size=4.5,
    )
    figure.text((200, 28), "out", size=7, anchor="end")
