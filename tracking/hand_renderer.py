import cv2

"""
         8       12      16      20
         │       │       │       │
         7       11      15      19
         │       │       │       │
         6       10      14      18
         │       │       │       │
     4   5───────9───────13──────17
     │  /                         /
     3 /                         /
     │/                         /
     2                         /
      \                       /
       1                     /
        \                   /
             0 (wrist)
"""
HAND_CONNECTIONS = [
    # Thumb (4 is tip)
    (0, 1),
    (1, 2),
    (2, 3),
    (3, 4),

    # Index (8 is tip)
    (0, 5),
    (5, 6),
    (6, 7),
    (7, 8),

    # Middle (12 is tip)
    (5, 9),
    (9, 10),
    (10, 11),
    (11, 12),

    # Ring (16 is tip)
    (9, 13),
    (13, 14),
    (14, 15),
    (15, 16),

    # Pinky (20 is tip)
    (13, 17),
    (17, 18),
    (18, 19),
    (19, 20),

    # Palm (0 is wrist)
    (0, 17),
]

def draw_hand_landmarks(frame, hand_landmarks):
    # frame.shape returns (height, width, channels)
    height, width, _ = frame.shape

    points = []

    for landmark in hand_landmarks:
        # MediaPipe returns normalized coordinates (0.0 to 1.0) for each landmark
        # require OpenCV pixel coordinates (0 to width-1, 0 to height-1)
        x = int(landmark.x * width)
        y = int(landmark.y * height)

        points.append((x, y))

    # draw connecting lines between landmarks
    for start, end in HAND_CONNECTIONS:
        cv2.line(
            frame,
            points[start],
            points[end],
            (255, 255, 255),    # white color connection lines
            5                   # line thickness
        )

    # draw landmark dots
    for point in points:
        cv2.circle(
            frame,
            point,
            7,                  # radius
            (0, 255, 0),        # green color landmark dots
            -1                  # fill circle
        )

    # return modified frame
    return frame