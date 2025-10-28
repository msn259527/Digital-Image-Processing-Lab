import cv2
res=cv2.imread("D:/3103dip/A.png",1)
cv2.imshow("A",res)
k=cv2.waitKey(0)
if k==27:
    cv2.destroyAllWindows()
elif k==ord('s'):
    cv2.imwrite("D:/3103dip/C.png", res)
    cv2.destroyAllWindows()



