import cv2
import matplotlib.pyplot as plt

# load the image and convert to grayscale
inpimage = cv2.imread("D:/3103dip/A.png")  # Updated path for input image
gray = cv2.cvtColor(inpimage, cv2.COLOR_BGR2GRAY)

# Apply Laplacian Edge Detection
laplacian1 = cv2.Laplacian(gray, cv2.CV_64F)

# Apply Inverse Thresholding Laplacian Edge Detection
ret, thresh1 = cv2.threshold(laplacian1, 20, 255, cv2.THRESH_BINARY_INV)

# Denoising image before edge detection
denoiseimg = cv2.GaussianBlur(gray, (3, 3), 0)

# Apply Laplacian Edge Detection
laplacian2 = cv2.Laplacian(denoiseimg, cv2.CV_64F)

# Apply Inverse Thresholding Laplacian Edge Detection
ret, thresh2 = cv2.threshold(laplacian2, 20, 255, cv2.THRESH_BINARY_INV)

# Create subplots and titles using plt.title()
plt.subplot(331)
plt.title("Grayscale Image")
plt.imshow(gray, cmap='gray')
plt.axis('off')

plt.subplot(332)
plt.title("Laplacian Edge detection")
plt.imshow(laplacian1, cmap='gray')
plt.axis('off')

plt.subplot(333)
plt.title("After Inverse Thresholding")
plt.imshow(thresh1, cmap='gray')
plt.axis('off')

plt.subplot(337)
plt.title("Denoised Image")
plt.imshow(denoiseimg, cmap='gray')
plt.axis('off')

plt.subplot(338)
plt.title("Laplacian Edge detection on Denoised Image")
plt.imshow(laplacian2, cmap='gray')
plt.axis('off')

plt.subplot(339)
plt.title("After Inverse Thresholding")
plt.imshow(thresh2, cmap='gray')
plt.axis('off')

# Save the image
plt.savefig("D:/3103dip/laplaciandemo.png", format="png", dpi=1200)  # Updated save path

# Show the plot
plt.show()
