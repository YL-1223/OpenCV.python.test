"""
掌握图像的读取和保存方法
能够使用OpenCV在图像上绘制几何图形
能够访问图像的像素
能够获取图像的属性，并进行通道的分离和合作
能够实现颜色空间的变换
"""

#图像的IO操作
"""
读取图像
cv2.imread()
参数:
1,要读取的图像
2,读取方式的标志:
cv2.IMREAD*GRAYSCALE:以彩色模式加载图像 任何图像的透明度都将被忽略。这是默认参数
cv2.IMREAD*GRAYSCALE:以灰度模式加载图像
cv2.IMREAD_UNCHANGED:包括alpha通道的加载图像模式
可以使用1,0,-1来替代上面三个标志
"""
import numpy as np
import cv2 as cv
#这个读取如果读取错误 不会报错 而是返回空值 只有在调用这次读取时才报错
ceshi = cv.imread(r"D:\YLQF1\Pictures\风景\4c6eca2e6ce2206b74fe034a5fc080768075107b_raw.jpg",0)

"""
显示图像
API
cv2.imshow()
参数:
1,显示图像的窗口名称 以字符串类型表达
2,要加载的图像

"""
