import cv2
import numpy as np

image = np.ones((500,500,3), np.uint8) * 255

cv2.rectangle(image, (100,50), (400,300), (0,0,255), 3)
cv2.line(image, (150,50), (150,300), (0,0,255), 3)
cv2.line(image, (100,50), (400,300), (0,0,255), 3)

cv2.imshow('Box', image)
cv2.waitKey(0)
cv2.destroyAllWindows()