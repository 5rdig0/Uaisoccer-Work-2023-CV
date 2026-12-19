import numpy as np
import cv2 as cv
import time as t

cap = cv.VideoCapture(0)


size = 3
k = np.array([[3, 1, 1, 0, 0],
              [1, 1, 0, 0, 0],
              [1, 0, 0, 0,-1],
              [0, 0, 0,-1,-1],
              [0, 0,-1,-1,-3]])
k2 = np.array([[0, 0, 1, 1, 3],
              [0, 0, 0, 1, 1],
              [1, 0, 0, 0, 1],
              [1, 1, 0, 0, 0],
              [3, 1, 1, 0, 0]])

while True:
    success, frame = cap.read()
    start = t.time()
    sobelx64f = cv.Sobel(frame,cv.CV_64F,1,0,ksize=size)
    abs_sobelx64f = np.absolute(sobelx64f)
    sobel_8ux = np.uint8(abs_sobelx64f)
    sobelx = cv.cvtColor(sobel_8ux,cv.COLOR_BGR2GRAY)

    sobely64f = cv.Sobel(frame,cv.CV_64F,0,1,ksize=size)
    abs_sobely64f = np.absolute(sobely64f)
    sobel_8uy = np.uint8(abs_sobely64f)
    sobely = cv.cvtColor(sobel_8uy,cv.COLOR_BGR2GRAY)


    direct =  cv.filter2D(frame, cv.CV_64F, k)
    direct = np.absolute(direct)
    direct = np.uint8(direct)
    direct = cv.cvtColor(direct,cv.COLOR_BGR2GRAY)

    direct2 =  cv.filter2D(frame, cv.CV_64F, k2)
    direct2 = np.absolute(direct2)
    direct2 = np.uint8(direct2)
    direct2 = cv.cvtColor(direct2,cv.COLOR_BGR2GRAY)

    direct = cv.bitwise_and(direct2, direct)

    sobel = cv.bitwise_or(sobelx, sobely)

    result = cv.bitwise_and(direct, cv.bitwise_not(sobel))

    ret,result = cv.threshold(result,50,200,cv.THRESH_BINARY)
    print( t.time() - start)
    cv.imshow("mask", result)

    if cv.waitKey(1) & 0xFF == ord('q') or 0xFF == 27:
        break
cap.release()
cv.destroyAllWindows()