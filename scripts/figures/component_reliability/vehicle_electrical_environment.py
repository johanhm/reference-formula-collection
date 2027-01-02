"""Electrical environment in a vehicle: supply range, load dump, transients, ESD and EMC."""

from math import exp, log, log10, pi

from drawing import WIDE, Axes, Figure, Fill, evenly_spaced, picture
from drawing.tables import ruled_table


@picture(size=WIDE)
def vehicle_supply_voltage_ranges(figure: Figure) -> None:
    """Bars of the supply voltages a part must survive in 12 V cars and 24 V trucks."""
    # name, (low, high) volts for cars and for trucks, and the two texts beside the bars
    cases = (
        ("load dump, not limited", (79, 101), (151, 202), "79–101 V", "151–202 V"),
        ("load dump, clamped", (0, 35), (0, 58), "35 V", "58 V"),
        ("jump start, 1 min", (0, 24), None, "24 V", "—"),
        ("overvoltage, 1 h", (0, 18), (0, 36), "18 V", "36 V"),
        ("normal operation", (9, 16), (16, 32), "9–16 V", "16–32 V"),
        ("engine start, lowest", (3, 8), (6, 10), "3–8 V", "6–10 V"),
        ("reversed battery", (-14, 0), (-28, 0), "−14 V", "−28 V"),
    )
    # left edge, lowest and highest volts, width, title
    systems = (
        (120, -20, 110, 175, "12 V system (cars)"),
        (328, -40, 220, 186, "24 V system (trucks)"),
    )
    for column, (left, lowest, highest, width, title) in enumerate(systems):

        def paper_x(
            volts: float,
            *,
            left: float = left,
            lowest: float = lowest,
            highest: float = highest,
            width: float = width,
        ) -> float:
            return left + width * (volts - lowest) / (highest - lowest)

        figure.text((left + width / 2, 7), title, size=8, bold=True)
        figure.line((paper_x(0), 10), (paper_x(0), 98), thickness=0.8)
        figure.line((left, 98), (left + width, 98), thickness=0.8)
        for volts in (0, 20, 40, 60, 80, 100) if column == 0 else (0, 50, 100, 150, 200):
            figure.line((paper_x(volts), 98), (paper_x(volts), 100), thickness=0.6)
            figure.text((paper_x(volts), 107.5), f"{volts}", size=7)
        figure.text((left + width + 2, 107.5), "V", size=7.2)
        for k, (name, car_range, truck_range, car_text, truck_text) in enumerate(cases):
            y = 12 + 12.2 * k
            volt_range = (car_range, truck_range)[column]
            if column == 0:
                figure.text((112, y + 7.6), name, anchor="end")
            if volt_range:
                low, high = volt_range
                fill: Fill = "dark-gray" if k == 4 else "hatched" if k in (0, 6) else "gray"
                figure.rectangle(
                    (paper_x(low), y + 1),
                    size=(paper_x(high) - paper_x(low), 8.4),
                    fill=fill,
                    thickness=0.8,
                )
            # right of the bar; the first row has no room there and is written left of it
            if volt_range and k:
                text_x = paper_x(max(volt_range[1], 0)) + 4
            elif volt_range:
                text_x = paper_x(volt_range[0]) - 4
            else:
                text_x = paper_x(0) + 4
            figure.text(
                (text_x, y + 7.6),
                (car_text, truck_text)[column],
                anchor="start" if k else "end",
                bold=k == 4,
            )


@picture()
def load_dump_clamping(figure: Figure) -> None:
    """The suppressor cuts the load dump pulse off at 36 V and has to absorb the hatched energy."""
    decay_time = 0.4 / log(10)

    def unlimited_voltage(seconds: float) -> float:
        return 14 if seconds < 0.05 else 14 + 87 * exp(-(seconds - 0.05) / decay_time)

    source_resistance, clamp_voltage = 2, 36
    axes = Axes(
        figure,
        x_range=(0, 0.6),
        y_range=(0, 110),
        x_label="time [s]",
        y_label="supply voltage [V]",
        x_ticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6),
        y_ticks=(0, 14, 36, 101),
    )
    step = 1e-4
    energy = sum(
        clamp_voltage
        * max(0, unlimited_voltage(k * step) - clamp_voltage)
        / source_resistance
        * step
        for k in range(500, 6000)
    )
    times = evenly_spaced(0.05, 0.6, 200)
    axes.fill_area(
        [(t, unlimited_voltage(t)) for t in times if unlimited_voltage(t) > clamp_voltage],
        baseline=clamp_voltage,
        fill="hatched",
    )
    axes.polyline(
        [(0, 14), (0.05, 14), (0.0501, 101)] + [(t, unlimited_voltage(t)) for t in times],
        thickness=1.2,
        style="dashed",
    )
    axes.polyline(
        [(0, 14), (0.05, 14), (0.0501, clamp_voltage)]
        + [(t, min(clamp_voltage, unlimited_voltage(t))) for t in times],
        thickness=1.5,
    )
    current = (101 - clamp_voltage) / source_resistance
    axes.text((0.13, 88), "generator without limiter (dashed)", anchor="start")
    axes.text((0.24, 62), f"clamp takes {current:.1f} A and {energy:.0f} J", anchor="start")
    axes.text((0.33, 41), "clamped to 36 V", anchor="start")


