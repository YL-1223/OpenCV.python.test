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
cv2.IMREAD_COLOR:以彩色模式加载图像 任何图像的透明度都将被忽略。这是默认参数
cv2.IMREAD_GRAYSCALE:以灰度模式加载图像
cv2.IMREAD_UNCHANGED:包括alpha通道的加载图像模式
可以使用1,0,-1来替代上面三个标志
"""
import numpy as np
import cv2 as cv
#这个读取如果读取错误 不会报错 而是返回空值 只有在调用这次读取时才报错
#对了，必须用英文名，中文路径不支持
ceshi = cv.imread(r"D:\YLQF1\Pictures\2026-10-02 234354.png")#不写标志就默认是0

"""
显示图像
API
cv2.imshow()
参数:
1,显示图像的窗口名称 以字符串类型表达 (就是这个图像叫什么 但会作为全局可见的标识使用)
2,要加载的图像
注意:在调用显示图像的API后 要调用cv.waitKey()给图像绘制留下时间
否则窗口会出现无响应情况 并且图像无法显示出来
"""
cv.imshow("a",ceshi)#窗口名
cv.waitKey(0)#表示永久等待 等多久看数字 等待你按键 之后才执行下面的操作
cv.destroyAllWindows()#关闭窗口 关闭所有由 OpenCV 通过 imshow 创建的窗口，并释放这些窗口占用的系统资源
"""
cv.destroyAllWindows()：一次关掉当前程序创建的全部窗口
cv.destroyWindow("a")：只关名字为 "a" 的那一个，常用于同时开多个窗口、只想关掉其中某一个的场景
cv.waitKey(0)：按任意键后返回，但不会关窗口

如果想精确关闭哪个窗口 就cv.destroyAllWindows(窗口名字)
"""

"""
保存图像
API
cv2.imwrite()
参数:
文件名 要保存在哪
要保存的图像
"""
#cv.imwrite("D:\YLQF1\Pictures\opencv.png",ceshi)

