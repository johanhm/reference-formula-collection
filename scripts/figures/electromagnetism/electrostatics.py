"""Charges at rest: force, field lines, flux, potential, capacitors and field energy."""

from functools import partial
from math import atan, cos, degrees, exp, hypot, pi, radians, sin, tan

from scipy.constants import epsilon_0, mu_0

from drawing import Axes, Figure, Point, evenly_spaced, picture, polar_point
from drawing.circuits import Circuit
from drawing.field_lines import mark_direction, trace_field_line


@picture()
def coulombs_law(figure: Figure) -> None:
    """Two positive charges push each other apart; the force falls with the square of distance."""
    left, right = (46, 40), (120, 40)
    figure.arrow(left, (12, 40), thickness=1.3)
    figure.arrow(right, (154, 40), thickness=1.3)
    for charge in (left, right):
        figure.labeled_circle(charge, "+", radius=8, fill="gray", text_size=10)
    figure.text((46, 26), "*q*_1", size=8)
    figure.text((120, 26), "*q*_2", size=8)
    figure.text((18, 34), "*F*_{21}", size=8)
    figure.text((146, 34), "*F*_{12}", size=8)
    figure.arrow((56, 40), (78, 40))
    figure.text((68, 35.5), "*r̂*", size=8)
    for x, _ in (left, right):
        figure.line((x, 50), (x, 66), thickness=0.5)
    figure.arrow((46, 62), (120, 62), thickness=0.7, both_ends=True)
    figure.text((83, 58.5), "*r*", size=8)
    figure.text((83, 82), "equal and opposite forces", size=7, italic=True)

    def force(distance: float) -> float:
        """Force in newton between two charges of 1 µC; the distance is in meters."""
        return 1e-12 / (4 * pi * epsilon_0 * distance * distance)

    assert abs(force(1) - 8.99e-3) < 1e-5
    axes = Axes(
        figure,
        corner=(188, 14),
        size=(66, 54),
        x_range=(0, 0.5),
        y_range=(0, 4),
        x_label="*r* [m]",
        y_label="*F* [N]",
        x_ticks=(0, 0.25, 0.5),
        y_ticks=(0, 2, 4),
    )
    axes.curve(force, from_x=0.04743, to_x=0.5)
    axes.text((0.17, 2.6), "∝ 1/*r*^2", size=7.5, anchor="start")


def draw_field_of_two_charges(figure: Figure, center_x: float, *, right_charge: int) -> None:
    """Field lines of a charge +1 and a second charge, with dashed lines of equal potential."""
    left, right = (center_x - 24, 45), (center_x + 24, 45)
    picture_half = (center_x - 62, 3, center_x + 62, 87)
    unlike_charges = right_charge < 0

    def field(x: float, y: float) -> Point:
        cube_left = hypot(x - left[0], y - left[1]) ** 3 or 1
        cube_right = hypot(x - right[0], y - right[1]) ** 3 or 1
        return (
            (x - left[0]) / cube_left + right_charge * (x - right[0]) / cube_right,
            (y - left[1]) / cube_left + right_charge * (y - right[1]) / cube_right,
        )

    for angle in range(-15, -360, -30):
        for charge in (left,) if unlike_charges else (left, right):
            line = trace_field_line(
                field,
                polar_point(charge, 6, angle),
                inside=picture_half,
                stop_circles=[(right, 6)] if unlike_charges else [],
            )
            figure.polyline(line, thickness=0.8)
            mark_direction(figure, line, part=0.5 if len(line) < 90 else 0.3, size=4.2)
        if unlike_charges:
            incoming = trace_field_line(
                field,
                polar_point(right, 6, angle),
                inside=picture_half,
                backwards=True,
                stop_circles=[(left, 6)],
            )
            comes_from_outside = hypot(incoming[-1][0] - left[0], incoming[-1][1] - left[1]) > 7
            if comes_from_outside:
                figure.polyline(incoming, thickness=0.8)
                mark_direction(figure, incoming[::-1], part=0.7, size=4.2)

    for distance in (10, 16):
        for start_x in (left[0] + distance, right[0] - distance):
            equipotential = trace_field_line(
                field, (start_x, 45), inside=picture_half, step=0.5, max_steps=2000, across=True
            )
            figure.polyline(equipotential, thickness=0.8, style="dashed")
    if unlike_charges:
        figure.line((center_x, 3), (center_x, 87), thickness=0.8, style="dashed")
    figure.labeled_circle(left, "+", radius=6, fill="gray", text_size=9)
    sign = "−" if unlike_charges else "+"
    figure.labeled_circle(right, sign, radius=6, fill="gray", text_size=9)


