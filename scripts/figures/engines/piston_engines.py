"""Piston engines: combustion, fuels, cylinder volumes, the four strokes and turbocharging."""

from math import cos, exp, pi, radians, sin, sqrt

from drawing import WIDE, Axes, Figure, Fill, Gray, Point, picture


@picture()
def methane_combustion_molecules(figure: Figure) -> None:
    """One methane and two oxygen molecules become carbon dioxide and water, with equal mass on both sides."""

    def molecule(x: float, y: float, formula: str):
        atom_radii = {"C": 7.5, "O": 6.5, "H": 4}
        atom_fills: dict[str, Fill] = {"C": Gray("#777"), "O": "dark-gray", "H": "white"}
        atom_places = {
            "CH4": (("H", -9, -7), ("H", 9, -7), ("H", -9, 7), ("H", 9, 7), ("C", 0, 0)),
            "O2": (("O", -5.5, 0), ("O", 5.5, 0)),
            "CO2": (("O", -11, 0), ("O", 11, 0), ("C", 0, 0)),
            "H2O": (("H", -7, 5), ("H", 7, 5), ("O", 0, 0)),
        }[formula]
        for element, dx, dy in atom_places:
            figure.circle(
                (x + dx, y + dy),
                atom_radii[element],
                fill=atom_fills[element],
                thickness=0.8,
            )
            figure.text(
                (x + dx, y + dy + (2.6 if element != "H" else 2)),
                element,
                size=7.5 if element != "H" else 5.6,
            )

    molecule(30, 38, "CH4")
    figure.text((56, 41), "+", size=11)
    molecule(80, 26, "O2")
    molecule(80, 50, "O2")
    figure.arrow((104, 38), (130, 38), thickness=1.6, head_size=6)
    figure.text((117, 30), "heat", italic=True)
    molecule(158, 38, "CO2")
    figure.text((188, 41), "+", size=11)
    molecule(214, 24, "H2O")
    molecule(214, 50, "H2O")
    for x, formula_label, mass in (
        (30, "CH_4", "16 g"),
        (80, "2 O_2", "64 g"),
        (158, "CO_2", "44 g"),
        (214, "2 H_2O", "36 g"),
    ):
        figure.text((x, 74), formula_label, size=8)
        figure.text((x, 86), mass, size=8, bold=True)
    figure.text((117, 86), "80 g = 80 g", italic=True)
    assert 16 + 64 == 44 + 36


@picture()
def exhaust_over_air_ratio(figure: Figure) -> None:
    """Nitrogen oxides peak just on the lean side, carbon monoxide rises when rich and unburned fuel at both ends."""

    axes = Axes(
        figure,
        x_range=(0.75, 1.4),
        y_range=(0, 1.1),
        x_label="air ratio λ",
        y_label="relative amount",
        x_ticks=(0.8, 0.9, 1, 1.1, 1.2, 1.3, 1.4),
        y_ticks=(0, 0.5, 1),
    )
    figure.rectangle(
        (axes.paper_x(0.99), axes.top),
        size=(axes.paper_x(1.01) - axes.paper_x(0.99), axes.height),
        fill="dark-gray",
        thickness=0,
    )
    axes.curve(
        lambda air_ratio: exp(-(((air_ratio - 1.07) / (0.12 if air_ratio < 1.07 else 0.13)) ** 2)),
        thickness=1.4,
    )
    axes.curve(lambda air_ratio: 0.05 + 1.0 / (1 + exp((air_ratio - 0.87) / 0.034)), style="dashed")
    axes.curve(
        lambda air_ratio: (
            0.22
            + 5.5 * (air_ratio - 1.1) ** 2
            + (12 * (air_ratio - 1.22) ** 2 if air_ratio > 1.22 else 0)
        ),
        style="dotted",
    )
    axes.text((1.135, 0.9), "nitrogen oxides", anchor="start")
    axes.text((0.878, 0.78), "carbon\nmonoxide", anchor="start")
    axes.text((1.03, 0.29), "unburned fuel", size=7, anchor="start")
    axes.text((0.76, 0.12), "rich", size=7.5, anchor="start", bold=True)
    axes.text((1.39, 0.12), "lean", size=7.5, anchor="end", bold=True)


