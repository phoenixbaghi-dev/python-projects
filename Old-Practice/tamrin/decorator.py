# def decorator(func):
#     def wrapper(*args , **kwargs):
#         print("Starting...")
#         func(*args , **kwargs)
#         print("Finished!")
#     return wrapper

# @decorator
# def game(name):
#     print(f"{name} Started!")

# game("minecraft")


# def count():
#     yield 1
#     yield 2
#     yield 3

# gen = count()

# for number in gen:
#     print(number)


# def countdown():
#     yield 1
#     yield 2
#     yield 3
#     yield 4
#     yield 5

# cn = countdown()
# for cnn in cn:
#      print(cnn)


# def countdown():
#     for i in range(10 , 0 , -1):
#         yield i

# for number in countdown():
#     print(number)


# class MyContext:
#     def __enter__(self):
#         print("Entering...")
#         return "Python"

#     def __exit__(self, exc_type, exc_value, traceback):
#         print("Exiting...")


# with MyContext() as result:
#     print(result)


class MyManager():
    def __enter__(self):
        print("started")
        return "Hello Python"
    def __exit__(self, exc_type, exc_value, traceback):
        print("Finished")
with MyManager() as result:
    print(result)