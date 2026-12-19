import cv2 as cv
import numpy as np
import time
import json

def dletter(frame, dict):
    global con_d
    global con_d2
    global con_d3
    global detected_letters
    img = cv.cvtColor(frame,cv.COLOR_BGR2GRAY)
    img2 = img.copy()
    cntcolor = np.zeros_like(img)
    ret3,img = cv.threshold(img,0,170,cv.THRESH_BINARY_INV+cv.THRESH_OTSU)
    contours, ret = cv.findContours(img, cv.RETR_TREE, cv.CHAIN_APPROX_SIMPLE)
    detected_letters = []
    con_d = []
    con_d2 = []
    con_d3 = []
    for i, con in enumerate(contours):
        cntcolor = np.zeros_like(img)
        area, solidity, aspect_ratio, rectarea, cmean, match, hier, size = 0, 0, 0, 0, 0, [0,0,0], [0,0,0,0], 0
        area, hull = cv.contourArea(con), cv.convexHull(con)
        hull_area = cv.contourArea(hull)
        try: solidity = float(area)/hull_area
        except: solidity = 0
        x,y,w,h = cv.boundingRect(con)
        aspect_ratio, rectarea = float(h)/w, area/(h*w)
        M = cv.moments(con)
        try:cy = int(M['m01']/M['m00'])
        except: cy = 0
        try: size = area/(cy/7)
        except: size = 0
        class_i = ((((aspect_ratio > 3.5) and (area > 600)) or ((aspect_ratio > 7) and (area < 1000))) and 
                       ((solidity > 0.7) and (rectarea > 0.4)) and 
                       ((ret[0][i][2] == -1) and (ret[0][i][3] != -1)))
        class_d = ((((aspect_ratio < 1) and (area > 300)) or 
                       ((aspect_ratio > 0.7) and (area < 10000))) and 
                       (solidity > 0.85) and (rectarea > 0.7) and 
                       ((ret[0][i][2] != -1) and (ret[0][i][3] != -1)))
        class_h = ((((aspect_ratio < 1.3) and (aspect_ratio > 0.7) and (area < 8000)) or ((aspect_ratio > 3) and (area < 500))) and 
                       ((solidity < 0.85) and (solidity > 0.4)) and 
                       (rectarea > 0.3) and (rectarea < 0.8) and 
                       ((ret[0][i][2] == -1) or ((ret[0][i][3] == 0) and (ret[0][i][2] == 0)) or (ret[0][i][3] != -1)))
        class_b = ((((aspect_ratio < 1) and (area < 1000)) or 
                       ((aspect_ratio > 1) and (area < 10000))) and 
                       (solidity < 0.9) and (rectarea < 0.7) and 
                       (ret[0][i][2] != -1))
        class_a = (((aspect_ratio > 1) and (area > 1000) and (area < 20000)) or 
                       ((aspect_ratio > 4) and (area < 1000)) and 
                       (solidity > 0.8) and (rectarea > 0.6) and 
                       (ret[0][i][2] != -1))
        class_c = (((aspect_ratio < 1.2) and (area > 1000) and (area < 20000)) or 
                       ((aspect_ratio > 1.2) and (area < 1000)) and 
                       ((solidity < 0.7) and (solidity > 0.3)) and
                       ((rectarea < 0.7) and (rectarea > 0.3)) and 
                       (ret[0][i][2] == -1))
        class_e = False
        class_f = False
        class_g = False
        if ((class_a or class_b or class_c or class_d or class_e or class_f or class_g or class_h or class_i) and (size < 75)): 
            cv.drawContours(cntcolor, contours, i, 255, -1, hierarchy = ret, maxLevel = 1)
            cmean = cv.mean(img2, cntcolor)[0]
            hier = ret[0][i]
            #cv.imshow('mask', cntcolor)
            #cv.waitKey(0)
            #print(size)
            if cmean < 80:
                match = matchdict(con, dict)
                matched = (match[0] > 0.3) or (match[1] > 0.3) or (match[2] > 0.3)
                if matched or (aspect_ratio > 5): detected_letters.append([con, solidity, aspect_ratio, area, rectarea, cmean, match, hier, size])
        if ret[0][i][3] != -1: con_d.append([con, solidity, aspect_ratio, area, rectarea, cmean, match, hier, size])
        if ret[0][i][2] != -1: con_d2.append([con, solidity, aspect_ratio, area, rectarea, cmean, match, hier, size])
        if ret[0][i][2] == -1: con_d3.append([con, solidity, aspect_ratio, area, rectarea, cmean, match, hier, size])
    return(detected_letters)

