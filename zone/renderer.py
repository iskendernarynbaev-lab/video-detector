import cv2


def draw_zone(frame, polygon):
    cv2.polylines(frame, [polygon], True, (0, 0, 255), 2)