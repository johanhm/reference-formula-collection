"""Alternating current: RMS values, impedance, phasors, resonance, power, phases and filters."""

from cmath import phase
from collections.abc import Callable
from functools import partial
from math import acos, cos, degrees, log10, pi, radians, sin, sqrt, tan

from drawing import WIDE, Axes, Figure, LineStyle, evenly_spaced, picture, polar_point
from drawing.circuits import Circuit
from drawing.waveforms import Waveform


def sine_wave(time: float) -> float:
    return sin(2 * pi * time)


def triangle_wave(time: float) -> float:
    return 1 - 4 * abs((time + 0.25) % 1 - 0.5)


def square_wave(time: float) -> float:
    return 1 if time % 1 < 0.5 else -1


def pulse_wave(time: float) -> float:
    return 1 if time % 1 < 0.25 else 0


@picture()
def rms_values(figure: Figure) -> None:
    """Sine, triangle, square and PWM wave with the same peak; dashed: their RMS values."""
    waveforms: tuple[tuple[str, Callable[[float], float], float, str], ...] = (
        ("sine", sine_wave, 1 / sqrt(2), "*V*_p/√2"),
        ("triangle", triangle_wave, 1 / sqrt(3), "*V*_p/√3"),
        ("square", square_wave, 1, "*V*_p"),
        ("PWM, *D* = 25%", pulse_wave, sqrt(0.25), "*V*_p√*D*"),
    )
    # Two samples around every jump keep the edges upright.
    jumps = [edge + step for edge in (0.25, 0.5, 1, 1.25, 1.5) for step in (-1e-6, 1e-6)]
    times = sorted({sample / 200 for sample in range(400)} | set(jumps))
    for index, (name, wave, rms, label) in enumerate(waveforms):
        mean_square = sum(wave((i + 0.5) / 4000) ** 2 for i in range(4000)) / 4000
        assert abs(sqrt(mean_square) - rms) < 1e-3
        left = 10 + 64 * index
        graph = Waveform(
            figure,
            corner=(left, 18),
            size=(48, 50),
            x_range=(0, 2),
            y_range=(-1.05, 1.05),
            axis_overhang=5,
        )
        graph.polyline([(time, wave(time)) for time in times])
        right, peak_y, rms_y = graph.paper_x(2), graph.paper_y(1), graph.paper_y(rms)
        label_y = peak_y - 4.7
        if name == "square":  # its RMS value is the peak: draw the line just above the curve
            rms_y, label_y = peak_y - 2.5, peak_y - 6
        figure.line((left, rms_y), (right, rms_y), thickness=0.8, style="dashed")
        figure.text((left + 26, label_y), label, size=7)
        figure.text((left + 24, 80), name)
    figure.text((131, 91), "dashed: RMS value", size=7, italic=True)


@picture()
def complex_impedance(figure: Figure) -> None:
    """R, jωL and 1/(jωC) as arrows in the complex plane, and their size over frequency."""
    axes = Axes(
        figure,
        corner=(150, 9),
        size=(102, 63),
        x_range=(1e4, 1e8),
        y_range=(0.1, 1000),
        x_label="frequency [Hz]",
        y_label="|*Z*| [Ω]",
        x_logarithmic=True,
        y_logarithmic=True,
    )

    def capacitor(frequency: float) -> float:
        return 1 / (2 * pi * frequency * 1e-7)

    assert abs(capacitor(1e6) - 1.59) < 0.01
    axes.curve(lambda frequency: 10, thickness=1)
    axes.curve(lambda frequency: 2 * pi * frequency * 1e-6)
    axes.curve(capacitor, style="dashed")
    axes.text((1.4e4, 14), "10 Ω", size=7.5, anchor="start")
    axes.text((1.8e7, 22), "1 µH", size=7.5, anchor="start")
    axes.text((2.6e5, 40), "100 nF", size=7.5, anchor="start")

    x, y = origin = (44, 48)
    figure.arrow((x - 10, y), (x + 66, y), thickness=0.6, head_size=4)
    figure.arrow((x, y + 40), (x, y - 40), thickness=0.6, head_size=4)
    figure.arrow(origin, (x + 40, y), thickness=1.4)
    figure.arrow(origin, (x, y - 32), thickness=1.4)
    figure.arrow(origin, (x, y + 24), thickness=1.4)
    figure.text((x + 40, y + 11), "*R*", size=8)
    figure.text((x - 5, y - 24), "j*ωL*", size=8, anchor="end")
    figure.text((x - 5, y + 22), "1/(j*ωC*)", size=8, anchor="end")
    figure.arrow(origin, (x + 40, y - 32), thickness=1.2, style="dashed")
    figure.line((x, y - 32), (x + 40, y - 32), thickness=0.5, style="dotted")
    figure.line((x + 40, y), (x + 40, y - 32), thickness=0.5, style="dotted")
    figure.text((x + 45, y - 32), "*Z* = *R* + j*ωL*", anchor="start")
    figure.text((x + 66, y - 4), "Re", size=7)
    figure.text((x + 5, y - 37), "Im", size=7, anchor="start")
    figure.arc(origin, 15, from_angle=0, to_angle=38.7, thickness=0.6)
    figure.text((x + 22, y - 5), "*θ*")


