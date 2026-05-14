import math

num = input("需要输入几个数字：")
nums = input(f"输入{num}个数字(空格分隔符)：").split()

total = sum([float(num) for num in nums])
print(f"平均数为：{total / num:.2f}")

