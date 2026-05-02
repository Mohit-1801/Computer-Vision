import cv2
import numpy as np

img = np.zeros((600, 500, 3), np.uint8)

for i in range(255):
    img[:] = 0, 0, 0

    c1 = (i*2 % 256, 100, 255 - i*2 % 256)
    c2 = (255 - i*2 % 256, i*2 % 256, 100)
    c3 = (100, 255 - i*2 % 256, i*2 % 256)

    cv2.circle(img, (100 + i, 100), 5 + i // 2, c1, 2+i)
    cv2.circle(img, (250, 300), 40+i, c2, 3+i)
    cv2.circle(img, (400 - i, 450), 40 + i * 2, c3, 4+i)

    cv2.imshow("Mohit", img)
    cv2.waitKey(40)

cv2.waitKey(0)