import cv2
import numpy as np

img = np.zeros((900, 900, 3), np.uint8)

for i in range(300):
    img[:] = 0, 0, 0  # clear canvas each frame

    # Circle moving diagonally, filled, with smooth shade change
    cv2.circle(img, center=(100+i, 100+i), radius=10+i,
               color=(int(100 + 0.5*i) % 256, int(150 + 0.3*i) % 256, int(200 - 0.4*i) % 256),
               thickness=-1)

    # Circle moving horizontally, filled, with gradual color shift
    cv2.circle(img, center=(50+i*2, 400), radius=20+i//2,
               color=(int(50 + 0.2*i) % 256, int(200 - 0.5*i) % 256, int(150 + 0.4*i) % 256),
               thickness=-1)

    # Circle moving vertically, filled, with continuous shade change
    cv2.circle(img, center=(600, 50+i*2), radius=15+i//3,
               color=(int(200 - 0.3*i) % 256, int(50 + 0.5*i) % 256, int(100 + 0.2*i) % 256),
               thickness=-1)

    cv2.imshow("Smooth Growing Circles", img)
    if cv2.waitKey(40) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()
