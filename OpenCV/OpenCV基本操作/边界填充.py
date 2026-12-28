"""
import cv2 as cv
import matplotlib.pyplot as plt

规定上下左右填充多少
bb = cv.imread(r'D:\\YLQF1\\Pictures/qyn/1277.png') 用r''和\\还有/可以消除转义符影响
shang, xia, zuo, you = (50, 50, 50, 50)


a = cv.copyMakeBorder(要导入的图片, shang, xia, zuo, you, cv.BORDER_填充方式)
b = cv.copyMakeBorder(bb, shang, xia, zuo, you, cv.BORDER_REFLECT)
c = cv.copyMakeBorder(bb, shang, xia, zuo, you, cv.BORDER_REFLECT_101)
d = cv.copyMakeBorder(bb, shang, xia, zuo, you, cv.BORDER_WRAP)
e = cv.copyMakeBorder(bb, shang, xia, zuo, you, cv.BORDER_CONSTANT, value=(0, 0, 0)) 参数要写，不写默认黑色

开始规定展出  subplot(231) 是规定在同一窗口图片分为两行三列 1表示从左往右第一个位置
plt.subplot(231), plt.imshow(bb, cmap='gray'), plt.title('Original') title是给图片加标题
plt.subplot(232), plt.imshow(a, cmap='gray'), plt.title('REPLICATE')
plt.subplot(233), plt.imshow(b, cmap='gray'), plt.title('REFLECT')
plt.subplot(234), plt.imshow(c, cmap='gray'), plt.title('REFLECT_101')
plt.subplot(235), plt.imshow(d, cmap='gray'), plt.title('WRAP')
plt.subplot(236), plt.imshow(e, cmap='gray'), plt.title('CONSTANT')

plt.show() 展示全部图片


BORDER_REPLICATE：复制法，也就是复制最边缘像素。
BORDER_REFLECT：反射法，对感兴趣的图像中的像素在两边进行复制。例如：fedcba|abcdefgh|hgfedcb
BORDER_REFLECT_101：反射法，也就是以最边缘像素为轴，对称。例如：gfedcb|abcdefgh|gfedcb
BORDER_WRAP：外包装法。例如：cdefgh|abcdefgh|abcdefg
BORDER_CONSTANT：常量法，常数值填充。
"""

import cv2 as cv
import matplotlib.pyplot as plt

# 1. 读取图片与设置参数
bb = cv.imread(r"D:\YLQF1\Pictures\qyn\1277.png")
bb = cv.cvtColor(bb, cv.COLOR_BGR2RGB)  #原本opencv里的BGR转化成RGB 不加这个容易变色 b和r颜色交换的那种
shang, xia, zuo, you = (50, 50, 50, 50)

# 2. 边界填充（注意加上 BORDER_ 前缀）
a = cv.copyMakeBorder(bb,shang,xia,zuo,you,cv.BORDER_REPLICATE)
b = cv.copyMakeBorder(bb,shang,xia,zuo,you,cv.BORDER_REFLECT)
c = cv.copyMakeBorder(bb,shang,xia,zuo,you,cv.BORDER_REFLECT_101)
d = cv.copyMakeBorder(bb,shang,xia,zuo,you,cv.BORDER_WRAP)
e = cv.copyMakeBorder(bb,shang,xia,zuo,you,cv.BORDER_CONSTANT, value=(0, 0, 0))#CONSTANT要加value参数，来规定什么颜色来填充

# 3. 使用 matplotlib 展示（注意 subplot 索引的递增）
plt.subplot(231), plt.imshow(bb, cmap='gray'), plt.title('Original')
plt.subplot(232), plt.imshow(a, cmap='gray'), plt.title('REPLICATE')
plt.subplot(233), plt.imshow(b, cmap='gray'), plt.title('REFLECT')
plt.subplot(234), plt.imshow(c, cmap='gray'), plt.title('REFLECT_101')
plt.subplot(235), plt.imshow(d, cmap='gray'), plt.title('WRAP')
plt.subplot(236), plt.imshow(e, cmap='gray'), plt.title('CONSTANT')

plt.show()


"""
OpenCV（cv.imread）：
默认读取图片的顺序是 BGR（蓝、绿、红）。这是历史遗留原因，早期很多摄像头硬件默认输出这个顺序810。
Matplotlib（你plt.imshow）：
默认显示图片的顺序是 RGB（红、绿、蓝），这也是我们日常显示器和网页的标准顺序23。

2. 【关键修复】将 BGR 转换为 RGB 格式
bb_rgb = cv.cvtColor(bb, cv.COLOR_BGR2RGB) 加在bb赋值之后
"""