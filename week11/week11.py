# def fizzbuzz(n):
#     for i in range(1, n+1):
#         if n % 15 == 0:
#             print("frizzbuzz")
#         elif n % 3 == 0:
#             print("fizz")
#         elif n % 5 == 0:
#             print("buzz")
#         else:
#             print(i)
# fizzbuzz(16)


# def digit_sum(n):
#     total = 0
#     while n > 0:
#         print(n)
#         total = total + n% 10
#         n = n // 10
#     return total
#
# print(digit_sum(1234))


# def alternate(n):
#     result = ""
#     for i in range(len(n)):
#         if i % 2 == 0:
#             result = result + n[i].upper()
#         else:
#             result = result + n[i].lower()
#     return result
# print(alternate("hello world"))


import turtle
#
#
#
# def poly(t, sides,length):
#     for i in range(sides):
#         t.forward(length)
#         t.left(360/sides)
#
# wn = turtle.Screen()
# t = turtle.Turtle()
# wn.bgcolor("lightgreen")
# t.pensize(3)
# colors = ["red", "black", "blue"]
#
# for i in range(3):
#     t.penup()
#     t.goto(-150 + i * 120, -30)
#     t.pendown()
#     t.color(colors[i])
#     poly(t, i + 3, 60)


# def filled(t, size, color):
#     t.fillcolor(color)
#     t.begin_fill()
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#     t.end_fill()
#
# wn = turtle.Screen()
# t = turtle.Turtle()
# wn.bgcolor("lightgreen")
#
#
# for i in range(5):
#     t.penup()
#     t.goto(-165 + i * 70, -25)
#     t.pendown()
#     if i % 2 == 0:
#         filled(t, 50, "red")
#     else:
#         filled(t, 50, "blue")
#
#


# def drawsquare(t, size):
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#
#
#
#
#
#
#


#
#
#
# for i in range(12):
#     drawsquare(t, 80)
#     t.left(30)
#



def checkboard(t, size, filled):
    if filled:
        t.begin_fill()
    for i in range(4):
        t.forward(size)
        t.left(90)
    if filled:
        t.end_fill()

wn = turtle.Screen()
wn.bgcolor("lightgreen")
t = turtle.Turtle()
size = 40

for row in range(6):
    for col in range(6):
        t.penup()
        t.goto(-120 + col + size, -120 +row *size)
        t.pendown()
        checkboard(t, size, (row + col) % 2 == 0)





wn.exitonclick()




