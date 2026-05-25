import cv2

# Pretrained models
face = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
model = cv2.dnn.readNetFromCaffe(
        "deploy_gender.prototxt",
        "gender_net.caffemodel")

genderList = ['Male','Female']

video = cv2.VideoCapture(0)

while True:
    ret, frame = video.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face.detectMultiScale(gray, 1.3, 5)

    for x, y, w, h in faces:
        face_img = frame[y:y+h, x:x+w]
        blob = cv2.dnn.blobFromImage(face_img, 1.0, (227,227), (78,87,114), swapRB=False)
        model.setInput(blob)
        genderPred = model.forward()
        gender = genderList[genderPred[0].argmax()]

        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
        cv2.putText(frame,gender,(x,y-10),cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)

    cv2.imshow("Gender Detector", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()
