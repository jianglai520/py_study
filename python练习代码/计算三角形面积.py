#计算三角形面积，用户输入三角形的两边a、b的长度以及这两边夹角C的值,输出S
import math

a= float(input("三角形一边长："))
b= float(input("三角形另外一边长："))
C= float(input("两边的夹角为："))

#较为麻烦的一点，就是要将角度转化为弧度
C_rad = math.radians(C)

S= (1/2) * a * b * math.sin(C_rad)

print("三角形面积为：",S)
