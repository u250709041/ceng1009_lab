# def divide(a,b):
#     try:
#         print("başlıyoruz")
#         result = a/b
#         print("result", result)
#     except ZeroDivisionError:
#         print("division by zero")
#     print("program finished")
#
# divide(10,4)
# divide(10,0)




# def readposint():
#     while True:
#         text = input("enter a possitive integer")
#         try:
#             n = int(text)
#             if n > 0:
#                 return n
#             else:
#                 print("this number is not possiive")
#         except ValueError:
#             print(text, "is not an integer")
#
# number = readposint()
# print("your number is", number)



# def calculate(text):
#     parts = text.split()        # parts ın türü liste artık parts1 falan çağırır
#     if len(parts) != 3:
#         return "wrong expression"
#
#     op = parts[1]
#     try:
#         a = float(parts[0])
#         b = float(parts[2])
#         if op == "+":
#             result = a + b
#         elif op == "-":
#             result = a - b
#         elif op == "*":
#             result = a * b
#         elif op == "/":
#             result = a / b
#         else:
#             result = "wrong operator"
#     except ValueError:
#         result = "it is not a number"
#     except ZeroDivisionError:
#         return "you can not divide by zero"
#     return result
#
# while True:
#     text = input("operation (to quit press q): "):
#     if text == "q":
#         break
#     print(calculate(text))



# def process(data, index):
#     try:
#         value = data[index]
#         result = 100 / value
#     except IndexError:
#         print("Index out of range")
#     except ZeroDivisionError:
#         print("you can not divide by zero")
#     else:
#         print("result:", result)
#     finally:
#         print("closing")
#
# nums = [4, 0, 5]
# process(nums, 0)
# process(nums, 0)
# process(nums, 7)




# prices = {"elma": 10, "muz": 15, "armut": 20}
# cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}
#
# def totalcost(prices, cart):
#     total = 0
#     for item in cart:
#         try:
#             quantitiy = int(cart[item])
#             total += quantitiy * prices[item]
#         except ValueError:
#             print("it is invalid for items")
#         except KeyError:
#             print("there is no any", item)
#     return total
#
# print("total cost is", totalcost(prices, cart))













