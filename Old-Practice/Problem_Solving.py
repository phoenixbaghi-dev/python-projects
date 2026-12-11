# numbers = [12, 5, 27, 8, 19]
# largest = numbers[0]
# for number in numbers:
#     if number < largest:
#         largest = number
# print(largest)

# numbers = [12, 5, 27, 8, 19, 30, 4, 7]
# even_count = 0
# odd_count = 0
# for number in numbers:
#     if number % 2 == 0:
#         even_count += 1
#     else:
#         odd_count += 1
# print(even_count)
# print(odd_count)


# numbers = [12, 5, 27, 8, 19, 30, 4, 7]
# even_count = 0
# odd_count = 0
# for number in numbers:
#     if number % 2 == 0:
#         even_count += number
#     else:
#         odd_count += number
# print(even_count)
# print(odd_count)


# numbers = [12, 5, 27, 8, 19, 30, 4, 7]
# largest = numbers[0]
# second_largest = largest
# for number in numbers:
#     if number > largest:
#         second_largest = largest
#         largest = number
#     elif number < largest and number > second_largest:
#         second_largest = number
# print(largest)
# print(second_largest)


# numbers = [10, 25, 25, 18, 7, 30, 30, 12]
# largest = None
# second_largest = None
# for number in numbers:
#     if largest is None:
#         largest = number
#     elif number > largest:
#         second_largest = largest
#         largest = number
#     elif number < largest and (second_largest is None or number > second_largest):
#         second_largest = number
# print(largest)
# print(second_largest)

<<<<<<< HEAD
=======

numbers = [12, 5, 8, 5, 2, 15, 2]
smallest = None 
second_smallest = None
for number in numbers:
    if smallest is None:
        smallest = number
    elif number < smallest:
        second_smallest = smallest
        smallest = number
    elif number > smallest and (second_smallest is None or number < second_smallest):
        second_smallest = number
print(smallest)
print(second_smallest)
>>>>>>> 66ef3c254767555a1670e8a684549c6172a56b76
