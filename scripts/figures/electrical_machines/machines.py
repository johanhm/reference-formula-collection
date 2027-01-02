"""Motors, generators and transformers: construction, limits and characteristic curves."""

from functools import partial
from math import cos, hypot, pi, radians, sin, tanh

from drawing import (
    Axes,
    Figure,
    Fill,
    LineStyle,
    Point,
    evenly_spaced,
    picture,
    polar_point,
)


def draw_ring_segment(
    figure: Figure,
    center: Point,
    *,
    radii: tuple[float, float],
    from_angle: float,
    to_angle: float,
    fill: Fill,
    thickness: float = 0.7,
) -> None:
    """Part of a ring between the inner and the outer radius; angles in degrees."""
    inner, outer = radii
    angles = evenly_spaced(from_angle, to_angle, 16)
    corners = [polar_point(center, outer, angle) for angle in angles]
    corners += [
        polar_point(center, inner, angle) for angle in evenly_spaced(to_angle, from_angle, 16)
    ]
    figure.polygon(corners, fill=fill, thickness=thickness)


def draw_direct_current_machine(figure: Figure, center: Point) -> None:
    x, y = center
    figure.circle(center, 24, fill="white", thickness=0.7)
    draw_ring_segment(figure, center, radii=(17.4, 24), from_angle=30, to_angle=150, fill="gray")
    draw_ring_segment(figure, center, radii=(17.4, 24), from_angle=210, to_angle=330, fill="white")
    figure.text((x, y - 18.5), "N", size=6.6, bold=True)
    figure.text((x, y + 23), "S", size=6.6, bold=True)
    figure.circle(center, 16, fill="gray")
    for angle in range(15, 375, 30):
        wire = polar_point(center, 12.8, angle)
        figure.circle(wire, 2, fill="white", thickness=0.6)
        if angle < 180:
            figure.dot(wire, radius=0.7)
        else:
            figure.cross(wire, size=2.4, thickness=0.5)
    figure.circle(center, 5, fill="white", thickness=0.8)
    for brush_x in (x - 8, x + 5):
        figure.rectangle((brush_x, y - 2), size=(3, 4), fill="black", thickness=0)


def draw_induction_rotor(figure: Figure, center: Point) -> None:
    for bar in range(16):
        figure.circle(polar_point(center, 14.2, 22.5 * bar), 1.5, fill="black", thickness=0)


def draw_surface_magnets(figure: Figure, center: Point) -> None:
    fills: tuple[Fill, ...] = ("black", "white", "black", "white")
    for index, fill in enumerate(fills):
        start = 90 * index
        draw_ring_segment(
            figure,
            center,
            radii=(13, 17),
            from_angle=start + 8,
            to_angle=start + 82,
            fill=fill,
            thickness=0.6,
        )


def draw_interior_magnets(figure: Figure, center: Point) -> None:
    """Four poles of two magnets in a V; white inside a black line is the opposite polarity."""
    for pole in range(4):
        for side in (-1, 1):
            inner_end = polar_point(center, 9, 90 * pole + 4 * side)
            outer_end = polar_point(center, 15.3, 90 * pole + 32 * side)
            figure.line(inner_end, outer_end, thickness=2.8)
            if pole % 2 == 0:
                # Invisible; kept so that the SVG stays the same.
                figure.line(inner_end, outer_end, thickness=0)
            else:
                figure.colored_line(inner_end, outer_end, color="white", thickness=1.6)


