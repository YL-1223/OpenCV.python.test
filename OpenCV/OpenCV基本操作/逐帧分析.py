import cv2 as cv

Video=cv.VideoCapture(r"C:\Users\YLQF1\OneDrive\图片\数据训练-玻璃管\9c13a392d8975041bbbb2345265adefa.mp4")
num=0 #计数器
save_step =10#间隔帧
while True:
    ret,frame= Video.read()
    if not ret:
        break
    num += 1
    if num % save_step ==0:
        frame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
        cv.imencode('.png', frame)[1].tofile(f"实验保存的图片/Video Experiment Stills/图像实验{num}.png")