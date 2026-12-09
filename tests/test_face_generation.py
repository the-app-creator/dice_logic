
import pytest

from constants import DICE_CASES
from dice_logic.face_generation import (
    get_die_faces,
    _is_prime,
    _is_composite,
)
from dice_logic.types import DiceType


@pytest.mark.parametrize("dice_type, expected", DICE_CASES )
def test_get_die_faces(dice_type, expected):
    assert get_die_faces(4, dice_type) == expected


def test_get_die_faces_accepts_string():
    assert get_die_faces(4, "odd") == [1, 3, 5, 7]


@pytest.mark.parametrize("sides", [1, 121, 0, -1])
def test_get_die_faces_rejects_invalid_sides(sides):
    with pytest.raises(ValueError):
        get_die_faces(sides)


@pytest.mark.parametrize(
    "sides",
    [6.5, "6", True, None],
)
def test_get_die_faces_rejects_non_integer_sides(sides):
    with pytest.raises(TypeError):
        get_die_faces(sides)


@pytest.mark.parametrize(
    "dice_type",
    ["unknown", "", "ODD"],
)
def test_get_die_faces_rejects_invalid_type(dice_type):
    with pytest.raises(ValueError):
        get_die_faces(4, dice_type)


@pytest.mark.parametrize(
    "dice_type",
    [None, 1, True, 1.5],
)
def test_get_die_faces_rejects_invalid_type_argument(dice_type):
    with pytest.raises(TypeError):
        get_die_faces(4, dice_type)


def test_get_die_faces_prime_larger_set():
    assert get_die_faces(6, DiceType.PRIME) == [
        2, 3, 5, 7, 11, 13
    ]


def test_get_die_faces_power_larger_set():
    assert get_die_faces(6, DiceType.POWER_2) == [
        1, 2, 4, 8, 16, 32
    ]


def test_get_die_faces_fibonacci_larger_set():
    assert get_die_faces(6, DiceType.FIBONACCI) == [
        1, 2, 3, 5, 8, 13
    ]


def test_get_die_faces_cube_larger_set():
    assert get_die_faces(6, DiceType.CUBE) == [
        1, 8, 27, 64, 125, 216
    ]


def test_get_die_faces_composite_larger_set():
    assert get_die_faces(6, DiceType.COMPOSITE) == [
        4, 6, 8, 9, 10, 12
    ]


def test_all_dice_types_are_covered():
    tested_types = {dice_type for dice_type, _ in DICE_CASES}

    assert tested_types == set(DiceType)


def test_get_die_faces_accepts_maximum_sides():
    assert len(get_die_faces(120)) == 120


def test_is_prime_rejects_numbers_below_two():
    assert _is_prime(1) is False


def test_is_composite_rejects_numbers_below_four():
    assert _is_composite(3) is False

