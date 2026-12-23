import cv2
import numpy as np

image = cv2.imread('img.png')
HSVImage = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

br = int(input("Brightness: "))

brightness = HSVImage[:,:,2]
brightness = np.clip(brightness + br , 0 , 255)
HSVImage[:,:,2] = brightness

cv2.imshow('Original Image', image)
cv2.imshow('Bright Image', cv2.cvtColor(HSVImage, cv2.COLOR_HSV2BGR))
cv2.waitKey(0)
cv2.destroyAllWindows()