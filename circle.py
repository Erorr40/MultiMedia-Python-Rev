import cv2
import numpy as np

image = np.ones((500,500,3), np.uint8) * 255

cv2.circle(image, (255,255), 200 , (0,0,255), 3)


cv2.imshow('Box', image)
cv2.waitKey(0)
cv2.destroyAllWindows()