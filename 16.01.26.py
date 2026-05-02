import cv2
import numpy as npb
cap = cv2.VideoCapture(0)
while(True):
    success, img = cap.read()
    img2=cv2.cvtColor(img, cv2.COLOR_BGRA2GRAY)

    img3=cv2.Canny(img2,50,150)
    img4 =cv2.GaussianBlur(img2,(13,13),0)
    cv2.imshow('img', img)
    img6 = cv2.GaussianBlur(img2, (5, 5), 5)
    img7= cv2.GaussianBlur(img2, (17, 17), 0)
    img8 = cv2.GaussianBlur(img2, (13, 13), 0)
    cv2.imshow('img6', img6)
    cv2.imshow('img8', img8)
    cv2.imshow('img7', img7)


    cv2.imshow('canny', img3)
    #cv2.imshow('grayscaled', img2)
    cv2.imshow('gaussianblur', img4)


    if cv2.waitKey(1) & 0xFF == ord('b'):
        break
