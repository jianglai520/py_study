import math   #表示导入math包，并允许后续代码引用math包里的sin,cos函数

def move(x, y, step, angle=0):
    nx = x + step * math.cos(angle)
    ny = y - step * math.sin(angle)
    return nx, ny
print(x, y = move(100, 100, 60, math.pi / 6))
print(x, y)
