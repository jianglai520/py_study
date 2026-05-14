#输入x,然后计算sinx的值，利用泰勒展开式

import math  #导入所需数学模块

x = float(input("请输入x的值："))

a = 0

#for循环
for i in range(100000):
    b = ((-1) ** i) *(x ** (2 * i + 1))/ (math.factorial(2*i +1))
    a += b
    if abs(b) < 1e-15:
        print(f"{a:.6f}")
        print(f"内置结果为{math.sin(x)}")
        break


x = float(input("请输入x的值："))

a = 0
i = 0

#while循环
while True:
    b = (-1) ** i *(x ** (2 * i + 1))/ (math.factorial(2*i +1))
    a += b
    i += 1
    if abs(b) < 1e-5:
        print(f"{a:.6f}")
        print(f"内置结果为{math.sin(x)}")
        break
    




