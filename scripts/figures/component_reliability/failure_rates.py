"""Component failure rates: life curves, Weibull analysis, accelerated tests and mission profiles."""

import random
from math import exp, log

from drawing import Axes, Figure, LineStyle, picture

BOLTZMANN_EV_PER_KELVIN = 8.617333e-5


def arrhenius(activation_energy_ev: float, use_celsius: float, stress_celsius: float) -> float:
    """How many times faster a failure mechanism runs at the stress temperature than in use."""
    return exp(
        activation_energy_ev
        / BOLTZMANN_EV_PER_KELVIN
        * (1 / (use_celsius + 273.15) - 1 / (stress_celsius + 273.15))
    )


@picture()
def bathtub_curve(figure: Figure) -> None:
    """Early, random and wear-out failures add up to one curve that is low during the useful life."""
    axes = Axes(
        figure,
        x_range=(0, 20),
        y_range=(0, 100),
        x_label="time in use [years]",
        y_label="failure rate [FIT]",
        x_ticks=(0, 5, 10, 15, 20),
        y_ticks=(0, 50, 100),
    )

    def early_failures(years: float) -> float:
        return 26 * max(years, 0.02) ** (-0.6)

    def random_failures(years: float) -> float:
        return 12

    def wear_out_failures(years: float) -> float:
        return 6 * 6 * (years / 17) ** 5

    def all_failures(years: float) -> float:
        return early_failures(years) + random_failures(years) + wear_out_failures(years)

    # gray band: the useful life
    figure.rectangle(
        (axes.paper_x(3), axes.top),
        size=(axes.paper_x(15) - axes.paper_x(3), axes.height),
        fill="light-gray",
        thickness=0,
    )
    axes.curve(all_failures, from_x=0.1, to_x=20, thickness=1.5)
    axes.curve(early_failures, from_x=0.1, to_x=20, thickness=0.8, style="dashed")
    axes.curve(wear_out_failures, from_x=0, to_x=20, thickness=0.8, style="dotted")
    axes.horizontal_line(12, style="dash-dot", thickness=0.6)
    axes.vertical_line(15)
    axes.text((1.7, 78), "early failures:", anchor="start", bold=True)
    axes.text((1.7, 66), "defects, β < 1", anchor="start")
    axes.text((9, 44), "useful life:", bold=True)
    axes.text((9, 32), "random, β ≈ 1")
    axes.text((14.6, 84), "required life", anchor="end")
    axes.text((15.4, 84), "wear-out:", anchor="start", bold=True)
    axes.text((15.4, 72), "β > 1", anchor="start")


@picture()
def survival_at_constant_failure_rate(figure: Figure) -> None:
    """The share of survivors falls exponentially, and only 37% are left after one MTTF."""
    axes = Axes(
        figure,
        x_range=(0, 3),
        y_range=(0, 1.05),
        x_label="time t / MTTF",
        y_label="share surviving",
        x_ticks=(0, 0.5, 1, 1.5, 2, 2.5, 3),
        y_ticks={0: "0", 0.5: "50%", 1: "100%"},
    )
    axes.curve(lambda t: exp(-t))
    axes.curve(lambda t: 1 - t, from_x=0, to_x=1, thickness=0.8, style="dashed")
    axes.line((1, 0), (1, exp(-1)), thickness=0.7, style="dashed")
    axes.line((0, exp(-1)), (1, exp(-1)), thickness=0.7, style="dashed")
    axes.dots([(1, exp(-1))], radius=2.2)
    axes.text((1.07, 0.42), "37% survive to the MTTF", anchor="start")
    axes.text((0.42, 0.82), "*R* = e^{−λt}", anchor="start")
    axes.text((0.08, 0.12), "approx. 1 − λt", anchor="start")
    # the card's example: 1000 FIT for 8000 hours is 0.8% of the boards
    assert abs(1 - exp(-1000e-9 * 8000) - 0.00797) < 1e-4


