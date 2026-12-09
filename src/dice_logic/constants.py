"""Global constants used throughout dice_logic."""

#region <Dice Quantity>

MIN_DICE_QUANTITY = 1
MAX_DICE_QUANTITY = 99

DICE_QUANTITY_MESSAGE = (
    f"Number of dice must be between "
    f"{MIN_DICE_QUANTITY} and {MAX_DICE_QUANTITY}."
)

#endregion


#region <Dice Sides>

MIN_DICE_SIDES = 2
MAX_DICE_SIDES = 120

DICE_SIDES_MESSAGE = (
    f"Number of sides must be between "
    f"{MIN_DICE_SIDES} and {MAX_DICE_SIDES}."
)

#endregion
