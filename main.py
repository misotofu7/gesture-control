import cv2

# create connection to default camera
camera = cv2.VideoCapture(0)

# while camera is running
while camera.isOpened():
    # frame image is NumPy-style (OpenCV uses BGR, not RGB)
    # get the frame
    ret, frame = camera.read()

    # if frame failed, stop
    if not ret:
        print("Failed to grab frame")
        break

    # show frame
    cv2.imshow("Camera", frame)

    # if q (quit) key pressed, stop
    if cv2.waitKey(1) == ord('q'):
        break

# release camera and close all windows
camera.release()
cv2.destroyAllWindows()