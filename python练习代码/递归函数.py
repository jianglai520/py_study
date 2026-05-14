def fact(n):
    if n == 1:
        return 1
    return n * fact(n - 1)   #阶乘的计算
print(fact(5))
print(fact(200))
print(fact(90))
