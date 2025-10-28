import cv2
import matplotlib.pyplot as plt
img=cv2.imread("D:/3103dip/A.png",1)
plt.subplot(221),plt.imshow(img),plt.title("1"),plt.axis("off")
plt.subplot(222),plt.imshow(img),plt.title("2"),plt.axis("off")
plt.subplot(223),plt.imshow(img),plt.title("3"),plt.axis("off")
plt.subplot(224),plt.imshow(img),plt.title("4"),plt.axis("off")
plt.show()