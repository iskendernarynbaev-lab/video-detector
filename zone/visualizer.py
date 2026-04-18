import cv2

from detection.detector import Detector


def draw_detection(frame, detection: Detector, inside_zone: bool):
    color = (0, 0, 255) if inside_zone else (0, 255, 0)

    x1, y1, x2, y2 = detection.box
    cx, cy = detection.check_point

    cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
    cv2.circle(frame, (cx, cy), 5, color, -1)

    label = f"person {detection.confidence:.2f}"
    if inside_zone:
        label += " IN ZONE"

    cv2.putText(
        frame,
        label,
        (x1, max(20, y1 - 10)),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        color,
        2,
    )


def draw_alarm(frame):
    cv2.putText(
        frame,
        "ALARM!",
        (50, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.2,
        (0, 0, 255),
        3,
    )