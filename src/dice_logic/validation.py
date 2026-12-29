"""Input validation helpers."""

from .constants import (
    DICE_QUANTITY_MESSAGE,
    DICE_SIDES_MESSAGE,
    QUANTITY_LIMITS,
    SIDES_LIMITS,
)
from .types import DiceType


def validate_quantity(quantity: int) -> None:
    """Validate the number of dice against its permitted range."""

    if type(quantity) is not int:
        raise TypeError("quantity must be an integer")

    if not QUANTITY_LIMITS.minimum <= quantity <= QUANTITY_LIMITS.maximum:
        raise ValueError(DICE_QUANTITY_MESSAGE)


def validate_sides(sides: int) -> None:
    """Validate the number of sides against its permitted range."""

    if type(sides) is not int:
        raise TypeError("sides must be an integer")

    if not SIDES_LIMITS.minimum <= sides <= SIDES_LIMITS.maximum:
        raise ValueError(DICE_SIDES_MESSAGE)


def validate_dice_type(dice_type: DiceType | str) -> None:
    """Validate the dice type."""

    if isinstance(dice_type, DiceType):
        return

    if type(dice_type) is not str:
        raise TypeError("dice_type must be a DiceType or string")

    try:
        DiceType(dice_type)
    except ValueError:
        raise ValueError(f"Unsupported dice type: {dice_type}") from None


def validate_roll_values(rolls: list[int]) -> None:
    """Validate that every roll result is an integer."""

    if not isinstance(rolls, list):
        raise TypeError("rolls must be a list")

    for roll in rolls:
        if type(roll) is not int:
            raise TypeError("each roll must be an integer")


def validate_rolls(
    quantity: int,
    rolls: list[int],
) -> None:
    """Validate the dice results."""

    validate_quantity(quantity)

    if not isinstance(rolls, list):
        raise TypeError("rolls must be a list")

    if quantity != len(rolls):
        raise ValueError("quantity must match the number of rolls")

    validate_roll_values(rolls)
