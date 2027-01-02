"""Calculations for pictures of signals."""

from math import log10


def decibels(ratio: complex) -> float:
    """Level of an amplitude ratio, such as the gain at one frequency: 20 log10 of its size."""
    return 20 * log10(abs(ratio))
