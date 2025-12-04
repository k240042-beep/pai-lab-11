import cv2
import numpy as np

img=cv2.imread("input.jpg",cv2.IMREAD_GRAYSCALE)
_,th=cv2.threshold(img,127,255,cv2.THRESH_BINARY)

h,w=th.shape
M=cv2.getRotationMatrix2D((w//2,h//2),60,1)
rot=cv2.warpAffine(th,M,(w,h))

cv2.imwrite("output_rotated.jpg",rot)
