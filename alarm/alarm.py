import time


class Alarm:
    def __init__(self, timeout_sec: int = 3):
        self.last_detect = None
        self.is_active = False
        self.timeout_sec = timeout_sec

    def update(self, person_detected: bool):
        current_time = time.time()

        if person_detected:
            self.last_detect = current_time
            self.is_active = True
            return self.is_active
        if self.last_detect is None:
            self.is_active = False
            return self.is_active

        t = current_time - self.last_detect
        if t > self.timeout_sec:
            self.is_active = False
        return self.is_active
