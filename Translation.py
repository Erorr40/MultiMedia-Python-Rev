import cv2
import numpy as np

image = cv2.imread('img.png')

(rows, colm) = image.shape[:2]

x = 100
y = 50

matrix = np.float32([[1,0,x], [0,1,y]])

matriximg = cv2.warpAffine(image, matrix, (colm, rows))
cv2.imshow('Original Image', image)
cv2.imshow('Trans Img', matriximg)
cv2.waitKey(0)
cv2.destroyAllWindows()