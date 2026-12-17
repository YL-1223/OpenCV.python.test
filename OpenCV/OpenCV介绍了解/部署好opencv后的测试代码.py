import cv2
import numpy as np
import matplotlib.pyplot as plt

# 生成测试图（不依赖外部文件）
img = np.zeros((300, 500, 3), dtype=np.uint8)
cv2.putText(img, "OpenCV 5.1 OK", (50, 120),
            cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 3)
cv2.circle(img, (250, 200), 50, (0, 255, 0), -1)
cv2.rectangle(img, (50, 170), (150, 250), (0, 0, 255), 3)

# 图像处理
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
edges = cv2.Canny(gray, 50, 150)

# contrib 扩展测试
sift = cv2.SIFT_create()
kp = sift.detect(gray, None)
img_kp = cv2.drawKeypoints(gray, kp, None, color=(0, 255, 0))
print(f"SIFT 特征点：{len(kp)} 个")

# 子图显示
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

fig, axes = plt.subplots(2, 2, figsize=(10, 7))
axes[0, 0].imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
axes[0, 0].set_title("原始图像")
axes[0, 1].imshow(gray, cmap='gray')
axes[0, 1].set_title("灰度图")
axes[1, 0].imshow(edges, cmap='gray')
axes[1, 0].set_title("Canny 边缘")
axes[1, 1].imshow(img_kp, cmap='gray')
axes[1, 1].set_title("SIFT 特征点")
for ax in axes.flat:
    ax.axis('off')
plt.tight_layout()
plt.show()