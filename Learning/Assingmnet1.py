import cv2

image = cv2.imread(r"E:\Open Cv\134041538520632013.jpg")
gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)

x = input("what do you want to do it picture Save/show: ")
y = input("Want picture in Gray or BGR: ")
if(x.lower()=="show" and y.lower()=="gray"):
    cv2.imshow("Gray image",gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
elif(x.lower()=="show" and y.lower()=="bgr"):
    cv2.imshow("BGR image",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
elif(x.lower()=="save" and y.lower()=="gray"):
    cv2.imwrite(r"E:\Open Cv\Saved_gray.jpg",gray)
    print("Gray image saved successfully!")
elif(x.lower()=="save" and y.lower()=="bgr"):
    cv2.imwrite(r"E:\Open Cv\Saved_bgr.jpg",image)
    print("BGR image saved successfully!")
else:
    print("Please enter valid Credentials")