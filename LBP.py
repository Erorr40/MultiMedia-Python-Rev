# import cv2
# import numpy as np
# import matplotlib.pyplot as plt
# from skimage.feature import local_binary_pattern
#
# image = cv2.imread('img.png', cv2.IMREAD_GRAYSCALE)
#
# radius = 1
# n_points = 8 * radius
#
# lbp = local_binary_pattern(image, n_points, radius, 'uniform')
#
# lbp_hist, _ = np.histogram(lbp.ravel(), bins=np.arange(0, n_points + 3))
#
# lbp_hist = lbp_hist.astype(float)
# lbp_hist /= (lbp_hist.sum() + 1e-6)
#
# fig, axis = plt.subplots(1, 2, figsize=(12, 6))
#
# axis[0].imshow(image, 'gray')
# axis[0].set_title("Original Image")
# axis[0].axis = 'off'
#
# axis[1].imshow(lbp, 'gray')
# axis[1].set_title("LBP Image")
# axis[1].axis = 'off'
#
# plt.figure(figsize=(8, 6))
# plt.bar(np.arange(0, len(lbp_hist)), lbp_hist, color='red')
# plt.title("LBP")
# plt.xlabel("LBP Prototype")
# plt.ylabel("% of Pixels")
# plt.show()

#
# import cv2
# import numpy as np
# import matplotlib.pyplot as plt
# from skimage.feature import local_binary_pattern
#
# image = cv2.imread('img.png', cv2.IMREAD_GRAYSCALE)
# radius = 1
# n_points = 8*radius
#
# lbp = local_binary_pattern(image, n_points, radius, 'uniform')
# lbp_hist,_ = np.histogram(lbp.ravel(), bins=np.arange(0,n_points + 3))
# lbp_hist = lbp_hist.astype(float)
# lbp_hist /= (lbp_hist.sum() + 1e-6)
#
# fig,axis = plt.subplots(1,2,figsize = (12,6))
#
# axis[0].imshow(image, 'gray')
# axis[0].set_title("Original Image")
# axis[0].axis = 'off'
#
# axis[1].imshow(lbp, 'gray')
# axis[1].set_title("LBP")
# axis[1].axis = 'off'
#
# plt.figure(figsize=(8,6))
# plt.bar(np.arange(0, len(lbp_hist)), lbp_hist, color='red')
# plt.title("LBP")
# plt.xlabel("LBP Prototype")
# plt.ylabel("% of Pixels")
# plt.show()


# import cv2
# import numpy as np
# import matplotlib.pyplot as plt
# from skimage.feature import local_binary_pattern
#
# image = cv2.imread('img.png', cv2.IMREAD_GRAYSCALE)
# radius = 1
# n_points = 8 * radius
#
# lbp = local_binary_pattern(image, n_points, radius, 'uniform')
# lbp_hist, _ = np.histogram(lbp.ravel(), bins=np.arange(0,n_points + 3))
# lbp_hist = lbp_hist.astype(float)
# lbp_hist /= (lbp_hist.sum() + 1e-6)
#
# fig, axis = plt.subplots(1,2,figsize= (12,6))
#
# axis[0].imshow(image, 'grey')
# axis[0].set_title("Original Image")
# axis[0].axis = 'off'
#
# axis[1].imshow(lbp, 'grey')
# axis[1].set_title("LBP")
# axis[1].axis = 'off'
#
# plt.figure(figsize=(8,6))
# plt.bar(np.arange(0,len(lbp_hist)), lbp_hist, color='red')
# plt.title("LBP")
# plt.xlabel("LBP Prototype")
# plt.ylabel("% of pixels")
# plt.show()


# import cv2
# import numpy as np
# from skimage.feature import local_binary_pattern
# import matplotlib.pyplot as plt
#
# image = cv2.imread('img.png', cv2.IMREAD_GRAYSCALE)
# radius = 1
# n_points = 8 * radius
#
# lbp = local_binary_pattern(image, n_points, radius, 'uniform')
# lbp_hist, _ = np.histogram(lbp.ravel(), bins=np.arange(0,n_points + 3))
# lbp_hist = lbp_hist.astype(float)
# lbp_hist /= (lbp_hist.sum() + 1e-6)
#
# fig, axis = plt.subplots(1, 2, figsize=(12, 6))
#
# axis[0].imshow(image, 'gray')
# axis[0].set_title("Original Image")
# axis[0].axis = 'off'
#
# axis[1].imshow(lbp, 'gray')
# axis[1].set_title("LBP")
# axis[1].axis = 'off'
#
# plt.figure(figsize=(8,6))
# plt.bar(np.arange(0, len(lbp_hist)), lbp_hist, color='red')
# plt.title("LBP")
# plt.xlabel("LBP Prototype")
# plt.ylabel("% of pixels")
# plt.show()


# import cv2
# import numpy as np
# import matplotlib.pyplot as plt
# from skimage.feature import local_binary_pattern
#
# image = cv2.imread('img.png', cv2.IMREAD_GRAYSCALE)
# radius = 1
# n_points = 8 * radius
#
# lbp = local_binary_pattern(image, n_points, radius, 'uniform')
# lbp_hist, _ = np.histogram(lbp.ravel(), bins= np.arange(0,n_points + 3))
# lbp_hist = lbp_hist.astype(float)
# lbp_hist /= (lbp_hist.sum() + 1e-6)
#
# fig, axis = plt.subplots(1,2, figsize = (12,6))
#
# axis[0].imshow(image, 'grey')
# axis[0].set_title("Original Image")
# axis[0].axis = 'off'
#
# axis[1].imshow(lbp, 'grey')
# axis[1].set_title("LBP Image")
# axis[1].axis = 'off'
#
# plt.figure(figsize=(8,6))
# plt.bar(np.arange(0, len(lbp_hist)), lbp_hist, color='red')
# plt.title("LBP")
# plt.xlabel("LBP Prototype")
# plt.ylabel("% of pixels")
# plt.show()


import cv2
import numpy as np
import matplotlib.pyplot as plt
from skimage.feature import local_binary_pattern

image = cv2.imread('img.png', cv2.IMREAD_GRAYSCALE)
radius = 1
n_points = 8 * radius

lbp = local_binary_pattern(image, n_points, radius, 'uniform')
lbp_hist, _ = np.histogram(lbp.ravel(), bins=np.arange(0, n_points + 3))
lbp_hist = lbp_hist.astype(float)
lbp_hist /= (lbp_hist.sum() + 1e-6)

f, axis = plt.subplots(1,2,figsize = (12,6))

axis[0].imshow(image, 'grey')
axis[0].set_title("Original Image")
axis[0].axis = 'off'

axis[1].imshow(lbp, 'grey')
axis[1].set_title("LBP")
axis[1].axis = 'off'

plt.figure(figsize=(8,6))
plt.bar(np.arange(len(lbp_hist)), lbp_hist, color='red')
plt.title("LBP")
plt.xlabel("LBP Prototype")
plt.ylabel("% of pixels")
plt.show()
