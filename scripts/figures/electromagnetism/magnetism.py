"""Magnetic fields: Maxwell's equations, force, induction, inductors, cores and waves."""

from collections.abc import Callable
from math import cos, hypot, pi, sin, sqrt, tanh

from scipy.constants import epsilon_0, mu_0, speed_of_light

from drawing import WIDE, Axes, Figure, Point, evenly_spaced, picture, polar_point
from drawing.circuits import Circuit
from drawing.field_lines import mark_direction, trace_field_line
from drawing.waveforms import Waveform


@picture(size=WIDE)
def maxwells_equations(figure: Figure) -> None:
    """Four small pictures: a charge, a bar magnet, a growing B field and a current with its gap."""
    draw_charge_as_source(figure, (66, 50))
    draw_bar_magnet_with_closed_lines(figure, (201, 50))
    draw_growing_magnetic_field(figure, 337)
    draw_current_through_capacitor(figure, (474, 50))


def draw_charge_as_source(figure: Figure, charge: Point) -> None:
    for angle in range(0, -360, -30):
        start, end = polar_point(charge, 7, angle), polar_point(charge, 37, angle)
        figure.arrow(start, end, thickness=0.8, head_size=4.5)
    figure.labeled_circle(charge, "+", radius=7, fill="gray", text_size=9)
    figure.circle(charge, 23, style="dashed")
    figure.text((charge[0], 106), "charge is the source of *D*", italic=True)


def draw_bar_magnet_with_closed_lines(figure: Figure, center: Point) -> None:
    x, y = center
    south, north = (x - 24, y), (x + 24, y)
    picture_part = (x - 65, 3, x + 65, 97)

    def field(at_x: float, at_y: float) -> Point:
        cube_south = hypot(at_x - south[0], at_y - south[1]) ** 3 or 1
        cube_north = hypot(at_x - north[0], at_y - north[1]) ** 3 or 1
        return (
            (at_x - north[0]) / cube_north - (at_x - south[0]) / cube_south,
            (at_y - north[1]) / cube_north - (at_y - south[1]) / cube_south,
        )

    for angle in (62, 88, 116):
        for side in (-1, 1):
            start = polar_point(north, 7, side * angle)
            line = trace_field_line(field, start, inside=picture_part, stop_circles=[(south, 7)])
            figure.polyline(line, thickness=0.8)
            mark_direction(figure, line, size=4.5)
    for angle in (0, -32, 32):
        start = polar_point(north, 9, angle)
        line = trace_field_line(field, start, inside=picture_part, max_steps=22)
        figure.polyline(line, thickness=0.8)
        mark_direction(figure, line, part=0.8, size=4.5)
        mirrored = [(2 * x - line_x, line_y) for line_x, line_y in line]
        figure.polyline(mirrored, thickness=0.8)
        mark_direction(figure, mirrored[::-1], part=0.45, size=4.5)
    draw_bar_magnet(figure, (x - 32, y - 7), pole_size=(32, 14))
    figure.text((x, 106), "*B* lines are closed: no single poles", italic=True)


