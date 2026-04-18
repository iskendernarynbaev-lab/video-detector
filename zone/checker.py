import cv2
import numpy as np

def is_inside(polygon: np.ndarray, point: tuple[int, int]) -> bool:
    return cv2.pointPolygonTest(polygon, point, False) >= 0