import cv2
import time

from camera.camera import Camera
from tracking.hand_tracker import HandTracker
from tracking.hand_renderer import draw_hand_landmarks

# create connection to default camera
camera = Camera(0)

tracker = HandTracker(
    "model/hand_landmarker.task"
)

# while camera is running
while camera.is_opened():
    ret, frame = camera.read()

    # if frame failed, stop
    if not ret:
        print("Failed to grab frame")
        break

    # mirror the frame
    frame = cv2.flip(frame, 1)

    # create timestamp for current frame in milliseconds
    timestamp_ms = int(time.monotonic() * 1000)

    # pass frame and timestamp to HandTracker and save detection results
    result = tracker.detect(frame, timestamp_ms)

    # loop in case frame contains 0, 1, or 2 hands
    for hand_landmarks in result.hand_landmarks:
        draw_hand_landmarks(frame, hand_landmarks)

    # show frame
    cv2.imshow("Gesture Control", frame)

    # if q (quit) key pressed, stop
    if cv2.waitKey(1) == ord('q'):
        break

# release camera and close all windows
camera.release()
cv2.destroyAllWindows()