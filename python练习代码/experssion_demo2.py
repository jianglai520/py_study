#输入一个整数， 用于控制while循环的执行次数
times=int(input("请输入程序执行次数："))

while times>0:
    print("Hello World")
    times-=1  #表示(times=times-1)
print("循环结束")
