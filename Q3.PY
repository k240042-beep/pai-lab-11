import cv2

img=cv2.imread("input.jpg")
blur=cv2.GaussianBlur(img,(15,15),0)
crop=blur[100:300,200:500]
cv2.imwrite("output.jpg",crop)
