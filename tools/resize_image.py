# -*- coding: utf-8 -*-
from PIL import Image
import os

def resize_image(input_path, output_path, target_width=None, target_height=None):
    try:
        # 打开原始图片
        origin = Image.open(input_path)
        original_image = origin.convert('RGB')
    except FileNotFoundError:
        print(f"Error: The file at {input_path} was not found.")
        return
    except Exception as e:
        print(f"Error opening image: {e}")
        return

    # 获取原始图片的尺寸
    original_width, original_height = original_image.size

    # 计算新的尺寸
    if target_width and target_height:
        new_width = target_width
        new_height = target_height
    elif target_width:
        new_width = target_width
        new_height = int((new_width / original_width) * original_height)
    elif target_height:
        new_height = target_height
        new_width = int((new_height / original_height) * original_width)
    else:
        new_width = 1500
        new_height = int((new_width / original_width) * original_height)

    # 调整图片大小
    resized_image = original_image.resize((new_width, new_height), Image.LANCZOS)

    # 保存调整后的图片
    try:
        resized_image.save(output_path)
        print(f"Image saved to {output_path}")
    except Exception as e:
        print(f"Error saving image: {e}")

# 使用函数
input_path = r'F:\RM\radar\hotpot_radar\images\map.png'
output_path = r'F:\RM\radar\hotpot_radar\images\map.jpg'
resize_image(input_path, output_path, target_width=2800, target_height=1500)
