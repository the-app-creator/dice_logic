def test_public_api_exports():
    import dice_logic

    expected = {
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
    }

    actual = set(dir(dice_logic))

    assert expected.issubset(actual)


def test_public_validation_limits_reference_constants():
    from dice_logic import QUANTITY_LIMITS, SIDES_LIMITS, ValueLimits
    from dice_logic.constants import QUANTITY_LIMITS as INTERNAL_QUANTITY_LIMITS
    from dice_logic.constants import SIDES_LIMITS as INTERNAL_SIDES_LIMITS
    from dice_logic.constants import ValueLimits as INTERNAL_VALUE_LIMITS

    assert ValueLimits is INTERNAL_VALUE_LIMITS
    assert QUANTITY_LIMITS is INTERNAL_QUANTITY_LIMITS
    assert SIDES_LIMITS is INTERNAL_SIDES_LIMITS
