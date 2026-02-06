
from keras_facenet import FaceNet
import tensorflow as tf
import cv2
import numpy as np
from mtcnn import MTCNN
dataset = []
embedder = FaceNet()
detector = MTCNN()
video = cv2.VideoCapture(0)
t = 
ret = True
while True:
    ret, frame = video.read()
    # cv2.imshow(frame)
    
    allparts = detector.detect_faces(frame)
    x, y , w ,h  = allparts["box"]
    frame = frame[y:y+h, x:x+w]
    embeddings = embedder.embeddings(frame)

    def newuser():
        embeddings.append(dataset)


    def recognize():
        for newembeddings in dataset:
           if newembeddings - embeddings > t





    # if cv2.waitkey(40) & 0xFF == ord("q"):
    #     break
