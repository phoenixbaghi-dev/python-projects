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

<<<<<<< HEAD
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
=======
# numbers = [12, 5, 8, 5, 2, 15, 2]
# smallest = None 
# second_smallest = None
# for number in numbers:
#     if smallest is None:
#         smallest = number
#     elif number < smallest:
#         second_smallest = smallest
#         smallest = number
#     elif number > smallest and (second_smallest is None or number < second_smallest):
#         second_smallest = number
# print(smallest)
# print(second_smallest)


# numbers = [14, 6, 22, 14, 9, 22, 18, 6]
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


# numbers = [2, 2, 5, 5, 7, 8]
# counts = {}
# for number in numbers:
#     if number in counts:
#         counts[number] += 1
#     else:
#         counts[number] = 1
#     most = max(counts.values())
# for number in counts:
#     if counts[number] == most:
#         print(number)
# print(counts)
# print(max(counts.values()))


# words = ["apple", "banana", "apple", "orange", "banana", "apple", "grape"]
# counts = {}
# for word in words:
#     if word in counts:
#         counts[word] += 1
#     else:
#         counts[word] = 1
# most = max(counts.values())
# for word in counts:
#     if counts[word] == most:
#         print(word)
# print(counts)
# print(max(counts.values()))


# words = [
#     "python", "java", "python", "c++",
#     "java", "python", "go", "java",
#     "c++", "go", "java"
# ]
# largest = None
# second_largest = None
# for word in words:
#     if largest is None:
#         largest = word
#     elif word > largest:
#         second_largest = largest
#         largest = word
#     elif word < largest and (second_largest is None or word > second_largest):
#         second_largest = word
# print(largest)
# print(second_largest)


words = [
     "python", "java", "python", "c++",
     "java", "python", "go", "java",
     "c++", "go", "java"
]
count = {}
for word in words:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1
most = max(count.values())
second = max(value for value in count.values() if value < most)
for word in count:
    if count[word] == second:
        print(word)
print(count)
print(second)
print(max(count.values()))
>>>>>>> origin/master
