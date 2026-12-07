# import json

# game = {
#     "name": "Minecraft",
#     "year": "2011",
#     "rating": "10"
# }
# games = json.dumps(game)
# print(games)


# import json
# data = ' { "game": "GTA", "mg": "220", "Amount": "free" }'
# datas = json.loads(data)
# print(datas)


# import json
# player = {
#     "name": "baghi",
#     "score": 500,
#     "level": 10
# }
# with open("player.json", "w") as file:
#     json.dump(player, file)


# import json
# with open("player.json", "r") as file:
#     player = json.load(file)
# print(player["score"])


import json

name = str(input("enter your name :"))
score = int(input("enter your score :"))
player = {
    "name": name,
    "score": score
}

with open("player.json", "w") as file:
    json.dump(player, file)
with open("player.json", "r") as file:
    her = json.load(file)
print(her["name"])
print(her["score"])
