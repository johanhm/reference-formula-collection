"""Water and steam at saturation (IAPWS supplementary equations)."""

from math import exp, log
from typing import NamedTuple

GAS_CONSTANT = 461.526  # J/(kg K)
CRITICAL_TEMPERATURE = 647.096  # K
CRITICAL_PRESSURE = 22.064e6  # Pa
CRITICAL_DENSITY = 322.0  # kg/m³

# Each pair is (coefficient, exponent) of one term of the published equations.
PRESSURE_TERMS = (
    (-7.85951783, 1),
    (1.84408259, 1.5),
    (-11.7866497, 3),
    (22.6807411, 3.5),
    (-15.9618719, 4),
    (1.80122502, 7.5),
)
LIQUID_DENSITY_TERMS = (
    (1.99274064, 1),
    (1.09965342, 2),
    (-0.510839303, 5),
    (-1.75493479, 16),
    (-45.5170352, 43),
    (-6.74694450e5, 110),
)
VAPOR_DENSITY_TERMS = (
    (-2.03150240, 2),
    (-2.68302940, 4),
    (-5.38626492, 8),
    (-17.2991605, 18),
    (-44.7586581, 37),
    (-63.9201063, 71),
)
ENERGY_COEFFICIENTS = (-5.65134998e-8, 2690.66631, 127.287297, -135.003439, 0.981825814)


class SaturatedWater(NamedTuple):
    """Liquid and vapor in equilibrium; enthalpy and entropy are zero for liquid at 0.01 °C."""

    pressure: float  # Pa
    liquid_volume: float  # m³/kg
    vapor_volume: float  # m³/kg
    liquid_enthalpy: float  # J/kg
    vapor_enthalpy: float  # J/kg
    liquid_entropy: float  # J/(kg K)
    vapor_entropy: float  # J/(kg K)


def saturated_water(temperature: float) -> SaturatedWater:
    """Properties at a temperature in kelvin, from 273.16 to 647.096."""
    t = temperature / CRITICAL_TEMPERATURE
    q = 1 - temperature / CRITICAL_TEMPERATURE

    exponent = sum(c * q**e for c, e in PRESSURE_TERMS)
    slope = sum(c * e * q ** (e - 1) for c, e in PRESSURE_TERMS)
    pressure = CRITICAL_PRESSURE * exp(exponent / t)
    pressure_slope = -pressure / temperature * (log(pressure / CRITICAL_PRESSURE) + slope)

    liquid_density = CRITICAL_DENSITY * (1 + sum(c * q ** (e / 3) for c, e in LIQUID_DENSITY_TERMS))
    vapor_density = CRITICAL_DENSITY * exp(sum(c * q ** (e / 6) for c, e in VAPOR_DENSITY_TERMS))

    d = ENERGY_COEFFICIENTS
    alpha = 1000 * (
        -1135.905627715 + d[0] * t**-19 + d[1] * t + d[2] * t**4.5 + d[3] * t**5 + d[4] * t**54.5
    )
    phi = (
        1000
        / CRITICAL_TEMPERATURE
        * (
            2319.5246
            + 19 / 20 * d[0] * t**-20
            + d[1] * log(t)
            + 9 / 7 * d[2] * t**3.5
            + 5 / 4 * d[3] * t**4
            + 109 / 107 * d[4] * t**53.5
        )
    )
    return SaturatedWater(
        pressure=pressure,
        liquid_volume=1 / liquid_density,
        vapor_volume=1 / vapor_density,
        liquid_enthalpy=alpha + temperature / liquid_density * pressure_slope,
        vapor_enthalpy=alpha + temperature / vapor_density * pressure_slope,
        liquid_entropy=phi + pressure_slope / liquid_density,
        vapor_entropy=phi + pressure_slope / vapor_density,
    )
