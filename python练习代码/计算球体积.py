#计算球的体积，用户输入半径r的值，输出球的体积V，精确到小数点后4位
import math

r =float(input("请输入球的半径:"))
V = (4/3 ) * math.pi * (r ** 3)
print(f"球的体积是：{V:.4f}")
