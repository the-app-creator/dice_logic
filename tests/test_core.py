import pytest
from constants import DICE_CASES

from dice_logic.core import (
    throw_dice,
    throw_dice_groups,
    throw_dice_set,
    throw_die,
)
from dice_logic.definitions import DiceDefinition
from dice_logic.types import DiceType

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


@pytest.mark.parametrize("dice_type, expected_faces", DICE_CASES)
def test_throw_die_returns_valid_face(dice_type, expected_faces):
    result = throw_die(4, dice_type)

    assert result in expected_faces


def test_throw_die_accepts_string_dice_type():
    result = throw_die(4, "odd")

    assert result in [1, 3, 5, 7]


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


def test_throw_dice_accepts_string_dice_type():
    rolls = throw_dice(20, 4, "prime")

    assert all(roll in [2, 3, 5, 7] for roll in rolls)


@pytest.mark.parametrize("dice_type, expected_faces", DICE_CASES)
def test_throw_dice_returns_valid_faces(dice_type, expected_faces):
    rolls = throw_dice(20, 4, dice_type)

    assert len(rolls) == 20
    assert all(roll in expected_faces for roll in rolls)


def test_throw_dice_returns_generator_results(monkeypatch):
    expected = [2, 4, 6]

    monkeypatch.setattr(
        "dice_logic.core.gen_dice",
        lambda quantity, sides, dice_type: iter(expected),
    )

    result = throw_dice(3, 6)

    assert result == expected


@pytest.mark.parametrize(
    "dice_type",
    ["unknown", "", "ODD"],
)
def test_throw_dice_rejects_invalid_dice_type(dice_type):
    with pytest.raises(ValueError):
        throw_dice(5, 6, dice_type)


@pytest.mark.parametrize(
    "dice_type",
    [None, 123, True, 1.5],
)
def test_throw_dice_rejects_invalid_dice_type_argument(dice_type):
    with pytest.raises(TypeError):
        throw_dice(5, 6, dice_type)


# endregion


# region <throw_dice_set tests>


def test_throw_dice_set_returns_expected_data():
    result = throw_dice_set(5, 6)

    assert result["count"] == 5
    assert result["sides"] == 6
    assert len(result["rolls"]) == 5
    assert result["total"] == sum(result["rolls"])
    assert result["high"] == max(result["rolls"])
    assert result["low"] == min(result["rolls"])


def test_throw_dice_set_returns_correct_structure():
    result = throw_dice_set(5, 6)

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


@pytest.mark.parametrize("quantity", [0, 100])
def test_throw_dice_set_rejects_invalid_quantity(quantity):
    with pytest.raises(ValueError):
        throw_dice_set(quantity)


@pytest.mark.parametrize("sides", [1, 121])
def test_throw_dice_set_rejects_invalid_sides(sides):
    with pytest.raises(ValueError):
        throw_dice_set(5, sides)


@pytest.mark.parametrize(
    "dice_type",
    ["unknown", "", "ODD"],
)
def test_throw_dice_set_rejects_invalid_dice_type(dice_type):
    with pytest.raises(ValueError):
        throw_dice_set(5, 6, dice_type)


@pytest.mark.parametrize(
    "dice_type",
    [None, 123, True, 1.5],
)
def test_throw_dice_set_rejects_invalid_dice_type_argument(dice_type):
    with pytest.raises(TypeError):
        throw_dice_set(5, 6, dice_type)


@pytest.mark.parametrize("dice_type, expected_faces", DICE_CASES)
def test_throw_dice_set_supports_dice_types(dice_type, expected_faces):
    result = throw_dice_set(20, 4, dice_type)

    assert result["count"] == 20
    assert result["sides"] == 4
    assert len(result["rolls"]) == 20
    assert all(roll in expected_faces for roll in result["rolls"])


def test_throw_dice_set_accepts_string_dice_type():
    result = throw_dice_set(10, 4, "even")

    assert all(roll in [2, 4, 6, 8] for roll in result["rolls"])


def test_throw_dice_set_integrates_statistical_analysis(monkeypatch):
    rolls = [1, 2, 4, 5, 6]

    monkeypatch.setattr(
        "dice_logic.core.throw_dice",
        lambda quantity, sides, dice_type: rolls,
    )

    result = throw_dice_set(5, 6)

    assert result["rolls"] == rolls
    assert result["total"] == 18
    assert result["math_average"] == 3.6
    assert result["math_median"] == 4


