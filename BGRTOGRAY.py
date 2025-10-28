import cv2
import matplotlib.pyplot as plt
img = cv2.imread("D:/3103dip/A.png")
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
img_org = cv2.cvtColor(img_gray, cv2.COLOR_GRAY2BGR)
plt.subplot(221), plt.imshow(img), plt.title("1"), plt.axis("off")
plt.subplot(222), plt.imshow(img_gray), plt.title("2"), plt.axis("off")
plt.subplot(223), plt.imshow(img_org), plt.title("3"), plt.axis("off")
plt.show()
