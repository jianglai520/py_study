#算一个非负整数的阶乘
n = int(input("请输入一个非负整数："))
mysum = 1
i = 1
while i <= n:
    mysum *= i
    i += 1

print(mysum)
