import pytest

from dice_logic.dice_statistics import build_dice_set

# region <build_dice_set: basic statistics>


def test_build_dice_set_returns_expected_data():
    rolls = [2, 3, 4, 5, 6]

    result = build_dice_set(5, 6, rolls)

    assert result == {
        "count": 5,
        "sides": 6,
        "rolls": [2, 3, 4, 5, 6],
        "high": 6,
        "low": 2,
        "total": 20,
        "math_average": 4.0,
        "int_average": 4,
        "roll_modulus": 0,
        "math_median": 4,
        "int_median": 4,
        "fractional_median": False,
    }


def test_build_dice_set_calculates_average_with_remainder():
    result = build_dice_set(5, 6, [1, 2, 4, 5, 6])

    assert result["total"] == 18
    assert result["math_average"] == 3.6
    assert result["int_average"] == 3
    assert result["roll_modulus"] == 3


# endregion


# region <build_dice_set: median>


def test_build_dice_set_calculates_odd_median():
    result = build_dice_set(3, 6, [2, 4, 6])

    assert result["math_median"] == 4
    assert result["int_median"] == 4
    assert result["fractional_median"] is False


def test_build_dice_set_calculates_even_fractional_median():
    result = build_dice_set(4, 6, [1, 2, 3, 4])

    assert result["math_median"] == 2.5
    assert result["int_median"] == 2
    assert result["fractional_median"] is True


def test_build_dice_set_calculates_even_integer_median():
    result = build_dice_set(4, 8, [1, 3, 5, 7])

    assert result["math_median"] == 4
    assert result["int_median"] == 4
    assert result["fractional_median"] is False


def test_build_dice_set_calculates_even_repeated_median():
    result = build_dice_set(4, 6, [1, 3, 3, 7])

    assert result["math_median"] == 3
    assert result["int_median"] == 3
    assert result["fractional_median"] is False


# endregion


# region <build_dice_set: roll data>


def test_build_dice_set_preserves_roll_order():
    rolls = [6, 1, 4, 2]

    result = build_dice_set(4, 6, rolls)

    assert result["rolls"] == rolls


def test_build_dice_set_copies_rolls_list():
    rolls = [1, 2, 3]

    result = build_dice_set(3, 6, rolls)

    result["rolls"].append(4)

    assert rolls == [1, 2, 3]


def test_build_dice_set_accepts_custom_die_values():
    result = build_dice_set(3, 6, [1, 24, 720])

    assert result["high"] == 720
    assert result["low"] == 1
    assert result["total"] == 745


def test_build_dice_set_does_not_modify_original_rolls():
    rolls = [1, 2, 3]

    original = rolls.copy()

    build_dice_set(3, 6, rolls)

    assert rolls == original


# endregion


# region <build_dice_set: validation>


@pytest.mark.parametrize("sides", [1, 121])
def test_build_dice_set_rejects_invalid_sides(sides):
    with pytest.raises(ValueError):
        build_dice_set(2, sides, [1, 2])


@pytest.mark.parametrize("quantity", [0, 100])
def test_build_dice_set_rejects_invalid_quantity(quantity):
    with pytest.raises(ValueError):
        build_dice_set(quantity, 6, [1, 2])


def test_build_dice_set_rejects_quantity_mismatch():
    with pytest.raises(ValueError):
        build_dice_set(3, 6, [1, 2])


@pytest.mark.parametrize(
    "rolls",
    [6.5, "6", True, None],
)
def test_build_dice_set_rejects_non_list_rolls(rolls):
    with pytest.raises(TypeError):
        build_dice_set(1, 6, rolls)


@pytest.mark.parametrize(
    "rolls",
    [[True], [1.5], ["2"], [None]],
)
def test_build_dice_set_rejects_invalid_roll_values(rolls):
    with pytest.raises(TypeError):
        build_dice_set(1, 6, rolls)


# endregion
