import cv2

CAMERA = cv2.VideoCapture(0)
framewidth = int(CAMERA.get(cv2.CAP_PROP_FRAME_WIDTH))
framehight = int(CAMERA.get(cv2.CAP_PROP_FRAME_HEIGHT))

fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('out.mp4', fourcc, 20.0, (framewidth, framehight))

gesicht = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
text = "Hallo"
while True:
    ret, frame = CAMERA.read()
    if ret == False:
            break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = gesicht.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

    for x,y,w,h in faces:
        cv2.putText(frame,text, (x, max(y- 15,30)), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)


    out.write(frame)
    cv2.FaceDetectorYN()

    cv2.imshow('Camera', frame)

    if cv2.waitKey(1) == ord('q'):
        break
CAMERA.release()
out.release()
cv2.destroyAllWindows()
