import cv2

image_path = input("Enter the adrress of Image: ")
image = cv2.imread(image_path)
if image is None:
    print("Image not found!")
    exit()
thing = input("What do you want to do: ")

if thing.lower().strip() == "line":
    new_image = cv2.line(image,(100,100),(400,400),(255,0,255),4)
elif thing.lower().strip() =="circle":
    new_image = cv2.circle(image,(400,400),50,(255,0,0),4)
elif thing.lower().strip()=="rectangle":
    new_image = cv2.rectangle(image,(100,100),(400,400),(0,0,255),4)
else:   
    text = input("Enter the text you want to write: ")
    new_image = cv2.putText(image,text,(300,300),cv2.FONT_HERSHEY_PLAIN,3,(255,0,0),5)
cv2.imshow("Window Title",new_image)
cv2.waitKey(0)
cv2.destroyAllWindows()