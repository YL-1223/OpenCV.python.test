#先导入文件，然后定时播发，在输出反应，最后总结
"""
嘎嘎嘎嘎嘎嘎嘎，你该不会以为我就改个文件名吧
我要直接用文件操作加opencv做一个定时连续展示收藏夹胡桃照片的代码
最后通过网络编程传给yolo识别组识别
"""
import cv2 as cv
from numpy.f2py.crackfortran import externalpattern


def op(name,h):
    h2 = cv.imread(h,cv.IMREAD_GRAYSCALE) #可以在读取图片中加入cv2.IMREAD_GRAYSCALE或0让其转换图像类型
    if h2 is None: #is是半段是不是同一个对象 ==是判断是不是同一个值
        print(f"{h}读取失败")
        return
    cv.imshow(name, h2)
    cv.waitKey(0)
    cv.destroyAllWindows()
    print(f"灰度图后属性{h2.shape}，没有3表示只有一个通道") #要先imread后才能shape读取属性，不然就是str不能读取
    return(h2)
hb = op(h=r"D:\YLQF1\Pictures\qyn\1277.png",name='jj')
#保存图像结果
#cv.imwrite("图像保存后的名字或路径",读取的图像名)
cv.imwrite("touxiang.png", hb)#没有指明路径会直接下载在项目目录里 我给挪进去了 不过再次运行会直接重新建一个，所以挪回去了

def op1(name,h):
    h3 = cv.imread(h)
    if h3 is None:
        print(f"{h}读取失败")
        return
    cv.imshow(name, h3)
    cv.waitKey(0)
    cv.destroyAllWindows()
    #彩色图一般RGB,但在opencv中顺序变为BGR
    print(f"灰度图后属性{h3.shape}，没有3表示只有一个通道")
    return(h3)

hh = op1(h=r"D:\YLQF1\Pictures\qyn\1277.png",name='j')

"""
如果你以后必须要用中文保存，可以使用 cv.imencode 结合 tofile 的方法:
# 假设 hh 是你的图片数据
# 1. 先将图片编码为内存中的二进制数据
# 2. 使用 numpy 的 tofile 方法写入文件，完美支持中文路径
cv.imencode('.png',hh)[1].tofile("中文图像名称.png")
"""
cv.imencode('.png',hh)[1].tofile("实验保存的图片/图像读取保存等操作流程详解_图片/图像实验.png")

print(type(hh)) #查看数据类型（对象类型）
"""
OpenCV 读取图片后，图片在内存中是以矩阵形式存在的
所以这行代码的输出永远是 <class 'numpy.ndarray'>（NumPy 数组）
"""
print(hh.size) #查看文件元素的总个数
"""
查看这个 NumPy 数组中元素的总个数
如果是灰度图（单通道），它确实等于像素点个数
但如果是彩色图（3通道），它的计算公式是：高度 × 宽度 × 3
也就是说，它统计的是所有像素点中所有通道数值的总和，而不是单纯的“像素点个数”
"""
print(hh.dtype) #查看数据类型
"""
查看数组中每个元素（也就是每个像素点的通道值）在内存中占用的数据格式
通常输出是 uint8，代表无符号 8 位整数，意味着每个通道的数值范围是 0~255
补充说明：在后续做图像运算时，这个属性极其重要，很多代码报错（比如数值溢出）都是因为它引起的
"""

"""
后续学习机器视觉时，某个算法（比如某些特征提取或色彩空间转换）强制要求输入必须是三通道的图像，
你可以用 cv2.cvtColor 把灰度图强行转回三通道（此时三个通道的值是一样的，看起来还是黑白的）

# 将单通道灰度图转换为三通道图像
h2_color = cv2.cvtColor(h2, cv2.COLOR_GRAY2BGR)
print(h2_color.shape) 

彩色转灰度（3通道变1通道）：cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
灰度转彩色（1通道变3通道）：cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)

cv2.imread(路径, 1)：这里的 1 代表强制按三通道彩色图读取
cv2.imread(路径, 0)：这里的 0 代表强制按单通道灰度图读取

imread（读图时）：用数字 0 或 1 决定读入时的通道数。
cvtColor（转换时）：用 cv2.COLOR_XXX 常量决定转换的方向和算法

注意imread是读图而不是转换
"""

"""
cv.imencode('.png',hh)[1].tofile("实验保存的图片/图像读取保存等操作流程详解_图片/图像实验.png")
把图像编码成 PNG 字节 → 取出字节数据 → 直接写到磁盘
cv.imencode('.png',hh)把图像编码成内存中的文件字节
把Numpy图像矩阵hh压缩编码成指定格式(.png) 但不写文件 只放回内存
它返回的是一个两项元组(succes,buf),Python 函数只能 return 一个东西，想返回多项就打包成元组，调用时再解包
返回的是[0]编码是否成功,[1]编码后完整PNG字节流 等价于[整个.png文件的内容]

.tofile(path)：NumPy 数组的「按原始字节写文件」
把数组里的字节原封不动写进文件 不做任何加工
buf里装的是完整的PNG文件字节 tofile一写，磁盘上就是一个合法可打开的.png文件

区别:
np.save(path, arr)：会额外加 .npy 格式头，保存的是数组本身，不是图片；
cv2.imwrite(path, hh)：OpenCV 一步完成「编码 + 写文件」，但 Windows 下不支持中文路径。


"""