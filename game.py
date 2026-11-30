from dice import roll_dice


def show_player_turn(player):
    print("\n-------------------------")
    print(f"{player['name']}'s turn")
    print(f"Balance: {player['balance']} NIS")
    print("-------------------------")


def move_player(player, steps, board):
    old_position = player["position"]
    new_position = (old_position + steps) % len(board)

    if old_position + steps >= len(board):
        player["balance"] += 200
        print(f"{player['name']} passed START and received 200 NIS.")

    player["position"] = new_position



def buy_property(player, square):
    price = square["price"]

    player["balance"] -= price
    square["owner"] = player["id"]


    print(f"{player['name']} bought {square['name']}.")


def handle_property(player, square):
    price = square["price"]

    if player["balance"] < price:
        print(f"Not enough money to buy {square['name']}.")
        return

    choice = input(
        f"Buy {square['name']} for {price} NIS? [y/n]: "
    ).lower()

    while choice not in ("y", "n"):
        choice = input("Please enter y or n: ").lower()

    if choice == "y":
        buy_property(player, square)



def pay_rent(player, opponent, square):
    rent = square["rent"]

    if player["balance"] >= rent:
        player["balance"] -= rent
        opponent["balance"] += rent
        
        print(
            f"{player['name']} paid {opponent['name']} "
            f"{rent} NIS in rent.")

        return 0
    return rent



def pay_tax(player,square):
    amount = square["amount"]


    if player["balance"] >= amount:
        player["balance"] -= amount
        print(f"{player['name']} paid {amount} NIS in tax.")

        return 0

    return amount


def check_bankruptcy(player, payment):
    return payment > 0 and player["balance"] < payment



def handle_square(player, opponent, square):
    square_type = square["type"]

    if square_type == "property":

        if square["owner"] is None:
            handle_property(player, square)

        elif square["owner"] == opponent["id"]:
            return pay_rent(player, opponent, square)

    elif square_type == "tax":
        return pay_tax(player, square)

    return 0


def play_turn(player, opponent, board):
    show_player_turn(player)

    input("Press Enter to roll")

    dice_1, dice_2, total = roll_dice()

    print(f"Dice: {dice_1} + {dice_2} = {total}")

    move_player(player, total, board)

    square = board[player["position"]]

    print(f"Landed on: {square['name']}")

    payment = handle_square(player, opponent, square)

    if check_bankruptcy(player, payment):
        print(f"{player['name']} is bankrupt!")
        return True

    return False