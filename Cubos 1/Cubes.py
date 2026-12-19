import cv2 as cv
import numpy as np
import ColorFunctions as CF
capture = cv.VideoCapture("video4.mp4")
while True: 
        #Captura
        ret, frame = capture.read()
        crop = frame[230:720, 0:1280]
        rgb =  cv.GaussianBlur(crop, (5,5), cv.BORDER_DEFAULT)
        hsv = cv.cvtColor(rgb, cv.COLOR_BGR2HSV)
        #Mascara
        mask = CF.get_all_colors(rgb,hsv,('rgb', 'hsv', 'hsv', 'hsv'))

       #Mostrando Imagens
        cv.imshow("Video", rgb)
        #cv.imshow("Blue Mask", mask_blue)        
        #cv.imshow("Green Mask", mask_green)
        #cv.imshow("Red Mask", mask_red)
        #cv.imshow("Yellow Mask", mask_yellow)
        cv.imshow("Result", mask)


        if cv.waitKey(1) == ord('q'):
            break
capture.release()       
cv.destroyAllWindows() 

 


       
       