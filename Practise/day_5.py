import cv2

cap = cv2.VideoCapture(0)
face_cascade = cv2.CascadeClassifier(r"youtube/computer vision open/Face & Object Detection/haarcascade_frontalface_default.xml")
simle_cascade = cv2.CascadeClassifier(r"youtube/computer vision open/Face & Object Detection/haarcascade_smile.xml")

while True:
    ret,frame= cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    face = face_cascade.detectMultiScale(gray,1.1,5)
    for x,y,w,h in face:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),3)
        gray_roi = gray[y:y+h,x:x+w]
        smile = simle_cascade.detectMultiScale(gray_roi,1.7,8,minSize=(25,25))
        if len(smile)>0:
            cv2.putText(frame,"Smile",(x,y-30),cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)
    cv2.imshow("Window",frame)
    if cv2.waitKey(1) & 0xff==ord('q'):
        break
cap.release()
cv2.destroyAllWindows()
