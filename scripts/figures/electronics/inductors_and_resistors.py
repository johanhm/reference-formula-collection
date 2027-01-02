"""Real inductors and resistors: saturation, losses, tolerance, derating and pulse load."""

from functools import partial
from math import exp, pi, sqrt, tanh

from drawing import Axes, Figure, Fill, LineStyle, Point, evenly_spaced, picture
from drawing.circuits import Circuit, parallel
from drawing.waveforms import Waveform


def cosh_squared(x: float) -> float:
    return ((exp(x) + exp(-x)) / 2) ** 2


@picture()
def flux_linkage_of_saturating_core(figure: Figure) -> None:
    """The slope of the flux linkage falls with current, although a constant L gives ramps."""

    # Flux linkage in µVs: 10 µH at small current
    def flux_linkage(current: float):
        return 1.0 * current + 9.0 * 7 * tanh(current / 7)

    def slope(current: float):
        return 1.0 + 9.0 / cosh_squared(current / 7)

    axes = Axes(
        figure,
        corner=(34, 9),
        size=(92, 63),
        x_range=(0, 20),
        y_range=(0, 100),
        x_label="current [A]",
        y_label="flux linkage [µVs]",
        x_ticks=[0, 10, 20],
        y_ticks=[0, 50, 100],
    )
    axes.curve(flux_linkage)
    working_current = 10
    axes.polyline(
        [(0, 0), (working_current, flux_linkage(working_current))], thickness=0.8, style="dotted"
    )
    axes.polyline(
        [
            (working_current - 5, flux_linkage(working_current) - 5 * slope(working_current)),
            (working_current + 6, flux_linkage(working_current) + 6 * slope(working_current)),
        ],
        thickness=0.8,
        style="dashed",
    )
    axes.dots([(working_current, flux_linkage(working_current))])
    axes.text((6.8, 25), "*λ*/*i* (dotted)", size=7.5, anchor="start")
    axes.text((10.2, 45), "slope = *L*_{diff}", size=7.5, anchor="start")
    assert abs(slope(0) - 10) < 1e-9 and 2.8 < slope(10) < 2.9
    figure.text((200, 14), "constant *L*: voltage makes a ramp", size=7, italic=True)
    voltage_wave = Waveform(
        figure,
        corner=(160, 22),
        size=(86, 24),
        x_range=(0, 3.6),
        y_range=(-1.15, 1.15),
        label="*v*",
    )
    voltage_wave.polyline([(0, 1), (1, 1), (1, -1), (2, -1), (2, 1), (3, 1), (3, -1), (3.6, -1)])
    current_wave = Waveform(
        figure, corner=(160, 58), size=(86, 24), x_range=(0, 3.6), y_range=(0, 1.1), label="*i*"
    )
    current_wave.polyline([(0, 0.4), (1, 1), (2, 0.4), (3, 1), (3.6, 0.64)])


@picture()
def inductance_drop_at_saturation(figure: Figure) -> None:
    """Ferrite loses inductance sharply, and above that current the ripple current runs away."""
    axes = Axes(
        figure,
        corner=(34, 9),
        size=(92, 63),
        x_range=(0, 20),
        y_range=(0, 1.1),
        x_label="current [A]",
        y_label="*L*/*L*(0)",
        x_ticks=[0, 5, 10, 15, 20],
        y_ticks=[0, 0.5, 1],
    )

    def powder(current: float):
        return 1 / (1 + (current / 18) ** 1.8)

    def ferrite(current: float):
        return 0.12 + 0.88 / (1 + exp((current - 12) / 0.8))

    axes.curve(ferrite)
    axes.curve(powder, style="dashed")
    axes.horizontal_line(0.8, style="dotted")
    saturation_current = next(
        current for current in evenly_spaced(0, 20, 2000) if ferrite(current) < 0.8
    )
    axes.vertical_line(saturation_current, style="dotted", from_y=0, to_y=0.8)
    axes.text((saturation_current - 0.4, 0.08), "*I*_{sat}", size=7.5, anchor="end")
    axes.text((12.3, 0.93), "powder", size=7.5, anchor="start")
    axes.text((14, 0.22), "ferrite", size=7.5, anchor="start")

    def ripple(offset: float, inductance: float = 1.0, duration: float = 3.4):
        current, samples, step = offset, list[Point](), 0.001
        for index in range(int(duration / step)):
            time = index * step
            current += (
                (4.2 if time % 1 < 0.5 else -4.2) / (ferrite(current) if offset > 9 else 1) * step
            )
            samples.append((time, current))
        return samples

    current_wave = Waveform(
        figure, corner=(170, 12), size=(70, 62), x_range=(0, 3.4), y_range=(0, 19), label="*i*_L"
    )
    current_wave.polyline(ripple(6))
    figure.polyline(
        [(current_wave.paper_x(time), current_wave.paper_y(value)) for time, value in ripple(10.4)],
        thickness=1.2,
        style="dashed",
    )
    figure.line(
        (current_wave.paper_x(0), current_wave.paper_y(saturation_current)),
        (current_wave.paper_x(3.4), current_wave.paper_y(saturation_current)),
        thickness=0.7,
        style="dotted",
    )
    figure.text(
        (current_wave.paper_x(3.4) + 3, current_wave.paper_y(saturation_current) + 2.5),
        "*I*_{sat}",
        size=7,
        anchor="start",
    )
    figure.text((current_wave.paper_x(1.7), current_wave.paper_y(3)), "normal ripple", size=7)
    figure.text((209, 87), "above *I*_{sat} the current runs away", size=7, italic=True)


