import cv2
import imutils


image = cv2.imread('img.png')

rotatedImg = imutils.rotate(image, 180)

cv2.imshow('Original', image)
cv2.imshow('Rotated', rotatedImg)
cv2.waitKey(0)
cv2.destroyAllWindows()