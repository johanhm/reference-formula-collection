"""Ideal gas cycles (Otto, Diesel, Brayton) and jet propulsion."""

from math import log

from drawing import Anchor, Axes, Figure, Gray, evenly_spaced, picture

HEAT_CAPACITY_RATIO = 1.4  # of air


def ideal_efficiency(compression_ratio: float, cutoff_ratio: float) -> float:
    """Efficiency of the Diesel cycle; a cutoff ratio of 1 gives the Otto cycle."""
    gamma = HEAT_CAPACITY_RATIO
    cutoff_factor = 1.0
    if cutoff_ratio != 1:
        cutoff_factor = (cutoff_ratio**gamma - 1) / (gamma * (cutoff_ratio - 1))
    return 1 - compression_ratio ** (1 - gamma) * cutoff_factor


def pressure_volume_and_efficiency(
    figure: Figure, compression_ratio: float, cutoff_ratio: float
) -> Axes:
    """Draw the cycle in the p-v diagram and return the empty efficiency graph beside it."""
    gamma = HEAT_CAPACITY_RATIO
    constant_volume_heating = cutoff_ratio == 1
    axes = Axes(
        figure,
        corner=(34, 9),
        size=(106, 63),
        x_range=(0, 1.08),
        y_range=(0, 70),
        x_label="volume v/v_1",
        y_label="pressure p/p_1",
        x_ticks={1 / compression_ratio: f"1/{compression_ratio:g}", 0.5: "0.5", 1: "1"},
        y_ticks=(0, 20, 40, 60),
    )
    v2, v3 = 1 / compression_ratio, cutoff_ratio / compression_ratio
    p2 = compression_ratio**gamma
    p3 = 55 if constant_volume_heating else p2
    p4 = p3 * v3**gamma
    compression = [(v, v ** (-gamma)) for v in evenly_spaced(1, v2, 80)]
    expansion = [(v, p3 * (v3 / v) ** gamma) for v in evenly_spaced(v3, 1, 80)]
    figure.polygon(
        [axes.paper_point(v, p) for v, p in compression + [(v2, p3)] + expansion],
        fill="gray",
        thickness=1.4,
    )
    axes.dots([(1, 1), (v2, p2), (v3, p3), (1, p4)], radius=1.9)
    axes.text((1.035, -1), "1", size=8, anchor="start")
    if constant_volume_heating:
        axes.text((v2 - 0.025, p2 - 4), "2", size=8, anchor="end")
    else:
        axes.text((v2, p2 + 4), "2", size=8)
    axes.text((v3 + 0.03, p3 + 1), "3", size=8, anchor="start")
    axes.text((1, p4 + 4), "4", size=8)
    if constant_volume_heating:
        figure.arrow(
            (axes.paper_x(v2) + 34, axes.paper_y(48)),
            (axes.paper_x((v2 + v3) / 2) + 3, axes.paper_y(48)),
            head_size=4,
        )
        heat_in_position = (axes.paper_x(v2) + 37, axes.paper_y(46))
    else:
        figure.arrow(
            (axes.paper_x(v3) + 26, axes.paper_y(40)),
            (axes.paper_x(v3) - 2, axes.paper_y(p2) + 2),
            head_size=4,
        )
        heat_in_position = (axes.paper_x(v3) + 29, axes.paper_y(38))
    figure.text(heat_in_position, "heat in", anchor="start")
    axes.text((0.78, 13), "heat out", size=7.5)
    return Axes(
        figure,
        corner=(184, 9),
        size=(68, 63),
        x_range=(1, 24),
        y_range=(0, 0.8),
        x_label="compression ratio r",
        y_label="efficiency",
        x_ticks=(5, 10, 15, 20),
        y_ticks=(0, 0.2, 0.4, 0.6, 0.8),
    )


