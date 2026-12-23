import cv2
import numpy as np
import imutils

image = cv2.imread('img.png')

median_img = cv2.medianBlur(image, 5)

cv2.imshow('Original Image', image)
cv2.imshow('Median Image', median_img)
cv2.waitKey(0)
cv2.destroyAllWindows()