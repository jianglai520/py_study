# import turtle
#
# def drawLine(draw):
#     turtle.pendown()if draw else turtle.penup()
#     turtle.fd(50)
#     turtle.right(90)
#
# drawLine(True)
# drawLine(0)
# drawLine(True)
# drawLine(True)
# turtle.left(90)

# def func(a, b):
#     a *= b
#     return a
#
# s = func(5, 2)
# print(s)

# def func(a, b = 1, c = 1):
#     pass
#
# func(1,2, 3)
# func(1, 2)
# func(1)

# def fun(a, b, *args):
#     print(a)
#     print(b)
#     print(args)
#
# fun(1,2,3,4,5,6)


# all([1, True, True])


# def fun(num):
#     num *= 2
#
# m = 1000
# print(fun(m))

# n = 2
# def a(x, y = 10):
#     global n
#     return x * x * n
#
# s = a(10, 2)
# print(s)

# a = "argjjjjjkk  "
#
# a.strip()
# print(a)
#
# b = '\nabddhhjh'
# b.strip()
# print(b)

# for c in "0123456789":
#     print(c)
#
# help(str)

# print(len(5 ** 2))
#print(len(str(5 ** 2)))

#print(type(0))

# ls = [1, '2', '2', 3, '5', 7]
#
# item = 0
# i = 0
# for i in ls:
#     if type(i) == type(1):
#         item += i
# print(item)

# my_dict = {'1':1, '2':2, '3':3}
# print(list(my_dict))


# a = '我'
# print('{} and {}'.format(a, ord(a)))

for i in range(2, 1000):
    for j in range(2, i + 1):
        print(i, j)