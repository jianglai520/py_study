#使用while循环输出九九乘法表
row = 1   #row代表行
while row <= 9:  
    col = 1  #col代表列
    while col <= row:
        print('{0} * {1} = {2}'.format(row,col,row * col),end=" ")
        col = col + 1
    print("")
    row = row + 1
