# try:
#     nummber = int(input("Enter your nummber:"))
#     print(nummber)
# except:
#     print("Invalid input")


# try:
#     nummber = int(input("Enter your nummber:"))
#     print(nummber)
# except ValueError:
#     print("Invalid input")


# try:
#     nummber = int(input("Enter your nummber:"))
#     print(nummber)
# except ValueError:
#     print("Invalid input")
# else:
#     print("Success!")


try:
    nummber = int(input("Enter your nummber:"))
    print(nummber)
except ValueError:
    print("Invalid input")
else:
    print("Success!")
finally:
    print("Program finished.")
