# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw

# 打开图片并裁剪
input_image_path = '../images/map.jpg'
image = Image.open(input_image_path)
cropped_img = image.crop((20, 0, 2800-20, 1500))

# 转换为RGB模式（确保颜色操作正常）
if cropped_img.mode != 'RGB':
    cropped_img = cropped_img.convert('RGB')

# 创建绘图对象
draw = ImageDraw.Draw(cropped_img)

# 设置网格间隔和颜色
grid_interval = 60
grid_color = (255, 255, 255)  # 白色

# 绘制垂直线（每隔60像素）
for x in range(0, cropped_img.width, grid_interval):
    draw.line([(x, 0), (x, cropped_img.height)], fill=grid_color)

# 绘制水平线（每隔60像素）
for y in range(0, cropped_img.height, grid_interval):
    draw.line([(0, y), (cropped_img.width, y)], fill=grid_color)

# 保存或显示结果
cropped_img.save('../images/map_with_grid.jpg')
cropped_img.show()









# from PIL import Image, ImageDraw
#
# # 打开一张现有图片
# input_image_path = '../images/map.jpg'  # 替换为你的图片路径
# image = Image.open(input_image_path)
# left = 20
# top = 0
# right = 2800 - 20
# bottom = 1500
# cropped_img = image.crop((left, top, right, bottom))
# # 创建一个绘图对象
# # 将图片转换为可编辑格式
# pixel_data = cropped_img.load()
#
# # # 遍历图片中的每个像素
# # width, height = cropped_img.size
# # for y in range(height):
# #     for x in range(width):
# #         # 检查x和y是否是60的倍数
# #         if x % 60 == 0 or y % 60 == 0:
# #             # 将像素设置为白色
# #             pixel_data[x, y] = (255, 255, 255)
# if x % 60 == 0 or y % 60 == 0:
#     # 将像素设置为白色
#     pixel_data[x, y] = (255, 255, 255)
#
# # 保存图片
# output_image_path = '../images/map_with_squares.jpg'
# cropped_img.save(output_image_path)
# print(f"带有方格的图像已保存为 '{output_image_path}'")