"""Dice configuration definitions."""

from dataclasses import dataclass

from .types import DiceType
from .validation import (
    validate_dice_type,
    validate_quantity,
    validate_sides,
)


@dataclass(frozen=True)
class DiceDefinition:
    """Defines a named group of dice."""

    name: str
    quantity: int
    sides: int
    dice_type: DiceType = DiceType.STANDARD

    def __post_init__(self) -> None:
        """Validate the dice definition."""

        if not isinstance(self.name, str):
            raise TypeError("name must be a string")

        if not self.name.strip():
            raise ValueError("name must not be empty")

        validate_quantity(self.quantity)
        validate_sides(self.sides)

        if not isinstance(self.dice_type, DiceType):
            raise TypeError("dice_type must be a DiceType")

        validate_dice_type(self.dice_type)
