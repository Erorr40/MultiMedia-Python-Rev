import cv2
from skimage.restoration import denoise_tv_bregman

image = cv2.imread('img.png', cv2.IMREAD_GRAYSCALE)

lambdaReg = 5
TVIMage = denoise_tv_bregman(image, lambdaReg)
cv2.imshow('Original Image', image)
cv2.imshow('Image', TVIMage)
cv2.waitKey(0)
cv2.destroyAllWindows()