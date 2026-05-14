import math

radius = 6  # 半径

# 计算周长 = 2πr
circumference = 2 * math.pi * radius

# 计算面积 = πr²
area = math.pi * (radius ** 2)

print(f"半径为{radius}的圆：")
print(f"周长 = {circumference:.2f}")  # 保留两位小数
print(f"面积 = {area:.2f}")
