import math

radius = 6 #半径

#计算周长 = 2Πr
circumference = 2* math.pi * radius

#计算面积 = Πr的平方
area = math.pi * (radius ** 2)

print(f"半径为{radius}的圆: " )
print(f"周长为{circumference:.2f}")     #保留两位小数
print(f"面积为{area:.2f}")  #保留两位有效数字
