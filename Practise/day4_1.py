import cv2

image = cv2.imread(r"youtube/computer vision open/Contour & Shape Detection/circle.png")
gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
_,thres = cv2.threshold(gray,50,150,cv2.THRESH_BINARY)
contures ,hiercay = cv2.findContours(thres,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)

cv2.drawContours(image,contures,-1,(0,255,0),2)
cv2.imshow("Contours", image)
cv2.waitKey(0)
cv2.destroyAllWindows()