import cv2

image = cv2.imread('img.png', cv2.IMREAD_GRAYSCALE)

bgrimg = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)

bgrimg[:,:,2] = 0
bgrimg[:,:,1] = 0

cv2.imshow('Original', image)
cv2.imshow('BGR', bgrimg)
cv2.waitKey(0)
cv2.destroyAllWindows()