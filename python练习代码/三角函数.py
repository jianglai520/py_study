#输出三角函数表,角度转弧度radians,弧度转角度degrees
import math

print("deg" + " |sin(deg)" + " |cos(deg)")
print("0","  |",format(math.sin(math.radians(0)), '.6f'),"|", format(math.cos(math.radians(0)),'.6f'))
print("30"," |" ,format(math.sin(math.radians(30)),'.6f'), "|",format(math.cos(math.radians(30)),'.6f'))
print("60"," |",format(math.sin(math.radians(60)),'.6f'),"|",format(math.cos(math.radians(60)),'.6f'))
print("90"," |",format(math.sin(math.radians(90)),'.6f'),"|",format(math.cos(math.radians(90)),'.6f'))
print("120","|",format(math.sin(math.radians(120)),'.6f'), "|",format(math.cos(math.radians(120)),'.6f'))
print("150","|",format(math.sin(math.radians(150)),'.6f'), "|",format(math.cos(math.radians(150)),'.6f'))
print("180","|",format( math.sin(math.radians(180)),'.6f'), "|",format(math.cos(math.radians(180)),'.6f'))

#写的狗屎，待优化
