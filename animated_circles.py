import cv2
import numpy as np

img = np.zeros((500, 500, 3), np.uint8)

for i in range(1, 50):

    img[:] = (0, 105, 75)

    thickness = i % 50 + 1

    cv2.circle(img, (500+i, 300-i), 60, (255, 255, 0), thickness)
    cv2.circle(img, (250-i, 300), 60, (255, 20, 0), thickness)
    cv2.circle(img, (300+i, 100+i), 60, (80, 255, 0), thickness)

    cv2.imshow("show", img)

    if cv2.waitKey(50) & 0xFF == ord('q'):
        break