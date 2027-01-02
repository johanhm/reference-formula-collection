"""Embedded systems and vehicle networks: CAN, I²C, scheduling, fixed point, CRC and safety."""

from math import exp

from drawing import Axes, Figure, Fill, Gray, LineStyle, Point, picture


@picture()
def can_bit_segments(figure: Figure) -> None:
    """One bit is cut into 16 time quanta, and it is sampled late, after 13 of them."""
    left, quantum_width = 16, 14.4
    x = left
    segments: tuple[tuple[int, str, Fill], ...] = (
        (1, "", "black"),
        (7, "propagation", "white"),
        (5, "phase 1", "gray"),
        (3, "phase 2", "white"),
    )
    for quanta, name, fill in segments:
        figure.rectangle((x, 30), size=(quanta * quantum_width, 22), fill=fill, thickness=1)
        figure.text((x + quanta * quantum_width / 2, 44), name)
        x += quanta * quantum_width
    for k in range(17):
        tick_x = left + k * quantum_width
        figure.line((tick_x, 52), (tick_x, 56), thickness=0.5)
    sample_x = left + 13 * quantum_width
    figure.arrow((sample_x, 14), (sample_x, 30), thickness=1.3)
    figure.text((sample_x, 11), "sample point: 13/16 = 81%", bold=True)
    figure.text((20, 24), "sync")
    figure.arrow(
        (16, 66), (16 + 16 * quantum_width, 66), thickness=0.7, both_ends=True, head_size=3
    )
    figure.text((131, 77), "one bit = 16 time quanta of 125 ns = 2 µs")
    figure.text((131, 90), "bit rate 500 kbit/s", bold=True)


@picture()
def can_bus_arbitration(figure: Figure) -> None:
    """Two nodes send at once: the one that sends 1 but reads 0 stops, the other goes on."""
    bits_a, bits_b = "10110100", "10011010"
    bus, lost = "", None  # lost is the bit at which node A gives up
    for i, (a, b) in enumerate(zip(bits_a, bits_b, strict=True)):
        bus += str(min(int(a) if lost is None else 1, int(b)))
        if lost is None and int(a) > int(bus[-1]):
            lost = i
    assert bus == bits_b and lost == 2
    for j, (name, bits) in enumerate((("node A", bits_a), ("node B", bits_b), ("bus", bus))):
        base = 26 + 27 * j
        figure.text((44, base - 3), name, anchor="end", bold=j == 2)
        points = list[Point]()
        for i, bit in enumerate(bits):
            level = int(bit) if not (j == 0 and i > lost) else 1
            points += [(50 + 16 * i, base - 13 * level), (66 + 16 * i, base - 13 * level)]
        if j == 0:  # dashed: what node A no longer sends
            figure.polyline(points[: 2 * lost + 2], thickness=1.4)
            figure.polyline(points[2 * lost + 1 :], thickness=0.8, style="dashed")
        else:
            figure.polyline(points, thickness=1.4)
        if j != 0:
            for i, bit in enumerate(bits):
                figure.text((58 + 16 * i, base - 3.5 if bit == "1" else base - 4), bit, size=6.5)
    lost_x = 50 + 16 * (lost + 1)
    figure.line((lost_x, 6), (lost_x, 84), thickness=0.6, style="dotted")
    figure.text((184, 20), "A sends 1, reads 0:\nstops, retries later", size=7.2, anchor="start")
    figure.text((184, 50), "B never notices", size=7.2, anchor="start")
    figure.text(
        (184, 74), "0 is dominant:\nlowest identifier wins", size=7.2, anchor="start", bold=True
    )