@picture()
def fuel_energy_per_mass_and_volume(figure: Figure) -> None:
    """Liquid fuels hold far more energy per mass (dark) and per volume (light) than hydrogen gas or batteries."""
    axes = Axes(
        figure,
        corner=(76, 6),
        size=(176, 64),
        x_range=(0.5, 200),
        y_range=(0, 6),
        x_label="energy density [MJ/kg] and [MJ/L]",
        x_ticks={1: "1", 3: "3", 10: "10", 30: "30", 100: "100"},
        y_ticks=(),
        x_logarithmic=True,
    )
    for row, (fuel, per_mass, per_volume) in enumerate(
        (
            ("diesel", 42.8, 35.8),
            ("gasoline", 43, 32),
            ("ethanol", 26.8, 21.2),
            ("liquid methane", 50, 21),
            ("hydrogen, 700 bar", 120, 4.8),
            ("lithium-ion cells", 0.9, 2.5),
        )
    ):
        y = 6 + 64 * (row + 0.5) / 6
        figure.rectangle(
            (76, y - 4.3), size=(axes.paper_x(per_mass) - 76, 4.1), fill=Gray("#888"), thickness=0.5
        )
        figure.rectangle(
            (76, y - 0.2),
            size=(axes.paper_x(per_volume) - 76, 4.1),
            fill="light-gray",
            thickness=0.5,
        )
        figure.text((73, y + 2.4), fuel, size=7, anchor="end")


def cylinder(
    figure: Figure,
    center_x: float,
    head_y: float,
    crank_y: float,
    crank_angle: float,
    crank_radius: float,
    rod_length: float,
    bore: float,
    wall_end_y: float,
    fill: Fill = "light-gray",
    valves_open: tuple[int, int] = (0, 0),
    piston_height: float = 16,
) -> None:
    """Cylinder with piston, rod and crank; crank_angle is in degrees after top dead center."""
    angle = radians(crank_angle)
    pin_y = (
        crank_y
        - crank_radius * cos(angle)
        - sqrt(rod_length * rod_length - (crank_radius * sin(angle)) ** 2)
    )
    half_bore = bore / 2
    figure.rectangle(
        (center_x - half_bore, head_y),
        size=(bore, pin_y - piston_height - head_y),
        fill=fill,
        thickness=0,
    )
    figure.rectangle(
        (center_x - half_bore + 0.6, pin_y - piston_height),
        size=(bore - 1.2, piston_height + 3),
        fill="dark-gray",
    )
    walls = f"M{center_x - half_bore} {wall_end_y}V{head_y}H{center_x + half_bore}V{wall_end_y}"
    figure.path(walls, thickness=1.6)
    for side, is_open in zip((-1, 1), valves_open):
        valve_x, lift = center_x + side * half_bore * 0.48, 4 if is_open else 0
        figure.line((valve_x, head_y - 9 + lift), (valve_x, head_y + lift + 1), thickness=1.1)
        figure.line(
            (valve_x - half_bore * 0.32, head_y + lift + 1),
            (valve_x + half_bore * 0.32, head_y + lift + 1),
            thickness=2,
        )
    crank_pin = (center_x + crank_radius * sin(angle), crank_y - crank_radius * cos(angle))
    figure.line((center_x, pin_y), crank_pin, thickness=2.2)
    figure.circle((center_x, pin_y), 1.7, fill="white", thickness=0.8)
    figure.circle((center_x, crank_y), crank_radius, thickness=0.6, style="dashed")
    figure.dot((center_x, crank_y), radius=1.6)
    figure.line((center_x, crank_y), crank_pin, thickness=2.2)
    figure.circle(crank_pin, 1.7, fill="white", thickness=0.8)


@picture()
def displacement_and_clearance_volume(figure: Figure) -> None:
    """The piston moves by the stroke between top and bottom dead center and sweeps the displacement above the clearance volume."""
    # crank axis at 78, crank radius 12, rod 36, piston height 15
    top_dead_center, bottom_dead_center = 78 - 12 - 36 - 15, 78 + 12 - 36 - 15
    cylinder(figure, 74, top_dead_center - 5, 78, 62, 12, 36, 44, 63, "light-gray", (0, 0), 15)
    for y, label in ((top_dead_center, "TDC"), (bottom_dead_center, "BDC")):
        figure.line((98, y), (138, y), thickness=0.5, style="dashed")
        figure.text((142, y + 2.5), label, anchor="start")
    figure.arrow(
        (120, top_dead_center),
        (120, bottom_dead_center),
        thickness=0.8,
        both_ends=True,
        head_size=4,
    )
    figure.text(
        (125, (top_dead_center + bottom_dead_center) / 2 + 3), "stroke *S*", size=8, anchor="start"
    )
    figure.text((30, 25), "gas")
    figure.arrow((38, 23), (60, 19), thickness=0.5, head_size=3)
    figure.rectangle((196, 14), size=(40, 7), fill="hatched")
    figure.rectangle((196, 21), size=(40, 50), fill="light-gray")
    figure.text((241, 20), "*V*_c", size=8.5, anchor="start")
    figure.text((216, 48), "*V*_d", size=9)
    figure.arrow((196, 79), (236, 79), thickness=0.7, both_ends=True, head_size=4)
    figure.text((216, 90), "bore *B*", size=8)


