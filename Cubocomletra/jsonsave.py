import cv2 as cv
import numpy as np
import json

img= cv.imread("Capturar.PNG")
img = cv.cvtColor(img,cv.COLOR_BGR2GRAY)
shape = np.shape(img)
divx = int(shape[0]/3)
divy = int(shape[1]/3)
a = img[0 : divx, 0 : divy]
b = img[divx : 2*divx, 0 : divy]
c = img[2*divx : shape[0], 0 : divy]
d = img[0 : divx, 0 : divy]
e = img[divx : 2*divx, 0 : divy]
f = img[2*divx : shape[0], 0 : divy]
g = img[0 : divx, 0 : divy]
h = img[divx : 2*divx, 0 : divy]
i = img[2*divx : shape[0], 0 : divy]
pts1 = np.float32([[0,0],[368,52],[28,387],[389,390]])
pts2 = np.float32([[0,0],[300,0],[0,300],[300,300]])
M = cv.getPerspectiveTransform(pts1,pts2)
dst = cv.warpPerspective(img,M,(300,300))


ret3,img = cv.threshold(img,0,255,cv.THRESH_BINARY_INV)
contours, ret = cv.findContours(img, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_NONE)


#letters = []
#for con in contours: letters.append([con.tolist()])
#json_object = json.dumps(letters)
#with open("letterdict.json", "w") as outfile: outfile.write(json_object)
cv.destroyAllWindows()