@picture()
def winding_current_crowding_and_heating(figure: Figure) -> None:
    """Alternating current crowds to one side of each turn, and copper resistance grows when hot."""
    for row in range(3):
        for column in range(4):
            x, y = 26 + 21 * column, 22 + 21 * row
            figure.circle((x, y), 8.6, fill="white")
            figure.path(
                f"M{x - 8.6} {y}A8.6 8.6 0 0 1 {x} {y - 8.6}A13 13 0 0 0 {x} {y + 8.6}A8.6 8.6 0 0 1 {x - 8.6} {y}Z",
                thickness=0,
                fill="dark-gray",
            )
            figure.circle((x, y), 8.6)
    figure.text((58, 88), "winding: current pushed to one side", size=7, italic=True)
    figure.rectangle((4, 8), size=(6, 72), fill="light-gray")
    axes = Axes(
        figure,
        corner=(166, 9),
        size=(86, 63),
        x_range=(-40, 140),
        y_range=(0.6, 1.6),
        x_label="winding temperature [°C]",
        y_label="*R*/*R*_{20}",
        x_ticks=[-40, 20, 80, 140],
        y_ticks=[0.75, 1, 1.25, 1.5],
    )

    def copper_resistance(temperature: float):
        return 1 + 0.00393 * (temperature - 20)

    axes.curve(copper_resistance)
    axes.dots([(20, 1), (100, copper_resistance(100))])
    axes.text((92, 1.38), "100 °C: +31%", size=7.5, anchor="end")
    assert abs(copper_resistance(100) - 1.314) < 0.001


@picture()
def ferrite_core_loss(figure: Figure) -> None:
    """The loss per cycle is the loop area, and the loss rises steeply with flux and frequency."""

    def loss_density(frequency: float, flux_density: float):
        return 375 * (frequency / 1e5) ** 1.5 * (flux_density / 200) ** 2.6

    axes = Axes(
        figure,
        corner=(134, 9),
        size=(118, 63),
        x_range=(20, 400),
        y_range=(1, 3000),
        x_label="peak flux density [mT]",
        y_label="loss [kW/m³]",
        x_ticks={25: "25", 50: "50", 100: "100", 200: "200", 400: "400"},
        y_ticks={1: "1", 10: "10", 100: "100", 1000: "1000"},
        x_logarithmic=True,
        y_logarithmic=True,
    )

    def loss_at(frequency: float, flux_density: float) -> float:
        return min(1e9, loss_density(frequency, flux_density))

    switching: tuple[tuple[float, LineStyle, str, float, float], ...] = (
        (1e5, "solid", "100 kHz", 150, 40),
        (3e5, "dashed", "300 kHz", 60, 260),
    )
    for frequency, style, label, x, y in switching:
        axes.curve(partial(loss_at, frequency), style=style)
        axes.text((x, y), label, size=7.5, anchor="start" if frequency < 2e5 else "end")
    loop_x, loop_y = 48, 42
    figure.arrow((loop_x - 40, loop_y), (loop_x + 42, loop_y), thickness=0.6, head_size=4)
    figure.arrow((loop_x, loop_y + 36), (loop_x, loop_y - 36), thickness=0.6, head_size=4)
    figure.text((loop_x + 40, loop_y + 9), "*H*", size=8)
    figure.text((loop_x + 5, loop_y - 32), "*B*", size=8, anchor="start")
    loops: tuple[tuple[float, Fill], ...] = ((1, "light-gray"), (0.5, "dark-gray"))
    for scale, shade in loops:
        branch = [
            (field, tanh(2.2 * (field - 0.18)) + 0.0 + (tanh(2.2 * 1.18) - tanh(2.2 * 0.82)) / 2)
            for field in evenly_spaced(-1, 1, 40)
        ]
        figure.polygon(
            [(loop_x + 34 * scale * field, loop_y - 30 * scale * flux) for field, flux in branch]
            + [(loop_x - 34 * scale * field, loop_y + 30 * scale * flux) for field, flux in branch],
            fill=shade,
            thickness=1,
        )
    figure.line((loop_x - 36, loop_y), (loop_x + 36, loop_y), thickness=0.5)
    figure.line((loop_x, loop_y - 30), (loop_x, loop_y + 30), thickness=0.5)
    figure.text((loop_x, 90), "loop area = energy per cycle", size=7, italic=True)


