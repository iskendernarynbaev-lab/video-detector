from dataclasses import dataclass
from config.const import CONFIDENCE_THRESHOLD, PERSON_CLASS_ID
from ultralytics import YOLO

@dataclass
class Detector:
    box: tuple[int, int, int, int]
    confidence: float

    @property
    def check_point(self) -> tuple[int, int]:
        x1, y1, x2, y2 = self.box
        return (x1 + x2) // 2, y2


class YoloDetector:

    def __init__(self, model_path:str, confidence_threshold:float = CONFIDENCE_THRESHOLD):
        self.model = YOLO(model_path)
        self.confidence_threshold = confidence_threshold

    def detect(self, frame) -> list[Detector]:
        results = self.model(frame, verbose=False)[0]
        detections = []

        for box in results.boxes:
            cls_id = int(box.cls[0])
            conf = float(box.conf[0])

            if cls_id != PERSON_CLASS_ID:
                continue

            if conf < self.confidence_threshold:
                continue

            x1, y1, x2, y2 = map(int, box.xyxy[0])
            detections.append(Detector((x1,y1,x2,y2), conf))
        return detections