@picture()
def bus_comparison_table(figure: Figure) -> None:
    """A table of common buses with data rate, number of signal wires and typical use."""
    rows = (
        ("I²C", "0.1–5 Mbit/s", "2, shared clock", "sensors on one board"),
        ("SPI", "10–100 Mbit/s", "3 + 1 per device", "memory, converters"),
        ("UART", "to about 5 Mbit/s", "2, no clock", "debug, modules"),
        ("LIN", "20 kbit/s", "1", "doors, seats, lamps"),
        ("CAN", "1 Mbit/s", "2, twisted pair", "vehicle, machines"),
        ("CAN FD", "5–8 Mbit/s data", "2, twisted pair", "newer vehicles"),
        ("Ethernet T1", "10 Mbit/s–10 Gbit/s", "2, twisted pair", "cameras, backbone"),
    )
    column_x = (6, 58, 126, 190)
    headings = ("bus", "data rate", "signal wires", "typical use")
    for x, heading in zip(column_x, headings, strict=True):
        figure.text((x, 9), heading, anchor="start", bold=True)
    figure.line((4, 12.5), (258, 12.5), thickness=0.7)
    for i, row in enumerate(rows):
        y = 22 + 11.4 * i
        for x, cell in zip(column_x, row, strict=True):
            figure.text((x, y), cell, size=7.2, anchor="start", bold=x == 6)
        figure.line((4, y + 3), (258, y + 3), thickness=0.25)


@picture()
def i2c_pull_up_rise_time(figure: Figure) -> None:
    """A smaller pull-up resistor charges the bus line faster past the 30% and 70% levels."""
    axes = Axes(
        figure,
        x_range=(0, 2),
        y_range=(0, 1.08),
        x_label="time [µs]",
        y_label="voltage / V_{DD}",
        x_ticks=(0, 0.5, 1, 1.5, 2),
        y_ticks=(0, 0.3, 0.7, 1),
    )
    # resistance in kΩ; with 0.2 nF bus capacitance the time constant is in µs
    styles: dict[float, LineStyle] = {2.2: "solid", 10: "dashed"}
    for kiloohms, style in styles.items():
        axes.curve(lambda t, *, kiloohms=kiloohms: 1 - exp(-t / (kiloohms * 0.2)), style=style)
    axes.horizontal_line(0.3, style="dotted", thickness=0.5)
    axes.horizontal_line(0.7, style="dotted", thickness=0.5)
    axes.text((0.95, 0.8), "2.2 kΩ: rises in 0.37 µs", anchor="start")
    axes.text(
        (0.95, 0.2), "10 kΩ (dashed): 1.7 µs, too slow\nfor 100 kbit/s (limit 1 µs)", anchor="start"
    )


@picture()
def rate_monotonic_schedule(figure: Figure) -> None:
    """The task with the shortest period always runs first, and all three meet their deadlines."""
    tasks = ((4, 1), (6, 1), (12, 3))  # (period, run time) in ms, highest priority first
    remaining, schedule = [0] * 3, list[int | None]()
    for t in range(12):
        for i, (period, run_time) in enumerate(tasks):
            if t % period == 0:
                remaining[i] += run_time
        running = next((i for i in range(3) if remaining[i]), None)
        if running is not None:
            remaining[running] -= 1
        schedule.append(running)
    assert not any(remaining)

    def paper_x(ms: float) -> float:
        return 62 + 16 * ms

    fills: tuple[Fill, ...] = ("gray", "dark-gray", "gray")
    for i, (period, run_time) in enumerate(tasks):
        base = 24 + 21 * i
        figure.text((56, base - 3), f"{run_time} ms every {period} ms", size=7, anchor="end")
        figure.line((paper_x(0), base), (paper_x(12), base), thickness=0.6)
        for t in range(0, 13, period):  # arrows where the task is released
            figure.arrow((paper_x(t), base - 15), (paper_x(t), base), thickness=0.7, head_size=3)
        for t, running in enumerate(schedule):
            if running == i:
                figure.rectangle((paper_x(t), base - 9), size=(16, 9), fill=fills[i], thickness=0.8)
    for t in range(0, 13, 2):
        figure.text((paper_x(t), 77), str(t), size=7)
    load = sum(run_time / period for period, run_time in tasks) * 100
    figure.text((158, 91), f"time [ms]; load {load:.0f}%, every deadline met")


