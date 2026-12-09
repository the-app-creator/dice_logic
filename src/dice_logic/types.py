"""Type definitions for dice generation and statistical results."""

from collections.abc import Callable, Mapping
from enum import Enum
from typing import TypedDict


class DiceType(Enum):
    """Supported dice generation types."""

    STANDARD = "standard"

    ODD = "odd"
    EVEN = "even"

    PRIME = "prime"
    COMPOSITE = "composite"
    FACTORIAL = "factorial"
    TRIANGULAR = "triangular"
    # Fibonacci numbers, excluding the initial 0 and repeated 1.
    FIBONACCI = "fibonacci"

    SQUARE = "square"
    CUBE = "cube"

    POWER_2 = "power_2"
    POWER_3 = "power_3"

    MULTI_3 = "multi_3"
    MULTI_5 = "multi_5"
    MULTI_7 = "multi_7"
    MULTI_10 = "multi_10"


FaceGenerator = Callable[[int], list[int]]

DiceGenerators = Mapping[DiceType, FaceGenerator]


class DiceSet(TypedDict):
    """Statistical summary of a dice roll."""

    count: int
    sides: int
    rolls: list[int]
    high: int
    low: int
    total: int
    math_average: float
    int_average: int
    roll_modulus: int
    math_median: int | float
    int_median: int
    fractional_median: bool
