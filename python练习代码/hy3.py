#打印斐波那契数列的前20项
a, b = 1, 1
for i in range(20):
    print(f"斐波那契数列的第{i + 1}项为：{a}")
    a, b = b, a+b
