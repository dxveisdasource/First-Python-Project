players = [
    {"user": "DownToEarth360", "pass": "DefNotOnE@rth", "cash": 3654},
    {"user": "FromThe3Point", "pass": "SuchABasketballPro", "cash": 4628},
    {"user": "TheFootballNerd11", "pass": "FootbalIsW", "cash": 6209}
]

for player in players:
    print(f"{player["user"]} has {player["cash"]} cash.")

if players[0]["cash"] > 5000:
    print(f"\n{players[0]["user"]} is rich.")
else:
     print(f"\n{players[0]["user"]} is not rich.")

if players[1]["cash"] > 5000:
    print(f"{players[1]["user"]} is rich.")
else:
     print(f"{players[1]["user"]} is not rich.")

if players[2]["cash"] > 5000:
    print(f"{players[2]["user"]} is rich.")
else:
     print(f"{players[2]["user"]} is not rich.")