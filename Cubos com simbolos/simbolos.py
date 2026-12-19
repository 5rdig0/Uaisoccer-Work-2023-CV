import numpy as np
import cv2 as cv

def aruco_display(frame, type, arucoParams):
    all_corners, all_ids, typed = [], [], []
    detector = cv.aruco.ArucoDetector(dictionary = cv.aruco.getPredefinedDictionary(cv.aruco.DICT_4X4_50))
    corners, ids, rejected = detector.detectMarkers(frame)
    if len(corners) > 0:
        ids = ids.flatten()
        for (markerCorner, markerID) in zip(corners, ids):
            corners = markerCorner.reshape((4, 2))
            all_corners.append(corners), all_ids.append(markerID), typed.append(type)
    for i, corner in enumerate(all_corners):
        id = all_ids[i]
        frame = draw_aruco(corner, id, frame)
    return frame

def draw_aruco(corner, id, frame):
    (topLeft, topRight, bottomRight, bottomLeft) = corner
    topRight = (int(topRight[0]), int(topRight[1]))
    bottomRight = (int(bottomRight[0]), int(bottomRight[1]))
    bottomLeft = (int(bottomLeft[0]), int(bottomLeft[1]))
    topLeft = (int(topLeft[0]), int(topLeft[1]))
    cv.line(frame, topLeft, topRight, (0, 255, 0), 2)
    cv.line(frame, topRight, bottomRight, (0, 255, 0), 2)
    cv.line(frame, bottomRight, bottomLeft, (0, 255, 0), 2)
    cv.line(frame, bottomLeft, topLeft, (0, 255, 0), 2)
    cX = int((topLeft[0] + bottomRight[0]) / 2.0)
    cY = int((topLeft[1] + bottomRight[1]) / 2.0)
    cv.circle(frame, (cX, cY), 4, (0, 0, 255), -1)
    cv.putText(frame, str(id), (topLeft[0], topLeft[1] - 15), cv.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
    return frame

arucoParams = cv.aruco.DetectorParameters()
cap = cv.VideoCapture(0)
#frame_width = int(cap.get(3))
#frame_height = int(cap.get(4))
#size = (frame_width, frame_height)
#result = cv.VideoWriter('saida_aruco.mp4', 0x7634706d, 20, size)
while True:
    success, frame = cap.read()
    #frame = np.hstack((frame, frame1))
    detected_markers = aruco_display(frame, type, arucoParams)
    cv.imshow("Video", detected_markers)
    #result.write(frame)
    key = cv.waitKey(1) & 0xFF
    if key == ord("q"):
        break

cv.destroyAllWindows()
cap.release()