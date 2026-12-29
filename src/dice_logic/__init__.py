"""Public API for dice_logic."""

from .constants import (
    QUANTITY_LIMITS,
    SIDES_LIMITS,
    ValueLimits,
)
from .core import (
    throw_dice,
    throw_die,
    throw_set,
)
from .dice_statistics import build_dice_set
from .face_generation import get_die_faces
from .iteration import gen_dice
from .types import (
    DiceSet,
    DiceType,
)
from .validation import (
    validate_quantity,
    validate_sides,
)

__all__ = [
    "throw_die",
    "throw_dice",
    "throw_set",
    "gen_dice",
    "get_die_faces",
    "build_dice_set",
    "DiceSet",
    "DiceType",
    "validate_quantity",
    "validate_sides",
    "ValueLimits",
    "QUANTITY_LIMITS",
    "SIDES_LIMITS",
]
