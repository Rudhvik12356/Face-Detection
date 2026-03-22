import cv2, sys, numpy, os

haarfile = "C:/Users/HP EliteBook/Desktop/JetLearn/VSC Jetalearn Game Developer/openCV/PY/face.xml"
dataSets = "C:/Users/HP EliteBook/Desktop/JetLearn/VSC Jetalearn Game Developer/openCV/PY/DataSets"
subData = "Rudhvik"

path = os.path.join(dataSets, subData)
if not os.path.isdir(path):
    os.mkdir(path)
 
width, height = 130, 100
faceCascade = cv2.CascadeClassifier(haarfile)     

video = cv2.VideoCapture(1)
count = 1

while count < 13:
    ret, frame = video.read()
    grayFrame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = faceCascade.detectMultiScale(grayFrame, 1.3, 4)
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)