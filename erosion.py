import cv2
import matplotlib.pyplot as plt
import numpy as np
img=cv2.imread("D:/3103dip/A.png")
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
ret,thresh=cv2.threshold(gray,70,255,cv2.THRESH_BINARY_INV)
kernel=np.ones((5,5),np.uint8)
print(kernel)
eroseimg=cv2.erode(thresh,kernel,iterations=1)
eroseimg1=cv2.erode(thresh,kernel,iterations=2)
eroseimg3=cv2.erode(thresh,kernel,iterations=3)

plt.subplot(331), plt.imshow(gray,cmap='gray'), plt.title("gray"), plt.axis("off")
plt.subplot(332), plt.imshow(thresh,cmap='gray'), plt.title("1"), plt.axis("off")
plt.subplot(333), plt.imshow(eroseimg,cmap='gray'), plt.title("2"), plt.axis("off")
plt.subplot(334), plt.imshow(eroseimg1,cmap='gray'), plt.title("3"), plt.axis("off")
plt.subplot(335), plt.imshow(eroseimg3,cmap='gray'), plt.title("4"), plt.axis("off")
plt.show()

