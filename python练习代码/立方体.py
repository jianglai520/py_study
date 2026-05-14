#导入所需模块
import matplotlib.pyplot as plt
import numpy as np

#创建立方体的8个顶点坐标
points = np.array([
    [0, 0, 0],[1, 0, 0],[0, 1, 0],[0, 0, 1],
    [0, 1, 1],[1, 0, 1],[1, 1, 1],[1, 1, 0]
])

#定义哪些点连成线
edges = [
    [0, 1],[1, 7],[7, 2],[2, 0],
    [3, 5],[5, 6],[6, 4],[4, 3],
    [0, 3],[1, 5],[7, 6],[2, 4]
]

#创建图形
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

#绘制所有边（黑色）
for edge in edges:
    start = points[edge[0]]
    end = points[edge[1]]
    ax.plot([start[0], end[0]], [start[1], end[1]], [start[2], end[2]], color = 'blue', linewidth = 5)

#设置标题
ax.set_title("立方体")

#显示图形
plt.show()




