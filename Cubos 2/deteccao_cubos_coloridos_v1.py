import cv2 as cv
import numpy as np

ESC_KEY = 27

cap = cv.VideoCapture("video4.mp4")

while True:
    success, frame = cap.read()
    recorte = frame
    cv.imshow("Video", recorte)
    src = cv.bilateralFilter(recorte, 5, 75, 75)
    cubo_amarelo = cv.inRange(src, (0, 100, 140), (100, 255, 255))
    cubo_azul = cv.inRange(src, (100, 0, 0), (255, 110, 110))
    cubo_verde = cv.inRange(src, (0, 40, 0), (60, 255, 60))
    cubo_verde2 = cv.inRange(src, (80, 150, 80), (150, 255, 150))
    cubo_vermelho = cv.inRange(src, (0, 0, 45), (80, 70, 255))
    result1 = cv.bitwise_or(cubo_amarelo, cubo_azul)
    result2 = cv.bitwise_or(result1, cubo_verde)
    result3 = cv.bitwise_or(result2, cubo_verde2)
    saida = cv.bitwise_or(result3, cubo_vermelho)
    size = 5
    saida = cv.erode(saida, cv.getStructuringElement(cv.MORPH_RECT, (size, size)))
    saida = cv.dilate(saida, cv.getStructuringElement(cv.MORPH_RECT, (size, size)))
    contours, ret = cv.findContours(saida, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)

    for con in contours:
        size = cv.contourArea(con)
        x,y,w,h = cv.boundingRect(con)
        aspect_ratio = float(h)/w
        if (size < 1500) or (aspect_ratio < 0.6): cv.drawContours(saida,[con],-1,(0,0,0),cv.FILLED)
        else: cv.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
    # Create a Window
    maskWindow = "Mask"
    cv.namedWindow(maskWindow, cv.WINDOW_AUTOSIZE)
    cv.imshow(maskWindow, frame)

    if cv.waitKey(1) & 0xFF == ord('q') or 0xFF == ESC_KEY:
        break

cap.release()
cv.destroyAllWindows()
