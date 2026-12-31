from collections.abc import Iterator

import pytest
from constants import DICE_CASES

from dice_logic.iteration import gen_dice
from dice_logic.types import DiceType

# region <gen_dice tests>


def test_gen_dice_validation_is_lazy():
    generator = gen_dice(quantity=0)

    with pytest.raises(ValueError):
        next(generator)


def test_gen_dice_single_die():
    rolls = list(gen_dice(1))

    assert len(rolls) == 1
    assert 1 <= rolls[0] <= 6


def test_gen_dice_maximum_quantity():
    rolls = list(gen_dice(99))

    assert len(rolls) == 99


def test_gen_dice_invalid_quantity():
    with pytest.raises(ValueError):
        list(gen_dice(100))


def test_gen_dice_returns_iterator():
    result = gen_dice(5, 6)

    assert iter(result) is result
    assert isinstance(result, Iterator)


def test_gen_dice_generates_faces_only_once(monkeypatch):
    calls = []

    def fake_get_die_faces(sides, dice_type):
        calls.append((sides, dice_type))
        return [1, 2, 3, 4, 5, 6]

    monkeypatch.setattr(
        "dice_logic.iteration.get_die_faces",
        fake_get_die_faces,
    )

    rolls = list(gen_dice(5, 6))

    assert len(rolls) == 5
    assert len(calls) == 1
    assert calls == [(6, DiceType.STANDARD)]


def test_gen_dice_calls_choice_once_per_die(monkeypatch):
    calls = []

    def fake_choice(faces):
        calls.append(faces)
        return faces[0]

    monkeypatch.setattr(
        "dice_logic.iteration.choice",
        fake_choice,
    )

    rolls = list(gen_dice(5, 6))

    assert rolls == [1, 1, 1, 1, 1]
    assert len(calls) == 5


def test_gen_dice_rejects_invalid_sides():
    with pytest.raises(ValueError):
        list(gen_dice(5, 1))


@pytest.mark.parametrize("dice_type, expected_faces", DICE_CASES)
def test_gen_dice_returns_valid_faces(dice_type, expected_faces):
    rolls = list(gen_dice(20, 4, dice_type))

    assert len(rolls) == 20
    assert all(roll in expected_faces for roll in rolls)


def test_gen_dice_accepts_string_dice_type():
    rolls = list(gen_dice(20, 4, "odd"))

    assert all(roll in [1, 3, 5, 7] for roll in rolls)


def test_gen_dice_rejects_invalid_dice_type():
    with pytest.raises(ValueError, match="Unsupported dice type"):
        list(gen_dice(5, 6, "unknown"))


# endregion
