from dice_logic.types import DiceType

DICE_CASES = [
    (DiceType.STANDARD, [1, 2, 3, 4]),
    (DiceType.ODD, [1, 3, 5, 7]),
    (DiceType.EVEN, [2, 4, 6, 8]),
    (DiceType.PRIME, [2, 3, 5, 7]),
    (DiceType.COMPOSITE, [4, 6, 8, 9]),
    (DiceType.FACTORIAL, [1, 2, 6, 24]),
    (DiceType.TRIANGULAR, [1, 3, 6, 10]),
    (DiceType.FIBONACCI, [1, 2, 3, 5]),
    (DiceType.SQUARE, [1, 4, 9, 16]),
    (DiceType.CUBE, [1, 8, 27, 64]),
    (DiceType.POWER_2, [1, 2, 4, 8]),
    (DiceType.POWER_3, [1, 3, 9, 27]),
    (DiceType.MULTI_3, [3, 6, 9, 12]),
    (DiceType.MULTI_5, [5, 10, 15, 20]),
    (DiceType.MULTI_7, [7, 14, 21, 28]),
    (DiceType.MULTI_10, [10, 20, 30, 40]),
]
