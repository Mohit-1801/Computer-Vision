import cv2
import numpy as np
img = np.zeros( (600,900,3), np.uint8)

for i in range (100):
    img[:] = 0, 0, 0
    cv2.circle(img, center=(450+i, 450), radius=2+i, color=(150+i, 255+i, 0+i), thickness=5)
    cv2.circle(img, center=(50+i, 250), radius=8+i, color=(0+i, 255+i, 0+i), thickness=5)
    cv2.circle(img, center=(250 + i, 100), radius=15 + i, color=(150 + i, 0 + i, 0 + i), thickness=9 )
    cv2.waitKey(40)
cv2.imshow("Mohit", img)
cv2.waitKey(0)


