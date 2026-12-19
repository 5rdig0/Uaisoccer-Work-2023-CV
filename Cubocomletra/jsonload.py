import cv2 as cv
import numpy as np
import json

img= cv.imread("Capturar.PNG")
img = cv.cvtColor(img,cv.COLOR_BGR2GRAY)
ret3,img = cv.threshold(img,0,255,cv.THRESH_BINARY_INV)
contours, ret = cv.findContours(img, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
cv.drawContours(img,contours,-1,(0,0,0),cv.FILLED)
dict = json.load(open('letterdict.json'))
targets = ["I", "H", "F", "E", "G", "D", "B", "A", "C"]
results = []
for ii, con in enumerate(contours):
    cv.drawContours(img,[con],-1,(255,255,255),cv.FILLED)
    print(targets[ii])
    result = []
    for i, target in enumerate(dict):
        target = np.asarray(target[0])
        print(1 - cv.matchShapes(con, target, 1, 0),targets[i])
        result.append([1 - cv.matchShapes(con, target, 1, 0)])
    max = np.max(result)
    results.append(max)
    print(max)
    cv.imshow("Letter", img)
    cv.waitKey(0)
cv.destroyAllWindows()

