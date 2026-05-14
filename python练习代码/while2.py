#while循环计算1~100内的偶数和
i = 1
sum = 0
while i <= 100:
    if i %2 == 0:
        sum = sum + i
    i += 1

print("1~100的累加偶数和为：%d" % sum)