def matchdict(con, dict):
    result1 = []
    result2 = []
    result3 = []
    for target in dict: 
        result1.append([1 - cv.matchShapes(con, np.asarray(target[0]), 1, 0)])
        result2.append([1 - cv.matchShapes(con, np.asarray(target[0]), 2, 0)])
        result3.append([1 - cv.matchShapes(con, np.asarray(target[0]), 3, 0)])
    max1 = np.max(result1)
    max2 = np.max(result2)
    max3 = np.max(result3)
    return(max1, max2, max3)

def loaddict(): 
    return(json.load(open('letterdict.json')))

def showfeaturesall(event,x,y,flags,param):
    global xs
    global ys
    global cnt
    xs, ys = x, y
    near = []
    for con in con_d: near.append(cv.pointPolygonTest(con[0],(x,y), True)) 
    where = np.argmax(near)
    cnt = con_d[where]

def showfeatures3(event,x,y,flags,param):
    global xs
    global ys
    global cnt
    xs, ys = x, y
    near = []
    for con in con_d3: near.append(cv.pointPolygonTest(con[0],(x,y), True)) 
    where = np.argmax(near)
    cnt = con_d3[where]


def showfeatures(event,x,y,flags,param):
    global xs
    global ys
    global cnt
    xs, ys = x, y
    near = []
    for con in con_d2: near.append(cv.pointPolygonTest(con[0],(x,y), True)) 
    where = np.argmax(near)
    cnt = con_d2[where]

