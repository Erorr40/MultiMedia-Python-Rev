import cv2
import imutils

image = cv2.imread('img.png')

(x, y) = image.shape[:2]

new_x = int(x * 0.5)
new_y = int(y * 0.5)

resized = imutils.resize(image, new_x, new_y)

cv2.imshow('Orignal ', image)
cv2.imshow('Resized', resized)
cv2.waitKey(0)
cv2.destroyAllWindows()