@picture()
def machine_types(figure: Figure) -> None:
    """Cross-sections of a DC motor, an induction motor and two kinds of magnet motors."""
    rotors = {
        "induction": draw_induction_rotor,
        "surface magnets": draw_surface_magnets,
        "interior magnets": draw_interior_magnets,
    }
    types = (
        ("DC motor", "brushes, simple"),
        ("induction", "robust, no magnets"),
        ("surface magnets", "smooth torque"),
        ("interior magnets", "wide speed range"),
    )
    for index, (name, strength) in enumerate(types):
        x, y = center = (33 + 65.4 * index, 36)
        figure.circle(center, 30, fill="light-gray")
        if name in rotors:
            figure.circle(center, 18.6, fill="white", thickness=0.7)
            for angle in range(15, 375, 30):
                winding = polar_point(center, 23.2, angle)
                figure.circle(winding, 2.6, fill="white", thickness=0.6)
            figure.circle(center, 17, fill="gray", thickness=0.8)
            rotors[name](figure, center)
            figure.circle(center, 4, fill="white", thickness=0.7)
        else:
            draw_direct_current_machine(figure, center)
        figure.text((x, y + 42), name, size=7.4, bold=True)
        figure.text((x, y + 52), strength, size=7, italic=True)


@picture()
def torque_and_power_limits(figure: Figure) -> None:
    """Constant torque up to the base speed, then falling torque at constant power (dashed)."""
    base_torque, base_speed = 200, 4000
    power = base_torque * 2 * pi * base_speed / 60 / 1000
    assert abs(power - 83.8) < 0.1

    def torque(speed: float) -> float:
        return base_torque if speed <= base_speed else base_torque * base_speed / speed

    axes = Axes(
        figure,
        x_range=(0, 12000),
        y_range=(0, 240),
        x_label="speed [rev/min]",
        y_label="T [N·m]",
        x_ticks={0: "0", 4000: "4000", 8000: "8000", 12000: "12 000"},
        y_ticks=(0, 100, 200),
    )
    axes.curve(torque)
    axes.curve(lambda speed: torque(speed) * speed / base_speed * 210 / base_torque, style="dashed")
    axes.vertical_line(base_speed, thickness=0.6, style="dotted")
    axes.text((300, 216), "current limit", anchor="start")
    above_base_speed = "voltage limit: weaken the field,\n*T* falls as 1 / *n*"
    axes.text((6600, 168), above_base_speed, anchor="start")
    axes.text((11900, 219), "power 84 kW (dashed)", anchor="end")
    axes.text((4150, 12), "base speed", anchor="start")


@picture()
def dc_machine(figure: Figure) -> None:
    """Torque falls in a straight line with speed; a lower voltage moves the line to the left."""
    motor_constant, resistance, load = 0.04, 0.5, 0.24

    def torque(speed: float, voltage: float) -> float:
        return motor_constant * (voltage - motor_constant * speed) / resistance

    axes = Axes(
        figure,
        x_range=(0, 320),
        y_range=(0, 1.1),
        x_label="speed ω [rad/s]",
        y_label="torque [N·m]",
        x_ticks=(0, 100, 200, 300),
        y_ticks=(0, 0.5, 1),
    )
    styles: dict[float, LineStyle] = {12: "solid", 8: "dashed", 4: "dotted"}
    for voltage, style in styles.items():
        no_load_speed = voltage / motor_constant
        axes.curve(partial(torque, voltage=voltage), to_x=no_load_speed, style=style)
        speed = (voltage - load * resistance / motor_constant) / motor_constant
        axes.dots([(speed, load)], radius=2)
    axes.horizontal_line(load, thickness=0.5)
    axes.text((296, 0.27), "load 0.24 N·m", anchor="end")
    axes.text((100, 0.73), "12 V (solid)", anchor="start")
    axes.text((10, 1.0), "start: 24 A, 0.96 N·m", anchor="start")
    axes.text((318, 0.4), "no load: *V* / *k*", anchor="end")
    axes.arrow((306, 0.37), (301, 0.02), thickness=0.6, head_size=4)
    axes.text((122, 0.1), "8 V", anchor="start")
    axes.text((22, 0.06), "4 V", anchor="start")


def phase_current(angle: float, number: int) -> float:
    """Current of phase 0, 1 or 2 at an electrical angle in degrees; its peak is 1."""
    return cos(radians(angle - 120 * number))