@picture()
def supply_line_test_pulses(figure: Figure) -> None:
    """A table of the test pulses with their shape, duration and peak voltage."""
    # name, direction of the pulse, duration, peak in the 12 V and in the 24 V system
    pulses = (
        ("1  coil switched off", -1, "1–2 ms", "−150 V", "−600 V"),
        ("2a  current cut in harness", 1, "50 µs", "+112 V", "+112 V"),
        ("3a  switch bounce", -1, "0.15 µs", "−220 V", "−300 V"),
        ("3b  switch bounce", 1, "0.15 µs", "+150 V", "+300 V"),
    )
    figure.text((4, 8), "pulse", size=7.2, anchor="start", bold=True)
    for heading, x in (("duration", 172), ("12 V", 210), ("24 V", 243)):
        figure.text((x, 8), heading, size=7.2, bold=True)
    figure.line((2, 11), (260, 11))
    for k, (name, sign, duration, peak_12, peak_24) in enumerate(pulses):
        y = 11 + 20.5 * k
        base = y + (6 if sign < 0 else 16)
        figure.text((4, y + 13), name, size=7.2, anchor="start")
        shape = [(106, base), (112, base), (113, base - sign * 11)] + [
            (113 + 32 * t, base - sign * 11 * exp(-4 * t)) for t in evenly_spaced(0, 1, 20)
        ]
        figure.polyline(shape, thickness=1.1)
        figure.text((172, y + 13), duration, size=7.2)
        figure.text((210, y + 13), peak_12, size=7.4, bold=True)
        figure.text((243, y + 13), peak_24, size=7.4, bold=True)
        figure.line((2, y + 20.5), (260, y + 20.5), thickness=0.3)


def system_discharge_current(ns: float, kilovolts: float) -> float:
    """Current [A] of the IEC 61000-4-2 contact discharge, from its fitted waveform equation."""
    if ns <= 0:
        return 0
    scale_1 = exp(-(1.1 / 2) * (1.8 * 2 / 1.1) ** (1 / 1.8))
    scale_2 = exp(-(12 / 37) * (1.8 * 37 / 12) ** (1 / 1.8))

    def term(peak: float, scale: float, rise: float, decay: float) -> float:
        return peak / scale * (ns / rise) ** 1.8 / (1 + (ns / rise) ** 1.8) * exp(-ns / decay)

    return (term(16.6, scale_1, 1.1, 2) + term(9.3, scale_2, 12, 37)) * kilovolts / 4


@picture()
def esd_current_pulses(figure: Figure) -> None:
    """The system discharge of 8 kV has a far higher and faster current than the 2 kV chip test."""

    def body_model_current(ns: float, kilovolts: float) -> float:
        return kilovolts * 1000 / 1500 * (1 - exp(-ns / 3)) * exp(-ns / 150)

    axes = Axes(
        figure,
        x_range=(0, 120),
        y_range=(0, 32),
        x_label="time [ns]",
        y_label="current [A]",
        x_ticks=(0, 30, 60, 90, 120),
        y_ticks=(0, 10, 20, 30),
    )
    axes.curve(lambda t: system_discharge_current(t, 8), steps=600)
    axes.curve(lambda t: body_model_current(t, 2), style="dashed")
    axes.text((10, 26), "system test, 8 kV contact: 30 A in 1 ns", anchor="start")
    axes.text((52, 14), "16 A at 30 ns, 8 A at 60 ns", anchor="start")
    axes.text((118, 20), "component test (HBM), 2 kV: 1.3 A (dashed)", anchor="end")
    peak = max(system_discharge_current(t, 8) for t in evenly_spaced(0, 10, 1000))
    assert 28 < peak < 33


