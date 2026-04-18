import cv2

from alarm.alarm import Alarm
from config.const import VIDEO, WINDOW_NAME, ZONE_PATH, KEY_EXIT, YOLO_MODEL, ALARM_TIMEOUT_SECONDS
from detection.detector import YoloDetector
from zone.checker import is_inside
from zone.loader import load_zone
from zone.renderer import draw_zone
from zone.visualizer import draw_detection, draw_alarm


def main():
    detection = YoloDetector(YOLO_MODEL)
    polygon = load_zone(ZONE_PATH)
    alarm = Alarm(timeout_sec=ALARM_TIMEOUT_SECONDS)

    cap = cv2.VideoCapture(VIDEO)

    if not cap.isOpened():
        print("Video not opened")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        detections = detection.detect(frame)
        person_in_zone = False
        for d in detections:
            inside_zone = is_inside(polygon, d.check_point)

            if inside_zone:
                person_in_zone = True

            draw_detection(frame, d, inside_zone)

        draw_zone(frame, polygon)

        if alarm.update(person_in_zone):
            draw_alarm(frame)

        cv2.imshow(WINDOW_NAME, frame)

        if cv2.waitKey(1) == KEY_EXIT:
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()