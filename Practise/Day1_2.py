import cv2

vedio = cv2.VideoCapture(0)

face_cascade = cv2.CascadeClassifier(r"youtube/computer vision open/Face & Object Detection/haarcascade_frontalface_default.xml")
smile_cascade = cv2.CascadeClassifier(r"youtube/computer vision open/Face & Object Detection/haarcascade_smile.xml")
eye_cascade = cv2.CascadeClassifier(r"youtube/computer vision open/Face & Object Detection/haarcascade_eye.xml")
 
while True:
    ret,frame = vedio.read()
    gary = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gary,1.1,5)
    for x,y,w,h in faces:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
        gary_roi = gary[y:y+h,x:x+w]
        frame_roi = frame[y:y+h,x:x+w]
        smile = smile_cascade.detectMultiScale(gary_roi,1.7,20)
        if len(smile)>0:
            cv2.putText(frame,"Smilimg",(x,y-30),cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,0),4)
        eyes = eye_cascade.detectMultiScale(gary_roi,1.1,10)
        if len(eyes)>0:
            cv2.putText(frame,"eye detect",(x,y-50),cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,0),4)
    cv2.imshow("Window frame",frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

vedio.release()
cv2.destroyAllWindows()
