"""
MediaPipe coordinates --> higher on the screen = smaller y value

y = 0
────────────── top

      hand

────────────── bottom
y = 1
"""

"""
Finger landmarks:
    TIP
    │
    DIP
    │
    PIP
    │
    MCP
"""

FINGER_TIP_LANDMARKS = [
    (8, 6),    # Index:  (TIP, PIP)
    (12, 10),  # Middle
    (16, 14),  # Ring
    (20, 18),  # Pinky
]

def count_fingers(hand_landmarks, handedness):
    count = 0

    # check all fingers that go upwards (except thumbs)
    for tip_index, pip_index in FINGER_TIP_LANDMARKS:
        tip = hand_landmarks[tip_index]
        pip = hand_landmarks[pip_index]

        # if the tip has smaller y value, finger is up
        if tip.y < pip.y:
            count += 1

    # check the thumb separately, as it extends sideways
    thumb_tip = hand_landmarks[4]
    thumb_pip = hand_landmarks[3]

    if handedness == "Right":
        if thumb_tip.x < thumb_pip.x:
            count += 1
    elif handedness == "Left":
        if thumb_tip.x > thumb_pip.x:
            count += 1
        
    return count