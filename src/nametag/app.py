import cv2

CAMERA = cv2.VideoCapture(0)
framewidth = int(CAMERA.get(cv2.CAP_PROP_FRAME_WIDTH))
framehight = int(CAMERA.get(cv2.CAP_PROP_FRAME_HEIGHT))

fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('out.mp4', fourcc, 20.0, (framewidth, framehight))

bild = cv2.imread("Alessio.png")

gesicht = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

hight, width = bild.shape[:2]
bildw = 150
bildh= round(hight * bildw / width)
bild = cv2.resize(bild, (bildw, bildh))

while True:
    ret, frame = CAMERA.read()
    if ret == False:
            break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = gesicht.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

    for x,y,w,h in faces:
        bildh, bildw = bild.shape[:2]
        links = x + (w-bildw) // 2
        oben = y-bildh - 15
        if ( links >= 0 and oben >= 0 and links + bildw <= frame.shape[1]):
            frame[oben:oben + bildh, links:links+bildw] = bild


    out.write(frame)

    cv2.imshow('Camera', frame)

    if cv2.waitKey(1) == ord('q'):
        break
CAMERA.release()
out.release()
cv2.destroyAllWindows()