@picture()
def phasors(figure: Figure) -> None:
    """Two turning arrows and the waves that they draw; the current lags the voltage by 45°."""
    center, radius, current_radius = (46, 44), 36, 0.62 * 36
    x, y = center
    figure.circle(center, radius, thickness=0.5)
    figure.line((x - 42, y), (252, y), thickness=0.5)
    figure.line((x, 4), (x, 84), thickness=0.5)
    voltage_angle, current_angle = 60, 15
    voltage_tip = polar_point(center, radius, voltage_angle)
    current_tip = polar_point(center, current_radius, current_angle)
    figure.arrow(center, voltage_tip, thickness=1.5)
    figure.arrow(center, current_tip, thickness=1.5)
    figure.arc(center, 13, from_angle=current_angle, to_angle=voltage_angle, thickness=0.7)
    figure.text((x + 15, y - 12), "*θ*")
    figure.text((voltage_tip[0] + 5, voltage_tip[1] - 3.5), "*V*", size=8)
    figure.text((x + 26, y - 7.5), "*I*", size=8)
    figure.arc(center, radius + 5, from_angle=112, to_angle=150, thickness=0.8, arrow=True)
    figure.text((8, 10), "*ω*", size=8)

    left = 104

    def time_x(angle: float) -> float:
        return left + 146 * angle / (3.4 * pi)

    figure.arrow((left, y), (257, y), thickness=0.6, head_size=4)
    waves: tuple[tuple[float, float, LineStyle], ...] = (
        (radius, radians(voltage_angle), "solid"),
        (current_radius, radians(current_angle), "dashed"),
    )
    for amplitude, start_angle, style in waves:
        wave = [
            (time_x(t), y - amplitude * sin(start_angle + t))
            for t in evenly_spaced(0, 3.4 * pi, 200)
        ]
        figure.polyline(wave, thickness=1.3, style=style)
    for tip in (voltage_tip, current_tip):
        figure.line(tip, (left, tip[1]), thickness=0.5, style="dotted")

    voltage_peak = time_x(pi / 2 - radians(voltage_angle) + 2 * pi)
    current_peak = time_x(pi / 2 - radians(current_angle) + 2 * pi)
    figure.line((voltage_peak, y - radius), (voltage_peak, 86), thickness=0.5, style="dotted")
    figure.line(
        (current_peak, y - current_radius), (current_peak, 86), thickness=0.5, style="dotted"
    )
    figure.arrow((voltage_peak - 11, 85), (voltage_peak, 85), thickness=0.6, head_size=4)
    figure.arrow((current_peak + 11, 85), (current_peak, 85), thickness=0.6, head_size=4)
    figure.text((current_peak + 14, 87.5), "*θ*/*ω*", anchor="start")
    figure.text((voltage_peak + 8, 11), "*v*(*t*)", anchor="start")
    figure.text((current_peak + 11, 28), "*i*(*t*)", anchor="start")
    figure.text((voltage_peak - 14, 88), "current lags", size=7, anchor="end", italic=True)


