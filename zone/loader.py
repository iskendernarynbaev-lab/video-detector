import json
import numpy as np

def load_zone(path):
    with open(path, "r", encoding="utf-8") as f:
        points = json.load(f)

    if len(points) < 3:
        raise ValueError("Zone must contain at least 3 points.")
    return np.array(points, dtype=np.int32)