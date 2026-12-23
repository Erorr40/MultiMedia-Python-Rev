import cv2

image = cv2.imread('img.png')

alpha = 100
beta = 3

brigtness = cv2.convertScaleAbs(image, alpha, beta)

cv2.imshow('Original Image', image)
cv2.imshow('Bright Image', brigtness)
cv2.waitKey(0)
cv2.destroyAllWindows()