@picture(size=WIDE)
def four_strokes_and_pressure_volume_loop(figure: Figure) -> None:
    """One power stroke in two revolutions, and a pressure loop with the same area as the mean effective pressure rectangle."""
    gas_fills: tuple[Fill, ...] = ("white", "light-gray", Gray("#999"), "light-gray")
    for stroke, (stroke_name, crank_angle, valves, direction) in enumerate(
        (
            ("1 intake", 70, (1, 0), 1),
            ("2 compression", 300, (0, 0), -1),
            ("3 power", 50, (0, 0), 1),
            ("4 exhaust", 290, (0, 1), -1),
        )
    ):
        x = 36 + 74 * stroke
        cylinder(figure, x, 15, 80, crank_angle, 10.5, 32, 36, 62, gas_fills[stroke], valves, 17)
        figure.text((x, 107), stroke_name, size=8, bold=True)
        figure.arrow(
            (x + 26, 34 if direction > 0 else 52),
            (x + 26, 52 if direction > 0 else 34),
            thickness=1.1,
            head_size=4,
        )
        if stroke == 0:
            figure.arrow((x - 26, 6), (x - 13, 12), head_size=4)
        if stroke == 2:
            figure.polyline([(x - 1, 17), (x + 2, 21), (x - 2, 22), (x + 1, 27)], thickness=1.2)
        if stroke == 3:
            figure.arrow((x + 13, 12), (x + 26, 5), head_size=4)
    # pressure from a single-zone model: slider-crank volume and a smooth heat release
    swept_volume, compression_ratio, gamma = 0.5, 10.0, 1.32
    clearance_volume = swept_volume / (compression_ratio - 1)

    def volume_at(angle: float):
        return clearance_volume + swept_volume / 2 * (
            1 - cos(angle) + 3.2 - sqrt(3.2**2 - sin(angle) ** 2)
        )

    heat = 1.05
    step = pi / 1800

    def burned_share(angle: float):
        return 1 - exp(-5 * max(0, min(1, (angle + radians(12)) / radians(48))) ** 3)

    pressure, angle, states, work = 0.95, -pi, list[Point](), 0.0
    while angle < pi:
        volume_change = volume_at(angle + step) - volume_at(angle)
        next_pressure = pressure + (
            (gamma - 1) * heat * 10 * (burned_share(angle + step) - burned_share(angle))
            - gamma * pressure * volume_change
        ) / volume_at(angle + step / 2)
        work += (pressure + next_pressure) / 2 * volume_change
        pressure = next_pressure
        angle += step
        states.append((volume_at(angle), pressure))
    mean_effective_pressure = work / swept_volume
    axes = Axes(
        figure,
        corner=(338, 6),
        size=(188, 76),
        x_range=(0, 0.6),
        y_range=(0, 60),
        x_label="cylinder volume [L]",
        y_label="pressure [bar]",
        x_ticks=(0, 0.2, 0.4, 0.6),
        y_ticks=(0, 20, 40, 60),
    )
    figure.rectangle(
        (axes.paper_x(clearance_volume), axes.paper_y(mean_effective_pressure)),
        size=(
            axes.paper_x(clearance_volume + swept_volume) - axes.paper_x(clearance_volume),
            axes.paper_y(0) - axes.paper_y(mean_effective_pressure),
        ),
        fill="hatched",
        thickness=0.7,
    )
    axes.polyline(
        states[::8]
        + [
            (clearance_volume + swept_volume, 1.1),
            (clearance_volume, 1.1),
            (clearance_volume, 0.9),
            (clearance_volume + swept_volume, 0.9),
        ],
        thickness=1.5,
    )
    axes.text((0.2, 29), "3 power", anchor="start")
    axes.text((0.36, 20), f"mean effective pressure: {mean_effective_pressure:.0f} bar", size=7.2)
    axes.arrow((0.42, 18.5), (0.47, mean_effective_pressure + 0.3), thickness=0.5, head_size=3)


