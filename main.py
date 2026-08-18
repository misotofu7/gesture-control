import cv2
from camera.camera import Camera

# create connection to default camera
camera = Camera(0)

# while camera is running
while camera.is_opened():
    ret, frame = camera.read()

    # mirror the frame
    frame = cv2.flip(frame, 1)

    # if frame failed, stop
    if not ret:
        print("Failed to grab frame")
        break

    # show frame
    cv2.imshow("Gesture Control", frame)

    # if q (quit) key pressed, stop
    if cv2.waitKey(1) == ord('q'):
        break

# release camera and close all windows
camera.release()
cv2.destroyAllWindows()