@picture()
def electric_field_lines(figure: Figure) -> None:
    """Field lines from plus to minus (left) and of two equal charges that repel (right).

    The dashed lines of equal potential cross the field lines at right angles.
    """
    draw_field_of_two_charges(figure, 66, right_charge=-1)
    draw_field_of_two_charges(figure, 196, right_charge=1)


@picture()
def gauss_law(figure: Figure) -> None:
    """Three closed surfaces: flux comes out only where a charge is inside."""
    charge = (62, 45)
    for angle in range(-15, -360, -30):
        start, end = polar_point(charge, 6, angle), polar_point(charge, 41, angle)
        figure.arrow(start, end, thickness=0.8, head_size=4.5)
    figure.labeled_circle(charge, "+", radius=6, fill="gray", text_size=9)
    figure.circle(charge, 25, thickness=1.2, style="dashed")
    figure.text((24, 11), "*S*_1", size=8, white_background=True)

    figure.ellipse((130, 45), radii=(17, 24), thickness=1.2, style="dashed")
    for height in (-9, 0, 9):
        start, end = (107, 45 + height * 0.66), (154, 45 + height * 1.45)
        figure.arrow(start, end, thickness=0.8, head_size=4.5)
    figure.text((146, 20), "*S*_2", size=8)
    figure.text((62, 90.5), "charge inside: flux *Q*", size=7, italic=True)
    figure.text((140, 81), "no charge inside:\nin = out", size=7, italic=True)

    figure.line((182, 45), (256, 45), thickness=2.2)
    figure.ellipse((196, 45), radii=(6, 20), style="dashed")
    figure.ellipse((242, 45), radii=(6, 20))
    figure.line((196, 25), (242, 25))
    figure.line((196, 65), (242, 65))
    for x in (206, 219, 232):
        figure.arrow((x, 43), (x, 13), thickness=0.8, head_size=4.5)
        figure.arrow((x, 47), (x, 77), thickness=0.8, head_size=4.5)
    figure.text((250, 17), "*E*(*r*)")
    figure.text((253, 56), "*λ*", size=8)
    figure.text((219, 88), "wire: cylinder as surface", size=7, italic=True)


@picture()
def electric_potential(figure: Figure) -> None:
    """Charged metal sphere: constant potential and no field inside, both fall outside."""
    axes = Axes(
        figure,
        x_range=(0, 5),
        y_range=(0, 1.15),
        x_label="distance from the center *r*/*R*",
        y_label="relative value",
        y_ticks=(0, 0.5, 1),
    )
    sphere_width = axes.paper_x(1) - axes.paper_x(0)
    figure.rectangle(
        (axes.paper_x(0), axes.top),
        size=(sphere_width, axes.height),
        fill="light-gray",
        thickness=0,
    )
    axes.vertical_line(1, style="dashed")
    outside = evenly_spaced(1, 5, 80)
    axes.polyline([(0, 1), (1, 1), *((r, 1 / r) for r in outside)])
    axes.polyline([(0, 0), (1, 0), (1, 1), *((r, 1 / r**2) for r in outside)], style="dashed")
    axes.text((2.15, 0.84), "solid: potential *V* ∝ 1/*r*", size=7.5, anchor="start")
    axes.text((2.15, 0.66), "dashed: field *E* ∝ 1/*r*^2", size=7.5, anchor="start")
    axes.text((0.5, 0.5), "metal\nsphere", size=7.5)