def test_throw_dice_set_supports_custom_dice_values(monkeypatch):
    rolls = [2, 3, 5, 7, 11]

    monkeypatch.setattr(
        "dice_logic.core.throw_dice",
        lambda quantity, sides, dice_type: rolls,
    )

    result = throw_dice_set(5, 6, DiceType.PRIME)

    assert result["rolls"] == rolls
    assert result["high"] == 11
    assert result["total"] == 28


@pytest.mark.parametrize("quantity", [1.5, "5", True, None])
def test_throw_dice_set_rejects_non_integer_quantity(quantity):
    with pytest.raises(TypeError):
        throw_dice_set(quantity)


# endregion


# region <throw_dice_groups tests>


def test_throw_dice_groups_returns_single_group():
    dice_groups = [
        DiceDefinition("attack", 1, 20),
    ]

    results = throw_dice_groups(dice_groups)

    assert list(results.keys()) == ["attack"]
    assert len(results["attack"]) == 1
    assert 1 <= results["attack"][0] <= 20


def test_throw_dice_groups_returns_multiple_groups():
    dice_groups = [
        DiceDefinition("attack", 1, 20),
        DiceDefinition("damage", 3, 6),
        DiceDefinition("bonus", 1, 12),
    ]

    results = throw_dice_groups(dice_groups)

    assert list(results.keys()) == ["attack", "damage", "bonus"]
    assert len(results["attack"]) == 1
    assert len(results["damage"]) == 3
    assert len(results["bonus"]) == 1


def test_throw_dice_groups_supports_different_dice_types():
    dice_groups = [
        DiceDefinition("standard", 5, 6, DiceType.STANDARD),
        DiceDefinition("even", 5, 4, DiceType.EVEN),
        DiceDefinition("odd", 5, 4, DiceType.ODD),
    ]

    results = throw_dice_groups(dice_groups)

    assert all(1 <= roll <= 6 for roll in results["standard"])
    assert all(roll in [2, 4, 6, 8] for roll in results["even"])
    assert all(roll in [1, 3, 5, 7] for roll in results["odd"])


@pytest.mark.parametrize(
    "dice_type, expected_faces",
    DICE_CASES,
)
def test_throw_dice_groups_supports_all_dice_types(
    dice_type,
    expected_faces,
):
    dice_groups = [
        DiceDefinition("test", 20, 4, dice_type),
    ]

    results = throw_dice_groups(dice_groups)

    assert len(results["test"]) == 20
    assert all(roll in expected_faces for roll in results["test"])


def test_throw_dice_groups_preserves_group_order(monkeypatch):
    def fake_gen_dice(quantity, sides, dice_type):
        return iter([sides] * quantity)

    monkeypatch.setattr(
        "dice_logic.core.gen_dice",
        fake_gen_dice,
    )

    dice_groups = [
        DiceDefinition("attack", 2, 20),
        DiceDefinition("damage", 3, 6),
        DiceDefinition("bonus", 1, 12),
    ]

    results = throw_dice_groups(dice_groups)

    assert list(results) == ["attack", "damage", "bonus"]
    assert results == {
        "attack": [20, 20],
        "damage": [6, 6, 6],
        "bonus": [12],
    }


def test_throw_dice_groups_rejects_empty_list():
    with pytest.raises(ValueError):
        throw_dice_groups([])


@pytest.mark.parametrize(
    "dice_groups",
    [None, "dice", 123, (), {}],
)
def test_throw_dice_groups_rejects_non_list(dice_groups):
    with pytest.raises(TypeError):
        throw_dice_groups(dice_groups)


def test_throw_dice_groups_rejects_invalid_elements():
    with pytest.raises(TypeError):
        throw_dice_groups(["attack"])


def test_throw_dice_groups_rejects_duplicate_names():
    dice_groups = [
        DiceDefinition("attack", 1, 20),
        DiceDefinition("attack", 2, 6),
    ]

    with pytest.raises(ValueError, match="Duplicate dice group name"):
        throw_dice_groups(dice_groups)


def test_throw_dice_groups_rejects_invalid_element_after_valid_group():
    dice_groups = [
        DiceDefinition("attack", 1, 20),
        "invalid",
    ]

    with pytest.raises(TypeError):
        throw_dice_groups(dice_groups)


def test_throw_dice_groups_validates_before_rolling(monkeypatch):
    def fail_if_called(*args):
        pytest.fail("Dice should not be rolled")

    monkeypatch.setattr(
        "dice_logic.core.gen_dice",
        fail_if_called,
    )

    dice_groups = [
        DiceDefinition("attack", 1, 20),
        DiceDefinition("attack", 2, 6),
    ]

    with pytest.raises(ValueError, match="Duplicate dice group name"):
        throw_dice_groups(dice_groups)


# endregion
