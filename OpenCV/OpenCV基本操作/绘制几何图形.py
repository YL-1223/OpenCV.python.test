import numpy as np
import cv2 as cv
aa = np.zeros((513,513,3),np.uint8)
"""
绘制直线
cv.line(img,start,end,color,thickness)
参数:
img:要绘制直线的图像
start,end 直线的起点和终点
color 线条的颜色
Thickness 线条宽度 
"""
cv.line(aa,(0,0),(511,511),(255,0,0),5)
"""
绘制图形
cv.circle(img,centerpoint,r,color,thickness)
参数:
img 要绘制圆形的图像
Centerpoint,r 圆心和半径
color 线条颜色
Thickness 线条宽度 为-1时生成闭合图案并填充颜色 
"""
cv.circle(aa,(255,255),100,(0,0,255),-1)
"""
绘制矩形
cv.rectangle(img,leftupper,rightdown,color,thickness)
参数:
img 要绘制矩形的图像
Leftupper,rightdown 矩形的左上角和右下角坐标
color 线条的颜色
Thickness 线条的宽度
"""

"""
像图像中添加文字
cv.putText(img,text,station,font,fontsize,color,thickness,cv.LINE_AA)
参数:
img 图像
text 要写入的文本数据
station 文本放置的位置
font 字体
Fontsize 字体大小

"""


#图像展示

