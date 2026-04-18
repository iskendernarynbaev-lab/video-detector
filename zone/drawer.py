import cv2
import numpy as np
import json

from config.const import VIDEO, WINDOW_NAME, KEY_ENTER, ZONE_PATH, KEY_EXIT


class ZoneDrawer:
    def __init__(self, frame):
        self.frame = frame
        self.points: list[tuple[int, int]] = []

    def mouse_callback(self, event, x, y, _flags, _param):
        if event == cv2.EVENT_LBUTTONDOWN:
            self.points.append((x, y))

        elif event == cv2.EVENT_RBUTTONDOWN and self.points:
            self.points.pop()

    def draw(self):
        temp = self.frame.copy()

        for point in self.points:
            cv2.circle(temp, point, 5, (0, 0, 255), -1)

        if len(self.points) >= 2:
            cv2.polylines(
                temp,
                [np.array(self.points, dtype=np.int32)],
                isClosed=False,
                color=(255, 0, 0),
                thickness=2,
            )

        if len(self.points) >= 3:
            cv2.putText(
                temp,
                "ENTER - save, ESC - exit, RMB - remove point",
                (20, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2,
            )

        return temp

    def save(self, path: str):
        with open(path, "w", encoding="utf-8") as file:
            json.dump(self.points, file, ensure_ascii=False, indent=2)


def run():
    cap = cv2.VideoCapture(VIDEO)

    if not cap.isOpened():
        print(f"{VIDEO} failed to open")
        return

    ret, frame = cap.read()
    if not ret:
        print(f"{VIDEO} failed to read")
        return

    drawer = ZoneDrawer(frame)

    cv2.namedWindow(WINDOW_NAME)
    cv2.setMouseCallback(WINDOW_NAME, drawer.mouse_callback)

    while True:
        preview = drawer.draw()
        cv2.imshow(WINDOW_NAME, preview)

        key = cv2.waitKey(1)

        if key == KEY_ENTER:
            if len(drawer.points) < 3:
                continue
            drawer.save(ZONE_PATH)
            print(f"Zone saved to {ZONE_PATH}")
            break
        if key == KEY_EXIT:
            break

    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()