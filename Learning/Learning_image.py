import cv2

image = cv2.imread(r"E:\Open Cv\134041538520632013.jpg",)
new_image = cv2.imread(r"E:\Open Cv\WIN_20251112_13_12_24_Pro.jpg")

if new_image is None:
    print("Image is not upload")
else:
    print("Image is successfull loaded")
# cv2.imshow("Window Title",image)#create the window to show image
# cv2.waitKey(0)#lock the created window untill we click key 
# cv2.destroyAllWindows()#destroy the window

print(image.shape)
gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
# cv2.imshow("Window Title",gray)#create the window to show image
# cv2.waitKey(0)#lock the created window untill we click key 
# cv2.destroyAllWindows()#destroy the window

# resized = cv2.resize(image,(300,300))#width and then height
# cv2.imshow("Window Title",resized)
# cv2.waitKey(0)
# cv2.destroyAllWindows()#
# cv2.imwrite(r"E:\Open Cv\Saved_resize.jpg",resized)

croped = image[100:200,50:150]#starting value of x and ending value of x same as t 
# cv2.imshow("Window Title",croped)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


(w,h) = image.shape[:2]
center = (w//2,h//2)
M = cv2.getRotationMatrix2D(center,90,1.0)
rotated_image = cv2.warpAffine(image,M,(w,h))
# cv2.imshow("Window Title",rotated_image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

flipped = cv2.flip(image,0) #0 for vertical,1 for horizantel, -1 for both 
cv2.imshow("Window Title",flipped)
cv2.waitKey(0)
cv2.destroyAllWindows()

print(new_image.shape)

Pt1 = (50,50)
pt2 = (100,50)
thickness = 4
color = (255,0,0)
line_image = cv2.line(new_image,Pt1,pt2,color,thickness)
# cv2.imshow("Window Title",line_image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

Pt1 = (50,50)#x1,y1
pt2 = (1000,100)#x2,y2
thickness = 4
color = (255,0,0)
rectangle_image = cv2.rectangle(new_image,Pt1,pt2,color,thickness)
# cv2.imshow("Window Title",rectangle_image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

circle_image = cv2.circle(new_image,(500,500),50,color,thickness)
cv2.imshow("Window Title",circle_image)
cv2.waitKey(0)
cv2.destroyAllWindows()

text_image = cv2.putText(new_image,"hELLO",(100,100),cv2.FONT_HERSHEY_SIMPLEX,1.2,(250,0,0),2)
cv2.imshow("Window Title",text_image)
cv2.waitKey(0)
cv2.destroyAllWindows()