def draw_stator(figure: Figure, center: Point, angle: float) -> None:
    """Stator with the wires of three phases and the arrow of their common field."""
    x, y = center
    figure.circle(center, 18, fill="white")
    currents = [phase_current(angle, number) for number in range(3)]
    field_x = sum(i * cos(radians(120 * number)) for number, i in enumerate(currents))
    field_y = sum(i * sin(radians(120 * number)) for number, i in enumerate(currents))
    assert abs(hypot(field_x, field_y) - 1.5) < 1e-9
    for number, current in enumerate(currents):
        for towards_reader, wire_angle in ((current, 90), (-current, 270)):
            wire = polar_point(center, 14.6, 120 * number + wire_angle)
            figure.circle(wire, 2.4, fill="white", thickness=0.6)
            if towards_reader > 0.05:
                figure.dot(wire, radius=0.9)
            elif towards_reader < -0.05:
                figure.cross(wire, size=3.2, thickness=0.6)
    u, v = field_x / 1.5, field_y / 1.5
    figure.arrow((x - 7 * u, y + 7 * v), (x + 10.5 * u, y - 10.5 * v), thickness=1.6)
    figure.text((x, 63), f"{angle}°", size=7.3)


@picture()
def rotating_magnetic_field(figure: Figure) -> None:
    """Three currents over time and the field that they make together at three moments."""
    axes = Axes(
        figure,
        corner=(16, 9),
        size=(108, 58),
        x_range=(0, 360),
        y_range=(-1.15, 1.15),
        x_label="electrical angle ωt [°]",
        x_ticks=(0, 90, 180, 270, 360),
        y_ticks=(),
        grid=False,
    )
    axes.horizontal_line(0, thickness=0.5)
    styles: tuple[LineStyle, ...] = ("solid", "dashed", "dotted")
    for number, style in enumerate(styles):
        axes.curve(partial(phase_current, number=number), style=style)
    for index, angle in enumerate((0, 60, 120)):
        axes.vertical_line(angle, thickness=0.4)
        draw_stator(figure, (154 + 41 * index, 34), angle)
    figure.text((70, 5.5), "currents a (solid), b, c", size=7)
    figure.text((195, 77), "constant field, 1.5 times one phase,", size=7.2, italic=True)
    figure.text((195, 86), "turns with the current", size=7.2, italic=True)


@picture()
def induction_machine(figure: Figure) -> None:
    """Torque over speed: start, breakdown torque, rated point, and generator above 1500 rev/min."""
    breakdown_slip, synchronous_speed = 0.2, 1500

    def torque(speed: float) -> float:
        """Torque relative to the breakdown torque (Kloss formula)."""
        if speed == synchronous_speed:
            return 0
        slip = 1 - speed / synchronous_speed
        return 2 / (slip / breakdown_slip + breakdown_slip / slip)

    axes = Axes(
        figure,
        x_range=(0, 2700),
        y_range=(-1.2, 1.2),
        x_label="speed [rev/min]",
        y_label="T / T_b",
        x_ticks=(0, 500, 1000, 1500, 2000, 2500),
        y_ticks=(-1, 0, 1),
    )
    axes.curve(torque, steps=400)
    axes.horizontal_line(0, thickness=0.5)
    axes.vertical_line(synchronous_speed, thickness=0.6, style="dashed")
    axes.dots([(1200, 1), (0, torque(0)), (1455, torque(1455))], radius=2.2)
    axes.text((1120, 1.07), "breakdown torque", anchor="end")
    axes.text((40, 0.55), "start", anchor="start")
    axes.text((1400, 0.2), "rated: 3% slip", anchor="end")
    axes.text((1540, 0.72), "synchronous speed 1500", anchor="start")
    axes.text((700, -0.55), "motor, *s* > 0", bold=True)
    axes.text((2100, -0.45), "generator, *s* < 0", bold=True)


