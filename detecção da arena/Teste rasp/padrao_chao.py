import cv2 as cv
import image
import time
cap = cv.VideoCapture("video.mp4")
success, frame = cap.read()
while success:
    start_time = time.time()
    success, frame = cap.read()
    cv.waitKey(1)
    src = cv.GaussianBlur(frame, (5, 5), cv.BORDER_DEFAULT)
    mask,maskw,maskb = image.detecta_arena(src)
    mask = image.filtra_erro_arena(maskw, maskb, 30, 3)
    frame = image.aplica_mascara(frame, mask)
    print("--- %s seconds ---" % (time.time() - start_time))
cap.release()
print("--- %s seconds ---" % (time.time() - start_time))
