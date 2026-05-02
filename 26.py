import cv2
import numpy as np

img = np.zeros((500, 500, 3), np.uint8)

for i in range(200):
    img[:] = 0, 0, 0
    cv2.circle(img, (50 + i, 100),  50+i, (255-i, 0, 0), 2+i)
    cv2.circle(img, (250, 0+i), 255-i  , (0, 255-i, 0), 3+i)
    cv2.circle(img, (100 - i, 450-i),  2+i, (0, 0, 255-i), 4+i, )

    cv2.imshow("Mohit", img)
    cv2.waitKey(40)

cv2.waitKey(0)