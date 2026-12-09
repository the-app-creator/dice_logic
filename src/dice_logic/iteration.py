"""Base iteration function for dice logic."""

from collections.abc import Iterator
from random import choice

from .face_generation import get_die_faces
from .types import DiceType
from .validation import validate_quantity


def gen_dice(
    quantity: int = 1,
    sides: int = 6,
    dice_type: DiceType | str = DiceType.STANDARD,
) -> Iterator[int]:
    """Generate multiple dice results as an iterator."""

    validate_quantity(quantity)

    faces = get_die_faces(sides, dice_type)

    for _ in range(quantity):
        yield choice(faces)
