import cv2

image = cv2.imread('img.png')
eightbit = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2.imshow('Original Image', image)
cv2.imshow('8-Bit Image', eightbit)
cv2.waitKey(0)
cv2.destroyAllWindows()