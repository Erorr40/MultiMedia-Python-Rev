import cv2

image = cv2.imread('img.png')
HSVimage = cv2.cvtColor(image, cv2.COLOR_HSV2BGR)

hue = int(input("enter Hue (1-179): "))

hueChannel = HSVimage[:,:,0]
hueChannel = (hueChannel + hue) % 180
HSVimage[:,:,0] = hueChannel

cv2.imshow('Original Image', image)
cv2.imshow('HUE Image', cv2.cvtColor(HSVimage, cv2.COLOR_HSV2BGR))
cv2.waitKey(0)
cv2.destroyAllWindows()