@picture()
def weibull_life_test(figure: Figure) -> None:
    """On Weibull paper the failed parts of a life test lie on a straight line that gives B10."""
    rng = random.Random(4)

    def weibull_height(failed_share: float) -> float:
        """Height on Weibull paper, where a Weibull distribution is a straight line."""
        return log(-log(1 - failed_share))

    axes = Axes(
        figure,
        x_range=(100, 10000),
        y_range=(weibull_height(0.01), weibull_height(0.995)),
        x_label="life [cycles]",
        y_label="failed",
        x_ticks={100: "100", 1000: "1000", 10000: "10 000"},
        y_ticks={
            weibull_height(0.01): "1%",
            weibull_height(0.1): "10%",
            weibull_height(0.632): "63%",
            weibull_height(0.99): "99%",
        },
        x_logarithmic=True,
    )
    beta, eta = 3.0, 2000.0
    lives = sorted(eta * (-log(1 - rng.random())) ** (1 / beta) for _ in range(12))
    axes.curve(lambda cycles: beta * log(cycles / eta))
    axes.curve(lambda cycles: log(cycles / 4000), thickness=0.9, style="dashed")
    # median rank: the failed share that belongs to the i-th failure of 12
    points = [(life, weibull_height((i + 0.7) / 12.4)) for i, life in enumerate(lives)]
    axes.dots(points, radius=1.8, fill="white")
    b10 = eta * 0.10536 ** (1 / beta)
    axes.line(
        (b10, weibull_height(0.01)), (b10, weibull_height(0.1)), thickness=0.7, style="dotted"
    )
    axes.line(
        (eta, weibull_height(0.01)), (eta, weibull_height(0.632)), thickness=0.7, style="dotted"
    )
    axes.text((b10 * 1.03, weibull_height(0.03)), "*B*_{10} = 945", size=6.8, anchor="start")
    axes.text((eta * 1.06, weibull_height(0.014)), "η = 2000", anchor="start")
    axes.text((3200, weibull_height(0.92)), "wear-out, β = 3", anchor="start")
    axes.text((112, weibull_height(0.15)), "random, β = 1", anchor="start")
    assert abs(b10 - 945) < 2


@picture()
def failure_rate_bound_without_failures(figure: Figure) -> None:
    """The more device hours pass without a failure, the lower the proven upper failure rate."""
    axes = Axes(
        figure,
        x_range=(1e6, 1e9),
        y_range=(1, 5000),
        x_label="equivalent device hours T",
        y_label="upper bound [FIT]",
        x_logarithmic=True,
        y_logarithmic=True,
    )
    styles: dict[float, LineStyle] = {0.95: "dashed", 0.6: "solid"}
    for confidence, style in styles.items():
        axes.curve(
            lambda hours, *, confidence=confidence: -log(1 - confidence) / hours * 1e9, style=style
        )
    # 231 parts for 1000 h at 125 °C, counted as hours at 55 °C
    test_hours = 231 * 1000 * arrhenius(0.7, 55, 125)
    bound_fit = -log(0.4) / test_hours * 1e9
    axes.line((test_hours, 1), (test_hours, bound_fit), thickness=0.7, style="dotted")
    axes.line((1e6, bound_fit), (test_hours, bound_fit), thickness=0.7, style="dotted")
    axes.dots([(test_hours, bound_fit)], radius=2.2)
    axes.text((2.1e7, 160), "95% confidence (dashed)", anchor="start", white_background=True)
    axes.text((4e7, 1.6), "60% (solid)", anchor="start")
    axes.text((1.2e6, 8), "231 parts · 1000 h · 78", anchor="start")
    axes.text((1.2e6, 3), "= 1.8·10^7 h: 51 FIT", anchor="start")
    assert abs(bound_fit - 51) < 1 and abs(arrhenius(0.7, 55, 125) - 77.6) < 0.5


@picture()
def arrhenius_acceleration(figure: Figure) -> None:
    """A hotter test runs faster, and the gain depends strongly on the activation energy."""
    axes = Axes(
        figure,
        x_range=(55, 175),
        y_range=(1, 5000),
        x_label="stress temperature [°C]",
        y_label="acceleration A_F",
        x_ticks=(55, 85, 125, 150, 175),
        y_logarithmic=True,
    )
    styles: dict[float, LineStyle] = {0.5: "dotted", 0.7: "solid", 0.9: "dashed"}
    for energy, style in styles.items():
        axes.curve(lambda celsius, *, energy=energy: arrhenius(energy, 55, celsius), style=style)
    axes.dots([(125, arrhenius(0.7, 55, 125))], radius=2.2)
    axes.vertical_line(125, style="dotted", thickness=0.6, to_y=77.6)
    axes.text((127, 5), "78 at 125 °C", anchor="start")
    axes.text((119, 900), "*E*_a = 0.9 eV", anchor="end")
    axes.text((151, 480), "0.7 eV", anchor="start", white_background=True)
    axes.text((152, 19), "0.5 eV", anchor="start")


