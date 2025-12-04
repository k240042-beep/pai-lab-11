import cv2
import numpy as np

img=cv2.imread("input.jpg")
cv2.putText(img,"Sample Text",(50,50),cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,0),2)
cv2.imwrite("output_image_text.jpg",img)

blank=np.zeros((400,600,3),dtype=np.uint8)
cv2.putText(blank,"Blank Image Text",(50,200),cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)
cv2.imwrite("output_blank_text.jpg",blank)
