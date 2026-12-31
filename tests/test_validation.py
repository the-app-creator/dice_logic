import pytest

from dice_logic.constants import (
    DICE_QUANTITY_MESSAGE,
    DICE_SIDES_MESSAGE,
    QUANTITY_LIMITS,
    SIDES_LIMITS,
)
from dice_logic.types import DiceType
from dice_logic.validation import (
    validate_dice_type,
    validate_quantity,
    validate_roll_values,
    validate_rolls,
    validate_sides,
)

# region <validate-type tests>


def test_validate_dice_type_accepts_enum():
    validate_dice_type(DiceType.STANDARD)


@pytest.mark.parametrize(
    "dice_type",
    [dice_type.value for dice_type in DiceType],
)
def test_validate_dice_type_accepts_all_valid_strings(dice_type):
    validate_dice_type(dice_type)


def test_validate_dice_type_rejects_unsupported_string():
    with pytest.raises(ValueError):
        validate_dice_type("unsupported")


@pytest.mark.parametrize(
    "dice_type",
    [123, True, None, 1.5],
)
def test_validate_dice_type_rejects_invalid_type(dice_type):
    with pytest.raises(TypeError):
        validate_dice_type(dice_type)


# endregion


# region <validate_quantity tests>


def test_validate_quantity_accepts_minimum():
    validate_quantity(1)


def test_validate_quantity_accepts_maximum():
    validate_quantity(99)


@pytest.mark.parametrize("quantity", [0, 100, -1])
def test_validate_quantity_rejects_out_of_range(quantity):
    with pytest.raises(ValueError):
        validate_quantity(quantity)


@pytest.mark.parametrize("quantity", [1.5, "5", True, None])
def test_validate_quantity_rejects_non_integer(quantity):
    with pytest.raises(TypeError):
        validate_quantity(quantity)


def test_validate_quantity_error_message():
    with pytest.raises(ValueError) as exc_info:
        validate_quantity(0)

    assert str(exc_info.value) == DICE_QUANTITY_MESSAGE


# endregion


# region <validate_sides tests>


def test_validate_sides_accepts_minimum():
    validate_sides(2)


def test_validate_sides_accepts_maximum():
    validate_sides(120)


@pytest.mark.parametrize("sides", [1, 121, -1])
def test_validate_sides_rejects_out_of_range(sides):
    with pytest.raises(ValueError):
        validate_sides(sides)


@pytest.mark.parametrize("sides", [6.5, "6", True, None])
def test_validate_sides_rejects_non_integer(sides):
    with pytest.raises(TypeError):
        validate_sides(sides)


def test_validate_sides_error_message():
    with pytest.raises(ValueError) as exc_info:
        validate_sides(1)

    assert str(exc_info.value) == DICE_SIDES_MESSAGE


# endregion


# region <validate_roll_values tests>


def test_validate_roll_values_accepts_empty_list():
    validate_roll_values([])


def test_validate_roll_values_accepts_integers():
    validate_roll_values([1, 2, 6])


def test_validate_roll_values_accepts_large_integers():
    # Custom dice can produce values greater than their side count.
    validate_roll_values([1, 2, 720])


def test_validate_roll_values_error_message():
    with pytest.raises(TypeError, match="each roll must be an integer"):
        validate_roll_values([1, True])


@pytest.mark.parametrize(
    "roll",
    [1.5, "2", True, None],
)
def test_validate_roll_values_rejects_non_integer(roll):
    with pytest.raises(TypeError):
        validate_roll_values([roll])


@pytest.mark.parametrize(
    "rolls",
    [6.5, "6", True, None],
)
def test_validate_roll_values_rejects_non_list(rolls):
    with pytest.raises(TypeError):
        validate_roll_values(rolls)


# endregion


# region <validate_rolls tests>


def test_validate_rolls_accepts_valid_rolls():
    validate_rolls(1, [2])


def test_validate_rolls_accepts_custom_die_values():
    validate_rolls(3, [1, 24, 720])


def test_validate_rolls_quantity_mismatch_error_message():
    with pytest.raises(ValueError, match="quantity must match the number of rolls"):
        validate_rolls(2, [1])


@pytest.mark.parametrize(
    "rolls",
    [6.5, "6", True, None],
)
def test_validate_rolls_rejects_non_list(rolls):
    with pytest.raises(TypeError):
        validate_rolls(2, rolls)


@pytest.mark.parametrize(
    ("quantity", "error"),
    [
        (0, ValueError),
        (100, ValueError),
        (True, TypeError),
        (1.5, TypeError),
    ],
)
def test_validate_rolls_rejects_invalid_quantity(quantity, error):
    with pytest.raises(error):
        validate_rolls(quantity, [1])


def test_validate_rolls_rejects_zero_quantity_with_empty_rolls():
    with pytest.raises(ValueError):
        validate_rolls(0, [])


@pytest.mark.parametrize(
    "rolls",
    [[1], [2, 4, 3]],
)
def test_validate_rolls_rejects_quantity_mismatch(rolls):
    with pytest.raises(ValueError):
        validate_rolls(2, rolls)


@pytest.mark.parametrize(
    "rolls",
    [[1, True], [1, 2.5], [1, "2"], [1, None]],
)
def test_validate_rolls_rejects_invalid_roll_values(rolls):
    with pytest.raises(TypeError):
        validate_rolls(2, rolls)


# endregion


# region <Public validation limits tests>


def test_quantity_limits_contract():
    assert QUANTITY_LIMITS.minimum == 1
    assert QUANTITY_LIMITS.maximum == 99


def test_sides_limits_contract():
    assert SIDES_LIMITS.minimum == 2
    assert SIDES_LIMITS.maximum == 120


# endregion
