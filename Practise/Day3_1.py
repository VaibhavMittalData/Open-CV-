import cv2

smile = cv2.CascadeClassifier(r"youtube/computer vision open/Face & Object Detection/haarcascade_smile.xml")
face = cv2.CascadeClassifier(r"youtube/computer vision open/Face & Object Detection/haarcascade_frontalface_default.xml")
vedio = cv2.VideoCapture(0)

while True:
    ret,cap = vedio.read()
    gray = cv2.cvtColor(cap,cv2.COLOR_BGR2GRAY)
    farme = face.detectMultiScale(gray,1.1,5)
    for x,y,w,h in farme:
        cv2.rectangle(cap,(x,y),(x+w,y+h),(0,255,0),2)
        gray_roi = gray[y:y+h,x:x+w]
        farme_roi = farme[y:y+h,x:x+w]
        smi = smile.detectMultiScale(gray_roi,1.7,25)
        if len(smi)>0:
            cv2.putText(cap,"smiling",(x+30,y-40),cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,0),4)
    if not ret:
        break
    cv2.imshow("window",cap)
    if cv2.waitKey(1) & 0xff == ord('q'):
        break
vedio.release()
cv2.destroyAllWindows()