@picture()
def fixed_point_bit_weights(figure: Figure) -> None:
    """Eight bits with their weights: a sign bit, three integer bits and four fraction bits."""
    bits = "00101100"
    value = int(bits, 2) / 16
    weights = ("−8", "4", "2", "1", "½", "¼", "⅛", "1/16")
    for i, bit in enumerate(bits):
        fill: Fill = "dark-gray" if i == 0 else "white" if i < 4 else "gray"
        figure.rectangle((30 + 24 * i, 20), size=(24, 20), fill=fill, thickness=1)
        figure.text((42 + 24 * i, 34), bit, size=10)
        figure.text((42 + 24 * i, 53), weights[i])
    figure.text((42, 14), "sign")
    figure.text((90, 14), "integer bits")
    figure.text((174, 14), "fraction bits")
    figure.line((126, 16), (126, 44), thickness=1.8)
    figure.text(
        (126, 72),
        f"2 + ½ + ¼ = {value:g},  stored as {int(bits, 2)} = {value:g} · 2^4",
        size=8.5,
        bold=True,
    )
    figure.text((126, 88), "range −8 to 7.9375, step 0.0625")


@picture()
def crc_long_division(figure: Figure) -> None:
    """The message with three zeros is divided by the generator, and the rest is appended."""
    message, generator = "1101", "1011"
    row = list(message + "000")
    steps = list[tuple[int, str]]()  # (position of the divisor, row before the XOR)
    for i in range(4):
        if row[i] == "1":
            steps.append((i, "".join(row)))
            row = [
                str(int(bit) ^ int(generator[k - i])) if i <= k < i + 4 else bit
                for k, bit in enumerate(row)
            ]
    remainder = "".join(row)[-3:]
    y = 9
    figure.text((12, y), "message + 000", anchor="start")
    figure.text((12, y + 13), "divide (XOR)", anchor="start")
    for i, dividend in steps:
        for k, bit in enumerate(dividend):
            if k >= i:
                figure.text((92 + 11 * k, y), bit, size=8.5)
        for k, bit in enumerate(generator):
            figure.text((92 + 11 * (i + k), y + 9), bit, size=8.5, italic=True)
        figure.line((87 + 11 * i, y + 11.5), (97 + 11 * (i + 3), y + 11.5), thickness=0.6)
        y += 18.5
    for k, bit in enumerate(remainder):
        figure.text((92 + 11 * (4 + k), y), bit, size=8.5, bold=True)
    figure.text((180, 20), "generator 1011", anchor="start")
    figure.text((180, 32), "= *x*^3 + *x* + 1", anchor="start")
    figure.text((180, 56), f"remainder {remainder}", anchor="start", bold=True)
    figure.text((180, 70), f"send {message} {remainder}", anchor="start", bold=True)
    figure.text((180, 84), "receiver: remainder 0", anchor="start")


@picture()
def asil_classification_matrix(figure: Figure) -> None:
    """The safety level rises with severity, exposure and lack of control, up to the darkest D."""
    # the level follows from the sum of the three class numbers; below 7 it is QM
    levels = {10: "D", 9: "C", 8: "B", 7: "A"}
    shades = {10: "#8a8a8a", 9: "#b4b4b4", 8: "#d6d6d6", 7: "#efefef"}
    for severity in (1, 2, 3):
        left = 40 + 72 * (severity - 1)
        title = ("S1 light", "S2 severe", "S3 fatal")[severity - 1]
        figure.text((left + 31, 9), title, bold=True)
        for controllability in (1, 2, 3):
            column_x = left + 21 * controllability
            figure.text((column_x - 11, 90), f"C{controllability}", size=7)
            for exposure in (1, 2, 3, 4):
                total = severity + controllability + exposure
                figure.rectangle(
                    (left + 21 * (controllability - 1), 13 + 17 * (exposure - 1)),
                    size=(21, 17),
                    fill=Gray(shades.get(total, "#ffffff")),
                    thickness=0.5,
                )
                figure.text(
                    (column_x - 10.5, 24.5 + 17 * (exposure - 1)),
                    levels.get(total, "QM"),
                    bold=total in levels,
                )
    for exposure in (1, 2, 3, 4):
        figure.text((34, 24.5 + 17 * (exposure - 1)), f"E{exposure}", anchor="end")