@picture()
def series_resonance(figure: Figure) -> None:
    """Current in a series circuit peaks at f₀; a higher quality factor gives a sharper peak."""
    axes = Axes(
        figure,
        corner=(150, 9),
        size=(102, 63),
        x_range=(0.25, 4),
        y_range=(0, 1),
        x_label="frequency *f*/*f*_0",
        y_label="*I*/*I*_{max}",
        x_ticks={0.25: "¼", 0.5: "½", 1: "1", 2: "2", 4: "4"},
        y_ticks=(0, 0.5, 1),
        x_logarithmic=True,
    )

    def relative_current(frequency: float, quality: float) -> float:
        return 1 / sqrt(1 + (quality * (frequency - 1 / frequency)) ** 2)

    axes.curve(partial(relative_current, quality=2), style="dashed")
    axes.curve(partial(relative_current, quality=10))
    axes.text((1.75, 0.62), "*Q* = 2", size=7.5, anchor="start")
    axes.text((1.16, 0.9), "*Q* = 10", size=7.5, anchor="start")
    lower, upper = (sqrt(1 + 16) - 1) / 4, (sqrt(1 + 16) + 1) / 4
    half_power = 1 / sqrt(2)
    assert all(abs(relative_current(edge, 2) - half_power) < 1e-12 for edge in (lower, upper))
    axes.horizontal_line(half_power, from_x=lower, to_x=upper, style="dotted")
    axes.text((0.62, 0.75), "Δ*f*", size=7.5, anchor="end")

    circuit = Circuit(figure)
    circuit.part("alternating-voltage-source", (16, 20), (16, 72))
    circuit.part("resistor", (16, 20), (46, 20), "*R*")
    circuit.part("inductor", (46, 20), (84, 20), "*L*")
    circuit.part("capacitor", (84, 20), (84, 72), "*C*")
    circuit.wire((16, 72), (84, 72))
    figure.text((52, 42), "at *f*_0 the voltages of", size=7, italic=True)
    figure.text((52, 51), "*L* and *C* cancel", size=7, italic=True)


@picture()
def power_factor_correction(figure: Figure) -> None:
    """Power triangle before and after correction, and power that pulses at twice the frequency."""
    angle_before, angle_after = acos(0.7), acos(0.95)
    removed = tan(angle_before) - tan(angle_after)  # reactive power for each unit of real power
    assert abs(10 * removed - 6.92) < 0.01
    assert abs(10e3 * removed / (2 * pi * 50 * 230**2) - 416e-6) < 1e-6

    left, base, real_power = 12, 78, 62
    right = left + real_power
    top_before = base - real_power * tan(angle_before)
    top_after = base - real_power * tan(angle_after)
    figure.arrow((left, base), (right, base), thickness=1.4)
    figure.arrow((left, base), (right, top_before), thickness=1.2, style="dashed")
    figure.arrow((left, base), (right, top_after), thickness=1.4)
    figure.line((right, base), (right, top_after), thickness=1.2)
    figure.arrow((right + 9, top_before), (right + 9, top_after), thickness=1.2)
    figure.text((right + 13, base - 38), "*Q*_C", size=8, anchor="start")
    figure.text((right + 4, base - 7), "*Q*_2", size=8, anchor="start")
    figure.text((left + real_power / 2, base + 10), "*P*", size=8.5)
    figure.text((left + 24, base - 36), "*S*_1", size=8)
    figure.text((left + 47, base - 21), "*S*_2", size=8)
    figure.text((left + 32, base - 3), "*θ*_2", size=7)

    end = 4 * pi
    graph = Waveform(
        figure, corner=(132, 12), size=(116, 62), x_range=(0, end), y_range=(-1.2, 1.6)
    )
    times = evenly_spaced(0, end, 200)
    graph.polyline([(t, cos(t)) for t in times], thickness=0.8)
    power = [(t, 1.6 * cos(t) * cos(t - angle_before)) for t in evenly_spaced(0, end, 240)]
    graph.polyline(power, thickness=1.4)
    current = [(t, 0.7 * cos(t - angle_before)) for t in times]
    graph.polyline(current, thickness=0.8, style="dashed")
    mean_power = 0.8 * 0.7
    graph.line((0, mean_power), (end, mean_power), thickness=0.8, style="dotted")
    label = (graph.paper_x(end) + 6, graph.paper_y(mean_power) + 2.5)
    figure.text(label, "*P*", size=8, anchor="start")
    explanation = "*v* thin, *i* dashed, power *p* thick"
    figure.text((graph.paper_x(1.2), 86), explanation, size=7, anchor="start", italic=True)


@picture()
def three_phase_voltages(figure: Figure) -> None:
    """Star of three phase voltages, the longer line voltages dashed, and their three waves."""
    center = (52, 50)
    x, y = center
    tips = [polar_point(center, 31, angle) for angle in (90, -30, -150)]
    for tip, name, shift in zip(tips, ("L1", "L2", "L3"), ((0, -5), (9, 7), (-9, 7)), strict=True):
        figure.arrow(center, tip, thickness=1.4)
        figure.text((tip[0] + shift[0], tip[1] + shift[1]), name)
    figure.polygon(tips, thickness=0.8, style="dashed")
    figure.text((x + 2.5, y - 4), "*V*_p", anchor="start")
    figure.text((x + 26, y - 12), "*V*_L = √3 *V*_p", anchor="start")
    figure.text((x + 3, 91), "230 V to neutral, 400 V line to line", size=7, italic=True)

    graph = Waveform(
        figure, corner=(150, 8), size=(98, 66), x_range=(0, 4 * pi), y_range=(-1.05, 1.05)
    )
    styles: tuple[LineStyle, ...] = ("solid", "dashed", "dotted")
    for number, style in enumerate(styles):
        delay = 2 * pi * number / 3
        wave = [(t, cos(t - delay)) for t in evenly_spaced(0, 4 * pi, 200)]
        graph.polyline(wave, style=style)
    figure.text((200, 88), "phases 120° apart: sum is zero", size=7, italic=True)


