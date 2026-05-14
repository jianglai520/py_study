#使用for循环输出九九乘法表
for row in range(10):
    for col in range(1,row+1):
        print("{0} * {1} = {2}".format(col,row,col*row),end=' ')
    print("")
