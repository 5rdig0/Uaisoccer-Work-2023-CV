import cv2 as cv
import numpy as np


def pegahull(mask):
    (contours, _) = cv.findContours(mask, cv.RETR_LIST, cv.CHAIN_APPROX_NONE)
    points = [pt[0] for ctr in contours for pt in ctr]
    points = np.array(points).reshape((-1,1,2)).astype(np.int32)
    hull = cv.convexHull(points)
    return(hull)

def detecta_arena(image):
    maskw = cv.inRange(image, (100, 0, 100), (255, 255, 255))#branco
    maskg = cv.inRange(image, (0, 45, 0), (70, 255, 40)) #verde
    maskb = cv.inRange(image, (130, 0, 0), (255, 255, 90)) #azul
    masky = cv.inRange(image, (0, 0, 135), (90, 255, 255)) #amarelo
    maskr = cv.inRange(image, (0, 0, 80), (255, 45, 255)) #vermelho
    maskp = cv.inRange(image, (0, 0, 0), (128, 128, 128)) #preto
    maskout1 = cv.inRange(image, (0, 75, 95), (80, 103, 120)) #fora1
    maskout2 = cv.inRange(image, (60, 0, 100), (90, 110, 255)) #fora2
    maskout3 = cv.inRange(image, (55, 0, 100), (90, 115, 255)) #fora3
    maskout4 = cv.inRange(image, (50, 65, 93), (80, 105, 255)) #fora4
    result1 = cv.bitwise_or(maskw, maskg)
    result2 = cv.bitwise_or(result1, maskb)
    result3 = cv.bitwise_or(result2, masky)
    result4 = cv.bitwise_or(result3, maskr)
    result5 = cv.bitwise_and(result4, cv.bitwise_not(maskout1))
    result6 = cv.bitwise_and(result5, cv.bitwise_not(maskout2))
    result7 = cv.bitwise_and(result6, cv.bitwise_not(maskout3))
    result8 = cv.bitwise_and(result7, cv.bitwise_not(maskout4))
    result9 = cv.bitwise_or(result8, maskp)
    return(result9, result8, maskp)

def filtra_erro_arena(maskw, maskb, dist, picota):
    image = aplica_filtro_dist(maskw, maskb, picota, dist)
    image = cv.erode(image, cv.getStructuringElement(cv.MORPH_ELLIPSE, (30, 30)))
    image = cv.dilate(image, cv.getStructuringElement(cv.MORPH_ELLIPSE, (30, 30)))
    contours, h = cv.findContours(image, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
    maior, contorno_maior = 0, 0
    for i, con in enumerate(contours):
        area = cv.contourArea(con)
        if area > maior:
            maior = area
            contorno_maior = i
    image = np.zeros_like(image)
    cv.drawContours(image, contours, contorno_maior, (255,255,255), cv.FILLED)
    return(image)

def aplica_filtro_dist(maskw, maskb, picotadas, dist):
    picota = int(719/picotadas)
    cima, baixo, tamanho = 0, picota, dist
    mask = np.zeros_like(maskw)
    for picote in range(picotadas):
        cortew, corteb = maskw[cima:baixo,0:1279], maskb[cima:baixo,0:1279]
        cortew = cv.dilate(cortew, cv.getStructuringElement(cv.MORPH_RECT, (tamanho, tamanho)))
        cortew = cv.erode(cortew, cv.getStructuringElement(cv.MORPH_RECT, (tamanho-int(tamanho/4), tamanho-int(tamanho/4))))
        corteb = cv.bitwise_and(cortew,corteb)
        maskwb = cv.bitwise_or(cortew,corteb)
        mask[cima:baixo,0:1279] = maskwb
        cima += picota
        baixo += picota
        tamanho += dist
    return(mask)

def aplica_mascara(image, mask):
    contours, h = cv.findContours(mask, cv.RETR_TREE, cv.CHAIN_APPROX_SIMPLE)
    M = cv.moments(contours[0])
    x = int(M['m10']/M['m00'])
    y = int(M['m01']/M['m00'])
    mask = cv.cvtColor(mask,cv.COLOR_GRAY2BGR)
    cv.drawContours(mask, contours, -1, (0,255,0), cv.FILLED)
    image = cv.addWeighted(image,1,mask,0.5,0)
    cv.putText(image, "Arena",(x,y),cv.FONT_HERSHEY_SIMPLEX,1,(255,0,0))
    return(image)