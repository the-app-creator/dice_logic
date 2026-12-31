import pytest

from dice_logic.definitions import DiceDefinition
from dice_logic.types import DiceType

# region <DiceDefinition tests>


def test_dice_definition_accepts_valid_values():
    definition = DiceDefinition("attack", 1, 20)

    assert definition.name == "attack"
    assert definition.quantity == 1
    assert definition.sides == 20
    assert definition.dice_type == DiceType.STANDARD


def test_dice_definition_accepts_all_dice_types():
    for dice_type in DiceType:
        definition = DiceDefinition("test", 1, 6, dice_type)

        assert definition.dice_type == dice_type


def test_dice_definition_preserves_name():
    definition = DiceDefinition("  attack  ", 1, 20)

    assert definition.name == "  attack  "


def test_dice_definition_equality():
    first = DiceDefinition("attack", 2, 20)
    second = DiceDefinition("attack", 2, 20)

    assert first == second


def test_dice_definition_rejects_non_string_name():
    with pytest.raises(TypeError, match="name must be a string"):
        DiceDefinition(123, 1, 6)


@pytest.mark.parametrize("name", ["", " ", "   ", "\t", "\n"])
def test_dice_definition_rejects_empty_name(name):
    with pytest.raises(ValueError, match="name must not be empty"):
        DiceDefinition(name, 1, 6)


@pytest.mark.parametrize("quantity", [0, 100, -1])
def test_dice_definition_rejects_invalid_quantity(quantity):
    with pytest.raises(ValueError):
        DiceDefinition("attack", quantity, 6)


@pytest.mark.parametrize("sides", [1, 121, -1])
def test_dice_definition_rejects_invalid_sides(sides):
    with pytest.raises(ValueError):
        DiceDefinition("attack", 1, sides)


@pytest.mark.parametrize("dice_type", ["standard", "unsupported", 123, None])
def test_dice_definition_rejects_non_enum_dice_type(dice_type):
    with pytest.raises(TypeError, match="dice_type must be a DiceType"):
        DiceDefinition("attack", 1, 6, dice_type)


def test_dice_definition_is_immutable():
    definition = DiceDefinition("attack", 1, 20)

    with pytest.raises(AttributeError):
        definition.quantity = 2


@pytest.mark.parametrize("quantity", [True, False])
def test_dice_definition_rejects_boolean_quantity(quantity):
    with pytest.raises(TypeError, match="quantity must be an integer"):
        DiceDefinition("attack", quantity, 6)


@pytest.mark.parametrize("sides", [True, False])
def test_dice_definition_rejects_boolean_sides(sides):
    with pytest.raises(TypeError, match="sides must be an integer"):
        DiceDefinition("attack", 1, sides)


# endregion
