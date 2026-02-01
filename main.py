import cv2
from facedetect import detect_box

camera = cv2.VideoCapture(0)

while True:
    ret, frame = camera.read()

    if ret is False:
        break

    faces = detect_box(frame)

    cv2.imshow('Wykrywanie twarzy', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()