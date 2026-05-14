#导入所需标准库
import math
import time

#定义阶乘函数
def factorial(num):
    fact = 1
    for i in range(1, num + 1):
        num *= i
    return fact

#定义Leibinz函数
def Leibinz():
    i = 0
    pi = 0
    while abs(math.pi - pi) >= pow(10, -5) :
        pi += (4 * pow(-1, i)) / (2 * i + 1)
        i += 1
    return round(pi, 5)

#定义chudnovsky函数
def Chudnovsky():
    i = 0
    pi = 0
    while abs(math.pi - pi) >= pow(10, -5):
        pi += (426880 * pow(10005, 1/2)) / ((pow(-1, i) * factorial(6 * i) * (545140134 * i + 13591409)) / (factorial(3 * i) * pow(factorial(i), 3) * pow(640320, 3 * i)))
        i += 1
    return round(pi, 5)


#调用并打印结果
print(Leibinz())
print(Chudnovsky())
