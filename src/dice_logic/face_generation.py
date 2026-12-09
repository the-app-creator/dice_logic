"""Helper functions and generators for face_generation."""

from math import isqrt
from types import MappingProxyType

from .types import DiceGenerators, DiceType
from .validation import (
    validate_dice_type,
    validate_sides,
)

MULTIPLIERS = MappingProxyType(
    {
        DiceType.MULTI_3: 3,
        DiceType.MULTI_5: 5,
        DiceType.MULTI_7: 7,
        DiceType.MULTI_10: 10,
    }
)


# region <Helper functions for generators>


def _is_prime(number: int) -> bool:
    if number < 2:
        return False

    return all(number % divisor != 0 for divisor in range(2, isqrt(number) + 1))


def _is_composite(number: int) -> bool:
    if number < 4:
        return False

    return not _is_prime(number)


# endregion


# region <Generators for face_generation>


def _standard_faces(sides: int) -> list[int]:
    return list(range(1, sides + 1))


def _odd_faces(sides: int) -> list[int]:
    return list(range(1, sides * 2, 2))


def _even_faces(sides: int) -> list[int]:
    return list(range(2, sides * 2 + 1, 2))


def _prime_faces(sides: int) -> list[int]:
    faces = []
    candidate = 2

    while len(faces) < sides:
        if _is_prime(candidate):
            faces.append(candidate)

        candidate += 1

    return faces


def _composite_faces(sides: int) -> list[int]:
    faces = []
    candidate = 4

    while len(faces) < sides:
        if _is_composite(candidate):
            faces.append(candidate)

        candidate += 1

    return faces


def _factorial_faces(sides: int) -> list[int]:
    faces = []
    result = 1

    for number in range(1, sides + 1):
        result *= number
        faces.append(result)

    return faces


def _triangular_faces(sides: int) -> list[int]:
    return [number * (number + 1) // 2 for number in range(1, sides + 1)]


def _fibonacci_faces(sides: int) -> list[int]:
    fib = [1, 2]

    while len(fib) < sides:
        fib.append(fib[-1] + fib[-2])

    return fib[:sides]


def _square_faces(sides: int) -> list[int]:
    return [base**2 for base in range(1, sides + 1)]


def _cube_faces(sides: int) -> list[int]:
    return [base**3 for base in range(1, sides + 1)]


def _power_2_faces(sides: int) -> list[int]:
    return [2**exponent for exponent in range(sides)]


def _power_3_faces(sides: int) -> list[int]:
    return [3**exponent for exponent in range(sides)]


def _multiples_faces(sides: int, multiplier: int) -> list[int]:
    return [multiplier * base for base in range(1, sides + 1)]


# endregion


# Generation configuration
DICE_GENERATORS: DiceGenerators = MappingProxyType(
    {
        DiceType.STANDARD: _standard_faces,
        DiceType.ODD: _odd_faces,
        DiceType.EVEN: _even_faces,
        DiceType.PRIME: _prime_faces,
        DiceType.COMPOSITE: _composite_faces,
        DiceType.FACTORIAL: _factorial_faces,
        DiceType.TRIANGULAR: _triangular_faces,
        DiceType.FIBONACCI: _fibonacci_faces,
        DiceType.SQUARE: _square_faces,
        DiceType.CUBE: _cube_faces,
        DiceType.POWER_2: _power_2_faces,
        DiceType.POWER_3: _power_3_faces,
    }
)


def get_die_faces(
    sides: int = 6,
    dice_type: DiceType | str = DiceType.STANDARD,
) -> list[int]:
    """Generate the possible faces for a given dice type."""

    validate_sides(sides)
    validate_dice_type(dice_type)

    if isinstance(dice_type, str):
        dice_type = DiceType(dice_type)

    if dice_type in MULTIPLIERS:
        return _multiples_faces(sides, MULTIPLIERS[dice_type])

    generator = DICE_GENERATORS.get(dice_type)

    if generator is None:
        raise ValueError("Unsupported dice type")

    return generator(sides)
