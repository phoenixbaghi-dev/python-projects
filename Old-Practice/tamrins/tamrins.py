# print("my name is phoenix\nI am learning Python\nI want to become an AI engineer")

# name = "\nmy name is Phoenix"
# age = "\ni am 13 years old"
# goal = "\nMy goal is AI engineering"
# print(name, age, goal)

# print(17 // 5)
# print(17 % 5)

# x = "12.5"
# print(float(x))
# x = int(4.9)
# print(x)


# nummber = 10
# if nummber >= 10:
#    print("big")
# else:
#    print("small")

# nummber = 0
# if nummber > 0:
#    print("Positive")
# elif nummber < 0:
#    print("negative")
# else:
#    print("zero")


# nummber = 7
# if nummber % 2 == 0:
#    print('Even')
# else:
#    print("Odd")


# score = 75
# if score > 90:
#    print("Excellent")
# elif score >= 60:
#    print("pass")
# else:
#    print("Fail")


# age = int(input("enter your age:"))
# if age < 13:
#    print("child")
# elif age >= 13 and age <= 17:
#    print("teenager")
# elif age >= 18:
#     print("adult")


# nummber = int(input("enter your nummber:"))
# if nummber > 0:
#    print("positive")
# elif nummber < 0:
#    print("negative")
# else:
#    print("zero")


# nummber = int(input("enter your nummber ;"))

# if nummber % 2 == 0:
#    print("Even")
# else:
#    print("odd")


# nummber = int(input("enter your nummber:"))

# if nummber > 0 and nummber % 2 == 0:
#    print("Positive and even")
# elif nummber > 0 and nummber % 2 != 0:
#    print("Positive and odd")
# elif nummber < 0:
#    print("Negative")
# else:
#    print("zero")


# num1 = int(input("Enter your first nummber:"))
# num2 = int(input("Enter yoer second nummber:"))

# if num1 > 0 and num2 > 0:
#    print("Both positive")
# elif num1 < 0 and num2 < 0:
#    print("both negative")
# elif num1 > 0 or num1 < 0 and num2 > 0 or num2 < 0:
#    print("Diffrent signs")
# elif num1 == 0 and num2 > 0:
#    print("one is zero")
# elif num1 == 0 and num2 < 0:
#    print("one is zero")
# elif num1 > 0 and num2 == 0:
#    print("one is zero")
# elif num1 < 0 and num2 == 0:
#   print("one is zero")

# age = int(input("enter your age:"))
# if age >= 18:
#   print("Allowd")
# else:
#    print("not Allowd")


# score = int(input("Enter your score:"))

# if 18 <= score <= 20:
#    print("Excellent")
# elif 15 <= score < 18:
#    print("good")
# elif 10 <= score < 15:
#    print("pass")
# else:
#    print("Fail")


# nummber = 1
# while nummber <= 10:
#    print(nummber)
#    nummber += 1


# nummber = 10
# while nummber >= 1:
#    print(nummber)
#    nummber -= 1


# nummber = 2
# while nummber <= 20:
#    print(nummber)
#    nummber += 2


# nummber = 1
# while nummber <= 30:
#    if nummber % 2 != 0:
#        print(nummber)
#    nummber += 1


# for nummber in range(1, 11):
#    print(nummber)


# for nummber in range(2, 21, 2):
#    print(nummber)


# for nummber in range(10, 0, -1):
#    print(nummber)


# for nummber in range(3, 31, +3):
#    print(nummber)


# games = ["pubg", "minecraft", "fifa"]
# games.append("red dd")
# games.insert(0, "poppy play time")
# games.remove("minecraft")
# games.pop(3)
# print(len(games))


# games = ["pubg", "minecraft", "fifa"]
# for game in games:
#    if game == "minecraft":
#        print(game)


# scores = [12, 18, 9, 20, 15, 7]
# for score in scores:
#    if score >= 15:
#        print(score)


# scores = [12, 18, 9, 20, 15, 7]
# for score in scores:
#    if score >= 15:
#        print("pass")
#    else:
#        print("fail")


# scores = [12, 18, 9, 20, 15, 7, 19, 10]
# passed = 0
# for score in scores:
#    if score >= 15:
#        passed += 1
# print(passed)


# phones = ("iPhone", "Samsung", "Xiaomi")
# print(phones[1])


# numbers = (10, 20, 30, 20, 40, 20)
# print(numbers.count(20))


