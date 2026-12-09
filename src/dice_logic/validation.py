
"""Input validation helpers."""

from .constants import (
    MIN_DICE_QUANTITY,
    MAX_DICE_QUANTITY,
    DICE_QUANTITY_MESSAGE,
    MIN_DICE_SIDES,
    MAX_DICE_SIDES,
    DICE_SIDES_MESSAGE,
)
from .types import DiceType


def validate_quantity(quantity: int) -> None:
    """Validate the number of dice against its permitted range."""

    if type(quantity) is not int:
        raise TypeError("quantity must be an integer")

    if not MIN_DICE_QUANTITY <= quantity <= MAX_DICE_QUANTITY:
        raise ValueError(DICE_QUANTITY_MESSAGE)


def validate_sides(sides: int) -> None:
    """Validate the number of sides against its permitted range."""

    if type(sides) is not int:
        raise TypeError("sides must be an integer")

    if not MIN_DICE_SIDES <= sides <= MAX_DICE_SIDES:
        raise ValueError(DICE_SIDES_MESSAGE)


def validate_dice_type(dice_type: DiceType | str) -> None:
    """Validate the dice type."""

    if isinstance(dice_type, DiceType):
        return

    if type(dice_type) is not str:
        raise TypeError(
            "dice_type must be a DiceType or string"
        )

    try:
        DiceType(dice_type)
    except ValueError:
        raise ValueError(
            f"Unsupported dice type: {dice_type}"
        ) from None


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
        raise ValueError(
            "quantity must match the number of rolls"
        )

    validate_roll_values(rolls)