@picture()
def otto_cycle(figure: Figure) -> None:
    """Heat enters at constant volume, and the efficiency rises with the compression ratio alone."""
    efficiency_axes = pressure_volume_and_efficiency(figure, 10, 1)
    efficiency_axes.curve(
        lambda ratio: ideal_efficiency(ratio, 1), from_x=1, to_x=24, thickness=1.4
    )
    efficiency_axes.dots([(10, ideal_efficiency(10, 1))], radius=2)
    efficiency_axes.text((11, 0.45), "60% at r = 10", anchor="start")
    assert round(100 * ideal_efficiency(10, 1)) == 60


@picture()
def diesel_cycle(figure: Figure) -> None:
    """Heat enters at constant pressure, and a longer cutoff lowers the efficiency."""
    axes = pressure_volume_and_efficiency(figure, 18, 2)
    axes.curve(
        lambda ratio: ideal_efficiency(ratio, 1),
        from_x=1,
        to_x=24,
        thickness=0.9,
        style="dotted",
    )
    axes.curve(lambda ratio: ideal_efficiency(ratio, 2), from_x=4, to_x=24, thickness=1.4)
    axes.curve(
        lambda ratio: ideal_efficiency(ratio, 4),
        from_x=6,
        to_x=24,
        thickness=0.9,
        style="dashed",
    )
    axes.dots([(18, ideal_efficiency(18, 2))], radius=2)
    axes.text((3, 0.68), "dotted: Otto", size=6.8, anchor="start")
    axes.text((9.5, 0.2), "r_c = 4\n(dashed)", size=7, anchor="start")
    assert round(100 * ideal_efficiency(18, 2)) == 63


@picture()
def brayton_gas_turbine_cycle(figure: Figure) -> None:
    """Compressor, flame and turbine, and the ideal cycle for a pressure ratio of 8 and 1300 K."""
    figure.polygon([(20, 32), (44, 42), (44, 58), (20, 68)], fill="gray", thickness=1)
    figure.polygon([(88, 42), (112, 32), (112, 68), (88, 58)], fill="gray", thickness=1)
    figure.line((44, 50), (88, 50), thickness=2.4)
    figure.rectangle((52, 12), size=(28, 18), fill="dark-gray", thickness=1)
    figure.text((66, 24), "flame")
    figure.arrow_along([(44, 42), (44, 21), (52, 21)], thickness=1.2)
    figure.arrow_along([(80, 21), (88, 21), (88, 42)], thickness=1.2)
    figure.arrow((4, 50), (20, 50), thickness=1.2)
    figure.arrow((112, 50), (134, 50), thickness=1.8)
    figure.text((125, 44), "*w*", size=9)
    figure.arrow_along([(112, 68), (112, 84)], thickness=1.2, head_size=4)
    figure.arrow((66, 2), (66, 12), thickness=1.4, head_size=4)
    figure.text((72, 8), "fuel", anchor="start")
    for x, y, s in ((8, 44, "1"), (38, 24, "2"), (94, 24, "3"), (118, 82, "4")):
        figure.text((x, y), s, size=8.5, bold=True)
    figure.text((32, 82), "compressor", size=7.2)
    figure.text((88, 78), "turbine", size=7.2)
    axes = Axes(
        figure,
        corner=(170, 9),
        size=(82, 63),
        x_range=(0, 1.1),
        y_range=(200, 1400),
        x_label="entropy s",
        y_label="temperature [K]",
        x_ticks=(),
        y_ticks=(300, 700, 1300),
    )
    heat_capacity = 1.005
    exponent = 2 / 7  # (gamma - 1) / gamma
    compressor_outlet, turbine_outlet = 300 * 8**exponent, 1300 * 8 ** (-exponent)
    heating = [
        (heat_capacity * log(temperature / compressor_outlet), temperature)
        for temperature in evenly_spaced(compressor_outlet, 1300, 40)
    ]
    cooling = [
        (heat_capacity * log(temperature / 300), temperature)
        for temperature in evenly_spaced(turbine_outlet, 300, 40)
    ]
    start_entropy = 0.1
    figure.polygon(
        [
            (axes.paper_x(s + start_entropy), axes.paper_y(t))
            for s, t in [(0, 300)] + heating + cooling
        ],
        fill="gray",
        thickness=1.4,
    )
    axes.dots(
        [
            (start_entropy, 300),
            (start_entropy, compressor_outlet),
            (heating[-1][0] + start_entropy, 1300),
            (heating[-1][0] + start_entropy, turbine_outlet),
        ],
        radius=1.8,
    )
    corner_labels: tuple[tuple[float, float, str, Anchor], ...] = (
        (start_entropy - 0.03, 290, "1", "end"),
        (start_entropy - 0.03, compressor_outlet, "2", "end"),
        (heating[-1][0] + start_entropy + 0.04, 1270, "3", "start"),
        (heating[-1][0] + start_entropy + 0.04, turbine_outlet - 60, "4", "start"),
    )
    for s, t, label, anchor in corner_labels:
        axes.text((s, t), label, size=8, anchor=anchor)


