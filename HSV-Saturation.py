import cv2
import numpy as np

image = cv2.imread('img.png')
HSVImage = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

multi = float(input('Enter Sat Multi: '))

SatChannel = HSVImage[:,:,1]
SatChannel = np.clip(SatChannel * multi, 0 , 255)
HSVImage[:,:,1] = SatChannel

cv2.imshow('Original Image', image)
cv2.imshow('S Image', cv2.cvtColor(HSVImage, cv2.COLOR_HSV2BGR))
cv2.waitKey(0)
cv2.destroyAllWindows()