import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# 创建图形和3D坐标轴
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 圆柱参数
radius = 1.0  # 半径
height = 2.0  # 高度
num_points = 100  # 圆周上的点数

# 生成圆柱侧面
theta = np.linspace(0, 2*np.pi, num_points)
z = np.linspace(0, height, num_points)
theta, z = np.meshgrid(theta, z)

x = radius * np.cos(theta)
y = radius * np.sin(theta)

# 绘制圆柱侧面
ax.plot_surface(x, y, z, alpha=0.8, color='skyblue', rstride=5, cstride=5, edgecolor='k')

# 生成底部圆形
z_bottom = np.zeros_like(theta)
ax.plot_surface(x, y, z_bottom, alpha=0.8, color='lightgreen', rstride=5, cstride=5, edgecolor='k')

# 生成顶部圆形
z_top = np.ones_like(theta) * height
ax.plot_surface(x, y, z_top, alpha=0.8, color='lightgreen', rstride=5, cstride=5, edgecolor='k')

# 绘制圆柱轴线
ax.plot([0, 0], [0, 0], [0, height], 'r-', linewidth=2)

# 设置坐标轴标签和标题
ax.set_xlabel('X轴', fontsize=12)
ax.set_ylabel('Y轴', fontsize=12)
ax.set_zlabel('Z轴', fontsize=12)
ax.set_title('3D圆柱模型', fontsize=16)

# 设置坐标轴范围
max_range = max(radius, height/2)
ax.set_xlim(-max_range, max_range)
ax.set_ylim(-max_range, max_range)
ax.set_zlim(0, height)

# 设置视角
ax.view_init(elev=30, azim=45)

# 显示图形
plt.tight_layout()
plt.show()    
