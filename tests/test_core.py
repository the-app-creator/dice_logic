import pytest
from constants import DICE_CASES

from dice_logic.core import (
    throw_dice,
    throw_die,
    throw_set,
)

# region <throw_die tests>


def test_throw_die_minimum_sides():
    result = throw_die(2)

    assert 1 <= result <= 2


def test_throw_die_maximum_sides():
    result = throw_die(120)

    assert 1 <= result <= 120


@pytest.mark.parametrize("sides", [1, 121])
def test_throw_die_invalid_sides(sides):
    with pytest.raises(ValueError):
        throw_die(sides)


@pytest.mark.parametrize("sides", [6.5, "6", True, None])
def test_throw_die_rejects_non_integer_sides(sides):
    with pytest.raises(TypeError):
        throw_die(sides)


@pytest.mark.parametrize(
    "dice_type",
    ["unknown", "", "ODD"],
)
def test_throw_die_rejects_invalid_dice_type(dice_type):
    with pytest.raises(ValueError):
        throw_die(6, dice_type)


@pytest.mark.parametrize(
    "dice_type",
    [None, 123, True, 1.5],
)
def test_throw_die_rejects_invalid_dice_type_argument(dice_type):
    with pytest.raises(TypeError):
        throw_die(6, dice_type)


# endregion


# region <throw_dice tests>


def test_throw_dice_returns_list():
    rolls = throw_dice(5, 6)

    assert isinstance(rolls, list)
    assert len(rolls) == 5
    assert all(1 <= die <= 6 for die in rolls)


@pytest.mark.parametrize("quantity", [0, 100])
def test_throw_dice_rejects_invalid_quantity(quantity):
    with pytest.raises(ValueError):
        throw_dice(quantity)


@pytest.mark.parametrize("sides", [1, 121])
def test_throw_dice_rejects_invalid_sides(sides):
    with pytest.raises(ValueError):
        throw_dice(5, sides)


@pytest.mark.parametrize("quantity", [1.5, "5", True, None])
def test_throw_dice_rejects_non_integer_quantity(quantity):
    with pytest.raises(TypeError):
        throw_dice(quantity)


@pytest.mark.parametrize(
    "sides",
    [6.5, "6", True, None],
)
def test_throw_dice_rejects_non_integer_sides(sides):
    with pytest.raises(TypeError):
        throw_dice(5, sides)


# endregion


# region <throw_set tests>


def test_throw_set_returns_expected_data():
    result = throw_set(5, 6)

    assert result["count"] == 5
    assert result["sides"] == 6
    assert len(result["rolls"]) == 5
    assert result["total"] == sum(result["rolls"])
    assert result["high"] == max(result["rolls"])
    assert result["low"] == min(result["rolls"])


def test_throw_set_returns_correct_structure():
    result = throw_set(5, 6)

    expected_keys = {
        "count",
        "sides",
        "rolls",
        "high",
        "low",
        "total",
        "math_average",
        "int_average",
        "roll_modulus",
        "math_median",
        "int_median",
        "fractional_median",
    }

    assert set(result.keys()) == expected_keys


def test_throw_set_rejects_invalid_quantity():
    with pytest.raises(ValueError):
        throw_set(0, 6)


@pytest.mark.parametrize("sides", [1, 121])
def test_throw_set_rejects_invalid_sides(sides):
    with pytest.raises(ValueError):
        throw_set(5, sides)


@pytest.mark.parametrize(
    "dice_type",
    [None, 123, True, 1.5],
)
def test_throw_set_rejects_invalid_dice_type_argument(dice_type):
    with pytest.raises(TypeError):
        throw_set(5, 6, dice_type)


@pytest.mark.parametrize("dice_type, expected_faces", DICE_CASES)
def test_throw_die_returns_valid_face(dice_type, expected_faces):
    result = throw_die(4, dice_type)

    assert result in expected_faces


def test_throw_die_accepts_string_dice_type():
    result = throw_die(4, "odd")

    assert result in [1, 3, 5, 7]


@pytest.mark.parametrize("dice_type, expected_faces", DICE_CASES)
def test_throw_dice_returns_valid_faces(dice_type, expected_faces):
    rolls = throw_dice(20, 4, dice_type)

    assert len(rolls) == 20
    assert all(roll in expected_faces for roll in rolls)


def test_throw_dice_accepts_string_dice_type():
    rolls = throw_dice(20, 4, "prime")

    assert all(roll in [2, 3, 5, 7] for roll in rolls)


@pytest.mark.parametrize("dice_type, expected_faces", DICE_CASES)
def test_throw_set_supports_dice_types(dice_type, expected_faces):
    result = throw_set(20, 4, dice_type)

    assert result["count"] == 20
    assert result["sides"] == 4
    assert len(result["rolls"]) == 20
    assert all(roll in expected_faces for roll in result["rolls"])


def test_throw_set_accepts_string_dice_type():
    result = throw_set(10, 4, "even")

    assert all(roll in [2, 4, 6, 8] for roll in result["rolls"])


def test_throw_set_integrates_statistical_analysis(monkeypatch):
    rolls = [1, 2, 4, 5, 6]

    monkeypatch.setattr(
        "dice_logic.core.throw_dice",
        lambda quantity, sides, dice_type: rolls,
    )

    result = throw_set(5, 6)

    assert result["rolls"] == rolls
    assert result["total"] == 18
    assert result["math_average"] == 3.6
    assert result["math_median"] == 4


# endregion
