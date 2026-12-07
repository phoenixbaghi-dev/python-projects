# with open("games.txt", "w") as file:
#     content = file.write("Minecraft\n")
#     content = file.write("PUBG\n")
#     content = file.write("GTA")
#     print(content)


#  with open("games.txt", "a") as file:
#      content = file.write("\nGTA")
#      print(content)


# with open("games.txt", "a") as file:
#     content = file.write("\nGTA")
#     print(content)


# with open("games.txt", "r") as file:
#     content = file.read()
#     print(content)


# import os
# os.mkdir("python")


# import os
# os.mkdir("games")
# os.path.exists("games")


# import os

# print(os.listdir("games"))


# import os

# if os.path.exists("AI"):
#     print("Already Exists")
# else:
#     os.mkdir("AI")
#     print("Created")


# import os

# if not os.path.exists("My_Games"):
#     os.mkdir("My_Games")

# with open("My_Games/game.txt", "w") as file:
#     file.write("Minecraft\n")
#     file.write("PUBG\n")
#     file.write("GTA")

# with open("My_Games/game.txt", "r") as file:
#     content = file.read()
#     print(content)


# import os
# if not os.path.exists("AI_Games"):
#     os.mkdir("AI_Games")

# with open("AI_Games/games.txt", "w") as file:
#     file.write("Minecraft\n")
#     file.write("GTA\n")
#     file.write("PUBG")

# with open("AI_Games/games.txt", "r") as file:

#     content = file.readlines()
#     print(len(content))


# from pathlib import Path
# ai_game = Path("AI_Games") / "scores.txt"
# print(ai_game)


# from pathlib import Path
# folder = Path("AI_Games")

# print(folder.is_dir())


# from pathlib import Path
# folder = Path("AI_Games")
# file = folder / "games.txt"
# folder.mkdir(exist_ok=True)
# print(folder.is_dir())
# print(file.is_file())
