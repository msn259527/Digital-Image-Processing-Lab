import cv2
import matplotlib.pyplot as plt
img=cv2.imread("D:/3103dip/A.png")
img1=cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
ret,thresh=cv2.threshold(img1, 50, 255, cv2.THRESH_BINARY)
ret,thresh1=cv2.threshold(img1, 75, 255, cv2.THRESH_BINARY)
ret,thresh2=cv2.threshold(img1, 100, 255, cv2.THRESH_BINARY)
ret,thresh3=cv2.threshold(img1, 125, 255, cv2.THRESH_BINARY)
plt.subplot(221), plt.imshow(thresh), plt.title("50-225"), plt.axis("off")
plt.subplot(222), plt.imshow(thresh1), plt.title("75-225"), plt.axis("off")
plt.subplot(223), plt.imshow(thresh2), plt.title("100-225"), plt.axis("off")
plt.subplot(224), plt.imshow(thresh3), plt.title("125-225"), plt.axis("off")
plt.show()