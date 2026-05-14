#定义一个函数,并计算两个数的和
def plus(a, b):
    x = a + b
    return x

a = int(input("输入一个整数："))
b = int(input("输入另外一个整数："))

print(plus(a, b))

#简介版本
def plus():
    return a + b

a = int(input("输入一个整数："))
b = int(input("输入另外一个整数："))

print(plus())

#更加规范写法
def plus(a, b):
    return a + b

a = int(input("输入一个整数："))
b = int(input("输入另外一个整数："))

print(f"{a}+{b}={plus(a,b)}")