@picture()
def switching_edge_spectrum(figure: Figure) -> None:
    """Slower switching edges lower the noise at high frequencies, also in the FM radio band."""
    amplitude, period, duty = 12, 2.5e-6, 0.5

    def envelope_db(frequency: float, rise_time: float) -> float:
        """Upper envelope of the spectrum of a trapezoid wave in dBµV."""
        width_factor = min(1, 1 / (pi * frequency * duty * period))
        edge_factor = min(1, 1 / (pi * frequency * rise_time))
        return 20 * log10(2 * amplitude * duty * width_factor * edge_factor / 1e-6)

    axes = Axes(
        figure,
        x_range=(1e5, 3e8),
        y_range=(20, 145),
        x_label="frequency [Hz]",
        y_label="level [dBµV]",
        x_ticks={1e5: "100 k", 1e6: "1 M", 1e7: "10 M", 1e8: "100 M"},
        y_ticks=(40, 80, 120),
        x_logarithmic=True,
    )
    # gray band: FM radio
    figure.rectangle(
        (axes.paper_x(8.75e7), axes.top),
        size=(axes.paper_x(1.08e8) - axes.paper_x(8.75e7), axes.height),
        fill="gray",
        thickness=0,
    )
    axes.curve(lambda f: envelope_db(f, 10e-9))
    axes.curve(lambda f: envelope_db(f, 50e-9), style="dashed")
    first_corner = 1 / (pi * duty * period)
    second_corner = 1 / (pi * 10e-9)
    axes.dots(
        [
            (first_corner, envelope_db(first_corner, 1e-9)),
            (second_corner, envelope_db(second_corner, 10e-9)),
        ],
        radius=2.1,
    )
    axes.text((6.5e5, 139), "*f*_1 = 255 kHz", anchor="start")
    axes.text((3.2e7, 112), "*f*_2 = 32 MHz", anchor="start")
    axes.text((1.2e6, 48), "edges of 50 ns (dashed):\n14 dB less in the FM band", anchor="start")
    axes.text((6e6, 121), "edges of 10 ns", anchor="start")


@picture()
def emission_measurement_setup(figure: Figure) -> None:
    """The artificial network between battery and device feeds the noise to the receiver."""
    figure.labeled_box((2, 14), "battery", size=(34, 34), text_size=7.2)
    figure.line((36, 20), (62, 20))
    figure.rectangle((62, 6), size=(100, 66), fill="light-gray", thickness=0.8, style="dashed")
    figure.text((112, 82), "artificial network (LISN)", size=7.3)
    figure.line((62, 20), (78, 20))
    figure.coil((78, 20), (112, 20), amplitude=4)
    figure.text((95, 13), "5 µH", size=7.3)
    figure.line((112, 20), (190, 20))
    figure.labeled_box((190, 10), "device\nunder test", size=(66, 42), fill="gray")
    figure.dot((134, 20), radius=1.7)
    # capacitor and resistor from the supply line down to the ground plate
    figure.line((134, 20), (134, 30))
    figure.line((127, 30), (141, 30), thickness=1.2)
    figure.line((127, 33.5), (141, 33.5), thickness=1.2)
    figure.text((122, 34.5), "0.1 µF", size=7, anchor="end")
    figure.line((134, 33.5), (134, 42))
    figure.zigzag((134, 42), (134, 58), teeth=4, amplitude=3)
    figure.text((127, 52), "50 Ω", size=7, anchor="end")
    figure.line((134, 58), (134, 65))
    figure.line((19, 65), (223, 65), thickness=1.1)
    figure.line((19, 48), (19, 65))
    figure.line((223, 52), (223, 65))
    figure.dot((134, 39), radius=1.7)
    figure.arrow_along([(134, 39), (174, 39), (174, 76), (196, 76)], thickness=0.8)
    figure.labeled_box((196, 69), "receiver, dBµV", size=(60, 16), text_size=7)
    figure.dot((134, 65), radius=1.7)


@picture()
def harness_injection_test(figure: Figure) -> None:
    """A clamp injects current into the harness of the device, whose behavior gets a class A to E."""
    figure.labeled_box((4, 6), "generator", size=(48, 20), text_size=7.2)
    figure.arrow((52, 16), (92, 16), thickness=0.8)
    figure.text((99, 51), "clamp", size=7)
    figure.line((52, 33), (170, 33), thickness=1.6)
    figure.labeled_box((4, 28), "loads", size=(48, 14), text_size=7.2)
    figure.line((106, 33), (170, 33), thickness=1.6)
    figure.labeled_box((170, 16), "device\nunder test", size=(60, 30), fill="gray")
    figure.text((138, 29), "harness", size=7)
    figure.polygon([(92, 9), (106, 9), (106, 43), (92, 43)], fill="dark-gray")
    ruled_table(
        figure,
        (4, 56),
        ((50, "middle"), (50, "middle"), (54, "middle"), (48, "middle"), (50, "middle")),
        [
            ["A", "B", "C", "D", "E"],
            ["no effect", "drifts, but", "stops, returns", "needs a", "damaged"],
            ["", "works", "by itself", "restart", ""],
        ],
        row_height=11,
        row_lines=False,
    )
