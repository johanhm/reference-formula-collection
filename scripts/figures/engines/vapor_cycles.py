"""Cycles with evaporating and condensing fluids: steam power plant and refrigerator."""

from drawing import WIDE, Axes, Figure, evenly_spaced, picture
from drawing.water import saturated_water


@picture(size=WIDE)
def rankine_steam_cycle(figure: Figure) -> None:
    """Pump, boiler, turbine and condenser, and the net work as the gray area under the steam dome."""
    pump_inlet_enthalpy, pump_inlet_entropy, steam_enthalpy, steam_entropy = (
        191.8,
        0.6492,
        3231.7,
        6.9235,
    )
    pump_work = 0.00101 * (3000 - 10)
    boiler_inlet_enthalpy = pump_inlet_enthalpy + pump_work
    condenser = saturated_water(318.96)
    vapor_entropy, vapor_enthalpy = condenser.vapor_entropy / 1000, condenser.vapor_enthalpy / 1000
    exit_quality = (steam_entropy - pump_inlet_entropy) / (vapor_entropy - pump_inlet_entropy)
    exit_enthalpy = pump_inlet_enthalpy + exit_quality * (vapor_enthalpy - pump_inlet_enthalpy)
    efficiency = (steam_enthalpy - exit_enthalpy - pump_work) / (
        steam_enthalpy - boiler_inlet_enthalpy
    )
    assert abs(condenser.pressure / 1000 - 10) < 0.1 and abs(efficiency - 0.341) < 0.002
    figure.rectangle((70, 12), size=(54, 26), fill="dark-gray", thickness=1.1)
    figure.text((97, 28), "boiler", size=8)
    figure.polygon([(186, 28), (210, 18), (210, 58), (186, 48)], fill="gray", thickness=1.1)
    figure.rectangle((150, 74), size=(56, 22), fill="light-gray", thickness=1.1)
    figure.text((178, 88), "condenser", size=8)
    figure.circle((84, 85), 9, fill="white", thickness=1.1)
    figure.polygon([(89, 79), (89, 91), (76, 85)], fill="dark-gray", thickness=0.8)
    figure.arrow_along([(124, 20), (186, 20), (186, 28)], thickness=1.3)
    figure.arrow_along([(210, 58), (210, 85), (206, 85)], thickness=1.3)
    figure.arrow((150, 85), (93, 85), thickness=1.3)
    figure.arrow_along([(75, 85), (52, 85), (52, 25), (70, 25)], thickness=1.3)
    figure.arrow((97, 1), (97, 12), thickness=1.8)
    figure.text((103, 8), "*q*_{in}", size=8.5, anchor="start")
    figure.arrow((210, 38), (240, 38), thickness=1.8)
    figure.text((222, 32), "*w*_t", size=8.5)
    figure.arrow((178, 96), (178, 109), thickness=1.8)
    figure.text((184, 107), "*q*_{out}", size=8.5, anchor="start")
    figure.arrow((84, 108), (84, 95), thickness=1.2, head_size=4)
    figure.text((90, 107), "*w*_p", size=8.5, anchor="start")
    for x, y, s in ((120, 81, "1"), (46, 60, "2"), (156, 16, "3"), (217, 72, "4")):
        figure.text((x, y), s, size=9, bold=True)
    figure.text((198, 41), "turbine", size=7)
    figure.text((84, 74), "pump", size=7.2)
    axes = Axes(
        figure,
        corner=(300, 6),
        size=(226, 76),
        x_range=(0, 9),
        y_range=(0, 450),
        x_label="entropy s [kJ/(kg K)]",
        y_label="temperature [°C]",
        x_ticks=(0, 2, 4, 6, 8),
        y_ticks=(0, 100, 200, 300, 400),
    )
    temperatures = evenly_spaced(275, 646.9, 120)
    dome = [saturated_water(t) for t in temperatures]
    boiler = saturated_water(506.99)
    assert abs(boiler.pressure / 1e6 - 3) < 0.02
    figure.polygon(
        [
            (axes.paper_x(pump_inlet_entropy), axes.paper_y(45.8)),
            (axes.paper_x(pump_inlet_entropy), axes.paper_y(46.1)),
        ]
        + [
            (axes.paper_x(saturated_water(t).liquid_entropy / 1000), axes.paper_y(t - 273.15))
            for t in evenly_spaced(319.2, 506.99, 40)
        ]
        + [(axes.paper_x(boiler.vapor_entropy / 1000), axes.paper_y(233.8))]
        + [
            (axes.paper_x(s), axes.paper_y(t))
            for t, s in ((250, 6.2893), (300, 6.5412), (350, 6.7450), (400, steam_entropy))
        ]
        + [(axes.paper_x(steam_entropy), axes.paper_y(45.8))],
        fill="gray",
        thickness=1.6,
    )
    axes.polyline(
        [(water.liquid_entropy / 1000, t - 273.15) for t, water in zip(temperatures, dome)]
        + [
            (water.vapor_entropy / 1000, t - 273.15)
            for t, water in reversed(list(zip(temperatures, dome)))
        ],
        thickness=0.9,
        style="dashed",
    )
    axes.dots([(pump_inlet_entropy, 45.8), (steam_entropy, 400), (steam_entropy, 45.8)], radius=2)
    axes.text((0.55, 60), "1, 2", size=8, anchor="end", bold=True)
    axes.text((steam_entropy + 0.12, 402), "3", size=8, anchor="start", bold=True)
    axes.text((steam_entropy + 0.12, 25), "4", size=8, anchor="start", bold=True)
    axes.text((4.3, 246), "boiling at 30 bar", size=7.2)
    axes.text((4.0, 57), "condensing at 0.1 bar", size=7.2)
    axes.text((4.2, 140), "net work", size=8)
    axes.text((3.5, 390), "saturation curve (dashed)", size=7.2, anchor="end", italic=True)


