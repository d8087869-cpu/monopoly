from players import create_players, show_balances
from board import create_board
from game import play_turn


def main():
    players = create_players()
    board = create_board()

    current_player = 0
    game_over = False

    print("\nGame started!")

    while not game_over:

        player = players[current_player]
        opponent = players[1 - current_player]

        game_over = play_turn(player, opponent, board)

        if not game_over:
            show_balances(players)

            current_player = 1 - current_player

    winner = players[1 - current_player]

    print("\n=========================")
    print(f"{winner['name']} wins!")
    print("=========================")


if __name__ == "__main__":
    main()