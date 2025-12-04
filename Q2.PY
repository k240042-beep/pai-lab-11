import cv2
import numpy as np

img = np.zeros((500, 500, 3), dtype="uint8")

cv2.rectangle(img, (50, 50), (200, 200), (0, 255, 0), 3)
cv2.circle(img, (300, 300), 80, (255, 0, 0), 3)

cv2.imshow("Shapes", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
