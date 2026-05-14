#定义puls()函数， 完成的功能是返回输入的整数之和
#参数numbers是可变参数， 表示输入的参数个数可以为任意值
def plus(*numbers):
    add = 0
    for i in numbers:
        add += i
    return add
#调用3次plus()函数， 每次的参数个数都不相同
d1 = plus(1, 2, 3)
d2 = plus(1, 2, 3, 4)
d3 = plus(1, 3, 5, 7, 9)
#可以向函数中传递任意个数的参数， 包括0个参数
d4 = plus()
#输出结果
print(d1)
print(d2)
print(d3)
print(d4)
