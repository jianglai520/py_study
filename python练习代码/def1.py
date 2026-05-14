#定义函数
def my_sum():
    i = 1
    s = 0
    while i <= 100:
        s = s + i
        i += 1

    print("1~100的累加和为：%d" % s)

#函数调用
my_sum()