@picture()
def inductor_self_resonance(figure: Figure) -> None:
    """Winding capacitance gives the impedance a peak, above which the coil acts as a capacitor."""
    circuit = Circuit(figure)
    circuit.terminal((14, 40))
    circuit.wire((16, 40), (26, 40))
    circuit.part("inductor", (26, 28), (66, 28), "1 µH")
    circuit.part("resistor", (66, 28), (98, 28), "1 Ω")
    circuit.part("capacitor", (26, 58), (98, 58), "10 pF", label_side="below")
    circuit.wire((26, 28), (26, 58))
    circuit.wire((98, 28), (98, 58))
    circuit.wire((98, 40), (108, 40))
    circuit.terminal((110, 40))
    circuit.connect((26, 40), (98, 40))
    figure.text((62, 88), "winding capacitance in parallel", size=7, italic=True)

    def impedance(frequency: float):
        return parallel(1 + 2j * pi * frequency * 1e-6, 1 / (2j * pi * frequency * 1e-11))

    resonance = 1 / (2 * pi * sqrt(1e-17))
    assert abs(resonance - 50.3e6) < 1e5
    axes = Axes(
        figure,
        corner=(166, 9),
        size=(86, 63),
        x_range=(1e5, 1e9),
        y_range=(0.5, 2e5),
        x_label="frequency [Hz]",
        y_label="|*Z*| [Ω]",
        x_ticks={1e5: "0.1 M", 1e6: "1 M", 1e7: "10 M", 1e8: "0.1 G", 1e9: "1 G"},
        y_ticks={1: "1", 100: "100", 1e4: "10 k"},
        x_logarithmic=True,
        y_logarithmic=True,
        text_size=6.6,
    )
    axes.curve(lambda frequency: abs(impedance(frequency)), steps=900)
    axes.text((resonance * 0.55, 3e4), "50 MHz", size=7.5, anchor="end")
    axes.text((4e6, 6), "*ωL*", size=7.5, anchor="start")
    axes.text((1.5e8, 700), "capacitor", size=6.6, anchor="start")


@picture()
def resistance_drift_with_temperature(figure: Figure) -> None:
    """The temperature coefficient limits how far the resistance can drift from 25 °C."""
    axes = Axes(
        figure,
        x_range=(-55, 155),
        y_range=(-1.5, 1.5),
        x_label="temperature [°C]",
        y_label="change of *R* [%]",
        x_ticks=[-55, 25, 85, 125, 155],
        y_ticks=[-1, 0, 1],
    )

    def change(ppm: float, sign: int, temperature: float) -> float:
        return sign * ppm * 1e-4 * (temperature - 25)

    limits: tuple[tuple[float, LineStyle], ...] = ((100, "solid"), (25, "dashed"))
    for ppm, style in limits:
        for sign in (1, -1):
            axes.curve(partial(change, ppm, sign), style=style)
    axes.horizontal_line(0, thickness=0.5)
    axes.dots([(125, 1)])
    assert abs(100e-6 * 100 * 100 - 1) < 1e-12
    axes.text((82, 1.05), "±100 ppm/K: 1% at 100 K", size=7.5, anchor="end")
    axes.text((40, -1.05), "dashed: ±25 ppm/K", size=7.5, anchor="end")


