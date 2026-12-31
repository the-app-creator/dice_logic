"""Fundamental dice rolling functionality."""

from random import choice

from .definitions import DiceDefinition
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


def throw_dice_set(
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


def throw_dice_groups(
    dice_groups: list[DiceDefinition],
) -> dict[str, list[int]]:
    """Roll multiple heterogeneous dice groups."""

    if not isinstance(dice_groups, list):
        raise TypeError("dice_groups must be a list")

    if not dice_groups:
        raise ValueError("dice_groups must contain at least one group")

    names = set()

    for dice_group in dice_groups:
        if not isinstance(dice_group, DiceDefinition):
            raise TypeError("each dice group must be a DiceDefinition")

        if dice_group.name in names:
            raise ValueError(f"Duplicate dice group name: {dice_group.name}")

        names.add(dice_group.name)

    return {
        dice_group.name: list(
            gen_dice(
                dice_group.quantity,
                dice_group.sides,
                dice_group.dice_type,
            )
        )
        for dice_group in dice_groups
    }


# endregion