@picture(size=WIDE)
def vapor_compression_refrigeration(figure: Figure) -> None:
    """1 kWh of work moves 4 kWh of heat out of the cold room and delivers 5 kWh to the warm room."""
    suction_enthalpy, discharge_enthalpy, liquid_enthalpy = 239.2, 275.4, 95.5
    cop = (suction_enthalpy - liquid_enthalpy) / (discharge_enthalpy - suction_enthalpy)
    assert abs(cop - 3.97) < 0.01
    figure.rectangle((84, 12), size=(82, 20), fill="dark-gray", thickness=1.1)
    figure.text((125, 25), "condenser", size=8)
    figure.rectangle((84, 78), size=(82, 20), fill="light-gray", thickness=1.1)
    figure.text((125, 91), "evaporator", size=8)
    figure.circle((206, 55), 12, fill="white", thickness=1.2)
    figure.polygon([(199, 51), (213, 51), (206, 43.5)], fill="dark-gray")
    figure.polygon([(37, 49), (49, 61), (37, 61), (49, 49)], fill="white", thickness=1)
    figure.arrow_along([(166, 88), (206, 88), (206, 67)], thickness=1.3)
    figure.arrow_along([(206, 43), (206, 22), (166, 22)], thickness=1.3)
    figure.arrow_along([(84, 22), (43, 22), (43, 49)], thickness=1.3)
    figure.arrow_along([(43, 61), (43, 88), (84, 88)], thickness=1.3)
    figure.arrow((125, 12), (125, 0), thickness=2)
    figure.text((132, 7), "heat to the warm room", anchor="start")
    figure.arrow((125, 111), (125, 98), thickness=2)
    figure.text((132, 108), "heat from the cold side", anchor="start")
    figure.arrow((246, 55), (218, 55), thickness=1.6)
    figure.text((236, 49), "work")
    figure.text((188, 58), "compressor", size=7.2, anchor="end")
    figure.text((55, 58), "throttle", size=7.2, anchor="start")
    for x, y, s in ((214, 80, "1"), (214, 34, "2"), (36, 34, "3"), (36, 80, "4")):
        figure.text((x, y), s, size=9, bold=True)
    axes = Axes(
        figure,
        corner=(312, 6),
        size=(214, 76),
        x_range=(0, 320),
        y_range=(0.05, 6),
        x_label="enthalpy h [kJ/kg]",
        y_label="pressure [bar]",
        x_ticks=(0, 100, 200, 300),
        y_ticks={0.1: "1", 0.2: "2", 0.5: "5", 1: "10", 2: "20", 5: "50"},
        y_logarithmic=True,
    )
    # R-134a at saturation: temperature [°C], pressure [MPa], h liquid and h vapor [kJ/kg]
    saturation = (
        (-40, 0.0512, 0, 225.9),
        (-30, 0.0844, 12.6, 232.2),
        (-20, 0.1328, 25.5, 238.4),
        (-10, 0.2007, 38.5, 244.5),
        (0, 0.293, 51.8, 250.5),
        (10, 0.4149, 65.4, 256.2),
        (20, 0.5721, 79.3, 261.6),
        (30, 0.7706, 93.6, 266.7),
        (40, 1.0171, 108.3, 271.3),
        (50, 1.3186, 123.5, 275.3),
        (60, 1.6828, 139.4, 278.5),
        (70, 2.1182, 156.1, 280.5),
        (80, 2.6353, 174.2, 280.7),
        (90, 3.2469, 194.8, 277.9),
        (100, 3.9751, 224.7, 259.4),
    )
    axes.polyline(
        [(liquid, pressure) for _, pressure, liquid, _ in saturation]
        + [(241.6, 4.059)]
        + [(vapor, pressure) for _, pressure, _, vapor in reversed(saturation)],
        thickness=0.9,
        style="dashed",
    )
    figure.polygon(
        [
            (axes.paper_x(h), axes.paper_y(pressure))
            for h, pressure in (
                (suction_enthalpy, 0.14),
                (discharge_enthalpy, 0.8),
                (liquid_enthalpy, 0.8),
                (liquid_enthalpy, 0.14),
            )
        ],
        thickness=1.7,
    )
    for tail, tip in (
        ((liquid_enthalpy + 90, 0.8), (liquid_enthalpy + 60, 0.8)),
        ((liquid_enthalpy + 50, 0.14), (liquid_enthalpy + 85, 0.14)),
        ((liquid_enthalpy, 0.45), (liquid_enthalpy, 0.3)),
        ((suction_enthalpy + 17, 0.34), (suction_enthalpy + 21, 0.4)),
    ):
        figure.arrowhead(
            (axes.paper_x(tail[0]), axes.paper_y(tail[1])),
            (axes.paper_x(tip[0]), axes.paper_y(tip[1])),
            size=6,
        )
    axes.dots(
        [
            (suction_enthalpy, 0.14),
            (discharge_enthalpy, 0.8),
            (liquid_enthalpy, 0.8),
            (liquid_enthalpy, 0.14),
        ],
        radius=2.2,
    )
    axes.text((suction_enthalpy + 5, 0.107), "1", size=8.5, anchor="start", bold=True)
    axes.text((discharge_enthalpy + 4, 0.85), "2", size=8.5, anchor="start", bold=True)
    axes.text((liquid_enthalpy - 4, 0.9), "3", size=8.5, anchor="end", bold=True)
    axes.text((liquid_enthalpy - 5, 0.15), "4", size=8.5, anchor="end", bold=True)
    axes.text((185, 0.96), "condensing at 31 °C", size=7.2)
    axes.text((168, 0.168), "evaporating at −19 °C", size=7.2)
    axes.text((liquid_enthalpy + 5, 0.34), "throttle", size=7.2, anchor="start")
    axes.text((suction_enthalpy + 27, 0.28), "work", size=7.2, anchor="start")
    axes.text((40, 1.7), "liquid", size=7.5, italic=True)
    axes.text((302, 1.9), "gas", size=7.5, italic=True)
    axes.text((205, 1.75), "liquid + vapor", size=7.5, italic=True)
