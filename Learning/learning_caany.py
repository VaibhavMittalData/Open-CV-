import cv2 
import numpy as np
image = cv2.imread(r"134041538520632013.jpg")

cut_image = cv2.Canny(image,50,150)
ret,thrushold = cv2.threshold(image,180,255,cv2.THRESH_BINARY)

cv2.imshow("Orginal",image)
cv2.imshow("Canny",cut_image)
cv2.imshow("thres",thrushold)
cv2.waitKey(0)
cv2.destroyAllWindows()

img1 = np.zeros((300,300),dtype="uint8")
img2 = np.zeros((300,300),dtype="uint8")

# cv2.circle(img1,(100,100),50,255,-1)
# cv2.rectangle(img2,(50,100),(150,200),255,-1)
# bitwese_and = cv2.bitwise_and(img1,img2)
# bitwese_or = cv2.bitwise_or(img1,img2)
# bitwese_not = cv2.bitwise_not(img1)
# cv2.imshow("and",bitwese_and)
# cv2.imshow("or",bitwese_or)
# cv2.imshow("not",bitwese_not)
# cv2.waitKey(0)
# cv2.destroyAllWindows()