def my_sum():
    i = 1
    s = 0
    while i <= 100:
        s = s + i
        i += 1
    return s #添加返回值

result = my_sum()
print("1~100的累计和为：%d" % result)

