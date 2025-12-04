import cv2

img1=cv2.imread("img1.jpg")
img2=cv2.imread("img2.jpg")

blend=cv2.addWeighted(img1,0.5,img2,0.5,0)

gray=cv2.cvtColor(blend,cv2.COLOR_BGR2GRAY)
eq=cv2.equalizeHist(gray)

cv2.imwrite("output_equalized.jpg",eq)