@picture()
def capacitor_energy(figure: Figure) -> None:
    """Plate capacitor on a voltage source; its energy is the area under the Q–V line."""
    for y, sign in ((22, "+"), (58, "−")):
        plate = [(40, y + 9), (62, y - 4), (150, y - 4), (128, y + 9)]
        figure.polygon(plate, fill="gray")
        for x in range(62, 134, 14):
            figure.text((x, y + 4.8), sign, size=8)
    for x in range(55, 128, 14):
        figure.arrow((x, 32), (x, 53.5), thickness=0.8, head_size=4.5)

    circuit = Circuit(figure)
    circuit.wire((95, 14), (95, 18))
    circuit.wire((95, 14), (95, 8), (18, 8), (18, 30))
    circuit.part("voltage-source", (18, 28), (18, 62), "*V*", label_side="left", label_gap=10)
    circuit.wire((18, 60), (18, 86), (95, 86), (95, 67.5))
    figure.arrow((160, 24), (160, 60), thickness=0.7, both_ends=True)
    figure.text((164, 45), "*d*", size=8, anchor="start")
    figure.text((156, 20), "area *A*", anchor="start")
    figure.text((104, 46), "*E*", size=8)

    axes = Axes(
        figure,
        corner=(206, 20),
        size=(46, 46),
        x_range=(0, 1),
        y_range=(0, 1),
        x_ticks=(),
        y_ticks=(),
    )
    figure.text((229, 76), "voltage *V*")
    axes.fill_area([(0, 0), (0.8, 0.8)])
    axes.curve(lambda voltage: voltage)
    axes.vertical_line(0.8, to_y=0.8, style="dashed")
    axes.text((0.12, 0.9), "*Q* = *CV*", size=7.5, anchor="start")
    axes.text((0.55, 0.17), "½ *QV*", size=7.5)

    picofarads = epsilon_0 * 4.3 * 1e-4 / 0.2e-3 * 1e12  # 1 cm² of copper on 0.2 mm FR-4
    assert abs(picofarads - 19) < 0.1


@picture()
def dielectric_boundary(figure: Figure) -> None:
    """A field line bends where air meets an insulator; the air gap carries the higher field."""
    angle_above = radians(30)
    angle_below = atan(3 * tan(angle_above))
    assert abs(degrees(angle_below) - 60) < 1e-9
    figure.rectangle((14, 45), size=(128, 40), fill="light-gray", thickness=0)
    figure.line((14, 45), (142, 45), thickness=1.2)
    figure.line((78, 6), (78, 85), thickness=0.6, style="dashed")
    across, down = 46 * sin(angle_above), 46 * cos(angle_above)
    crossing = (78, 45)
    figure.arrow((78 - across, 45 - down), crossing, thickness=1.3)
    figure.arrow(crossing, (78 + across, 45 + down / 3), thickness=1.3)
    figure.arc(crossing, 22, from_angle=90, to_angle=120, thickness=0.7)
    figure.text((70.5, 19), "*θ*_1")
    figure.arc(crossing, 14, from_angle=270, to_angle=330, thickness=0.7)
    figure.text((88, 67), "*θ*_2")
    figure.text((50, 26), "*E*_1", size=8)
    figure.text((110, 60), "*E*_2", size=8)
    figure.text((16, 17), "*ε*_{r1} = 1", anchor="start")
    figure.text((16, 78), "*ε*_{r2} = 3", anchor="start")
    figure.text((140, 40), "normal ↑", size=7, anchor="end")

    for electrode_y in (18, 70):
        figure.rectangle((170, electrode_y), size=(84, 4), fill="black", thickness=0)
    figure.rectangle((170, 34), size=(84, 36), fill="gray")
    for x in evenly_spaced(180, 244, 8):
        figure.arrow((x, 23), (x, 33.5), thickness=0.8, head_size=4)
    for x in (188, 236):
        figure.arrow((x, 36), (x, 69), thickness=0.8, head_size=4)
    figure.text((212, 13), "voltage across two layers", size=7, italic=True)
    figure.text((212, 51), "solid: *E*")
    figure.text((212, 61), "(low)", size=7)
    figure.text((212, 85), "air gap: *ε*_r times the field", size=7, italic=True)


def electric_energy_density(field: float, relative_permittivity: float = 1) -> float:
    """Energy in J/m³ of a field in V/m."""
    return epsilon_0 * relative_permittivity * field * field / 2


