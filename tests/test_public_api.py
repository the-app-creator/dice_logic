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
    }

    actual = set(dir(dice_logic))

    assert expected.issubset(actual)
