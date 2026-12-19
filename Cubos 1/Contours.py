import cv2 as cv
import numpy as np
import ColorFunctions as cf
capture = cv.VideoCapture("video4.mp4")
while True:
    #Captura 
    ret, frame = capture.read()
    crop = frame[230:720, 0:1280]
    rgb =  cv.GaussianBlur(crop, (5,5), cv.BORDER_DEFAULT)
    hsv = cv.cvtColor(rgb, cv.COLOR_BGR2HSV)
    #Mascaras
    mask_blue = cf.get_color_blue(rgb)
    mask_green = cf.get_color_green(hsv, 'hsv')
    mask_red = cf.get_color_red(hsv, 'hsv')
    mask_yellow = cf.get_color_yellow(hsv, 'hsv')
    #Contorno de cada mascara
    contour_blue, _ = cv.findContours(mask_blue, cv.RETR_LIST, cv.CHAIN_APPROX_NONE)
    contour_green, _ = cv.findContours(mask_green, cv.RETR_LIST, cv.CHAIN_APPROX_NONE)
    contour_red, _ = cv.findContours(mask_red, cv.RETR_LIST, cv.CHAIN_APPROX_NONE)
    contour_yellow, _ = cv.findContours(mask_yellow, cv.RETR_LIST, cv.CHAIN_APPROX_NONE)
    #Desenhando o contorno de cada mascara
    for cont in contour_blue:   
        x, y, w, h = cv.boundingRect(cont)
        cv.rectangle(crop, (x, y), (x + w, y + h), (0, 255, 0))
        cv.putText(crop, 'Blue', (x,y -15), cv.FONT_HERSHEY_TRIPLEX, 1.5, (255, 0, 0), 2)

    for cont in contour_green:   
        x1, y1, w1, h1 = cv.boundingRect(cont)
        cv.rectangle(crop, (x1, y1), (x1 + w1, y1 + h1), (0, 255, 0))
        cv.putText(crop, 'Green', (x1,y1 -15), cv.FONT_HERSHEY_TRIPLEX, 1.5, (0, 255, 0), 2)
   
    for cont in contour_red:
        x2, y2, w2, h2 = cv.boundingRect(cont)
        cv.rectangle(crop, (x2, y2), (x2 + w2, y2 + h2), (0, 255, 0))       
        cv.putText(crop, 'Red', (x2,y2 -15), cv.FONT_HERSHEY_TRIPLEX, 1.5, (0, 0, 255), 2)
    
    for cont in contour_yellow:
        x3, y3, w3, h3 = cv.boundingRect(cont)
        cv.rectangle(crop, (x3, y3), (x3 + w3, y3 + h3), (0, 255, 0))   
        cv.putText(crop, 'Yellow', (x3,y3 -15), cv.FONT_HERSHEY_TRIPLEX, 1.5, (0, 234, 255), 2)
#Mostrando
    cv.imshow("Recorte", crop)
    cv.imshow("Blue", mask_blue)
    if cv.waitKey(1) == ord('q'):
        break
        