def first_order_filter(frequency: float) -> complex:
    """Output over input at a frequency relative to the corner frequency."""
    return 1 / (1 + 1j * frequency)


def second_order_filter(frequency: float, damping: float) -> complex:
    return 1 / (1 - frequency * frequency + 2j * damping * frequency)


def in_decibels(response: complex) -> float:
    return 20 * log10(abs(response))


def draw_filter_circuits(figure: Figure) -> None:
    circuit = Circuit(figure)
    circuit.terminal((12, 16))
    circuit.part("resistor", (14, 16), (58, 16), "*R*")
    circuit.part("capacitor", (58, 16), (58, 42), "*C*")
    circuit.wire((58, 16), (80, 16))
    circuit.terminal((82, 16))
    circuit.connect((58, 16))
    circuit.ground((58, 42))
    figure.text((98, 34), "1st order", anchor="start", bold=True)

    circuit.terminal((12, 66))
    circuit.part("inductor", (14, 66), (58, 66), "*L*")
    circuit.part("capacitor", (58, 66), (58, 92), "*C*", label_side="left")
    circuit.wire((58, 66), (80, 66))
    circuit.part("resistor", (80, 66), (80, 92), "*R*")
    circuit.wire((80, 66), (94, 66))
    circuit.terminal((96, 66))
    circuit.connect((58, 66), (80, 66))
    circuit.ground((58, 92))
    circuit.ground((80, 92))
    figure.text((98, 84), "2nd order", anchor="start", bold=True)


@picture(size=WIDE)
def low_pass_filters(figure: Figure) -> None:
    """RC and RLC low-pass filter with gain and phase over frequency.

    Solid: first order, dashed: second order without a peak, dotted: second order with a peak.
    """
    draw_filter_circuits(figure)
    assert abs(in_decibels(first_order_filter(1)) + 3.01) < 0.001
    frequency_ticks: dict[float, str] = {0.01: "0.01", 0.1: "0.1", 1: "1", 10: "10", 100: "100"}
    gain = Axes(
        figure,
        corner=(178, 8),
        size=(150, 78),
        x_range=(0.01, 100),
        y_range=(-60, 20),
        x_label="frequency *f*/*f*_c",
        y_label="gain [dB]",
        x_ticks=frequency_ticks,
        y_ticks=(-60, -40, -20, 0, 20),
        x_logarithmic=True,
    )
    phase_shift = Axes(
        figure,
        corner=(384, 8),
        size=(145, 78),
        x_range=(0.01, 100),
        y_range=(-180, 0),
        x_label="frequency *f*/*f*_c",
        y_label="phase [°]",
        x_ticks=frequency_ticks,
        y_ticks=(-180, -135, -90, -45, 0),
        x_logarithmic=True,
    )

    def draw_response(
        response: Callable[[float], complex], *, thickness: float, style: LineStyle
    ) -> None:
        gain.curve(lambda f: in_decibels(response(f)), thickness=thickness, style=style)
        phase_shift.curve(lambda f: degrees(phase(response(f))), thickness=thickness, style=style)

    draw_response(first_order_filter, thickness=1.4, style="solid")
    flat, peaking = (partial(second_order_filter, damping=damping) for damping in (0.707, 0.15))
    draw_response(flat, thickness=1.25, style="dashed")
    draw_response(peaking, thickness=1.25, style="dotted")
    gain.dots([(1, -3.01)])
    phase_shift.dots([(1, -45), (1, -90)])
    gain.text((0.012, -12), "−3 dB at *f*_c", size=7.5, anchor="start")
    gain.text((0.55, 12), "*ζ* = 0.15", size=7.5, anchor="end")
    gain.text((6, -7), "−20 dB per decade", size=7.5, anchor="start")
    gain.text((4.4, -38), "−40 dB\nper decade", size=7.5, anchor="end")
    phase_shift.text((14, -70), "1st order", size=7.5, anchor="start")
    dampings = "*ζ* = 0.7 dashed\n*ζ* = 0.15 dotted"
    phase_shift.text((0.55, -120), dampings, size=7.5, anchor="end")
