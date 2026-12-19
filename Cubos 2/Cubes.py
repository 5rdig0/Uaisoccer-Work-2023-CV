import cv2 as cv
import numpy as np
import ColorFunctions as CF
capture = cv.VideoCapture("video3.mp4")
while True: 
        #Captura
        ret, frame = capture.read()
        crop = frame[230:720, 0:1280]
        rgb =  cv.GaussianBlur(crop, (5,5), cv.BORDER_DEFAULT)
        hsv = cv.cvtColor(rgb, cv.COLOR_BGR2HSV)

       #Applicando Máscaras
        mask_blue = CF.get_color_blue(rgb)
        mask_green = CF.get_color_green(hsv, 'hsv')
        mask_red = CF.get_color_red(hsv, 'hsv')
        mask_yellow = CF.get_color_yellow(hsv, 'hsv')

       #Adicionando as máscaras
        blue_green = cv.bitwise_or(mask_blue, mask_green)
        blue_green_red = cv.bitwise_or(blue_green, mask_red)
        blue_green_red_yellow = cv.bitwise_or(blue_green_red, mask_yellow)

       #Mostrando Imagens
        cv.imshow("Video", rgb)
        #cv.imshow("Blue Mask", mask_blue)        
        #cv.imshow("Green Mask", mask_green)
        #cv.imshow("Red Mask", mask_red)
        #cv.imshow("Yellow Mask", mask_yellow)
        cv.imshow("Result", blue_green_red_yellow)
        if cv.waitKey(1) == ord('q'):
            break
capture.release()       
cv.destroyAllWindows() 

 


       
       