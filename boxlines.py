import cv2
import numpy as np

image = np.ones((500,500,3), np.uint8) * 255

cv2.rectangle(image, (50,100), (400,350), (0,0,255), 3)
cv2.line(image, (10,60), (440,390), (0,255,0), 3)
cv2.line(image, (100,60), (100, 460), (255,0,0), 3)

cv2.imshow('Box', image)
cv2.waitKey(0)
cv2.destroyAllWindows()