#在控制台输入一个数值n,设计函数计算前n项平方和
n = int(input("请输入一个整数："))

def fun(n):
    sum = 0
    for i in range(1, n+1):
        sum = sum + pow(i, 2)
    print("前n项的平方和为：",sum)

fun(n)
