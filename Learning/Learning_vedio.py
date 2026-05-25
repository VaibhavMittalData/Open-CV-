import cv2

cap = cv2.VideoCapture(0)

##open web cam 
while True:
    ret,farme = cap.read()
    if not ret:
        print("could not read frame")
        break
    cv2.imshow("WebCam Feed",farme)
    if cv2.waitKey(1) & 0xFF==ord('q'):
        print("Quiting..")
        break
cap.release()
cv2.destroyAllWindows()

## saving vedio 
# frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
# frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

# codec = cv2.VideoWriter_fourcc(*'XVID')
# recorder = cv2.VideoWriter("my_vedio.mp4",codec,20,(frame_width,frame_height))
# while True:
#     sucess,image =cap.read()
#     if not sucess:
#         break
#     recorder.write(image)
#     cv2.imshow("recording",image)

#     if cv2.waitKey(1) & 0xFF==ord('q'):
#         print("Quiting..")
#         break
# cap.release()
# cv2.destroyAllWindows()


