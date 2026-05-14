#计算阶乘

n = int(input("请输入所要计算的阶数："))

a = 1
for i in range(1, n + 1):
    a *= i
   
print("n的阶乘为：", a)
