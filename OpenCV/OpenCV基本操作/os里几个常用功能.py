"""
os 里后面大概率会用到的几个功能
import os

os.getcwd()                      # 当前工作目录（PyCharm 运行时通常是项目根目录）
os.path.exists(path)             # 判断文件/文件夹是否存在 → True/False
os.path.isdir(path)              # 判断是不是文件夹
os.listdir("实验保存的图片")      # 列出目录下的所有文件名
os.path.join("实验保存的图片", "图像实验.png")   # 拼接路径，自动补正确的斜杠
os.mkdir("新文件夹")              # 创建单层文件夹（父目录必须已存在）
os.makedirs("a/b/c", exist_ok=True)  # 创建多层文件夹
os.remove(path)                  # 删除文件
"""