@picture()
def thermal_cycling_life(figure: Figure) -> None:
    """Smaller temperature swings give many more cycles, and bond wires gain more than solder."""
    axes = Axes(
        figure,
        x_range=(20, 250),
        y_range=(100, 1e6),
        x_label="temperature swing ΔT [K]",
        y_label="cycles to failure",
        x_ticks={20: "20", 50: "50", 100: "100", 200: "200"},
        x_logarithmic=True,
        y_logarithmic=True,
    )
    axes.curve(lambda swing: 1000 * (205 / swing) ** 2)
    axes.curve(lambda swing: 1000 * (205 / swing) ** 4, style="dashed")
    axes.dots([(205, 1000), (60, 1000 * (205 / 60) ** 2)], radius=2.2)
    axes.line((60, 100), (60, 11674), thickness=0.7, style="dotted")
    axes.text((192, 330), "test: 1000 cycles, 205 K", anchor="end")
    axes.text((56, 5200), "11 700 cycles in use", anchor="end", white_background=True)
    axes.text((70, 1.6e5), "bond wire, *m* = 4", anchor="start")
    axes.text((24, 28000), "solder, *m* = 2", anchor="start", white_background=True)
    assert abs((205 / 60) ** 2 - 11.67) < 0.02


@picture()
def humidity_lifetime_peck(figure: Figure) -> None:
    """The service years that a 1000 h humidity test covers fall with humidity and temperature."""

    def peck(humidity: float, use_celsius: float) -> float:
        """Acceleration of the test at 85 °C and 85% humidity over the given use conditions."""
        return (85 / humidity) ** 3 * arrhenius(0.7, use_celsius, 85)

    axes = Axes(
        figure,
        x_range=(30, 85),
        y_range=(0.1, 200),
        x_label="relative humidity in use [%]",
        y_label="years",
        x_ticks=(30, 40, 50, 60, 70, 85),
        y_ticks={0.1: "0.1", 1: "1", 10: "10", 100: "100"},
        y_logarithmic=True,
    )
    styles: dict[float, LineStyle] = {30: "dashed", 40: "solid", 60: "dotted"}
    for celsius, style in styles.items():
        axes.curve(
            lambda humidity, *, celsius=celsius: peck(humidity, celsius) * 1000 / 8760, style=style
        )
    years_at_40 = peck(60, 40) * 1000 / 8760
    axes.dots([(60, years_at_40)], radius=2.2)
    axes.text((40, 54), "30 °C", white_background=True)
    axes.text((40, 23), "40 °C", white_background=True)
    axes.text((40, 4.8), "60 °C", white_background=True)
    axes.text((62, 62), "40 °C, 60%: 8.4 years", anchor="start")
    axes.arrow((67, 52), (60.7, 11), thickness=0.6, head_size=4)
    assert abs(years_at_40 - 8.4) < 0.1


@picture()
def mission_profile_damage(figure: Figure) -> None:
    """Counted as hours at 125 °C, the few hot hours in the vehicle do most of the damage."""
    # (junction temperature in °C, hours spent there)
    profile = ((25, 1600), (60, 3200), (90, 2400), (110, 640), (125, 160))
    equivalent_hours = [hours / arrhenius(0.7, celsius, 125) for celsius, hours in profile]
    charts = (
        ([hours for _, hours in profile], "hours in the vehicle", 3600),
        (equivalent_hours, "same damage as hours at 125 °C", 500),
    )
    for i, (values, title, full_scale) in enumerate(charts):
        left = 12 + 128 * i
        figure.text((left + 55, 9), title, bold=True)
        figure.line((left, 72), (left + 112, 72), thickness=0.8)
        for k, value in enumerate(values):
            height = 52 * value / full_scale
            figure.rectangle(
                (left + 5 + 21.5 * k, 72 - height),
                size=(16, height),
                fill="gray" if i == 0 else "hatched",
            )
            figure.text((left + 13 + 21.5 * k, 69.5 - height), f"{value:.0f}", size=6.8)
            figure.text((left + 13 + 21.5 * k, 80), f"{profile[k][0]}", size=7)
        figure.text((left + 56, 90), "junction temperature [°C]", size=7)
