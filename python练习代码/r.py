import matplotlib.pyplot as plt
import matplotlib.image as mpimg

img = mpimg.imread('monkey.jpg')  # 替换为你的图片路径
plt.imshow(img)
plt.axis('off')  # 关闭坐标轴
plt.show()
