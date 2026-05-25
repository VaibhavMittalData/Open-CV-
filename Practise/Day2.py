import cv2

image = cv2.imread(r"youtube/computer vision open/Image Drawing Functions/python_image.png")
gary = cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
w,h,c = image.shape
center = (w//2,h//2)
m = cv2.getRotationMatrix2D(center,90,1.1)
finial = cv2.warpAffine(image,m,(w,h))
cv2.imshow("Window",finial)
cv2.waitKey(0)
cv2.destroyAllWindows()

