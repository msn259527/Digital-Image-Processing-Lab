import cv2
import matplotlib.pyplot as plt
img=cv2.imread("D:/3103dip/A.png")
img1=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
img_blur=cv2.blur(img1,(5,5))
plt.subplot(221), plt.imshow(img), plt.title("1"), plt.axis("off")
plt.subplot(222), plt.imshow(img_blur), plt.title("2"), plt.axis("off")
plt.show()