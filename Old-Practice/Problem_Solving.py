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


# words = [
#      "python", "java", "python", "c++",
#      "java", "python", "go", "java",
#      "c++", "go", "java"
# ]
# count = {}
# for word in words:
#     if word in count:
#         count[word] += 1
#     else:
#         count[word] = 1
# most = max(count.values())
# second = max(value for value in count.values() if value < most)
# for word in count:
#     if count[word] == second:
#         print(word)
# print(count)
# print(second)
# print(max(count.values()))


# numbers = [4, 7, 1, 9, 3, 6]
# target = 10
# for i in range(len(numbers)):
#     for j in range(i + 1, len(numbers)):
#         if numbers[i] + numbers[j] == target:
#             print(numbers[i], numbers[j])


# numbers = [2, 4, 3, 7, 5, 8, 1]
# largest = numbers[0]
# second_largest = None
# for number in numbers:
#     if number > largest:
#         second_largest = largest
#         largest = number
#     elif number < largest and (second_largest is None or number > second_largest):
#         second_largest = number


# numbers = [4, 2, 4, 7, 2, 4, 8, 7, 2, 4]
# frequency = {}
# most_frequent = None
# highest_count = 0
# second_most_frequent = None
# second_highest_count = 0

# for number in numbers:
#     if number in frequency:
#         frequency[number] += 1
#     else :
#         frequency[number] = 1
# for number, count in frequency.items():
#     if count > highest_count:
#         second_highest_count = highest_count
#         second_most_frequent = most_frequent
#         highest_count = count
#         most_frequent = number
#     elif count < highest_count and count > second_highest_count:
#         second_highest_count = count
#         second_most_frequent = number
# print(frequency)
# print(most_frequent)
# print(highest_count)

# print(second_most_frequent)
# print(second_highest_count)


# numbers = [5, 2, 8, 5, 3, 8, 2, 8, 5, 1, 8]
# dic = {}
# most_frequent = None
# highest_count = 0

# second_most_frequent = None
# second_highest_count = 0

# for number in numbers:
#     if number in dic:
#         dic[number] += 1
#     else :
#         dic[number] = 1
# for number , count in dic.items():
#     if count > highest_count:
#         second_highest_count = highest_count
#         second_most_frequent = most_frequent
#         highest_count = count
#         most_frequent = number
#     elif count < highest_count and count > second_highest_count:
#         second_highest_count = count
#         second_most_frequent = number
# print(most_frequent)
# print(highest_count)
# print(second_most_frequent)
# print(second_highest_count)


# numbers = [4, 7, 4, 9, 7, 4, 2, 9, 7, 9, 9, 2, 7]
# dic = {}

# most_frequent = None
# highest_count = 0

# second_most_frequent = None
# second_highest_count = 0

# for number in numbers:
#     if number in dic:
#         dic[number] += 1
#     else :
#         dic[number] = 1
# for number, count in dic.items():
#     if count > highest_count:
#         second_highest_count = highest_count
#         second_most_frequent = most_frequent
#         highest_count = count
#         most_frequent = number
#     elif count < highest_count and count > second_highest_count:
#         second_highest_count = count
#         second_most_frequent = number
# print(most_frequent)
# print(highest_count)
# print(second_most_frequent)
# print(second_highest_count)


# numbers = [4, 7, 2, 4, 9, 7, 5, 2, 8]
# dic = {}
# repeated_count = 0
# for number in numbers:
#     if number in dic:
#         dic[number] += 1
#     else:
#         dic[number] = 1
# for number, count in dic.items():
#     if count > 1:
#         repeated_count += 1
# print(repeated_count)


# numbers = [3, 5, 3, 7, 5, 8, 3, 9, 7, 2]
# dic = {}
# most_frequent = None
# highest_count = 0


# for number in numbers:
#     if number in dic:
#         dic[number] += 1
#     else :
#         dic[number] = 1
# for number, count in dic.items():
#     if count > highest_count:
#         highest_count = count
#         most_frequent = number
# print(most_frequent)
# print(highest_count)


# numbers = [12, 12, 4, 4, 9, 9, 7, 7]
# dic = {}

# largest = None
# second_largest = None

# for number in numbers:
#     if number in dic:
#         dic[number] += 1
#     else:
#         dic[number] = 1
# for number , count in dic.items():
#     if count > 1:
#         if largest is None or number > largest:
#             second_largest = largest
#             largest = number
#         elif number < largest and second_largest is None or number > second_largest:
#             second_largest = number
# print(largest)
# print(second_largest)


# list1 = [2, 5, 2, 8, 5, 4]
# list2 = [2, 8, 5, 2, 6]

