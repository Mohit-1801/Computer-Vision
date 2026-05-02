import cv2
import numpy as np
cap = cv2.VideoCapture(0)
while(True):
    success, img = cap.read()
    img2=cv2.cvtColor(img, cv2.COLOR_BGRA2GRAY)
    cv2.imshow('img', img)
    cv2.imshow('grayscaled', img2)

    if cv2.waitKey(1) & 0xFF == ord('b'):
        break