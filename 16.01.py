import cv2
import numpy as np


img = np.zeros((1000, 1000, 3), np.uint8)

img[:] = (0, 105, 75)

cv2.circle(img, (500, 300), 60, (255, 255, 0), 4)
cv2.circle(img, (800, 800), 60, (255, 20, 0), 4)
cv2.circle(img, (300, 700), 60, (80, 255, 0), 4)

cv2.imshow('show', img)
cv2.waitKey(0)