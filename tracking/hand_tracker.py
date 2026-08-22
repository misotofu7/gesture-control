import cv2
import mediapipe as mp

from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# object owning trained hand-detection model
# feed it camera frames to analyze and get hand landmarks
class HandTracker:
    # prepare and load hand tracking system ONE time
    def __init__(self, model_path):
        # tell MediaPipe to use this model file
        base_options = python.BaseOptions(
            model_asset_path=model_path
        )

        # tell MediaPipe to run in video mode & detect up to 2 hands in each frame
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            running_mode=vision.RunningMode.VIDEO,
            num_hands=2
        )

        self.landmarker = vision.HandLandmarker.create_from_options(options)

    # process ONE camera frame and return what MediaPipe detected
    def detect(self, frame, timestamp_ms):
        # receive OpenCV camera frame and convert colors
        # OpenCV uses BGR format, MediaPipe uses RGB format
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # wrap img in MediaPipe-compatible image object
        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        # return detection results after giving img to MediaPipe detector
        return self.landmarker.detect_for_video(
            mp_image,
            timestamp_ms
        )