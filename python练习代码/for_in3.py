#定义一个变量用于存储100以内奇数和的值
sum = 0

for i in range(1,100,2):
    sum = sum + i

print("100以内的奇数和为：",sum)

#定义一个变量用于存储100以内奇数和的值
sum = 0
num = 99

while num > 0:
    sum = sum + num
    num = num - 2

print("100以内的奇数和为：",sum)
