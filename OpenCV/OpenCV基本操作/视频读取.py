"""
cv2.VideoCapture可以捕获摄像头，用数字来控制不同的设备，列如0和1
如果是视频文件 直接制定好路径即可
"""
import cv2 as cv
import numpy as np

vc = cv.VideoCapture(r"C:\Users\YLQF1\Videos\Captures\屏幕录制 2026-12-20 204427.mp4")
if vc.isOpened(): #判断能不能打开
    open,frame = vc.read() #如果能打开，open会获得一个值为True 取出每一帧
else:
    open = False

cv.namedWindow('chuangkou', cv.WINDOW_NORMAL) # 关键：可手动缩放
cv.resizeWindow('chuangkou', 960, 540) # 初始窗口大小（宽, 高）

while open: #遍历每一帧组成一个视频
    ret,frame = vc.read() #read会返回两个函数，ret是否成功 frame是读取完的视频(多帧图像)
    if frame is None:
        break
    if ret == True:
        # gray = cv.cvtColor(frame,cv.COLOR_BGR2GRAY) #转换成灰度图
        cv.imshow('chuangkou',frame)
        if cv.waitKey(100) & 0xFF == ord('j'):
            break

vc.release() #release() 是 VideoCapture 对象的「释放资源」方法，作用相当于把视频文件关掉、把摄像头设备松开
cv.destroyAllWindows()