@picture()
def resistor_tolerance_and_power_derating(figure: Figure) -> None:
    """New parts lie close to nominal, aged ones spread wider, and hot ones may take less power."""
    axes = Axes(
        figure,
        corner=(166, 9),
        size=(86, 63),
        x_range=(0, 170),
        y_range=(0, 1.2),
        x_label="ambient [°C]",
        y_label="*P*/*P*_{rated}",
        x_ticks=[0, 70, 155],
        y_ticks=[0, 0.5, 1],
    )
    axes.polyline([(0, 1), (70, 1), (155, 0)])
    axes.fill_area([(0, 1), (70, 1), (155, 0)])
    axes.polyline([(0, 1), (70, 1), (155, 0)])
    axes.dots([(125, 30 / 85)])
    axes.text((60, 0.42), "allowed", size=7.5)
    axes.text((168, 1.02), "125 °C: 35%", size=7, anchor="end")
    assert abs(30 / 85 - 0.353) < 0.001
    left, width = 14, 112

    def deviation_x(deviation: float):
        return left + width * (deviation + 3.6) / 7.2

    def bell(deviation: float, spread: float, height: float):
        return height * exp(-deviation * deviation / 2 / spread / spread)

    figure.line((left, 66), (left + width + 4, 66), thickness=0.8)
    delivered = [
        (deviation_x(deviation), 66 - bell(deviation, 0.33, 46))
        for deviation in evenly_spaced(-1, 1, 60)
    ]
    figure.polyline(delivered, fill="gray", thickness=1.2)
    aged = [
        (deviation_x(deviation), 66 - bell(deviation, 1.0, 15))
        for deviation in evenly_spaced(-3.6, 3.6, 80)
    ]
    figure.polyline(aged, thickness=1.1, style="dashed")
    figure.line((deviation_x(-1), 66), (deviation_x(-1), 26), thickness=0.7, style="dotted")
    figure.line((deviation_x(1), 66), (deviation_x(1), 26), thickness=0.7, style="dotted")
    figure.arrow((deviation_x(-1), 28), (deviation_x(1), 28), thickness=0.01, head_size=0.01)
    figure.text((deviation_x(0), 14), "delivered: ±1%")
    figure.text((deviation_x(0), 77), "*R*_n", size=8)
    figure.text((deviation_x(0), 89), "dashed: after temperature and aging", size=7, italic=True)


@picture()
def resistor_pulse_power_limit(figure: Figure) -> None:
    """Short pulses may be far stronger than the average, up to the pulse limit curve."""
    pulse_energy = 25 * 10 * 1e-3
    assert pulse_energy == 0.25 and pulse_energy * 10 == 2.5
    power_wave = Waveform(
        figure, corner=(34, 10), size=(98, 58), x_range=(0, 4.6), y_range=(0, 1.15), label="*p*"
    )
    power_wave.polyline(
        [
            (0, 0),
            (0.4, 0),
            (0.4, 1),
            (0.7, 1),
            (0.7, 0),
            (3.4, 0),
            (3.4, 1),
            (3.7, 1),
            (3.7, 0),
            (4.6, 0),
        ]
    )
    figure.rectangle(
        (power_wave.paper_x(0.4), power_wave.paper_y(1)),
        size=(
            power_wave.paper_x(0.7) - power_wave.paper_x(0.4),
            power_wave.paper_y(0) - power_wave.paper_y(1),
        ),
        fill="gray",
        thickness=1,
    )
    figure.rectangle(
        (power_wave.paper_x(3.4), power_wave.paper_y(1)),
        size=(
            power_wave.paper_x(3.7) - power_wave.paper_x(3.4),
            power_wave.paper_y(0) - power_wave.paper_y(1),
        ),
        fill="gray",
        thickness=1,
    )
    figure.text(
        (power_wave.paper_x(0.85), power_wave.paper_y(0.9)), "250 W, 0.25 J", anchor="start"
    )
    figure.line(
        (power_wave.paper_x(0), power_wave.paper_y(0.1)),
        (power_wave.paper_x(4.6), power_wave.paper_y(0.1)),
        thickness=0.8,
        style="dashed",
    )
    figure.text((power_wave.paper_x(2.05), power_wave.paper_y(0.17)), "average 2.5 W")
    figure.arrow(
        (power_wave.paper_x(0.4), 76),
        (power_wave.paper_x(3.4), 76),
        thickness=0.6,
        both_ends=True,
        head_size=4,
    )
    figure.text((power_wave.paper_x(1.9), 87), "0.1 s")
    axes = Axes(
        figure,
        corner=(180, 9),
        size=(72, 63),
        x_range=(1e-5, 10),
        y_range=(1, 1e4),
        x_label="pulse length [s]",
        y_label="power [W]",
        x_ticks={1e-5: "10 µ", 1e-3: "1 m", 0.1: "0.1", 10: "10"},
        y_ticks={1: "1", 100: "100", 1e4: "10 k"},
        x_logarithmic=True,
        y_logarithmic=True,
    )
    axes.curve(lambda time: min(2000, max(3, 0.5 / time)))
    axes.dots([(1e-3, 250)])
    axes.text((0.004, 700), "limit", size=7.5, anchor="start")
