import math

points = []

total_length = 0

while True:
    point = input("请输入点的坐标（以逗号分割）：")
    if point == 'end':
        break

    x, y = map(float, point.split(','))
    points.append((x, y))

prev_x, prev_y = 0, 0
for x, y in points:
    distance = math.sqrt((x - prev_y) ** 2 + (y - prev_y) ** 2)
    total_length += distance
    prev_x, prev_y =x, y

print(f"从原点开始依次连接这些点的线段长度和为：{distance:.4f}")
