import cv2
import numpy as np

image = cv2.imread(r"image.png")

gussain = cv2.GaussianBlur(image,(7,7),0)
# cv2.imshow("window",image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()
# cv2.imshow("window",gussain)
# cv2.waitKey(0)
# cv2.destroyAllWindows()
array = np.array([[0,-1,0],
                [-1,5,-1],
                [0,-1,0]
                ])
sharpen = cv2.filter2D(image,-1,array)
blurred = cv2.medianBlur(image,11)
cv2.imshow("window",image)
cv2.imshow("blurred window",blurred)
cv2.imshow("filter window",sharpen)
cv2.imshow("gussain window",gussain)
cv2.waitKey(0)
cv2.destroyAllWindows()

