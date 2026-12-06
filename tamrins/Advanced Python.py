# number = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


# new_number = [num ** 2 for num in number]
# print(new_number)

# even_number = [num for num in number if num % 2 == 0]
# print(even_number)

# result = [num ** 2 for num in number if num % 2 == 1]
# print(result)


# numbers = [1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16,
#            17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30]

# new_numbers = [num for num in numbers if num % 2 == 0 and num > 10]
# print(new_numbers)

# Lambda Functions

# add = lambda a: a ** 3
# print(add(3))


#filter and map

# numbers = [2, 4, 6, 8, 10]
# result = map( lambda x: x **3 , numbers)
# print(list(result))


# names = ["ali", "reza", "sara", "mohammad"]
# name = map(lambda bagh : bagh.upper() , names)
# print(list(name))


# numbers = [3, 12, 7, 18, 5, 25, 9, 30]
# number = filter(lambda x: x > 10 , numbers)
# print(list(number))


# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# number = filter(lambda x: x % 2 == 0 ,numbers)
# num = map(lambda c: c ** 2 , number)
# print(list(num))


# prices = [15, 40, 8, 60, 25, 100, 5, 75]
# price = filter(lambda x: x > 20, prices)
# pe = map(lambda c : c + 10 , price)
# print(list(pe))


# numbers = [5, 12, 17, 20, 23, 30, 35, 40]
# number = filter(lambda x: x % 2 == 0, numbers)
# nr = map(lambda c: c / 2 , number)
# print(list(nr))


# Decorators

# def outer():
#     def inner():
#         print("Python is awesome!")
#     inner()
# outer()


# def goodbye():
#     print("Goodbye!")
# def execute(func):
#     func()
# execute(goodbye)


# def decorator(func):
#     def wrapper(*args, **kwargs):
#         print("Before function")
#         func(*args, **kwargs)
#         print("After function")

#     return wrapper

# @decorator
# def add(a, b):
#     return a + b
# print(add(3,4))


# def decorator(func):
#     def wrapper(*args , **kwargs):
#         print("Before function")
#         func(*args , **kwargs)
#         print("After function")

#     return wrapper
# @decorator
# def hello(name):
#     print(f"Hello {name}")
# hello("Ali")



# def decorator(func):
#     def wrapper(*args, **kwargs):
#         print("Before function")

#         result = func(*args, **kwargs)

#         print("After function")
#         return result

#     return wrapper

# @decorator
# def add(a, b):
#     return a + b
# print(add(15 , 15))


import time

def timer(func):
    def wrapper(*args , **kwargs):
        start = time.time()
        result = func(*args , **kwargs)
        end = time.time()

        print(end - start)
        return result
    return wrapper
@timer
def zaman(start , end):
    return start - end
print(zaman(2 , 3))