def draw_bar_magnet(figure: Figure, corner: Point, *, pole_size: tuple[int, int]) -> None:
    """South pole in white on the left, north pole in gray on the right."""
    (left, top), (width, height) = corner, pole_size
    figure.rectangle(corner, size=pole_size, fill="white")
    figure.rectangle((left + width, top), size=pole_size, fill="gray")
    baseline = top + height - 4
    figure.text((left + width // 2, baseline), "S", size=8.5, bold=True)
    figure.text((left + width + width // 2, baseline), "N", size=8.5, bold=True)


def draw_growing_magnetic_field(figure: Figure, center_x: float) -> None:
    figure.arrow((center_x, 90), (center_x, 8), thickness=3, head_size=9)
    figure.text((center_x + 8, 14), "*B* grows", anchor="start")
    for y, radius in ((66, 24), (48, 40), (30, 24)):
        depth = radius * 0.3
        figure.ellipse((center_x, y), radii=(radius, depth))
        front_x = center_x + radius * 0.1
        figure.arrowhead((front_x - 3, y + depth), (front_x - 7, y + depth))
        # The B arrow passes in front of the far side of the loop.
        figure.line((center_x, y - depth - 3), (center_x, y - depth + 3), thickness=3)
    figure.text((center_x + 44, 52), "*E*", size=8, anchor="start")
    figure.text((center_x, 106), "changing *B* makes an *E* loop", italic=True)


def draw_current_through_capacitor(figure: Figure, center: Point) -> None:
    """A wire with a capacitor; the same H loops go around the wire and around the gap."""
    x, y = center

    def half_loop(loop_x: float, from_angle: float, to_angle: float) -> list[Point]:
        angles = evenly_spaced(from_angle, to_angle, 30)
        return [(loop_x + 7 * cos(t), y + 24 * sin(t)) for t in angles]

    loops = (x - 36, x + 39)
    for loop_x in loops:
        figure.polyline(half_loop(loop_x, pi / 2, 3 * pi / 2))
        cut = f"M{loop_x - 11} {y}H{loop_x - 3}"  # the wire passes in front of this half
        figure.add_svg(f'<path d="{cut}" stroke="white" stroke-width="4"/>')
    figure.line((x - 58, y), (x - 9, y), thickness=1.6)
    figure.line((x + 9, y), (x + 58, y), thickness=1.6)
    for plate_x in (x - 9, x + 9):
        figure.ellipse((plate_x, y), radii=(5, 26), fill="gray")
    for height in (-14, 0, 14):
        start, end = (x - 4, y + height), (x + 5, y + height)
        figure.arrow(start, end, thickness=0.8, head_size=3.6)
    figure.text((x, 18), "*∂D*/*∂t*")
    figure.arrowhead((x - 28, y), (x - 20, y), size=6)
    figure.arrowhead((x + 20, y), (x + 28, y), size=6)
    figure.text((x - 50, y - 5), "*J*", size=8)
    for loop_x in loops:
        cut = f"M{loop_x + 7} {y - 3}V{y + 3}"  # this half passes in front of the wire
        figure.add_svg(f'<path d="{cut}" stroke="white" stroke-width="3.4"/>')
        figure.polyline(half_loop(loop_x, -pi / 2, pi / 2))
        figure.arrowhead((loop_x + 6.3, y + 9), (loop_x + 5.6, y + 14))
    figure.text((x + 52, 30), "*H*", size=8)
    figure.text((x, 106), "current or changing *D* makes an *H* loop", italic=True)


@picture()
def lorentz_force(figure: Figure) -> None:
    """A charge circles in a magnetic field; beside it the right-hand rule for v, B and F."""
    for x in range(14, 128, 19):
        for y in (12, 31, 50, 69, 86):
            figure.circle((x, y), 2.6, thickness=0.5)
            figure.cross((x, y), size=3.6, thickness=0.5)
    x, y, radius = 62, 47, 31
    charge_y = y + radius
    figure.circle((x, y), radius, thickness=1, style="dashed")
    figure.labeled_circle((x, charge_y), "+", radius=5, fill="gray", text_size=8)
    figure.arrow((x + 5, charge_y), (x + 40, charge_y), thickness=1.4)
    figure.arrow((x, charge_y - 5), (x, charge_y - 26), thickness=1.4)
    figure.text((x + 34, charge_y - 4), "*v*", size=8.5, white_background=True)
    figure.text((x - 6, charge_y - 17), "*F*", size=8.5, anchor="end", white_background=True)
    figure.arrow((x, y), polar_point((x, y), radius, 40), thickness=0.7)
    figure.text((x + 17, y - 5), "*r*", size=8)
    figure.text((134, 14), "*B* into\nthe page", size=7, anchor="start", italic=True)

    x, y = 192, 62
    figure.arrow((x, y), (x + 48, y), thickness=1.4)
    figure.arrow((x, y), (x - 24, y + 17), thickness=1.4)
    figure.arrow((x, y), (x, y - 46), thickness=1.4)
    figure.dot((x, y))
    figure.polyline([(x + 9, y), (x + 9, y - 9), (x, y - 9)], thickness=0.6)
    figure.text((x + 30, y + 10), "*v* or *I* (thumb)")
    figure.text((x - 27, y + 25), "*B* (index finger)")
    figure.text((x + 5, 22), "*F* (middle finger)", anchor="start")
    figure.text((x + 34, 91), "right hand", size=7, italic=True)


@picture()
def magnetic_field_of_currents(figure: Figure) -> None:
    """Circles around a straight wire, and the lines through and around a solenoid."""
    wire = (48, 45)
    for radius in (14, 23, 32, 41):
        figure.circle(wire, radius, thickness=0.8)
        for angle in (pi / 4, 5 * pi / 4):
            x, y = wire[0] + radius * cos(angle), wire[1] - radius * sin(angle)
            tail = (x + 3 * sin(angle), y + 3 * cos(angle))
            tip = (x - 2 * sin(angle), y - 2 * cos(angle))
            figure.arrowhead(tail, tip, size=4.5)
    figure.circle(wire, 5, fill="white", thickness=1.2)
    figure.dot(wire, radius=1.8)
    figure.text((53.5, 41), "*I*", anchor="start")
    figure.text((93, 14), "*B*", size=8)
    assert abs(mu_0 * 10 / (2 * pi * 0.01) - 2e-4) < 1e-9  # 10 A at 1 cm

    upper_y, axis_y, lower_y = 30, 45, 60
    turns_x = [134 + 88 * turn / 12 for turn in range(13)]

    def solenoid_field(x: float, y: float) -> Point:
        """Sum of the fields of all wires; the sign is the direction of the current."""
        field_x = field_y = 0.0
        for turn_x in turns_x:
            for turn_y, sign in ((upper_y, 1), (lower_y, -1)):
                distance_squared = (x - turn_x) ** 2 + (y - turn_y) ** 2 + 4
                field_x += sign * (y - turn_y) / distance_squared
                field_y -= sign * (x - turn_x) / distance_squared
        return field_x, field_y

    for offset in (-8, -4, 0, 4, 8):
        start, area = (178, axis_y + offset), (104, 4, 258, 86)
        forwards = trace_field_line(solenoid_field, start, inside=area)
        backwards = trace_field_line(solenoid_field, start, inside=area, backwards=True)
        figure.polyline([*backwards[::-1], *forwards], thickness=0.8)
        figure.arrowhead((176, axis_y + offset), (181, axis_y + offset), size=4.5)
    for x in turns_x:
        figure.circle((x, upper_y), 3, fill="white")
        figure.dot((x, upper_y), radius=1.1)
        figure.circle((x, lower_y), 3, fill="white")
        figure.cross((x, lower_y), size=4, thickness=0.6)
    figure.text((48, 91), "straight wire", size=7, italic=True)
    figure.text((178, 91), "solenoid: uniform inside, weak outside", size=7, italic=True)


@picture()
def electromagnetic_induction(figure: Figure) -> None:
    """A magnet moves into a coil with a voltmeter; the voltage is largest where flux is steepest."""
    draw_bar_magnet(figure, (8, 34), pole_size=(25, 15))
    figure.arrow((14, 26), (48, 26), thickness=1.3)
    figure.text((31, 21), "*v*", size=8.5)
    for start_y, end_y in ((36, 32), (41, 41), (46, 50)):
        figure.arrow((60, start_y), (83, end_y), thickness=0.7, style="dashed", head_size=4)
    for turn in range(6):
        x = 88 + 6 * turn
        angles = evenly_spaced(-pi / 2, 3 * pi / 2, 30)
        points = [(x + 3 * cos(t) + 1.0 * t, 41 - 20 * sin(t)) for t in angles]
        figure.polyline(points, thickness=1)
    circuit = Circuit(figure)
    circuit.wire((86.4, 61), (86.4, 78), (98, 78))
    circuit.wire((125, 61), (125, 78), (112, 78))
    circuit.part("voltmeter", (96, 78), (116, 78))
    figure.text((106, 13), "*N* turns")

    times = evenly_spaced(0, 4 * pi, 120)
    flux = Waveform(
        figure,
        corner=(170, 8),
        size=(78, 32),
        x_range=(0, 4 * pi),
        y_range=(-1.1, 1.1),
        label="*Φ*",
    )
    flux.polyline([(t, cos(t)) for t in times])
    voltage = Waveform(
        figure,
        corner=(170, 48),
        size=(78, 32),
        x_range=(0, 4 * pi),
        y_range=(-1.1, 1.1),
        label="*e*",
    )
    voltage.polyline([(t, sin(t)) for t in times])
    for time in (pi / 2, pi):
        x = flux.paper_x(time)
        figure.line((x, 8), (x, 82), thickness=0.6, style="dotted")
    figure.text((209, 91), "steepest flux, largest voltage", size=7, italic=True)
    figure.text((256, 72), "*t*")


@picture()
def inductor_energy(figure: Figure) -> None:
    """A long coil with its flux; the stored energy is the area under the flux–current line."""

    def half_turn(turn: int, from_angle: float, to_angle: float) -> list[Point]:
        x = 24 + 10 * turn
        return [
            (x + 5 * cos(t) + 10 * (t + pi / 2) / (2 * pi) - 5, 42 - 19 * sin(t))
            for t in evenly_spaced(from_angle, to_angle, 14)
        ]

    for turn in range(9):
        figure.polyline(half_turn(turn, -pi / 2, pi / 2), thickness=1.1)
        figure.polyline(half_turn(turn, pi / 2, 3 * pi / 2), thickness=0.7, style="dashed")
    figure.arrow((2, 42), (132, 42), thickness=1.2, head_size=6)
    figure.text((130, 37), "*Φ*", size=8.5)
    figure.line((19, 61), (19, 78), thickness=1.1)
    figure.line((109, 61), (109, 78), thickness=1.1)
    figure.arrowhead((19, 78), (19, 73.5))
    figure.text((11, 78), "*I*", size=8)
    figure.arrow((19, 70), (109, 70), thickness=0.7, both_ends=True)
    figure.text((64, 79), "length *l*, *N* turns")
    figure.text((64, 15), "area *A*")

    axes = Axes(
        figure,
        corner=(178, 14),
        size=(70, 58),
        x_range=(0, 1),
        y_range=(0, 1),
        x_label="current *I*",
        y_label="linkage *NΦ*",
        x_ticks=(),
        y_ticks=(),
    )
    axes.fill_area([(0, 0), (0.8, 0.8)])
    axes.curve(lambda current: current)
    axes.vertical_line(0.8, to_y=0.8, style="dashed")
    axes.text((0.52, 0.16), "½ *LI* ^2", size=7.5)
    axes.text((0.5, 0.64), "slope *L*", size=7.5, anchor="end")
    figure.text((165, 45), "", size=7)  # empty; kept so that the SVG stays the same


@picture()
def magnetic_circuit_with_gap(figure: Figure) -> None:
    """Winding and flux path in a core with an air gap; beside it the hysteresis loop."""
    core_outline = "M40 10H128V82H40ZM56 26V66H112V26Z"
    figure.path(core_outline, fill="gray")
    # The same core again; kept, like two more invisible marks below, so that the SVG stays the same.
    figure.add_svg(
        f'<path d="{core_outline}" fill="#ddd" fill-rule="evenodd" stroke="black"'
        ' stroke-width=".9"/>'
    )
    figure.rectangle((110, 42), size=(20, 8), fill="white", thickness=0)
    figure.line((112, 42), (128, 42))
    figure.line((112, 50), (128, 50))
    figure.polyline([(48, 18), (120, 18), (120, 40)], thickness=0.8, style="dashed")
    figure.polyline([(120, 52), (120, 74), (48, 74), (48, 18)], thickness=0.8, style="dashed")
    figure.arrowhead((80, 18), (87, 18))
    figure.arrowhead((87, 74), (80, 74))
    figure.text((84, 15.5), "", size=7)  # invisible
    figure.text((84, 37), "*Φ*", size=8.5)
    figure.arrow((84, 32), (84, 23), thickness=0.01, head_size=0.01)  # invisible
    for turn in range(6):
        y = 28 + 7 * turn
        figure.line((37, y + 3), (59, y - 1), thickness=1.6)
    figure.line((12, 31), (37, 31), thickness=1.1)
    figure.line((12, 66), (37, 66), thickness=1.1)
    figure.arrow((14, 31), (27, 31), thickness=1.1)
    figure.text((20, 26), "*I*", size=8)
    figure.text((20, 51), "*N*", size=8)
    figure.arrow((136, 33), (136, 42), thickness=0.7, head_size=4)
    figure.arrow((136, 59), (136, 50), thickness=0.7, head_size=4)
    figure.text((140, 49), "gap *g*", anchor="start")
    draw_hysteresis_loop(figure, (212, 42))


def draw_hysteresis_loop(figure: Figure, origin: Point) -> None:
    x, y = origin
    coercivity, steepness = 0.26, 2.6

    def rising_branch(h: float) -> float:
        """B for growing H, shifted so that both branches meet at H = ±1."""
        missing_at_end = 1 - tanh(steepness * (1 - coercivity))
        missing_at_start = 1 - tanh(steepness * (1 + coercivity))
        return (
            tanh(steepness * (h - coercivity))
            + missing_at_end * (h + 1) / 2
            - missing_at_start * (1 - h) / 2
        )

    figure.arrow((x - 42, y), (x + 46, y), thickness=0.6, head_size=4)
    figure.arrow((x, y + 38), (x, y - 38), thickness=0.6, head_size=4)
    figure.text((x + 44, y + 9), "*H*", size=8)
    figure.text((x - 5, y - 33), "*B*", size=8, anchor="end")
    rising = [(h, rising_branch(h)) for h in evenly_spaced(-1, 1, 60)]
    loop = [(x + 36 * h, y - 31 * b) for h, b in rising]
    loop += [(x - 36 * h, y + 31 * b) for h, b in rising]
    figure.polygon(loop, fill="light-gray", thickness=1.2)
    figure.line((x - 42, y), (x + 40, y), thickness=0.6)
    figure.line((x, y + 38), (x, y - 34), thickness=0.6)

    remanence_y = y + 31 * min(rising, key=lambda point: abs(point[0]))[1]
    coercivity_x = x + 36 * min(rising, key=lambda point: abs(point[1]))[0]
    figure.dot((x, remanence_y))
    figure.dot((coercivity_x, y))
    figure.text((x - 4, remanence_y - 2), "*B*_r", anchor="end")
    figure.text((coercivity_x + 4, y + 10), "*H*_c", anchor="start")
    figure.text((x, 90), "area = loss per cycle", size=7, italic=True)


@picture()
def plane_electromagnetic_wave(figure: Figure) -> None:
    """E (upright) and H (lying) waves in phase, at right angles, moving along S."""
    assert abs(sqrt(mu_0 / epsilon_0) - 376.73) < 0.01
    assert abs(1 / sqrt(mu_0 * epsilon_0) - speed_of_light) < 1
    wavelength = 88

    def in_space(distance: float, electric: float = 0, magnetic: float = 0) -> Point:
        """Paper position in a view from the side, with the H direction towards the reader."""
        return 22 + 1.0 * distance - 0.52 * magnetic, 47 - electric + 0.42 * magnetic

    def electric_point(distance: float, value: float) -> Point:
        return in_space(distance, electric=value)

    def magnetic_point(distance: float, value: float) -> Point:
        return in_space(distance, magnetic=value)

    figure.arrow(in_space(-14), in_space(226), thickness=0.8)
    figure.text((250, 57), "*S*", size=8.5)
    waves: tuple[tuple[float, Callable[[float, float], Point], float], ...] = (
        (34, electric_point, 1.3),
        (38, magnetic_point, 1.1),
    )
    for amplitude, to_paper, thickness in waves:
        wave = [
            to_paper(z, amplitude * sin(2 * pi * z / wavelength))
            for z in evenly_spaced(0, 2 * wavelength, 120)
        ]
        figure.polyline(wave, thickness=thickness)
        for z in evenly_spaced(0, 2 * wavelength, 32):
            value = amplitude * sin(2 * pi * z / wavelength)
            if abs(value) > 6:
                figure.arrow(in_space(z), to_paper(z, value), thickness=0.6, head_size=3.4)

    electric_peak = electric_point(wavelength / 4, 34)
    magnetic_peak = magnetic_point(wavelength / 4, 38)
    figure.text((electric_peak[0], electric_peak[1] - 4), "*E*", size=8.5)
    figure.text((magnetic_peak[0] - 7, magnetic_peak[1] + 8), "*H*", size=8.5)
    start_x, end_x = in_space(0)[0], in_space(wavelength)[0]
    figure.arrow((start_x, 88), (end_x, 88), thickness=0.6, both_ends=True, head_size=4)
    for x in (end_x, start_x):
        figure.line((x, 50), (x, 90), thickness=0.5, style="dotted")
    figure.text((in_space(wavelength * 0.3)[0], 85), "*λ*", size=8.5)
    figure.text((212, 22), "direction = *E* × *H*", size=7, italic=True)