# common = []

# for number in list1:
#     if number in list2 and number not in common:
#         common.append(number)
#         print(number)


# list1 = [2, 5, 2, 8, 5, 4]
# list2 = [2, 8, 5, 2, 6]

# common = []
# for number in list1:
#     found = False
#     for number2 in list2:
#        if number == number2:
#            for numbers in common:
#                if number == numbers:
#                   found = True

#            if found == False:
#                common.append(number)
#                print(number)


# list1 = [2, 5, 2, 8, 5, 4]
# list2 = [2, 8, 5, 2, 6]
# dic = {}
# for number in list1:
#     if number in dic:
#         dic[number] += 1
#     else:
#         dic[number] = 1
# for number in dic:
#     found = False
#     for number2 in list2:
#         if number == number2:
#             found = True
#     if found == True:
#         print(number,":",dic[number])


# list1 = [3, 7, 3, 9, 5, 7, 3, 2, 9]
# list2 = [7, 3, 10, 9, 7, 4]
# dic = {}
# for number in list1:
#     if number in dic:
#         dic[number] += 1
#     else:
#         dic[number] = 1
# for number in dic:
#     found = False
#     for number2 in list2:
#         if number == number2:
#             found = True
#     if found == True:
#         print(number,":",dic[number])


# list1 = [2, 4, 2, 7, 4, 4, 9, 2]
# list2 = [2, 7, 7, 4, 9, 9, 9]
# dic1 = {}
# dic2 = {}
# for number in list1:
#     if number in dic1:
#         dic1[number] += 1
#     else:
#         dic1[number] = 1
# for number2 in list2:
#     if number2 in dic2:
#         dic2[number2] += 1
#     else:
#         dic2[number2] = 1
# for number in dic1:
#     if number in dic2:
#         if dic1[number] == dic2[number]:
#             print(number)

# dic = {2: 3, 5: 2}
# print(dic[2])

# dic1 = {2: 3, 4: 1}
# dic2 = {2: 3, 4: 2}

# for number in dic1:
#     if number in dic2:
#         if dic1[number] == dic2[number]:
#             print(number)


# numbers = [4, 2, 7, 2, 4, 9, 7, 5]
# dic = {}
# for number in numbers:
#     if number in dic:
#         dic[number] += 1
#     else:
#         dic[number] = 1
# for number in numbers:
#     if dic[number] == 1:
#        print(number)
#        break


# numbers = [4, 7, 2, 4, 9, 7, 5, 2, 8]
# dic = {}
# list2 = []
# for number in numbers:
#     if number in dic:
#         dic[number] += 1
#     else :
#         dic[number] = 1 
# for number in dic:
#     if dic[number] == 1:
#         list2.append(number)
# print(list2)


# numbers = [3, 5, 3, 8, 5, 9, 2, 8, 7]
# common = []
# for number in numbers:
#     if number in common:
#         pass
#     else:
#         common.append(number)

# print(common)


# list1 = [4, 7, 2, 9, 5, 7, 3]
# list2 = [8, 2, 7, 6, 4, 2, 9]
# common = []
# for number in list1:
#     found = False
#     for number2 in list2:
#         if number == number2:
#             for numbers in common:
#                 if number == numbers:
#                     found = True
#             if found == False:
#                 common.append(number)
#                 break
# print(common)


# list1 = [2, 4, 2, 7, 4, 2, 9]
# list2 = [2, 7, 7, 4, 9, 9, 2]
# dic1 = {}
# dic2 = {}
# common = []
# for number1 in list1:
#     if number1 in dic1:
#         dic1[number1] += 1
#     else:
#         dic1[number1] =1
# for number2 in list2:
#     if number2 in dic2:
#         dic2[number2] += 1
#     else:
#         dic2[number2] = 1
# for number in list1:
#     if number in dic2:
#         if dic1[number] != dic2[number]:
#             if number not in common:
#                 common.append(number)
# print(common)


list1 = [4, 2, 7, 2, 9, 4, 2, 5]
list2 = [8, 2, 4, 2, 7, 9, 2, 4]
dic1 = {}
dic2 = {}
highest_count = 0
most_common = None
for number1 in list1:
    if number1 in dic1:
        dic1[number1] += 1
    else:
        dic1[number1] = 1
for number2 in list2:
    if number2 in dic2:
        dic2[number2] += 1
    else:
        dic2[number2] = 1
for number in list1:
    if number in dic2:
        if dic1[number] == dic2[number]:
            if dic1[number] > highest_count:
                highest_count = dic1[number]
                most_common = number
print(most_common)