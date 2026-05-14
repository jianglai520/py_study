def add(x, y, f):
    return f(x) + f(y)
#调用并输出函数
print(add(-5, 6, abs))
