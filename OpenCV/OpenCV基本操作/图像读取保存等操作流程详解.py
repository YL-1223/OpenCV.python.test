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
# 1. 先将图片编码(imencode)为内存中的二进制数据,此时里面有两数据，一个是图片形式，一个是图片本身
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


读中文路径图片:
improt cv2，numpy as np
img = cv2.imdecode(np.fromfile(path, dtype=np.uint8), cv2.IMREAD_GRAYSCALE)
np.fromfile是读成字节数组 cv2.imdecode解码回图像矩阵 和imencode+tofile正好为互逆操作
tofile不会自动建文件夹

完整读取中文路径写法
import cv2 as cv
import os

path = "实验保存的图片/图像读取保存等操作流程详解_图片/图像实验.png"
os.makedirs(os.path.dirname(path), exist_ok=True)   # 目录不存在时先创建，否则 tofile 会报错

success, buf = cv.imencode('.png', hh)
if success:
    buf.tofile(path)
    print("保存成功")
else:
    print("编码失败，检查 hh 是否为有效图像")
    

os 是 Python 的标准库模块（operating system，操作系统接口）
专门用来和 Windows / Linux 系统打交道：读写文件、创建删除文件夹、处理路径等

import os

path = "实验保存的图片/图像读取保存等操作流程详解_图片/图像实验.png"
os.makedirs(os.path.dirname(path), exist_ok=True)

os.path.dirname(path) 取路径中的目录部分（去掉最后的文件名)
os.makedirs(目录,exist_ok=True) 递归创建多级文件夹 exist_ok=True表示目录在也不报错 直接建立起参数中的目录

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

"""
如果想控制图像窗口大小
cv.namedWindow('窗口名', cv.WINDOW_NORMAL)  # 声明窗口可手动缩放
cv.resizeWindow('窗口名', 960, 540)          # 设定初始大小（宽, 高）

规则:
namedWindow 必须在 imshow 之前调用，且窗口名要和 imshow('窗口名', ...) 完全一致
不写 WINDOW_NORMAL 的话默认是 WINDOW_AUTOSIZE，resizeWindow 会被忽略，窗口死跟着图像原尺寸走
窗口创建一次就够，放在循环外面，不用每帧重复调


改图像和改窗口对比
namedWindow + resizeWindow窗口容器图像被拉伸填满窗口，比例不对会变形
cv.resize(frame, (960, 540))图像像素本身再 imshow 显示，图像尺寸真的变了

推荐按原画面的宽高比来设窗口尺寸（比如 1920×1080 → 960×540，同是 16:9）
这样用 resizeWindow 也不会变形。想保持比例缩放，还可以加：
cv.setWindowProperty('chuangkou', cv.WND_PROP_ASPECT_RATIO, cv.WINDOW_KEEPRATIO)


"""