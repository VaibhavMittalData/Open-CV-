import cv2

vedio = cv2.VideoCapture(0)

faces_casecade = cv2.CascadeClassifier(r"youtube/computer vision open/Face & Object Detection/haarcascade_frontalface_default.xml")
smile_casecade = cv2.CascadeClassifier(r"youtube/computer vision open/Face & Object Detection/haarcascade_smile.xml")

while True:
        ret,frame = vedio.read()
        gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        faces = faces_casecade.detectMultiScale(gray,1.1,5)
        for x,y,w,h in faces:
            cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
            roi_gray = gray[y:y+h,x:x+w]
            roi_color = frame[y:y+h,x:x+w]
            smile = smile_casecade.detectMultiScale(roi_gray,1.1,25)
            if len(smile)>0:
                cv2.putText(frame,"Smiling",(x,y-10),cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,0),4)
        cv2.imshow("Window",frame)

        if cv2.waitKey(1) & 0xff== ord('q'):
            break
vedio.release()
cv2.destroyAllWindows()

