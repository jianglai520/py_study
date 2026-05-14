#产生10个两位整数放入一个列表a后，用户输入一个整数n,让列表中的每个元素向右循环移动n位
import random

#创建空列表
a = []

for i in range(1, 11):
    a.append(random.randint(10, 99))
print(a)

n = int(input("请您随机输入一个不大于9的整数："))

#定义一个列表元素右移的函数
def shift_right(n):
    n = n % len(a)
    return a[-n:] + a[:-n]  #注意此处的思路

print(shift_right(n))



    