@picture()
def synchronous_motor_dq_frame(figure: Figure) -> None:
    """Rotor with the d and q axes, and the current limit with two voltage limits.

    The arrow on the right follows the currents with the most torque per ampere.
    """
    draw_rotor_with_axes(figure, (52, 46))
    draw_current_limits(figure)


def draw_rotor_with_axes(figure: Figure, center: Point) -> None:
    x, y = center
    figure.circle(center, 40, fill="light-gray")
    figure.circle(center, 28, fill="white", thickness=0.7)
    figure.circle(center, 26, fill="gray", thickness=0.8)
    draw_ring_segment(figure, center, radii=(20, 26), from_angle=-25, to_angle=85, fill="black")
    draw_ring_segment(figure, center, radii=(20, 26), from_angle=155, to_angle=265, fill="white")
    figure.arrow(center, polar_point(center, 46, 30), thickness=1.1)
    figure.arrow(center, polar_point(center, 46, 120), thickness=1.1)
    figure.text(polar_point((x, y - 1), 53, 30), "*d*", size=8.5)
    figure.text((x - 30, y - 38), "*q*", size=8.5)
    figure.arrow(center, polar_point(center, 34, 148), thickness=1.8)
    figure.text((x - 34, y - 21), "*i*_s", size=8, white_background=True)


def draw_current_limits(figure: Figure) -> None:
    """Plane of the currents i_d and i_q, all values relative to rated values."""
    d_inductance, q_inductance, magnet_flux = 0.55, 0.9, 0.55

    def on_paper(d_current: float, q_current: float) -> Point:
        return 222 + 82 * d_current, 76 - 62 * q_current

    def at_angle(size: float, angle: float) -> Point:
        return size * cos(radians(angle)), size * sin(radians(angle))

    def torque(size: float, angle: float) -> float:
        magnet_part = magnet_flux * size * sin(radians(angle))
        saliency = (d_inductance - q_inductance) * size * size
        return magnet_part + saliency * sin(radians(angle)) * cos(radians(angle))

    figure.arrow((118, 76), (258, 76), thickness=0.7)
    figure.arrow((222, 80), (222, 4), thickness=0.7)
    figure.text((253, 72), "*i*_d", size=8)
    figure.text((231, 9), "*i*_q", size=8)
    current_limit = [on_paper(*at_angle(1, angle)) for angle in evenly_spaced(76, 180, 60)]
    figure.polyline(current_limit, thickness=1.3)

    styles: dict[float, LineStyle] = {1.1: "dashed", 1.8: "dotted"}
    for speed, style in styles.items():
        voltage_limit: list[Point] = []
        for angle in evenly_spaced(0, 180, 160):
            d_current = (cos(radians(angle)) / speed - magnet_flux) / d_inductance
            q_current = sin(radians(angle)) / speed / q_inductance
            if -1.25 <= d_current <= 0.38:
                voltage_limit.append(on_paper(d_current, q_current))
        figure.polyline(voltage_limit, style=style)

    best_currents = [on_paper(0, 0)]
    for size in evenly_spaced(0.05, 1, 30):
        best_angle = max(evenly_spaced(90, 170, 320), key=partial(torque, size))
        best_currents.append(on_paper(*at_angle(size, best_angle)))
    figure.arrow_along(best_currents, thickness=1.4)
    figure.text((188, 91), "solid: current limit; dashed, dotted: voltage limit", size=7)
    figure.text((161, 52), "faster", size=7, italic=True)
    figure.arrow((163, 17), (163, 38), thickness=0.7, head_size=4)