@picture()
def field_energy_density(figure: Figure) -> None:
    """Energy density of electric fields up to breakdown, far below that of a magnetic field."""
    air_breakdown, film_breakdown = 3e6, 5e8
    magnetic_energy = 1 / (2 * mu_0)  # at 1 T
    assert abs(electric_energy_density(air_breakdown) - 40) < 0.3
    assert abs(magnetic_energy / electric_energy_density(air_breakdown) - 1e4) < 20
    axes = Axes(
        figure,
        x_range=(1e5, 1e9),
        y_range=(1e-2, 1e8),
        x_label="field strength [V/m]",
        y_label="energy [J/m³]",
        x_logarithmic=True,
        y_logarithmic=True,
        y_ticks={1e-2: "10^{−2}", 1: "1", 1e2: "10^2", 1e4: "10^4", 1e6: "10^6", 1e8: "10^8"},
    )
    in_film = partial(electric_energy_density, relative_permittivity=2.2)
    axes.curve(electric_energy_density, to_x=air_breakdown)
    axes.curve(electric_energy_density, from_x=air_breakdown, thickness=0.8, style="dashed")
    axes.curve(in_film, to_x=film_breakdown, thickness=0.8, style="dotted")
    axes.dots(
        [
            (air_breakdown, electric_energy_density(air_breakdown)),
            (film_breakdown, in_film(film_breakdown)),
        ]
    )
    axes.horizontal_line(magnetic_energy, style="dash-dot")
    axes.text((1.3e5, 9e5), "magnetic field of 1 T: 398 kJ/m³", size=7.5, anchor="start")
    axes.text((4.5e6, 9), "air breaks down: 40 J/m³", size=7.5, anchor="start")
    axes.text((3.6e8, 2e7), "polymer film: 2.4 MJ/m³", size=7.5, anchor="end")


def channel_potential(x: float, y: float) -> float:
    """Potential in a unit square with its top side at 1 and the other sides at 0."""
    return sum(
        4
        / (n * pi)
        * sin(n * pi * x)
        * (exp(n * pi * (y - 1)) - exp(-n * pi * (y + 1)))
        / (1 - exp(-2 * n * pi))
        for n in range(1, 160, 2)
    )


def channel_contour(level: float) -> list[Point]:
    """Left half of the line with this potential, from the top corner to the middle."""
    contour: list[Point] = [(0, 1)]
    for x in [0.004 + 0.496 * (step / 40) ** 1.6 for step in range(41)]:
        if channel_potential(x, 0.9999) > level:
            low, high = 0, 0.99995
            for _ in range(30):
                middle = (low + high) / 2
                if channel_potential(x, middle) < level:
                    low = middle
                else:
                    high = middle
            contour.append((x, low))
    return contour


@picture()
def potential_in_channel(figure: Figure) -> None:
    """Lines of equal potential in a square channel whose lid has the voltage V₀."""
    assert abs(channel_potential(0.5, 0.5) - 0.25) < 1e-6
    left, top, width = 40, 12, 72
    figure.rectangle((left, top), size=(width, width), thickness=1.4)
    figure.line((left, top), (left + width, top), thickness=3)
    for level in (0.05, 0.1, 0.25, 0.5, 0.75):
        left_half = channel_contour(level)
        line = [(left + width * x, top + width * (1 - y)) for x, y in left_half]
        line += [(left + width * (1 - x), top + width * (1 - y)) for x, y in left_half[::-1]]
        if level == 0.25:
            figure.polyline(line, thickness=1.2)
        else:
            figure.polyline(line, thickness=0.8, style="dashed")
        label_y = top + width * (1 - left_half[-1][1]) + 2.4
        figure.text((left + width / 2, label_y), f"{level:.0%}", size=6.5, white_background=True)
    figure.text((left + width / 2, 8), "*V*_0", size=8)
    figure.text((left - 5, 50), "0", size=8, anchor="end")
    figure.text((left + width + 5, 50), "0", size=8, anchor="start")
    figure.text((left + width / 2, 91.5), "0", size=8)
    figure.text((140, 24), "long metal channel, insulated lid at *V*_0", anchor="start")
    figure.text((140, 40), "lines of equal potential,\nno charge inside", anchor="start")
    figure.text(
        (140, 66), "center: exactly 25% = mean\nof the four sides", anchor="start", bold=True
    )
