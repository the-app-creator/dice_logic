def test_public_api_exports():
    import dice_logic

    expected = {
        "throw_die",
        "throw_dice",
        "throw_dice_set",
        "gen_dice",
        "get_die_faces",
        "build_dice_set",
        "DiceDefinition",
        "DiceSet",
        "DiceType",
        "validate_quantity",
        "validate_sides",
        "ValueLimits",
        "QUANTITY_LIMITS",
        "SIDES_LIMITS",
    }

    actual = set(dir(dice_logic))

    assert expected.issubset(actual)
    assert not hasattr(dice_logic, "throw_set")


def test_public_validation_limits_reference_constants():
    from dice_logic import QUANTITY_LIMITS, SIDES_LIMITS, ValueLimits
    from dice_logic.constants import QUANTITY_LIMITS as INTERNAL_QUANTITY_LIMITS
    from dice_logic.constants import SIDES_LIMITS as INTERNAL_SIDES_LIMITS
    from dice_logic.constants import ValueLimits as INTERNAL_VALUE_LIMITS

    assert ValueLimits is INTERNAL_VALUE_LIMITS
    assert QUANTITY_LIMITS is INTERNAL_QUANTITY_LIMITS
    assert SIDES_LIMITS is INTERNAL_SIDES_LIMITS


def test_dice_definition_public_export():
    from dice_logic import DiceDefinition
    from dice_logic.definitions import DiceDefinition as InternalDiceDefinition

    assert DiceDefinition is InternalDiceDefinition


def test_public_dice_functions_are_correctly_exported():
    import dice_logic
    from dice_logic import core

    expected = {
        "throw_die",
        "throw_dice",
        "throw_dice_set",
        "throw_dice_groups",
    }

    for name in expected:
        assert getattr(dice_logic, name) is getattr(core, name)
