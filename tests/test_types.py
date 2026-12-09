from typing import is_typeddict

from dice_logic.types import DiceSet, DiceType


def test_dice_set_is_typed_dict():
    assert is_typeddict(DiceSet)


def test_dice_types_are_available():
    assert DiceType.STANDARD.value == "standard"
    assert DiceType.ODD.value == "odd"
    assert DiceType.EVEN.value == "even"
    assert DiceType.PRIME.value == "prime"
    assert DiceType.COMPOSITE.value == "composite"
    assert DiceType.FACTORIAL.value == "factorial"
    assert DiceType.TRIANGULAR.value == "triangular"
    assert DiceType.FIBONACCI.value == "fibonacci"
    assert DiceType.SQUARE.value == "square"
    assert DiceType.CUBE.value == "cube"
    assert DiceType.POWER_2.value == "power_2"
    assert DiceType.POWER_3.value == "power_3"
    assert DiceType.MULTI_3.value == "multi_3"
    assert DiceType.MULTI_5.value == "multi_5"
    assert DiceType.MULTI_7.value == "multi_7"
    assert DiceType.MULTI_10.value == "multi_10"


def test_dice_type_contains_sixteen_members():
    assert len(DiceType) == 16


def test_dice_set_fields():
    assert DiceSet.__annotations__ == {
        "count": int,
        "sides": int,
        "rolls": list[int],
        "high": int,
        "low": int,
        "total": int,
        "math_average": float,
        "int_average": int,
        "roll_modulus": int,
        "math_median": int | float,
        "int_median": int,
        "fractional_median": bool,
    }


def test_dice_set_is_total():
    assert DiceSet.__total__ is True
