def create_players():

  players = []

  for i in range(2):
    name = input(f"Enter player {i + 1} name: ")
    player = {
        "id": i + 1,
        "name": name,
        "balance": 1500,
        "position": 0}

    players.append(player)
  return players

def show_balance(player):
    print(f"{player['name']} | Balance: {player['balance']} NIS")



def show_balances(players):
    print("Balances:")
    for player in players:
        print(f"{player['name']}: {player['balance']} NIS")