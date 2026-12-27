import cv2 as cv
import numpy as np
"""
截取部分图像
img = cv2.imread('图像名.jpg')
cat = img[0:200,0:200]
cv2.imshow('cat',cat)
"""
hh = cv.imread(r"D:\YLQF1\Pictures\qyn\1316659.jpeg")
bb = hh[0:200,0:200]
cv.namedWindow('bb', cv.WINDOW_NORMAL)  # 声明窗口可手动缩放
cv.resizeWindow('bb', 960, 540)          # 设定初始大小（宽, 高）

cv.imshow('bb',bb)
cv.waitKey(0)
cv.destroyAllWindows()
"""
颜色通道提取
b,g,r = cv2.spilt(img)
print(b)
b.shape

img=cv2.merge(b,g,r) 提取完成后组合在一起
img.shape

只保留R
cur_img = img.copy()
cur_img[:,:,0] = 0
cur_img[:,:,1] = 0
cv_show('R',cur_img)

只保留G
cur_img = img.copy()
cur_img[:,:,0] = 0
cur_img[:,:,2] = 0
cv_show('G',cur_img)

只保留B
cur_img = img.copy()
cur_img[:,:,1] = 0
cur_img[:,:,2] = 0
cv_show('B',cur_img)
"""
b,g,r = cv.split(hh)
h = cv.merge(b,g,r)

b1 = h.copy()
b1[:,:,0] = 0
b1[:,:,1] = 0
cv.imshow('R',b1)

cv.waitKey(0)
cv.destroyAllWindows()