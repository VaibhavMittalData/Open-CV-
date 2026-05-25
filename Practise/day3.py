import cv2

vedio = cv2.VideoCapture(0)

while True:
    ret,cap = vedio.read()
    if not ret:
        break
    cv2.imshow("Window",cap)
    if cv2.waitKey(1) & 0xff ==ord('q'):
        break
vedio.release()
cv2.destroyAllWindows()

