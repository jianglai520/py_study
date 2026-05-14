#导入所需模块
import numpy as np
import matplotlib.pyplot as plt

#生成x轴数据
x = np.linspace(0, 10, 10)

#定义所需的两个函数
y1 = x + (1 / (x * x))
y2 = x

#绘制两个函数
plt.plot(x, y1, color = "red")
plt.plot(x, y2, color = "blue")

#添加辅助元素
plt.title('Two Functions in One Coordinate System')
plt.xlabel("x")
plt.ylabel("y")
plt.legend(['y = x + 1/(x**2 ) ', 'y = x'])

#展示图案
plt.show()
