import cv2

img = cv2.imread("image.jpg")
cv2.imshow("Original", img)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow("Grayscale", gray)

resized = cv2.resize(img, (300, 300))
cv2.imshow("Resized", resized)

cv2.waitKey(0)
cv2.destroyAllWindows()
