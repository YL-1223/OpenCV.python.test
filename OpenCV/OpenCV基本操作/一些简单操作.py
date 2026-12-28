import cv2 as cv
import numpy as np
"""
截取部分图像
img = cv2.imread('图像名.jpg')
cat = img[0:200,0:200]
cv2.imshow('cat',cat)
"""
hh = cv.imread(r"D:\YLQF1\Pictures\qyn\1316659.jpeg")
bb = hh[200:400,200:400]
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
# b,g,r = cv.split(hh) #对了，这个的值不能和下面的拆分颜色通道混用 可以说和下面的颜色拆分是相互独立的代码
# h = cv.merge(b,g,r)

cv.namedWindow('B', cv.WINDOW_NORMAL)  # 声明窗口可手动缩放
cv.resizeWindow('B', 960, 540)          # 设定初始大小（宽, 高）

b1 = hh.copy()
b1[:,:,1] = 0 #抹掉G
b1[:,:,2] = 0 #抹掉R
cv.imshow('B',b1)

"""
[:,:,通道数]=[第一维度-所有行,第二维度-所有列,第三维度-通道]
b1[:,:,0]=0; b1[:,:,1]=0 → 抹掉 B、G → 剩下标 2 = R（纯红）
b1[:,:,0]=0; b1[:,:,2]=0 → 抹掉 B、R → 剩下标 1 = G（纯绿）
"""

cv.waitKey(0)
cv.destroyAllWindows()