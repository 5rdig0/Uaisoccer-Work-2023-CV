import cv2 as cv
import numpy as np
# video é o argumento que recebe a entrada, color_model escolhe entre 'rgb' e 'hsv' e o filter é booleana se quer os filtro erode e dilate ou não
# na função get_all_colors os parâmetros são as imagens rgb e hsv e strings correspondentes ao modelo usado naquela cor específica 
# na ordem azul,verde,vermelho,amarelo
def get_color_blue(video,color_model='rgb', filter=True):
    if color_model == 'rgb':
        lower_bound_blue = np.array([50, 20, 0])
        upper_bound_blue = np.array([130, 45, 40])
    elif color_model == 'hsv':
        upper_bound_blue = np.array([140, 220, 240])
        lower_bound_blue = np.array([100, 80, 20])     
    if filter == True:
        mask_blue = cv.inRange(video, lower_bound_blue, upper_bound_blue)   
        mask_blue = cv.erode(mask_blue, cv.getStructuringElement(cv.MORPH_RECT, (5, 5)), iterations = 2)
        mask_blue = cv.dilate(mask_blue, cv.getStructuringElement(cv.MORPH_RECT, (7, 7)), iterations = 3)
    else:
         mask_blue = cv.inRange(video, lower_bound_blue, upper_bound_blue)
    return(mask_blue)

def get_color_green(video, color_model='rgb', filter=True):
    if color_model == 'rgb':
        lower_bound_green = np.array([0, 0, 0]) # valores placeholders, não utilizei rgb para verde
        upper_bound_green = np.array([255, 255, 255])
    elif color_model == 'hsv':
        lower_bound_green = np.array([40, 52, 72])
        upper_bound_green = np.array([105, 255, 255]) 
    if filter == True:
        mask_green = cv.inRange(video, lower_bound_green, upper_bound_green)   
        mask_green = cv.erode(mask_green, cv.getStructuringElement(cv.MORPH_RECT, (7, 7)), iterations = 2)
        mask_green = cv.dilate(mask_green, cv.getStructuringElement(cv.MORPH_RECT, (7, 7)), iterations = 3)
    else:
         mask_green = cv.inRange(video, lower_bound_green, upper_bound_green)
    return(mask_green)

def get_color_red(video, color_model='rgb', filter=True):
    if color_model == 'rgb':
        lower_bound_red = np.array([0, 0, 0])# valores placeholders, não utilizei rgb para vermelho
        upper_bound_red = np.array([255, 255, 255])
    elif color_model == 'hsv':
        lower_bound_red = np.array([136, 87, 111])
        upper_bound_red = np.array([180, 255, 255])
    if filter == True:
        mask_red = cv.inRange(video, lower_bound_red, upper_bound_red)   
        mask_red = cv.erode(mask_red, cv.getStructuringElement(cv.MORPH_RECT, (5, 5)), iterations = 2)
        mask_red = cv.dilate(mask_red, cv.getStructuringElement(cv.MORPH_RECT, (7, 7)), iterations = 3)
    else:
         mask_red = cv.inRange(video, lower_bound_red, upper_bound_red)
    return(mask_red)

def get_color_yellow(video, color_model='rgb', filter=True):
    if color_model == 'rgb':
        lower_bound_yellow = np.array([0, 0, 0])# valores placeholders, não utilizei rgb para amarelo
        upper_bound_yellow = np.array([255, 255, 255])
    elif color_model == 'hsv':
        lower_bound_yellow = np.array([21, 100, 100])
        upper_bound_yellow = np.array([30, 255, 255]) 
    if filter == True:
        mask_yellow = cv.inRange(video, lower_bound_yellow, upper_bound_yellow)   
        mask_yellow = cv.erode(mask_yellow, cv.getStructuringElement(cv.MORPH_RECT, (15, 15)), iterations = 2)
        mask_yellow = cv.dilate(mask_yellow, cv.getStructuringElement(cv.MORPH_RECT, (15, 15)), iterations = 3)
    else:
         mask_yellow = cv.inRange(video, lower_bound_yellow, upper_bound_yellow)
    return(mask_yellow)

def get_all_colors(rgb, hsv, color_model = ('rgb', 'hsv', 'hsv', 'hsv'), filter = True):
    #Applicando Máscaras
    if color_model[0] == 'hsv':
        mask_blue = get_color_blue(hsv, color_model[0], filter)
    else:
        mask_blue = get_color_blue(rgb, color_model[0], filter)
    if color_model[1] == 'rgb':
        mask_green = get_color_green(rgb, color_model[1],filter)
    else:
        mask_green = get_color_green(hsv, color_model[1],filter)    
    if color_model[2] == 'rgb':
         mask_red = get_color_red(rgb, color_model[2], filter)
    else:    
        mask_red = get_color_red(hsv, color_model[2], filter)
    if color_model[3] == 'rgb':  
        mask_yellow = get_color_yellow(rgb, color_model[3], filter)  
    else:
        mask_yellow = get_color_yellow(hsv, color_model[3], filter)    
       #Adicionando as máscaras
        blue_green = cv.bitwise_or(mask_blue, mask_green)
        blue_green_red = cv.bitwise_or(blue_green, mask_red)
        blue_green_red_yellow = cv.bitwise_or(blue_green_red, mask_yellow)
        return blue_green_red_yellow
