import cv2
import imutils
import numpy as np

image = np.ones((500,500, 3), np.uint8) * 255

cv2.rectangle(image, (50,100), (400,300), (0,0,255), 3)
centre = (image.shape[1] // 2, image.shape[0] // 2)
angle = 45
scale = 1

rotationMatrix = cv2.getRotationMatrix2D(centre, angle, scale)
rotate = cv2.warpAffine(image, rotationMatrix, (image.shape[1], image.shape[0]))

rr = imutils.rotate(image, 45)


cv2.imshow('Box', rr)
cv2.waitKey(0)
cv2.destroyAllWindows()