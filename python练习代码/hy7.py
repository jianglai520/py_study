#打印1到100之间课可以被5整除的所有数
for i in range(1,101):
    if i % 5 == 0:
        print(i, end=" ")
