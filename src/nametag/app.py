import cv2

CAMERA = cv2.VideoCapture(0)
framewidth = int(CAMERA.get(cv2.CAP_PROP_FRAME_WIDTH))
framehight = int(CAMERA.get(cv2.CAP_PROP_FRAME_HEIGHT))

fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('out.mp4', fourcc, 20.0, (framewidth, framehight))

while True:
    ret, frame = CAMERA.read()

    out.write(frame)

    cv2.imshow('Camera', frame)

    if cv2.waitKey(1) == ord('q'):
        break
CAMERA.release()
out.release()
cv2.destroyAllWindows()
