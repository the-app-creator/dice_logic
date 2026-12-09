
"""Statistical analysis of dice rolls."""

from math import floor
from statistics import median

from .types import DiceSet
from .validation import (
    validate_rolls,
    validate_sides,
)


def build_dice_set(
    quantity: int,
    sides: int,
    rolls: list[int],
) -> DiceSet:
    """Build a statistical summary of dice rolls."""

    validate_sides(sides)
    validate_rolls(quantity, rolls)

    total = sum(rolls)

    # Average
    math_average = total / quantity
    integer_average, modulus_average = divmod(total, quantity)

    # Median
    median_value = median(rolls)
    integer_median = floor(median_value)
    fractional_median = not float(median_value).is_integer()

    # Extremes
    highest = max(rolls)
    lowest = min(rolls)

    return {
        "count": quantity,
        "sides": sides,
        "rolls": rolls.copy(),
        "high": highest,
        "low": lowest,
        "total": total,
        "math_average": math_average,
        "int_average": integer_average,
        "roll_modulus": modulus_average,
        "math_median": median_value,
        "int_median": integer_median,
        "fractional_median": fractional_median,
    }
