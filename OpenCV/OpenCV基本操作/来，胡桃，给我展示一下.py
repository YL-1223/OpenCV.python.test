#先导入文件，然后定时播发，在输出反应，最后总结
"""
嘎嘎嘎嘎嘎嘎嘎，你该不会以为我就改个文件名吧
我要直接用文件操作加opencv做一个定时连续展示收藏夹胡桃照片的代码
最后通过网络编程传给yolo识别组识别
"""
import cv2 as cv

def op(h,name):
    h2 = cv.imread(h,cv.IMREAD_GRAYSCALE) #可以在读取图片中加入cv2.IMREAD_GRAYSCALE让其转换图像类型
    if h2 is None: #is是半段是不是同一个对象 ==是判断是不是同一个值
        print(f"{h}读取失败")
        return
    cv.imshow(name, h2)
    cv.waitKey(0)
    cv.destroyAllWindows()
op(h=r"D:\YLQF1\Pictures\qyn\1277.png",name='jj')