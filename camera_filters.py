import cv2
import numpy as np
cap=cv2.VideoCapture(0)
while True:
    success,img=cap.read()
    img2=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    img3=cv2.Canny(img2,50,100)
    img4=cv2.GaussianBlur(img2,(3,3),9)
    cv2.imshow('camera',img)
    cv2.imshow('camera 2',img2)
    cv2.imshow('camera 3',img3)
    cv2.imshow('camera 4',img4)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break