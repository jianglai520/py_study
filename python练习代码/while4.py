i = 1
sum = 0

while i < 100:

    if i % 2 == 0:
        #一定要加这一句，否则会进入死循环
        i += 1
        #如果 i 为偶数则跳过循环
        continue

    sum = sum + i
    i += 1


print("1~100的累加和为：%d" % sum)
