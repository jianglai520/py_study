#海伦公式计算三角形面积

#导入所需模块
import math

#用户输入三边
a = float(input("输入第一条边："))
b = float(input("输入第二条边："))
c = float(input("输入第三条边："))

if a + b > c and a + c > b and b + c > a:
    s = (a + b + c) / 2
    m = s * (s - a) * (s - b) * (s - c)
    area = math.pow(m, 0.5)
    #math模块的使用
    print(f"三角形面积为{area}")
    #格式化字符串
else:
    print("三条边构不成三角形！")


