# def combine_lists(list1, list2):
#     combined = list1 + list2
#     print(combined)
#
# a = [1,2,3,4]
# b = ["Red", "Green", "Black"]
# combine_lists(a, b)


# def print_common_elements(list_a, list_b):
#     for item in list_a:
#         if item in list_b:
#             print(item)
#
#
# list_a = [1,2,3,4,5]
# list_b = [3,4,5,6,7]
# print_common_elements(list_a, list_b)



# def check_palindrome(list):
#     if list == list[::-1]:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
# list_b = [1,2,3,2,3,6]
# list_a = [1, 2, 3, 2,1]
# check_palindrome(list_a)
# check_palindrome(list_b)


# def second_largest(arr):
#     largest = max(arr)
#     second = None
#     for item in arr:
#         if item != largest:
#             if second == None or item > second:
#                 second = item
#     return second
#
#
# a = [10,3,8,10,2]
# print(second_largest(a))

#
# def filter_range(list):
#     new_list = []
#     for item in list:
#         if item >= 10 and item <= 50:
#             new_list.append(item)
#
#     return new_list
#
#
# list=[12,30,56,96,23,45,86]
# print(filter_range(list))

#
# def interleaveString(str1,str2):
#     result = ""
#     for i in range(len(str1)):
#         result += str1[i] + str2[i]
#     return result
# print(interleaveString("cat","dog"))


# def factorial(n):
#     result = 1
#     for i in range(1, n + 1):
#         result *= i
#     return result
#
#
# def isStrong(n):
#     sum = 0
#     for digit in str(n):
#         sum = sum + factorial(int(digit))
#     return sum == n
#
# print(isStrong(145))
#
# passed = 0
# failed = 0
# total =0
# count = 0
#
# score = int(input("enter score:"))
# while score != -1:
#      if score >= 60:
#          passed = passed + 1
#      else:
#          failed = failed + 1
#
#      total = total + score
#      count = count + 1
#      score = int(input("enter score:"))
#
# print("Passed:",passed)
# print("Failed:",failed)
# if count == 0:
#     print("No scores entered")
# else:
#     print("average",total/count)


# def modify(x, numbers):
#     x += 5
#     numbers[0] = x
#     numbers.append(x * 2)
#     return x
# a = 3
# list1 = [1, 2, 3]
# list2 = list1
# list3 = list1[:]
# b = modify(a, list1)
# list2[1] = a + b
# list3.append(b)
# print(a, b)
# print(list1)
# print(list2)
# print(list3)



