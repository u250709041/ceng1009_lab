# def combine_lists(list1, list2):
#     combined = list1 + list2
#     print(combined)
#
# a = [1, 2, 3]
# b = [4, 5, 6]
# combine_lists(a, b)
#
#
# def print_common_elements(list1, list2):
#     for element in list1:
#         if element in list2:
#             print(element)
#
# a = [1, 2, 3, 4, 5, 6]
# b = [5, 6, 7, 8, 9, 10]
# print_common_elements(a, b)
#
#
#
# def check_palindrome(lst):
#     reversed_lst = []
#     for i in list:
#         reversed_lst.insert(0, i)
#     if lst == reversed_lst:
#         print("palindrome")
#     else:
#         print("not palindrome")
#
# a = [1, 2, 3, 2, 1,]
# check_palindrome(a)



# def second_largest(arr):
#     largest = max(arr)
#     second = None
#     for number in arr:
#         if number != largest:
#             if second is None or number > second:
#                 second = number
#     return second
#
# a = [10, 3, 8, 10, 2]
# print(second_largest(a))


# def randomly_numbers(n):
#     result = []
#     for item in a_list:
#         if 10 <= item <= 50:
#             result.append(item)
#     return result
#
# a = [5, 10, 25, 59, 69, 36,21]
# print(randomly_numbers(a))
#
#
# def interleave(s1, s2):
#     result = ""
#     for i in range(len(s1)):
#         result += s1[i] + s2[i]
#     return result
#
# print(interleave("cat", "dog"))




# def factorial(n):
#     result = 1
#     for i in range(1, n + 1):
#         result *= i
#     return result
#
# def sum_fact(n):
#     total = 0
#     for digit in str(n):
#         total += factorial(int(digit))
#     return total == n
#
# print(sum_fact(145))



# passed = 0
# failed = 0
# total = 0
# count = 0
#
# score = int(input("please enter your score: "))
# while score != -1:
#     if score >= 60:
#         passed += 1
#     else:
#         failed += 1
#     total = total + score
#     count = count + 1
#     score = int(input("please enter your score: "))
#
# print("passed:", passed)
# print("failed:", failed)
#
# if count == 0:
#     print("no score entered")
# else:
#     print("average:", total/count)



def modify(x, numbers):
    x += 5
    numbers[0] = x
    numbers.append(x * 2)
    return x
a = 3
list1 = [1, 2, 3]
list2 = list1
list3 = list1[:]
b = modify(a, list1)
list2[1] = a + b
list3.append(b)
print(a, b)
print(list1)
print(list2)
print(list3)














