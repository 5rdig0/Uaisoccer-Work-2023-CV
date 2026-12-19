import cv2 as cv
import numpy as np

# Função callback do mouse
def draw_circle(event,x,y,flags,param):
    # event, x, y, flags e param são parâmetros obrigatórios
    #-------------------------------------------------------
    # checa se o evento é igual ao clique esquerdo do mouse
    if event == cv.EVENT_LBUTTONDOWN:
        cv.circle(img,(x,y),25,(255,0,0),-1)

img = np.zeros((512,512,3))
cv.namedWindow('image')
cv.setMouseCallback('image',draw_circle)

# exibe a imagem
while(1):
    cv.imshow('image',img)
    if (cv.waitKey(20) & 0xFF) == ord('q'):
        break
cv.destroyAllWindows()



