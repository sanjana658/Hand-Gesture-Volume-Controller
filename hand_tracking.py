import cv2
import mediapipe as mp
import math
import numpy as np
import os

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mp_draw = mp.solutions.drawing_utils

# Webcam
cap = cv2.VideoCapture(0)

# Store previous volume
last_volume = -1

while True:

    success, frame = cap.read()

    if not success:
        break

    # Mirror effect
    frame = cv2.flip(frame, 1)

    # Convert to RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Process frame
    results = hands.process(rgb_frame)

    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            # Draw landmarks
            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            h, w, c = frame.shape

            # Thumb Tip (4)
            thumb = hand_landmarks.landmark[4]
            thumb_x = int(thumb.x * w)
            thumb_y = int(thumb.y * h)

            # Index Tip (8)
            index = hand_landmarks.landmark[8]
            index_x = int(index.x * w)
            index_y = int(index.y * h)

            # Draw circles
            cv2.circle(
                frame,
                (thumb_x, thumb_y),
                12,
                (0, 255, 0),
                cv2.FILLED
            )

            cv2.circle(
                frame,
                (index_x, index_y),
                12,
                (255, 0, 0),
                cv2.FILLED
            )

            # Draw line
            cv2.line(
                frame,
                (thumb_x, thumb_y),
                (index_x, index_y),
                (255, 255, 0),
                3
            )

            # Distance between fingers
            distance = math.hypot(
                index_x - thumb_x,
                index_y - thumb_y
            )

            # Convert distance to volume %
            volume = np.interp(
                distance,
                [40, 400],
                [0, 100]
            )

            volume = int(volume)

            # Volume bar mapping
            bar_y = int(
                np.interp(
                    distance,
                    [40, 400],
                    [400, 150]
                )
            )

            # Update Mac volume only if changed significantly
            if abs(volume - last_volume) >= 3:
                os.system(
                    f"osascript -e 'set volume output volume {volume}'"
                )
                last_volume = volume

            # Display distance
            cv2.putText(
                frame,
                f"Distance: {int(distance)}",
                (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 255),
                2
            )

            # Display volume %
            cv2.putText(
                frame,
                f"Volume: {volume}%",
                (10, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            # Volume bar outline
            cv2.rectangle(
                frame,
                (50, 150),
                (85, 400),
                (255, 255, 255),
                3
            )

            # Filled volume bar
            cv2.rectangle(
                frame,
                (50, bar_y),
                (85, 400),
                (0, 255, 0),
                cv2.FILLED
            )

            # Percentage below bar
            cv2.putText(
                frame,
                f"{volume}%",
                (35, 440),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

    cv2.imshow("Gesture Volume Controller", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()