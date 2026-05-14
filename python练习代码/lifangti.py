import matplotlib.pyplot as plt
import numpy as np

points = np.array([
    [0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1],
    [1, 1, 0], [1, 0, 1], [0, 1, 1], [1, 1, 1]
])

edges = [
    [0, 1], [1, 4], [4, 2], [2, 0],
    [3, 5], [5, 7], [7, 6], [6, 3],
    [0, 3], [1, 5], [2, 6], [4, 7]
]

fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")

for edge in edges:
    start = points[edge[0]]
    end = points[edge[1]]
    ax.plot([start[0], end[0]], [start[1], end[1]], [start[2], end[2]], color = 'red',linewidth = 2)

ax.set_title("立方体")

plt.show()
