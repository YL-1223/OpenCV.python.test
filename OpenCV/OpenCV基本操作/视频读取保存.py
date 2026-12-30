import cv2 as cv  # 导入 OpenCV 库，简写别名 cv，后面都用 cv. 调用

"""
cv.VideoCapture 是 OpenCV 写好的类，里面定义了 read()、get()、set()、release() 等方法
你创建了这个类的对象，就能用点号调用它们，跟 list.append()、str.upper() 是一个道理。
"""
video = cv.VideoCapture(r"视频路径.mp4") # 创建视频读取对象并打开视频；r"" 是原始字符串，路径里的 \ 不用写成 \\
fps = video.get(cv.CAP_PROP_FPS) # get() 读取视频帧率（每秒多少帧，返回 float），后面交给写入器
w = int(video.get(cv.CAP_PROP_FRAME_WIDTH)) # get() 读取画面宽度（像素），int() 转成整数
h = int(video.get(cv.CAP_PROP_FRAME_HEIGHT)) # get() 读取画面高度（像素），int() 转成整数

writer = cv.VideoWriter( # 创建视频写入对象：参数依次是 输出路径、编码格式、帧率、画面尺寸
    "./output/result.mp4", # 保存到的文件路径（相对当前工作目录）
    cv.VideoWriter_fourcc(*"mp4v"),# fourcc() 把 "mp4v" 四个字符转成四字符编码码，* 是拆包传参
    fps,# 输出视频的帧率，和原视频保持一致
    (w, h)# 输出视频的分辨率，必须是 (宽, 高) 元组，且和写入帧尺寸一致
)

while True:# 无限循环，一帧一帧往下读
    ret, frame = video.read()# read() 读一帧：ret 是布尔值（读到为 True），frame 是该帧图像（BGR 三通道数组）
    if not ret:# ret 为 False 说明视频读完了
        break# 跳出 while 循环

    frame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)# 色彩空间转换：BGR 彩色 → 灰度（单通道），不需要灰度就删掉这行
    frame = cv.cvtColor(frame, cv.COLOR_GRAY2BGR)# 灰度 → 三通道 BGR；mp4 写入器只接受三通道，单通道写不进去
    writer.write(frame)# write() 把当前这一帧追加写入输出视频

video.release()# release() 释放读取对象、关闭源视频文件
writer.release()# release() 释放写入器、把缓冲数据落盘，生成完整可播放的 mp4
