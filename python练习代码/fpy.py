import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm

# 设置图像的分辨率和范围
width, height = 800, 600
x_min, x_max = -2.0, 1.0
y_min, y_max = -1.5, 1.5
max_iter = 100

# 创建一个空白的图像数组
image = np.zeros((height, width))

# 遍历图像的每个像素
for y in range(height):
    for x in range(width):
        # 将像素坐标转换为复平面上的点
        c = complex(x_min + (x / width) * (x_max - x_min),
                    y_min + (y / height) * (y_max - y_min))
        z = complex(0, 0)
        iter_count = 0

        # 迭代计算
        while abs(z) <= 2 and iter_count < max_iter:
            z = z * z + c
            iter_count += 1

        # 根据迭代次数设置像素颜色
        image[y, x] = iter_count

# 绘制图像
plt.figure(figsize=(10, 8))
plt.imshow(image, cmap=cm.inferno, extent=[x_min, x_max, y_min, y_max])
plt.title("Mandelbrot Set")
plt.xlabel("Real")
plt.ylabel("Imaginary")
plt.colorbar(label="Iterations")
plt.show()
    