@picture()
def truck_diesel_torque_and_power(figure: Figure) -> None:
    """A truck diesel holds its torque flat and then its power constant."""
    axes = Axes(
        figure,
        corner=(34, 9),
        size=(186, 63),
        x_range=(800, 1900),
        y_range=(0, 3),
        x_label="speed [rev/min]",
        y_label="torque [kN m]",
        x_ticks=(800, 1000, 1200, 1400, 1600, 1800),
        y_ticks=(0, 1, 2, 3),
    )

    def torque_at(speed: float) -> float:
        if speed < 920:
            return 2.5 * min(1, 0.72 + 0.28 * (speed - 800) / 120)
        return 2.5 if speed <= 1300 else 2.5 * 1300 / speed

    def power_at(speed: float) -> float:
        return 2 * pi * speed / 60 * torque_at(speed)

    axes.curve(torque_at, from_x=800, to_x=1850, thickness=1.5)
    # the power in kW uses the scale on the right: 500 kW at the height of 3 kN m
    axes.curve(
        lambda speed: power_at(speed) / 500 * 3,
        from_x=800,
        to_x=1850,
        thickness=1.3,
        style="dashed",
    )
    figure.line((220, 9), (220, 72), thickness=0.8)
    for power in (0, 250, 500):
        position = (223, axes.paper_y(power / 500 * 3) + 2.4)
        figure.text(position, str(power), size=7, anchor="start")
    figure.text((250, 40), "power [kW]", rotation=-90)
    axes.text((1000, 2.62), "torque", anchor="start")
    axes.text((1120, 1.2), "power (dashed)", anchor="start")
    assert abs(60000 / (2 * pi) - 9549.3) < 0.1 and round(100 * 3.6e6 / (0.19 * 42.8e6)) == 44


@picture()
def turbocharger_with_charge_cooler(figure: Figure) -> None:
    """Exhaust gas drives the compressor, and cooling the compressed air puts 2.3 times the air into the same engine."""
    ambient_temperature, pressure_ratio = 293, 2.5
    outlet_temperature = ambient_temperature * (1 + (pressure_ratio ** (2 / 7) - 1) / 0.75)
    cooled_temperature = 323
    density_ratio = pressure_ratio * ambient_temperature / cooled_temperature
    figure.polygon([(52, 22), (72, 32), (72, 48), (52, 58)], fill="gray", thickness=1)
    figure.polygon([(100, 32), (120, 22), (120, 58), (100, 48)], fill="dark-gray", thickness=1)
    figure.line((72, 40), (100, 40), thickness=2.4)
    figure.text((62, 43), "C", size=8, bold=True)
    figure.text((111, 43), "T", size=8, bold=True)
    figure.rectangle((152, 10), size=(30, 22), fill="white", thickness=1)
    figure.polyline(
        [(152, 21), (157, 21), (160, 15), (164, 27), (168, 15), (172, 27), (175, 21), (182, 21)]
    )
    figure.text((167, 43), "cooler")
    figure.rectangle((204, 30), size=(36, 34), fill="light-gray", thickness=1.1)
    figure.text((222, 50), "engine", size=8)
    figure.arrow((28, 28), (52, 28), thickness=1.2)
    figure.arrow_along([(72, 32), (72, 21), (152, 21)], thickness=1.2)
    figure.arrow_along([(182, 21), (222, 21), (222, 30)], thickness=1.2)
    figure.arrow_along(
        [(222, 64), (222, 72), (136, 72), (136, 28), (120, 28)], thickness=1.4, style="dashed"
    )
    figure.arrow_along([(110, 53), (110, 68)], thickness=1.2, style="dashed")
    figure.text((26, 18), "1 bar, 20 °C", size=7.2)
    figure.text((110, 16), f"2.5 bar, {outlet_temperature - 273:.0f} °C", size=7.2)
    figure.text((222, 15), "2.5 bar, 50 °C", size=7.2)
    figure.text((178, 81), "hot exhaust gas", size=7.2, italic=True)
    figure.text((62, 70), "compressor", size=7.2)
    figure.text((110, 78), "turbine", size=7.2)
    figure.text((60, 91), f"air density × {density_ratio:.1f}", bold=True)
