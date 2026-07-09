import cv2
import numpy as np

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

def blur_background(frame):

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5
    )

    blurred = cv2.GaussianBlur(frame,(35,35),0)

    for (x,y,w,h) in faces:
        blurred[y:y+h, x:x+w] = frame[y:y+h, x:x+w]

    return blurred