import cv2

class Camera:
    def __init__(self, index):
        # create connection to default camera
        self.camera = cv2.VideoCapture(index)
    
    def read(self):
        # frame image is NumPy-style (OpenCV uses BGR, not RGB)
        # get the frame
        return self.camera.read()
    
    def is_opened(self):
        return self.camera.isOpened()
    
    def release(self):
        # release camera
        self.camera.release()