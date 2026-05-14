#算pi
#(1)
import math 

def fun(k):
    return (-1) ** k / (2 * k + 1)

pi_4 = 0
k = 0
while k < math.inf:
    pi_4 += fun(k)
    k += 1
    pi = pi_4 * 4
    print(pi)
    if abs(pi - math.pi) <= 1e-5:
        print(f"精度达到，误差为{abs(pi - math.pi)}")
        break

#(2)
#定义阶乘函数    
def factorial(n):
    if n == 0:
        print("n的阶乘为1")
    if n >= 1:
        sum = 1
        for i in range(1,n + 1):
            sum *= i
        print(f"n的阶乘为{sum}")

#定义Chudnovsky函数
def chud(k):
    a = (-1) ** i * factorial(6*k) + 13591409
    b = factorial(3*k) * (factorial(k) ** 3) * 640320 ** (3*k + 3/2)
    return (12 * a )/ b

pi_ =1
k = 0
while k < math.inf:
    pi_ += chud(k)
    k += 1
    pi = 1 / pi_
    print(pi)
    if abs(pi - math.pi) <= 1e-5:
        print(f("精度已经达到，误差为{abs(pi - math.pi)}"))
        break


    
