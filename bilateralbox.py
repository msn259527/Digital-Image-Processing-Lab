import cv2
import matplotlib.pyplot as plt
img=cv2.imread("D:/3103dip/A.png")
img_rgb=cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
bilimg5=cv2.bilateralFilter(img_rgb, 5, 75, 75)
blur_img=cv2.blur(img_rgb,(5,5))
plt.subplot(221), plt.imshow(img_rgb), plt.title("1"), plt.axis("off")
plt.subplot(222), plt.imshow(bilimg5), plt.title("2"), plt.axis("off")
plt.subplot(223), plt.imshow(blur_img), plt.title("3"), plt.axis("off")
plt.show()
