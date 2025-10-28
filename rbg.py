import cv2
import matplotlib.pyplot as plt
img=cv2.imread("D:/3103dip/A.png")
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
r,b,g=cv2.split(img_rgb)
plt.subplot(221),plt.imshow(img_rgb),plt.title("Original"),plt.axis("off")
plt.subplot(222),plt.imshow(r),plt.title("Red"),plt.axis("off")
plt.subplot(223),plt.imshow(b),plt.title("Green"),plt.axis("off")
plt.subplot(224),plt.imshow(g),plt.title("Green"),plt.axis("off")
plt.show()