@picture()
def transformer_and_saturation(figure: Figure) -> None:
    """Core with two windings and common flux, and the magnetization curve with its knee."""
    figure.rectangle((24, 14), size=(92, 66), fill="gray")
    figure.rectangle((42, 32), size=(56, 30), fill="white")
    for turn in range(6):
        y = 34 + 4.4 * turn
        figure.line((20, 36 + 4.4 * turn), (46, y), thickness=1.1)
    for turn in range(3):
        figure.line((94, 40 + 6 * turn), (120, 38 + 6 * turn), thickness=1.1)
    for y in (36, 58):
        figure.line((4, y), (20, y))
    for y in (38, 50):
        figure.line((120, y), (136, y))
    figure.rectangle((33, 23), size=(74, 48), thickness=0.8, style="dashed", corner_radius=6)
    figure.arrow((66, 23), (74, 23), thickness=0.8)
    figure.text((70, 11), "flux Φ", size=7.3)
    figure.text((6, 49), "*V*_1", size=8)
    figure.text((131, 47), "*V*_2", size=8)
    figure.text((33, 90), "*N*_1", size=8)
    figure.text((108, 90), "*N*_2", size=8)

    def flux_density(field: float) -> float:
        """B in tesla of typical electrical steel; the field is in kA/m."""
        return 1.62 * tanh(field / 0.16) + 0.16 * field

    axes = Axes(
        figure,
        corner=(172, 9),
        size=(82, 63),
        x_range=(0, 1.2),
        y_range=(0, 2),
        x_label="H [kA/m]",
        y_label="B [T]",
        x_ticks=(0, 0.5, 1),
        y_ticks=(0, 1, 2),
    )
    axes.curve(flux_density)
    axes.dots([(0.28, flux_density(0.28))], radius=2.2)
    axes.text((0.36, 1.25), "stay below\nthe knee", anchor="start")


@picture()
def transformer_equivalent_circuit(figure: Figure) -> None:
    """Series resistance and reactance of both windings, with the iron branch between them."""
    top, bottom = 24, 80
    figure.dot((6, top), radius=1.6)
    figure.line((6, top), (22, top))
    figure.zigzag((22, top), (46, top), teeth=4, amplitude=3)
    figure.coil((54, top), (80, top), turns=5, amplitude=3.4)
    figure.line((46, top), (54, top))
    figure.line((80, top), (176, top))
    figure.text((34, top - 8), "*R*_1", size=7.6)
    figure.text((67, top - 8), "*X*_1", size=7.6)

    figure.dot((108, top), radius=1.6)
    figure.line((108, top), (108, 38))
    figure.line((94, 38), (122, 38))
    figure.line((94, 38), (94, 42))
    figure.zigzag((94, 42), (94, 64), teeth=4, amplitude=3)
    figure.line((94, 64), (94, 68))
    figure.line((122, 38), (122, 42))
    figure.coil((122, 42), (122, 64), turns=4, amplitude=3.4)
    figure.line((122, 64), (122, 68))
    figure.line((94, 68), (122, 68))
    figure.line((108, 68), (108, bottom))
    figure.text((86, 56), "*R*_{Fe}", size=7.6, anchor="end")
    figure.text((131, 56), "*X*_m", size=7.6, anchor="start")

    figure.line((140, top), (146, top))
    figure.zigzag((146, top), (170, top), teeth=4, amplitude=3)
    figure.line((170, top), (178, top))
    figure.coil((178, top), (204, top), turns=5, amplitude=3.4)
    figure.line((204, top), (236, top))
    figure.text((158, top - 8), "*R*′_2", size=7.6)
    figure.text((191, top - 8), "*X*′_2", size=7.6)
    figure.rectangle((231, 38), size=(10, 26), fill="gray")
    figure.line((236, top), (236, 38))
    figure.line((236, 64), (236, bottom))
    figure.line((6, bottom), (236, bottom))
    figure.dot((6, bottom), radius=1.6)
    figure.text((8, 55), "*V*_1", size=8)
    figure.text((251, 54), "load", size=7)
    figure.arrow((208, 18), (226, 18), thickness=0.8, head_size=4)
    figure.text((217, 13), "*I*′_2", size=7.6)
    for x, loss in ((50, "copper loss"), (108, "iron loss, magnetizing"), (180, "copper loss")):
        figure.text((x, 91), loss, size=7, italic=True)
