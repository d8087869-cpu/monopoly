import random


def roll_dice():
    dice_1 = random.randint(1, 6)
    dice_2 = random.randint(1, 6)

    total = dice_1 + dice_2

    return dice_1, dice_2, total