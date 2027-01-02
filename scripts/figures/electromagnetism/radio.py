"""Radio and radar: decibels, antennas, path loss, radar, noise and modulation."""

from collections.abc import Callable
from math import cos, log10, pi, sin, sqrt

import numpy as np
from scipy.constants import speed_of_light
from scipy.special import erfc

from drawing import Axes, Figure, LineStyle, evenly_spaced, picture, with_minus_sign


@picture()
def decibels_and_power_ratios(figure: Figure) -> None:
    """One scale from −30 dB to +30 dB with the power ratio below every mark."""
    figure.line((24, 46), (244, 46))
    for decibels in range(-30, 31, 10):
        x = 134 + decibels * 3.4
        figure.line((x, 43), (x, 49), thickness=0.8)
        label = with_minus_sign(f"{decibels:+d}") if decibels else "0"
        figure.text((x, 38), label)
        figure.text((x, 60), f"{10 ** (decibels / 10):g}")
    figure.text((134, 24), "decibels [dB]", bold=True)
    figure.text((134, 74), "power ratio", bold=True)
    figure.text((134, 90), "+3 dB ≈ ×2 power;  +6 dB ≈ ×2 voltage;  +20 dB = ×10 voltage")


@picture()
def antenna_pattern(figure: Figure) -> None:
    """Radiation pattern with one strong beam and small side lobes, against a point source."""
    antenna = (52, 48)
    figure.dot(antenna, radius=2.5)
    figure.circle(antenna, 22, thickness=0.7, style="dashed")

    def reach(angle: float) -> float:
        in_beam = cos(angle) > 0
        return (44 * abs(cos(angle)) ** 4 if in_beam else 10 * abs(cos(3 * angle))) * 1.6

    pattern = [
        (antenna[0] + reach(t) * cos(t), antenna[1] - reach(t) * sin(t))
        for t in evenly_spaced(0, 2 * pi, 200)
    ]
    figure.polyline(pattern, thickness=1.2)
    figure.arrow(antenna, (128, 48), thickness=0.7)
    for y, explanation in (
        (24, "dashed: ideal point source, gain 1 (0 dBi)"),
        (44, "solid: same power, focused into a beam"),
        (64, "side lobes to the back and sides"),
        (84, "half-wave dipole: 2.15 dBi"),
    ):
        figure.text((136, y), explanation, anchor="start")


@picture()
def path_loss(figure: Figure) -> None:
    """Loss over distance for three radio bands: higher frequency, more loss."""
    axes = Axes(
        figure,
        x_range=(1, 1e4),
        y_range=(20, 140),
        x_label="distance [m]",
        y_label="path loss [dB]",
        x_ticks={10.0**power: f"10^{power}" if power else "1" for power in range(5)},
        y_ticks=(40, 80, 120),
        x_logarithmic=True,
    )

    def loss_at(gigahertz: float) -> Callable[[float], float]:
        def loss(distance: float) -> float:
            return 20 * log10(4 * pi * distance * gigahertz * 1e9 / speed_of_light)

        return loss

    low_band = loss_at(0.868)
    axes.curve(low_band)
    axes.text((70, low_band(70) - 14), "868 MHz", anchor="start")
    other_bands: list[tuple[float, str, LineStyle]] = [
        (2.4, "2.4 GHz", "dashed"),
        (77, "77 GHz", "dotted"),
    ]
    for gigahertz, name, style in other_bands:
        loss = loss_at(gigahertz)
        axes.curve(loss, style=style)
        axes.text((70, loss(70) + 8), name, anchor="end")


@picture()
def radar_echo(figure: Figure) -> None:
    """Waves from a radar to a car and the weaker echo back: both ways lose with 1/R²."""
    figure.polygon([(20, 34), (34, 26), (34, 58), (20, 50)], fill="gray")
    figure.text((26, 74), "radar")
    for radius in (18, 34, 50):
        figure.arc((40, 42), radius, from_angle=-24, to_angle=24, thickness=0.8)
    figure.rectangle((196, 32), size=(34, 14), fill="dark-gray", corner_radius=4)
    figure.rectangle((203, 24), size=(18, 9), fill="gray", corner_radius=3)
    for wheel_x in (203, 223):
        figure.dot((wheel_x, 48), radius=4)
    for radius in (14, 28):
        figure.arc((194, 40), radius, from_angle=156, to_angle=204, thickness=0.6, style="dashed")
    figure.arrow((100, 66), (150, 66))
    figure.text((125, 62), "power falls as 1/*R*^2")
    figure.arrow((150, 80), (100, 80), style="dashed")
    figure.text((125, 91), "echo falls by another 1/*R*^2")
    figure.text((213, 68), "target, area σ")


