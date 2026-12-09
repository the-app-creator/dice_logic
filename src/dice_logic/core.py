"""Fundamental dice rolling functionality."""

from random import choice

from .dice_statistics import build_dice_set
from .face_generation import get_die_faces
from .iteration import gen_dice
from .types import DiceSet, DiceType

# region Dices: <Base Dice Logic>


def throw_die(
    sides: int = 6,
    dice_type: DiceType | str = DiceType.STANDARD,
) -> int:
    """Roll a single die and return its result."""

    faces = get_die_faces(sides, dice_type)

    return choice(faces)


def throw_dice(
    quantity: int = 2,
    sides: int = 6,
    dice_type: DiceType | str = DiceType.STANDARD,
) -> list[int]:
    """Roll multiple dice and return their results as a list."""

    return list(gen_dice(quantity, sides, dice_type))


def throw_set(
    quantity: int = 2,
    sides: int = 6,
    dice_type: DiceType | str = DiceType.STANDARD,
) -> DiceSet:
    """Roll multiple dice and return their results with statistical data."""

    rolls = throw_dice(quantity, sides, dice_type)

    return build_dice_set(
        quantity,
        sides,
        rolls,
    )


# endregion
