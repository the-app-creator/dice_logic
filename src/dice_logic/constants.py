"""Global constants used throughout dice_logic."""

from typing import NamedTuple


class ValueLimits(NamedTuple):
    """Defines the minimum and maximum permitted values."""

    minimum: int
    maximum: int


# region <Dice Quantity>

MIN_DICE_QUANTITY = 1
MAX_DICE_QUANTITY = 99

QUANTITY_LIMITS = ValueLimits(
    MIN_DICE_QUANTITY,
    MAX_DICE_QUANTITY,
)

DICE_QUANTITY_MESSAGE = (
    f"Number of dice must be between {MIN_DICE_QUANTITY} and {MAX_DICE_QUANTITY}."
)

# endregion


# region <Dice Sides>

MIN_DICE_SIDES = 2
MAX_DICE_SIDES = 120

SIDES_LIMITS = ValueLimits(
    MIN_DICE_SIDES,
    MAX_DICE_SIDES,
)

DICE_SIDES_MESSAGE = (
    f"Number of sides must be between {MIN_DICE_SIDES} and {MAX_DICE_SIDES}."
)

# endregion