@picture()
def fmcw_radar(figure: Figure) -> None:
    """Frequency sweeps over time and their delayed echo; the gap between them is f_b."""
    axes = Axes(
        figure,
        corner=(34, 9),
        size=(128, 63),
        x_range=(0, 3),
        y_range=(0, 1.15),
        x_label="time",
        y_label="frequency",
        x_ticks=(),
        y_ticks=(),
    )
    for sweep in range(3):
        axes.polyline([(sweep, 0), (sweep + 1, 1)], thickness=1.3)
        echo = [(sweep + 0.16, 0), (sweep + 1, 0.84)]
        axes.polyline(echo, thickness=1, style="dashed")
    axes.arrow((1.62, 0.62), (1.62, 0.46), both_ends=True, head_size=3)
    axes.text((1.5, 0.06), "*f*_b ∝ distance", size=7.5, white_background=True)
    figure.text((174, 22), "solid: sent sweep", anchor="start")
    figure.text((174, 36), "dashed: echo", anchor="start")
    figure.text((174, 56), "phase change from sweep\nto sweep gives the speed", anchor="start")


@picture()
def phased_array(figure: Figure) -> None:
    """Antenna elements with growing phase shift send a tilted wave front, here to 20 degrees."""
    for element in range(6):
        x = 22 + 14 * element
        figure.line((x, 74), (x, 62), thickness=1.1)
        figure.polygon([(x - 4, 58), (x + 4, 58), (x, 64)], fill="white")
        phase_shift = {0: "0", 1: "φ"}.get(element, f"{element}φ")
        figure.text((x, 84), phase_shift, size=7)
    for front in range(3):
        start, end = (20 + 7 * front, 50 - 13 * front), (98 + 7 * front, 32 - 13 * front)
        figure.line(start, end, thickness=0.8, style="dashed")
    figure.arrow((62, 40), (72, 8), thickness=1.2)

    elements, sine_of_beam = 8, sin(pi / 9)

    def gain(angle: float) -> float:
        """Gain in dB relative to the beam, for elements half a wavelength apart."""
        offset = sin(angle * pi / 180) - sine_of_beam
        ratio = sin(elements * pi / 2 * offset) / (elements * sin(pi / 2 * offset) + 1e-12)
        return max(20 * log10(max(abs(ratio), 1e-3)), -30)

    axes = Axes(
        figure,
        corner=(150, 9),
        size=(102, 63),
        x_range=(-90, 90),
        y_range=(-30, 0),
        x_label="angle [°]",
        x_ticks=(-90, 0, 90),
        y_ticks=(-20, 0),
    )
    axes.curve(gain, thickness=1, steps=600)
    axes.text((-86, -5), "beam at 20°", anchor="start")


@picture()
def noise_figure_of_chain(figure: Figure) -> None:
    """Amplifier, filter and mixer in a row: the total noise figure barely grows after the first."""
    stages = (
        ("amplifier", "+20 dB", "1.0 dB", "1.0 dB"),
        ("filter", "−2 dB", "2.0 dB", "1.0 dB"),
        ("mixer", "−7 dB", "7.0 dB", "1.3 dB"),
    )
    for index, (name, gain, noise_figure, total) in enumerate(stages):
        x = 14 + 70 * index
        is_first = index == 0
        figure.arrow((x, 38), (x + 20, 38))
        figure.labeled_box(
            (x + 20, 24),
            name,
            size=(50, 28),
            fill="gray" if is_first else "white",
            text_size=8,
            bold=is_first,
        )
        figure.text((x + 45, 17), f"gain {gain}")
        figure.text((x + 45, 64), f"NF {noise_figure}")
        figure.text((x + 45, 80), f"total {total}", bold=True)
    figure.arrow((224, 38), (248, 38))


def normal_tail(x: float) -> float:
    """Probability that normal noise is larger than x standard deviations."""
    return 0.5 * erfc(x / sqrt(2))


@picture()
def digital_modulation(figure: Figure) -> None:
    """Received 16-QAM points with noise, and bit error rates of QPSK and 16-QAM."""
    random = np.random.default_rng(1)
    constellation = Axes(
        figure,
        corner=(30, 6),
        size=(66, 66),
        x_range=(-4.4, 4.4),
        y_range=(-4.4, 4.4),
        x_label="I",
        x_ticks=(),
        y_ticks=(),
    )
    received = [
        (in_phase + random.normal(0, 0.22), quadrature + random.normal(0, 0.22))
        for in_phase in (-3, -1, 1, 3)
        for quadrature in (-3, -1, 1, 3)
        for _ in range(7)
    ]
    constellation.dots(received, radius=0.7)
    figure.text((24, 39), "Q")

    axes = Axes(
        figure,
        corner=(146, 6),
        size=(106, 66),
        x_range=(0, 20),
        y_range=(1e-6, 1),
        x_label="E_b/N_0 [dB]",
        x_ticks=(0, 5, 10, 15, 20),
        y_ticks={1: "1", 1e-2: "10^{−2}", 1e-4: "10^{−4}", 1e-6: "10^{−6}"},
        y_logarithmic=True,
    )
    axes.curve(lambda decibels: normal_tail(sqrt(2 * 10 ** (decibels / 10))))
    axes.curve(
        lambda decibels: 0.75 * normal_tail(sqrt(0.8 * 10 ** (decibels / 10))), style="dashed"
    )
    axes.text((6.8, 1e-5), "QPSK", anchor="end")
    axes.text((12.5, 1e-2), "16-QAM", anchor="start")