def drawfeatures():
    global cnt
    cn, solidity, aspect_ratio, area, rectarea, cmean, mat, hier, size = cnt
    cv.drawContours(features,[cn],-1,(0,255,0),3)
    solidity = "solidity" + "  " + str('%.2f'%solidity)
    aspect_ratio = "aspect_ratio" + "  " + str('%.2f'%aspect_ratio)
    area = "area" + "  " + str('%.2f'%area) 
    rectarea = "rectarea" + "  " + str('%.2f'%rectarea)
    mat = "match" + "  " + str('%.2f'%mat[0]) + "  " + str('%.2f'%mat[1]) + "  " + str('%.2f'%mat[2])
    cmean = "cmean" + "  " + str('%.2f'%cmean)
    hier = "hier" + "  " + str(hier[0]) + "  " + str(hier[1]) + "  " + str(hier[2]) + "  " + str(hier[3])
    size = "size" + "  " + str('%.2f'%size)
    if xs < 700:
        cv.putText(features, size,(xs + 10, ys + 80), cv.FONT_HERSHEY_SIMPLEX, 0.6,(0,255,255),2,cv.LINE_AA)
        cv.putText(features, hier,(xs + 10, ys + 60), cv.FONT_HERSHEY_SIMPLEX, 0.6,(0,255,255),2,cv.LINE_AA)
        cv.putText(features, str(frame2[ys,xs]),(xs + 10, ys + 40), cv.FONT_HERSHEY_SIMPLEX, 0.6,(0,255,255),2,cv.LINE_AA)
        cv.putText(features, solidity,(xs + 10, ys + 20), cv.FONT_HERSHEY_SIMPLEX, 0.6,(0,255,255),2,cv.LINE_AA)
        cv.putText(features, aspect_ratio,(xs + 10, ys), cv.FONT_HERSHEY_SIMPLEX, 0.6,(0,255,255),2,cv.LINE_AA)
        cv.putText(features, area,(xs + 10, ys - 20), cv.FONT_HERSHEY_SIMPLEX, 0.6,(0,255,255),2,cv.LINE_AA)
        cv.putText(features, rectarea,(xs + 10, ys - 40), cv.FONT_HERSHEY_SIMPLEX, 0.6,(0,255,255),2,cv.LINE_AA)
        cv.putText(features, mat,(xs + 10, ys - 60), cv.FONT_HERSHEY_SIMPLEX, 0.6,(0,255,255),2,cv.LINE_AA)
        cv.putText(features, cmean,(xs + 10, ys - 80), cv.FONT_HERSHEY_SIMPLEX, 0.6,(0,255,255),2,cv.LINE_AA)
    else:
        cv.putText(features, size,(xs - 600, ys + 80), cv.FONT_HERSHEY_SIMPLEX, 0.6,(0,255,255),2,cv.LINE_AA)
        cv.putText(features, hier,(xs - 600, ys + 60), cv.FONT_HERSHEY_SIMPLEX, 0.6,(0,255,255),2,cv.LINE_AA)
        cv.putText(features, str(frame2[ys,xs]),(xs - 600, ys + 40), cv.FONT_HERSHEY_SIMPLEX, 0.6,(0,255,255),2,cv.LINE_AA)
        cv.putText(features, solidity,(xs - 600, ys + 20), cv.FONT_HERSHEY_SIMPLEX, 0.6,(0,255,255),2,cv.LINE_AA)
        cv.putText(features, aspect_ratio,(xs - 600, ys), cv.FONT_HERSHEY_SIMPLEX, 0.6,(0,255,255),2,cv.LINE_AA)
        cv.putText(features, area,(xs - 600, ys - 20), cv.FONT_HERSHEY_SIMPLEX, 0.6,(0,255,255),2,cv.LINE_AA)
        cv.putText(features, rectarea,(xs - 600, ys - 40), cv.FONT_HERSHEY_SIMPLEX, 0.6,(0,255,255),2,cv.LINE_AA)
        cv.putText(features, mat,(xs - 600, ys - 60), cv.FONT_HERSHEY_SIMPLEX, 0.6,(0,255,255),2,cv.LINE_AA)
        cv.putText(features, cmean,(xs - 600, ys - 80), cv.FONT_HERSHEY_SIMPLEX, 0.6,(0,255,255),2,cv.LINE_AA)

xs, ys, cnt = 0, 0, []
con_d = []
cap = cv.VideoCapture("video2.mp4")
dict = loaddict()
cv.namedWindow('mask')
cv.setMouseCallback('mask',showfeaturesall)
cv.namedWindow('mask2')
cv.setMouseCallback('mask2',showfeatures)
cv.namedWindow('mask3')
cv.setMouseCallback('mask3',showfeatures3)
cont = 0
jump = 3
while True:
    try:
        while True:
            #cap = cv.VideoCapture(0)
            key = cv.waitKey(1)
            if key == ord('q'): break
            if key == ord('a'): 
                while True:
                    features = frame2.copy()
                    drawfeatures()
                    cv.imshow('mask', features)
                    key = cv.waitKey(1)
                    if key == ord('q'): break
            if key == ord('d'): 
                while True:
                    features = frame2.copy()
                    drawfeatures()
                    cv.imshow('mask2', features)
                    key = cv.waitKey(1)
                    if key == ord('q'): break
            if key == ord('s'): 
                while True:
                    features = frame2.copy()
                    drawfeatures()
                    cv.imshow('mask3', features)
                    key = cv.waitKey(1)
                    if key == ord('q'): break
            success, frame = cap.read()
            if cont == jump:
                cont = 0        
                frame2 = frame.copy()
                start = time.time()
                cons = dletter(frame, dict)
                for con in cons: 
                    con = con[0]
                    cv.drawContours(frame,[con],-1,(0,255,0),3)
                cv.imshow('mask', frame)
                print(time.time() - start)
            cont+=1
        cap.release()
        cv.destroyAllWindows()
    except:
        cap = cv.VideoCapture("video2.mp4")