# games = ("PUBG", "FIFA", "GTA", "Minecraft")
# print(games.index("GTA"))


# numbers = {10, 20, 30, 20, 40, 10}
# print(numbers)


# numbers = {10, 20, 30, 40}
# numbers.add(50)
# print(numbers)


# numbers = {10, 20, 30, 40, 50}
# numbers.remove(20)
# print(numbers)


# numbers = {10, 20, 30, 40, 50}
# print(len(numbers))


# games = {"PUBG", "FIFA", "Minecraft"}

# games.add("GTA")
# games.remove("FIFA")

# print(len(games))


# computer = {
#    "CPU": "i5-12400",
#    "GPU": "RTX 3050",
#    "RAM": "16GB"
# }

# computer["RAM"] = "32GB"
# print(computer["RAM"])


# computer = {
#    "CPU": "i5-12400",
#    "GPU": "RTX 3050",
#    "RAM": "16GB"
# }
# computer["Monitor"] = "MSI"
# del computer["RAM"]
# computer.pop("CPU")
# print(computer)


# computer = {
#     "CPU": "i5-12400",
#     "GPU": "RTX 3050",
#     "RAM": "16GB"
# }
# print(computer.keys())


# computer = {
#     "CPU": "i5-12400",
#     "GPU": "RTX 3050",
#     "RAM": "16GB"
# }
# print(computer.values())


# computer = {
#     "CPU": "i5-12400",
#     "GPU": "RTX 3050",
#     "RAM": "16GB"
# }
# print(computer.items())


# games = {
#     "Game1": "Minecraft",
#     "Game2": "PUBG",
#     "Game3": "FIFA"
# }
# for key in games:
#     print(key)


# games = {
#     "Game1": "Minecraft",
#     "Game2": "PUBG",
#     "Game3": "FIFA"
# }
# for value in games.values():
#     print(value)


# computer = {
#     "CPU": "i5-12400",
#     "GPU": "RTX 3050",
#     "RAM": "16GB"
# }
# print("RAM" in computer)


# computer = {
#     "CPU": "i5-12400",
#     "GPU": "RTX 3050",
#     "RAM": "16GB"
# }
# print(computer.get("CPU"))


# 1. مقدار RAM رو به 32GB تغییر بده.
# 2. یک کلید جدید به نام Brand با مقدار ASUS اضافه کن.
# 3. کلید GPU رو حذف کن.
# 4. با for تمام کلیدها و مقدارها رو چاپ کن.
# computer = {
#     "CPU": "i5-12400",
#     "GPU": "RTX 3050",
#     "RAM": "16GB"
# }
# computer["RAM"] = "32GB"
# computer["Brand"] = "ASUS"
# del computer["CPU"]
# for setup in computer:
#     print(setup)
# for value in computer.values():
#     print(value)


# def my_game():
#     print("I LOVE Minecraft")


# my_game()


# def introduce(name):
#     print("my name is", name)


# introduce("baghi")


# def computer_info(cpu, gpu):
#     print("cpu :", cpu)
#     print("GPU :", gpu)


# computer_info("i5-12400", "RTX 3050")


# def square(a):
#    return a * a


# print(square(5))


# def play_game(game="Minecraft"):
#     print("I play", game)


# play_game()
# play_game("PUBG")


# def player_info(name="baghi", game="minecraft"):
#     print('name :', name)
#     print('game :', game)


# player_info()
# player_info('Ali', 'PUBG')


# def player_info(name="baghi", game="minecraft"):
#     print('name :', name)
#     print('game :', game)


# player_info()
# player_info(game="PUBG", name="Ali")


# def computer_info(cpu, gpu, ram):
#     print(cpu, gpu, ram)


# computer_info(cpu="i5-12400", gpu="RTX 3050", ram="32GB")


name = "Baghi"


# def introduce():
#     name = "Ali"
#     print(name)


# introduce()
# print(name)


# def game():
#     pass

#     def start():
#         print("game started.")

#     start()


# game()


# def show_numbers(*numbers):
#     print(numbers)


# show_numbers(10, 20, 30, 40)


# def computer_info(**info):
#     print(info)


# computer_info(CPU="i5-12400", GPU="RTX 3050", RAM="32GB")


# def player_info(name, **info):
#     print(name)
#     print(info)


# player_info("Baghi", game="Minecraft", age=13)


file = open("game")
