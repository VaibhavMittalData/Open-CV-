import cv2

cap = cv2.VideoCapture(0)
face = cv2.CascadeClassifier(r"youtube/computer vision open/Face & Object Detection/haarcascade_frontalface_default.xml")
smile = cv2.CascadeClassifier(r"youtube/computer vision open/Face & Object Detection/haarcascade_smile.xml")

while True:
    ret,frame = cap.read()
    gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    faces = face.detectMultiScale(gray,1.1,5)
    for x,y,w,h in faces:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
        gray_roi = gray[y:y+h,x:x+w]
        smiles = smile.detectMultiScale(gray_roi,1.7,20)
        if len(smiles)>0:
            cv2.putText(frame,"Smiling",(x-30,40),cv2.FONT_HERSHEY_SIMPLEX,1.1,(255,0,0),3)
    if not ret:
        break
    cv2.imshow("Window",frame)
    if cv2.waitKey(1) & 0xff== ord('q'):
        break

cap.release()
cv2.destroyAllWindows()