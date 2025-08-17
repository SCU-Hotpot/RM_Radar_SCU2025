# -*- coding: utf-8 -*-

import matplotlib.pyplot as plt
import matplotlib.image as mpimg
# ！！！使用说明：图像显示上y是反向的，左下角才是原点。
# 读取图像
image = mpimg.imread('../images/map.jpg')  # 替换为你的图像路径
fig, ax = plt.subplots()
ax.imshow(image)

# 存储点击的坐标（y坐标已反向）
coordinates = []

# 鼠标点击事件回调
def on_click(event):
    if event.button == 1:  # 左键点击
        x = int(event.xdata)
        y = int(event.ydata)
        # 计算反向后的y坐标
        y_reversed = image.shape[0] - 1 - y
        coordinates.append((x, y_reversed))
        print(f"存储坐标: ({x}, {y_reversed})")
        # 在图像上标记点击位置（使用原始坐标确保显示正确）
        ax.scatter(x, y, c='r', s=50)
        plt.draw()

# 绑定鼠标点击事件
cid = fig.canvas.mpl_connect('button_press_event', on_click)

# 显示图像
plt.show()