@picture()
def jet_engine_thrust(figure: Figure) -> None:
    """A fan engine speeds up more air by less, so more of its jet power moves the aircraft than with a pure jet."""
    axis_y = 40
    figure.path(
        f"M24 {axis_y - 26}Q46 {axis_y - 32} 84 {axis_y - 27}L96 {axis_y - 23}M24 {axis_y + 26}Q46 {axis_y + 32} 84 {axis_y + 27}L96 {axis_y + 23}",
        thickness=2,
    )
    figure.path(
        f"M44 {axis_y - 13}Q70 {axis_y - 17} 100 {axis_y - 13}L122 {axis_y - 7}M44 {axis_y + 13}Q70 {axis_y + 17} 100 {axis_y + 13}L122 {axis_y + 7}",
        thickness=1.5,
    )
    figure.polygon(
        [
            (24, axis_y),
            (33, axis_y - 6),
            (100, axis_y - 4),
            (112, axis_y),
            (100, axis_y + 4),
            (33, axis_y + 6),
        ],
        fill="dark-gray",
    )
    for side in (-1, 1):  # the fan blades
        figure.polygon(
            [
                (35, axis_y + 6 * side),
                (40, axis_y + 6 * side),
                (38, axis_y + 26 * side),
                (36, axis_y + 26 * side),
            ],
            fill="gray",
            thickness=0.8,
        )
    for blade_x in (52, 58, 64, 90, 95):
        for side in (-1, 1):
            figure.line((blade_x, axis_y + 5 * side), (blade_x, axis_y + 13 * side), thickness=1.6)
    for side in (-1, 1):
        figure.rectangle(
            (70, axis_y + (8 if side > 0 else -13)), size=(14, 5), fill=Gray("#888"), thickness=0.5
        )
    for y in (-18, 18):
        figure.arrow((4, axis_y + y), (20, axis_y + y), thickness=1)
        figure.arrow((100, axis_y + y), (128, axis_y + y), thickness=1.1)
    figure.arrow((118, axis_y), (150, axis_y), thickness=1.6)
    figure.text((10, axis_y + 3), "*c*_0", size=8.5)
    figure.text((142, axis_y - 5), "*c*_e", size=8.5)
    figure.arrow((66, 80), (30, 80), thickness=2, head_size=6)
    figure.text((72, 83), "thrust *F*", size=8, anchor="start")
    axes = Axes(
        figure,
        corner=(184, 9),
        size=(68, 63),
        x_range=(1, 5),
        y_range=(0, 1),
        x_label="speed ratio c_e/c_0",
        y_label="efficiency η_p",
        x_ticks=(1, 2, 3, 4, 5),
        y_ticks=(0, 0.5, 1),
    )
    axes.curve(lambda blade_x: 2 / (1 + blade_x), thickness=1.4)
    axes.dots([(1.4, 2 / 2.4), (3, 0.5)], radius=2)
    axes.text((1.65, 0.85), "large fan", anchor="start")
    axes.text((3.1, 0.56), "pure jet", anchor="start")
